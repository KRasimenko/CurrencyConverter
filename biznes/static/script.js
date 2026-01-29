function updateRates() {
    fetch("/update")
        .then(r => r.json())
        .then(data => {
            document.getElementById("update").innerText = "Курсы обновлены";
        });
}


function convert() {
    let amount = document.getElementById("amount").value;
    let from = document.getElementById("from").value;
    let to = document.getElementById("to").value;

    fetch(`/convert?from=${from}&to=${to}&amount=${amount}`)
        .then(r => r.json())
        .then(data => {
            if (data.error) {
                document.getElementById("result").innerText = data.error;
            } else {
                document.getElementById("result").innerText =
                    "Результат: " + data.result;
            }
        });
}
