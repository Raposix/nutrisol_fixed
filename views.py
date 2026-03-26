from flask import Blueprint, render_template, request

views = Blueprint("views", __name__)


@views.route("/")
def home():
    return render_template("index.html")


@views.route("/calc", methods=["GET", "POST"])
def calculadoras():
    resultado_peso = None
    resultado_altura = None
    
    if request.method == "POST":
        tipo_calculo = request.form.get("tipo_calculo")
        
        if tipo_calculo == "peso":
            sexo = request.form.get("sexo")
            cb = request.form.get("cb")
            cp = request.form.get("cp")
            pcse = request.form.get("pcse")
            aj = request.form.get("aj")

            if sexo and cb and cp and pcse and aj:
                cb = float(cb)
                cp = float(cp)
                pcse = float(pcse)
                aj = float(aj)

                if sexo == "Masculino":
                    resultado_peso = (1.73 * cb) + (0.98 * cp) + (0.37 * pcse) + (1.16 * aj) - 81.69
                else:
                    resultado_peso = (0.98 * cb) + (1.27 * cp) + (0.40 * pcse) + (1.09 * aj) - 62.35
                
                resultado_peso = round(resultado_peso, 2)
        
        elif tipo_calculo == "altura":
            sexo = request.form.get("sexo")
            aj = request.form.get("aj")
            idade = request.form.get("idade")

            if sexo and aj and idade:
                aj = float(aj)
                idade = float(idade)

                if sexo == "Masculino":
                    resultado_altura = (2.03 * aj) - (0.04 * idade) + 64.19
                else:
                    resultado_altura = (1.83 * aj) - (0.24 * idade) + 84.88
                
                resultado_altura = round(resultado_altura, 2)

    return render_template("calc.html", 
                         resultado_peso=resultado_peso, 
                         resultado_altura=resultado_altura)