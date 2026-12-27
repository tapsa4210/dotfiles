import QtQuick 2.15

Rectangle {
    id: field
    property string face: "BlexMono Nerd Font"
    property alias input: edit
    property Item next
    signal accepted()
    width: parent.width
    height: 42
    radius: 6
    color: "#99222222"
    border.width: edit.activeFocus ? 1 : 0
    border.color: "#d0d0d0"
    TextInput {
        id: edit
        anchors.fill: parent
        anchors.leftMargin: 12
        anchors.rightMargin: 12
        verticalAlignment: TextInput.AlignVCenter
        clip: true
        color: "#e0e0e0"
        font.family: field.face
        font.pixelSize: 16
        KeyNavigation.tab: next
        onAccepted: field.accepted()
    }
}
