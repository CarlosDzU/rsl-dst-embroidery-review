# RQ5 — Generative AI / LLMs translating design specifications into machine-executable instructions (DST, knitting, G-code, CAD)

Total studies with evidence: **50**

## [Wang2026] (N° 32, 2026, Desarrollo tecnológico, Q2)
- **Title:** AI-driven mass personalized customization in fashion: An intelligent manufacturing paradigm
- **Venue / Country:** Journal of Engineered Fibers and Fabrics | China
- **Objectives:** Objetivo general: Proponer y validar el paradigma AMPC (AI-driven Mass Personalized Customization) que integra IA generativa y manufactura adaptable en un ciclo cerrado. Específicos: Desarrollar una arquitectura de 4 capas con Data & Technology Hub y validarla mediante un caso de estudio de camisetas personalizadas.
- **Techniques / Instruments:** Capa de intención semántica basada en LLM, generación de imágenes con modelos de difusión (AIGC), algoritmos de diseño paramétrico de patrones, prueba virtual 3D (virtual try-on), CLIP Score (ViT-B/32) y métricas subjetivas (PAQ, FIC, PVR, OUS).
- **Evidence for P5:** Combina un LLM (para parsear intención semántica del usuario) con modelos de difusión y algoritmos paramétricos para generar diseños y parámetros de patronaje manufacturables; evaluado con CLIP Score (0.32 ± 0.06), tasa de usabilidad directa de patrones (70%) y estudio de usuarios (n=20).
- **Conclusions:** AMPC comprime el ciclo de preproducción de 1-3 días a 10-30 minutos, logra 70% de patrones listos para producción sin edición manual y un CLIP Score de 0.32 ± 0.06, superando las limitaciones de la personalización modular tradicional.

## [Wang2026276] (N° 60, 2026, Experimental, Conf/NR)
- **Title:** AIGC-Driven Yao Embroidery Digitization: LoRA-Enhanced Generative Modeling for Cultural Heritage Preservation and Market Innovation
- **Venue / Country:** Proceedings of the 2nd International Conference on Artificial Intelligence, Digital Media Technology and Social Computing, ICAIDS 2026 | China; Rusia
- **Objectives:** Objetivo general: Explorar la digitalización y generación de patrones de bordado tradicional Yao mediante AIGC para la preservación cultural e innovación de mercado. Específicos: Recopilar patrones Yao, entrenar un modelo LoRA sobre Stable Diffusion v1.5 y evaluar la calidad visual frente a modelos base.
- **Techniques / Instruments:** Stable Diffusion v1.5 con ajuste fino LoRA (PyTorch, GPU RTX 4070Ti), etiquetado automático WD1.4tagger, evaluación subjetiva según norma ITU-R BT.500-13, indicador de correlación cultural gamma y Coeficiente de Correlación Intraclase (ICC = 0.82).
- **Evidence for P5:** Stable Diffusion v1.5 con LoRA para generar imágenes de patrones de bordado Yao (no traduce a instrucciones de máquina DST); evaluado con pérdida de entrenamiento (0.13-0.15), puntuación subjetiva de expertos (0.849) e ICC (0.82).
- **Conclusions:** El ajuste fino con LoRA (pesos 0.9 estructura / 0.8 patrón) sobre Stable Diffusion v1.5 genera patrones de bordado Yao con alta fidelidad cultural (Score = 0.849, gamma = 0.85), superando el subajuste de modelos base como tangbohu_v11 y dreamshaper_8.

## [LUO20261763] (N° 234, 2026, Desarrollo tecnológico, Conf/NR)
- **Title:** Research on Pattern Style Transfer and Intelligent Generation Based on Multimodal Feature Fusion
- **Venue / Country:** Procedia Computer Science | China
- **Objectives:** General: construir un marco inteligente de transferencia de estilo y generación de patrones para bordado en tela de hierba basado en fusión de características multimodal. Específicos: modelar dimensiones visual, artesanal y cultural; diseñar un algoritmo de transferencia de estilo guiado por semántica cultural y un modelo generativo con múltiples restricciones; establecer un mecanismo de evaluación multidimensional.
- **Techniques / Instruments:** Espacio de color CIE Lab, GLCM, LBP, CNN intermedias, BERT/Word2Vec, grafos de conocimiento, transferencia de estilo guiada por semántica cultural, modelo generativo con restricciones de factibilidad artesanal y simulación de densidad/capas.
- **Evidence for P5:** Modelos de aprendizaje profundo con fusión multimodal, BERT para codificación semántica y modelo generativo con restricciones de densidad y capas para generar patrones de bordado factibles (sin salida directa a archivo DST).
- **Conclusions:** El marco cerrado (Modelado → Transferencia de estilo → Generación → Evaluación → Optimización) permite generar patrones innovadores preservando la autenticidad cultural y la factibilidad artesanal.

## [Lee2020429_2] (N° 605, 2020, Desarrollo tecnológico, Conf/NR)
- **Title:** Hybrid embroidery: Exploring interactive fabrication in handcrafts
- **Venue / Country:** ACM SIGGRAPH 2020 Art Gallery, SIGGRAPH 2020 | Estados Unidos
- **Objectives:** General: desarrollar Hybrid Embroidery, un marco de fabricación interactiva que combina visión por computadora, diseño generativo y bordado CNC para permitir exploración creativa en tiempo real. Específicos: implementar modalidades algorítmicas por turnos entre usuario y máquina y documentar prototipos resultantes.
- **Techniques / Instruments:** Cámara web, OpenCV para detección de bordes y extracción de características, Rhino Grasshopper/Python para diseño generativo y traducción a archivos .pat, utilidad send-path de CMU Textiles Lab en máquina CNC, y algoritmo LearningToPaint (deep reinforcement learning).
- **Evidence for P5:** Uso del modelo de aprendizaje por refuerzo profundo LearningToPaint adaptado para generar capas de trazos/puntadas de bordado a partir de dibujos del usuario (sin métricas cuantitativas frente a digitalización tradicional).
- **Conclusions:** El marco facilita la improvisación y el diálogo creativo en tiempo real entre artesano y máquina CNC, ampliando las posibilidades expresivas del bordado más allá de patrones preplanificados.

## [Rosati2024] (N° 666, 2024, Desarrollo tecnológico, Q1)
- **Title:** An automated CAD-to-XR framework based on generative AI and Shrinkwrap modelling for a User-Centred design approach
- **Venue / Country:** Advanced Engineering Informatics | Italia
- **Objectives:** General: presentar un marco automatizado CAD-to-XR basado en IA generativa y modelado Shrinkwrap para generar prototipos virtuales fotorrealistas interactivos (iPVPs) en diseño centrado en el usuario. Específicos: generar texturas sintéticas mediante GANs; automatizar el mapeo UV y simplificación 3D en Blender; validar en componentes de un rifle deportivo.
- **Techniques / Instruments:** Red generativa antagónica CWGAN-GP para síntesis de texturas; Blender (Shrinkwrap, Boolean, Subdivision Surface, horneado de texturas); motor gráfico XR; métricas SSIM, FID y preferencia de usuarios.
- **Evidence for P5:** Utiliza CWGAN-GP para generar texturas bitmap (no instrucciones ejecutables de máquina como G-code o DST); evaluado con SSIM, FID y preferencia visual de usuarios (~50% reducción de tiempo).
- **Conclusions:** El marco reduce en ~50% el tiempo de prototipado virtual frente al proceso manual tradicional, generando prototipos XR cuya calidad visual es percibida como equivalente a la de texturas reales por los usuarios.

## [Fraile-Narváez2025] (N° 667, 2025, Desarrollo tecnológico, Q1)
- **Title:** Between machines and art: The impact of CNC technology on artistic creation
- **Venue / Country:** Array | España
- **Objectives:** General: investigar cómo la integración de IA generativa y tecnología CNC de bajo costo amplía las posibilidades creativas y redefine la autoría y autenticidad en el arte contemporáneo. Específicos: desarrollar y validar una máquina CNC de hardware abierto (Gorosito); materializar imágenes generadas por IA frente a una CNC comercial.
- **Techniques / Instruments:** StyleGAN-3 para generación de imágenes; conversión a formato vectorial y planificación jerárquica de trayectorias; máquina CNC de hardware abierto Gorosito (Arduino UNO, motores paso a paso, área 250x250 mm); comparación con CNC comercial mediante 5 métricas cuantitativas y encuesta a expertos.
- **Evidence for P5:** Flujo híbrido con StyleGAN-3 (256x256) convertido a vectores y trayectorias jerárquicas para plotter CNC de hardware abierto (Arduino UNO); evaluado con precisión posicional (0.045 mm), ahorro de costos (34%) y valoración de expertos.
- **Conclusions:** Gorosito logra una precisión de 0.045 mm con un ahorro de costos del 34% frente a soluciones comerciales, demostrando que la variabilidad mecánica del proceso CNC aporta un valor estético único a cada obra derivada de un mismo archivo digital.

