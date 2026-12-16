import pypdf
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *

class RotateTab(QWidget):
  def __init__(self, parent=None):
    super().__init__(parent)
    self.fileNames = []
    self.setupUI()

  def setupUI(self):
    rotateLayout = QVBoxLayout(self)
    self.btn = QPushButton("Select Files") # Creates the button
    self.btn.clicked.connect(self.getFile) # Assigns logic to button
    rotateLayout.addWidget(self.btn) # Adds the button to the layout

    # Lists files selected
    self.listWidget = QListWidget()
    rotateLayout.addWidget(self.listWidget)

    # Split PDF button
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

    # Prompt user with save location
    filePath,_ = QFileDialog.getSaveFileName(self,filter="PDFs (*.pdf)")

    # Check if the user canceled the prompt
    if filePath == "":
      return

    # Iterate through list of rows in the listWidget
    for i in range(self.listWidget.count()):
      self.listWidget.item(i)
