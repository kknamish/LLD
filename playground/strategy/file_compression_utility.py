"""
Requirements:
1. Support Multiple Compression types: ZIP Compression, GZIP Compression, BZIP2 Compression
2. Common Interface
3. User selects compression type during run time
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
import random

@dataclass
class CompressionResult:
    original_size: int
    compressed_size: int
    output_path: str
    algorithm: str

# Strategy Interface
class Compression(ABC):

    @abstractmethod
    def compress(self, file_path: str) -> CompressionResult:
        pass

# Concrete Strategies implementation
class ZIPCompression(Compression):

    def compress(self, file_path) -> CompressionResult:
        return CompressionResult(
            original_size=random.randint(50, 100),
            compressed_size=random.randint(1, 49),
            output_path='./output',
            algorithm='zip'
        )

class GZIPCompression(Compression):

    def compress(self, file_path) -> CompressionResult:
        return CompressionResult(
            original_size=random.randint(50, 100),
            compressed_size=random.randint(1, 49),
            output_path='./output',
            algorithm='gzip'
        )

class BZIP2Compression(Compression):

    def compress(self, file_path) -> CompressionResult:
        return CompressionResult(
            original_size=random.randint(50, 100),
            compressed_size=random.randint(1, 49),
            output_path='./output',
            algorithm='bzip2'
        )

class CompressionEngine:

    def __init__(self):
        self._compression_strategies = {}
        self._compression = None

    def register(self, compression_name: str, compression: Compression):
        if compression_name in self._compression_strategies:
            raise ValueError(f'Compression: {compression_name} already exists.')

        if not isinstance(compression, Compression):
            raise ValueError(f'Compression is not of the required type.')

        self._compression_strategies[compression_name] = compression

    def set_compression(self, compression_name: str):
        compression = self._compression_strategies.get(compression_name)

        if compression is None:
            raise ValueError(f'Compression: {compression_name} does not exist.')

        self._compression = compression

    def compress(self, file_path: str) -> CompressionResult:
        if self._compression is None:
            raise RuntimeError('No compression strategy selected.')
        
        return self._compression.compress(file_path)

zip = ZIPCompression()
gzip = GZIPCompression()
bzip2 = BZIP2Compression()

c = CompressionEngine()

c.register('zip', zip)
c.register('gzip', gzip)
c.register('bzip2', bzip2)

c.set_compression('invalid')

result = c.compress('./smaple.txt')
print(result)