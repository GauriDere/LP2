from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html>
<head>
    <title>Simple Web Application</title>
</head>
<body>

    <header>
        <h1>My Web Page</h1>
    </header>

    <hr>

    <section>
        <h2>Practical</h2>
        <p>Deploy Simple Web Application on Google Cloud</p>
    </section>

    <section>
        <h2>Steps</h2>
        <ol>
            <li>Login on Google Cloud Platform</li>
            <li>Open Google Cloud Console</li>
            <li>Clone GitHub Repository</li>
            <li>Execute GitHub Repository</li>
        </ol>
    </section>

    <section>
        <h2>Table Example</h2>
        <table border="1" cellpadding="10">
            <tr>
                <th>Sr. no.</th>
                <th>Cloud Provider</th>
            </tr>
            <tr>
                <td>1.</td>
                <td>Amazon AWS</td>
            </tr>
            <tr>
                <td>2.</td>
                <td>Microsoft Azure</td>
            </tr>
            <tr>
                <td>3.</td>
                <td>Google Cloud</td>
            </tr>
        </table>
    </section>

</body>
</html>
"""

if __name__ == "__main__":
    app.run(debug=True)
