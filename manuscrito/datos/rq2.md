# RQ2 — KPIs and quality metrics for precision and efficiency in computerized embroidery

Total studies with evidence: **42**

## [Miśkiewicz2026] (N° 31, 2026, Estudio de caso, Q2)
- **Title:** Implementation of Selected Assumptions of the Industry 4.0 Concept for the Clothing Sector—The Case of a Personalized Women’s Dress
- **Venue / Country:** Materials | Polonia
- **Objectives:** Objetivo general: Presentar la aplicación de principios de Industria 4.0 en el diseño y producción de un vestido femenino personalizado. Específicos: Modelar y coser virtualmente en CLO3D para reducir prototipos físicos, fabricar con máquinas de coser programadas y evaluar el aislamiento térmico de tejidos naturales.
- **Techniques / Instruments:** Software CLO3D para patronaje y prototipado virtual, CorelDRAW para visualización, máquinas de coser modernas semiautomáticas y automáticas programables, y dispositivo Alambeta para permeabilidad al aire y aislamiento térmico.
- **Evidence for P2:** Reducción del tiempo de producción (43.9% con máquinas especializadas frente a universales), reducción de prototipos físicos y repetibilidad/precisión de costura.
- **Conclusions:** El uso de CLO3D eliminó la necesidad de múltiples prototipos físicos y las máquinas programadas redujeron el tiempo de producción en 43.9% frente a máquinas universales, aunque la alta inversión inicial y el tiempo de programación limitan la rentabilidad en producción unitaria.

## [Wang2026] (N° 32, 2026, Desarrollo tecnológico, Q2)
- **Title:** AI-driven mass personalized customization in fashion: An intelligent manufacturing paradigm
- **Venue / Country:** Journal of Engineered Fibers and Fabrics | China
- **Objectives:** Objetivo general: Proponer y validar el paradigma AMPC (AI-driven Mass Personalized Customization) que integra IA generativa y manufactura adaptable en un ciclo cerrado. Específicos: Desarrollar una arquitectura de 4 capas con Data & Technology Hub y validarla mediante un caso de estudio de camisetas personalizadas.
- **Techniques / Instruments:** Capa de intención semántica basada en LLM, generación de imágenes con modelos de difusión (AIGC), algoritmos de diseño paramétrico de patrones, prueba virtual 3D (virtual try-on), CLIP Score (ViT-B/32) y métricas subjetivas (PAQ, FIC, PVR, OUS).
- **Evidence for P2:** Tiempo de preproducción (10-30 min vs 1-3 días), tasa de preparación de patrones para manufactura (70% directo, 24% corrección menor, 6% corrección sustancial), CLIP Score (0.32 ± 0.06) y satisfacción de usuario.
- **Conclusions:** AMPC comprime el ciclo de preproducción de 1-3 días a 10-30 minutos, logra 70% de patrones listos para producción sin edición manual y un CLIP Score de 0.32 ± 0.06, superando las limitaciones de la personalización modular tradicional.

## [Ye2023250] (N° 38, 2023, Desarrollo tecnológico, Q3)
- **Title:** Individualized Garment Pattern Generation in Batches Based on Biarc and Ezdxf
- **Venue / Country:** AATCC Journal of Research | China
- **Objectives:** Objetivo general: Proponer un método paramétrico de patronaje para generar patrones de prendas personalizadas por lotes de forma rápida y automática. Específicos: Combinar biarcs y la librería ezdxf, agrupar modelos corporales 3D y validar el ajuste mediante prueba virtual.
- **Techniques / Instruments:** Algoritmo paramétrico basado en biarcs (arcos dobles), librería Python ezdxf para generación de archivos DXF, modelo humano SMPL-X, agrupamiento k-means y software CLO 3D para ajuste virtual.
- **Evidence for P2:** Tiempo de generación por lotes (< 20 s para 1000 patrones personalizados) y evaluación visual de ajuste en prueba virtual 3D (CLO 3D).
- **Conclusions:** El método genera 1000 prototipos personalizados en menos de 20 segundos con buen ajuste virtual en diferentes morfologías, facilitando la personalización masiva, aunque aún no considera parámetros físicos del tejido.

## [Son2021] (N° 50, 2021, Desarrollo tecnológico, Q1)
- **Title:** Design framework for a seamless smart glove using a digital knitting system
- **Venue / Country:** Fashion and Textiles | Corea del Sur
- **Objectives:** Objetivo general: Establecer un marco de diseño y desarrollo para un guante inteligente sin costuras mediante tejido de punto digital. Específicos: Integrar componentes de sensores embebidos y diseño personalizado, fabricar prototipos para mano humana y robótica, y caracterizar su respuesta eléctrica.
- **Techniques / Instruments:** Máquina de tejido de punto digital sin costuras Shima Seiki SWG041N2 (galga 15), software CAD/CAM Apex3 (técnica intarsia y lenguaje de programación de máquina), escáner 3D DRAKE (THOR3D), máquina universal de ensayos de deformación Teraleader y microcontrolador Arduino.
- **Evidence for P2:** Densidad de puntadas real vs preestablecida (9x14/cm² vs 7.8x8.7/cm²), histéresis eléctrica y tiempo de respuesta promedio del sensor (130 ms).
- **Conclusions:** El tejido de punto digital CAD/CAM permite fabricar guantes sensores sin costuras personalizados y reproducibles, con tiempo de respuesta promedio de 130 ms, ofreciendo potencial para electrónica vestible y producción sostenible.

## [Wang2026276] (N° 60, 2026, Experimental, Conf/NR)
- **Title:** AIGC-Driven Yao Embroidery Digitization: LoRA-Enhanced Generative Modeling for Cultural Heritage Preservation and Market Innovation
- **Venue / Country:** Proceedings of the 2nd International Conference on Artificial Intelligence, Digital Media Technology and Social Computing, ICAIDS 2026 | China; Rusia
- **Objectives:** Objetivo general: Explorar la digitalización y generación de patrones de bordado tradicional Yao mediante AIGC para la preservación cultural e innovación de mercado. Específicos: Recopilar patrones Yao, entrenar un modelo LoRA sobre Stable Diffusion v1.5 y evaluar la calidad visual frente a modelos base.
- **Techniques / Instruments:** Stable Diffusion v1.5 con ajuste fino LoRA (PyTorch, GPU RTX 4070Ti), etiquetado automático WD1.4tagger, evaluación subjetiva según norma ITU-R BT.500-13, indicador de correlación cultural gamma y Coeficiente de Correlación Intraclase (ICC = 0.82).
- **Evidence for P2:** Pérdida de entrenamiento (0.13-0.15), puntuación subjetiva de calidad de imagen ITU-R BT.500-13 (0.849), correlación cultural gamma (0.85) y fiabilidad interevaluador ICC (0.82).
- **Conclusions:** El ajuste fino con LoRA (pesos 0.9 estructura / 0.8 patrón) sobre Stable Diffusion v1.5 genera patrones de bordado Yao con alta fidelidad cultural (Score = 0.849, gamma = 0.85), superando el subajuste de modelos base como tangbohu_v11 y dreamshaper_8.

