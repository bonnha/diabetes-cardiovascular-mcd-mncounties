# all causes of death are cardiovascular disease and diabetes mellitus on the MCD list. they are not differentiated

import pandas as pd

def main():
    mcd = pd.read_csv("C:\\Users\\bonbon\\Documents\\Data project\\MCD2.csv", skipfooter=80)
    mcd = mcd.drop(columns=['Notes', 'County', 'Year Code', 'Sex', 'Five-Year Age Groups'])
    mcd = mcd.rename(columns={'Sex Code':'Sex', 'Five-Year Age Groups Code':'Five-Year Age Groups', 'County Code':'County FIPS'})
    mcd['FIPS-year'] = mcd['County FIPS'].astype(str) + mcd['Year'].astype(str)
    mcd['FIPS-year'] = "\'" + mcd['FIPS-year'].str[2:] + "\'"
    mcd.to_csv("C:\\Users\\bonbon\\Documents\\Data project\\indexedMCD-cardiovascular-diabetes.csv", index=False)

if __name__ == "__main__":
    main()