def crear_perfil(nombre, **datos):
    return {"numero_control": "22310045", "nombre": nombre, **datos}

perfil = crear_perfil("ana", semestre="3 semestre", carrera="sistemas")
perfil2 = crear_perfil("luis", semestre="3 semestre", carrera="programacion")

print(perfil["numero_control"], perfil["nombre"], perfil["semestre"], perfil["carrera"],)
print(perfil["numero_control"], perfil2["nombre"], perfil2["semestre"], perfil2["carrera"],)