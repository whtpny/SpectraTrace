import numpy as np
import matplotlib.pyplot as plt

def plot_waveform(signal, sample_rate):
    ten_seconds = signal[:10 * sample_rate, 0]
    time = np.arange(len(ten_seconds)) / sample_rate
    plt.figure(figsize=(12,5))
    plt.plot(time,ten_seconds, color = "green", linewidth=0.5)
    plt.title("10 seconds of left channel")
    plt.xlabel("Time, sec")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.xlim(0.5,0.51)
    plt.ylim(-1, 1)
    plt.tight_layout()
    plt.show()

def plot_spectrum(frequencies, magnitude):
    magnitude_db = 20 * np.log10(
        np.maximum(magnitude / np.max(magnitude), 1e-10)
    )
    plt.figure(figsize=(12, 5))
    plt.plot(frequencies, magnitude_db, color="green", linewidth=0.7)
    plt.title("Frequency Spectrum")
    plt.xlabel("Frequency, Hz")
    plt.ylabel("Magnitude, dB")

    plt.xlim(0, frequencies[-1])
    plt.ylim(-120, 0)

    plt.grid(True, alpha=0.4)
    plt.tight_layout()
    plt.show()