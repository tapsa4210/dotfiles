import QtQuick 2.15

// Login card only: no top bar, no user picture. Colours follow rofi (#AARRGGBB)
Rectangle {
    id: root
    width: 1920
    height: 1080
    color: "#111111"

    property string face: config.font
    property int session: sessionModel.lastIndex
    property string menu: ""   // "", "session" or "power"

    function login() {
        message.text = ""
        sddm.login(user.text, password.text, session)
    }

    Image {
        anchors.fill: parent
        source: config.background
        fillMode: Image.PreserveAspectCrop
    }

    MouseArea { anchors.fill: parent; onClicked: root.menu = "" }

    Rectangle {
        anchors.centerIn: parent
        width: 420
        height: form.height + 36
        radius: 10
        color: "#b3111111"
        border.width: 3
        border.color: "#d0d0d0"

        Column {
            id: form
            anchors.centerIn: parent
            width: parent.width - 36
            spacing: 10

            Field { id: userField; face: root.face; onAccepted: root.login(); input.text: userModel.lastUser; next: passField.input }
            Field { id: passField; face: root.face; onAccepted: root.login(); input.echoMode: TextInput.Password; next: loginButton }

            Row {
                width: parent.width
                spacing: 10
                LoginButton {
                    face: root.face
                    id: sessionButton
                    width: (parent.width - 20) / 3
                    text: (sessions.count && sessions.itemAt(root.session) ? sessions.itemAt(root.session).title : "Session") + "  ▾"
                    onClicked: root.menu = root.menu === "session" ? "" : "session"
                }
                LoginButton {
                    face: root.face
                    id: powerButton
                    width: (parent.width - 20) / 3
                    text: "Power  ▾"
                    onClicked: root.menu = root.menu === "power" ? "" : "power"
                }
                LoginButton {
                    face: root.face
                    id: loginButton
                    width: (parent.width - 20) / 3
                    primary: true
                    text: "Log in"
                    onClicked: root.login()
                }
            }

            Column {
                width: parent.width
                spacing: 4
                visible: root.menu === "session"
                Repeater {
                    id: sessions
                    model: sessionModel
                    delegate: LoginButton {
                        face: root.face
                        property string title: model.name
                        width: form.width
                        text: title
                        onClicked: { root.session = index; root.menu = ""; passField.input.forceActiveFocus() }
                    }
                }
            }

            Column {
                width: parent.width
                spacing: 4
                visible: root.menu === "power"
                LoginButton {
                    face: root.face
                    width: parent.width
                    text: "Shut down"
                    onClicked: sddm.powerOff()
                }
                LoginButton {
                    face: root.face
                    width: parent.width
                    text: "Reboot"
                    onClicked: sddm.reboot()
                }
            }

            Text {
                id: message
                width: parent.width
                visible: text !== ""
                horizontalAlignment: Text.AlignHCenter
                color: "#ffffff"
                font.family: root.face
                font.pixelSize: 14
            }
        }
    }

    property alias user: userField.input
    property alias password: passField.input

    Connections {
        target: sddm
        function onLoginFailed() {
            message.text = "Login failed"
            password.text = ""
            password.forceActiveFocus()
        }
    }

    Component.onCompleted: (user.text === "" ? user : password).forceActiveFocus()
}
