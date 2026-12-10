async function speak() {
  const text = document.getElementById('text').value;
  if (!text) {
    alert('Please type something!');
    return;
  }
  const res = await fetch('http://127.0.0.1:5000/speak', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text: text })
  });
  const blob = await res.blob();
  const url = URL.createObjectURL(blob);
  const audio = document.getElementById('audio');
  audio.src = url;
  audio.style.display = 'block';
  audio.play();
}
