def leap_years(years):
    for i in range(len(years)):
        if (years[i] % 100 == 0 and years[i] % 400 == 0) or (years[i] % 100 != 0 and years[i] % 4 == 0):
            print(years[i])

years = [2000, 2003, 2024, 2016, 1999, 1976, 1988]
leap_years(years)


 
