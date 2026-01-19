class FileService:

    @staticmethod
    def ReadFile(file: str):
        f = open(file, 'r')
        content = f.read()
        f.close()
        return content