## [Fial2018] (N° 74, 2018, Desarrollo tecnológico, Conf/NR)
- **Title:** Automated wet compression moulding of load-path optimised TFP preforms with low cycle times
- **Venue / Country:** IOP Conference Series: Materials Science and Engineering | Alemania
- **Objectives:** Objetivo general: Implementar un proceso automatizado de moldeo por compresión húmeda con preformas TFP (Tailored Fibre Placement) optimizadas por trayectoria de carga y bajos tiempos de ciclo. Específicos: Derivar trayectorias de bordado desde análisis numérico, fabricar preformas en máquina Tajima y moldear un reposabrazos aeronáutico.
- **Techniques / Instruments:** Análisis numérico de cargas y simulación inversa de elementos finitos mesoscópica para derivar patrones de bordado 2D, máquina de bordado Tajima para proceso TFP, y prensa de moldeo por compresión húmeda con sello flexible de silicona.
- **Evidence for P2:** Tiempo de ciclo de moldeo (5 min), peso de la pieza (66 g), fracción volumétrica de fibra local (58%) y reducción de defectos de drapeado/porosidad.
- **Conclusions:** Se demostró la viabilidad de fabricar estructuras compuestas ligeras (66 g, fracción volumétrica de fibra del 58%) con un tiempo de ciclo de moldeo de 5 minutos y reducción de defectos de drapeado, aunque se requiere mejorar utillajes metálicos y automatizar la aplicación de resina.

## [DEMENEZES2026100786] (N° 109, 2026, Experimental, Q1)
- **Title:** Actual path prediction and correction in tailored fiber placement process through a machine-learning algorithm
- **Venue / Country:** Composites Part C: Open Access | Alemania; Brasil; Italia
- **Objectives:** General: Predecir y corregir las desviaciones entre la trayectoria objetivo y la trayectoria real en el proceso de Tailored Fiber Placement (TFP) mediante un algoritmo de aprendizaje automático. Específicos: (1) Diseñar una pista de entrenamiento y un procedimiento de digitalización por imagen para medir desviaciones; (2) Analizar la sensibilidad de parámetros de costura; (3) Entrenar un modelo ML y aplicar optimización por mínimos cuadrados para generar una trayectoria objetivo corregida.
- **Techniques / Instruments:** Proceso de bordado Tailored Fiber Placement (TFP); procesamiento digital de imágenes para extraer la trayectoria real; análisis de sensibilidad; algoritmo de aprendizaje automático (Machine Learning) para predicción de desviaciones; optimización por mínimos cuadrados (forward e inverted) para corregir la trayectoria objetivo.
- **Evidence for P2:** Desviación geométrica promedio entre la trayectoria objetivo y la trayectoria real bordada (reducción de 42.5% a 55%), manteniendo precisión a altas velocidades de costura.
- **Conclusions:** La longitud de puntada (L) fue el parámetro más influyente en las desviaciones de trayectoria. El modelo de aprendizaje automático y el algoritmo de corrección redujeron la desviación promedio en ~42.5%, y al actualizarse con mediciones previas al ensayo alcanzaron una reducción de ~50.5% (hasta 55% en el resumen), permitiendo mayores velocidades de costura con precisión aceptable.

## [ZHAO2026116214] (N° 120, 2026, Experimental, Q1)
- **Title:** Study on the electrical properties and structural influence of silver-coated conductive embroidered mesh in flexible electronic clothing
- **Venue / Country:** Materials Today Communications | China
- **Objectives:** General: Evaluar cómo la geometría de mallas bordadas conductoras recubiertas de plata gobierna la durabilidad eléctrica y estructural bajo deformación, lavado e integración en prendas. Específicos: Aplicar el marco Geometría-Continuidad-Durabilidad (GCD) para comparar mallas de baja, media y alta densidad frente a una pista recta de control en formato plano y panel de chaqueta.
- **Techniques / Instruments:** Bordadora computarizada Tajima TFMX-IIC1501 (aguja 75/11, puntada lock-stitch, 450 puntadas/min, tensión 35 gf); pruebas eléctricas (resistencia/conductancia basal), 1500 ciclos de flexión, 200 ciclos de estiramiento, 10 ciclos de lavado a 40 °C y evaluación microscópica de daño estructural.
- **Evidence for P2:** Conductancia/resistencia basal, índice de continuidad de nodos, cambio porcentual de resistencia tras flexión y estiramiento, retención de conductancia tras lavado y daño estructural (desplazamiento de puntada, pérdida de recubrimiento).
- **Conclusions:** La malla de densidad media logró el mejor equilibrio entre conductividad inicial (0,0299±0,0035 S), índice de continuidad (0,88±0,03), estabilidad ante flexión/estiramiento y retención de conductancia tras lavado (82,3±4,8%), minimizando pérdida de recubrimiento y desplazamiento de puntadas.

## [STAVRAKIS2024e26069] (N° 121, 2024, Desarrollo tecnológico, Q1)
- **Title:** A fully textile-based, tunable, force and strain sensing resistor for e-textile applications
- **Venue / Country:** Heliyon | Serbia
- **Objectives:** General: Desarrollar y caracterizar un resistor sensor de fuerza y deformación totalmente textil (FSR) basado en bordado. Específicos: Evaluar el efecto de tres geometrías internas sobre la sintonizabilidad del rango de resistencia/presión, la estabilidad cíclica y la lavabilidad.
- **Techniques / Instruments:** Bordadora industrial ZSK JCZA 0109-550 con digitalización de puntadas en su software propietario; medidor portátil LCZ U1733C para impedancia; máquina de ensayos de tracción con mordazas impresas en 3D (ABS); pruebas de carga cíclica (50 ciclos) y lavado según norma ISO 6330:2021.
- **Evidence for P2:** Variación de resistencia/impedancia eléctrica bajo fuerza compresiva, rango dinámico, repetibilidad (<10% desviación en 50 ciclos) y retención de desempeño tras lavado ISO 6330.
- **Conclusions:** Se demostró la fabricación viable de un FSR 100% textil sintonizable mediante variaciones en la geometría interna sin cambiar la huella externa, manteniendo estabilidad (<10% desviación en 50 ciclos) y resistencia al lavado sin degradación significativa.

## [HUSSAIN2025116607] (N° 125, 2025, Desarrollo tecnológico, Q1)
- **Title:** Breathable artificial magnetic conductor with ground-grid structure for shielding wearable antenna sensors
- **Venue / Country:** Sensors and Actuators A: Physical | España
- **Objectives:** General: Diseñar, modelar y fabricar un conductor magnético artificial con plano de tierra en rejilla (GG-AMC) transpirable mediante bordado para blindaje de antenas sensoras portátiles. Específicos: Reducir la metalización del plano de tierra mejorando la permeabilidad al aire, miniaturizar la celda unitaria y reducir la tasa de absorción específica (SAR).
- **Techniques / Instruments:** Bordadora comercial Singer Futura XL-550; modelado de circuito equivalente y simulaciones electromagnéticas de onda completa; caracterización experimental con analizador de redes vectoriales (VNA) y medidor de intensidad de campo eléctrico.
- **Evidence for P2:** Efectividad de blindaje (8,4 dB), reducción de SAR (58%), ancho de banda de fase de reflexión de 90°, directividad de antena y reducción de área metalizada (60-70%).
- **Conclusions:** El diseño GG-AMC (AMC-2) redujo la metalización en ~60%, logró >30% de miniaturización, redujo el campo eléctrico trasero en 62% y la SAR en 58%, mejorando la directividad en ~4 dB y manteniendo la transpirabilidad textil.

