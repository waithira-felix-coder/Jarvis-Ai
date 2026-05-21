import speech_recognition as sr

# Module-level recognizer and selected device index
listener = sr.Recognizer()
selected_mic_index = None

# Sensitivity settings (tweak if needed)
listener.energy_threshold = 4000
listener.dynamic_energy_threshold = True


def list_microphones():
    """Return list of available microphone names with indexes."""
    try:
        names = sr.Microphone.list_microphone_names()
        return [(i, name) for i, name in enumerate(names)]
    except Exception:
        return []


def select_microphone(index: int):
    """Select a microphone by index for subsequent recordings."""
    global selected_mic_index
    try:
        names = sr.Microphone.list_microphone_names()
        if 0 <= index < len(names):
            selected_mic_index = index
            print(f"Selected microphone: [{index}] {names[index]}")
            return True
    except Exception as e:
        print(f"Could not select microphone: {e}")
    return False


def prompt_select_microphone():
    """Interactively prompt the user to choose a microphone (fallback)."""
    mics = list_microphones()
    if not mics:
        print("No microphones detected on this system.")
        return False

    print("Available microphones:")
    for idx, name in mics:
        print(f"  [{idx}] {name}")

    try:
        choice = input("Enter microphone index to use (or blank to use default): ").strip()
        if choice == "":
            print("Using default system microphone.")
            return True
        index = int(choice)
        return select_microphone(index)
    except Exception:
        print("Invalid selection. Using default microphone.")
        return True


def take_command():
    """Listen for a single voice command and return it as lowercase text.

    Behavior:
    - If a microphone has been selected via `select_microphone`, it will be used.
    - If no mic is selected, the system will try the default microphone.
    - If microphone access fails, the function will prompt the user to select one.
    - Returns an empty string on failure so caller can decide how to proceed.
    """
    global selected_mic_index
    command = ""

    mic_args = {}
    if selected_mic_index is not None:
        mic_args['device_index'] = selected_mic_index

    try:
        with sr.Microphone(**mic_args) as source:
            print("Listening...")

            # Calibrate for ambient noise
            try:
                listener.adjust_for_ambient_noise(source, duration=1)
            except Exception:
                # Non-fatal if calibration fails
                pass

            # Wait up to 10 seconds for speech to start; record up to 15 seconds
            try:
                audio = listener.listen(source, timeout=10, phrase_time_limit=15)
            except sr.WaitTimeoutError:
                print("No speech detected within timeout period.")
                return ""

            print("Processing audio...")
            command = listener.recognize_google(audio)
            command = command.lower().strip()
            print(f"You said: {command}")

    except OSError as e:
        # Often raised when no default microphone is available or access denied
        print(f"Microphone error: {e}")
        ok = prompt_select_microphone()
        if ok:
            # Retry once after selection
            try:
                return take_command()
            except Exception:
                return ""
        return ""
    except sr.UnknownValueError:
        print("Error: Could not understand audio. Please try again.")
    except sr.RequestError as e:
        print(f"Error: Could not request results from Google Speech Recognition service; {e}")
    except Exception as e:
        print(f"Error: {type(e).__name__}: {e}")

    return command