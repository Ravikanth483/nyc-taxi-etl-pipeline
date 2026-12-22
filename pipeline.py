"""Run the whole pipeline: python3 pipeline.py"""
import time

from src import extract, transform, quality_checks, load, analyze

if __name__ == "__main__":
    start = time.time()
    for step in [extract, transform, quality_checks, load, analyze]:
        step.run()
    print(f"\nPipeline finished in {time.time() - start:.0f} seconds")
