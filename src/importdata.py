import os
import shutil
import kagglehub

# 1. Defina a pasta específica onde você quer salvar o dataset
# Exemplo para Windows: "C:/MeusDados/lfw-dataset"
# Exemplo para Linux/Mac: "/home/usuario/MeusDados/lfw-dataset"
pasta_destino = "C:\\projetos2026\\facenet-from-scratch\\data\\raw"

# 2. Faz o download do dataset (ele vai para o cache padrão do kagglehub)
path_origem = kagglehub.dataset_download("jessicali9530/lfw-dataset")
print("Download concluído no cache:", path_origem)

# 3. Garante que a sua pasta de destino existe
os.makedirs(pasta_destino, exist_ok=True)

# 4. Move os arquivos para a pasta específica
# Se preferir apenas copiar e manter o cache original, mude para: shutil.copytree(path_origem, pasta_destino, dirs_exist_ok=True)
shutil.move(path_origem, pasta_destino)

print("Dataset movido com sucesso para:", pasta_destino)
