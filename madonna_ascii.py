from tkinter import Tk
from tkinter.filedialog import askopenfilename

ASCII_CHARS = " .:-=+*#%@"

def read_pgm(path):
    with open(path, "rb") as f:
        if f.readline().strip() != b"P5":
            raise ValueError("Only P5 PGM supported")

        line = f.readline()
        while line.startswith(b"#"):
            line = f.readline()

        width, height = map(int, line.split())
        maxval = int(f.readline())
        pixels = list(f.read())

    return width, height, pixels


def pgm_to_ascii(pixels, width, height, out_width=100):
    # Aspect ratio correction (CRITICAL)
    out_height = int((height / width) * out_width * 0.55)

    ascii_art = ""

    for y in range(out_height):
        for x in range(out_width):
            px = int(x * width / out_width)
            py = int(y * height / out_height)

            pixel = pixels[py * width + px]
            ascii_art += ASCII_CHARS[pixel * len(ASCII_CHARS) // 256]

        ascii_art += "\n"

    return ascii_art


# ---------- MAIN ----------
Tk().withdraw()

filename = askopenfilename(
    title="Select Madonna PGM Image",
    filetypes=[("PGM files", "*.pgm")]
)

if not filename:
    print("No file selected")
    exit()

w, h, pixels = read_pgm(filename)

print("\n--- ASCII ART OF MADONNA ---\n")
print(pgm_to_ascii(pixels, w, h))
