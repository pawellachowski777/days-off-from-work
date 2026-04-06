import holidays
import matplotlib.pyplot as plt
import pandas as pd


def get_data():
    df_pl = pd.DataFrame()
    for year in range(2015, 2031):
        pl = holidays.country_holidays('PL', years=year)
        df_year = pd.DataFrame(list(pl.items()), columns=["date", "name"])
        df_year['year'] = year
        df_pl = pd.concat([df_pl, df_year])

    df_pl['date'] = pd.to_datetime(df_pl['date'])
    df_pl['day_of_week'] = df_pl['date'].dt.dayofweek + 1

    return df_pl


def calculate_free_day_score(df_pl):
    free_days_score = {
        1: 3,
        2: 2,
        3: 1,
        4: 2,
        5: 3,
        6: 1,
        7: 0
    }

    df_pl['free_day_score'] = df_pl['day_of_week'].map(free_days_score)
    return df_pl


def plot_data(df_pl):
    yearly_scores = df_pl.groupby('year')['free_day_score'].sum()
    ax = yearly_scores.plot(kind='bar', figsize=(10, 5))
    plt.xlabel('Year')
    plt.ylabel('Free Day Score')
    plt.title('Total Free Day Score per Year for Poland (PL)')

    # Add a horizontal line at the 2026 value
    if 2026 in yearly_scores.index:
        plt.axhline(yearly_scores.loc[2026], linestyle='--', color='red', label='2026')
        plt.legend()

    plt.tight_layout()
    plt.savefig('free_day_score.png')
    plt.show()


def main():
    df_pl = get_data()
    df_pl = calculate_free_day_score(df_pl)
    plot_data(df_pl)


if __name__ == "__main__":
    main()
