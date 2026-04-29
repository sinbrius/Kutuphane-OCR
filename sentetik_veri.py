import os
import random
from PIL import Image,ImageDraw,ImageFont
import numpy as np
import cv2


if not os.path.exists('egitim_verisi'):
    os.makedirs('egitim_verisi')

def perspektif_ekle_belirgin(image):
    img_array = np.array(image)
    rows, cols = img_array.shape
    
    # Kayma miktarını 25-35 arasına çekiyoruz (Daha belirgin yan bakış)
    kayma = random.randint(25, 35) 
    
    pts1 = np.float32([[0, 0], [cols, 0], [0, rows], [cols, rows]])
    
    # Sağdan mı soldan mı yamulacağına karar ver
    if random.random() > 0.5:
        # Üst tarafı daralt (Yukarıdan bakış gibi)
        pts2 = np.float32([[kayma, 0], [cols-kayma, 0], [0, rows], [cols, rows]])
    else:
        # Yan tarafları daralt (Tam yandan bakış)
        pts2 = np.float32([[0, kayma], [cols, 0], [0, rows-kayma], [cols, rows]])
        
    M = cv2.getPerspectiveTransform(pts1, pts2)
    # borderValue=255 yaparak arka planın beyaz kalmasını sağlıyoruz
    img_array = cv2.warpPerspective(img_array, M, (cols, rows), borderValue=255)
    
    return Image.fromarray(img_array)

def gurultu_ekle(image):
    # PIL imajını OpenCV formatına (numpy) çevir
    img_array = np.array(image)
    
    # 1. Hafif Bulanıklık (Blur)
    if random.random() > 0.2:
        k_size = random.choice([3, 5])
        img_array = cv2.GaussianBlur(img_array, (k_size, k_size), 0)
    
    # 2. Rastgele Döndürme (1-3 derece)
    # PIL'de yapmak daha kolaydır
    image = Image.fromarray(img_array)
    if random.random() > 0.5:
        aci = random.uniform(-3, 3)
        image = image.rotate(aci, expand=False, fillcolor=255)
        
    return image


def etiket_uretim(miktar):
    font_yolu='arial.bat'

    for i in range(miktar):
        ana_kod="".join(random.choices("ABCÇDEFGHIİJKLMNOÖPRSŞTUÜVYZ", k=2))
        sayi_1=random.randint(0,10000)
        cutter="." + random.choice("ABCÇDEFGHIİJKLMNOÖPRSŞTUÜVYZ") + str(random.randint(10, 99))
        cutter2 = ""
        if random.random() > 0.5:
            cutter2 = random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") + str(random.randint(10, 99))
        
        yil = str(random.randint(1950, 2026))

        satirlar = [ana_kod, str(sayi_1), cutter]
        if cutter2: satirlar.append(cutter2)
        satirlar.append(yil)
        
        tam_metin = "\n".join(satirlar)

        img = Image.new('L', (150, 250), color=255)
        d = ImageDraw.Draw(img)

        try:
            font = ImageFont.truetype("arial.ttf", 28)
        except:
            font = ImageFont.load_default()

        d.multiline_text((20,20),tam_metin,fill=0,font=font,spacing=5,)

        label = tam_metin.replace("\n", "_").replace(".", "")
        img=gurultu_ekle(img)
        img=perspektif_ekle_belirgin(img)
        img.save(f'egitim_verisi/{label}_{i}.png')

print("🚀 Akıllı üretim başladı...")
etiket_uretim(5000) # İlk etapta 500 tane üretelim
print("✅ İşlem tamam. 'egitim_verisi' klasörünü kontrol et!")