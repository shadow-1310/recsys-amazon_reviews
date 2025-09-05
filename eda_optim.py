import gzip
import json
from tqdm import tqdm
from concurrent.futures import ThreadPoolExecutor, as_completed

def parse_line(line):
    """Parse a single JSON line and extract the ASIN."""
    try:
        obj = json.loads(line)
        return obj.get("asin")
    except json.JSONDecodeError:
        return None

def parse_file_multithreaded(path, max_workers=8, chunk_size=10_000):
    """Parse a gzipped JSON file with multiple threads."""
    asin_set = set()

    with gzip.open(path, 'rt') as f, ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = []
        chunk = []

        for line in f:
            chunk.append(line)
            if len(chunk) >= chunk_size:
                # Submit a batch to thread pool
                futures.append(executor.submit(process_chunk, chunk))
                chunk = []

        # Submit the last chunk
        if chunk:
            futures.append(executor.submit(process_chunk, chunk))

        # Collect results
        for future in tqdm(as_completed(futures), total=len(futures), desc="Processing"):
            asin_set.update(future.result())

    return asin_set

def process_chunk(lines):
    """Process a batch of lines."""
    result = set()
    for line in lines:
        asin = parse_line(line)
        if asin:
            result.add(asin)
    return result

# Paths
path_reviews = "/mnt/storage/data/recsys_data/amazon_reviews/All_Amazon_Review_5.json.gz"

# Run
asin_set = parse_file_multithreaded(path_reviews, max_workers=8, chunk_size=10_000)

print(f"Total Unique ASINs: {len(asin_set)}")

