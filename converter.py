import os
import pdfplumber

pdf_path = os.path.join('static', 'slides.pdf')
output_folder = os.path.join('static', 'slides_imagens')

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

print("Convertendo paginas do PDF em imagens com pdfplumber... Aguarde.")

try:
    with pdfplumber.open(pdf_path) as pdf:
        for i, pagina in enumerate(pdf.pages):
            page_image = pagina.to_image(resolution=150)
            nome_imagem = f'slide_{i + 1}.png'
            caminho_salvar = os.path.join(output_folder, nome_imagem)
            # Salva o arquivo de imagem bruto de forma direta para burlar bloqueios do Windows
            page_image.original.save(caminho_salvar, format="PNG")
            print(f"Pagina {i + 1} convertida!")
    print("\n?? Sucesso absoluto! Todas as paginas viraram imagens direto na pasta.")
except Exception as e:
    print(f"\n? Erro ao converter: {e}")
    print("Verifique se o seu arquivo se chama realmente 'slides.pdf' e esta na pasta 'static'.")