## [BULATHSINGHALA2025111510] (N° 126, 2025, Experimental, Q1)
- **Title:** Spatial engineering of textile threads for all-textile embroidered triboelectric nanogenerators
- **Venue / Country:** Nano Energy | Reino Unido
- **Objectives:** General: Introducir la ingeniería espacial de hilos textiles a nivel de fibra/hilo mediante bordado para construir nanogeneradores triboeléctricos (TENG) totalmente textiles de alto rendimiento. Específicos: Evaluar sistemáticamente el impacto del espaciado, longitud y dirección de puntada sobre la salida eléctrica y validar el sensor optimizado en monitoreo de movimiento humano.
- **Techniques / Instruments:** Bordadora Brother Entrepreneur Pro PR1000e y software CAD; marco teórico DDEF (Distance-Dependent Electric Field); ensayos cíclicos de contacto-separación (20.000 ciclos), fatiga por flexión (10.000 ciclos), lavado y comparación frente a sistema optoelectrónico e IMU comercial.
- **Evidence for P2:** Voltaje de circuito abierto (Voc), carga transferida (Qsc), corriente de cortocircuito (Isc), estabilidad ante 20.000 ciclos de contacto y 10.000 de flexión, lavabilidad y precisión frente a IMU/optoelectrónica.
- **Conclusions:** La optimización paramétrica del bordado (espaciado, longitud y dirección de puntada) mejoró casi en un orden de magnitud Voc, Qsc e Isc; el sensor TENG bordado demostró alta precisión, repetibilidad y durabilidad como sensor autoalimentado de movimiento articular.

## [WEI202569] (N° 127, 2025, Desarrollo tecnológico, Conf/NR)
- **Title:** Single-fibre-enabled, self-powered wireless body area networks
- **Venue / Country:** Wearable Electronics | China; Suiza
- **Objectives:** General: Desarrollar redes inalámbricas de área corporal autoalimentadas basadas en una sola fibra (Fibre-WBAN) integradas en ropa sin chips ni baterías. Específicos: Implementar un mecanismo de acoplamiento tribo-electromagnético en fibras trenzadas/hiladas y demostrar su integración mediante bordado digital en aplicaciones de interacción y sensado fisiológico.
- **Techniques / Instruments:** Máquina trenzadora de alta velocidad, equipo de hilado Fermat (TFS-700) y proceso de bordado digital diseñado con software comercial PE-DESIGN 10 (Brother); caracterización eléctrica y electromagnética (40 MHz).
- **Evidence for P2:** Frecuencia de resonancia, factor de calidad (Q), distancia de transmisión inalámbrica, estabilidad ante lavado y capacidad de sensado multinodo sin diafonía.
- **Conclusions:** La arquitectura de fibra única elimina chips, baterías y componentes rígidos, convirtiendo señales mecánicas (1 Hz) en señales electromagnéticas (40 MHz) con alta capacidad anti-interferencia, lavabilidad y potencial para monitoreo corporal y HMI.

## [SIMIC2023100607] (N° 129, 2023, Desarrollo tecnológico, Q1)
- **Title:** Textile-based heating system for safe localized warts treatment
- **Venue / Country:** Journal of Science: Advanced Materials and Devices | Serbia
- **Objectives:** General: Desarrollar un sistema de calentamiento textil autónomo y regulado (43-46 °C) para el tratamiento domiciliario seguro y localizado de verrugas cutáneas. Específicos: Comparar tres topologías bordadas de curvas de llenado espacial (serpentina, Peano y Gosper) y validar el módulo electrónico de control en contacto con piel humana.
- **Techniques / Instruments:** Bordado de hilos conductores comerciales; caracterización mediante Espectroscopía de Impedancia Eléctrica (EIS, analizador Hioki IM3590 de 10 Hz a 10 kHz), termografía infrarroja, microscopía electrónica de barrido (SEM) y control con termistor/microcontrolador.
- **Evidence for P2:** Resistencia DC (Rdc), impedancia (10 Hz-10 kHz), tiempo de respuesta y recuperación térmica (<1 min), estabilidad de temperatura (43-46 °C) y consumo de hilo conductor.
- **Conclusions:** Las tres topologías mostraron desempeño térmico similar, seleccionándose la serpentina por menor consumo de hilo y facilidad para acoplar el termistor; el sistema mantuvo 43-46 °C con tiempos de respuesta/recuperación menores a 1 minuto.

## [ieee_PG_015] (N° 152, 2010, Desarrollo tecnológico, Q3)
- **Title:** From Designing Products to Fabricating Them from Planar Materials
- **Venue / Country:** IEEE Computer Graphics and Applications | China
- **Objectives:** General: Desarrollar un sistema de modelado geométrico que automatice el proceso desde el diseño 3D hasta la fabricación de productos personalizados a partir de materiales planos. Específicos: Proveer herramientas de dibujo a mano alzada sobre modelos 3D, transformar diseños entre distintas formas de referencia y desplegar piezas 3D en patrones 2D preservando longitudes críticas.
- **Techniques / Instruments:** Sistema CAD geométrico propio con interfaz de boceto 3D y curvas spline; algoritmo WireWarping para despliegue 3D-a-2D preservando longitud de bordes; algoritmo guiado por mapas para posicionamiento de piezas; comparación con ABF++ y sistemas comerciales como Lectra.
- **Evidence for P2:** Tiempo de diseño y fabricación (reducción de ~1 semana a 1 día; 15–30 min por diseño), preservación de longitud de bordes para evitar arrugas y mapas de color de estiramiento/deformación.
- **Conclusions:** El sistema reduce el tiempo de diseño y fabricación de trajes de neopreno personalizados de aproximadamente una semana a un día (15–30 min para diseñadores entrenados) y mejora la precisión del ajuste, aunque presenta limitaciones en suavizado de curvas tras transformaciones extremas, simetría exacta y auto-intersección global.

## [7439365] (N° 157, 2016, Estudio de caso, Conf/NR)
- **Title:** Information Processing For Mass-Customized Clothing Production
- **Venue / Country:** 2016 IEEE Tenth International Conference on Semantic Computing (ICSC) | Estonia
- **Objectives:** General: Desarrollar una solución de procesamiento de información (Integration Tool / Integrator) que conecte escáneres corporales 3D, pedidos de clientes y software CAD para habilitar la producción en masa personalizada de prendas. Específicos: Automatizar la creación de patrones a partir de mediciones 3D y pedidos, incorporar conocimiento de sastrería y validar la escalabilidad industrial.
- **Techniques / Instruments:** Metodología Design Science; arquitectura Computer Integrated Manufacturing (CIM) con Integration Tool (Integrator) que enlaza escáner corporal 3D, CRM en la nube/servidor y software CAD 2D/3D (patrones, alteraciones, MTM) para generar archivos de pedido y fichas técnicas (Tech Spec).
- **Evidence for P2:** Volumen de producción (>15,000 jeans personalizados), facturación (6 millones de euros en 3 años), eficiencia de recursos y reducción de costos.
- **Conclusions:** La herramienta de integración permite producir prendas personalizadas con eficiencia de producción en masa, habilitando un flujo de información continuo entre escáner 3D y CAD, reduciendo costos y mejorando la eficiencia de recursos y gestión.

## [Wu2022] (N° 185, 2022, Experimental, Q3)
- **Title:** Utilization of MultiLevel Drawing Technology for Computer-Based Embroidery Employing Computerized Digital Technology
- **Venue / Country:** Mathematical Problems in Engineering | China
- **Objectives:** General: Integrar los fundamentos de la técnica manual de bordado crewel (Suzhou) con la tecnología digital de bordado computarizado para mejorar la calidad artística y permitir producción en masa. Específicos: Evaluar el efecto de la aguja base, el espaciado de puntadas y la superposición de capas en el valor de gris y efecto tridimensional.
- **Techniques / Instruments:** Software de bordado WILCOM; máquina de bordado computarizada monocabezal multifunción TUMX-C1201 de 12 agujas; análisis de valor de gris (gray value) y variación de espaciado de puntada entre 0.2 mm y 3 mm en diseño multicapa de tres capas.
- **Evidence for P2:** Valor de gris (gray value) de las muestras, espaciado de puntada (0.2–3 mm, con tendencia ascendente y estabilidad entre 1.8–3 mm), número de agujas base (102, 24 y 5 para 10, 20 y 30 mm en 50x50 mm) y calidad visual tridimensional.
- **Conclusions:** La combinación del bordado manual crewel con tecnología digital computarizada (ajustando aguja base, espaciado de puntada y superposición de tres capas en WILCOM) logra un efecto tridimensional vívido y jerárquico manteniendo la capacidad de producción en masa.

