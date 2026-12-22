import time

from batch_extractor import run_batch
from entity_resolver import run_entity_resolution
from knowledge_validator_v2 import run_validation
from graph_builder import run_graph_builder


def main():

    start_time = time.perf_counter()

    print("==========================================")
    print(" GOVERNMENT SCHEME KNOWLEDGE GRAPH BUILD")
    print("==========================================")

    print("\nSTAGE 1: Batch semantic extraction")

    run_batch()

    print("\nSTAGE 2: Entity resolution")

    run_entity_resolution()

    print("\nSTAGE 3: Knowledge validation")

    run_validation()

    print("\nSTAGE 4: Neo4j graph construction")

    run_graph_builder()

    elapsed = time.perf_counter() - start_time

    print("\n==========================================")
    print(" KNOWLEDGE GRAPH BUILD COMPLETED")
    print("==========================================")

    print(f"Total execution time: {elapsed:.2f} seconds")
    print(f"Total execution time: {elapsed / 60:.2f} minutes")


if __name__ == "__main__":
    main()