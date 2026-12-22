import re

_IDX = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'D#': 3, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6,
        'Gb': 6, 'G': 7, 'G#': 8, 'Ab': 8, 'A': 9, 'A#': 10, 'Bb': 10, 'B': 11}


def hz(note, transpose=0.0):
    """'D5' / 'F#4' / 587.3 -> Hz. `transpose` is in semitones (applies to note names AND raw Hz)."""
    if isinstance(note, (int, float)):
        f = float(note)
    else:
        m = re.fullmatch(r'([A-G][#b]?)(-?\d)', str(note).strip())
        if not m:
            raise ValueError(f"bad note name: {note!r} (use e.g. D5, F#4, Bb3 or a number in Hz)")
        midi = 12 * (int(m.group(2)) + 1) + _IDX[m.group(1)]
        f = 440.0 * 2 ** ((midi - 69) / 12)
    return f * 2 ** (transpose / 12)