## [Dutta2020] (N° 192, 2020, Experimental, Q1)
- **Title:** Development of prediction model through linear multiple regression for the prediction of longitudinal stiffness of embroidered fabric
- **Venue / Country:** Fashion and Textiles | India
- **Objectives:** General: Desarrollar un modelo de predicción mediante regresión lineal múltiple para estimar la rigidez longitudinal (rigidez a la flexión en dirección de urdimbre) de telas bordadas antes del proceso de bordado. Específicos: Evaluar la influencia de la rigidez de la tela base, propiedades del hilo y parámetros de puntada sobre la rigidez final.
- **Techniques / Instruments:** Software CAD de bordado Wilcom Embroidery Studio 4; máquina bordadora computarizada de 21 cabezales (9 agujas, intervalo 300 mm, máx. 1000 RPM); regresión lineal múltiple; gráficos de superficie 3D en MATLAB R2019a; medición de rigidez a la flexión (dyne·cm), densidad de puntada, longitud y ángulo promedio de puntada, denier y carga de rotura.
- **Evidence for P2:** Rigidez longitudinal (flexural rigidity en dyne·cm), densidad de puntada, longitud promedio de puntada, ángulo promedio de puntada, denier y carga de rotura del hilo, y precisión estadística de predicción sobre muestras nuevas.
- **Conclusions:** El modelo de regresión lineal múltiple predice con precisión satisfactoria la rigidez longitudinal de la tela bordada antes de iniciar el bordado. La densidad de puntada es el parámetro más influyente (seguido de longitud y ángulo de puntada); la rigidez aumenta con la densidad de puntada, el denier y la carga de rotura, y disminuye al aumentar la longitud y el ángulo de puntada.

## [Kanakaraj2024404] (N° 197, 2024, Experimental, Q4)
- **Title:** Electrical conductivity of Embroidery Design for Wearable Applications
- **Venue / Country:** Journal of the Textile Association | India
- **Objectives:** General: optimizar los parámetros de diseño de bordado eléctricamente conductivo para aplicaciones vestibles. Específicos: evaluar el efecto del tipo de puntada (tatami, satín, zigzag), el tipo de hilo conductivo (recubierto de cobre, plata y zari) y la densidad de puntadas (1000, 2000, 3000) sobre la conductividad eléctrica y la resistencia.
- **Techniques / Instruments:** Digitalización en software Wilcom ES; máquina de bordado computarizada Barudan BEVT-Z1501CBII; diseño experimental y optimización estadística en Design-Expert v12; medición eléctrica con electrómetro Keithley Model 6517A (4 V).
- **Evidence for P2:** Conductividad de corriente eléctrica (mA), resistencia eléctrica (Ω), longitud de hilo consumido (ft) y deseabilidad estadística en función de la densidad y tipo de puntada.
- **Conclusions:** Los parámetros de bordado influyen significativamente en la conductividad eléctrica; la combinación de hilo recubierto de cobre, puntada satín y 3000 puntadas logra la mayor conductividad (4–20 mA), siendo apta para sensores vestibles de baja corriente.

## [LU2026100076] (N° 231, 2026, Desarrollo tecnológico, Q1)
- **Title:** Digitizing intangible cultural heritage: A vector-to-interaction protocol for Yangzhou embroidery revitalization
- **Venue / Country:** Digital Engineering | China; Francia
- **Objectives:** General: proponer un protocolo de digitalización vector-a-interacción para revitalizar el bordado de Yangzhou como patrimonio cultural inmaterial (PCI). Específicos: establecer una representación vectorizada de puntadas, mapear características visuales a estímulos auditivos mediante ingeniería Kansei y evaluar la experiencia cognitiva del usuario en una aplicación interactiva audiovisual (AVCM).
- **Techniques / Instruments:** Representación vectorizada de puntadas (punto de inicio, dirección, longitud); ingeniería Kansei para mapeo audiovisual; aplicación interactiva audiovisual cross-modal (AVCM); experimento controlado de efectos cognitivos.
- **Evidence for P2:** Métricas subjetivas de experiencia de usuario (ingeniería Kansei), compromiso y comprensión cognitiva de las técnicas de bordado.
- **Conclusions:** La vectorización de puntadas permite traducir la estética del bordado a elementos computacionales estructurados; la aplicación AVCM mejora significativamente el compromiso del usuario y su comprensión cognitiva de las técnicas de bordado.

## [LUO20261763] (N° 234, 2026, Desarrollo tecnológico, Conf/NR)
- **Title:** Research on Pattern Style Transfer and Intelligent Generation Based on Multimodal Feature Fusion
- **Venue / Country:** Procedia Computer Science | China
- **Objectives:** General: construir un marco inteligente de transferencia de estilo y generación de patrones para bordado en tela de hierba basado en fusión de características multimodal. Específicos: modelar dimensiones visual, artesanal y cultural; diseñar un algoritmo de transferencia de estilo guiado por semántica cultural y un modelo generativo con múltiples restricciones; establecer un mecanismo de evaluación multidimensional.
- **Techniques / Instruments:** Espacio de color CIE Lab, GLCM, LBP, CNN intermedias, BERT/Word2Vec, grafos de conocimiento, transferencia de estilo guiada por semántica cultural, modelo generativo con restricciones de factibilidad artesanal y simulación de densidad/capas.
- **Evidence for P2:** Armonía de color (HSV/CIELAB), balance composicional, ritmo textural, factibilidad de puntada (simulación de densidad y complejidad), racionalidad de capas (planificación de ruta), fidelidad de detalle (mapeo píxel-a-puntada) y fidelidad simbólica/semántica.
- **Conclusions:** El marco cerrado (Modelado → Transferencia de estilo → Generación → Evaluación → Optimización) permite generar patrones innovadores preservando la autenticidad cultural y la factibilidad artesanal.

## [KIM2027114139] (N° 237, 2027, Experimental, Q1)
- **Title:** Microwave-assisted rapid deicing of metallic wire stitched GFRP composites
- **Venue / Country:** Composites Part B: Engineering | Corea del Sur; Estados Unidos
- **Objectives:** General: investigar una estrategia de deshielo rápido asistido por microondas en compuestos GFRP cosidos con hilo metálico. Específicos: diseñar la geometría de costura óptima mediante simulación multifísica, validar experimentalmente el calentamiento por microondas y evaluar el desempeño mecánico y de deshielo.
- **Techniques / Instruments:** Simulación en COMSOL Multiphysics; máquina de coser industrial Sunstar SPS/F-3020/2516; sistema de calentamiento por antena de microondas (20 W); ensayos de flexión, tracción e impacto de baja velocidad (15 J).
- **Evidence for P2:** Temperatura alcanzada (°C), tiempo de deshielo (min), resistencia y módulo a la flexión, resistencia a la tracción y área dañada/deformación tras impacto (15 J).
- **Conclusions:** La costura con hilo conductor SUS/aramida permite deshielo localizado en 15 min y completo en 25–30 min manteniendo el 91.0% de la resistencia a la flexión original y un desempeño comparable ante impacto.

