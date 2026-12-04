import json
import csv
from tkinter import Tk
from tkinter.filedialog import askopenfilename

# Menampilkan dialog untuk memilih file
Tk().withdraw()  # Untuk menyembunyikan jendela utama Tkinter
file_path = askopenfilename(title="Pilih file JSON", filetypes=[("JSON Files", "*.json")])

# Jika file telah dipilih
if file_path:
    # Baca file JSON yang dipilih
    with open(file_path, 'r') as f:
        data = json.load(f)

    # Pilih bagian 'data' yang mengandung frame data
    frames = data['data']

    # Menyimpan file CSV hasil konversi
    output_file = file_path.replace('.json', '.csv')  # Nama file CSV berdasarkan nama file JSON
    with open(output_file, mode='w', newline='') as csv_file:
        csv_writer = csv.writer(csv_file)
        
        # Tulis header CSV
        header = ['frameNum', 'timestamp', 'pointX', 'pointY', 'pointZ', 'doppler', 'snr']
        csv_writer.writerow(header)
        
        # Loop melalui setiap frame dan tulis data ke CSV
        for frame in frames:
            frame_num = frame['frameData']['frameNum']
            timestamp = frame['timestamp']
            point_cloud = frame['frameData']['pointCloud']
            
            for point in point_cloud:
                row = [frame_num, timestamp] + point
                csv_writer.writerow(row)
    
    print(f"File CSV berhasil disimpan sebagai {output_file}")

else:
    print("Tidak ada file yang dipilih.")
