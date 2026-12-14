import argparse
from pathlib import Path
import pandas as pd
from bs4 import BeautifulSoup


def temizle(df):
    df = df.copy()
    df['Yorum'] = df['Yorum'].astype('string').map(
        lambda x: BeautifulSoup(x, 'html.parser').get_text(' ') if pd.notna(x) else x
    ).astype('string').str.replace(r'\s+', ' ', regex=True).str.strip()
    df['Puan'] = pd.to_numeric(df['Puan'].astype('string').str.replace(r'\s*/\s*5\s*$', '', regex=True).str.strip(), errors='coerce')
    df = df.dropna(subset=['Puan', 'Yorum'])
    df = df.loc[df['Puan'].between(1, 5) & df['Yorum'].ne(''), ['Yorum', 'Puan']].reset_index(drop=True)
    return df


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('dosya', nargs='?', default='yorumlar.html')
    parser.add_argument('--ornek', action='store_true')
    args = parser.parse_args()
    if args.ornek:
        df = pd.DataFrame({'Yorum': ['  <b>Guzel</b>   urun  ', '  Ornek yorum ', 'Puan eksik', '<i>Begendim</i>'], 'Puan': ['5/5', 4, None, 3]})
        cikti = 'ornek_temiz_yorumlar.csv'
    else:
        yol = Path(args.dosya)
        if not yol.exists():
            parser.error('Onceki projeden yorumlar.html dosyasini olusturun veya --ornek ile test edin.')
        if yol.suffix.lower() == '.csv':
            df = pd.read_csv(yol)
        else:
            df = pd.read_html(str(yol))[0]
        cikti = 'temiz_yorumlar.csv'
    sonuc = temizle(df)
    sonuc.to_csv(cikti, index=False, encoding='utf-8-sig')
    print(f'Ham satir: {len(df)} | Temiz satir: {len(sonuc)}')
    print(sonuc.to_string(index=False))
    print('Kaydedildi:', cikti)


if __name__ == '__main__':
    main()
