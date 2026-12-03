from PyQt6.QtWidgets import QApplication, QWidget
#PyQt6 odasındaki alet çantası( Qwidgets) içine gir ve oradan bir adet motor (QApplication) ve bir adet pencere (QWidget) çağır.

import sys



app = QApplication(sys.argv)


window = QWidget()
window.show()  


app.exec()