from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
import plotly.express as px
import plotly.io as pio
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return redirect(request.url)
    file = request.files['file']
    if file.filename == '':
        return redirect(request.url)
    if file:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)

        try:
            df = pd.read_excel(filepath)
        except Exception as e:
            return render_template('dashboard.html', error=f"Error reading Excel file: {e}")

        plots = {}

        # 1. Message Type Count
        if 'Action' in df.columns:
            message_counts = df['Action'].value_counts().reset_index()
            message_counts.columns = ['Action', 'Count']
            fig1 = px.bar(message_counts, x='Action', y='Count', title='OCPP Message Action Counts')
            plots['message_counts'] = pio.to_html(fig1, full_html=False)
        else:
            plots['message_counts'] = "<h3>OCPP Message Action Counts</h3><p>Column 'Action' not found.</p>"

        # 2. Messages over time
        if 'Timestamp' in df.columns:
            try:
                df['Timestamp'] = pd.to_datetime(df['Timestamp'])
                messages_over_time = df.set_index('Timestamp').resample('H').size().reset_index(name='count')
                fig2 = px.line(messages_over_time, x='Timestamp', y='count', title='OCPP Messages Over Time (per hour)')
                plots['messages_over_time'] = pio.to_html(fig2, full_html=False)
            except Exception as e:
                plots['messages_over_time'] = f"<h3>Messages Over Time</h3><p>Could not process 'Timestamp' column: {e}</p>"
        else:
            plots['messages_over_time'] = "<h3>Messages Over Time</h3><p>Column 'Timestamp' not found.</p>"

        # 3. Data table view
        table_html = "<h2>Data Preview</h2>" + df.head().to_html(classes='table table-striped', index=False)

        return render_template('dashboard.html', plots=plots, table_html=table_html)

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
