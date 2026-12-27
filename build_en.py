"""Adds a language switch to the Spanish page and writes en/index.html from it with a table of texts.
Run from C:/Dev/AtalayaRF. Running it again is safe: the switch is added once."""
import pathlib
import re

src = pathlib.Path("index.html")
s = src.read_bytes().decode("utf-8").replace("\r\n", "\n")

if 'class="lang"' not in s:
    a = "  .cta { display: inline-block;"
    assert s.count(a) == 1
    s = s.replace(a, "  .bar .lang { font-weight: 700; font-size: 14px; text-decoration: none; border: 1px solid var(--ink); padding: 6px 10px; margin-right: -16px; }\n"
                     "  .bar .lang:hover { background: var(--ink); color: var(--paper); }\n" + a)
    a = "    .bar .cta { margin-left: auto; padding: 10px 16px; }"
    assert s.count(a) == 1
    s = s.replace(a, "    .bar .lang { margin-left: auto; }\n    .bar .cta { padding: 10px 16px; }")
    a = '    </nav>\n    <a class="cta" href="#contacto">Hablemos</a>'
    assert s.count(a) == 1
    s = s.replace(a, '    </nav>\n    <a class="lang" href="en/" lang="en" aria-label="English version">EN</a>\n    <a class="cta" href="#contacto">Hablemos</a>')
    a = '<link rel="canonical" href="https://atalayarf.com/">'
    assert s.count(a) == 1
    s = s.replace(a, a + '\n<link rel="alternate" hreflang="es" href="https://atalayarf.com/">\n<link rel="alternate" hreflang="en" href="https://atalayarf.com/en/">')
    src.write_bytes(s.encode("utf-8"))