## [Bin_Bashar2026698] (N° 669, 2026, Desarrollo tecnológico, Q2)
- **Title:** AutoSlice: A Fully Automatic LLM-driven Slicing Configuration Framework for Additive Manufacturing
- **Venue / Country:** Manufacturing Letters | Estados Unidos
- **Objectives:** General: desarrollar AutoSlice, un marco modular impulsado por LLMs para automatizar la generación de configuraciones de laminado (slicing) y producir código G ejecutable en manufactura aditiva (FFF). Específicos: extraer descriptores geométricos no invertibles; guiar al LLM con reglas y estrategias Zero-Shot/One-Shot; validar la salida en laminado headless.
- **Techniques / Instruments:** LLMs (Gemini-2.5-Flash, GPT-5-Mini, Llama-3.2-3B, Qwen-2.5-7B) con prompting Zero-Shot y One-Shot; extracción local de características geométricas de mallas STL; posprocesamiento basado en reglas; laminado headless con PrusaSlicer y Slic3r; conteo de errores de código G e impresión física.
- **Evidence for P5:** Evalúa LLMs (Gemini-2.5-Flash, GPT-5-Mini, Llama-3.2-3B, Qwen-2.5-7B) para traducir descriptores geométricos 3D y metadatos de máquina en archivos de configuración (.ini) y código G ejecutable; medido por tasa de código G válido e imprimibilidad física (>97% en One-Shot con modelos propietarios) y conteo de errores (de 1197 a 5 errores en Gemini OS).
- **Conclusions:** La estrategia One-Shot con LLMs propietarios (Gemini-2.5-Flash y GPT-5-Mini) supera el 97% de generación válida de código G e imprimibilidad física, mientras que Zero-Shot y los modelos pequeños fallan con frecuencia; el éxito depende también del firmware de la impresora (mejor en Marlin que en Buddy).

## [Wu2026] (N° 670, 2026, Desarrollo tecnológico, Q2)
- **Title:** Knit-Edit: A Unified Multi-Task Editing Framework for Knitted Garments
- **Venue / Country:** Electronics (Switzerland) | China
- **Objectives:** General: proponer Knit-Edit, un marco unificado de edición multitarea de alta precisión para prendas de punto. Específicos: resolver el 'colapso de textura' mediante desacoplamiento ortogonal de tareas (EditLoRI) y mejorar la localización espacial con guía por cuadros delimitadores (Bounding Boxes).
- **Techniques / Instruments:** Arquitectura FLUX.1 (Diffusion Transformer), EditLoRI (adaptación LoRA ortogonal con rango 8), tokenización de Bounding Boxes, métricas MSE, FID, SSIM, CLIP-IQA, MAN-IQA, MUSIQ, PSNR, CLIP Image y análisis de interferencia entre tareas.
- **Evidence for P5:** Usa Diffusion Transformers (FLUX.1) con EditLoRI y guía espacial por Bounding Boxes para edición de prendas de punto (no genera directamente archivos DST), evaluado con FID (5.94), SSIM (0.89), PSNR (20.79), CLIP-IQA (0.61), MUSIQ (73.41) y CLIP Image (0.96).
- **Conclusions:** Knit-Edit supera a las líneas base en fidelidad estructural y controlabilidad multitarea, reduciendo la interferencia entre tareas en 38.12% respecto a LoRA estándar y preservando la topología del tejido de punto para personalización masiva.

## [Zhang2026_2] (N° 672, 2026, Revisión de literatura, Q1)
- **Title:** Large Language Models for Computer-Aided Design: A Survey
- **Venue / Country:** ACM Computing Surveys | Australia; Singapur
- **Objectives:** General: presentar la primera revisión sistemática sobre la intersección entre Modelos de Lenguaje Grande (LLMs) y Diseño Asistido por Computadora (CAD). Específicos: establecer una taxonomía de seis áreas de aplicación, analizar modalidades de datos, métricas de evaluación, conjuntos de datos y brechas de investigación.
- **Techniques / Instruments:** Revisión sistemática y taxonomía de seis áreas de impacto de LLMs en CAD; análisis comparativo de métricas de evaluación (p. ej., Chamfer Distance), modalidades de entrada/salida y alineación multimodal.
- **Evidence for P5:** Revisa LLMs (GPT-4, GPT-4V, PaLM, Gemini, LLaMA, DeepSeek) para generar código y secuencias paramétricas CAD desde lenguaje natural o multimodal; reporta uso de Chamfer Distance y señala falta de métricas estandarizadas.
- **Conclusions:** Los LLMs muestran gran potencial para automatizar flujos CAD (generación de código, CAD paramétrico y evaluación), pero persisten retos en alineación multimodal, inconsistencia de métricas, escasez de datasets reales y ausencia de trabajos enfocados en diseño textil y de moda.

## [Wu2026575] (N° 673, 2026, Revisión de literatura, Q1)
- **Title:** AI-Driven Generation of 3D CAD Models: A Survey
- **Venue / Country:** Computational Visual Media | China
- **Objectives:** General: revisar el estado del arte de la generación de modelos CAD 3D impulsada por IA. Específicos: analizar representaciones CAD, datasets, métodos basados en aprendizaje automático y LLMs, aplicaciones extendidas, limitaciones y direcciones futuras.
- **Techniques / Instruments:** Revisión estructurada de algoritmos de ML y LLMs para generación condicionada de CAD, ingeniería inversa, ensamblaje de piezas, detección de errores e integración con simulación física y MCP.
- **Evidence for P5:** Analiza el uso de LLMs y ML para traducir texto, imágenes o nubes de puntos en secuencias de comandos y código CAD; destaca la necesidad de métricas de validez geométrica, precisión y fabricabilidad.
- **Conclusions:** La IA y los LLMs permiten flujos de diseño más intuitivos y automatizados, pero los modelos generados aún carecen de precisión industrial y fabricabilidad garantizada; la falta de interoperabilidad entre núcleos CAD y de datasets con secuencias de operación limita su adopción.

## [Ji2026] (N° 674, 2026, Estudio de caso, Q3)
- **Title:** Artificial Intelligence-Driven Digital Heritage Reconstruction and Smart Design System: A Closing the Loop Case Study
- **Venue / Country:** Journal of Cases on Information Technology | China
- **Objectives:** General: desarrollar un sistema de reconstrucción digital y diseño inteligente para patrones de patrimonio cultural inmaterial que cierre la brecha entre generación, mapeo superficial y fabricación. Específicos: crear un sistema de etiquetas semánticas de cuatro niveles, un modelo generativo StyleGAN3+VQ-VAE y el algoritmo de proyección guiada de doble dominio (DDGP).
- **Techniques / Instruments:** StyleGAN3 + VQ-VAE con pérdida semántica multiescala (MSSL), algoritmo DDGP, motor de proyección UV, módulo de verificación de fabricabilidad (análisis FEM de estrés), métricas FID, tasa de estiramiento, error de deformación, tasa de éxito en impresión 3D y correlación satisfacción-tiempo.
- **Evidence for P5:** Combina StyleGAN3 y VQ-VAE con pérdida semántica y proyección UV/DDGP para traducir patrones de bordado/brocado en modelos fabricables; evaluado con FID (13.2), error de deformación (<0.27 mm) y éxito de fabricación (97.9%).
- **Conclusions:** El sistema reduce el FID a 13.2, logra 2.7% de estiramiento, error < 0.27 mm, 37 s de modelado y 97.9% de éxito en impresión 3D a la primera; acorta el tiempo de diseño entre 28% y 41% y mejora la satisfacción del usuario (r = -0.88, p < 0.01).

## [Minets2026] (N° 676, 2026, Desarrollo tecnológico, Q2)
- **Title:** CAD2TechSpec: a framework for automating design processes within computer-aided design systems
- **Venue / Country:** PeerJ Computer Science | Rusia
- **Objectives:** General: presentar CAD2TechSpec, un marco para automatizar la generación de especificaciones técnicas y planes de proceso de mecanizado desde modelos CAD 3D mediante LLMs multimodales y RAG. Específicos: integrar renderizado multivista, reducción de dimensionalidad, cumplimiento de normas ISO vía RAG y evaluación automática/experta.
- **Techniques / Instruments:** LLMs multimodales (Mistral Large 3, Qwen2.5-VL-72B, Qwen-VL-Max), RAG con ejemplares validados y normas ISO, renderizado multivista en collage, salida estructurada en JSON, rúbrica de 3 criterios (estructura, plausibilidad de proceso, relevancia ISO) con jueces LLM y experto humano.
- **Evidence for P5:** Utiliza LLMs multimodales (Mistral Large 3, Qwen2.5-VL-72B, Qwen-VL-Max) con RAG para traducir modelos CAD 3D en planes de proceso JSON conformes a ISO; evaluado en escala 1-5 (normalizada a [0,1]) en estructura, plausibilidad del proceso y relevancia ISO.
- **Conclusions:** CAD2TechSpec reduce el tiempo de redacción de especificaciones técnicas y supera a las líneas base sin recuperación en estructura, semántica y cumplimiento ISO, actuando como asistente para ingenieros bajo supervisión experta.

## [Hoang2026680] (N° 678, 2026, Desarrollo tecnológico, Q1)
- **Title:** Physics-grounded multi-agent architecture for traceable, risk-aware human–AI decision support in manufacturing
- **Venue / Country:** Journal of Manufacturing Systems | Estados Unidos
- **Objectives:** General: presentar MAKA, una arquitectura multiagente basada en física para soporte a la decisión humano-IA trazable y consciente del riesgo en manufactura CNC. Específicos: separar enrutamiento, cálculo determinista, recuperación en grafo de conocimiento y verificación crítica con límites físicos y de seguridad.
- **Techniques / Instruments:** Arquitectura multiagente (Central, Analysis, Knowledge Graph, Critic), grafo de conocimiento de literatura de mecanizado, simulaciones de deflexión y error de trayectoria, benchmark de orquestación de herramientas de 3 niveles, F1 de selección de herramientas y gemelo digital.
- **Evidence for P5:** Orquesta LLMs en arquitectura multiagente con herramientas deterministas y grafo de conocimiento para generar compensaciones de trayectoria y parámetros CNC compatibles con NX CAM; evaluado con tasa de éxito de herramientas (+87.5 pp), F1 (0.6697) y desviación superficial (±0.001 in).
- **Conclusions:** MAKA mejora la ejecución exitosa de herramientas hasta en 87.5 puntos porcentuales frente a un modelo único sin estructura, reduce la desviación superficial simulada de 10^-2 in a ±10^-3 in y ejecuta el ciclo completo en 4.3 s.

