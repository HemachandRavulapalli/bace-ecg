#!/bin/bash
echo "🚀 Launching Retraining Jobs in TMUX..."

# 1. Train Classifier
echo "   - Starting Classifier Training (Session: train_cls)..."
tmux new-session -d -s train_cls 'export PYTHONPATH=$PYTHONPATH:$(pwd)/src; python src/models/train_classifier.py; read'

# 2. Train Denoiser
echo "   - Starting Denoiser Training (Session: train_den)..."
tmux new-session -d -s train_den 'export PYTHONPATH=$PYTHONPATH:$(pwd)/src; python src/models/train_denoiser.py; read'

echo "✅ Jobs started!"
echo "   - Attach Classifier: tmux attach -t train_cls"
echo "   - Attach Denoiser:   tmux attach -t train_den"
