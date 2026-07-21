# performing a linear regression analysis on 5 year datasets by county to calculate percent change and r2 values for each county's change in death rate by year

import pandas as pd
from sklearn.linear_model import LinearRegression

def main():
    results = []
    df = pd.read_csv("C:\\Users\\bonbon\\Documents\\Data project\\countyyear.csv")
    #df['County FIPS'] = df['County FIPS'].str[1:4]
    print(df.groupby(['County FIPS']))
    for county, group in df.groupby('County FIPS'):
        X = group['Year'].to_numpy().reshape(-1,1)
        y = group['Death Ratio'].to_numpy()
        model = LinearRegression().fit(X, y)
        slope = model.coef_[0]
        intercept = model.intercept_
        if len(X) >= 3:
            r2 = model.score(X, y)
        else:
            r2 = 'Insufficient Data'
        pct_change = (y[-1] - y[0]) / y[0] * 100
        results.append({'County FIPS': county, 'Slope': slope, 'Intercept':intercept, 'R2':r2, "Percent Change":pct_change})
        
    results = pd.DataFrame(results)
    pop23 = pd.read_csv("C:\\Users\\bonbon\\Documents\\Data project\\pop23.csv")
    aggdata = pd.read_csv("C:\\Users\\bonbon\\Documents\\Data project\\2019-2023data.csv")
    joined1 = pd.merge(results, pop23, on='County FIPS')
    joined2 = pd.merge(joined1, aggdata, on='County FIPS')
    joined2.to_csv("C:\\Users\\bonbon\\Documents\\Data project\\5-year-results.csv", index=False)


if __name__ == "__main__":
    main()