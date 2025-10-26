from http.cookies import CookieError
from operator import index
from PyQt5.QtWidgets import QWidget, QDesktopWidget, QApplication
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtGui import QMovie
from PyQt5.QtCore import QTimer,QTime,QDate,Qt
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.QtWidgets import *
from PyQt5.uic import loadUiType
import sys
from tic_tac_toe import Ui_MainWindow
import time

A_score=0
B_score=0
chance=0
dct={}
coordinates=''
class game(QMainWindow):
    def __init__(self):
        global A_score,B_score,chance,button_accesibility
        super().__init__()
        self.ui=Ui_MainWindow()
        self.ui.setupUi(self)

        self.i=0
        self.wait_switch=False

        self.r1=['','','']
        self.r2=['','','']
        self.r3=['','','']

        self.buttons_list=[self.ui.p1,self.ui.p2,self.ui.p3,self.ui.p4,self.ui.p5,self.ui.p6,self.ui.p7,self.ui.p8,self.ui.p9]

        self.ui.label.setStyleSheet("font: 23pt \"MS Shell Dlg 2\";")

        self.ui.label_3.setText(str(A_score))
        self.ui.label_4.setText(str(B_score))
        self.ui.p1.clicked.connect(lambda: self.evnt(self.ui.p1))
        self.ui.p2.clicked.connect(lambda: self.evnt(self.ui.p2))
        self.ui.p3.clicked.connect(lambda: self.evnt(self.ui.p3))
        self.ui.p4.clicked.connect(lambda: self.evnt(self.ui.p4))
        self.ui.p5.clicked.connect(lambda: self.evnt(self.ui.p5))
        self.ui.p6.clicked.connect(lambda: self.evnt(self.ui.p6))
        self.ui.p7.clicked.connect(lambda: self.evnt(self.ui.p7))
        self.ui.p8.clicked.connect(lambda: self.evnt(self.ui.p8))
        self.ui.p9.clicked.connect(lambda: self.evnt(self.ui.p9))

        self.ui.pushButton_10.clicked.connect(self.reset)
        self.ui.pushButton_11.clicked.connect(self.close)
    def evnt(self,button):
        global chance,A_score,B_score,dct,coordinates
        x_o=''
        if chance%2==0:

            x_o='X'
        else:
            x_o='O'            
        button.setText(x_o)

        if button==self.ui.p1 or button==self.ui.p2 or button==self.ui.p3:
            if button==self.ui.p1:
                self.r1[0]=x_o
            elif button==self.ui.p2:
                self.r1[1]=x_o
            else:
                self.r1[2]=x_o
        elif button==self.ui.p4 or button==self.ui.p5 or button==self.ui.p6:
            if button==self.ui.p4:
                self.r2[0]=x_o
            elif button==self.ui.p5:
                self.r2[1]=x_o
            else:
                self.r2[2]=x_o
        else:
            if button==self.ui.p7:
                self.r3[0]=x_o
            elif button==self.ui.p8:
                self.r3[1]=x_o
            else:
                self.r3[2]=x_o

        if chance%2==0:
            self.ui.label_2.setStyleSheet("font: 25pt \"MS Shell Dlg 2\";")
            self.ui.label.setStyleSheet("font: 22pt \"MS Shell Dlg 2\";")
        else:
            self.ui.label_2.setStyleSheet("font: 22pt \"MS Shell Dlg 2\";")
            self.ui.label.setStyleSheet("font: 25pt \"MS Shell Dlg 2\";")
        chance+=1
        # if self.r1!=['','',''] and self.r2!=['','',''] and self.r3!=['','','']:

        same_x=False
        same_o=False

        self.column1=[self.r1[0],self.r2[0],self.r3[0]]
        self.column2=[self.r1[1],self.r2[1],self.r3[1]]
        self.column3=[self.r1[2],self.r2[2],self.r3[2]]

        self.d1=[self.r1[0],self.r2[1],self.r3[2]] #diagonal 1
        self.d2=[self.r1[2],self.r2[1],self.r3[0]] #diagonal 2

        refrence_list_x=['X',"X",'X']
        refrence_list_o=['O',"O",'O']


        if self.r1==refrence_list_x or self.r2==refrence_list_x or self.r3==refrence_list_x or self.column1==refrence_list_x or self.column2==refrence_list_x or self.column3==refrence_list_x or self.d1==refrence_list_x or self.d2==refrence_list_x:
            same_x=True
        

        if same_x:
            same_x=False
                    
            # changing colors
            coordinates=""
            dct={"row1":[self.ui.p1,self.ui.p2,self.ui.p3],'row2':[self.ui.p4,self.ui.p5,self.ui.p6],'row3':[self.ui.p7,self.ui.p8,self.ui.p9],
            '000':[self.ui.p1,self.ui.p4,self.ui.p7],'111':[self.ui.p2,self.ui.p5,self.ui.p8],'222':[self.ui.p3,self.ui.p6,self.ui.p9],
            '012':[self.ui.p1,self.ui.p5,self.ui.p9],'210':[self.ui.p3,self.ui.p5,self.ui.p7]} #r1,r2,r3
            
            
            if self.r1.count('X')==3:
                coordinates='row1'
            elif self.r2.count('X')==3:
                coordinates='row2'
            elif self.r3.count('X')==3:
                coordinates='row3'
                # error 010 coordinates
            
            else:
                try:
                    coordinates=coordinates+str(self.r1.index('X'))
                except:
                    pass
                try:
                    coordinates=coordinates+str(self.r2.index('X'))
                except:
                    pass
                try:
                    coordinates=coordinates+str(self.r3.index('X'))
                except:
                    pass
                
            if not coordinates in dct.keys():
                if self.r1.count('X')==2:
                    # if self.r1.index('X')==self.r2.index('X')==self.r3.index('X'):
                    #     try:
                    #         coordinates=coordinates+str(self.r1.index('X'))
                    #     except:
                    #         pass
                    #     try:
                    #         coordinates=coordinates+str(self.r2.index('X'))
                    #     except:
                    #         pass
                    #     try:
                    #         coordinates=coordinates+str(self.r3.index('X'))
                    #     except:
                    #         pass
                    # else:
                    self.r1[self.r1.index('X')]=''
                    try:
                        coordinates=coordinates+str(self.r1.index('X'))
                    except:
                        pass
                    try:
                        coordinates=coordinates+str(self.r2.index('X'))
                    except:
                        pass
                    try:
                        coordinates=coordinates+str(self.r3.index('X'))
                    except:
                        pass

            self.change_colour(dct[coordinates],'red')

            A_score+=1
            self.ui.label_3.setText(str(A_score))
            self.wait_switch=True
            self.wait()

        if self.r1==refrence_list_o or self.r2==refrence_list_o or self.r3==refrence_list_o or self.column1==refrence_list_o or self.column2==refrence_list_o or self.column3==refrence_list_o or self.d1==refrence_list_o or self.d2==refrence_list_o:
            same_o=True
        
        if same_o:

            same_o=False
            # changing colors
            coordinates=""
            dct={"row1":[self.ui.p1,self.ui.p2,self.ui.p3],'row2':[self.ui.p4,self.ui.p5,self.ui.p6],'row3':[self.ui.p7,self.ui.p8,self.ui.p9],
            '000':[self.ui.p1,self.ui.p4,self.ui.p7],'111':[self.ui.p2,self.ui.p5,self.ui.p8],'222':[self.ui.p3,self.ui.p6,self.ui.p9],
            '012':[self.ui.p1,self.ui.p5,self.ui.p9],'210':[self.ui.p3,self.ui.p5,self.ui.p7]} #r1,r2,r3
            
            if self.r1.count('O')==3:
                coordinates='row1'
            elif self.r2.count('O')==3:
                coordinates='row2'
            elif self.r3.count('O')==3:
                coordinates='row3'
            else:
                try:
                    coordinates=coordinates+str(self.r1.index('O'))
                except:
                    pass
                try:
                    coordinates=coordinates+str(self.r2.index('O'))
                except:
                    pass
                try:
                    coordinates=coordinates+str(self.r3.index('O'))
                except:
                    pass

            self.change_colour(dct[coordinates],'red')


            B_score+=1
            self.ui.label_4.setText(str(B_score))
   
            self.wait_switch=True
            self.wait()

        self.timer=QTimer()
        self.timer.timeout.connect(self.wait)
        self.timer.start(1000)
        


