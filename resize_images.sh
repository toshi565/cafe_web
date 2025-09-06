#!/bin/bash

# 画像が保存されているディレクトリ
INPUT_DIR="images/products/original"
OUTPUT_DIR="images/products"

# 出力ディレクトリが存在しない場合は作成
mkdir -p "$OUTPUT_DIR"

# JPGとPNG画像を処理
for img in "$INPUT_DIR"/*.{jpg,jpeg,png,JPG,JPEG,PNG}; do
    if [ -f "$img" ]; then
        # ファイル名を取得
        filename=$(basename "$img")
        # 出力パス
        output_path="$OUTPUT_DIR/$filename"
        
        # 画像をリサイズ（最大幅800px、高さは自動調整）
        convert "$img" -resize "800x600>" -quality 85 "$output_path"
        echo "Resized: $filename"
    fi
done

echo "All images have been resized!"
