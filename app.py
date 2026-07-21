import os 
import time 
from flask import Flask ,request,jsonify 
import psycopg2 

app=Flask(__name__)

def get_db_connection():
    db_host = os.environ.get('DB_HOST', 'db')
    
    while True:
        try:
            conn = psycopg2.connect(
                host=db_host,
                database='testdb',
                user='postgres',
                password='123'
            )
            return conn
        except psycopg2.OperationalError:
            print("Veritabanı henüz hazır değil, 2 saniye bekleniyor...")
            time.sleep(2)


   
def init_db():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS notlar (
            id SERIAL PRIMARY KEY,
            icerik TEXT NOT NULL
        );
    ''')
    conn.commit()
    cur.close()
    conn.close()
    print("-> Veritabanı ve 'notlar' tablosu hazır!")

@app.route('/ekle', methods=['POST'])
def veri_ekle():
    data = request.get_json()
    icerik = data.get('icerik')
    
    if not icerik:
        return jsonify({'hata': 'icerik alani bos olamaz'}), 400

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO notlar (icerik) VALUES (%s) RETURNING id, icerik;', (icerik,))
    yeni_veri = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({'mesaj': 'Veri kaydedildi!', 'veri': {'id': yeni_veri[0], 'icerik': yeni_veri[1]}})


@app.route('/listele', methods=['GET'])
def veri_listele():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT id, icerik FROM notlar;')
    notlar = cur.fetchall()
    cur.close()
    conn.close()

    liste = [{'id': row[0], 'icerik': row[1]} for row in notlar]
    return jsonify(liste), 200

if __name__ == '__main__':
    init_db() 
    app.run(host='0.0.0.0', port=5000)