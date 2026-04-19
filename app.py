
@app.route("/date34", methods=["GET", "POST"])
def date34():

    if request.method == "POST":

        phone = request.form.get("phone")
        date = request.form.get("date")

        return render_template(
            "result34.html",
            phone=phone,
            date=date
        )

    return render_template("index34.html")
