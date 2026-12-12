import math
import streamlit as st

def main(): 
    prog = menu()
    st.write("---")
    if (prog == " Finalde kaç lazım?"):
        fkl()
    elif (prog == " Ortalama Hesaplayıcı"):
        ort()
    
def menu():
    st.title("FİNALDE KAÇ LAZIM")
    prog = st.radio("Program seçin:", [" Finalde kaç lazım?", " Ortalama Hesaplayıcı"])
    return prog

def fkl():
    st.subheader("Finalde kaç lazım?")
    oran = st.radio("Vize/final oranınız 40/60 mı? :", ["Evet", "Hayır"]).lower()
    if (oran == "evet"):
        vizekat = 40
        finalkat = 60
        digerkat = 0
    elif (oran == "hayır"):
        vizekat = st.number_input("Vizenin ders notuna oranı: %", min_value=0, max_value=100)
        finalkat = st.number_input("Finalin ders notuna oranı: %", min_value=0, max_value=100)
        digerkat = st.number_input("Sınav harici oran: %", min_value=0, max_value=100)

    vizenot = st.number_input("Vizede kaç aldın?:", min_value=0, max_value=100)
    digernot = 0
    if (oran == "hayır" and digerkat > 0):
        digernot = st.number_input("Sınav dışı aldığın not:", min_value=0, max_value=100)

    if st.button("Hesapla"):
        for donemnot in range(46, 101):
            finalnot = math.ceil((donemnot - 0.99 - (vizenot * vizekat / 100) - (digernot * digerkat / 100)) * 100 / finalkat)
            if (donemnot == 46):
                ddsinir = finalnot
            if (donemnot == 53):
                dcsinir = finalnot
            if (donemnot == 60):
                ccsinir = finalnot
            if (donemnot == 67):
                cbsinir = finalnot
            if (donemnot == 74):
                bbsinir = finalnot
            if (donemnot == 81):
                basinir = finalnot            
            if (donemnot == 88):
                aasinir = finalnot     

        tablo = []
        if (aasinir > 100):
            tablo.append({"Harf Notu": "AA", "Gerekli Final Notu": "Alınamaz"})
        elif (aasinir == 100):
            tablo.append({"Harf Notu": "AA", "Gerekli Final Notu": "100"})
        else:
            tablo.append({"Harf Notu": "AA", "Gerekli Final Notu": f"{max(0, aasinir)}-100"})

        if (basinir > 100):
            tablo.append({"Harf Notu": "BA", "Gerekli Final Notu": "Alınamaz"})
        elif (aasinir <= 0):
            tablo.append({"Harf Notu": "BA", "Gerekli Final Notu": "-"})
        elif (basinir == 100):
            tablo.append({"Harf Notu": "BA", "Gerekli Final Notu": "100"})
        else:
            tablo.append({"Harf Notu": "BA", "Gerekli Final Notu": f"{max(0, basinir)}-{min(aasinir-1, 100)}"})

        if (bbsinir > 100):
            tablo.append({"Harf Notu": "BB", "Gerekli Final Notu": "Alınamaz"})
        elif (basinir <= 0):
            tablo.append({"Harf Notu": "BB", "Gerekli Final Notu": "-"})
        elif (bbsinir == 100):
            tablo.append({"Harf Notu": "BB", "Gerekli Final Notu": "100"})
        else:
            tablo.append({"Harf Notu": "BB", "Gerekli Final Notu": f"{max(0, bbsinir)}-{min(basinir-1, 100)}"})

        if (cbsinir > 100):
            tablo.append({"Harf Notu": "CB", "Gerekli Final Notu": "Alınamaz"})
        elif (bbsinir <= 0):
            tablo.append({"Harf Notu": "CB", "Gerekli Final Notu": "-"})
        elif (cbsinir == 100):
            tablo.append({"Harf Notu": "CB", "Gerekli Final Notu": "100"})
        else:
            tablo.append({"Harf Notu": "CB", "Gerekli Final Notu": f"{max(0, cbsinir)}-{min(bbsinir-1, 100)}"})

        if (ccsinir > 100):
            tablo.append({"Harf Notu": "CC", "Gerekli Final Notu": "Alınamaz"})
        elif (cbsinir <= 0):
            tablo.append({"Harf Notu": "CC", "Gerekli Final Notu": "-"})
        elif (ccsinir == 100):
            tablo.append({"Harf Notu": "CC", "Gerekli Final Notu": "100"})
        else:
            tablo.append({"Harf Notu": "CC", "Gerekli Final Notu": f"{max(0, ccsinir)}-{min(cbsinir-1, 100)}"})

        if (dcsinir > 100):
            tablo.append({"Harf Notu": "DC", "Gerekli Final Notu": "Alınamaz"})
        elif (ccsinir <= 0):
            tablo.append({"Harf Notu": "DC", "Gerekli Final Notu": "-"})
        elif (dcsinir == 100):
            tablo.append({"Harf Notu": "DC", "Gerekli Final Notu": "100"})
        else:
            tablo.append({"Harf Notu": "DC", "Gerekli Final Notu": f"{max(0, dcsinir)}-{min(ccsinir-1, 100)}"})

        if (ddsinir > 100):
            tablo.append({"Harf Notu": "DD", "Gerekli Final Notu": "Alınamaz"})
        elif (dcsinir <= 0):
            tablo.append({"Harf Notu": "DD", "Gerekli Final Notu": "-"})
        elif (ddsinir == 100):
            tablo.append({"Harf Notu": "DD", "Gerekli Final Notu": "100"})
        else:
            tablo.append({"Harf Notu": "DD", "Gerekli Final Notu": f"{max(0, ddsinir)}-{min(dcsinir-1, 100)}"})

        if (ddsinir <= 0):
            tablo.append({"Harf Notu": "FD", "Gerekli Final Notu": "Alınamaz"})
        else:
            tablo.append({"Harf Notu": "FD", "Gerekli Final Notu": f"0-{min(ddsinir-1, 100)}"})

        st.table(tablo)

def ort():
    st.subheader("Ortalama Hesaplayıcı")
    kacders = int(st.number_input("Ders sayısı:", min_value=1, step=1))
    kreditoplam = 0
    toplampuan = 0
    dersnotdort=0

    for i in range(kacders):
        st.write(f"{i+1}.Ders")
        derskredi = st.number_input("Dersin kredisi:", min_value=0, key=f"kredi_{i}")
        dersnotharf = st.text_input("Dersin harf notu:", key=f"not_{i}").lower()
        if (dersnotharf == "aa"):
            dersnotdort = 4
        elif (dersnotharf == "ba"):
            dersnotdort = 3.5
        elif (dersnotharf == "bb"):
            dersnotdort = 3
        elif (dersnotharf == "cb"):
            dersnotdort = 2.5
        elif (dersnotharf == "cc"):
            dersnotdort = 2
        elif (dersnotharf == "dc"):
            dersnotdort = 1.5
        elif (dersnotharf == "dd"):
            dersnotdort = 1
        elif (dersnotharf == "fd"):
            dersnotdort = 0.5
        elif (dersnotharf == "ff"):
            dersnotdort = 0
        
        toplampuan += dersnotdort * derskredi
        kreditoplam += derskredi

    if st.button("Ortalamayı Hesapla"):
        if kreditoplam > 0:
            ortalama = toplampuan / kreditoplam
            st.subheader(f"\nOrtalamanız: {ortalama:.2f}")

main()

#  py -m streamlit run arayuz.py

