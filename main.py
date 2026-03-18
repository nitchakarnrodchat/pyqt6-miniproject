import sys
from PyQt6 import uic
from PyQt6.QtCore import * 
from PyQt6.QtWidgets import *
from models import Phone
from dao import *

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('phone.ui',self)

        #set table column width
        self.tbPhone.setColumnWidth(0, 80)
        self.tbPhone.setColumnWidth(1, 100)
        self.tbPhone.setColumnWidth(2, 150)
        self.tbPhone.setColumnWidth(3, 120)
        self.tbPhone.setColumnWidth(4, 150)

        self.showPhones()

        #signal & slot
        self.btnInsert.clicked.connect(self.insertPhone)
        self.tbPhone.cellClicked.connect(self.selectedRow)
        self.btnUpdate.clicked.connect(self.updatePhone)
        self.btnDelete.clicked.connect(self.deletePhone)
        self.btnClear.clicked.connect(self.clearData)
        self.btnSearch.clicked.connect(self.searchPhone)

    def searchPhone(self):
        search = self.txtSearch.text()
        phones = select_by_brand(search)
        self.add_phones_to_table(phones)
        self.txtSearch.setText('')

    def add_phones_to_table(self, phones):
        if len(phones)>0:
            self.tbPhone.setRowCount(len(phones))
            row = 0
            for phone in phones:
                self.tbPhone.setItem(row, 0, QTableWidgetItem(str(phone.id)))
                self.tbPhone.setItem(row, 1, QTableWidgetItem(str(phone.brand)))
                self.tbPhone.setItem(row, 2, QTableWidgetItem(str(phone.model)))
                self.tbPhone.setItem(row, 3, QTableWidgetItem(str(phone.storage)))
                self.tbPhone.setItem(row, 4, QTableWidgetItem(str(phone.price)))

                row += 1
        else:
            self.tbPhone.removeRow(0)

    def showPhones(self):
        phones = select()
        self.add_phones_to_table(phones=phones)

    def clearData(self):
        self.txtId.setText('')
        self.txtBrand.setText('')
        self.txtModel.setText('')
        self.txtStorage.setText('')
        self.txtPrice.setText('')

        self.tbPhone.clearSelection()

        self.txtBrand.setEnabled(True)
        self.txtModel.setEnabled(True)
        self.txtStorage.setEnabled(True) 

        self.btnInsert.setEnabled(True)
        self.btnUpdate.setEnabled(False)
        self.btnDelete.setEnabled(False)

        self.showPhones()

    def deletePhone(self):
        id = int(self.txtId.text())
        row = delete(id)
        if row>0:
            QMessageBox.information(self, 'Information','Delete smartphone successful ' )
        else:
            QMessageBox.warning(self, 'Warning', 'Unable to delete smartphone!!')

        self.clearData()
        self.showPhones()

    def insertPhone(self):
       brand = self.txtBrand.text() 
       model = self.txtModel.text() 
       storage = int(self.txtStorage.text())
       price =int(self.txtPrice.text())

       phone = Phone(id=0, brand=brand, model=model, storage=storage, price=price)
       row = insert(phone=phone)
       if row>0:
           QMessageBox.information(self, 'Information', 'Insert Smartphone Successful')
       else:
           QMessageBox.warning(self, 'Warning', 'Unable to insert Smartphone!!')

       self.clearData()
       self.showPhones()

    def selectedRow(self):
        row = self.tbPhone.currentRow()
        id = self.tbPhone.item(row, 0).text()
        brand = self.tbPhone.item(row, 1).text()
        model = self.tbPhone.item(row, 2).text()
        storage = self.tbPhone.item(row, 3).text()
        price = self.tbPhone.item(row, 4).text()

        self.txtId.setText(id)
        self.txtBrand.setText(brand)
        self.txtModel.setText(model)
        self.txtStorage.setText(storage)
        self.txtPrice.setText(price)

        self.btnInsert.setEnabled(False)
        self.btnUpdate.setEnabled(True)
        self.btnDelete.setEnabled(True)

        self.txtBrand.setEnabled(False)
        self.txtModel.setEnabled(False)
        self.txtStorage.setEnabled(False)

    def updatePhone(self):
       id = int(self.txtId.text())
       brand = self.txtBrand.text() 
       model = self.txtModel.text() 
       storage = int(self.txtStorage.text())
       price =int(self.txtPrice.text())

       phone = Phone(id=id, brand=brand, model=model, storage=storage, price=price)
       row = update(phone=phone)
       if row>0:
           QMessageBox.information(self, 'Information', 'Update Smartphone Successful')
       else:
           QMessageBox.warning(self, 'Warning', 'Unable to update Smartphone!!')

       self.clearData()
       self.showPhones()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()


