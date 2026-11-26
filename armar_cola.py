"""Calendario de @wiwamed.co: reels nuevos a las 7:00 p. m. e historias a las 9:00 a. m., 1:00 p. m. y 8:00 p. m.
(el reel de la 1:00 p. m. ya va por Business Suite). Uso: python armar_cola.py -> cola.json"""
import json, datetime as dt

PIE = ("\n\n📲 Agenda tu valoración por WhatsApp: 304 447 4012\n📍 Av. 1E #20-22, barrio Blanco, Cúcuta\n"
       "🌐 wiwamedicalcenter.com")

REELS = [  # (fecha, id, texto, hashtags) — sin marcas (pedido del doctor)
    ('2026-11-27', 'labios_frente',
     "2 en 1 ✨ Labios + frente en un solo protocolo: ácido hialurónico para darle volumen y proyección a tus labios "
     "y toxina botulínica para suavizar las líneas de expresión de la frente. Beneficio de temporada, solo por pocos días.",
     "#labios #toxinabotulinica #acidohialuronico #armonizacionfacial #medicinaestetica #cucuta #wiwamedicalcenter"),
    ('2026-11-28', 'seis_sesiones',
     "Frena aquí si quieres rejuvenecer tu rostro antes de que termine el año ✋ 6 sesiones para tensar, tonificar y "
     "mejorar la calidad de tu piel + 1 sesión completa de toxina botulínica para las líneas de expresión. "
     "Beneficio exclusivo de temporada, con respaldo médico.",
     "#rejuvenecimientofacial #toxinabotulinica #flacidez #medicinaestetica #cucuta #wiwamedicalcenter"),
    ('2026-11-29', 'regalate',
     "Antes de que se termine el año, regálate ese cambio que llevas postergando 🎁 Protocolos de fin de año que combinan "
     "ácido hialurónico para voluminizar y perfilar tus labios y toxina botulínica para las líneas de expresión: "
     "armonía para tu rostro.",
     "#regalate #labios #toxinabotulinica #armonizacionfacial #medicinaestetica #cucuta #wiwamedicalcenter"),
    ('2026-11-30', 'tres_mentiras',
     "3 mentiras que te dijeron sobre la toxina botulínica ❌ Que deja la cara paralizada, que si la dejas te arrugas más "
     "y que es solo para personas mayores. El Dr. Diego Serna te lo explica con criterio médico.",
     "#toxinabotulinica #mitosyverdades #prevencion #medicinaestetica #cucuta #wiwamedicalcenter"),
    ('2026-12-01', 'gluteos',
     "¿Glúteos con más forma, proyección y firmeza sin prótesis y sin incapacidad? 🍑 Bioestimuladores de colágeno para "
     "la calidad de la piel y la celulitis + electroestimulación para la tonicidad muscular. Colágeno + músculo = firmeza.",
     "#gluteos #bioestimuladores #colageno #celulitis #medicinaestetica #cucuta #wiwamedicalcenter"),
    ('2026-12-02', 'error_30',
     "El error más común después de los 30: esperar a que se marque la arruga para empezar a cuidarte ⏳ La medicina "
     "estética moderna es para prevenir y mantener el colágeno activo de tu piel. Envejece sin que nadie note qué te "
     "haces y sin cirugía.",
     "#prevencion #colageno #antienvejecimiento #medicinaestetica #cucuta #wiwamedicalcenter"),
    ('2026-12-03', 'nueva_era',
     "La nueva era de los inyectables 💉✨ Resultados naturales e imperceptibles: preventivo, personalizado y planificado. "
     "Mejorar volúmenes, soporte y calidad de piel respetando tu anatomía, nunca distorsionar tu rostro.",
     "#inyectables #resultadosnaturales #armonizacionfacial #medicinaestetica #cucuta #wiwamedicalcenter"),
    ('2026-12-04', 'abdomen',
     "No llegues a las fiestas de fin de año ocultando tu abdomen con fajas o ropa holgada 🎄 Todavía estás a tiempo de "
     "trabajar esa grasa localizada sin quirófano ni incapacidad, con tecnologías médicas y criolipólisis, para recuperar "
     "tu cintura.",
     "#abdomen #grasalocalizada #criolipolisis #sinquirofano #medicinaestetica #cucuta #wiwamedicalcenter"),
]

