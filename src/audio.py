import soundfile as sf

def load_audio(path):
    signal, sample_rate = sf.read(path)
    return signal, sample_rate