## [Xu20261062] (N° 680, 2026, Desarrollo tecnológico, Q1)
- **Title:** LiCoCAD: A Lightweight Model–LLM Collaborative Framework for CAD Reverse Engineering From Point Clouds
- **Venue / Country:** IEEE Transactions on Emerging Topics in Computing | China
- **Objectives:** General: proponer LiCoCAD, un marco colaborativo entre modelo ligero y LLM para ingeniería inversa CAD editable desde nubes de puntos. Específicos: evitar el ajuste fino costoso de LLMs entrenando solo un CAD-Coder ligero, extraer puntos clave geométricos y refinar parámetros mediante retroalimentación de Chamfer Distance.
- **Techniques / Instruments:** CAD-Coder ligero (76.79M parámetros) para secuencias de comandos, extractor de puntos clave sin entrenamiento, LLMs comerciales para generar código Python CADQuery, refinamiento iterativo con Chamfer Distance (CD), métricas IoU, Med. CD, Mean CD, Invalidity Ratio (IR) y tiempo de inferencia.
- **Evidence for P5:** Combina un modelo ligero (CAD-Coder) y puntos clave geométricos para guiar LLMs comerciales en la generación de código CADQuery editable; evaluado con IoU (92.6%), Mean CD (0.54), Invalidity Ratio (0.0%) y tiempo (6.91 s).
- **Conclusions:** LiCoCAD supera a métodos previos (IoU 92.6%, IR 0.0%, 6.91 s/muestra), genera código CADQuery editable consistente con el historial de modelado y evita el ajuste fino de LLMs grandes.

## [Šket2025224] (N° 682, 2025, Experimental, Q2)
- **Title:** Large language models for G-code generation in CNC machining: A comparison of ChatGPT-3.5 and ChatGPT-4o
- **Venue / Country:** Advances in Production Engineering and Management | Eslovenia
- **Objectives:** General: evaluar la viabilidad y eficacia de modelos LLM (ChatGPT-3.5 y ChatGPT-4o) para generar código G ISO (RS-274-D, ISO 6983) en mecanizado CNC de 3 ejes. Específicos: probar la autogeneración de código G, verificarlo en software CAM e identificar/justificar errores.
- **Techniques / Instruments:** ChatGPT-3.5 y ChatGPT-4o para generación de código G (ISO 6983), verificación en aplicación CAM y análisis de detección y justificación de errores en el código generado.
- **Evidence for P5:** Compara ChatGPT-3.5 y ChatGPT-4o para generar código G ISO 6983 de mecanizado CNC de 3 ejes; evaluado cualitativamente en 3 fases: autogeneración, verificación en CAM e identificación/justificación de errores.
- **Conclusions:** Los modelos mostraron capacidades variables con resultados prometedores; el enfoque puede acelerar y mejorar flujos de manufactura al reducir la dependencia de software CAM costoso y conocimiento especializado.

## [Campean2026] (N° 689, 2026, Experimental, Q2)
- **Title:** CNC Milling Optimization via Intelligent Algorithms: An AI-Based Methodology
- **Venue / Country:** Machines | Rumania
- **Objectives:** General: documentar empíricamente las capacidades y modos de fallo críticos de herramientas de IA generativa de propósito general (ChatGPT 4.0) al optimizar código G para fresado CNC. Específicos: comparar el código G generado por CAM tradicional frente al optimizado por ChatGPT en calidad superficial, productividad y seguridad de fabricación.
- **Techniques / Instruments:** SolidCam (generación base de código G), ChatGPT 4.0 (optimización), fresadora CNC Haas VF-3 SS, rugosímetro portátil ISR C-300 (Ra, Rz) y máquina de medición 3D Axiom Too.
- **Evidence for P5:** Se evaluó ChatGPT 4.0 para optimizar código G (generado en SolidCam) en fresado CNC frente a la programación CAM tradicional, midiendo tiempo de ciclo (-37%), rugosidad superficial Ra/Rz (-84% en Ra) y conformidad geométrica/seguridad (fallo crítico por omisión de operaciones y códigos G43/G28).
- **Conclusions:** La optimización con ChatGPT redujo el tiempo de ciclo en 37% (2.39 a 1.45 min) y mejoró la rugosidad Ra en 84% (0.68 a 0.11 µm), pero eliminó una operación crítica de fresado de cavidad (31% del código) y comandos de seguridad (G43/H, G28), generando una pieza no conforme. Las herramientas gratuitas actuales sirven como asistencia, no para programación autónoma.

## [Niu2026] (N° 690, 2026, Desarrollo tecnológico, Q1)
- **Title:** Execution-Supervised Text-to-CAD Generation for Reliable AI-Assisted Parametric Design
- **Venue / Country:** Buildings | China
- **Objectives:** General: proponer un marco unificado supervisado por ejecución para la generación fiable de modelos CAD paramétricos a partir de texto (text-to-CAD). Específicos: convertir datos B-Rep a programas CadQuery ejecutables, establecer verificación jerárquica (Mock-CQ y OCCT) e integrar aprendizaje por refuerzo guiado por Distancia de Chamfer, reparación iterativa y autoentrenamiento.
- **Techniques / Instruments:** LLM orientado a código (Qwen2.5-Coder), CadQuery, Open CASCADE Technology (OCCT), proxy ligero Mock-CadQuery (Mock-CQ), aprendizaje por refuerzo guiado por Distancia de Chamfer, métricas de tasa de salidas inválidas y Distancia de Chamfer media.
- **Evidence for P5:** Se emplearon LLMs de código (Qwen2.5-Coder) con supervisión por ejecución (Mock-CQ y OCCT) y aprendizaje por refuerzo para traducir texto a programas CAD paramétricos ejecutables (CadQuery), evaluados mediante tasa de validez de ejecución y Distancia de Chamfer media.
- **Conclusions:** Integrar retroalimentación de ejecución geométrica durante el entrenamiento e inferencia reduce significativamente la tasa de programas inválidos y disminuye la Distancia de Chamfer media, logrando modelos paramétricos editables y fiables.

## [Yin2026] (N° 694, 2026, Desarrollo tecnológico, Q2)
- **Title:** A Three-Layer Runtime Constraint Verification Framework with Self-Correction for AI-Generated Parametric CAD Models
- **Venue / Country:** Applied Sciences (Switzerland) | China
- **Objectives:** General: presentar FMforME, un marco de verificación de restricciones en tiempo de ejecución de tres capas con autocorrección para modelos CAD paramétricos generados por LLMs. Específicos: integrar 6 predicados de detección de defectos basados en estándares de ingeniería (D1–D6), ejecutar en Autodesk Fusion 360 y proveer retroalimentación estructurada (Self-Examine).
- **Techniques / Instruments:** Marco FMforME, cuatro backends LLM, seis predicados de verificación (D1–D6), subsistema Self-Examine, ejecución en Autodesk Fusion 360; métricas de constructibilidad, detección de defectos sembrados, tasa de aprobación natural y latencia.
- **Evidence for P5:** Se evaluaron cuatro backends LLM integrados en FMforME para generar especificaciones CAD paramétricas ejecutables en Autodesk Fusion 360, midiendo constructibilidad (548/548), detección de defectos (95.5%–95.8%), tasa de aprobación natural (hasta 100%) y latencia (0.1 ms).
- **Conclusions:** Todas las especificaciones validadas por el Monitor se construyeron en Fusion 360 (548/548), con detección de defectos sembrados de 95.5%–95.8% y sobrecarga de 0.1 ms, demostrando que la verificación en tiempo de ejecución con autocorrección es un resguardo práctico para CAD generado por IA.

## [Yu2025] (N° 696, 2025, Mixta, Q1)
- **Title:** Sustainable Design on Intangible Cultural Heritage: Miao Embroidery Pattern Generation and Application Based on Diffusion Models
- **Venue / Country:** Sustainability (Switzerland) | China; Francia
- **Objectives:** General: proponer un método de generación y aplicación de patrones de bordado Miao basado en Stable Diffusion y ajuste fino LoRA para su desarrollo sostenible. Específicos: preprocesar y etiquetar imágenes, entrenar el modelo, evaluar cinco estilos representativos y parametrizar los patrones para producción en bordado digital.
- **Techniques / Instruments:** Stable Diffusion con ajuste fino LoRA (escala óptima 0.8–1.2, 20–40 pasos de difusión), parametrización de patrones para máquinas de bordado digital, evaluación objetiva y revisión subjetiva de expertos y artesanos.
- **Evidence for P5:** Se utilizó Stable Diffusion con LoRA (escala 0.8–1.2, 20–40 pasos) para generar patrones de bordado Miao parametrizables para bordado digital, evaluado por calidad de patrón y consistencia de estilo frente al modelo base.
- **Conclusions:** El modelo supera al modelo de difusión original en calidad de patrón y consistencia de estilo. Al parametrizar los patrones para máquinas de bordado digital, reduce la barrera de aprendizaje, baja costos de producción y aumenta productividad e ingresos de bordadores.

## [Guo2026] (N° 698, 2026, Desarrollo tecnológico, Q1)
- **Title:** Large language model-empowered next-generation computer-aided engineering
- **Venue / Country:** Computer Methods in Applied Mechanics and Engineering | Estados Unidos
- **Objectives:** General: introducir el concepto de agente CAE potenciado por LLM y proponer un agente para automatizar el desarrollo de reducción de orden de modelo (MOR) intrusiva libre de datos. Específicos: traducir prompts sobre PDEs paramétricas en implementaciones de solvers TAPS reduciendo alucinaciones mediante Chain-of-Thought.
- **Techniques / Instruments:** Agente CAE basado en LLM con Model Context Protocol (MCP), prompting Chain-of-Thought guiado por ejemplos curados, método TAPS (Tensor-decomposition-based A Priori Surrogates), evaluación de precisión, velocidad, RAM y escalabilidad.
- **Evidence for P5:** Se empleó un agente CAE basado en LLM (con Chain-of-Thought y MCP) para traducir especificaciones en lenguaje natural de PDEs paramétricas en código de solvers numéricos TAPS, evaluado en precisión, velocidad, uso de RAM/almacenamiento y escalabilidad.
- **Conclusions:** Los agentes CAE con LLM automatizan derivaciones algebraicas y reestructuración de código para solvers MOR intrusivos, reduciendo alucinaciones y logrando modelos sustitutos de alta fidelidad, rápidos y escalables.

