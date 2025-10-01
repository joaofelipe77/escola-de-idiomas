from django.shortcuts import render

CURSOS = {
    "alemao": 300,
    "ucraniano": 250,
    "frances": 280,
    "ingles": 200,
    "russo": 400,
    "italiano":150,
}

def calcular_cursos(request):
    total = 0
    desconto = 0
    total_com_desconto = 0
    cursos_escolhidos = []

    if request.method == "POST":
        escolhidos = request.POST.getlist("cursos")
        for curso in escolhidos:
            preco = CURSOS.get(curso, 0)
            cursos_escolhidos.append({
                "nome": curso,
                "preco": preco
            })
            total += preco

        # aplica desconto se forem 3 ou mais cursos
        if len(cursos_escolhidos) >= 3:
            desconto = total * 0.10
            total_com_desconto = total - desconto
        else:
            total_com_desconto = total

    return render(request, "temp_cursos.html", {
        "cursos": CURSOS,
        "cursos_escolhidos": cursos_escolhidos,
        "total": total,
        "desconto": desconto,
        "total_com_desconto": total_com_desconto
    })

Cursos = {
    "alemao": {"preco": 300, "professor": "Hans Müller"},
    "ucraniano": {"preco": 250, "professor": "Olena Ivanenko"},
    "frances": {"preco": 280, "professor": "Pierre Dubois"},
    "ingles": {"preco": 200, "professor": "ethan willians"},
    "russo": {"preco": 400, "professor": "viktor ivanov"},
    "italiano": {"preco": 150, "professor": "franchesco ferrari"}
}

def listar_cursos(request):
    return render(request, "temp_professores.html", {"cursos": Cursos})

def cadastro(request):
    if request.method == "POST":
        nome = request.POST.get("nome")
        email = request.POST.get("email")
        telefone = request.POST.get("telefone")
        idioma = request.POST.get("idioma")

        # Aqui não salva em banco, só mostra na tela
        context = {
            "nome": nome,
            "email": email,
            "telefone": telefone,
            "idioma": idioma,
            "enviado": True
        }
        return render(request, "temp_cadastro.html", context)

    return render(request, "temp_cadastro.html")