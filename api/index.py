from flask import Flask, render_template, request
import time

app = Flask(__name__, template_folder="../templates")


def computeLPSArray(pat):

    m = len(pat)
    lps = [0] * m

    length = 0
    i = 1

    while i < m:

        if pat[i] == pat[length]:

            length += 1
            lps[i] = length
            i += 1

        else:

            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def KMPSearch(pat, txt):

    m = len(pat)
    n = len(txt)

    lps = computeLPSArray(pat)

    i = 0
    j = 0

    positions = []

    while i < n:

        if pat[j] == txt[i]:
            i += 1
            j += 1

        if j == m:
            positions.append(i - j)
            j = lps[j - 1]

        elif i < n and pat[j] != txt[i]:

            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return positions


@app.route("/", methods=["GET", "POST"])
def home():

    result = []
    execution_time = None
    txt_length = None
    pat_length = None
    matches = 0

    if request.method == "POST":

        txt = request.form["text"]
        pat = request.form["pattern"]

        stime = time.time()

        result = KMPSearch(pat, txt)

        etime = time.time()

        execution_time = etime - stime
        txt_length = len(txt)
        pat_length = len(pat)
        matches = len(result)

    return render_template(
        "index.html",
        result=result,
        execution_time=execution_time,
        txt_length=txt_length,
        pat_length=pat_length,
        matches=matches
    )


app = app

if __name__ == "__main__":
    app.run(debug=True)