## [XIE2024111539] (N° 238, 2024, Experimental, Q1)
- **Title:** Embroidered porous electrodes for reduced pressure drop in vanadium flow batteries
- **Venue / Country:** Journal of Energy Storage | Australia
- **Objectives:** General: reducir la caída de presión y aumentar la eficiencia energética en baterías de flujo de vanadio (VFB) mediante electrodos porosos bordados. Específicos: crear patrones de flujo (diamante, paralelo y perpendicular) sobre fieltro de carbono mediante bordado, validar un modelo hidráulico y optimizar el ancho y espaciado de canales.
- **Techniques / Instruments:** Máquina de coser Janome S6 con hilo PTFE de 0.2 mm; tratamiento térmico en horno; simulación hidráulica en ANSYS FLUENT; pruebas de caída de presión y eficiencia en celda de VFB.
- **Evidence for P2:** Caída de presión (%), eficiencia energética global incluyendo pérdidas de bombeo (%), uniformidad de distribución de flujo y velocidad de flujo.
- **Conclusions:** Los electrodos bordados redujeron la caída de presión en 36.0% (diamante), 39.0% (paralelo) y 12.0% (perpendicular) frente al electrodo sin modificar; el patrón diamante mejoró en 5.5% la eficiencia energética global incluyendo pérdidas de bombeo.

## [LIU2026200495] (N° 239, 2026, Desarrollo tecnológico, Q2)
- **Title:** Visual rendering technology of intangible cultural heritage based on cam and neural super-sampling algorithm
- **Venue / Country:** Systems and Soft Computing | China
- **Objectives:** General: proponer un marco de renderizado visual para patrimonio cultural inmaterial (PCI) basado en mapas de activación de clase (CAM) mejorados y supermuestreo neuronal. Específicos: usar mapas de calor CAM como atención espacial para asignar recursos de cómputo en regiones culturalmente críticas y diseñar una red de doble rama (ICH-DBNet) para reconstrucción en tiempo real.
- **Techniques / Instruments:** Algoritmo CAM mejorado (ponderación espacial y propagación de correlación entre capas); red neuronal de doble rama (ICH-DBNet) con fusión adaptativa por compuertas y función de pérdida compuesta (L1, perceptual VGG, SSIM); GPUs NVIDIA RTX 3090/A100.
- **Evidence for P2:** Precisión media promedio (mAP), F-measure, PSNR (dB), SSIM, tiempo de renderizado (ms/fotograma), FID y LPIPS.
- **Conclusions:** El CAM mejorado logra mAP de 0.85±0.02 y F-measure de 0.852 en detalles finos de bordado; ICH-DBNet alcanza PSNR de 27.71 dB, SSIM de 0.8626 (escalado 4×) y 45.1 ms/fotograma, mejorando interpretabilidad y calidad visual.

## [ieee_PD1_A_011] (N° 255, 2009, Desarrollo tecnológico, Conf/NR)
- **Title:** Real-Time Designing Software for the Sewing Path Design on the Broidery Industry
- **Venue / Country:** Computer Science and Information Engineering, World Congress on | Taiwán
- **Objectives:** General: desarrollar un software de diseño en tiempo real con interfaz gráfica amigable para la generación de rutas de costura en la industria del bordado. Específicos: automatizar la transformación de puntos de puntada a coordenadas absolutas o relativas para máquinas bordadoras, evitando la medición manual.
- **Techniques / Instruments:** Software desarrollado en Visual Basic con módulos de cuadrícula (7 mm y 9 mm), procesamiento de imagen, detección automática de salto de línea, modificación (agregar, borrar, mover, espejo), transformación de datos a coordenadas absolutas y simulación por computadora; comparación frente a CorelDraw 9.
- **Evidence for P2:** Reducción de errores e inconsistencias en la digitalización, ahorro de tiempo de diseño y satisfacción en línea de producción (evaluación cualitativa).
- **Conclusions:** El software elimina el tedioso y propenso a errores proceso manual de indexación y medición de coordenadas en software gráfico comercial, ofreciendo una solución rápida, económica y validada en línea de producción.

## [Aigner2021] (N° 478, 2021, Experimental, Conf/NR)
- **Title:** Texyz: Embroidering enameled wires for three degree-of-freedom mutual capacitive sensing
- **Venue / Country:** Conference on Human Factors in Computing Systems - Proceedings | Austria
- **Objectives:** General: presentar TexYZ, un método para fabricar sensores capacitivos mutuos textiles de 3 grados de libertad (3-DOF) en una sola etapa mediante bordado con máquina convencional. Específicos: usar alambre esmaltado como hilo de bobina, evaluar 5 patrones de electrodos, analizar homogeneidad, SNR, rango de detección y lavabilidad, y demostrar prototipos interactivos.
- **Techniques / Instruments:** Máquina de bordado comercial (replicado también en Bernina 770 QE) con alambre esmaltado preaislado como hilo de bobina (un solo hilo superior); sensado capacitivo mutuo proyectado; pruebas de relación señal-ruido (SNR), distancia de actuación y ciclos de lavado.
- **Evidence for P2:** Homogeneidad de capacitancia, relación señal-ruido (SNR), rango de detección (distancia Z), resolución multitáctil (3-DOF) y durabilidad ante ciclos de lavado.
- **Conclusions:** TexYZ permite fabricar sensores capacitivos textiles multicapa-equivalentes en un solo paso sin capa aislante adicional; mantiene precisión con máquinas de una sola aguja, aunque el SNR disminuye tras cada lavado y se observan roturas de alambre tras 6 ciclos de lavado.

## [Jiang2026] (N° 567, 2026, Desarrollo tecnológico, Conf/NR)
- **Title:** EmbroForm: Digital Fabrication of Soft Freeform Objects with Machine Embroidered Pull-up Strings
- **Venue / Country:** Conference on Human Factors in Computing Systems - Proceedings | Alemania
- **Objectives:** General: Desarrollar EmbroForm, un pipeline de fabricación digital para crear objetos 3D blandos de forma libre mediante hilos deslizantes bordados a máquina. Específicos: (1) Automatizar el enrutado de hilos deslizantes y túneles en materiales laminares flexibles mediante bordado computarizado; (2) Diseñar cordones en zig-zag para unir bordes irregulares de parches 2D desplegados; (3) Implementar una herramienta de diseño en Blender y validar el sistema con pruebas técnicas y aplicaciones.
- **Techniques / Instruments:** Plugin de diseño en Blender, librería pyembroidery (exportación SVG a formato de bordado EXP), cortadora láser (corte y grabado de rejilla de calibración), estabilizador hidrosoluble adhesivo, bordadora Bernina 790 PLUS con bastidor Jumbo (260x400 mm).
- **Evidence for P2:** Fricción en túneles huecos, número de puntos de fusión en bordes, tiempo de bordado (~20 min para el prototipo de ave) y fidelidad geométrica frente a 7 mallas 3D.
- **Conclusions:** EmbroForm permite prototipar rápidamente objetos 3D blandos, orgánicos y reversibles con alta fidelidad geométrica, superando las limitaciones rígidas y facetadas del origami tradicional y automatizando el enrutado manual de hilos.

