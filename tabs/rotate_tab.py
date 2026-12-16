import pypdf
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *

class RotateTab(QWidget):
  def __init__(self, parent=None):
    super().__init__(parent)
    self.setupUI()

  def setupUI(self):
    rotateLayout = QVBoxLayout(self)
    self.btn = QPushButton("Select Files") # Creates the button
    self.btn.clicked.connect(self.getFile) # Assigns logic to button
    rotateLayout.addWidget(self.btn) # Adds the button to the layout

    # Lists files selected
    self.listWidget = QListWidget()
    rotateLayout.addWidget(self.listWidget)
    

    # A widget to hold radio buttons for how much to rotate the pages
    # Main widget for whole thing
    anglesWidget = QWidget()
    anglesLayout = QVBoxLayout(anglesWidget) #vertical box layout for instructions on top of buttons
    anglesLayout.addWidget(QLabel("Clockwise Rotation angle"))
    anglesSubLayout = QHBoxLayout()
    self.radioBtn90 = QRadioButton("90")
    self.radioBtn180 = QRadioButton("180")
    self.radioBtn270 = QRadioButton("270")

    # Button group for button management
    self.buttonGroup = QButtonGroup(self)
    self.buttonGroup.addButton(self.radioBtn90, id=90)
    self.buttonGroup.addButton(self.radioBtn180, id=180)
    self.buttonGroup.addButton(self.radioBtn270, id=270)
    
    anglesSubLayout.addWidget(self.radioBtn90)
    anglesSubLayout.addWidget(self.radioBtn180)
    anglesSubLayout.addWidget(self.radioBtn270)
    anglesLayout.addLayout(anglesSubLayout)
    anglesLayout.setContentsMargins(0, 0, 0, 0) # Remove extra margins
    rotateLayout.addWidget(anglesWidget)

    # Rotate PDF button
    self.splitBtn = QPushButton("Rotate PDF(s)")
    self.splitBtn.clicked.connect(self.rotatePDFs)
    rotateLayout.addWidget(self.splitBtn)
    self.setLayout(rotateLayout)

  def getFile(self):
    # Open dialog and have the user select files
    fileNames,_ = QFileDialog.getOpenFileNames(parent=self,filter="PDFs (*.pdf)")

    # Go through the selected files and append to current list
    # Adding duplicates doesn't matter because maybe the user
    # needs to put a PDF multiple times in the same document
    for name in fileNames:
      self.listWidget.addItem(name)

  def rotatePDFs(self):
    if self.listWidget.count() == 0:
      QMessageBox.warning(self, "Warning", "No PDFs selected")
      return

    # Set rotation angle based on which button is checked
    rotationAngle = self.buttonGroup.checkedId()
    print(rotationAngle)

    if rotationAngle == -1:
      QMessageBox.warning(self, "Warning", "No Angle Selected")
      return

    # Prompt user with save location 
    '''
    have an option to rotate and merge all into a single pdf or 
    rotate and keep separate
    '''
    filePath,_ = QFileDialog.getSaveFileName(self,filter="PDFs (*.pdf)")

    # Check if the user canceled the prompt
    if filePath == "":
      return

    # Check how the file path ends
    # NOTE: Has the possibility of overwriting "filename.pdf" if user inputs
    # "filename"
    if not filePath.lower().endswith(".pdf"):
      filePath += ".pdf"

    # Let's first just work on merging all the pdfs into one and rotating
    # Iterate through list of rows in the listWidget
    with pypdf.PdfWriter() as writer:
      for i in range(self.listWidget.count()):
        currentFile = self.listWidget.item(i).text() # gets text from object
        reader = pypdf.PdfReader(currentFile)

        # Iterate through each page of the pdf and rotate them
        for page in reader.pages:
          writer.add_page(page.rotate(rotationAngle)) 
      
      writer.write(filePath)

    QMessageBox.information(self, "Success", f"Successfully wrote {filePath}")