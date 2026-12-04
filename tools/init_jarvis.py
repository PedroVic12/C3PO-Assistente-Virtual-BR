import sounddevice as sd
import numpy as np
import webbrowser  
import time as tm

THRESHOLD = 0.08
CLAP_GAP = 0.3
DEBOUNCE = 1.0
SAMPLE_RATE = 16000
BLOCK_SIZE = int(SAMPLE_RATE * 0.08)

last_clap_time = 0
clap_times = []

def audio_callback(indata, frames, callback_time, status):
    global last_clap_time, clap_times
    rms = np.sqrt(np.mean(indata[:, 0]**2))
    current_time = tm.perf_counter()
    
    if rms > THRESHOLD:
        if not clap_times or (current_time - clap_times[-1]) > 0.05:
            clap_times.append(current_time)
            
            if len(clap_times) >= 2:
                gap = clap_times[-1] - clap_times[-2]
                if gap < CLAP_GAP and (current_time - last_clap_time) > DEBOUNCE:
                    print(f"👏 Palmas detectadas! Intervalo: {gap:.2f}s")
                    last_clap_time = current_time
                    
                    # ABRE A INTERFACE WEB
                    webbrowser.open("http://localhost:5173")
                    
                    clap_times.clear()
        clap_times = [t for t in clap_times if (current_time - t) < 1.0]

def main():
    print("👂 Escutando palmas... (Ctrl+C para sair)")
    print("Sensibilidade atual:", THRESHOLD)
    
    with sd.InputStream(
        callback=audio_callback,
        channels=1,
        samplerate=SAMPLE_RATE,
        blocksize=BLOCK_SIZE,
        dtype='float32'
    ):
        while True:
            tm.sleep(0.5)

if __name__ == "__main__":
    main()

