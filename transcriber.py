from vosk import Model, KaldiRecognizer, SetLogLevel
import wave
import json

SetLogLevel(0)

def transcribe_audio_file():
    try:
        wf = wave.open("output.wav", "rb")

        if wf.getnchannels() != 1 or wf.getsampwidth() != 2 or wf.getframerate() != 16000:
            print(f"Warning: the audio file is not in the correct format. Convert it to PCM 16-bit mono 16kHz .wav file")
            print(f"Channels: {wf.getnchannels()}")
            print(f"Sample Bits: {wf.getsampwidth() *8}")
            print(f"Sample Rate (Hz): {wf.getframerate()}")
            raise TypeError("The audio file must be in PCM 16-bit mono-channel 16kHz .wav file")

        model = Model(model_name="vosk-model-en-us-0.22-lgraph")


        rec = KaldiRecognizer(model, wf.getframerate())
        rec.SetWords(True)
        rec.SetPartialWords(True)

        transcription = []
        while True:
            data = wf.readframes(4000)
            if len(data) == 0:
                break
            if rec.AcceptWaveform(data) == True:
                result_dict = json.loads(rec.Result())
                transcription.append(result_dict.get("text", ""))
                print(rec.Result())
        final_result = json.loads(rec.FinalResult())
        print(rec.FinalResult())
        transcription.append(final_result.get("text", ""))

        wf.close()
        return f"Transcription: {' '.join(transcription)}"
    except Exception as e:
        print(f"An error occured: {e}")

print(transcribe_audio_file())