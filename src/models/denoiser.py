
import torch
import torch.nn as nn
import math

class DiffusionEmbedding(nn.Module):
    def __init__(self, dim, proj_dim, max_steps=100):
        super().__init__()
        self.register_buffer(
            "embedding", self._build_embedding(dim, max_steps), persistent=False
        )
        self.projection1 = nn.Linear(dim * 2, proj_dim)
        self.projection2 = nn.Linear(proj_dim, proj_dim)

    def forward(self, diffusion_step):
        # Allow batch of steps or scalar
        if diffusion_step.dim() == 0:
             diffusion_step = diffusion_step.unsqueeze(0)
             
        x = self.embedding[diffusion_step]
        x = self.projection1(x)
        x = nn.SiLU()(x)
        x = self.projection2(x)
        x = nn.SiLU()(x)
        return x

    def _build_embedding(self, dim, max_steps):
        steps = torch.arange(max_steps).unsqueeze(1)  # (T, 1)
        dims = torch.arange(dim).unsqueeze(0)        # (1, dim)
        table = steps * 10.0 ** (dims * 4.0 / (dim - 1.0))  # (T, dim)
        table = torch.cat([torch.sin(table), torch.cos(table)], dim=1)
        return table

class ResidualBlock(nn.Module):
    def __init__(self, in_channels, out_channels, cond_dim):
        super().__init__()
        self.conv1 = nn.Conv1d(in_channels, out_channels, kernel_size=3, padding=1)
        self.conv2 = nn.Conv1d(out_channels, out_channels, kernel_size=3, padding=1)
        
        # Condition projection (for time embedding)
        self.cond_proj = nn.Linear(cond_dim, out_channels)
        
        self.act = nn.SiLU()
        self.bn = nn.BatchNorm1d(out_channels) # Or GroupNorm

        if in_channels != out_channels:
            self.residual_conv = nn.Conv1d(in_channels, out_channels, kernel_size=1)
        else:
            self.residual_conv = nn.Identity()

    def forward(self, x, cond):
        residual = self.residual_conv(x)
        
        x = self.conv1(x)
        x = self.act(x)
        
        # Add condition (time embedding)
        # cond: (B, C_proj)
        c = self.cond_proj(cond).unsqueeze(-1) # (B, Out, 1)
        x = x + c
        
        x = self.conv2(x)
        x = self.bn(x)
        x = self.act(x)
        
        return x + residual

class DualPathDenoiser(nn.Module):
    """
    Simplified Diffusion Model for ECG (U-Net 1D style).
    """
    def __init__(self, in_channels=1, base_channels=64, cond_dim=128):
        super().__init__()
        
        self.time_embedding = DiffusionEmbedding(dim=32, proj_dim=cond_dim)
        
        # Downsample
        self.inc = ResidualBlock(in_channels, base_channels, cond_dim)
        self.down1 = ResidualBlock(base_channels, base_channels*2, cond_dim)
        self.pool1 = nn.MaxPool1d(2)
        
        self.down2 = ResidualBlock(base_channels*2, base_channels*4, cond_dim)
        self.pool2 = nn.MaxPool1d(2)
        
        # Bottleneck
        self.bot = ResidualBlock(base_channels*4, base_channels*4, cond_dim)
        
        # Upsample
        self.up2 = nn.ConvTranspose1d(base_channels*4, base_channels*2, kernel_size=2, stride=2)
        self.bup2 = ResidualBlock(base_channels*4, base_channels*2, cond_dim) # Concat: 2*base + 2*base = 4*base
        
        self.up1 = nn.ConvTranspose1d(base_channels*2, base_channels, kernel_size=2, stride=2)
        self.bup1 = ResidualBlock(base_channels*2, base_channels, cond_dim) # Concat: base + base = 2*base
        
        # Output
        self.outc = nn.Conv1d(base_channels, in_channels, kernel_size=1)

    def forward(self, x, t):
        # x: (B, 1, L)
        # t: (B,)
        
        cond = self.time_embedding(t)
        
        x1 = self.inc(x, cond) # 64
        
        x2 = self.down1(x1, cond) # 128
        x2p = self.pool1(x2)
        
        x3 = self.down2(x2p, cond) # 256
        x3p = self.pool2(x3)
        
        x_bot = self.bot(x3p, cond)
        
        x_up2 = self.up2(x_bot)
        # Handle dimensions
        if x_up2.size(2) != x2.size(2):
           x_up2 = nn.functional.interpolate(x_up2, size=x2.size(2))
           
        x_cat2 = torch.cat([x_up2, x2], dim=1)
        x_4 = self.bup2(x_cat2, cond)
        
        x_up1 = self.up1(x_4)
        if x_up1.size(2) != x1.size(2):
            x_up1 = nn.functional.interpolate(x_up1, size=x1.size(2))
            
        x_cat1 = torch.cat([x_up1, x1], dim=1)
        x_5 = self.bup1(x_cat1, cond)
        
        out = self.outc(x_5)
        
        return out