#             column1=[self.r1[0],self.r2[0],self.r3[0]]
#             print(column1)
#             if column1==['X','X','X'] or column1==['O','O','O']:
#                 if column1.count("X")==3:
#                     A_score+=1
#                     self.ui.label_3.setText(str(A_score))
#                     self.ui.label_4.setText(str(B_score))
#                 else:
#                     B_score+=1
#                     self.ui.label_4.setText(str(B_score))
#                     self.ui.label_3.setText(str(A_score))
#                 self.ui.p1.setStyleSheet("QPushButton{\n"
# "border:2px solid transparent;\n"
# "border-bottom-color:black;\n"
# "    font: 13pt \"MS Shell Dlg 2\";\n"
# "color:red"
# "}\n"
# "QPushButton::hover{\n"
# "background-color:rgba(0,0,0,50);\n"
# "}")
#                 self.ui.p4.setStyleSheet("QPushButton{\n"
# "border:2px solid transparent;\n"
# "border-bottom-color:black;\n"
# "    font: 13pt \"MS Shell Dlg 2\";\n"
# "color:red"
# "}\n"
# "QPushButton::hover{\n"
# "background-color:rgba(0,0,0,50);\n"
# "}")
#                 self.ui.p7.setStyleSheet("QPushButton{\n"
# "border:2px solid transparent;\n"
# "border-bottom-color:black;\n"
# "    font: 13pt \"MS Shell Dlg 2\";\n"
# "color:red"
# "}\n"
# "QPushButton::hover{\n"
# "background-color:rgba(0,0,0,50);\n"
# "}")
                
                
#                 self.wait()
        
