import numpy as np
from src.audio import load_audio
from src.visualization import plot_waveform
from src.spectrum import compute_spectrum
from src.visualization import plot_spectrum

signal, sample_rate = (load_audio("data/raw/song.flac"))
num_frames, n_channels = signal.shape

print(signal.shape)
print(signal.dtype)
duration = num_frames/sample_rate
print(f"Частота дискретизации: {sample_rate} Гц")
print(f"Продолжительность: {duration:.2f} с")
print(n_channels)
print(np.max(signal))
print(np.min(signal))
print(signal[:10])

#print(plot_waveform(signal, sample_rate))

frequencies, magnitude = compute_spectrum(signal, sample_rate)
plot_spectrum(frequencies, magnitude)