"""
Standard Huffman Compression Implementation
This module provides functionality to compress files using the Huffman coding algorithm.
"""

import heapq
import os
from collections import Counter
from typing import Dict, Tuple, List


class HuffmanNode:
    """Represents a node in the Huffman tree."""
    
    def __init__(self, char: str = None, freq: int = 0, left=None, right=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right
    
    def __lt__(self, other):
        return self.freq < other.freq


class HuffmanCompressor:
    """Handles Huffman compression and decompression operations."""
    
    def __init__(self):
        self.huffman_codes = {}
        self.reverse_codes = {}
    
    def build_frequency_table(self, data: str) -> Counter:
        """Build frequency table for characters in the input data."""
        return Counter(data)
    
    def build_huffman_tree(self, freq_table: Counter) -> HuffmanNode:
        """Build Huffman tree from frequency table."""
        # Create priority queue (min-heap)
        heap = []
        for char, freq in freq_table.items():
            node = HuffmanNode(char=char, freq=freq)
            heapq.heappush(heap, node)
        
        # Build tree by combining nodes
        while len(heap) > 1:
            left = heapq.heappop(heap)
            right = heapq.heappop(heap)
            
            merged = HuffmanNode(
                freq=left.freq + right.freq,
                left=left,
                right=right
            )
            heapq.heappush(heap, merged)
        
        return heap[0] if heap else None
    
    def generate_codes(self, root: HuffmanNode, code: str = "") -> None:
        """Generate Huffman codes for each character."""
        if root is None:
            return
        
        # Leaf node - assign code
        if root.char is not None:
            self.huffman_codes[root.char] = code if code else "0"
            self.reverse_codes[code if code else "0"] = root.char
            return
        
        # Traverse left and right subtrees
        self.generate_codes(root.left, code + "0")
        self.generate_codes(root.right, code + "1")
    
    def compress_text(self, text: str) -> Tuple[str, Dict[str, str]]:
        """Compress text using Huffman coding."""
        if not text:
            return "", {}
        
        # Build frequency table and Huffman tree
        freq_table = self.build_frequency_table(text)
        root = self.build_huffman_tree(freq_table)
        
        # Generate codes
        self.huffman_codes = {}
        self.reverse_codes = {}
        self.generate_codes(root)
        
        # Encode text
        encoded_text = ""
        for char in text:
            encoded_text += self.huffman_codes[char]
        
        return encoded_text, self.huffman_codes
    
    def compress_file(self, input_file: str, output_file: str) -> bool:
        """Compress a file using Huffman coding."""
        try:
            # Read input file
            with open(input_file, 'r', encoding='utf-8') as f:
                text = f.read()
            
            # Compress text
            encoded_text, codes = self.compress_text(text)
            
            # Prepare compressed data
            # Format: [codes_length][codes_data][encoded_text_length][encoded_text]
            codes_str = str(codes)
            codes_bytes = codes_str.encode('utf-8')
            encoded_bytes = int(encoded_text, 2).to_bytes((len(encoded_text) + 7) // 8, 'big')
            
            # Write compressed file
            with open(output_file, 'wb') as f:
                # Write codes length and data
                f.write(len(codes_bytes).to_bytes(4, 'big'))
                f.write(codes_bytes)
                
                # Write encoded text length and data
                f.write(len(encoded_bytes).to_bytes(4, 'big'))
                f.write(encoded_bytes)
            
            print(f"File compressed successfully!")
            print(f"Original size: {os.path.getsize(input_file)} bytes")
            print(f"Compressed size: {os.path.getsize(output_file)} bytes")
            print(f"Compression ratio: {os.path.getsize(output_file) / os.path.getsize(input_file):.2%}")
            
            return True
            
        except Exception as e:
            print(f"Error compressing file: {e}")
            return False
    
    def decompress_file(self, input_file: str, output_file: str) -> bool:
        """Decompress a file using Huffman coding."""
        try:
            with open(input_file, 'rb') as f:
                # Read codes
                codes_length = int.from_bytes(f.read(4), 'big')
                codes_data = f.read(codes_length)
                codes_str = codes_data.decode('utf-8')
                self.reverse_codes = eval(codes_str)  # Note: eval is unsafe in production
                
                # Read encoded text
                encoded_length = int.from_bytes(f.read(4), 'big')
                encoded_bytes = f.read(encoded_length)
                encoded_text = bin(int.from_bytes(encoded_bytes, 'big'))[2:]
                
                # Pad with leading zeros if necessary
                while len(encoded_text) % 8 != 0:
                    encoded_text = '0' + encoded_text
            
            # Decode text
            decoded_text = ""
            current_code = ""
            
            for bit in encoded_text:
                current_code += bit
                if current_code in self.reverse_codes:
                    decoded_text += self.reverse_codes[current_code]
                    current_code = ""
            
            # Write decompressed file
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(decoded_text)
            
            print(f"File decompressed successfully!")
            return True
            
        except Exception as e:
            print(f"Error decompressing file: {e}")
            return False


def main():
    """Main function to demonstrate Huffman compression."""
    compressor = HuffmanCompressor()
    
    print("Huffman Compression Tool")
    print("=" * 30)
    
    while True:
        print("\nOptions:")
        print("1. Compress file")
        print("2. Decompress file")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == "1":
            input_file = input("Enter input file path: ").strip()
            output_file = input("Enter output file path: ").strip()
            
            if os.path.exists(input_file):
                compressor.compress_file(input_file, output_file)
            else:
                print("Input file not found!")
        
        elif choice == "2":
            input_file = input("Enter compressed file path: ").strip()
            output_file = input("Enter output file path: ").strip()
            
            if os.path.exists(input_file):
                compressor.decompress_file(input_file, output_file)
            else:
                print("Compressed file not found!")
        
        elif choice == "3":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