## [Sun2025] (N° 699, 2025, Experimental, Q1)
- **Title:** Large Language Models for Computer-Aided Design Fine Tuned: Dataset and Experiments
- **Venue / Country:** Journal of Mechanical Design | Estados Unidos
- **Objectives:** General: mejorar las capacidades de generación text-to-CAD de modelos GPT mediante ajuste fino y un nuevo dataset multimodal. Específicos: construir un dataset de componentes mecánicos con descripciones naturales, ajustar cuatro modelos GPT-3.5 con distintas estrategias de muestreo y comparar frente a GPT-4 sin ajuste fino.
- **Techniques / Instruments:** GPT-3.5 (gpt-3.5-turbo-0125) ajustado con cuatro estrategias de muestreo, comparación contra GPT-4 zero-shot, programas CAD como puente hacia 3D, métricas de tasa de análisis sintáctico (parsing rate) e Intersección sobre Unión (IoU).
- **Evidence for P5:** Se ajustaron modelos GPT-3.5 (gpt-3.5-turbo-0125) para traducir descripciones textuales a programas CAD ejecutables, comparándolos con GPT-4 sin ajuste fino mediante tasa de análisis sintáctico (parsing rate) e Intersección sobre Unión (IoU).
- **Conclusions:** El ajuste fino de GPT-3.5 mejora la generación de programas CAD para geometrías simples con características personalizadas, ofreciendo una guía sobre estrategias de muestreo para equilibrar complejidad, rendimiento y costo frente a GPT-4.

## [Fan2026] (N° 700, 2026, Desarrollo tecnológico, Q1)
- **Title:** CADDesigner: Conceptual CAD model generation with a general-purpose agent
- **Venue / Country:** CAD Computer Aided Design | China
- **Objectives:** General: Desarrollar CADDesigner, un agente impulsado por LLM para diseño CAD conceptual a partir de texto y bocetos. Específicos: (1) proponer el paradigma Explicit Context Imperative Paradigm (ECIP) sobre CadQuery; (2) integrar análisis de requisitos interactivo, generación de código restringida por conocimiento y retroalimentación visual iterativa; (3) evaluar su desempeño frente a baselines.
- **Techniques / Instruments:** Agente ReAct con LLM, paradigma ECIP sobre CadQuery, retroalimentación simbólica y visual 3D, base de conocimiento estructurada. Métricas: IoU (0.2769), Chamfer Distance (CD=0.1097), Hausdorff Distance (HD=0.4347) y tasa de éxito sintáctico SUC (100.0%).
- **Evidence for P5:** Agente LLM (paradigma ECIP sobre CadQuery) que traduce descripciones textuales y bocetos en scripts CAD ejecutables; evaluado frente a Text2CAD, cadrille y CADCodeVerify mediante IoU (0.2769), CD (0.1097), HD (0.4347) y SUC (100.0%).
- **Conclusions:** CADDesigner supera a Text2CAD, cadrille y CADCodeVerify en alineación con la intención del usuario y fidelidad geométrica, logrando 100% de validez sintáctica; sin embargo, presenta latencia en generación de código y falta de restricciones industriales de tolerancia y fabricación.

## [Popescu20266139] (N° 703, 2026, Descriptiva / Exploratoria, Q1)
- **Title:** Hand-drawn sketch to parametric 3D CAD using a multimodal LLM and an intermediate representation
- **Venue / Country:** International Journal of Advanced Manufacturing Technology | Rumania
- **Objectives:** General: Proponer un flujo de trabajo en dos pasos con LLM multimodal para convertir bocetos informales a mano alzada en modelos CAD 3D paramétricos. Específicos: (1) generar una Representación Intermedia (IR) explícita y trazable que clasifique información visible, inferida, asumida o faltante; (2) convertir IR validadas por humanos en macros ejecutables de CATIA V5.
- **Techniques / Instruments:** LLM multimodal con prompts fijos en dos etapas, Representación Intermedia (IR) estructurada, validación humana y generación de macros CATIA V5. Métricas: validez de esquema (100%), identificación de tipo base (90.2%), conteo compuesto (82.9%), conteo de rasgos (78.1%), asunciones (65.9%), éxito de macro (92.9%), ejecución (78.6%) y corrección estructural (42.9%).
- **Evidence for P5:** LLM multimodal en dos pasos (boceto -> Representación Intermedia -> macro CATIA V5); evaluado con validez de esquema (100%), generación de macro (92.9%), ejecución (78.6%) y corrección estructural (42.9%).
- **Conclusions:** Separar la interpretación del boceto mediante una IR trazable permite identificar modos de fallo (ambigüedad en rasgos cilíndricos y orientación/referencias geométricas en macros) y logra un pipeline Sketch-to-CAD más transparente, aunque limitado a clases geométricas predefinidas.

## [Bhadale20261744] (N° 704, 2026, Revisión de literatura, Q3)
- **Title:** A Comprehensive Review on Generative and Parametric Approaches in Cloud - Based CAD/CAM Platforms for 3D Printing Applications
- **Venue / Country:** Tehnicki Vjesnik | Croacia
- **Objectives:** General: Revisar exhaustivamente los enfoques paramétricos y generativos en plataformas CAD/CAM basadas en la nube para aplicaciones de impresión 3D. Específicos: (1) analizar principios, herramientas y estándares de intercambio; (2) comparar beneficios, limitaciones y casos industriales; (3) identificar tendencias hacia metodologías híbridas con IA y LLMs.
- **Techniques / Instruments:** Revisión temática de diseño paramétrico, optimización topológica, modelado implícito, scripting asistido por LLM (ZOO text-to-CAD, FreeCAD con GPT) y estándares STEP AP-242; métricas comparativas de volumen, masa, tensión de von Mises, factor de seguridad y desplazamiento.
- **Evidence for P5:** Revisión que documenta pipelines de scripting CAD asistido por LLM (como ZOO text-to-CAD y FreeCAD con GPT) para convertir prompts en modelos editables STEP/CAD; no realiza evaluación empírica propia de métricas frente a programación tradicional.
- **Conclusions:** Los enfoques híbridos que combinan precisión paramétrica con exploración generativa e IA/LLMs en la nube impulsan la manufactura aditiva, pero persisten retos de fidelidad geométrica, costo computacional, interoperabilidad y verificación de manufacturabilidad.

## [Daareyni2025] (N° 710, 2025, Desarrollo tecnológico, Q1)
- **Title:** Generative AI meets CAD: enhancing engineering design to manufacturing processes with large language models
- **Venue / Country:** International Journal of Advanced Manufacturing Technology | Finlandia
- **Objectives:** General: Desarrollar GAD, un framework de diseño asistido por IA generativa (GPT-4o) para generar modelos CAD 3D y código G de impresión 3D desde entradas multimodales. Específicos: (1) traducir texto, voz e imágenes/planos en scripts CAD sin errores; (2) implementar un bucle cerrado de retroalimentación de tres capas; (3) validar precisión en diseño y manufactura de engranajes.
- **Techniques / Instruments:** Aplicación Python/Streamlit conectada a OpenAI GPT-4o (y pruebas con Gemini 2.5 Pro y OlympicCoder), generación de scripts OpenSCAD, slicing y generación de G-code, bucle de verificación en 3 capas. Métricas: tasa de éxito de generación de código SCAD (6/10 Gemini 2.5 Pro; 10/10 OlympicCoder), tiempo de ejecución y desviación dimensional en piezas impresas.
- **Evidence for P5:** GPT-4o (y comparativa con Gemini 2.5 Pro y OlympicCoder) en el framework GAD para traducir texto, voz e imágenes en scripts OpenSCAD y código G para impresión 3D; evaluado por tasa de éxito de generación (60%-100%), tiempo de ejecución y fidelidad dimensional.
- **Conclusions:** GAD facilita el prototipado rápido integrando modelado CAD, slicing y generación de G-code en una interfaz accesible, incluso con entradas incompletas; sin embargo, la precisión dimensional fina y geometrías complejas siguen siendo un reto y los modelos gratuitos presentan tiempos de ejecución elevados.

## [WOS:001570324000030] (N° 711, 2025, Desarrollo tecnológico, Q1)
- **Title:** GuideCAD: A Lightweight Multimodal Framework for 3D CAD Model Generation via Prefix Embedding
- **Venue / Country:** IEEE ACCESS | Corea del Sur
- **Objectives:** General: Proponer GuideCAD, un framework multimodal ligero basado en prefix embedding para generar modelos CAD 3D a partir de texto e imágenes. Específicos: (1) diseñar una red de mapeo que convierta embeddings de imagen en prefix embeddings; (2) construir el dataset multimodal GuideCAD; (3) evaluar calidad y eficiencia frente a VLMs y fine-tuning completo.
- **Techniques / Instruments:** CLIP (codificador visual congelado), red de mapeo con Adaptive Pooling Layer (APL), GPT-2 como modelo de lenguaje y decodificador Transformer para secuencias Sketch-Extrusion. Métricas: precisión de comandos/parámetros, F1, Invalidity Ratio (IR), Median/Mean CD, COV, MMD y JSD.
- **Evidence for P5:** Framework multimodal ligero (CLIP + red de mapeo + GPT-2 + decodificador Transformer) que traduce texto e imágenes en secuencias paramétricas CAD (Sketch/Extrusion); evaluado con precisión de comandos, F1, Invalidity Ratio, CD, COV, MMD y JSD.
- **Conclusions:** GuideCAD logra una calidad de generación CAD 3D comparable al fine-tuning completo (GuideCAD-ft) usando ~4 veces menos parámetros entrenables y reduciendo el tiempo de entrenamiento a menos de la mitad, superando a VLMs como OpenECAD.

