
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Mei Mei Cat 🐱</title>

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    min-height: 100vh;
    background: #17151d;
    color: white;
    font-family: Arial, sans-serif;
    display: flex;
    justify-content: center;
    align-items: center;
    text-align: center;
}

.container {
    padding: 25px;
}

h1 {
    font-size: 38px;
    color: #ffb6d5;
}

.paw {
    font-size: 150px;
    cursor: pointer;
    display: inline-block;
    user-select: none;
    transition: transform 0.12s;
    touch-action: manipulation;
}

.paw:active {
    transform: scale(0.8) rotate(-15deg);
}

.counter {
    font-size: 26px;
    margin: 20px;
    color: #ffb6d5;
}

button {
    background: #ff8fc1;
    color: #241522;
    border: none;
    padding: 13px 25px;
    border-radius: 20px;
    font-size: 17px;
    cursor: pointer;
}

#message {
    color: #ffc6df;
    font-size: 18px;
    min-height: 25px;
}
</style>
</head>

<body>
<div class="container">

    <h1>Mei Mei Cat 🐱</h1>

    <p>Нажимай на лапку!</p>

    <div class="paw" id="paw">🐾</div>

    <div class="counter">
        Тапы: <span id="count">0</span>
    </div>

    <p id="message">Мей Мей ждёт твоих тапов ❤️</p>

    <button onclick="resetCount()">Сбросить</button>

</div>

<script>
let taps = 0;

const paw = document.getElementById("paw");

paw.addEventListener("click", function() {
    taps++;

    document.getElementById("count").textContent = taps;

    document.getElementById("message").textContent =
        "Мяу! ❤️ Ещё один тап!";
});

function resetCount() {
    taps = 0;
    document.getElementById("count").textContent = taps;
    document.getElementById("message").textContent =
        "Мей Мей ждёт твоих тапов ❤️";
}
</script>

</body>
</html>
