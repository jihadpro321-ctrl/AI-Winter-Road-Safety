import csv
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

FEATURES = ['air_temperature', 'road_temperature', 'humidity', 'precipitation', 'wind_speed']

def main():
    with Path(__file__).with_name('road_data.csv').open(newline='') as f:
        rows = list(csv.DictReader(f))
    X = [[float(row[k]) for k in FEATURES] for row in rows]
    y = [row['risk'] for row in rows]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    print('AI Winter Road Safety Assistant')
    print(f'Synthetic test accuracy: {accuracy_score(y_test, model.predict(X_test)):.1%}')
    print('Educational demo only. Never use to decide whether a road is safe.')
    prompts = [('Air temperature (C)', -30, 10), ('Road temperature (C)', -35, 15), ('Humidity (%)', 20, 100), ('Precipitation (mm/h)', 0, 10), ('Wind speed (m/s)', 0, 25)]
    values = []
    for label, low, high in prompts:
        while True:
            try:
                value = float(input(f'{label} [{low} to {high}]: '))
                if low <= value <= high:
                    values.append(value)
                    break
            except ValueError:
                pass
            print('Enter a number within the displayed range.')
    risk = model.predict([values])[0]
    print('Simulated hazard category:', risk.upper())
    print('Check official road warnings and actual conditions. Low risk does not mean safe.')

if __name__ == '__main__':
    main()