## [Hoang2026] (N° 712, 2026, Desarrollo tecnológico, Q1)
- **Title:** Knowledge graph fusion with large language models for accurate, explainable manufacturing process planning
- **Venue / Country:** International Journal of Production Economics | Estados Unidos
- **Objectives:** General: Presentar ARKNESS, un framework híbrido que fusiona grafos de conocimiento (KG) con LLMs mediante RAG para planificación de procesos de manufactura CNC precisa y explicable. Específicos: (1) destilar automáticamente documentos técnicos y anotaciones de código G en triples KG; (2) recuperar subgrafos mínimos para condicionar LLMs locales; (3) reducir alucinaciones numéricas.
- **Techniques / Instruments:** Extracción zero-shot de entidades-relaciones con GPT, base de datos relacional para KG, búsqueda por embeddings vectoriales + beam search, prompts condicionados por subgrafos. Métricas: precisión en opción múltiple (+25 pp), F1 (+22.4 pp), ROUGE-L (8.1x) y reducción de alucinaciones numéricas (-22 pp).
- **Evidence for P5:** Pipeline híbrido KG + LLM (Llama-3, GPT-4o, Gemini) para planificación de procesos CNC (herramientas, velocidades, anotaciones G-code) que mejora precisión (+25 pp), F1 (+22.4 pp), ROUGE-L (8.1x) y reduce alucinaciones numéricas (-22 pp) frente a LLMs sin grafo.
- **Conclusions:** ARKNESS permite que modelos pequeños locales (Llama-3 3B) igualen o superen a modelos en la nube como GPT-4o en planificación CNC, eliminando rangos imprecisos y alucinaciones numéricas con trazabilidad completa.

## [Rosnitschek2026] (N° 717, 2026, Desarrollo tecnológico, Q1)
- **Title:** From dialogue to design: GenAI-Based automation of parametric modeling and sizing tasks in CAD workflows
- **Venue / Country:** CAD Computer Aided Design | Alemania
- **Objectives:** General: Automatizar el dimensionamiento de elementos de máquinas y la generación de modelos CAD paramétricos mediante IA generativa a partir de diálogo en lenguaje natural. Específicos: Diseñar y comparar tres arquitecturas (All-in-One, Chatbot-Designbot y Chatbot-Calculator-Code Generator) usando LLMs compactos ajustados con PEFT/LoRA para extraer parámetros, dimensionar conexiones atornilladas y generar macros de FreeCAD.
- **Techniques / Instruments:** Fine-tuning de LLMs (GPT-2, CodeGen) mediante PEFT, LoRA y QLoRA; generación de FreeCAD-Macro-Code (FMC) en FreeCAD; evaluación con tasa de error por etapa y global (M_global) y tiempo de entrenamiento (T_global) con early stopping.
- **Evidence for P5:** Usa GPT-2 y CodeGen-350M-mono con LoRA/QLoRA para traducir diálogos en parámetros de ingeniería y macros ejecutables de FreeCAD (FMC). Evalúa frente a una línea base monolítica (All-in-One) mediante tasa de error global (2% en CCC vs 53% en AIO) y tiempo de entrenamiento (63.4 min).
- **Conclusions:** La arquitectura modular Chatbot-Calculator-Code Generator (CCC) obtuvo la menor tasa de error global (2% en 63.4 min de entrenamiento), superando a Chatbot-Designbot (3.96%, 117.7 min) y All-in-One (53%, 24.2 min). Se demuestra que LLMs compactos y especializados permiten automatizar flujos CAD paramétricos con datos limitados.

## [Yin2026_2] (N° 719, 2026, Desarrollo tecnológico, Q1)
- **Title:** A multimodal benchmark for editable constraint preserving history based CAD modeling
- **Venue / Country:** Discover Artificial Intelligence | China; Tailandia
- **Objectives:** General: Proponer EPICCAD, un benchmark multimodal para modelado CAD paramétrico editable basado en historial que preserve restricciones geométricas. Específicos: Desarrollar una representación plana de secuencias consciente de restricciones, integrar muestras académicas e industriales (Siemens NX) y crear el pipeline AMEPICCAD con LLM para generar anotaciones semánticas.
- **Techniques / Instruments:** Representación plana de secuencias con 10 tipos de restricciones geométricas explícitas; pipeline AMEPICCAD basado en LLM para descripciones de proceso, estructura y función; evaluación de generación text-to-CAD mediante longitud de tokens, Chamfer Distance, tasa de invalidez y estudio de editabilidad.
- **Evidence for P5:** Usa LLMs en el módulo AMEPICCAD para anotar historiales CAD y evalúa modelos text-to-CAD sobre secuencias ejecutables con restricciones explícitas. Mide compacidad (longitud de tokens), validez ejecutable (invalidity ratio), fidelidad geométrica (Chamfer Distance) y estabilidad ante ediciones.
- **Conclusions:** EPICCAD reduce la longitud de tokens manteniendo la fidelidad geométrica, las restricciones explícitas mejoran sustancialmente la editabilidad interactiva y el subconjunto industrial junto con AMEPICCAD fortalecen la robustez de la generación text-to-CAD.

## [Jones2025] (N° 722, 2025, Desarrollo tecnológico, Q1)
- **Title:** A Solver-Aided Hierarchical Language for LLM-Driven CAD Design
- **Venue / Country:** Computer Graphics Forum | Estados Unidos
- **Objectives:** General: Facilitar la generación de diseños CAD paramétricos mediante LLMs a través de un lenguaje específico de dominio (DSL) jerárquico asistido por solver llamado AIDL. Específicos: Descargar el razonamiento espacial preciso a un solver geométrico de restricciones y comparar AIDL frente a OpenSCAD y variantes abladas.
- **Techniques / Instruments:** Lenguaje AIDL en Python con estructuras jerárquicas y restricciones; solver iterativo basado en método de Newton (SolveSpace); kernel OpenCascade (OCCT3D) para booleanos y exportación STEP; bucle validate-until-correct (máximo 5 intentos); métricas CLIP score, tasa de éxito y estudio perceptual.
- **Evidence for P5:** Usa GPT-4o (few-shot, sin fine-tuning) para traducir prompts textuales en programas AIDL ejecutables exportables a STEP. Compara frente a OpenSCAD y ablaciones mediante CLIP score (28.90 vs 27.32), tasa de validez (64% vs 79% en OpenSCAD) y editabilidad en estudio perceptual.
- **Conclusions:** AIDL logra mayor alineación visual con el prompt (CLIP score 28.90 vs 27.32 en OpenSCAD) y superior editabilidad local gracias a su jerarquía y restricciones, demostrando que el diseño del lenguaje mejora el desempeño de LLMs en CAD sin necesidad de reentrenamiento.

## [Pilch2025461] (N° 727, 2025, Experimental, Q2)
- **Title:** Using artificial intelligence to optimize g-code files for fused filament fabrication/fused deposition modeling technology
- **Venue / Country:** Advances in Science and Technology Research Journal | Polonia
- **Objectives:** General: Optimizar archivos G-code para fabricación aditiva FFF/FDM mediante inteligencia artificial para mejorar las propiedades mecánicas de las piezas impresas. Específicos: Modificar selectivamente parámetros de temperatura de boquilla en G-code usando ChatGPT-4o y evaluar la resistencia a flexión de probetas de PLA y PET-G.
- **Techniques / Instruments:** Slicer CURA para G-code base; ChatGPT-4 y ChatGPT-4o mediante prompt engineering y fichas técnicas de filamento para modificar comandos M104, G1 y F; ensayos de flexión en tres puntos (ISO 14125) midiendo fuerza máxima de rotura.
- **Evidence for P5:** Usa ChatGPT-4o con prompt engineering para optimizar archivos G-code generados por CURA (ajustando comandos M104, G1 y F). Evalúa frente al G-code determinista tradicional midiendo la fuerza de rotura en flexión a 3 puntos (ISO 14125), logrando mejoras de hasta 9.9% en PET-G.
- **Conclusions:** La optimización de G-code con ChatGPT-4o incrementó la fuerza media de rotura en 2.7% (PM2L) y 3.0% (PM3L) para PLA, y en 4.3% (PM2L) y 9.9% (PM3L) para PET-G, mediante ajustes cíclicos de temperatura (M104 de 3 a 30 comandos) sin alterar geometría ni consumo de material.

## [Wdowik202527] (N° 729, 2025, Desarrollo tecnológico, Q2)
- **Title:** SELECTED ISSUES REGARDING AI-ASSISTED DESIGN OF SUPERHARD GRINDING PINS AND GRINDING WHEELS CAD MODELS
- **Venue / Country:** Journal of Machine Engineering | Polonia
- **Objectives:** General: Verificar la usabilidad de la IA generativa en el diseño asistido por computadora (CAD) de muelas y puntas de rectificado superduras. Específicos: Evaluar la generación de geometría general, texturas y granos abrasivos mediante código Python generado por ChatGPT en FreeCAD y Visual Studio Code.
- **Techniques / Instruments:** ChatGPT (OpenAI) para generar scripts Python; FreeCAD, Visual Studio Code (librerías trimesh y numpy para exportación STL) y Autodesk Inventor/Fusion para verificación dimensional y generación de planos 2D.
- **Evidence for P5:** Usa ChatGPT para traducir especificaciones de diseño en scripts Python ejecutables en FreeCAD o con trimesh/numpy hacia STL. Evalúa mediante verificación dimensional en Autodesk Inventor/Fusion frente al diseño tradicional, observando fidelidad en formas simples y limitaciones en ensamblajes complejos.
- **Conclusions:** La IA generativa apoya eficazmente el diseño de geometrías simples, texturas y granos aproximados mediante primitivas, reduciendo tiempos y errores iniciales, aunque requiere prompts correctivos, mayor capacidad de cómputo para ensamblajes con múltiples granos y ajustes manuales en planos 2D.

