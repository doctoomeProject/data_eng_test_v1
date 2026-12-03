from src.extract import run_extract
from src.transform import run_transform
from src.load import run_load

def main():
    print("--- Starting Extract phase ---")
    run_extract()
    print("--- Starting Transform phase ---")
    df_transformed = run_transform()
    print("--- Starting Load phase ---")
    run_load(df_transformed)
    print("--- Pipeline Complete ---")

if __name__ == "__main__":
    main()
