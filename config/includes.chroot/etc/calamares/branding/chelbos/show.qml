import QtQuick 2.0;
import calamares.slideshow 1.0;

Presentation
{
    id: presentation

    Timer {
        interval: 12000
        repeat: true
        running: true
        onTriggered: presentation.goToNextSlide()
    }

    Slide {
        Image {
            source: "slide1.png"
            width: 620; height: 347
            fillMode: Image.PreserveAspectFit
            anchors.centerIn: parent
        }
    }
    Slide {
        Image {
            source: "slide2.png"
            width: 620; height: 347
            fillMode: Image.PreserveAspectFit
            anchors.centerIn: parent
        }
    }
    Slide {
        Image {
            source: "slide3.png"
            width: 620; height: 347
            fillMode: Image.PreserveAspectFit
            anchors.centerIn: parent
        }
    }
}
