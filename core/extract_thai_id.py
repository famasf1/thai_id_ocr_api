from ThaiPersonalCardExtract import PersonalCard
from werkzeug.utils import secure_filename
import json, os, platform
import pytesseract as pt
import base64 as b64
import tempfile as tf

def check_tesseract():


    tesseract_res = pt.get_tesseract_version()

    return str(tesseract_res)



class ExtractThaiIdService:


    def __init__(self, file):
        self.file = file
        self.__tesseract_path = self.__get_tesseract_path()

    def reading_card_to_json(self):
        reader = PersonalCard(lang="mix", tesseract_cmd=self.__tesseract_path)
        # result = reader.extract_front_info(self.file) #temp_file.name
        # return json.dumps(result)
        temp_file = self.__save_and_get_temp_file()
        try:
            temp_file.close()
            result = reader.extract_front_info(temp_file.name) #temp_file.name
            result_dict = result._asdict()
            return json.dumps(result, ensure_ascii=False)
        finally:
            if os.path.exists(temp_file.name):
                os.unlink(temp_file.name)

    def __get_tesseract_path(self):
        env_path = os.getenv("TESSERACT_PATH")
        if env_path:
            return env_path
        if platform.system() == 'Windows':
            return r"C:\Program Files\Tesseract-OCR\tesseract.exe"
        else: 
            return '/usr/bin/tesseract'

    def __save_and_get_temp_file(self):
        file = self.file
        temp_file = tf.NamedTemporaryFile(delete=False, suffix=os.path.splitext(self.file.filename)[1])
        self.file.save(temp_file.name)

        return temp_file