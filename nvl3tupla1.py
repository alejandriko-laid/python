alumno = {
    "nombre": "Carlos" ,
    "edad": 19,
    "notas": {
        "matematicas": 85,
        "fisica" : 90,
        "quimica" : 78 
    }
}
print("Nota de Fisica:", alumno["notas"]["fisica"])
for materia, nota in alumno["notas"].items():
    print(materia,nota)