## [Weinstein2026] (N° 568, 2026, Experimental, Q1)
- **Title:** Bioelectronic Wearable Sensors Produced by Computerized Embroidery Using a Dual Thread Approach
- **Venue / Country:** Small | Reino Unido; Turquía
- **Objectives:** General: Desarrollar una estrategia de doble hilo compatible con bordado computarizado (CEmb) para fabricar sensores bioelectrónicos portátiles (ECG e iones K+/Na+). Específicos: (1) Combinar hilo de poliamida plateada (AgPT) con hilo de algodón recubierto de PEDOT:PSS (PECOTEX); (2) Optimizar patrones de puntada y conexiones redundantes; (3) Validar el rendimiento en un sujetador inteligente (SmartBra) y en sustituto de leche materna.
- **Techniques / Instruments:** Software The Premier+ 2, bordadora doméstica Husqvarna Viking Designer Diamond Royal y bordadora industrial Brother PR1050X, aguja Schmetz 80/12, estabilizador tear-away 1.8 oz, mediciones de resistencia DC de 4 y 2 puntos (Keithley 2450), microscopía SEM (Leo Supra 35VP), circuito ESP-32WROOM + AD8232.
- **Evidence for P2:** Resistencia eléctrica DC (antes/después de bordar y tras 3 ciclos de lavado), velocidad de bordado (400–1000–1200 puntadas/min), tensión del hilo, reducción de resistencia (>38% con trazas redundantes) y estabilidad de señal ECG/electroquímica.
- **Conclusions:** La estrategia de doble hilo preserva la compatibilidad con maquinaria CEmb industrial (~1200 puntadas/min), reduce costos al reservar AgPT para trazas críticas, mejora la durabilidad mecánica y permite monitoreo fisiológico y nutricional escalable.

## [Jiang2024] (N° 569, 2024, Desarrollo tecnológico, Conf/NR)
- **Title:** Embrogami: Shape-Changing Textiles with Machine Embroidery
- **Venue / Country:** UIST 2024 - Proceedings of the 37th Annual ACM Symposium on User Interface Software and Technology | Alemania; Estados Unidos
- **Objectives:** General: Presentar Embrogami, un enfoque de diseño y fabricación de estructuras textiles origami biestables que cambian de forma mediante bordado a máquina sobre tela preestirada. Específicos: (1) Caracterizar primitivas de montaña/valle y su elasticidad; (2) Integrar sensado con tela conductora y actuación con aleaciones con memoria de forma (SMA); (3) Desarrollar una herramienta de diseño 3D/2D y validar con experimentos técnicos y 4 casos de uso.
- **Techniques / Instruments:** Herramienta de diseño propia en JavaScript (node.js y three.js) con exportación SVG, software Bernina para generar archivos de bordado, bordadora digital, tela conductora y alambres SMA.
- **Evidence for P2:** Amplitud y ancho de las primitivas formadas (R²=0.98 y 0.99), repetibilidad, fuerza elástica, respuesta de sensado y tiempo/rango de actuación con SMA.
- **Conclusions:** Embrogami integra estructuras volumétricas biestables y elásticas directamente en textiles ultradelgados y lavables, habilitando controles interactivos y pantallas táctiles textiles sin componentes rígidos.

## [Jo2021] (N° 570, 2021, Desarrollo tecnológico, Conf/NR)
- **Title:** SkinLace: Freestanding Lace by Machine Embroidery for On-Skin Interface
- **Venue / Country:** Conference on Human Factors in Computing Systems - Proceedings | Estados Unidos
- **Objectives:** General: Desarrollar SkinLace, un método de fabricación de encaje independiente (freestanding lace) mediante bordado a máquina para interfaces sobre la piel. Específicos: (1) Combinar hilo conductor y no conductor sobre estabilizador hidrosoluble; (2) Demostrar tres aplicaciones (PCB textil en piel, sensor táctil capacitivo y antena RFID).
- **Techniques / Instruments:** Bordadora doméstica Brother PE-770, software PE-DESIGN PLUS, estabilizador hidrosoluble no tejido, hilo conductor en bobina inferior e hilo de poliéster en aguja superior, fijador en spray para adhesión a la piel.
- **Evidence for P2:** Densidad de puntada (4–4.5 líneas/mm), resistencia eléctrica del hilo (2–3 Ω/cm) y resolución espacial de circuito (~2 mm).
- **Conclusions:** SkinLace permite fabricar interfaces electrónicas sobre la piel ligeras, transpirables, estéticas y económicas usando bordadoras domésticas, aunque requiere control preciso de la tensión del hilo y resolución de puntada.

## [Wang202447] (N° 573, 2024, Experimental, Q1)
- **Title:** Research and development of digital simulation crepe embroidery and research of process parameters based on intelligent embroidery machine; [基于智能绣花机的数码仿真绉绣研发和工艺参数研究]
- **Venue / Country:** Journal of Silk | China
- **Objectives:** General: Desarrollar un método de bordado digital que simule el bordado crepé tridimensional (crepe embroidery) de la cultura Miao usando una bordadora inteligente. Específicos: (1) Evaluar la calidad de las muestras simuladas con expertos; (2) Analizar el efecto de 4 parámetros de proceso sobre el grosor del bordado mediante 480 experimentos y construir ecuaciones de regresión múltiple.
- **Techniques / Instruments:** Bordadora inteligente JANOME, software de diseño de bordado Artistic Digitizer (uso de 102 puntadas largas apiladas y bordado inverso), software Origin y SPSS para análisis de correlación y regresión múltiple.
- **Evidence for P2:** Grosor/tridimensionalidad del bordado crepé en función de grosor de aguja, combinación de hilo superior/inferior, relación longitud-densidad de puntada y ancho de contorno; puntuación de 22 expertos.
- **Conclusions:** La selección de puntadas largas apiladas (102) en Artistic Digitizer con bordado inverso en la máquina JANOME logra simular el bordado crepé tridimensional, acelerando la producción y aumentando la libertad de diseño en productos Miao.

## [Zinatullin2025] (N° 589, 2025, Experimental, Q1)
- **Title:** Textile Encoding Inspired by Langer Lines via Elastically Graded Embroidered Tessellations
- **Venue / Country:** Advanced Materials | Estonia
- **Objectives:** General: Codificar propiedades mecánicas anisótropas y no lineales en textiles elásticos mediante teselaciones bordadas graduadas inspiradas en las líneas de Langer de la piel. Específicos: (1) Resolver el problema de los puentes de Königsberg para llenar un plano con un par de hilos continuos; (2) Mapear parámetros mecánicos al espacio de color HSV; (3) Validar la fidelidad de codificación y demostrar actuadores neumáticos y calzado adaptable.
- **Techniques / Instruments:** Librería propia en Python (Code Library S1 y S2) para generar coordenadas de puntada (triangle_fabric, spring_zigzag, point_distance_equalizer, anchor) y compilar archivos binarios de máquina, bordadora Pfaff Creative Icon con tensión automática, película hidrosoluble (50 μm), tensiómetro uniaxial con ESP32 y planimetría digital.
- **Evidence for P2:** Fidelidad de codificación del umbral de transición matriz-fibra (85%), deformación de Green, densidad lineal (2.1 mm⁻¹), espaciado mínimo/máximo de puntada y respuesta tensión-deformación.
- **Conclusions:** El bordado computarizado permite codificar comportamientos mecánicos complejos y programables en textiles con 85% de fidelidad en el umbral de transición, escalable a robótica blanda, calzado personalizado y andamios médicos.

