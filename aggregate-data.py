# grouping data by county and year and calculating death to population ratios

import pandas as pd

def main():
    df = pd.read_csv("C:\\Users\\bonbon\\Documents\\Data project\\single-MCD-pop.csv")
    
    countyyear = df.groupby(['County FIPS', 'Year', 'Total Population'])['Deaths'].sum().reset_index()
    #countyyear['Death Ratio'] = round(countyyear['Deaths'] / countyyear['Total Population'],8)
    #countyyear.to_csv("C:\\Users\\bonbon\\Documents\\Data project\\countyyear.csv", index=False)
    """
    d2019 = countyyear[countyyear['Year'] == 2019]
    d2019.to_csv("C:\\Users\\bonbon\\Documents\\Data project\\2019data.csv", index=False)
    d2020 = countyyear[countyyear['Year'] == 2020]
    d2020.to_csv("C:\\Users\\bonbon\\Documents\\Data project\\2020data.csv", index=False)
    d2021 = countyyear[countyyear['Year'] == 2021]
    d2021.to_csv("C:\\Users\\bonbon\\Documents\\Data project\\2021data.csv", index=False)
    d2022 = countyyear[countyyear['Year'] == 2022]
    d2022.to_csv("C:\\Users\\bonbon\\Documents\\Data project\\2022data.csv", index=False)
    d2023 = countyyear[countyyear['Year'] == 2023]
    d2023.to_csv("C:\\Users\\bonbon\\Documents\\Data project\\2023data.csv", index=False)
    """
    aggrdeaths = countyyear.groupby(['County FIPS'])['Deaths'].sum().reset_index()
    #['Death Ratio'].mean()
    aggrratio = countyyear.groupby(['County FIPS'])['Death Ratio'].mean().reset_index()
    aggr = pd.merge(aggrdeaths, aggrratio, on=['County FIPS'])
    aggr = aggr.rename(columns={'Death Ratio':'Mean Annual Death Ratio'})
    aggr['Mean Annual Death Ratio'] = round(aggr['Mean Annual Death Ratio'],8)
    aggr.to_csv("C:\\Users\\bonbon\\Documents\\Data project\\2019-2023data.csv", index=False)

if __name__ == "__main__":
    main()