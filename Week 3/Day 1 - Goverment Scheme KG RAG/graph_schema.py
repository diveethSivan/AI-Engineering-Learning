from neo4j_connection import Neo4jConnection


CONSTRAINTS = [
    """
    CREATE CONSTRAINT scheme_id_unique IF NOT EXISTS
    FOR (n:Scheme)
    REQUIRE n.scheme_id IS UNIQUE
    """,
    """
    CREATE CONSTRAINT department_name_unique IF NOT EXISTS
    FOR (n:Department)
    REQUIRE n.name IS UNIQUE
    """,
    """
    CREATE CONSTRAINT beneficiary_name_unique IF NOT EXISTS
    FOR (n:Beneficiary)
    REQUIRE n.name IS UNIQUE
    """,
    """
    CREATE CONSTRAINT benefit_type_name_unique IF NOT EXISTS
    FOR (n:BenefitType)
    REQUIRE n.name IS UNIQUE
    """,
    """
    CREATE CONSTRAINT crop_name_unique IF NOT EXISTS
    FOR (n:Crop)
    REQUIRE n.name IS UNIQUE
    """,
    """
    CREATE CONSTRAINT district_name_unique IF NOT EXISTS
    FOR (n:District)
    REQUIRE n.name IS UNIQUE
    """,
    """
    CREATE CONSTRAINT authority_id_unique IF NOT EXISTS
    FOR (n:Authority)
    REQUIRE n.authority_id IS UNIQUE
    """,
    """
    CREATE CONSTRAINT sector_name_unique IF NOT EXISTS
    FOR (n:Sector)
    REQUIRE n.name IS UNIQUE
    """,
    """
    CREATE CONSTRAINT state_name_unique IF NOT EXISTS
    FOR (n:State)
    REQUIRE n.name IS UNIQUE
    """
]


def create_constraints(connection):

    print("\nCreating Knowledge Graph constraints...\n")

    for query in CONSTRAINTS:

        connection.execute_query(query)

        constraint_name = query.split()[2]

        print(f"Constraint ensured: {constraint_name}")


def verify_constraints(connection):

    query = """
    SHOW CONSTRAINTS
    YIELD name, type, labelsOrTypes, properties
    RETURN name, type, labelsOrTypes, properties
    ORDER BY name
    """

    results = connection.execute_query(query)

    print("\n========== DATABASE CONSTRAINTS ==========\n")

    for constraint in results:

        print(
            f"{constraint['name']} | "
            f"{constraint['labelsOrTypes']} | "
            f"{constraint['properties']}"
        )

    expected_names = {
        query.split()[2] for query in CONSTRAINTS
    }

    actual_names = {
        constraint["name"] for constraint in results
    }

    missing = expected_names - actual_names

    if missing:
        raise RuntimeError(
            f"Missing constraints: {sorted(missing)}"
        )

    print(f"\nTotal database constraints: {len(results)}")
    print("All expected constraint names verified.")


def main():

    connection = None

    try:

        connection = Neo4jConnection()

        connection.verify_connection()

        create_constraints(connection)

        verify_constraints(connection)

        print("\nGraph schema initialized successfully.")

    except Exception as error:

        print("Graph Schema Error:", error)
        raise

    finally:

        if connection is not None:
            connection.close()


if __name__ == "__main__":
    main()