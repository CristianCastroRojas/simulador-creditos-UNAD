# Requisitos del Usuario

Simulador de Matrícula  
Curso: 301305_80  
Fase 1 - Evaluación del escenario

---

## 1. Requisitos Funcionales

RF1. El sistema debe solicitar una contraseña de acceso antes de permitir el uso del simulador.

RF2. La contraseña genérica de acceso será: 2046.

RF3. Si la contraseña es incorrecta, el sistema debe denegar el acceso.

RF4. El sistema debe solicitar los siguientes datos del estudiante:

- Número de identificación
- Nombre completo
- Cantidad de créditos a matricular (1 a 21)
- Estrato socioeconómico (1 a 6)
- Género
- Certificado electoral (Sí/No)

RF5. El sistema debe calcular el valor base de la matrícula según la cantidad de créditos académicos.

RF6. El sistema debe aplicar el descuento correspondiente según el estrato socioeconómico.

RF7. El sistema debe aplicar un descuento adicional del 10% si el estudiante presenta certificado electoral.

RF8. El sistema debe mostrar en pantalla:

- Número de identificación
- Nombre completo
- Género
- Cantidad de créditos matriculados
- Estrato socioeconómico
- Certificado electoral
- Valor total de la matrícula
- Total descuento aplicado

---

## 2. Requisitos No Funcionales

RNF1. La aplicación debe desarrollarse en lenguaje Python.

RNF2. La aplicación debe ejecutarse en modo consola o interfaz gráfica.

RNF3. La versión utilizada para el desarrollo es Python 3.14.3.

RNF4. La aplicación debe validar que los datos ingresados sean correctos.

RNF5. La aplicación debe ser clara y fácil de usar.

---

## 3. Reglas de Negocio

RN1. El valor del crédito académico es de $159000 por cada crédito.

RN2. El número máximo de créditos permitidos es 21.

RN3. El descuento por estrato se aplica así:

- Estrato 1: 15%
- Estrato 2: 15%
- Estrato 3: 10%
- Estrato 4: 10%
- Estrato 5: 5%
- Estrato 6: 5%

RN4. Si el estudiante presenta certificado electoral, obtiene un 10% adicional de descuento.
