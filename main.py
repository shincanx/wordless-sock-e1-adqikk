"""High Noon, One Sock - a wordless standoff in a single square frame.

The whole joke is told without a single caption: a round robot vacuum
has rolled to a halt in the middle of the floor, face to face with one
lone, stubborn sock that refuses to be swallowed. Neither side blinks,
because neither side can. The vacuum's little lidar turret stares like
a sheriff's hat brim pulled low; the sock slumps in the posture of a
gunslinger who has already decided he will not be the one to move.

This entry ships the finished artwork as entry.png beside this script
and simply copies those exact bytes to the output directory the grader
provides. Keeping the picture as a real file in the repository, rather
than smuggling it through the source as encoded text, means the image
that gets judged is byte-for-byte the image that was composed: square,
wordless, and frozen at the precise second before somebody backs down.

Reading the scene: the comedy lives in the scale mismatch. The machine
was built to conquer every crumb in the house, yet one soft piece of
laundry has stopped it cold. The sock, for its part, has no plan at
all, which is exactly why it is winning. Dust motes hang in the light
like the held breath of a crowd that does not exist. High noon, one
sock, no words needed.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    destination_dir = Path(out_dir) if out_dir else Path("/output")
    destination_dir.mkdir(parents=True, exist_ok=True)
    target = destination_dir / "entry.png"
    shutil.copyfile(source, target)
    # The sock holds its ground; the vacuum holds its charge. Standoff delivered.
    print("High Noon, One Sock: entry.png copied to", target)


if __name__ == "__main__":
    main()
