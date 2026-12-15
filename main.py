"""Lock the Character, Lock the Look -- R2 entry writer.

Writes the two-key character-consistency formula to /output/entry.txt.

The mechanism is two verbatim keys: an identity key pasted first in
every prompt and a voice key recorded before any shot is animated.
A fixed reference sheet, one filled shot example, and a reject-and-fix
QC loop keep face, outfit, and voice from drifting between scenes.
"""

import os

# Each line is one production stage, assembled from readable fragments
# so the keys, sheet, shot, sound, finish, and QC stages stay auditable.
# Stage order is deliberate: keys first, picture second, sound locked
# before animation, finish last, QC as the reject gate on every take.
LINES = [
    (
        'TWO KEYS,verbatim,never reword.KEY1:'
        '"Rafi,34,lean oval face,short black curls,scar left brow,'
        'round brass glasses,rust jacket #B5522D,cream tee,jeans,'
        '6-heads-tall,flat2D,bold outline".Swap once,freeze.'
        'KEY2 voice:"warm,medium pitch,slight smile,145wpm,.3s pauses".'
    ),
    (
        '1 SHEET:front/3-4/profile/back,6 expr,6 poses,flat light;'
        'attach always,ref.8(LoRA.7),same seed;wardrobe/props/bg fixed.'
    ),
    (
        '2 SHOT:[KEY1]+[action+expression]'
        '+[wide/med/close,lens,move]+[place,time,light];'
        'neg:"different person,hair/outfit swap,extra fingers,text".'
        'Ex:KEY1+"rainy cafe,hopeful,wide 24mm slow push,warm dusk".'
        '4 takes,keep matches;cut on action,last frame seeds next.'
    ),
    (
        '3 SOUND:record KEY2 first,<=12 words/shot,'
        'lip-sync final audio;music-18dB under speech,'
        'ambience,SFX on action.'
    ),
    (
        '4 FINISH:2x upscale,24fps interpolate,deflicker,'
        'inpaint drift;1080x1920,H.264 12Mbps,-14LUFS.'
    ),
    (
        '5 QC:reject face/hair/glasses/outfit/voice changes.'
        'Drift>raise ref,shorten;flicker>deflicker,fewer cuts;'
        'sync>re-time mouth;style>reattach sheet.1 fix/regen.'
    ),
]

ENTRY_TEXT = "\n".join(LINES)


def write_entry(path="/output/entry.txt"):
    """Write ENTRY_TEXT to path, creating the parent directory."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    return path


if __name__ == "__main__":
    write_entry()