## [Park20211] (N° 595, 2021, Experimental, Q1)
- **Title:** Machine embroidered sensors for limb joint movement-monitoring smart clothing
- **Venue / Country:** Sensors (Switzerland) | Corea del Sur
- **Objectives:** General: implementar sensores de deformación bordados a máquina con hilo conductor para monitorear el movimiento de articulaciones en ropa inteligente. Específicos: evaluar el efecto de forma, distancia y tamaño del bordado en el cambio de resistencia eléctrica y determinar la ubicación óptima en articulaciones mediante pruebas en maniquí.
- **Techniques / Instruments:** Bordado a máquina con manivela (handle-machine embroidery), hilo conductor híbrido metal-fibra (plata), diseño de patrones zigzag (DZ, TZ) y con puntos de contacto (2CP, 4CP, 6CP, 7CP, 9CP, 16CP), pruebas de elongación y medición de resistencia eléctrica (Ω).
- **Evidence for P2:** Cambio promedio de resistencia eléctrica (Ω) y desviación estándar (DE < 1) bajo elongación y flexión articular, además de consistencia de la morfología de señal.
- **Conclusions:** La distancia del bordado influye significativamente en la variación de resistencia eléctrica por elongación. La ubicación HJP es óptima para sensores zigzag sin puntos de contacto y LHJP para sensores con más puntos de contacto; el sensor 9CP en LHJP obtuvo el mejor desempeño (40 Ω promedio, DE < 1).

## [Seehorn2025] (N° 596, 2025, Desarrollo tecnológico, Conf/NR)
- **Title:** Beyond Beautiful: Embroidering Legible and Expressive Tactile Graphics
- **Venue / Country:** ASSETS 2025 - Proceedings of the 27th International ACM SIGACCESS Conference on Computers and Accessibility | Estados Unidos
- **Objectives:** General: desarrollar un flujo de trabajo de bordado a máquina para producir gráficos táctiles legibles y expresivos para personas ciegas o con baja visión. Específicos: identificar propiedades perceptuales de texturas bordadas, diseñar un algoritmo de optimización para asignar texturas a regiones SVG, integrar Braille y evaluar legibilidad y comprensión.
- **Techniques / Instruments:** Pipeline desde SVG, parser XML, algoritmo de optimización de asignación de texturas, software comercial Embrilliance™, máquinas de bordar Janome S9 y Janome Horizon, tela satén con estabilizadores hidrosoluble y no hidrosoluble, y evaluación con usuarios.
- **Evidence for P2:** Legibilidad y comprensión por usuarios (tasa de respuestas correctas y confianza), además de propiedades medibles de textura como peso, dirección, espaciado y contraste entre regiones adyacentes.
- **Conclusions:** Los gráficos táctiles bordados transmiten información compleja con precisión y alta durabilidad, permitiendo a los participantes responder correctamente la mayoría de preguntas. El espaciado y la diferenciación entre texturas son factores clave para la legibilidad.

## [Skrzetuska2023151] (N° 598, 2023, Experimental, Q2)
- **Title:** Development of a textronic heating system using machine embroidery technique for people with Raynaud's disease
- **Venue / Country:** Journal of Achievements in Materials and Manufacturing Engineering | Polonia
- **Objectives:** General: desarrollar un sistema textil calefactor mediante bordado a máquina para guantes y calcetines destinados a personas con enfermedad de Raynaud. Específicos: comparar dos hilos electroconductores sobre tejidos de punto de algodón con elastano, evaluar resistencia mecánica/química y construir prototipos controlados por Arduino.
- **Techniques / Instruments:** Máquina de bordar TEMX-C1201 con puntada zigzag vertical (densidad 100%), espectroscopia AAS (ThermoScientific iCE 3500), pruebas de fricción, tracción, lavado y sudor artificial, circuito con Arduino UNO, potenciómetro, transistores y termografía.
- **Evidence for P2:** Resistencia eléctrica superficial (Ω·m^-1), permeabilidad al aire, resistencia térmica, incremento de espesor (1.4 mm promedio) y estabilidad tras fricción, tracción, lavado y sudor.
- **Conclusions:** El bordado con hilos conductores permite fabricar sistemas calefactores flexibles que alcanzan hasta 50 °C de forma controlada, mejorando el confort térmico; se requiere miniaturizar la electrónica (p. ej. Arduino Nano) para uso práctico.

## [Goveia_Da_Rocha2020341] (N° 600, 2020, Estudio de caso, Conf/NR)
- **Title:** Crafting research products through digital machine embroidery
- **Venue / Country:** DIS 2020 - Proceedings of the 2020 ACM Designing Interactive Systems Conference | Países Bajos; España
- **Objectives:** General: proponer y validar el uso del bordado digital a máquina combinado con bordado químico para fabricar wearables blandos como productos de investigación de alta fidelidad. Específicos: unificar sustrato, sensores de presión, trazos conductores e interconexiones en un solo proceso iterativo ejemplificado en un calcetín inteligente (Smart Sock).
- **Techniques / Instruments:** Bordado digital a máquina (área máxima 200×300 mm), bordado químico, software de digitalización de bordado, puntada zigzag/couching para aislamiento, PCBs flexibles con almohadillas anchas de doble cara y pruebas estáticas/dinámicas.
- **Evidence for P2:** Reproducibilidad entre prototipos, precisión de alineación relativa de sensores al escalar tallas y desempeño en pruebas estáticas y dinámicas de marcha.
- **Conclusions:** El bordado digital a máquina permite iterar con alta precisión, reproducibilidad y control sobre alteraciones de diseño frente a la fabricación manual, habilitando productos de investigación listos para evaluación realista.

## [Simić2022] (N° 616, 2022, Desarrollo tecnológico, Q1)
- **Title:** Portable Respiration Monitoring System with an Embroidered Capacitive Facemask Sensor
- **Venue / Country:** Biosensors | Serbia
- **Objectives:** General: desarrollar un sistema portátil y de bajo consumo para monitoreo respiratorio basado en un sensor capacitivo bordado en mascarillas faciales. Específicos: diseñar electrodos interdigitados bordados, integrarlos con electrónica de lectura directa a microcontrolador y aplicación Android, y validar en cámara de humedad y con voluntarios.
- **Techniques / Instruments:** Bordado a máquina con hilo conductor de poliamida recubierta de plata e hilo higroscópico de poliéster en electrodos interdigitados (IDE), analizador de impedancia, electrónica de lectura con microcontrolador vía USB, aplicación Android.
- **Evidence for P2:** Respuesta capacitiva frente a humedad, tiempo de respuesta y recuperación, consumo energético (70 mW), peso añadido (1.1 g) y confiabilidad en monitoreo respiratorio in situ.
- **Conclusions:** El sistema logra monitoreo respiratorio confiable en tiempo real con bajo peso (+1.1 g), bajo costo (<1 USD el sensor, <15 USD electrónica), bajo consumo (70 mW) y nivel de madurez TRL 6.

## [Sun202512] (N° 618, 2025, Descriptiva / Exploratoria, Q1)
- **Title:** Construction and digital quantitative analysis of the needlework system of Changzhou random-stitch embroidery; [常州乱针绣针法体系构建与数字量化分析]
- **Venue / Country:** Journal of Silk | China
- **Objectives:** General: construir el sistema de puntadas del bordado de puntada aleatoria de Changzhou y realizar su análisis cuantitativo digital. Específicos: clasificar puntadas núcleo y no núcleo, crear una base de datos de segmentación con 40 obras y calcular pesos de aplicación por temática mediante ImageJ.
- **Techniques / Instruments:** Investigación de campo, análisis documental, segmentación digital de puntadas, software ImageJ para medición de áreas/pesos y prueba estadística Kruskal-Wallis ANOVA.
- **Evidence for P2:** Proporción de área/peso de cada tipo de puntada (%) y diferencias estadísticamente significativas entre categorías mediante Kruskal-Wallis ANOVA (sig. < 0.05).
- **Conclusions:** Se estableció una taxonomía binaria de puntadas y se cuantificó que las puntadas aleatorias grandes y pequeñas representan 90% en retratos, 84% en animales y 62% en paisajes, aportando reglas base para simulación virtual y configuración de densidad en bordado a máquina.

