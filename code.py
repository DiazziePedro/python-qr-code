#Abra a pasta e instale a bibloteca
#pip install qrcode[pil]
import qrcode

#entrada do usuário
link=input("Link ou texto para QrCode:")

#Criando o qrcode
qr = code.QrCode(
version=1, #tamanho do qrcode
error_correction=qrcode.constants.ERROR_CORRECT_L,
box_size=10, #tamanho de cada quadrado
border=4, #espessura
)


qr.add_data(link)
qr.make(fit=True)

#criar a imagem
img = qr.make_image(fill_collor="black", back_color="White")

#salvar o arquivo
img.save("qrcode.png")

print("QR Code gerado; 'qrcode.png'")