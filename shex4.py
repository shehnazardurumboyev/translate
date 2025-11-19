from deep_translator import GoogleTranslator


til = input("qaysi tildan tarjima qilinsin? (masalan: en, uz, ru): ")
tarjima_tili = input("qaysi tilga tarjima qilinsin? (masalan: en, uz, ru): ")
matn = input("Tarjima qilinadigan matnni kiriting: ")

translator = GoogleTranslator(source=til, target=tarjima_tili).translate(text=matn)


print("\nTarjima natijasi")
print("Asl matn:", matn)
print("Tarjima:", translator)
