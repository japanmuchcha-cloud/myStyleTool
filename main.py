from PySide6 import QtCore , QtGui ,QtWidgets
from shiboken6 import wrapInstance
import maya.OpenMayaUI as omui

ROOT_IMAGE = 'C:/Users/ICT68/Documents/maya/2025/scripts/myStyleTool/image'

class MyStylToolDialog(QtWidgets.QDialog) :
	def __init__(self, parent =None) :
		super().__init__(parent)

		self.setWindowTitle('My tool')
		self.resize(300,300)

		self.mainLayout = QtWidgets.QVBoxLayout()
		self.setLayout(self.mainLayout)
		self.setStyleSheet('Background-color : white ;')
		
		#แทรกภาพ

		self.imageLabel = QtWidgets.QLabel()
		self.imagePixmap = QtGui.QPixmap(f"{ROOT_IMAGE}/flower.jpg")

		#การกำหนดขนาดรูป 
		scaled_pixmap = self.imagePixmap.scaled(
			QtCore.QSize(200,200),
			QtCore.Qt.KeepAspectRatio,
			QtCore.Qt.SmoothTransformation
			)

		#กำหนดตำแหน่งรูปภาพ-------

		self.imageLabel.setPixmap(scaled_pixmap)
		self.imageLabel.setAlignment(QtCore.Qt.AlignCenter)

		#เพิ่มเข้าlayout--------

		self.mainLayout.addWidget(self.imageLabel)

		#--------------------#

		self.nameLayout = QtWidgets.QHBoxLayout()
		self.mainLayout.addLayout(self.nameLayout)
		self.namelabel = QtWidgets.QLabel('NAME')
		self.namelabel.setStyleSheet(
			'''
				QLabel {
					font-size: 16px ;
					color: #144F3A ;
					font-family : Papyrus ;
					font-weight ; bold;
				}
			''')
		self.nameLineEdit = QtWidgets.QLineEdit()
		self.nameLineEdit.setStyleSheet(
			"""
    			QLineEdit {
					background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, 
			                                        stop:0 #EEC2FF, stop:1 #B3ADFF);
					color: white; /* Ensure text is visible on the gradient */
			    }
			"""
			)
		self.nameLayout.addWidget(self.namelabel)
		self.nameLayout.addWidget(self.nameLineEdit)
		

		#สร้างปุ่ม create / cancel

		self.buttonLayout = QtWidgets.QHBoxLayout()
		self.mainLayout.addLayout(self.buttonLayout)
		self.createButton = QtWidgets.QPushButton('create')
		self.createButton.setStyleSheet(
			'''
				QPushButton {
					Background-color : #F7C2FF ;
					color : white ; 
					border-radius : 10px ;
					font-size: 16px ;
					padding : 8px ;
					font-family : Papyrus ;
					font-weight ; bold;
				}
				QPushButton:hover {
        			background-color: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 1, 
										stop: 0 #AB4CFC, stop: 1 #714CFC);
				}
				QPushButton:pressed {
        			background-color: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 1, 
										stop: 0 #B3ADFF, stop: 1 #FFA3BE);
				}
			'''
			)




		self.cancelButton = QtWidgets.QPushButton('cancel')
		self.cancelButton.setStyleSheet(
			'''
				QPushButton {
					Background-color : #C89DFF ;
					color : white ; 
					border-radius : 10px ;
					font-size: 16px ;
					padding : 8px ;
					font-family : Papyrus ;
					font-weight ; bold;
				}
				QPushButton:hover {
        			background-color: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 1, 
										stop: 0 #FC4CBE, stop: 1 #F7C2FF);
				}
				QPushButton:pressed {
        			background-color: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 1, 
										stop: 0 #B3ADFF, stop: 1 #FFA3BE);
				}
			'''
			)

		self.buttonLayout.addWidget(self.createButton)
		self.buttonLayout.addWidget(self.cancelButton)

		self.mainLayout.addStretch() #การดันให้ui ขึ้นบน

def run():
	global ui
	try :
		ui.close()
	except:
		pass

	ptr = wrapInstance(int(omui.MQtUtil.mainWindow()),QtWidgets.QWidget)
	ui = MyStylToolDialog(parent=ptr)
	ui.show()