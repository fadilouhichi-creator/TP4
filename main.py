# -*- coding: utf-8 -*-
"""
TP4 : Traitement multimédia - Son et vidéo numériques
Application PyQt5 conforme à l'énoncé du TP.
"""

import os
import sys

import cv2
import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QFileDialog, QMessageBox
from PyQt5.QtGui import QPixmap, QImage
from PyQt5.QtCore import Qt

from scipy.io import wavfile
from scipy.fft import fft, ifft, fftfreq


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
qtcreator_file = os.path.join(BASE_DIR, "design.ui")
Ui_MainWindow, QtBaseClass = uic.loadUiType(qtcreator_file)


class DesignWindow(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(DesignWindow, self).__init__()
        self.setupUi(self)

        # Variables audio
        self.audio_path = None
        self.fe = None
        self.signal = None
        self.audio_info = None

        # Variables vidéo
        self.video_path = None
        self.video_info = None

        # Valeurs par défaut demandées dans la partie compression vidéo
        self.edit_fps.setText("20")
        self.edit_width.setText("256")
        self.edit_height.setText("256")
        self.list_codec.setCurrentRow(0)

        # Connexions des boutons aux gestionnaires d'événements
        self.btn_load_wav.clicked.connect(self.handle_load_audio)
        self.btn_validate_resample.clicked.connect(self.handle_resampling)
        self.btn_compress_audio.clicked.connect(self.handle_audio_compression)
        self.btn_load_video.clicked.connect(self.handle_load_video)
        self.btn_compress_video.clicked.connect(self.handle_video_compression)

    # ------------------------------------------------------------------
    # 4.1 Analyse du signal audio
    # ------------------------------------------------------------------
    def get_audio_info(self, file_path):
        """Lit un fichier WAV et retourne ses caractéristiques dans un dictionnaire."""
        fe, signal = wavfile.read(file_path)

        if signal.ndim == 1:
            n = len(signal)
            c = 1
            type_signal = "Mono"
        else:
            n, c = signal.shape
            type_signal = "Stéréo" if c == 2 else f"Multi-canaux ({c})"

        duree = n / fe

        return {
            "type": type_signal,
            "fe": fe,
            "echantillons": n,
            "canaux": c,
            "duree": duree,
            "signal": signal,
        }

    def _format_audio_info(self, info):
        return (
            f"Type: {info['type']}\n"
            f"Fréquence: {info['fe']} Hz\n"
            f"Échantillons: {info['echantillons']}\n"
            f"Durée: {info['duree']:.2f}s"
        )

    def _audio_mono(self, data=None):
        """Retourne un seul canal pour l'affichage et les traitements FFT."""
        if data is None:
            data = self.signal
        if data is None:
            return None
        if data.ndim > 1:
            return data[:, 0]
        return data

    def _save_current_figure_as_pixmap(self, filename):
        path = os.path.join(BASE_DIR, filename)
        plt.tight_layout()
        plt.savefig(path, dpi=120, bbox_inches="tight")
        plt.close()
        return QPixmap(path)

    def _set_label_pixmap(self, label, pixmap):
        label.setPixmap(
            pixmap.scaled(
                label.width(),
                label.height(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation,
            )
        )

    def plot_to_pixmap(self, signal, fe, title="Représentation temporelle du signal"):
        """Trace le signal temporel avec Matplotlib et retourne un QPixmap."""
        y = self._audio_mono(signal)
        if y is None or len(y) == 0:
            raise ValueError("Signal audio vide.")

        max_points = 100000
        pas = max(1, len(y) // max_points)
        y_affiche = y[::pas]
        t = np.arange(len(y_affiche)) * pas / fe

        plt.ioff()
        plt.figure(figsize=(7, 2.2))
        plt.plot(t, y_affiche, linewidth=0.7)
        plt.xlabel("Temps (secondes)")
        plt.ylabel("Amplitude")
        plt.title(title)
        return self._save_current_figure_as_pixmap("temp_signal_audio.png")

    def handle_load_audio(self):
        """Charge un fichier .wav, affiche ses caractéristiques et son signal temporel."""
        default_dir = os.path.join(BASE_DIR, "ressources")
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Choisir un fichier audio",
            default_dir,
            "Fichiers WAV (*.wav);;Tous les fichiers (*)",
        )

        if not file_path:
            return

        try:
            info = self.get_audio_info(file_path)
            self.audio_path = file_path
            self.audio_info = info
            self.fe = info["fe"]
            self.signal = info["signal"]

            self.audio_features.setPlainText(self._format_audio_info(info))
            pixmap = self.plot_to_pixmap(self.signal, self.fe, "Signal temporel")
            self._set_label_pixmap(self.label_signal_temporel, pixmap)

            self.label_signal_echantillonne.clear()
            self.label_spectre.clear()
        except Exception as exc:
            QMessageBox.critical(self, "Erreur audio", f"Impossible de charger le fichier audio.\n{exc}")

    # ------------------------------------------------------------------
    # 4.2 Échantillonnage du signal
    # ------------------------------------------------------------------
    def resample_signal(self, data, factor):
        """Réduit la fréquence d'échantillonnage avec le slicing Python."""
        if data is None:
            raise ValueError("Aucun signal audio chargé.")
        if factor <= 0:
            raise ValueError("Le facteur d'échantillonnage doit être strictement positif.")
        return data[::factor]

    def plot_comparison_to_pixmap(self, original, resampled, factor):
        """Génère un graphique comparatif : Original (bleu) vs Échantillonné (rouge)."""
        original = self._audio_mono(original)
        resampled = self._audio_mono(resampled)

        plt.ioff()
        plt.clf()
        plt.figure(figsize=(7, 2.2))

        # 1. Tracer l'original en bleu : on limite à 10000 points pour la lisibilité
        plt.plot(original[:10000], color="blue", linewidth=0.8, label="Original")

        # 2. Tracer le signal échantillonné en rouge
        # Le pas factor est respecté sur l'axe X pour superposer correctement les courbes.
        indices = np.arange(0, len(resampled[:10000 // factor])) * factor
        plt.plot(
            indices,
            resampled[:10000 // factor],
            color="red",
            linewidth=0.6,
            label=f"Fe/{factor}",
        )

        plt.legend(loc="upper right", fontsize=7)
        plt.xlabel("Échantillons")
        plt.ylabel("Amplitude")
        plt.title("Signal original et signal sous-échantillonné")
        return self._save_current_figure_as_pixmap("temp_resample.png")

    def handle_resampling(self):
        """Gestionnaire du bouton Valider de la section Échantillonnage."""
        if self.signal is None:
            QMessageBox.warning(self, "Échantillonnage", "Veuillez charger un fichier audio avant l'échantillonnage.")
            return

        if self.radio_fe2.isChecked():
            factor = 2
        elif self.radio_fe4.isChecked():
            factor = 4
        else:
            factor = 8

        try:
            y_resampled = self.resample_signal(self.signal, factor)
            pixmap = self.plot_comparison_to_pixmap(self.signal, y_resampled, factor)
            self._set_label_pixmap(self.label_signal_echantillonne, pixmap)
        except Exception as exc:
            QMessageBox.critical(self, "Erreur", f"Erreur pendant le sous-échantillonnage.\n{exc}")

    # ------------------------------------------------------------------
    # 4.3 Compression du signal audio
    # ------------------------------------------------------------------
    def compress_audio_logic(self, signal, r=128):
        """Compresse le signal par seuillage des coefficients FFT."""
        if signal is None or len(signal) == 0:
            raise ValueError("Aucun signal à compresser.")

        y = signal.astype(np.float64)

        # i. Transformation temporel -> fréquentiel
        z = fft(y)
        N = len(z)

        # ii. Calcul du seuil s pour ne garder que 100/r % des composantes
        modules = np.abs(z)
        modules_tries = np.sort(modules)
        indice_seuil = int(N * (1 - 1 / r))
        indice_seuil = min(max(indice_seuil, 0), N - 1)
        seuil = modules_tries[indice_seuil]

        # iii. Filtrage par seuillage
        z_compresse = z.copy()
        z_compresse[np.abs(z_compresse) < seuil] = 0

        # iv. Reconstruction par IFFT
        y_reconstruit = ifft(z_compresse).real

        return y_reconstruit, z_compresse, seuil

    def plot_spectrum_to_pixmap(self, spectrum, fe):
        """Trace le spectre positif du signal compressé."""
        N = len(spectrum)
        f = fftfreq(N, 1 / fe)
        modules = np.abs(spectrum)
        mask = f >= 0
        f_pos = f[mask]
        modules_pos = modules[mask]

        max_points = 80000
        pas = max(1, len(f_pos) // max_points)

        plt.ioff()
        plt.figure(figsize=(7, 2.2))
        plt.plot(f_pos[::pas], modules_pos[::pas], linewidth=0.7)
        plt.xlabel("Fréquence (Hz)")
        plt.ylabel("Module FFT")
        plt.title("Spectre du signal")
        return self._save_current_figure_as_pixmap("temp_spectrum.png")

    def handle_audio_compression(self):
        """Gestionnaire du bouton Compresser de la section audio."""
        if self.signal is None:
            QMessageBox.warning(self, "Compression audio", "Veuillez charger un fichier audio avant la compression.")
            return

        try:
            y = self._audio_mono(self.signal)
            _, z_compresse, _ = self.compress_audio_logic(y, r=128)
            pixmap = self.plot_spectrum_to_pixmap(z_compresse, self.fe)
            self._set_label_pixmap(self.label_spectre, pixmap)
        except Exception as exc:
            QMessageBox.critical(self, "Erreur", f"Erreur pendant la compression audio.\n{exc}")

    # ------------------------------------------------------------------
    # 4.4 Analyse de vidéo
    # ------------------------------------------------------------------
    def handle_load_video(self):
        """Charge une vidéo, extrait ses métadonnées et affiche la première trame."""
        default_dir = os.path.join(BASE_DIR, "ressources")
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Choisir une vidéo",
            default_dir,
            "Fichiers vidéo (*.avi *.mp4 *.mov);;Tous les fichiers (*)",
        )

        if not file_path:
            return

        cap = cv2.VideoCapture(file_path)
        if not cap.isOpened():
            QMessageBox.critical(self, "Erreur vidéo", "Impossible d'ouvrir le fichier vidéo.")
            return

        try:
            fps = cap.get(cv2.CAP_PROP_FPS)
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            nb_trames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

            self.video_path = file_path
            self.video_info = {
                "fps": fps,
                "width": width,
                "height": height,
                "nb_trames": nb_trames,
            }

            self.video_features.setPlainText(
                f"Fichier: {os.path.basename(file_path)}\n"
                f"Résolution: {width}x{height}\n"
                f"FPS: {fps:.2f}\n"
                f"Nombre de trames: {nb_trames}"
            )

            ret, frame = cap.read()
            if ret:
                self.display_frame(frame)

            self.video_results.clear()
        except Exception as exc:
            QMessageBox.critical(self, "Erreur vidéo", f"Erreur pendant l'analyse de la vidéo.\n{exc}")
        finally:
            cap.release()

    def display_frame(self, frame):
        """Affiche une trame OpenCV BGR dans le QLabel label_video_preview."""
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, ch = frame_rgb.shape
        bytes_per_line = ch * w
        q_image = QImage(frame_rgb.data, w, h, bytes_per_line, QImage.Format_RGB888)
        pixmap = QPixmap.fromImage(q_image)
        self._set_label_pixmap(self.label_video_preview, pixmap)

    # ------------------------------------------------------------------
    # 4.5 Compression de vidéo numérique
    # ------------------------------------------------------------------
    def _selected_codec(self):
        item = self.list_codec.currentItem()
        return item.text() if item is not None else "mp4v"

    def _output_video_path(self, codec, width, height, fps):
        base = os.path.splitext(os.path.basename(self.video_path))[0]
        extension = ".mp4" if codec == "mp4v" else ".avi"
        filename = f"{base}_compressed_{codec}_{width}x{height}_{fps:g}{extension}"
        return os.path.join(BASE_DIR, "ressources", filename)

    def handle_video_compression(self):
        """Compresse la vidéo chargée avec les paramètres saisis dans l'interface."""
        if not self.video_path:
            QMessageBox.warning(self, "Compression vidéo", "Veuillez charger une vidéo avant la compression.")
            return

        try:
            codec = self._selected_codec()
            new_fps = float(self.edit_fps.text().replace(",", "."))
            new_width = int(self.edit_width.text())
            new_height = int(self.edit_height.text())

            if new_fps <= 0 or new_width <= 0 or new_height <= 0:
                raise ValueError("FPS, Width et Height doivent être strictement positifs.")

            output_path = self._output_video_path(codec, new_width, new_height, new_fps)
            fourcc = cv2.VideoWriter_fourcc(*codec)

            cap = cv2.VideoCapture(self.video_path)
            if not cap.isOpened():
                raise ValueError("Impossible de relire la vidéo d'origine.")

            out = cv2.VideoWriter(output_path, fourcc, new_fps, (new_width, new_height))
            if not out.isOpened():
                cap.release()
                raise ValueError("Impossible de créer le fichier vidéo compressé avec ce codec.")

            nb_written = 0
            while cap.isOpened():
                ret, frame = cap.read()
                if not ret:
                    break
                frame_resized = cv2.resize(frame, (new_width, new_height))
                out.write(frame_resized)
                nb_written += 1

            cap.release()
            out.release()

            old_size = os.path.getsize(self.video_path) / (1024 * 1024)
            new_size = os.path.getsize(output_path) / (1024 * 1024)

            self.video_results.setPlainText(
                f"Ancienne taille: {old_size:.2f} MB\n"
                f"Nouvelle taille: {new_size:.2f} MB\n"
                f"Résolution: {new_width}x{new_height}\n"
                f"FPS: {new_fps:.2f}\n"
                f"Codec: {codec}\n"
                f"Nombre de trames: {nb_written}"
            )

            QMessageBox.information(
                self,
                "Compression terminée",
                f"Vidéo compressée enregistrée dans :\n{output_path}",
            )
        except Exception as exc:
            QMessageBox.critical(self, "Erreur", f"Erreur pendant la compression vidéo.\n{exc}")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = DesignWindow()
    window.show()
    sys.exit(app.exec_())
