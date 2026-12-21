from pypdf import PdfReader, PdfWriter


# 1. Ler / Extrair o texto
reader = PdfReader(r"C:\Users\onthi\Downloads\violent-crime-FBI.pdf")

# 2. Conta o número de páginas
numPages = len(reader.pages)
print(f"Páginas: {numPages}")

# 3. Extrai uma imagem da página
page = reader.pages[2]

if not page.images:
    print('Nenhuma imagem encontrada na página ${page.page_number}.')
else:
    for i, image_file_object in enumerate(page.images):
        filename = f"out-image-{i}{image_file_object.name}"
        image_file_object.image.save(filename)
        print(f"Imagem salva: {filename}")

# Exibe a última imagem extraída (usando .image)
image_file_object.image.show()
