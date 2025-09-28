from ast import Lambda
from lzma import is_check_supported
import sys
from PyQt5.QtWidgets import QApplication,QMainWindow,QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QLineEdit,QCheckBox
from PyQt5.QtCore import Qt

class widget(QWidget):
    def __init__(self):
            super().__init__()
            self.setWindowTitle("To Do List")
            self.title=QLabel("To-Do List",self)
            self.today_button=QPushButton("today",self)
            self.upcoming_button=QPushButton("upcoming",self)
            self.add=QPushButton("+",self)
            self.add_note=QLineEdit(self)
            self.submit=QPushButton("√",self)
            self.add_note.hide()
            self.submit.hide()
            self.list1=[]
            self.list2=[]
           
           # self.delete_button=QPushButton("🗑️")
            
            self.initUI()

    def initUI(self):
        
        vbox=QVBoxLayout()
        vbox.addWidget(self.title)
        hbox2=QHBoxLayout()
        hbox2.addWidget(self.add)
        hbox2.addWidget(self.add_note)
        hbox2.addWidget(self.submit)
     
        self.behind_other=QVBoxLayout()
        

       
        hbox=QHBoxLayout()
        hbox.addWidget(self.today_button)
        hbox.addWidget(self.upcoming_button)
        
        vbox.addLayout(hbox)
        
      
        vbox.addLayout(self.behind_other)
       
        vbox.addLayout(hbox2)
        
        self.setLayout(vbox)
        self.title.setAlignment(Qt.AlignCenter)
        
        self.title.setObjectName("title")
        self.add.setObjectName("add")
        self.submit.setObjectName("submit")
        self.add.setFixedSize(60, 60)
        for button in [self.today_button,self.upcoming_button]:
            button.setCheckable(True)

        self.setStyleSheet(
                """
                QLabel#title{
            font-size:50px;
            font-weight:bold;
            font-family:Verdana;
             padding:5px 15px;
            
            }

                QPushButton{
                   font-size:30px;
                   font-family:Arial;
                   border:none;
                
                
                }
                QPushButton:checked{
                font-size:30px;
                   font-family:Arial;
                   font-weight:bold;
                   
                   border-bottom:2px solid #77793F;
                
                }
                QPushButton#add{
                background-color: #7F7BFB;
                border: none;
                color: white;
                
               
                font-size:30px;
              
                

                border-radius:30px;
                
                
                }
                 QPushButton#add:hover{
                 color:#B3B3C3;
                 }
                 QLineEdit{
                 font-size:10;
                 font-weight:bold;
                 height:20;
                 font-family:Verdana;
                 } 
                 QPushButton#submit{
                   font-size:2;
                   width:18;
                   height:20;
                   background-color:#BFCDDE;
                   border:2px solid;

                 
                 
                 }
                 QPushButton#submit:hover{
                 background-color:#EAECEE;
                 }QCheckBox{
                   font-size:20px;
                   font-family:sans-serif;
                   font-weight:bold
                 
                 
                 }
                 QCheckBox::indicator{
                 width:15px;
                 height:15px;
                 
                 }
                


                """
                
                )
        self.today_button.setChecked(True)
        self.today_button.clicked.connect(self.check)
        self.upcoming_button.clicked.connect(self.check)
        self.add.clicked.connect(self.addnote)
        self.submit.clicked.connect(self.submitfun)
        
       

    def check(self):
        sender=self.sender()
        if(sender.text()=="today"):
            for element in self.list2:
                 self.behind_other.removeWidget(element)
                 element.hide()
            
            for element in self.list1:
                  self.behind_other.addWidget(element)
                  element.show()
            
            self.today_button.setChecked(True)
            self.upcoming_button.setChecked(False)
        else:
             for element in self.list2:
                  self.behind_other.addWidget(element)
                  element.show()
             for element in self.list1:
                  self.behind_other.removeWidget(element)
                  element.hide()
            
             
                  
             self.today_button.setChecked(False)
             self.upcoming_button.setChecked(True)
        
              
       
           
    def addnote(self):
        self.add_note.show()
        self.submit.show()

    def submitfun(self):
        self.add_note.hide()
        self.submit.hide()
        
        text=self.add_note.text()
        self.new=QCheckBox(text,self)
        
        self. new_delete=QPushButton("🗑️",self)
         #we have to put the 2 widgets in the same layout and put tehm vertically mewans but them in same layout
        self.hbox_delete=QHBoxLayout()
        self.hbox_delete.addWidget(self.new)
        self.hbox_delete.addWidget(self.new_delete)
        
        self.new_widget=QWidget()
        self.new_widget.setLayout(self.hbox_delete)
        self.behind_other.addWidget(self.new_widget)
        self. new_delete.setStyleSheet("""
        QPushButton{
        font-size:18px;
        font-family:Arial;
        
        
        }
        QPushButton:hover{
        color:#E71212;
        
        }


        """)
        self.new_delete.clicked.connect(lambda checked,el=self.new:self.delete_note(el))
       

        if self.today_button.isChecked():
              
              self.list1.append(self.new_widget)
             
        elif self.upcoming_button.isChecked():
            
              self.list2.append(self.new_widget)
        
        self.add_note.clear()
    def delete_note(self,element):
        for row in self.list1:
             self.list1.remove(row)
             self.behind_other.removeWidget(row)
            
        for element in self.list2:
            self.list2.remove(row)
            self.behind_other.removeWidget(row)
        row.deleteLater()
      

    
        




app=QApplication([])
window=widget()
window.show()
sys.exit(app.exec_())
    
