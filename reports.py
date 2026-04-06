def report_by_period(df, start, end):
    filtered = df[(df['date'] >= start) & (df['date'] <= end)]

    return {
        "Сумма": filtered['total'].sum(),
        "Среднее": filtered['total'].mean(),
        "Количество": len(filtered)
    }

def export_csv(df):
    df.to_csv("report.csv", index=False)

def export_excel(df):
    df.to_excel("report.xlsx", index=False)