def resumir_calificacion(calificacion):
    menor=min(calificacion)
    mayor=max(calificacion)
    promedio=sum(calificacion)/len(calificacion)
    return menor, mayor, promedio
minima, maximaa, media = resumir_calificacion([80,90,100])
print(minima,maximaa,media)