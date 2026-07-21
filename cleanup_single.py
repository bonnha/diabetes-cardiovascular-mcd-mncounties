# dropping unnecessary data from the population and death .csv files and joining them together based on year and FIPS

import pandas as pd

def main():
    population = pd.read_csv("C:\\Users\\bonbon\\Documents\\Data project\\Population by Age and Sex - US, States, Counties.csv")
    population = population.drop(columns=["Population 0-4","Population 5-17","Population 18-24","Population 25-44","Population 45-64","Population 65+","Population Under 18","Population 18-54","Population 55+","Male Population","Female Population",'Statefips','Countyfips','Description'])
    population = population.rename(columns={'Sex Code':'Sex', 'Five-Year Age Groups Code':'Five-Year Age Groups', 'County Code':'County FIPS'})
    population = population[population['IBRC_Geo_ID'] >= 27001]
    population = population[population['IBRC_Geo_ID'] <= 27173]
    population = population[population['Year'].isin([2019,2020,2021,2022,2023])]
    #population = population[population["Countyfips"] != 0]
    population = population.rename(columns={'IBRC_Geo_ID':'County FIPS'})
    #population['FIPS-year'] = population['County FIPS'].astype(str) + population['Year'].astype(str)
    population['County FIPS'] = "\'" + population['County FIPS'].astype(str).str[2:] + "\'"
    #population.to_csv("C:\\Users\\bonbon\\Documents\\Data project\\indexedpop-county-year.csv", index=False)
    
    mcd = pd.read_csv("C:\\Users\\bonbon\\Documents\\Data project\\MCD2.csv", skipfooter=80)
    mcd = mcd.drop(columns=['Notes', 'County', 'Year Code', 'Sex', 'Five-Year Age Groups'])
    mcd = mcd.rename(columns={'Sex Code':'Sex', 'Five-Year Age Groups Code':'Five-Year Age Groups', 'County Code':'County FIPS'})
    #mcd['FIPS-year'] = mcd['County FIPS'].astype(str) + mcd['Year'].astype(str)
    mcd['County FIPS'] = "\'" + mcd['County FIPS'].astype(str).str[2:] + "\'"

    df = pd.merge(mcd, population, on=['County FIPS', 'Year'],how='left')
    df['Death Ratio'] = round(df['Deaths'] / df['Total Population'], 8)
    df.to_csv("C:\\Users\\bonbon\\Documents\\Data project\\single-MCD-pop.csv", index=False)

if __name__ == "__main__":
    main()