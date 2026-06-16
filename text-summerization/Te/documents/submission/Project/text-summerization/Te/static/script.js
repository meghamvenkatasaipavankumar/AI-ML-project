function summarizeText() {
    var inputText = document.getElementById('input-text').value;
    fetch('/summarize', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded'
      },
      body: 'file_content=' + inputText
    })
    .then(response => response.json())
    .then(data => {
      document.getElementById('output-text').value = data.summary;
    })
    .catch(error => console.error('Error:', error));
  }
  