# historias con reels ya publicados en la cuenta (id de Instagram, nota). Revisados cuadro a cuadro: todos de WIWA
# Medical, <= 60 s, sin promos con fecha. Fuera: >60 s, Hydra (marca en el video), promos, duplicados.
IG = [
    ('18063009698654429', 'Mitos y verdades de la toxina'), ('18111114779617118', 'Depilación láser: no en cualquier manos'),
    ('17869770447659672', 'Hábitos que envejecen la piel'), ('18204789604343210', 'Corporal: el inicio del cambio'),
    ('18023976512869654', 'Perfila tu nariz sin cirugía'), ('17891374818435993', 'Fatiga: sueroterapia'),
    ('18444456745182513', 'Hilos PDO / colágeno'), ('18418526791148424', 'Cicatrices de acné'),
    ('18146947750484942', 'Depilación láser masculina'), ('18095670514923247', 'Labios: rejuvenecer'),
    ('17913760968521744', 'Formación médica: conocimiento'), ('18069287579264944', 'Postoperatorio seguro'),
    ('17975293697898305', 'Conoce al Dr. Diego Serna'), ('18053064353107215', 'Protector solar todos los días'),
    ('18141381706515050', 'Rinomodelación'), ('17948408700256116', 'Adiós a la cuchilla'),
    ('18133117540823383', 'Esto hacemos en WIWA'), ('17873108583645784', 'Una nueva era de bienestar (web)'),
    ('17883343650547051', 'Pacientes reales'), ('18073766732606524', 'Criolipólisis resultado real'),
    ('17946850593365221', 'No es magia'), ('18511856077103600', 'Dos jeringas de ácido hialurónico'),
    ('18113768600612548', 'Rostro y cuello'), ('18028345436869779', 'Axilas Q-Switch + IPL'),
    ('18172138009479193', 'Párpados CO2 + HIFU'),
]

cola = []
for f, rid, txt, tags in REELS:
    cola.append({'tipo': 'reel', 'fecha': f, 'hora': '19', 'archivo': f'reels/{rid}.mp4',
                 'caption': txt + PIE + '\n\n' + tags, 'nota': rid})

# historias: el día después de cada reel nuevo, a las 9 a. m., se comparte ese reel (por su id ya publicado: el
# publicador lo busca por "reel_de": fecha del reel). Los 3 de Business Suite (1 p. m.) igual, al día siguiente.
fijas = {(dt.date.fromisoformat(f) + dt.timedelta(days=1)).isoformat() + ' 09': ('reel_de', f, '19', rid)
         for f, rid, _, _ in REELS}
fijas['2026-11-27 13'] = ('reel_de', '2026-11-26', '13', 'Flacidez infrarrojo (Business Suite)')
fijas['2026-12-01 13'] = ('reel_de', '2026-11-30', '13', 'Labios y contorno (Business Suite)')
fijas['2026-12-02 13'] = ('reel_de', '2026-12-01', '13', 'Cicatriz láser CO2 (Business Suite)')

slots = []
d = dt.date(2026, 11, 26)
slots.append((d, '20'))
while len(slots) < len(IG) + len(fijas):
    d += dt.timedelta(days=1)
    slots += [(d, '09'), (d, '13'), (d, '20')]
ig = iter(IG)
for d, h in slots:
    k = f'{d.isoformat()} {h}'
    e = {'tipo': 'historia', 'fecha': d.isoformat(), 'hora': h}
    if k in fijas:
        _, fr, hr, nota = fijas[k]
        e.update(fuente='reel_de', reel_fecha=fr, reel_hora=hr, nota=f'Compartir reel publicado: {nota}')
    else:
        try: mid, nota = next(ig)
        except StopIteration: continue
        e.update(fuente='instagram', ig_media_id=mid, nota=nota)
    cola.append(e)

json.dump({'cuenta': 'wiwamed.co', 'cola': cola}, open('cola.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
h = [c for c in cola if c['tipo'] == 'historia']
print(len(REELS), 'reels;', len(h), 'historias del', h[0]['fecha'], 'al', h[-1]['fecha'], h[-1]['hora'])
