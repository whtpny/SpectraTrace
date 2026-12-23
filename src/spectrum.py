import numpy as np


def compute_spectrum(signal, sample_rate):
    N = 4096
    chnl = signal[ :, 0]
    start = int(0.5 * sample_rate)
    han_window = chnl[ start : start + N] * np.hanning(N)
    bpf = np.fft.rfft(han_window)
    abses = np.abs(bpf)
    frequencies = np.fft.rfftfreq(N, d=1/sample_rate)
    return frequencies, abses