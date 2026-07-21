# filtering population to just get 2023 population

import pandas as pd

def main():
    df = pd.read_csv("C:\\Users\\bonbon\\Documents\\Data project\\Population by Age and Sex - US, States, Counties.csv")
    #df = df.drop(columns=["Population 0-4","Population 5-17","Population 18-24","Population 25-44","Population 45-64","Population 65+","Population Under 18","Population 18-54","Population 55+","Male Population","Female Population",'Statefips','Countyfips','Description'])
    df = df.rename(columns={'Sex Code':'Sex', 'Five-Year Age Groups Code':'Five-Year Age Groups', 'County Code':'County FIPS'})
    """df = df[df['IBRC_Geo_ID'] >= 27001]
    df = df[df['IBRC_Geo_ID'] <= 27173]
    df = df[df['Year'].isin([2019,2020,2021,2022,2023])]
    #df = df[df["Countyfips"] != 0]
    df = df.rename(columns={'IBRC_Geo_ID':'County FIPS'})
    df['FIPS-year'] = df['County FIPS'].astype(str) + df['Year'].astype(str)
    df['FIPS-year'] = "\'" + df['FIPS-year'].str[2:] + "\'"
    df.to_csv("C:\\Users\\bonbon\\Documents\\Data project\\indexedpop-county-year.csv", index=False)"""
    df = df[df['IBRC_Geo_ID'] >= 27001]
    df = df[df['IBRC_Geo_ID'] <= 27173]
    df = df[df['Year'].isin([2023])]
    df = df.drop(columns=["Population 0-4","Population 5-17","Population 18-24","Population 25-44","Population 45-64","Population 65+","Population Under 18","Population 18-54","Population 55+","Male Population","Female Population",'Statefips','Countyfips','Description', 'Year'])
    #df = df[df["Countyfips"] != 0]
    df = df.rename(columns={'IBRC_Geo_ID':'County FIPS'})
    #df['FIPS-year'] = df['County FIPS'].astype(str) + df['Year'].astype(str)
    #df['FIPS-year'] = "\'" + df['FIPS-year'].str[2:] + "\'"
    df['County FIPS'] = "\'" + df['County FIPS'].astype(str).str[2:] + "\'"
    df.to_csv("C:\\Users\\bonbon\\Documents\\Data project\\pop23.csv", index=False)

if __name__ == "__main__":
    main()