#         else:
#             column1=[]
        
#         if len(self.r1)==3:
#             if self.r1==['X','X','X'] or self.r1==['O','O','O']:
#                 if self.r1==['O','O','O']:
#                     B_score+=1
#                 else:
#                     A_score+=1
#                 self.ui.label_3.setText(str(A_score))
#                 self.ui.label_4.setText(str(B_score))
#                 self.ui.p1.setStyleSheet("QPushButton{\n"
# "border:2px solid transparent;\n"
# "border-bottom-color:black;\n"
# "    font: 13pt \"MS Shell Dlg 2\";\n"
# "color:red"
# "}\n"
# "QPushButton::hover{\n"
# "background-color:rgba(0,0,0,50);\n"
# "}")
#                 self.ui.p2.setStyleSheet("QPushButton{\n"
# "border:2px solid transparent;\n"
# "border-bottom-color:black;\n"
# "    font: 13pt \"MS Shell Dlg 2\";\n"
# "color:red"
# "}\n"
# "QPushButton::hover{\n"
# "background-color:rgba(0,0,0,50);\n"
# "}")
#                 self.ui.p3.setStyleSheet("QPushButton{\n"
# "border:2px solid transparent;\n"
# "border-bottom-color:black;\n"
# "    font: 13pt \"MS Shell Dlg 2\";\n"
# "color:red"
# "}\n"
# "QPushButton::hover{\n"
# "background-color:rgba(0,0,0,50);\n"
# "}")
#                 # self.timer=QTimer()
#                 # self.timer.timeout.connect(self.wait)
#                 # self.timer.start(1000)
#                 self.wait()
        
#         # print(self.r1,"\n",self.r2,"\n",self.r3)

    def change_colour(self,btns,colour):
        for button in btns:
            button.setStyleSheet("QPushButton{\n"
"border:2px solid transparent;\n"
"border-bottom-color:black;\n"
"    font: 13pt \"MS Shell Dlg 2\";\n"
f"color:{colour}"
"}\n"
"QPushButton::hover{\n"
"background-color:rgba(0,0,0,50);\n"
"}")

    def set_accesibility(self,bool):
        
        for button in self.buttons_list:
            button.setEnabled(bool)
    def wait(self):
        # time.sleep(0.5)
        if self.wait_switch:
            self.set_accesibility(False)
            if self.i<3:
                self.i+=1
                print(self.i)
            else:
                self.timer.stop()
                self.reset()

    def reset(self):
        global chance
        self.i=0
        self.r1=['','','']
        self.r2=['','','']
        self.r3=['','','']
        chance=0
        self.ui.p1.setText('')
        self.ui.p2.setText('')
        self.ui.p3.setText('')
        self.ui.p4.setText('')
        self.ui.p5.setText('')
        self.ui.p6.setText('')
        self.ui.p7.setText('')
        self.ui.p8.setText('')
        self.ui.p9.setText('')
        
        self.set_accesibility(True)
        self.wait_switch=False
        self.change_colour(dct[coordinates],'black')


if __name__=="__main__":
    app=QApplication(sys.argv)
    runner=game()
    runner.show()
    exit(app.exec_())