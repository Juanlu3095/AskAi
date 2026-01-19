from decouple import config
from services.file_service import FileService

print(config('NAME'))
content = FileService().ReadFile('prompt.txt')
print(content) # Se ejecuta desde el directorio raíz cuando hacemos python src/main.py