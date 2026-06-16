from flask import Flask, render_template, request, jsonify
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import nltk
nltk.download('punkt')

app = Flask(__name__)

checkpoint = "sshleifer/distilbart-cnn-12-6"
tokenizer = AutoTokenizer.from_pretrained(checkpoint)
model = AutoModelForSeq2SeqLM.from_pretrained(checkpoint)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/summarize', methods=['POST'])
def summarize():
    file_content = request.form['file_content']
    sentences = nltk.tokenize.sent_tokenize(file_content)
    chunks = []
    chunk = ""
    for sentence in sentences:
        combined_length = len(tokenizer.tokenize(sentence)) + len(tokenizer.tokenize(chunk))
        if combined_length <= tokenizer.max_len_single_sentence:
            chunk += sentence + " "
        else:
            chunks.append(chunk.strip())
            chunk = sentence + " "
    chunks.append(chunk.strip())

    summary = ""
    for chunk in chunks:
        inputs = tokenizer(chunk, return_tensors="pt")
        output = model.generate(**inputs)
        summary += tokenizer.decode(output[0], skip_special_tokens=True) + " "
        print(summary)

    return jsonify({'summary': summary})

if __name__ == '__main__':
    app.run(debug=True)