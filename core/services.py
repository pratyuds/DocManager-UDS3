from datetime import datetime
from core.file_manager import FileManager
from core.thumbnail import ThumbnailGenerator
from core.reader import PDFReader
from db.repository import DocumentRepository
from core.models import Document

class DocumentService:
    def __init__(self):
        self.file_manager = FileManager()
        self.thumbnail_generator = ThumbnailGenerator()
        self.reader = PDFReader()
        self.repo = DocumentRepository()

    def upload_document(self, uploaded_file, tags, description, lecture_date=None):

        # 1. Save the file
        file_path = self.file_manager.save_file(uploaded_file)
        
        # 2. Generate the thumbnail
        thumbnail_path = self.thumbnail_generator.generate_thumbnail(file_path)

        # 3. Get total pages
        total_pages = self.thumbnail_generator.total_page

        # 4. convert to images
        self.reader.convert_pdf_to_images(file_path)

        # 5. Create required variables
        # upload-date
        upload_date = datetime.now().strftime("%Y-%m-%d")

        # 6. save to db
        # name = uploaded_file.name,
        # path = file_path, 
        # thumbnail_path = thumbnail_path, 
        # tags = tags, 
        # description = description, 
        # upload_date = upload_date, 
        # lecture_date = lecture_date, 
        # total_pages = total_pages

        doc = Document(id = None,
                 name = uploaded_file.name,
                 path = file_path,
                 thumbnail_path = thumbnail_path,
                 tags = tags,
                 description = description,
                 upload_date = datetime.now().strftime("%Y-%m-%d"),
                 lecture_date = lecture_date,
                 total_pages = total_pages
                 )        

        self.repo.add_document((doc))


    def search_document(self, tag=None, date=None):
        return self.repo.search_document(tag,date)

    def get_all_documents(self):
        return self.repo.get_all_documents() 