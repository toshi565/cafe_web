from PIL import Image
import os

def resize_image(image_path, output_path, max_size=(800, 600)):
    try:
        with Image.open(image_path) as img:
            # 画像のアスペクト比を保持しながらリサイズ
            img.thumbnail(max_size, Image.Resampling.LANCZOS)
            # 画質を保持しながら保存（quality=85は一般的な最適値）
            img.save(output_path, 'JPEG', quality=85, optimize=True)
            print(f"Resized: {image_path} -> {output_path}")
    except Exception as e:
        print(f"Error processing {image_path}: {e}")

def process_directory(input_dir, output_dir):
    # 出力ディレクトリが存在しない場合は作成
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # ディレクトリ内の全ての画像をリサイズ
    for filename in os.listdir(input_dir):
        if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
            input_path = os.path.join(input_dir, filename)
            output_path = os.path.join(output_dir, filename)
            resize_image(input_path, output_path)

if __name__ == "__main__":
    # 画像ディレクトリのパス
    input_directory = "images/products/original"
    output_directory = "images/products"

    # リサイズ処理の実行
    process_directory(input_directory, output_directory)
