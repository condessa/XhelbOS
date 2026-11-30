import QtQuick 2.0;
import calamares.slideshow 1.0;

Presentation
{
    id: presentation

    Rectangle {
        anchors.fill: parent
        color: "#0C111C"
        z: -1
    }

    Timer {
        interval: 9000
        repeat: true
        running: presentation.activatedInCalamares
        onTriggered: presentation.goToNextSlide()
    }

    Slide {
        Image {
            id: img1
            source: "slide1.png"
            width: parent.width
            height: parent.height * 0.55
            fillMode: Image.PreserveAspectFit
            anchors.top: parent.top
            anchors.horizontalCenter: parent.horizontalCenter
        }
        Text {
            id: title1
            text: "Tudo no seu lugar"
            color: "#F2EDE4"
            font.pixelSize: 22
            font.bold: true
            anchors.top: img1.bottom
            anchors.topMargin: 10
            anchors.horizontalCenter: parent.horizontalCenter
        }
        Text {
            text: "Barra em baixo, menu ao centro e janelas agrupadas — o ambiente familiar do Windows 11."
            color: "#E8C79A"
            font.pixelSize: 14
            width: parent.width * 0.92
            wrapMode: Text.WordWrap
            horizontalAlignment: Text.Center
            anchors.top: title1.bottom
            anchors.topMargin: 6
            anchors.horizontalCenter: parent.horizontalCenter
        }
    }

    Slide {
        Image {
            id: img2
            source: "slide2.png"
            width: parent.width
            height: parent.height * 0.55
            fillMode: Image.PreserveAspectFit
            anchors.top: parent.top
            anchors.horizontalCenter: parent.horizontalCenter
        }
        Text {
            id: title2
            text: "Já trazes o essencial"
            color: "#F2EDE4"
            font.pixelSize: 22
            font.bold: true
            anchors.top: img2.bottom
            anchors.topMargin: 10
            anchors.horizontalCenter: parent.horizontalCenter
        }
        Text {
            text: "Firefox, LibreOffice, Thunderbird, VLC e leitor de PDF — prontos a usar, em português."
            color: "#E8C79A"
            font.pixelSize: 14
            width: parent.width * 0.92
            wrapMode: Text.WordWrap
            horizontalAlignment: Text.Center
            anchors.top: title2.bottom
            anchors.topMargin: 6
            anchors.horizontalCenter: parent.horizontalCenter
        }
    }

    Slide {
        Image {
            id: img3
            source: "slide3.png"
            width: parent.width
            height: parent.height * 0.55
            fillMode: Image.PreserveAspectFit
            anchors.top: parent.top
            anchors.horizontalCenter: parent.horizontalCenter
        }
        Text {
            id: title3
            text: "Feito para durar"
            color: "#F2EDE4"
            font.pixelSize: 22
            font.bold: true
            anchors.top: img3.bottom
            anchors.topMargin: 10
            anchors.horizontalCenter: parent.horizontalCenter
        }
        Text {
            text: "Base Debian 13, atualizações automáticas, loja de software Debian e Flathub, sem terminal obrigatório."
            color: "#E8C79A"
            font.pixelSize: 14
            width: parent.width * 0.92
            wrapMode: Text.WordWrap
            horizontalAlignment: Text.Center
            anchors.top: title3.bottom
            anchors.topMargin: 6
            anchors.horizontalCenter: parent.horizontalCenter
        }
    }

    function onActivate() {
        presentation.currentSlide = 0;
    }
}
