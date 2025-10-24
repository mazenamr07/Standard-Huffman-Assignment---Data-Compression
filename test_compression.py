#!/usr/bin/env python3
"""
Test script for Huffman compression functionality
"""

from huffman_compression import HuffmanCompressor
import os

def test_compression():
    """Test the compression and decompression functionality."""
    compressor = HuffmanCompressor()
    
    # Test with sample text
    test_text = "This is a test of Huffman compression. The quick brown fox jumps over the lazy dog."
    
    print("Testing Huffman Compression")
    print("=" * 40)
    print(f"Original text: {test_text}")
    print(f"Original length: {len(test_text)} characters")
    
    # Compress text
    encoded_text, codes = compressor.compress_text(test_text)
    print(f"\nEncoded text: {encoded_text}")
    print(f"Encoded length: {len(encoded_text)} bits")
    print(f"Huffman codes: {codes}")
    
    # Test file compression
    print("\nTesting file compression...")
    input_file = "test_sample.txt"
    compressed_file = "test_sample.huff"
    decompressed_file = "test_sample_decompressed.txt"
    
    if os.path.exists(input_file):
        # Compress file
        success = compressor.compress_file(input_file, compressed_file)
        if success:
            print(f"Compression successful!")
            
            # Decompress file
            success = compressor.decompress_file(compressed_file, decompressed_file)
            if success:
                print(f"Decompression successful!")
                
                # Verify files are identical
                with open(input_file, 'r', encoding='utf-8') as f1, \
                     open(decompressed_file, 'r', encoding='utf-8') as f2:
                    original = f1.read()
                    decompressed = f2.read()
                    
                if original == decompressed:
                    print("✓ Files are identical - compression is lossless!")
                else:
                    print("✗ Files differ - compression error!")
            else:
                print("Decompression failed!")
        else:
            print("Compression failed!")
    else:
        print(f"Test file {input_file} not found!")

if __name__ == "__main__":
    test_compression()