## [Xie2026] (N° 734, 2026, Desarrollo tecnológico, Q1)
- **Title:** Text-to-CadQuery: Automating CAD Model Generation from Text with Scalable Large Language Models
- **Venue / Country:** IEEE Transactions on Automation Science and Engineering | Estados Unidos
- **Objectives:** General: Automatizar la generación de modelos CAD paramétricos 3D directamente desde texto mediante la generación de código Python en CadQuery usando LLMs escalables. Específicos: Ampliar el dataset Text2CAD con anotaciones CadQuery verificadas geométricamente y evaluar el escalado de modelos Qwen2.5 (0.5B a 7B).
- **Techniques / Instruments:** Fine-tuning de modelos Qwen2.5 (0.5B, 1.5B, 3B, 7B) para generar código CadQuery exportable a STEP/STL/B-rep; comparación contra Text2CAD y línea base de secuencias de comandos usando F1, IoU volumétrico y evaluación con modelo visión-lenguaje (VLM).
- **Evidence for P5:** Usa Qwen2.5 (0.5B–7B) fine-tuned sobre 170k ejemplos para traducir texto a scripts CadQuery ejecutables (exportables a STEP/STL/B-rep). Evalúa frente a Text2CAD y secuencias de comandos con F1 (0.69 vs 0.34), IoU volumétrico (0.74 vs 0.38) y concordancia VLM (65.4% vs 28.0%).
- **Conclusions:** El mejor modelo Qwen2.5-7B supera ampliamente a Text2CAD (F1 de 0.69 vs 0.34; IoU volumétrico de 0.74 vs 0.38; coincidencia juzgada por VLM de 65.4% vs 28.0%) y produce programas legibles, editables y exportables directamente a STEP sin código de conversión específico.

## [Li2025] (N° 735, 2025, Experimental, Q1)
- **Title:** LLM4CAD: Multimodal Large Language Models for Three-Dimensional Computer-Aided Design Generation
- **Venue / Country:** Journal of Computing and Information Science in Engineering | Estados Unidos
- **Objectives:** General: Desarrollar y evaluar cuantitativamente un enfoque (LLM4CAD) para habilitar a los LLM multimodales en la generación de modelos CAD 3D mediante scripts de programación. Específicos: (1) evaluar el desempeño de GPT-4 y GPT-4V con distintas modalidades de entrada (solo texto, texto+boceto, texto+imagen, texto+boceto+imagen); (2) proponer un pipeline de síntesis de datos y un proceso de depuración iterativa para mejorar la ejecutabilidad del código CAD.
- **Techniques / Instruments:** Modelos GPT-4 y GPT-4V (zero-shot y depuración iterativa), scripts en CadQuery (Python), pipeline de síntesis de datos, métricas de tasa de éxito sintáctico (Cap1) e Intersección sobre Unión (IoU, Cap2) frente a formas ground-truth.
- **Evidence for P5:** GPT-4 y GPT-4V traducen descripciones textuales y visuales en scripts ejecutables de CadQuery (CAD 3D), evaluados mediante tasa de validez sintáctica (Cap1) e IoU 3D (Cap2) frente a geometrías de referencia.
- **Conclusions:** GPT-4 y GPT-4V muestran potencial en generación CAD 3D en zero-shot, mejorando con depuración iterativa. En promedio, la entrada solo texto superó a las entradas multimodales en GPT-4V, aunque la multimodalidad ganó relevancia en geometrías complejas (ejes y engranajes).

## [Fan2025] (N° 737, 2025, Desarrollo tecnológico, Q1)
- **Title:** AutoMEX: Streamlining material extrusion with AI agents powered by large language models and knowledge graphs
- **Venue / Country:** Materials and Design | Singapur; Estados Unidos; China
- **Objectives:** General: Desarrollar AutoMEX, un marco autónomo que integra agentes LLM y grafos de conocimiento (KG) para automatizar de extremo a extremo la manufactura aditiva por extrusión de material (MEX). Específicos: (1) construir un KG desde literatura científica mediante RAG; (2) automatizar la adquisición de modelos CAD, selección de parámetros, generación de código G y operación de impresora.
- **Techniques / Instruments:** Agentes LLM (GPT-4, LLaMa-70B base y LLaMa-13B fine-tuned), grafo de conocimiento (KG) con RAG, generación de código G, pruebas mecánicas ASTM D638; métricas de tasa de aceptación de consultas (94.6%), tasa de finalización (75%), logro de objetivos (86.1%), F1-score (87.6%) y resistencia a la tracción.
- **Evidence for P5:** Agentes basados en GPT-4 y LLaMa-13B (ajustado) traducen instrucciones en lenguaje natural a parámetros de proceso y código G ejecutable, evaluados con tasa de finalización (75%), F1-score (87.6%) y resistencia mecánica ASTM D638 (+9.6%).
- **Conclusions:** AutoMEX automatiza el flujo completo de MEX desde lenguaje natural hasta código G ejecutable, logrando un 94.6% de aceptación de consultas y un aumento del 9.6% en la resistencia a la tracción del PLA (35.6 a 39.0 MPa, p<0.05) respecto a parámetros por defecto.

## [Doris2026] (N° 739, 2026, Desarrollo tecnológico, Q1)
- **Title:** CAD-Coder: An Open-Source Vision-Language Model for Computer-Aided Design Code Generation
- **Venue / Country:** Journal of Mechanical Design | Estados Unidos
- **Objectives:** General: Presentar CAD-Coder, un modelo visión-lenguaje (VLM) de código abierto ajustado para generar código CAD editable directamente desde entradas visuales. Específicos: (1) construir el dataset GenCAD-Code de imágenes y código; (2) superar a VLM comerciales y abiertos en validez sintáctica y similitud 3D.
- **Techniques / Instruments:** VLM CAD-Coder (arquitectura tipo LLaVA 1.5) ajustado sobre GenCAD-Code, generación de scripts CadQuery Python; comparación con GPT-4.5, GPT-o1, Gemini-2.0-Pro y Qwen2.5-VL-72B mediante Chamfer Distance (CD), IoU, IOUbest y tasa de sintaxis válida.
- **Evidence for P5:** CAD-Coder (VLM tipo LLaVA 1.5) traduce imágenes a código ejecutable CadQuery Python para CAD 3D, evaluado con tasa de sintaxis válida (100%), Chamfer Distance (0.0197) e IoU/IOUbest (0.663/0.675) frente a modelos base.
- **Conclusions:** CAD-Coder alcanza un 100% de tasa de sintaxis válida y la mayor precisión en similitud de sólidos 3D (CD=0.0197, IoU=0.663, IOUbest=0.675), superando a GPT-4.5 y Qwen2.5-VL-72B, y mostrando capacidad de generalización a imágenes reales.

## [Baumeister2026] (N° 741, 2026, Revisión de literatura, Q1)
- **Title:** Learning-based 3D CAD model generation in mechanical engineering: A survey
- **Venue / Country:** Advanced Engineering Informatics | Alemania
- **Objectives:** General: Realizar una revisión sistemática del estado del arte en métodos basados en aprendizaje automático para la generación de modelos CAD 3D en ingeniería mecánica. Específicos: (1) clasificar la literatura en generación, reconstrucción e ingeniería inversa CAD; (2) analizar representaciones (B-Rep, secuencias de comandos, CSG, código CAD), datasets, métricas y brechas de investigación.
- **Techniques / Instruments:** Revisión estructurada de literatura y taxonomía por tarea, tipo de salida y metodología (Transformers, modelos de difusión, modelos fundacionales/LLM y métodos neural-analíticos); análisis de métricas geométricas y de validez.
- **Evidence for P5:** Sintetiza el uso de modelos fundacionales, Transformers y difusión para generar secuencias de comandos CAD y código ejecutable a partir de texto o imágenes, reportando métricas geométricas y de validez sintáctica en 78 estudios.
- **Conclusions:** Los métodos basados en aprendizaje y modelos fundacionales muestran gran avance en generación de secuencias de comandos, B-Rep y código CAD ejecutable, pero persisten brechas en control fino del usuario, preservación de detalles geométricos, ambigüedad de secuencias y complejidad de datasets industriales.

## [Mohamed2026153] (N° 744, 2026, Desarrollo tecnológico, Q2)
- **Title:** Hybrid CNN–Graph Transformer Encoder with Autoregressive Decoding for CAPP-GPT
- **Venue / Country:** Manufacturing Letters | Arabia Saudita; Canadá
- **Objectives:** General: Desarrollar una arquitectura prueba de concepto codificador-decodificador Transformer (CAPP-GPT) para generar secuencias óptimas de planificación de procesos asistida por computadora (CAPP) directamente desde modelos CAD B-Rep o árboles CSG. Específicos: (1) extraer geometría local con CNN y contexto relacional con Graph Transformer; (2) generar planes secuenciales token por token de forma autorregresiva.
- **Techniques / Instruments:** Codificador híbrido CNN sobre grillas UV de caras CAD + Graph Transformer sobre grafos de adyacencia B-Rep; decodificador Transformer autorregresivo; estudio de ablación (precisión de reconocimiento de características de 89.13%).
- **Evidence for P5:** Arquitectura codificador-decodificador Transformer (CAPP-GPT) que traduce modelos CAD B-Rep nativos en secuencias autorregresivas de operaciones de manufactura, evaluada mediante precisión de reconocimiento de características (89.13%) y comparación con planes óptimos.
- **Conclusions:** La arquitectura híbrida preserva la fidelidad B-Rep sin conversiones con pérdida y genera secuencias lógicas y óptimas de manufactura (89.13% de precisión en reconocimiento), aunque presenta sobreajuste y duplicación de tokens por el tamaño reducido del dataset piloto.

