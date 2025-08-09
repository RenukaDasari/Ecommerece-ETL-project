from etl.extract import extract_from_csv
from etl.transform import transform
from etl.load import load_to_postgres


def run_etl():#called function
    #step1:extract
    df_raw=extract_from_csv('Data\orders.csv')
    print("Data Extracted")
    print(df_raw)

    df_clean=transform(df_raw)
    print("Data Transformed")
    print(df_clean)

    df_load=load_to_postgres(df_clean)
    print("Data loading")
    print(df_load)

if __name__=="__main__":
    run_etl()    
