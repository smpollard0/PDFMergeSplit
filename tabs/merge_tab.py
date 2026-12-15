import pypdf
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *

class MergeTab(QWidget):
  def __init__(self, parent=None):
    super().__init__(parent)
    self.setupUI()

  def setupUI(self):
    mergeLayout = QVBoxLayout(self)
    self.btn = QPushButton("Select Files") # Creates the button
    self.btn.clicked.connect(self.getFile) # Assigns logic to button
    mergeLayout.addWidget(self.btn) # Adds the button to the layout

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

  # EDIT: need to include error checking if there's nothing in the list
  def moveUp(self):
    row = self.listWidget.row(self.listWidget.selectedItems()[0])
    if row > 0:
      item = self.listWidget.takeItem(row)
      self.listWidget.insertItem(row - 1, item)
      self.listWidget.setCurrentRow(row - 1)

  # EDIT: need to include error checking if there's nothing in the list
  def moveDown(self):
    row = self.listWidget.row(self.listWidget.selectedItems()[0])
    if row < self.listWidget.count()-1:
      item = self.listWidget.takeItem(row)
      self.listWidget.insertItem(row + 1, item)
      self.listWidget.setCurrentRow(row + 1)

  def merge(self):
    if self.listWidget.count() == 0:
      QMessageBox.warning(self, "Warning", "No PDFs selected")
      return
    
    with pypdf.PdfWriter() as merger:
      # Loop over the rows in the list widget and give their text to the merger
      for i in range(self.listWidget.count()):
        merger.append(self.listWidget.item(i).text())

      # Should probably make a directory to hold merged pdfs so the user
      # knows where the file is
      merger.write("merged-pdf.pdf")

    msg = QMessageBox()
    msg.setIcon(QMessageBox.Information)
    msg.setText("Merged PDF created merged-pdf.pdf")
    msg.setWindowTitle("Success")
    msg.setStandardButtons(QMessageBox.Ok)
    msg.exec_()

  def deleteEntry(self):
    selectedItems = self.listWidget.selectedItems()
    for item in selectedItems:
      self.listWidget.takeItem(self.listWidget.row(item))