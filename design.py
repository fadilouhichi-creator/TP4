# -*- coding: utf-8 -*-

# Fichier généré pour le TP4 : interface PyQt5 principale.
# Il correspond au fichier design.ui et peut être régénéré avec :
# pyuic5 design.ui -o design.py

from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1100, 760)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.group_audio = QtWidgets.QGroupBox(self.centralwidget)
        self.group_audio.setGeometry(QtCore.QRect(10, 10, 1080, 420))
        self.group_audio.setObjectName("group_audio")

        self.group_audio_analyse = QtWidgets.QGroupBox(self.group_audio)
        self.group_audio_analyse.setGeometry(QtCore.QRect(15, 25, 1050, 125))
        self.group_audio_analyse.setObjectName("group_audio_analyse")

        self.btn_load_wav = QtWidgets.QPushButton(self.group_audio_analyse)
        self.btn_load_wav.setGeometry(QtCore.QRect(15, 55, 150, 32))
        self.btn_load_wav.setObjectName("btn_load_wav")

        self.label_audio_features_title = QtWidgets.QLabel(self.group_audio_analyse)
        self.label_audio_features_title.setGeometry(QtCore.QRect(195, 25, 170, 20))
        self.label_audio_features_title.setAlignment(QtCore.Qt.AlignCenter)
        self.label_audio_features_title.setObjectName("label_audio_features_title")

        self.audio_features = QtWidgets.QTextEdit(self.group_audio_analyse)
        self.audio_features.setGeometry(QtCore.QRect(195, 50, 170, 60))
        self.audio_features.setReadOnly(True)
        self.audio_features.setObjectName("audio_features")

        self.label_signal_temporel_title = QtWidgets.QLabel(self.group_audio_analyse)
        self.label_signal_temporel_title.setGeometry(QtCore.QRect(395, 25, 630, 20))
        self.label_signal_temporel_title.setAlignment(QtCore.Qt.AlignCenter)
        self.label_signal_temporel_title.setObjectName("label_signal_temporel_title")

        self.label_signal_temporel = QtWidgets.QLabel(self.group_audio_analyse)
        self.label_signal_temporel.setGeometry(QtCore.QRect(395, 50, 630, 60))
        self.label_signal_temporel.setFrameShape(QtWidgets.QFrame.Box)
        self.label_signal_temporel.setText("")
        self.label_signal_temporel.setScaledContents(True)
        self.label_signal_temporel.setAlignment(QtCore.Qt.AlignCenter)
        self.label_signal_temporel.setObjectName("label_signal_temporel")

        self.group_resampling = QtWidgets.QGroupBox(self.group_audio)
        self.group_resampling.setGeometry(QtCore.QRect(15, 155, 1050, 120))
        self.group_resampling.setObjectName("group_resampling")

        self.radio_fe2 = QtWidgets.QRadioButton(self.group_resampling)
        self.radio_fe2.setGeometry(QtCore.QRect(35, 25, 100, 20))
        self.radio_fe2.setObjectName("radio_fe2")

        self.radio_fe4 = QtWidgets.QRadioButton(self.group_resampling)
        self.radio_fe4.setGeometry(QtCore.QRect(35, 50, 100, 20))
        self.radio_fe4.setObjectName("radio_fe4")

        self.radio_fe8 = QtWidgets.QRadioButton(self.group_resampling)
        self.radio_fe8.setGeometry(QtCore.QRect(35, 75, 100, 20))
        self.radio_fe8.setChecked(True)
        self.radio_fe8.setObjectName("radio_fe8")

        self.btn_validate_resample = QtWidgets.QPushButton(self.group_resampling)
        self.btn_validate_resample.setGeometry(QtCore.QRect(35, 95, 85, 22))
        self.btn_validate_resample.setObjectName("btn_validate_resample")

        self.label_signal_echantillonne_title = QtWidgets.QLabel(self.group_resampling)
        self.label_signal_echantillonne_title.setGeometry(QtCore.QRect(195, 20, 830, 20))
        self.label_signal_echantillonne_title.setAlignment(QtCore.Qt.AlignCenter)
        self.label_signal_echantillonne_title.setObjectName("label_signal_echantillonne_title")

        self.label_signal_echantillonne = QtWidgets.QLabel(self.group_resampling)
        self.label_signal_echantillonne.setGeometry(QtCore.QRect(195, 42, 830, 70))
        self.label_signal_echantillonne.setFrameShape(QtWidgets.QFrame.Box)
        self.label_signal_echantillonne.setText("")
        self.label_signal_echantillonne.setScaledContents(True)
        self.label_signal_echantillonne.setAlignment(QtCore.Qt.AlignCenter)
        self.label_signal_echantillonne.setObjectName("label_signal_echantillonne")

        self.group_audio_compression = QtWidgets.QGroupBox(self.group_audio)
        self.group_audio_compression.setGeometry(QtCore.QRect(15, 280, 1050, 125))
        self.group_audio_compression.setObjectName("group_audio_compression")

        self.btn_compress_audio = QtWidgets.QPushButton(self.group_audio_compression)
        self.btn_compress_audio.setGeometry(QtCore.QRect(35, 55, 90, 30))
        self.btn_compress_audio.setObjectName("btn_compress_audio")

        self.label_spectre_title = QtWidgets.QLabel(self.group_audio_compression)
        self.label_spectre_title.setGeometry(QtCore.QRect(195, 20, 830, 20))
        self.label_spectre_title.setAlignment(QtCore.Qt.AlignCenter)
        self.label_spectre_title.setObjectName("label_spectre_title")

        self.label_spectre = QtWidgets.QLabel(self.group_audio_compression)
        self.label_spectre.setGeometry(QtCore.QRect(195, 42, 830, 70))
        self.label_spectre.setFrameShape(QtWidgets.QFrame.Box)
        self.label_spectre.setText("")
        self.label_spectre.setScaledContents(True)
        self.label_spectre.setAlignment(QtCore.Qt.AlignCenter)
        self.label_spectre.setObjectName("label_spectre")

        self.group_video = QtWidgets.QGroupBox(self.centralwidget)
        self.group_video.setGeometry(QtCore.QRect(10, 440, 1080, 280))
        self.group_video.setObjectName("group_video")

        self.group_video_analyse = QtWidgets.QGroupBox(self.group_video)
        self.group_video_analyse.setGeometry(QtCore.QRect(15, 25, 1050, 105))
        self.group_video_analyse.setObjectName("group_video_analyse")

        self.btn_load_video = QtWidgets.QPushButton(self.group_video_analyse)
        self.btn_load_video.setGeometry(QtCore.QRect(15, 45, 150, 32))
        self.btn_load_video.setObjectName("btn_load_video")

        self.label_video_features_title = QtWidgets.QLabel(self.group_video_analyse)
        self.label_video_features_title.setGeometry(QtCore.QRect(195, 20, 170, 20))
        self.label_video_features_title.setAlignment(QtCore.Qt.AlignCenter)
        self.label_video_features_title.setObjectName("label_video_features_title")

        self.video_features = QtWidgets.QTextEdit(self.group_video_analyse)
        self.video_features.setGeometry(QtCore.QRect(195, 42, 170, 55))
        self.video_features.setReadOnly(True)
        self.video_features.setObjectName("video_features")

        self.label_video_preview_title = QtWidgets.QLabel(self.group_video_analyse)
        self.label_video_preview_title.setGeometry(QtCore.QRect(395, 20, 630, 20))
        self.label_video_preview_title.setAlignment(QtCore.Qt.AlignCenter)
        self.label_video_preview_title.setObjectName("label_video_preview_title")

        self.label_video_preview = QtWidgets.QLabel(self.group_video_analyse)
        self.label_video_preview.setGeometry(QtCore.QRect(395, 42, 630, 55))
        self.label_video_preview.setFrameShape(QtWidgets.QFrame.Box)
        self.label_video_preview.setText("")
        self.label_video_preview.setScaledContents(True)
        self.label_video_preview.setAlignment(QtCore.Qt.AlignCenter)
        self.label_video_preview.setObjectName("label_video_preview")

        self.group_video_compression = QtWidgets.QGroupBox(self.group_video)
        self.group_video_compression.setGeometry(QtCore.QRect(15, 135, 1050, 130))
        self.group_video_compression.setObjectName("group_video_compression")

        self.label_fps = QtWidgets.QLabel(self.group_video_compression)
        self.label_fps.setGeometry(QtCore.QRect(35, 25, 50, 20))
        self.label_fps.setObjectName("label_fps")

        self.edit_fps = QtWidgets.QLineEdit(self.group_video_compression)
        self.edit_fps.setGeometry(QtCore.QRect(85, 25, 60, 25))
        self.edit_fps.setObjectName("edit_fps")

        self.label_width = QtWidgets.QLabel(self.group_video_compression)
        self.label_width.setGeometry(QtCore.QRect(35, 55, 50, 20))
        self.label_width.setObjectName("label_width")

        self.edit_width = QtWidgets.QLineEdit(self.group_video_compression)
        self.edit_width.setGeometry(QtCore.QRect(85, 55, 60, 25))
        self.edit_width.setObjectName("edit_width")

        self.label_height = QtWidgets.QLabel(self.group_video_compression)
        self.label_height.setGeometry(QtCore.QRect(35, 85, 50, 20))
        self.label_height.setObjectName("label_height")

        self.edit_height = QtWidgets.QLineEdit(self.group_video_compression)
        self.edit_height.setGeometry(QtCore.QRect(85, 85, 60, 25))
        self.edit_height.setObjectName("edit_height")

        self.label_codec = QtWidgets.QLabel(self.group_video_compression)
        self.label_codec.setGeometry(QtCore.QRect(165, 55, 45, 20))
        self.label_codec.setObjectName("label_codec")

        self.list_codec = QtWidgets.QListWidget(self.group_video_compression)
        self.list_codec.setGeometry(QtCore.QRect(210, 25, 75, 80))
        self.list_codec.setObjectName("list_codec")
        for codec in ["mp4v", "MJPG", "XVID"]:
            item = QtWidgets.QListWidgetItem(codec)
            self.list_codec.addItem(item)

        self.btn_compress_video = QtWidgets.QPushButton(self.group_video_compression)
        self.btn_compress_video.setGeometry(QtCore.QRect(85, 108, 90, 22))
        self.btn_compress_video.setObjectName("btn_compress_video")

        self.label_video_results_title = QtWidgets.QLabel(self.group_video_compression)
        self.label_video_results_title.setGeometry(QtCore.QRect(330, 20, 250, 20))
        self.label_video_results_title.setAlignment(QtCore.Qt.AlignCenter)
        self.label_video_results_title.setObjectName("label_video_results_title")

        self.video_results = QtWidgets.QTextEdit(self.group_video_compression)
        self.video_results.setGeometry(QtCore.QRect(330, 42, 250, 80))
        self.video_results.setReadOnly(True)
        self.video_results.setObjectName("video_results")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1100, 22))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.group_audio.setTitle(_translate("MainWindow", "Traitement du son numérique"))
        self.group_audio_analyse.setTitle(_translate("MainWindow", "Analyse du signal audio"))
        self.btn_load_wav.setText(_translate("MainWindow", "Charger le fichier .wav"))
        self.label_audio_features_title.setText(_translate("MainWindow", "Caractéristiques"))
        self.label_signal_temporel_title.setText(_translate("MainWindow", "Signal temporel"))
        self.group_resampling.setTitle(_translate("MainWindow", "Échantillonnage"))
        self.radio_fe2.setText(_translate("MainWindow", "Fe / 2"))
        self.radio_fe4.setText(_translate("MainWindow", "Fe / 4"))
        self.radio_fe8.setText(_translate("MainWindow", "Fe / 8"))
        self.btn_validate_resample.setText(_translate("MainWindow", "Valider"))
        self.label_signal_echantillonne_title.setText(_translate("MainWindow", "Signal échantillonné"))
        self.group_audio_compression.setTitle(_translate("MainWindow", "Compression"))
        self.btn_compress_audio.setText(_translate("MainWindow", "Compresser"))
        self.label_spectre_title.setText(_translate("MainWindow", "Spectre du signal"))
        self.group_video.setTitle(_translate("MainWindow", "Traitement de la vidéo numérique"))
        self.group_video_analyse.setTitle(_translate("MainWindow", "Analyse de vidéo"))
        self.btn_load_video.setText(_translate("MainWindow", "Charger la vidéo .avi"))
        self.label_video_features_title.setText(_translate("MainWindow", "Caractéristiques"))
        self.label_video_preview_title.setText(_translate("MainWindow", "Aperçu vidéo (trames)"))
        self.group_video_compression.setTitle(_translate("MainWindow", "Compression"))
        self.label_fps.setText(_translate("MainWindow", "FPS"))
        self.edit_fps.setText(_translate("MainWindow", "20"))
        self.label_width.setText(_translate("MainWindow", "Width"))
        self.edit_width.setText(_translate("MainWindow", "256"))
        self.label_height.setText(_translate("MainWindow", "Height"))
        self.edit_height.setText(_translate("MainWindow", "256"))
        self.label_codec.setText(_translate("MainWindow", "Codec"))
        self.btn_compress_video.setText(_translate("MainWindow", "Compresser"))
        self.label_video_results_title.setText(_translate("MainWindow", "Caractéristiques après compression"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