## [Rishmany2026] (N° 746, 2026, Revisión de literatura, Q2)
- **Title:** Artificial Intelligence for Engineering-Grade Parametric CAD: A Critical Review of Representations, Large Language Models, and Agentic Design Systems
- **Venue / Country:** Machines | Líbano; Francia
- **Objectives:** General: Realizar una revisión crítica de representaciones, LLM y sistemas agénticos para CAD paramétrico de grado de ingeniería. Específicos: (1) comparar métodos según la información de ingeniería preservada y comportamiento tras modificaciones; (2) proponer el marco de evaluación EG-CAD (Engineering-Grade AI-CAD).
- **Techniques / Instruments:** Revisión crítica estructurada, marco EG-CAD con compuertas obligatorias de validez geométrica/ejecutabilidad y pruebas de editabilidad paramétrica, intención de diseño, robustez de historial de características y transferencia STEP.
- **Evidence for P5:** Analiza LLM, modelos multimodales y sistemas agénticos que generan programas CAD ejecutables y secuencias paramétricas, proponiendo evaluar su precisión mediante validez de kernel, editabilidad paramétrica, intención de diseño y transferencia STEP.
- **Conclusions:** Aunque la validez geométrica y ejecución de programas CAD por IA han mejorado, persiste una brecha en robustez nativa del árbol de características, preservación de intención de diseño y verificación aguas abajo; el marco EG-CAD orienta la transición hacia automatización de ingeniería confiable.

## [ENGERT20261] (N° 760, 2026, Desarrollo tecnológico, Conf/NR)
- **Title:** Human-Centered Development of a Multi-Agent AI System Based on Large Language Models for CNC Machine Tool Operation in Production
- **Venue / Country:** Procedia CIRP | Alemania
- **Objectives:** General: Desarrollar un sistema de IA multiagente basado en LLMs centrado en el ser humano para la operación de máquinas herramienta CNC en producción. Específicos: (1) analizar el contexto de uso y definir requisitos según DIN EN ISO 9241-210; (2) integrar agentes LLM especializados directamente en la interfaz de usuario de una fresadora CNC; (3) evaluar usabilidad, carga de trabajo y desempeño frente a un sistema CNC convencional.
- **Techniques / Instruments:** Arquitectura multiagente jerárquica con LLMs, RAG, ingeniería de prompts y clasificación de prompts; interfaz web HTML5 alojada en AWS integrada en PC industrial con Beckhoff TwinCAT 3 y protocolo ADS sobre fresadora de 3 ejes Gebr. Heller; métricas SUS, DIN EN ISO 9241-110:2020, NASA-TLX, tasa de éxito y tiempo de finalización.
- **Evidence for P5:** Sistema multiagente con LLMs (integrado en UI CNC) que genera código G y asiste en operación de fresadora CNC de 3 ejes; evaluado frente a interfaz convencional (Siemens Sinumerik 840D) con SUS (83,33 vs. 12,22), NASA-TLX (31,76 vs. 56,48), tasa de éxito (93,33 % vs. 22,22 %) y tiempo de tarea (134 s vs. 281 s).
- **Conclusions:** El sistema multiagente basado en LLMs mejora significativamente la usabilidad (SUS de 12,22 a 83,33), reduce la carga de trabajo (NASA-TLX de 56,48 a 31,76), aumenta la tasa de éxito (93,33 % vs. 22,22 %) y reduce el tiempo por tarea en ~52 % (134 s vs. 281 s) frente al sistema convencional.

## [DENG2024221] (N° 761, 2024, Desarrollo tecnológico, Conf/NR)
- **Title:** An Investigation on Utilizing Large Language Model for Industrial Computer-Aided Design Automation
- **Venue / Country:** Procedia CIRP | Reino Unido
- **Objectives:** General: Explorar cómo integrar un LLM en el flujo de trabajo de diseño CAD industrial para automatizar el análisis de requisitos, los cálculos de ingeniería y la generación de geometría 3D precisa y editable. Específicos: (1) proponer una cadena percepción-razonamiento-acción con LLM; (2) verificar la generación texto-a-CAD mediante un caso de prueba de sistema de engranajes.
- **Techniques / Instruments:** GPT-4 con ingeniería de prompts (cadena de pensamiento y ReAct), OpenSCAD y librería de engranajes de OpenSCAD para generar scripts paramétricos editables.
- **Evidence for P5:** GPT-4 que traduce requisitos textuales en cálculos de ingeniería y scripts paramétricos OpenSCAD para modelado CAD 3D; validado cualitativamente en un caso de diseño de engranajes sin métricas cuantitativas frente a CAD tradicional.
- **Conclusions:** El LLM realiza cálculos de ingeniería con mínima guía humana y genera modelos CAD 3D precisos y editables en OpenSCAD alineados con los resultados computacionales, abriendo la vía hacia un paradigma de diseño asistido por IA (AIAD).

## [ESLAMINIA20251415] (N° 762, 2025, Experimental, Q2)
- **Title:** FDM-bench: a domain-specific benchmark for evaluating large language models in additive manufacturing
- **Venue / Country:** Manufacturing Letters | Estados Unidos
- **Objectives:** General: Establecer FDM-Bench, un benchmark específico de dominio para evaluar LLMs en tareas de manufactura aditiva por modelado por deposición fundida (FDM). Específicos: (1) construir un dataset de muestras de código G con anomalías y consultas de usuarios en tres niveles de experiencia; (2) evaluar cuatro LLMs en detección de anomalías en código G y respuesta a consultas.
- **Techniques / Instruments:** Evaluación de GPT-4o, Claude 3.5 Sonnet, Llama-3.1-70B y Llama-3.1-405B mediante etiquetado determinista y probabilístico de código G, puntuación experta (escala 1–5 en precisión, exactitud y relevancia) y exactitud en MCQs.
- **Evidence for P5:** Evaluación de GPT-4o, Claude 3.5 Sonnet, Llama-3.1-70B y Llama-3.1-405B en análisis y detección de anomalías de código G (ND, UE, OE, SP) y consultas FDM; evaluado con precisión determinista/probabilística, exactitud en MCQs y escala 1–5 de expertos (precisión, exactitud, relevancia).
- **Conclusions:** Los modelos cerrados (especialmente GPT-4o) superan a los abiertos en detección de anomalías en código G, mientras que Llama-3.1-405B obtiene resultados comparables o ligeramente superiores en respuestas a consultas de usuarios; Llama-3.1-70B presenta el menor desempeño.

## [ZHANG2026445] (N° 764, 2026, Desarrollo tecnológico, Conf/NR)
- **Title:** Multiple External Representations (MER)–Based Multi-Agent G-Code Generation for Part Manufacturing
- **Venue / Country:** Procedia CIRP | Hong Kong; China
- **Objectives:** General: Desarrollar un marco multiagente basado en LLMs y Representaciones Externas Múltiples (MER) para generar código G conforme a ISO directamente desde bocetos esquemáticos y descripciones en lenguaje natural. Específicos: (1) extraer listas estructuradas de características de mecanizado con aclaración humano-agente; (2) generar código G y verificarlo mediante un agente evaluador.
- **Techniques / Instruments:** Sistema multiagente con LLMs (Agente 1 de extracción MER, Agente 2 de generación de código G, Agente 3 evaluador), interacción multimodal (texto + boceto vs. solo texto), simulador CAM para detección de colisiones y métricas FEQC: Feature Coverage (FC), Attribute Completeness (AC) y Attribute Accuracy (AA).
- **Evidence for P5:** Sistema multiagente basado en LLMs que traduce bocetos esquemáticos y texto (MER) a código G ISO para fresado/taladrado CNC de 3 ejes; evaluado mediante Feature Coverage (FC), Attribute Completeness (AC), Attribute Accuracy (AA) y verificación en simulador CAM.
- **Conclusions:** Las entradas duales (texto + boceto) y el agente evaluador (Agente 3) mejoran consistentemente FC, AC y AA frente a entradas solo de texto, generando código G válido sin colisiones ni movimientos fuera de límites en simulación CAM para piezas prismáticas 2.5D.

## [MUKHERJEE2026427] (N° 767, 2026, Desarrollo tecnológico, Conf/NR)
- **Title:** Industrial Voice User Interface for Programmable Machine Tools: Application to a 3-Axis Computer Numeric Code Milling Machine
- **Venue / Country:** Procedia CIRP | Alemania
- **Objectives:** General: Diseñar e implementar una interfaz de usuario por voz (VUI) industrial basada en IA agéntica y LLMs para operar una fresadora CNC de 3 ejes, validada mediante puesta en marcha virtual (VC) software-in-the-loop (SIL). Específicos: (1) desarrollar la arquitectura de software VUI conectada al controlador LinuxCNC; (2) evaluar 8 LLMs en precisión de llamada a herramientas, alucinaciones, exhaustividad, adherencia al idioma y concisión.
- **Techniques / Instruments:** Arquitectura VUI con LangGraph, controlador LinuxCNC, gemelo virtual (VT) en pipeline SIL, herramienta de benchmarking Phoenix Arize-AI y evaluación cuantitativa + LLM-as-a-judge (GPT-4 como referencia).
- **Evidence for P5:** Agente conversacional por voz (VUI) con LangGraph y LLMs (GPT-4, Llama 3.2, Qwen2.5, etc.) que traduce comandos hablados en ejecución sobre controlador LinuxCNC; evaluado en 20 comandos con métricas de alucinación, exhaustividad, adherencia al idioma, tool calling y concisión.
- **Conclusions:** GPT-4 logra el mejor desempeño global (89 % en control de alucinaciones, 98 % exhaustividad, 97 % tool calling, 93 % concisión), mientras que Llama 3.2 alcanza 100 % en tool calling pero con mayor alucinación (40 %); se identifican retos de latencia en la nube, despliegue en edge y estandarización (AAS).

