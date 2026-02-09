import winsound
from pathlib import Path


def main():
    sound_file = Path(__file__).parent / "ulala.wav"
    winsound.PlaySound(str(sound_file), winsound.SND_FILENAME)


if __name__ == "__main__":
    main()
