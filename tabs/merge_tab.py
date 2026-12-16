import pypdf
from PyQt5.QtCore import * # probably shoudl fix these imports at some point
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *

class MergeTab(QWidget):
  def __init__(self, parent=None):
    super().__init__(parent)
    self.setupUI()

  def setupUI(self):
    mergeLayout = QVBoxLayout(self)
    self.selectBtn = QPushButton("Select Files") # Creates the button
    self.selectBtn.clicked.connect(self.getFile) # Assigns logic to button
    mergeLayout.addWidget(self.selectBtn) # Adds the button to the layout

    # Inner layout
    innerLayout = QHBoxLayout()
    self.listWidget = QListWidget()
    innerLayout.addWidget(self.listWidget)

    # Button layout
    buttonLayout = QVBoxLayout()
    self.upBtn = QPushButton("↑")
    self.upBtn.clicked.connect(self.moveUp)
    buttonLayout.addWidget(self.upBtn)

    self.deleteBtn = QPushButton("X")
    self.deleteBtn.clicked.connect(self.deleteEntry)
    buttonLayout.addWidget(self.deleteBtn)
    
    self.downBtn = QPushButton("↓")
    self.downBtn.clicked.connect(self.moveDown)
    buttonLayout.addWidget(self.downBtn)
    innerLayout.addLayout(buttonLayout)
    
    mergeLayout.addLayout(innerLayout)

    self.mergeBtn = QPushButton("Merge PDFs")
    self.mergeBtn.clicked.connect(self.merge)
    mergeLayout.addWidget(self.mergeBtn)

  def getFile(self):
    # Open dialog and have the user select files
    fileNames,_ = QFileDialog.getOpenFileNames(parent=self,filter="PDFs (*.pdf)")

    # Go through the selected files and append to current list
    # Adding duplicates doesn't matter because maybe the user
    # needs to put a PDF multiple times in the same document
    for name in fileNames:
      self.listWidget.addItem(name)

  def moveUp(self):
    # Checks to see if there's anything selected
    selected = self.listWidget.selectedItems()
    if not selected:
      return

    row = self.listWidget.row(selected[0])
    if row > 0:
      item = self.listWidget.takeItem(row)
      self.listWidget.insertItem(row - 1, item)
      self.listWidget.setCurrentRow(row - 1)

  def moveDown(self):
    # Checks to see if there's anything selected
    selected = self.listWidget.selectedItems()
    if not selected:
      return

    row = self.listWidget.row(selected[0])
    if row < self.listWidget.count()-1:
      item = self.listWidget.takeItem(row)
      self.listWidget.insertItem(row + 1, item)
      self.listWidget.setCurrentRow(row + 1)

  def merge(self):
    if self.listWidget.count() == 0:
      QMessageBox.warning(self, "Warning", "No PDFs selected")
      return

    # Prompt user with save location
    filePath,_ = QFileDialog.getSaveFileName(self,filter="PDFs (*.pdf)")

    # Check if the user canceled the prompt
    if filePath == "":
      return

    # Check how the file path ends
    # NOTE: Has the possibility of overwriting "filename.pdf" if user inputs
    # "filename"
    if not filePath.lower().endswith(".pdf"):
      filePath += ".pdf"

    # Begin merging PDFs
    with pypdf.PdfWriter() as merger:
      # Catching exceptions while merging and saving
      try:
        # Loop over the rows in the list widget and give their text to the merger
        for i in range(self.listWidget.count()):
          # Catching exceptions for accessing listed pdfs
          try:
            currentFile = self.listWidget.item(i).text()
            merger.append(currentFile)
          except (pypdf.errors.PdfReadError, OSError) as e:
            QMessageBox.critical(self,"Reading PDF Failed",f"{currentFile} could not be read. {e}")
            return
        merger.write(filePath)
      except OSError as e:
        QMessageBox.critical(self,"Saving PDF Failed",f"Couldn't save to {filePath}: {e}")
        return
      except Exception as e:
        QMessageBox.critical(self,"Merging Failed",f"Something unexpected happened and threw an exception: {e}")
        return

    # Finally show success dialog
    QMessageBox.information(self, "Success", f"Successfully wrote {filePath}")

  def deleteEntry(self):
    selectedItems = self.listWidget.selectedItems()
    for item in selectedItems:
      self.listWidget.takeItem(self.listWidget.row(item))