## [Chang2025] (N° 619, 2025, Desarrollo tecnológico, Conf/NR)
- **Title:** OriStitch: A Machine Embroidery Workflow to Turn Existing Fabrics into Self-Folding 3D Textiles
- **Venue / Country:** Proceedings: SCF 2025 - 10th ACM Symposium on Computational Fabrication | Estados Unidos; Canadá; Japón
- **Objectives:** General: presentar OriStitch, un flujo de trabajo computacional de bordado a máquina para transformar telas existentes en textiles 3D autoplegables. Específicos: diseñar bisagras bordadas termorretráctiles que cierren completamente, desarrollar una herramienta que convierta mallas 3D (OBJ) a patrones 2D de bordado y corte láser, y validar con modelos y materiales.
- **Techniques / Instruments:** Herramienta de software OriStitch (extensión de Origamizer) para convertir mallas OBJ a patrones 2D y partición en bastidores, máquina de bordar, cortadora láser, hilo termorretráctil, soporte hidrosoluble, baño de agua caliente y pistola de calor (>350 °F).
- **Evidence for P2:** Tasa de conversión exitosa de modelos (26/28), resolución mínima de longitud de arista (8.4 mm) y cierre completo/bloqueo de bisagras tras activación térmica.
- **Conclusions:** OriStitch convirtió exitosamente 26/28 modelos 3D a instrucciones de máquina y demostró plegado confiable en diversos tejidos comerciales, haciendo accesible la fabricación de textiles 3D complejos.

## [Alshabouna202256] (N° 621, 2022, Experimental, Q1)
- **Title:** PEDOT:PSS-modified cotton conductive thread for mass manufacturing of textile-based electrical wearable sensors by computerized embroidery
- **Venue / Country:** Materials Today | Reino Unido; Arabia Saudita
- **Objectives:** General: desarrollar un hilo conductor de algodón modificado con PEDOT:PSS (PECOTEX) de bajo costo compatible con el bordado computarizado para la fabricación masiva de sensores portátiles. Específicos: optimizar la formulación mediante reticulación con divinil sulfona; caracterizar sus propiedades mecánicas, eléctricas y de lavabilidad; demostrar su uso en sensores de ECG, respiración y gas.
- **Techniques / Instruments:** Máquina de bordado computarizado doméstica; síntesis química rollo a rollo (PEDOT:PSS + divinil sulfona); espectroscopía Raman; microscopía SEM y óptica; pruebas de tracción, deformación cíclica (hasta 10%), lavado a máquina (5 ciclos) y voltametría cíclica.
- **Evidence for P2:** Resistencia eléctrica antes y después del bordado, resistencia a la fractura/tracción, cambio de resistencia bajo deformación cíclica y tras ciclos de lavado a máquina.
- **Conclusions:** PECOTEX es mecánicamente robusto para soportar el bordado computarizado sin fracturas ni pérdida significativa de conductividad tras 5 lavados, permitiendo la fabricación masiva y de bajo costo de sensores portátiles integrados en prendas cotidianas.

## [Lin2024] (N° 622, 2024, Desarrollo tecnológico, Conf/NR)
- **Title:** LeatherBoard: Sustainable On-body Rapid Prototyping with Leather Scraps and Machine Embroidery
- **Venue / Country:** Conference on Human Factors in Computing Systems - Proceedings | Estados Unidos
- **Objectives:** General: explorar la reutilización de retazos de cuero descartados para crear placas de prototipado flexibles (LeatherBoard) mediante bordado a máquina con hilos conductores. Específicos: desarrollar el método de fabricación semiautomatizada con espaciado estandarizado de pines; evaluar conectividad eléctrica y durabilidad; demostrar su versatilidad en tres aplicaciones corporales.
- **Techniques / Instruments:** Máquina de bordado computarizado con hilos conductores y estabilizador soluble en agua; pruebas de durabilidad por abrasión (ciclos de conexión/desconexión de pines: >130 ciclos en general, mínimo <50); evaluación de fuerza de sujeción de pines.
- **Evidence for P2:** Ciclos de conexión/desconexión soportados (>130 ciclos promedio, <50 mínimo) y conectividad eléctrica; dificultad para controlar el corte del hilo entre filas (riesgo de cortocircuito).
- **Conclusions:** LeatherBoard ofrece una plataforma sostenible, flexible y cómoda para prototipado rápido en el cuerpo, aprovechando residuos de cuero y estandarizando la instalación de componentes electrónicos comerciales.

## [WOS:001135651300006] (N° 623, 2024, Experimental, Q1)
- **Title:** Machine embroidery of light-emitting textiles with multicolor electroluminescent threads
- **Venue / Country:** SCIENCE ADVANCES | Estados Unidos
- **Objectives:** General: desarrollar hilos electroluminiscentes (EL) multicolores (azul, verde, amarillo) compatibles con máquinas de bordado universales para crear textiles emisores de luz. Específicos: recubrir hilos conductores con fósforos de ZnS y TPU; fabricar fibras conductoras transparentes (TCF); bordar diseños en diversas telas; evaluar durabilidad mecánica, lavabilidad y consumo energético.
- **Techniques / Instruments:** Máquina de bordado universal programable (Bernette b79) a >350 puntadas/min; microscopía óptica y SEM; espectrofotómetro UV-Vis; medidor de croma (CS-200); pruebas mecánicas (Mark-10); lavado doméstico (>50 ciclos); monitoreo de impacto en casco con acelerómetro y Arduino Mega 2560.
- **Evidence for P2:** Velocidad de bordado (>350 puntadas/min), resistencia a la tracción (>=6 N), elongación (<100%), desviación relativa de intensidad lumínica (<10%), durabilidad tras >50 lavados.
- **Conclusions:** Los hilos EL cumplen los requisitos de resistencia a la tracción (>=6 N) y flexibilidad del bordado a máquina, manteniendo su luminiscencia tras >50 lavados y permitiendo integrar pantallas textiles personalizadas en prendas cotidianas y equipos de seguridad.

## [Yu2025] (N° 696, 2025, Mixta, Q1)
- **Title:** Sustainable Design on Intangible Cultural Heritage: Miao Embroidery Pattern Generation and Application Based on Diffusion Models
- **Venue / Country:** Sustainability (Switzerland) | China; Francia
- **Objectives:** General: proponer un método de generación y aplicación de patrones de bordado Miao basado en Stable Diffusion y ajuste fino LoRA para su desarrollo sostenible. Específicos: preprocesar y etiquetar imágenes, entrenar el modelo, evaluar cinco estilos representativos y parametrizar los patrones para producción en bordado digital.
- **Techniques / Instruments:** Stable Diffusion con ajuste fino LoRA (escala óptima 0.8–1.2, 20–40 pasos de difusión), parametrización de patrones para máquinas de bordado digital, evaluación objetiva y revisión subjetiva de expertos y artesanos.
- **Evidence for P2:** Calidad de patrón y consistencia de estilo (indicadores objetivos y revisión de expertos), además de reducción de costos, aumento de productividad e ingresos.
- **Conclusions:** El modelo supera al modelo de difusión original en calidad de patrón y consistencia de estilo. Al parametrizar los patrones para máquinas de bordado digital, reduce la barrera de aprendizaje, baja costos de producción y aumenta productividad e ingresos de bordadores.
