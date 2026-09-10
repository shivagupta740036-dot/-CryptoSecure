function caesarCipher(text, shift) {

    let result = "";

    for (let i = 0; i < text.length; i++) {

        let char = text[i];

        if (char >= 'A' && char <= 'Z') {

            let code =
                ((char.charCodeAt(0) - 65 + shift) % 26 + 26) % 26;

            result += String.fromCharCode(code + 65);

        }

        else if (char >= 'a' && char <= 'z') {

            let code =
                ((char.charCodeAt(0) - 97 + shift) % 26 + 26) % 26;

            result += String.fromCharCode(code + 97);

        }

        else {

            result += char;

        }
    }

    return result;
}


function encryptCaesar() {

    const message =
        document.getElementById("message").value;

    const shift =
        parseInt(document.getElementById("shift").value);


    if (!message) {
        alert("Please enter a message.");
        return;
    }


    const result =
        caesarCipher(message, shift);

    document.getElementById("result").value = result;
}


function decryptCaesar() {

    const message =
        document.getElementById("message").value;

    const shift =
        parseInt(document.getElementById("shift").value);


    if (!message) {
        alert("Please enter a message.");
        return;
    }


    const result =
        caesarCipher(message, -shift);

    document.getElementById("result").value = result;
}


function clearCaesar() {

    document.getElementById("message").value = "";

    document.getElementById("result").value = "";

    document.getElementById("shift").value = 3;
}
