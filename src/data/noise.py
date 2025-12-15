import numpy as np
from scipy import signal

class NoiseGenerator:
    """
    Generates synthetic noise for ECG signals to train denoising models.
    Types: Baseline Wander (BW), Muscle Artifact (MA), Electrode Motion (EM), Gaussian.
    """
    def __init__(self, sample_rate=100):
        self.sample_rate = sample_rate

    def _generate_baseline_wander(self, duration, amplitude=0.5):
        t = np.linspace(0, duration, int(duration * self.sample_rate))
        # Sinusoidal wander with low frequency (0.05 - 0.5 Hz)
        freq = np.random.uniform(0.05, 0.5)
        phase = np.random.uniform(0, 2 * np.pi)
        return amplitude * np.sin(2 * np.pi * freq * t + phase)

    def _generate_muscle_artifact(self, duration, amplitude=0.1):
        # High frequency noise widely distributed
        length = int(duration * self.sample_rate)
        return np.random.normal(0, amplitude, length)

    def _generate_electrode_motion(self, duration, amplitude=0.3):
        # Step-like or erratic motion
        length = int(duration * self.sample_rate)
        # Random walk
        motion = np.cumsum(np.random.normal(0, amplitude/10, length))
        # Detrend to keep it centered roughly
        motion = signal.detrend(motion)
        return motion

    def _generate_gaussian_noise(self, duration, amplitude=0.05):
        length = int(duration * self.sample_rate)
        return np.random.normal(0, amplitude, length)

    def add_noise(self, clean_ecg):
        """
        Adds random mix of noise to the clean ECG signal.
        """
        duration = len(clean_ecg) / self.sample_rate
        
        noise = np.zeros_like(clean_ecg)
        
        # Randomly select noise types to add
        if np.random.rand() > 0.3:
            noise += self._generate_baseline_wander(duration, amplitude=np.random.uniform(0.2, 1.0))
        
        if np.random.rand() > 0.3:
            noise += self._generate_muscle_artifact(duration, amplitude=np.random.uniform(0.05, 0.3))
            
        if np.random.rand() > 0.5:
            noise += self._generate_electrode_motion(duration, amplitude=np.random.uniform(0.1, 0.5))
            
        if np.random.rand() > 0.2:
            noise += self._generate_gaussian_noise(duration, amplitude=np.random.uniform(0.01, 0.1))
            
        noisy_ecg = clean_ecg + noise
        return noisy_ecg, noise
