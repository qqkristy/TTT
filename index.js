var turn = 0; // 0 = O's turn, 1 = X's turn
var gameOver = false;

function setStatus(message) {
  document.getElementById('status').innerText = message;
}

function currentPlayer() {
  return turn === 0 ? 'O' : 'X';
}

function playRound(oOrx) {
  if (gameOver) {
    return;
  }

  if (oOrx.innerText !== "") {
    setStatus("Please select an empty box! (" + currentPlayer() + "'s turn)");
    return;
  }

  oOrx.innerText = currentPlayer();
  turn = turn === 0 ? 1 : 0;

  if (checkRow()) {
    // The player who just moved is the opposite of the current turn
    setStatus((turn === 0 ? 'X' : 'O') + " Wins!!");
    gameOver = true;
  }
  else if (boxFull()) {
    setStatus("Game over! It's a draw.");
    gameOver = true;
  }
  else {
    setStatus(currentPlayer() + "'s turn");
  }
}

function boxFull() {
  for (var i = 1; i <= 3; i++) {
    for (var j = 1; j <= 3; j++) {
      var element = document.getElementById('ttt' + i + j);
      if (element.innerText == "") {
        return false;
      }
    }
  }
  return true;
}

function checkRow() {
  var element11 = document.getElementById('ttt11');
  var element12 = document.getElementById('ttt12');
  var element13 = document.getElementById('ttt13');
  var element21 = document.getElementById('ttt21');
  var element22 = document.getElementById('ttt22');
  var element23 = document.getElementById('ttt23');
  var element31 = document.getElementById('ttt31');
  var element32 = document.getElementById('ttt32');
  var element33 = document.getElementById('ttt33');

  // Check the mark of the player who just moved
  var text;
  if (turn === 0) {
    text = 'X';
  } else {
    text = 'O';
  }

  if (element11.innerText == text && element12.innerText == text && element13.innerText == text) {
    return true;
  }
  if (element21.innerText == text && element22.innerText == text && element23.innerText == text) {
    return true;
  }
  if (element31.innerText == text && element32.innerText == text && element33.innerText == text) {
    return true;
  }
  if (element11.innerText == text && element21.innerText == text && element31.innerText == text) {
    return true;
  }
  if (element12.innerText == text && element22.innerText == text && element32.innerText == text) {
    return true;
  }
  if (element13.innerText == text && element23.innerText == text && element33.innerText == text) {
    return true;
  }
  if (element11.innerText == text && element22.innerText == text && element33.innerText == text) {
    return true;
  }
  if (element13.innerText == text && element22.innerText == text && element31.innerText == text) {
    return true;
  }

  return false;
}

function clearTable() {
  for (var i = 1; i <= 3; i++) {
    for (var j = 1; j <= 3; j++) {
      document.getElementById('ttt' + i + j).innerText = "";
    }
  }
  turn = 0;
  gameOver = false;
  setStatus(currentPlayer() + "'s turn");
}
