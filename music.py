import sys
import random
import subprocess
import argparse

def ensure_midiutil():
    try:
        from midiutil.MidiFile import MIDIFile  # type: ignore
        return MIDIFile
    except Exception:
        print('MIDIUtil not found; attempting to install...')
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'MIDIUtil'])
            from midiutil.MidiFile import MIDIFile  # type: ignore
            return MIDIFile
        except Exception:
            print('Failed to import or install MIDIUtil.')
            print('Please install manually: pip install MIDIUtil')
            sys.exit(1)


def generate_midi(output_path: str, length: int, tempo: int, seed: int | None):
    MIDIFile = ensure_midiutil()
    music = MIDIFile(1)

    track = 0
    time = 0

    music.addTrackName(track, time, 'AI Music')
    music.addTempo(track, time, tempo)

    # diatonic scale (C major) as default; user can change notes if desired
    notes = [60, 62, 64, 65, 67, 69, 71, 72]

    if seed is not None:
        random.seed(seed)

    for i in range(length):
        pitch = random.choice(notes)
        duration = 1
        volume = random.randint(80, 120)

        music.addNote(track, 0, pitch, time, duration, volume)
        time += duration

    try:
        with open(output_path, 'wb') as output_file:
            music.writeFile(output_file)
        print(f'Music file generated successfully: {output_path}')
    except Exception as e:
        print('Failed to write MIDI file:', e)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description='Generate a simple MIDI file using MIDIUtil')
    parser.add_argument('--output', '-o', default='ai_music.mid', help='Output MIDI filename')
    parser.add_argument('--length', '-l', type=int, default=32, help='Number of notes')
    parser.add_argument('--tempo', '-t', type=int, default=120, help='Tempo (BPM)')
    parser.add_argument('--seed', '-s', type=int, default=None, help='Random seed (optional)')

    args = parser.parse_args()

    generate_midi(args.output, args.length, args.tempo, args.seed)


if __name__ == '__main__':
    main()