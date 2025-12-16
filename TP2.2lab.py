import urllib.request
import urllib.error


class MyFile:
    def __init__(self, path, mode):
        self.path = path
        self.mode = mode

    def read(self):
        if self.mode != 'read':
            raise ValueError("Только режим 'read' поддерживает чтение файла")

        try:
            with open(self.path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            raise FileNotFoundError(f"Файл '{self.path}' не найден")
        except:
            raise IOError(f"Ошибка при чтении файла '{self.path}'")

    def write(self, text):
        if self.mode not in ['write', 'append']:
            raise ValueError("Только режимы 'write' и 'append' поддерживают запись")

        try:
            mode = 'w' if self.mode == 'write' else 'a'
            with open(self.path, mode, encoding='utf-8') as f:
                f.write(text)
        except:
            raise IOError(f"Ошибка при записи в файл '{self.path}'")

    def read_url(self):
        if self.mode != 'url':
            raise ValueError("Только режим 'url' поддерживает чтение URL")

        try:
            with urllib.request.urlopen(self.path) as response:
                return response.read().decode('utf-8')
        except urllib.error.URLError:
            raise ConnectionError(f"Не удалось подключиться к URL '{self.path}'")
        except:
            raise IOError(f"Ошибка при чтении URL '{self.path}'")

    def count_urls(self):
        content = self.read_url()
        count = 0
        pos = 0
        while True:
            pos = content.find('http', pos)
            if pos == -1:
                break
            count += 1
            pos += 1
        return count

    def write_url(self, filepath):
        content = self.read_url()
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
        except:
            raise IOError(f"Ошибка при записи в файл '{filepath}'")


# Примеры использования
if __name__ == "__main__":
    # Чтение файла
    try:
        file = MyFile("text.txt", "read")
        text = file.read()
        print(text)
    except Exception as e:
        print(f"Ошибка: {e}")

    # Запись в файл
    try:
        file = MyFile("text.txt", "write")
        file.write("привет!")
    except Exception as e:
        print(f"Ошибка: {e}")

    # Добавление в файл
    try:
        file = MyFile("text.txt", "append")
        file.write("еще текст")
    except Exception as e:
        print(f"Ошибка: {e}")

    # Работа с URL
    try:
        file = MyFile("https://example.com", "url")
        text = file.read_url()
        print(text[:200])

        count = file.count_urls()
        print(f"URL на странице: {count}")

        file.write_url("page.txt")
    except Exception as e:
        print(f"Ошибка: {e}")