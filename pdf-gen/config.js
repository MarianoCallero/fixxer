// Configuración de tipos de reportes
// Puedes agregar más tipos aquí con su descripción correspondiente
const reportTypes = [
  {
    id: "UndocumentedAPI",
    name: "Undocumented API",
    description:
      "La api está documentada con javadoc paso en el Main Controller MainController.",
  },
  {
    id: "HSTS",
    name: "Missing HSTS (HTTP Strict Transport Security) Header",
    description:
      "Se creó un filtro que controla los header de los response, los cuales son completados con la configuración de HSTS correspondiente.",
  },
  {
    id: "Content Security Policy",
    name: "Missing Content Security Policy Header",
    description:
      "Se creó un filtro que controla los header de los response, los cuales son completados con la configuración de Content Security Policy correspondiente.",
  },
  {
    id: "CORS",
    name: "Missing CORS (Cross-Origin Resource Sharing) Header",
    description:
      'Este microservicio no expone endpoints directamente, todas las solicitudes pasan por AWS API Gateway, que es quien gestiona el control de CORS. El backend permite origins="*" porque no conoce de antemano los orígenes de las solicitudes, ya que provienen de aplicaciones web y móviles. La seguridad y restricciones de acceso ya están manejadas en API Gateway, por lo que este hallazgo no representa un riesgo real.',
  },
  {
    id: "IncorrectPermissionAssignment",
    name: "Incorrect Permission Assignment for Critical Resource",
    description:
      "Parece ser que esta detectando las rutas de los endpoints como si fuera creacion de archivos cuando no se esta creando ningun fichero.",
  },
  {
    id: "SuspiciousEndpoint",
    name: "Suspicious Endpoint",
    description:
      "En el endpoint se encuentra la palabra 'test' pero no es un endpoint de prueba.",
  },
];
