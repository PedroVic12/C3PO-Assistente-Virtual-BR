import sounddevice as sd
import numpy as np
import time as tm

SAMPLE_RATE = 16000
BLOCK_SIZE = int(SAMPLE_RATE * 0.08)  # ~80ms

print("DeviceInfo:")
print(sd.query_devices())
print("\n---")

def audio_callback(indata, frames, callback_time, status):
    # RMS linear (0..1 aprox)
    rms = np.sqrt(np.mean(indata[:, 0]**2))
    
    # Peak dB (mais intuitivo para ajuste)
    peak = np.max(np.abs(indata[:, 0]))
    db = 20 * np.log10(peak + 1e-10) + 120  # referência: 0 dB = 1.0
    
    print(f"RMS: {rms:.3f} | Peak dB: {db:.1f} | Status: {status}")

with sd.InputStream(
    callback=audio_callback,
    channels=1,
    samplerate=SAMPLE_RATE,
    blocksize=BLOCK_SIZE,
    dtype='float32'
):
    print("🎤 Fale e bata palmas. Veja os valores no terminal.")
    print("Pressione Ctrl+C para sair.\n")
    while True:
        tm.sleep(0.5)


