from PIL import Image
import os


def slice_image(image_path, rows, cols, output_name):
    img = Image.open(image_path)
    width, height = img.size

    output_dir = f"{output_name}_output"
    os.makedirs(output_dir, exist_ok=True)

    tile_w = width / cols
    tile_h = height / rows

    index = 1

    for row in range(rows):
        for col in range(cols):

            left = int(round(col * tile_w))
            top = int(round(row * tile_h))

            right = width if col == cols - 1 else int(round((col + 1) * tile_w))
            bottom = height if row == rows - 1 else int(round((row + 1) * tile_h))

            cropped = img.crop((left, top, right, bottom))

            save_path = os.path.join(output_dir, f"{output_name}-{index}.png")
            cropped.save(save_path)

            index += 1

    print(f"✅ Done! {rows * cols} images saved in '{output_dir}'")


if __name__ == "__main__":
    print("=== Avatar Image Slicer ===")

    image_path = input("Image path (e.g. avatar.png): ").strip()
    rows = int(input("Rows: "))
    cols = int(input("Cols: "))
    output_name = input("Output name: ").strip()

    slice_image(image_path, rows, cols, output_name)