T = [
    ('<html lang="es">', '<html lang="en">'),
    ("<title>Atalaya RF | Detección y localización pasiva por radio</title>", "<title>Atalaya RF | Passive radio detection and location</title>"),
    ('content="Investigación aplicada en radiofrecuencia: control de celulares de contrabando en cárceles sin afectar a los vecinos, internet satelital y alerta temprana de drones. Programa en curso, con plataforma propia."',
     'content="Applied radio-frequency research: control of contraband mobile phones in prisons without affecting the neighbours, satellite internet and early warning of drones. An ongoing programme with its own platform."'),
    ('<link rel="canonical" href="https://atalayarf.com/">', '<link rel="canonical" href="https://atalayarf.com/en/">'),
    ('<meta property="og:url" content="https://atalayarf.com/">', '<meta property="og:url" content="https://atalayarf.com/en/">'),
    ('<meta property="og:title" content="Atalaya RF | Detección y localización pasiva por radio">', '<meta property="og:title" content="Atalaya RF | Passive radio detection and location">'),
    ('content="Investigación aplicada en radiofrecuencia: celulares de contrabando en cárceles sin afectar a los vecinos, internet satelital y alerta temprana de drones."',
     'content="Applied radio-frequency research: contraband phones in prisons without affecting the neighbours, satellite internet and early warning of drones."'),
    ('aria-label="Atalaya RF, inicio"', 'aria-label="Atalaya RF, home"'),
    ('<nav aria-label="Secciones">', '<nav aria-label="Sections">'),
    ('<a class="lang" href="en/" lang="en" aria-label="English version">EN</a>', '<a class="lang" href="../" lang="es" aria-label="Versión en español">ES</a>'),
    (">El problema</a>", ">The problem</a>"),
    (">Qué hacemos</a>", ">What we do</a>"),
    (">La plataforma</a>", ">The platform</a>"),
    (">Avance</a>", ">Progress</a>"),
    (">Líneas de trabajo</a>", ">Lines of work</a>"),
    (">Hablemos</a>", ">Let's talk</a>"),
    ('alt="Simulación en tres dimensiones de un penal ficticio: azul dentro del muro, rojo en los edificios vecinos"', 'alt="Three-dimensional simulation of a fictional prison: blue inside the wall, red on the neighbouring buildings"'),
    ("<h1>Ver sin interferir</h1>", "<h1>Seeing without interfering</h1>"),
    ("<p>Investigación aplicada en detección y localización pasiva por radio. Nuestro primer programa: que un celular de contrabando dentro de una cárcel quede sin servicio y ubicado, sin tocar la señal de los vecinos.</p>",
     "<p>Applied research in passive radio detection and location. Our first programme: a contraband phone inside a prison is left without service and located, without touching the neighbours' signal.</p>"),
    (">Ver la plataforma en una llamada</a>", ">See the platform on a call</a>"),
    ('<a class="more" href="#enfoque">Cómo funciona</a>', '<a class="more" href="#enfoque">How it works</a>'),
    ("Simulación sobre un penal ficticio. Azul: adentro gana la señal del sistema. Rojo: afuera gana la del operador.", "Simulation on a fictional prison. Blue: inside, the system's signal wins. Red: outside, the operator's wins."),
    ("<h2>Desde las cárceles se extorsiona, y los inhibidores no lo resolvieron</h2>", "<h2>Extortion calls come from inside prisons, and jammers did not solve it</h2>"),
    ("O no alcanzan todas las celdas, o dejan sin servicio al barrio. Y cada bloqueo de un equipo pasa hoy por una triangulación, una validación y un acto administrativo que la autoridad reconoce no poder hacer a tiempo.",
     "Either they do not reach every cell, or they leave the neighbourhood without service. And every block of a handset goes today through a triangulation, a validation and an administrative act that the authority admits it cannot do in time."),
    ("<b>14.097</b><span>llamadas extorsivas identificadas desde cárceles entre enero de 2025 y julio de 2026. Cerca de una por hora.</span>", "<b>14,097</b><span>extortion calls identified from prisons in Colombia between January 2025 and July 2026. About one an hour.</span>"),
    ("<b>72.505</b><span>celulares decomisados en cárceles en 2025 y lo corrido de 2026.</span>", "<b>72,505</b><span>mobile phones seized in prisons in 2025 and 2026 to date.</span>"),
    ("<b>9.967</b><span>solicitudes de bloqueo ligadas a extorsión, tramitadas una por una.</span>", "<b>9,967</b><span>blocking requests linked to extortion, processed one by one.</span>"),
    ("Cifras del INPEC y de los operadores, reportadas por la prensa nacional en septiembre de 2026.", "Figures from the national prison authority (INPEC) and the operators, reported by the Colombian press in September 2026."),
    ("<h2>Diseñamos, simulamos y medimos. No vendemos equipos</h2>", "<h2>We design, simulate and measure. We do not sell equipment</h2>"),
    ("Somos independientes de los fabricantes, para que la decisión de comprar e instalar se tome con datos y no con un catálogo.", "We are independent of the makers, so that the decision to buy and install is taken on data and not on a catalogue."),
    ("<h3>Estudio de radio por establecimiento</h3>", "<h3>Radio study per establishment</h3>"),
    ("<p>Dónde irían antenas y sensores, cuál es la banda difícil y qué pasa en cada edificio vecino, piso por piso.</p>", "<p>Where antennas and sensors would go, which band is the hard one and what happens in each neighbouring building, floor by floor.</p>"),
    ("<h3>Línea base y medición</h3>", "<h3>Baseline and measurement</h3>"),
    ("<p>Medimos la señal de los operadores alrededor del penal antes y después, con indicadores definidos de antemano.</p>", "<p>We measure the operators' signal around the prison before and after, with indicators defined in advance.</p>"),
    ("<h3>Evaluación independiente</h3>", "<h3>Independent assessment</h3>"),
    ("<p>Revisamos una propuesta de acceso gestionado, o una instalación que ya existe, con herramienta propia y sin conflicto de interés.</p>", "<p>We review a managed access proposal, or an installation that already exists, with our own tool and no conflict of interest.</p>"),
    ("<h2>Por qué no un inhibidor</h2>", "<h2>Why not a jammer</h2>"),
    ("Para llegar a la última celda, unos pocos inhibidores potentes necesitan tanta potencia que se llevan por delante al barrio. El acceso gestionado usa muchas antenas de muy baja potencia.",
     "To reach the last cell, a few powerful jammers need so much power that they take the neighbourhood with them. Managed access uses many antennas of very low power."),
    ('alt="Mapa en tres dimensiones: los edificios alrededor del penal aparecen en rojo y naranja"', 'alt="Three-dimensional map: the buildings around the prison appear in red and orange"'),
    ("<h3>Cuatro inhibidores potentes</h3>", "<h3>Four powerful jammers</h3>"),
    ("<dt>82</dt><dd>edificios vecinos sin servicio</dd>", "<dt>82</dt><dd>neighbouring buildings without service</dd>"),
    ("<dt>85</dt><dd>con servicio degradado</dd>", "<dt>85</dt><dd>with degraded service</dd>"),
    ('alt="El mismo mapa con acceso gestionado: los edificios vecinos aparecen en verde"', 'alt="The same map with managed access: the neighbouring buildings appear in green"'),
    ("<h3>Acceso gestionado</h3>", "<h3>Managed access</h3>"),
    ("<dt>0</dt><dd>edificios vecinos sin servicio</dd>", "<dt>0</dt><dd>neighbouring buildings without service</dd>"),
    ("<dt>1</dt><dd>con servicio degradado</dd>", "<dt>1</dt><dd>with degraded service</dd>"),
    ("</i>Vecinos sin servicio</li>", "</i>Neighbours without service</li>"),
    ("</i>Servicio degradado</li>", "</i>Degraded service</li>"),
    ("</i>Interferencia sobre el criterio</li>", "</i>Interference above the criterion</li>"),
    ("</i>Vecinos sin efecto</li>", "</i>Neighbours unaffected</li>"),
    ("</i>Interior del penal</li>", "</i>Inside the prison</li>"),
    ("Simulación a 700 MHz sobre 189 edificios evaluados, con la señal del operador calibrada con mediciones reales. El acceso gestionado está en su peor caso, a plena carga. El montaje de inhibidores es un ejemplo, no la instalación de ningún penal.",
     "Simulation at 700 MHz over 189 buildings evaluated, with the operator's signal calibrated with real measurements. Managed access is shown in its worst case, at full load. The jammer layout is an example, not the installation of any prison."),
    ("<h2>Cómo funciona el acceso gestionado</h2>", "<h2>How managed access works</h2>"),
    ("Es un enfoque que ya se usa en otros países. No lo inventamos: lo adaptamos a cárceles urbanas, rodeadas de casas.", "It is an approach already used in other countries. We did not invent it: we adapt it to urban prisons, surrounded by houses."),
    ("<h3>Captar</h3><p>Antenas de muy baja potencia dentro del penal. El celular de adentro se conecta a ellas; el del vecino sigue en su red.</p>", "<h3>Capture</h3><p>Antennas of very low power inside the prison. The phone inside connects to them; the neighbour's stays on its network.</p>"),
    ("<h3>Decidir</h3><p>El personal autorizado y las llamadas de emergencia pasan. El resto queda conectado, sin servicio.</p>", "<h3>Decide</h3><p>Authorized staff and emergency calls go through. The rest stays connected, without service.</p>"),
    ("<h3>Ubicar</h3><p>Sensores que solo reciben ubican el equipo por pabellón, sin leer contenido ni identidades del aire.</p>", "<h3>Locate</h3><p>Receive-only sensors locate the handset by wing, without reading content or identities off the air.</p>"),
    ("<h3>Registrar</h3><p>Equipo, línea, lugar y hora, en un registro que no se puede alterar sin dejar rastro.</p>", "<h3>Record</h3><p>Handset, line, place and time, in a log that cannot be altered without leaving a trace.</p>"),
    ("<h2>Una plataforma propia, construida y probada</h2>", "<h2>Our own platform, built and tested</h2>"),
    ("Lo que afirmamos sale de una herramienta que corre hoy y que mostramos en vivo. Esto es lo que ya hace.", "What we state comes from a tool that runs today and that we show live. This is what it already does."),
    ("<h3>Cobertura y contención</h3><p>Dónde gana la señal del sistema y dónde la del operador, edificio por edificio y piso por piso, en las seis bandas móviles del país y para los tres operadores nacionales.</p>",
     "<h3>Coverage and containment</h3><p>Where the system's signal wins and where the operator's does, building by building and floor by floor, on the country's six mobile bands and for its three national operators.</p>"),
    ("<h3>Red celular completa</h3><p>Núcleo de red y teléfonos virtuales en 5G, 4G y 2G: el personal autorizado pasa, el equipo no autorizado queda sin servicio y la llamada de emergencia sale.</p>",
     "<h3>A complete mobile network</h3><p>Core network and virtual phones in 5G, 4G and 2G: authorized staff get service, an unauthorized handset is left without it and the emergency call goes out.</p>"),
    ("<h3>Localización por pabellón</h3><p>Sensores que solo reciben ubican el equipo y dicen con qué confianza. En la corrida de demostración, 48 de 48 equipos quedaron en el pabellón correcto.</p>",
     "<h3>Location by wing</h3><p>Receive-only sensors locate the handset and say with what confidence. In the demonstration run, 48 of 48 handsets were placed in the right wing.</p>"),
    ("<h3>Centro de control</h3><p>Alertas en vivo, casos con plazo, la solicitud de bloqueo lista para el operador y una vista nacional que ordena varios establecimientos por lo que necesita atención.</p>",
     "<h3>Control centre</h3><p>Live alerts, cases with a deadline, the blocking request ready for the operator and a national view that orders several establishments by what needs attention.</p>"),
    ("<h3>Integridad</h3><p>Dos personas para cada autorización, una de ellas externa, y un registro encadenado que delata cualquier borrado. Las señales que produce son pistas para un inspector, no pruebas contra nadie.</p>",
     "<h3>Integrity</h3><p>Two people for every authorization, one of them from outside, and a chained log that gives away any deletion. The signs it raises are leads for an inspector, not proof against anyone.</p>"),
    ("<h3>Incertidumbre a la vista</h3><p>Cada diseño se sortea cien veces con muros y redes distintos, y se dice en cuántos de esos casos no se afecta a ningún vecino. La banda difícil queda señalada, no escondida.</p>",
     "<h3>Uncertainty in plain view</h3><p>Every design is drawn a hundred times with different walls and networks, and we say in how many of those cases no neighbour is affected. The hard band is pointed out, not hidden.</p>"),
    ("<h3>Varios establecimientos</h3><p>Seis penales modelados con el mismo método, urbanos y rurales, con el relieve del terreno: uno con mediciones de campo y cinco como estudio de escritorio.</p>",
     "<h3>Several establishments</h3><p>Six prisons modelled with the same method, urban and rural, with the terrain: one with field measurements and five as desk studies.</p>"),
    ("<h3>Equipos reales</h3><p>Una base de más de cien productos del mercado comparados con lo que la simulación exige, y solicitudes de cotización que salen del diseño, sin compromiso con ningún fabricante.</p>",
     "<h3>Real equipment</h3><p>A database of more than a hundred products on the market compared with what the simulation requires, and requests for quotation that come out of the design, with no commitment to any maker.</p>"),
    ("<h2>Un programa de investigación en curso</h2>", "<h2>An ongoing research programme</h2>"),
    ("La plataforma está construida y calibrada con una medición de campo. Lo que sigue es medir más, pasar al laboratorio y llegar a un piloto.", "The platform is built and calibrated with a field measurement. What comes next is to measure more, move to the laboratory and reach a pilot."),
    ("</i>Hecho</h3>", "</i>Done</h3>"),
    ("<li>Simulador de cobertura en 2D y 3D, con todas las bandas y operadores</li><li>Red celular virtual en 5G, 4G y 2G con teléfonos virtuales</li><li>Centro de control con alertas, casos, auditoría y vista nacional</li><li>Detección de wifi no autorizado y estudio de internet satelital</li><li>Alerta temprana de drones, solo por escucha</li>",
     "<li>Coverage simulator in 2D and 3D, with every band and operator</li><li>Virtual mobile network in 5G, 4G and 2G with virtual phones</li><li>Control centre with alerts, cases, audit trail and national view</li><li>Detection of unauthorized Wi-Fi and a study of satellite internet</li><li>Early warning of drones, by listening only</li>"),
    ("</i>Medido</h3>", "</i>Measured</h3>"),
    ("<li>La señal real de un operador alrededor de un penal urbano, en un recorrido a pie</li><li>Con esa medida se calibró la simulación</li>", "<li>The real signal of one operator around an urban prison, on a walk</li><li>The simulation was calibrated with that measurement</li>"),
    ("</i>Lo que sigue</h3>", "</i>What comes next</h3>"),
    ("<li>Medir a los demás operadores</li><li>Teléfonos reales en un laboratorio blindado</li><li>Un piloto con un operador aliado y los permisos de espectro del caso</li>", "<li>Measure the other operators</li><li>Real phones in a shielded laboratory</li><li>A pilot with a partner operator and the spectrum permits it requires</li>"),
    ("<h2>Reglas que no cambiamos</h2>", "<h2>Rules we do not change</h2>"),
    ("<b>Sin inhibidores</b><span>No los diseñamos ni los probamos.</span>", "<b>No jammers</b><span>We neither design nor test them.</span>"),
    ("<b>Sensores que solo reciben</b><span>Miden energía y tiempo. No leen llamadas, mensajes ni identidades del aire.</span>", "<b>Receive-only sensors</b><span>They measure energy and timing. They read no calls, messages or identities off the air.</span>"),
    ("<b>Con los operadores</b><span>El acceso gestionado se hace con ellos, no suplantándolos.</span>", "<b>With the operators</b><span>Managed access is done with them, not by impersonating them.</span>"),
    ("<b>Nada al aire sin permiso</b><span>Las pruebas con radio se hacen en simulación o dentro de un recinto blindado.</span>", "<b>Nothing on the air without a permit</b><span>Radio tests are done in simulation or inside a shielded enclosure.</span>"),
    ("<b>Las emergencias pasan</b><span>Siempre, también desde un equipo bloqueado.</span>", "<b>Emergency calls go through</b><span>Always, from a blocked handset too.</span>"),
    ("<b>Cifras con su origen</b><span>Lo simulado se llama simulación. No prometemos precisión que no hemos medido.</span>", "<b>Figures with their origin</b><span>What is simulated is called simulation. We promise no accuracy we have not measured.</span>"),
    ("<h2>Líneas de trabajo</h2>", "<h2>Lines of work</h2>"),
    ("<h3>Celulares en cárceles</h3><p>La línea principal: acceso gestionado, localización y contención hacia el barrio.</p>", "<h3>Mobile phones in prisons</h3><p>The main line: managed access, location and containment towards the neighbourhood.</p>"),
    ("<h3>Internet satelital</h3><p>No pasa por la red celular. Detectamos y ubicamos su wifi, señalamos dónde una antena tendría cielo abierto y preparamos la solicitud al operador satelital, que es quien puede negar el servicio.</p>",
     "<h3>Satellite internet</h3><p>It does not go through the mobile network. We detect and locate its Wi-Fi, point out where a dish would have open sky and prepare the request to the satellite operator, which is the one that can deny the service.</p>"),
    ('alt="Vista en tres dimensiones de un vuelo simulado: la trayectoria de un dron sobre el terreno, hasta el muro"', 'alt="Three-dimensional view of a simulated flight: the path of a drone over the terrain, up to the wall"'),
    ("<h3>Drones</h3><p>Alerta temprana por escucha: receptores en el muro oyen el enlace de radio de un dron, dan aviso y levantan la alarma cuando su rumbo lleva al muro. Solo detección: no se interfiere ni se derriba.</p>",
     "<h3>Drones</h3><p>Early warning by listening: receivers on the wall hear a drone's radio link, give a notice and raise the alarm when its course leads to the wall. Detection only: nothing is interfered with or brought down.</p>"),
    ("<h2>Lo mostramos funcionando</h2>", "<h2>We show it working</h2>"),
    ("<p>Si trabaja en una entidad del sector, en un operador o en una universidad, le mostramos la plataforma funcionando en una videollamada de 20 a 30 minutos.</p>",
     "<p>If you work at a public body in the sector, an operator or a university, we will show you the platform running on a 20 to 30 minute video call.</p>"),
    (">Escribir por LinkedIn</a>", ">Write on LinkedIn</a>"),
    ('<p style="max-width:44ch">Investigación aplicada en radiofrecuencia. Detección y localización pasiva por radio, desde Colombia.</p>', '<p style="max-width:44ch">Applied radio-frequency research. Passive radio detection and location, from Colombia.</p>'),
    ("<h4>Esta página</h4>", "<h4>This page</h4>"),
    ("<h4>Líneas de trabajo</h4>", "<h4>Lines of work</h4>"),
    (">Celulares en cárceles</a>", ">Mobile phones in prisons</a>"),
    (">Internet satelital</a>", ">Satellite internet</a>"),
    (">Contacto</a>", ">Contact</a>"),
    ('<p class="fine">Los resultados que se muestran son de simulación, salvo donde se indica.</p>', '<p class="fine">The results shown are from simulation, except where stated.</p>'),
]

e = s
for a, b in T:
    assert a in e, a[:80]
    e = e.replace(a, b)
e = e.replace('src="img/', 'src="../img/').replace('hreflang="es" href="https://atalayarf.com/en/"', 'hreflang="es" href="https://atalayarf.com/"')
e = e.replace('content="https://atalayarf.com/en/img/', 'content="https://atalayarf.com/img/')
pathlib.Path("en").mkdir(exist_ok=True)
pathlib.Path("en/index.html").write_bytes(e.encode("utf-8"))

body = re.sub(r"<style.*?</style>|<svg.*?</svg>|<[^>]+>", " ", e[e.index("<body"):], flags=re.S)
left = sorted(set(re.findall(r"\b\w*[áéíóúñ¿¡]\w*\b", body)))
print("spanish-looking words left:", left)
