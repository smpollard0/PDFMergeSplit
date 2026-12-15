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



  def getFile(self):
    # Open dialog and have the user select files
    dlg = QFileDialog()
    dlg.setFileMode(QFileDialog.AnyFile)
    dlg.setNameFilters(["PDF files (*.pdf)"])
    if dlg.exec_():
      for name in dlg.selectedFiles():
        self.fileNames.append(name)

    # This removes duplicates from the list
    self.fileNames = list(set(self.fileNames))

    # Go through the selected files
    self.listWidget.clear() # Clear the list widget
    for name in self.fileNames:
      self.listWidget.addItem(name)