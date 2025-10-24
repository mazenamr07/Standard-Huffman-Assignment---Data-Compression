# Standard Huffman Assignment - Data Compression

A Python implementation of the Huffman coding algorithm for file compression and decompression.

## Features

- **File Compression**: Compress text files using Huffman coding
- **File Decompression**: Decompress previously compressed files
- **Lossless Compression**: Perfect reconstruction of original data
- **Interactive CLI**: User-friendly command-line interface

## How It Works

1. **Frequency Analysis**: Counts character frequencies in the input text
2. **Tree Building**: Constructs a Huffman tree based on character frequencies
3. **Code Generation**: Assigns variable-length binary codes to each character
4. **Encoding**: Replaces each character with its corresponding Huffman code
5. **File Output**: Saves compressed data with metadata for decompression

## Usage

### Command Line Interface

```bash
python huffman_compression.py
```

Follow the interactive prompts to:
- Compress a file
- Decompress a file
- Exit the program

### Programmatic Usage

```python
from huffman_compression import HuffmanCompressor

compressor = HuffmanCompressor()

# Compress a file
compressor.compress_file("input.txt", "compressed.huff")

# Decompress a file
compressor.decompress_file("compressed.huff", "output.txt")
```

## File Structure

- `huffman_compression.py` - Main implementation
- `test_sample.txt` - Sample text file for testing
- `requirements.txt` - Dependencies (none required)
- `README.md` - This file

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)

## Compression Format

The compressed file format includes:
1. Huffman codes dictionary (4-byte length + data)
2. Encoded text data (4-byte length + binary data)

This ensures complete reconstruction of the original file during decompression.
