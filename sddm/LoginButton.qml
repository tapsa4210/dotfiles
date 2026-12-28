import QtQuick 2.15

Rectangle {
    id: button
    property string face: "BlexMono Nerd Font"
    property alias text: label.text
    property bool primary: false
    signal clicked()
    height: 42
    radius: 6
    color: primary || mouse.containsMouse || activeFocus ? "#d0d0d0" : "#99222222"
    activeFocusOnTab: true
    Keys.onReturnPressed: clicked()
    Keys.onEnterPressed: clicked()
    Keys.onSpacePressed: clicked()
    Text {
        id: label
        anchors.centerIn: parent
        width: parent.width - 16
        horizontalAlignment: Text.AlignHCenter
        elide: Text.ElideRight
        color: button.primary || mouse.containsMouse || button.activeFocus ? "#111111" : "#e0e0e0"
        font.family: button.face
        font.pixelSize: 16
    }
    MouseArea { id: mouse; anchors.fill: parent; hoverEnabled: true; onClicked: button.clicked() }
}