## [ALTUN2026344] (N° 770, 2026, Revisión de literatura, Conf/NR)
- **Title:** Leveraging Large Language Models in Engineering Design and Product Development: A Snapshot
- **Venue / Country:** Procedia Computer Science | Alemania
- **Objectives:** General: Revisar el estado del arte (hasta inicios de 2025) sobre el uso de LLMs en el diseño de ingeniería y desarrollo de productos. Específicos: (1) categorizar aplicaciones en cinco dominios (ideación, ingeniería de requisitos, recuperación de conocimiento, automatización CAD/CAE e ingeniería de sistemas); (2) identificar limitaciones, riesgos y direcciones futuras.
- **Techniques / Instruments:** Revisión temática cualitativa estructurada en torno a cuatro preguntas de investigación (RQ1–RQ4) y cinco dominios de aplicación.
- **Evidence for P5:** Revisión de estudios que emplean LLMs (GPT-3, GPT-4, MLLMs) para traducir texto o bocetos a modelos CAD paramétricos (OpenSCAD, CadQuery, SketchGraph), reportando métricas como Sketch Accuracy y CAD F1-score en trabajos revisados.
- **Conclusions:** Los LLMs aceleran la generación de conceptos, la estructuración de requisitos, la recuperación de conocimiento y la automatización inicial de CAD/CAE (p. ej., scripts OpenSCAD/CadQuery), pero requieren supervisión humana por alucinaciones, falta de explicabilidad, sesgos, privacidad y dificultades de integración con herramientas CAD/CAE/PLM.

## [GHOSH2025741] (N° 771, 2025, Estudio de caso, Conf/NR)
- **Title:** Fostering Empathy in AI-Driven Co-Creation of CAD Models
- **Venue / Country:** Procedia CIRP | Japón; Alemania
- **Objectives:** General: Examinar cómo formular la creación de modelos CAD mediante IA generativa para que usuarios novatos obtengan soluciones deseadas eficientemente en producción personalizada. Específicos: Analizar interacciones iterativas de co-creación (texto e imagen) con ChatGPT 4.0 bajo principios de actos de habla y máximas conversacionales.
- **Techniques / Instruments:** ChatGPT 4.0 (IA generativa), generación de archivos STL y scripts OpenSCAD, software CAD de referencia (SolidWorks, Fusion 360, Tinkercad, FreeCAD), análisis conversacional mediante teoría de actos de habla y máximas de Grice.
- **Evidence for P5:** ChatGPT 4.0 utilizado para traducir bocetos e instrucciones textuales en modelos CAD (STL) y scripts paramétricos OpenSCAD. No se reportan métricas cuantitativas de precisión geométrica frente a CAD tradicional; la evaluación es cualitativa mediante aceptabilidad del usuario y análisis de actos de habla.
- **Conclusions:** La adaptación empática mediante prompting iterativo estructurado (combinando actos directivos con máximas de relevancia y cantidad) permite a usuarios novatos generar y refinar modelos CAD (especialmente vía scripts OpenSCAD), aunque persisten limitaciones en operaciones booleanas directas.

## [PUSCH202643] (N° 772, 2026, Desarrollo tecnológico, Conf/NR)
- **Title:** Labeling CAD Parts to capture Design Intent for LLMs through Machining Feature Recognition
- **Venue / Country:** Procedia CIRP | Alemania
- **Objectives:** General: Proponer un método automatizado y neutral respecto al proveedor para anotar modelos CAD paramétricos con características de mecanizado, permitiendo a los LLMs capturar la intención de diseño. Específicos: Definir una taxonomía de características de mecanizado y construir un pipeline de extracción, reconocimiento en grafos y mapeo inverso a JSON.
- **Techniques / Instruments:** Autodesk Inventor (COM API vía Python), extracción de B-Rep, conversión a Grafo de Adyacencia Atribuido (AAG), descomposición de subgrafos, mapeo inverso con CreatedByFeature y exportación a JSON.
- **Evidence for P5:** Pipeline de anotación semántica para preparar datasets de entrenamiento para LLMs en generación de CAD paramétrico (JSON). No entrena ni evalúa directamente un LLM ni reporta métricas comparativas frente a programación tradicional.
- **Conclusions:** El pipeline logra identificar y clasificar con alta precisión características funcionales de mecanizado (chaveteros, ranuras, agujeros) vinculándolas al historial de construcción CAD, generando un dataset estructurado listo para entrenar LLMs conscientes de la manufacturabilidad.

## [CHAE2026619] (N° 773, 2026, Desarrollo tecnológico, Conf/NR)
- **Title:** Development of Group Technology based Language Model for Generating Part Programs of Turning machine
- **Venue / Country:** Procedia CIRP | Corea del Sur
- **Objectives:** General: Desarrollar un marco híbrido (NL2MT) basado en Group Technology y modelos de lenguaje para convertir instrucciones en lenguaje natural en programas de piezas ejecutables (código G) para máquinas de torneado. Específicos: Construir un pipeline automatizado de datos sintéticos y validar la generación guiada por RAG en simulación CNC.
- **Techniques / Instruments:** LLM Qwen3-30B (vía Ollama, temp=0.2, top-p=0.9), RAG con Chroma, embeddings sentence-transformers/all-MiniLM-L6-v2, LangChain RetrievalQA (k=2), Group Technology, esquemas JSON restringidos y simulador CNC web.
- **Evidence for P5:** Qwen3-30B con RAG (Chroma + all-MiniLM-L6-v2) y Group Technology para traducir lenguaje natural a JSON y código G (Gcode) de torneado CNC. Evaluado en 50 casos mediante simulación CNC verificando validez sintáctica, ausencia de errores de controlador y equivalencia funcional de trayectoria.
- **Conclusions:** El sistema NL2MT preserva la intención geométrica ante perturbaciones de parámetros y genera código G sintácticamente válido y funcionalmente ejecutable en simulación CNC, reduciendo la dependencia de programadores CAM expertos, aunque con ligeras desviaciones de coordenadas.

## [11359956] (N° 778, 2026, Desarrollo tecnológico, Q1)
- **Title:** LuBan: Constructing Hierarchical Graphs for CAD Sketch Generation via Transformer Intermediate Outputs
- **Venue / Country:** IEEE Transactions on Visualization &amp; Computer Graphics | China
- **Objectives:** General: Proponer LuBan, un modelo end-to-end ligero para generar bocetos CAD paramétricos (grafos jerárquicos de primitivas y restricciones) a partir de imágenes rasterizadas y bocetos a mano alzada. Específicos: Aprovechar salidas intermedias de Transformer para predecir sub-primitivas y restricciones sin módulos adicionales.
- **Techniques / Instruments:** Arquitectura DETR (DEtection TRansformer), cabezales MLP para parámetros/tipos, agregación de capas intermedias del decodificador para características sub-primitivas, métricas PF1 (primitivas), CF1 (restricciones) y BF1 (B-splines).
- **Evidence for P5:** Modelo Transformer end-to-end (LuBan, basado en DETR) que traduce imágenes y bocetos a mano alzada en grafos jerárquicos de bocetos CAD paramétricos. Evaluado frente a métodos previos mediante F1 de primitivas (PF1), restricciones (CF1) y B-splines (BF1).
- **Conclusions:** LuBan supera a métodos autorregresivos (Vitruvion, CAD-LLM) y de dos etapas al explotar la relación intrínseca entre primitivas y restricciones, logrando inferencia paralela, menor acumulación de errores y capacidad de generalización a bocetos reales a mano alzada.

## [9293398] (N° 789, 2022, Desarrollo tecnológico, Q1)
- **Title:** Neural Shape Parsers for Constructive Solid Geometry
- **Venue / Country:** IEEE Transactions on Pattern Analysis &amp; Machine Intelligence | Estados Unidos
- **Objectives:** General: Desarrollar un analizador neuronal de formas (CSGNET y CSGNETSTACK) que traduzca formas 2D o 3D en programas compactos e interpretables de Geometría Sólida Constructiva (CSG). Específicos: Incorporar memoria explícita tipo pila y aprendizaje por refuerzo para generalizar a nuevos dominios sin anotaciones de programas.
- **Techniques / Instruments:** Codificador CNN, decodificador RNN (y variante CSGNETSTACK con pila de ejecución), aprendizaje por refuerzo (policy gradient), beam search, motor de renderizado CSG en PyTorch; comparación con Faster R-CNN (MAP y velocidad en im/s).
- **Evidence for P5:** Arquitecturas neuronales CSGNET y CSGNETSTACK (CNN + RNN con pila de memoria y policy gradient) para traducir imágenes 2D/3D en programas CSG ejecutables. Evaluado mediante precisión de reconstrucción, detección de primitivas (84.3% MAP vs 80.1% de Faster R-CNN) y velocidad de inferencia (20-80 im/s vs 5 im/s).
- **Conclusions:** CSGNETSTACK mejora la precisión de reconstrucción y eficiencia de aprendizaje respecto a la variante sin pila. En detección de primitivas 2D supera a Faster R-CNN (84.3% vs 80.1% MAP) siendo hasta 4 veces más rápido, y el aprendizaje por refuerzo permite adaptar el modelo a dominios sin programas de referencia.
