import os
import shutil


# The bundled broadsheet is the final 1024x1024 editorial image.
def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    output = "/output/entry.png" if os.path.isdir("/output") else source
    os.makedirs(os.path.dirname(output), exist_ok=True)
    if os.path.abspath(source) != os.path.abspath(output):
        shutil.copyfile(source, output)


if __name__ == "__main__":
    main()
