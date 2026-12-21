"""
Módulo: Manipulação de Arquivos Binários
Descrição:
    Desenvolver um programa em Python que execute as seguintes operações:
        1 - Carregar uma imagem simples do sistema de arquivos.
        2 - Converter a imagem em uma representação binária usando a biblioteca PIL (Python Imaging Library).
        3 - Exibir os dados binários da imagem.
        4 - Salvar esses dados em um arquivo binário.
        5 - Fazer uma cópia desse arquivo binário.
        6 - Manipular os dados do arquivo binário cópia (por exemplo, inverter os bytes, adicionar ruído etc.).
        7 - Carregar a imagem modificada a partir do arquivo binário e exibi-la para ver o efeito das manipulações.
"""

# 1. Importa a biblioteca Python Imaging Library | PIL | https://pypi.org/project/pillow/
from PIL import Image

# 2. Importa a biblioteca NumPy | https://numpy.org/doc/stable/user/whatisnumpy.html
import numpy as np


def main():
    """
    3. Leitura de arquivos do disco, usamos a função open(), através do módulo Image, da biblioteca PIL
        Parâmetro: O caminho do arquivo, utilizando Raw string 'r'.
    """
    original_image = Image.open(r"C:\Users\onthi\Downloads\hopper.jpg")
    original_image.show()

    # 4. Converte a imagem em dados binários
    image_data = np.array(original_image)
    binary_data = image_data.tobytes()

    # 5. Salva os dados binários em um arquivo
    with open("original_image.bin", "wb") as binary_file:
        binary_file.write(binary_data)

    # 6. Copia o arquivo binário
    with open("original_image.bin", "rb") as origin_file:
        data = origin_file.read()

    with open("copy_image.bin", "wb") as copy_file:
        copy_file.write(data)

    # 7. Manipulação dos dados do arquivo copy_file
    # Exemplo: Inverção de bytes
    with open("copy_image.bin", "rb") as file:
        data = bytearray(file.read())

    # inverte todos os bytes
    data_invert = data[::-1]

    with open("copy_image.bin", "wb") as file:
        file.write(data_invert)

    # Carrega e exibe a imagem manipulada
    modified_data = np.frombuffer(data_invert, dtype=np.uint8).reshape(image_data.shape)
    modified_image = Image.fromarray(modified_data)
    modified_image.show()


if __name__ == "__main__":
    main()
