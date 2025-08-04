# Fox:bit by Keyestudio

![](./images/foxbit_front.jpg)
![](./images/foxbit_back.jpg)
[Product](https://es.aliexpress.com/item/1005009345408135.html)

![](./images/foxbit_pinout.png)

[Foxbit documentation](https://docs.keyestudio.com/projects/FB0001/en/latest/index.html)

El **Fox:bit** es una placa de desarrollo multifuncional basada en el núcleo ESP32, diseñada para entusiastas de la educación, los creadores y la electrónica.Es adecuado para diversos escenarios, incluidos Internet de las cosas (IoT), educación STEAM, control inteligente y proyectos de bricolaje.Integra un potente chip microcontrolador ESP32, admite comunicación de modo dual a través de Wi-Fi y Bluetooth, ofrece alto rendimiento y bajo consumo de energía y proporciona un amplio conjunto de periféricos para satisfacer diversas necesidades, desde principiantes hasta desarrolladores profesionales.

## **Características**

- **Microcontrolador de alto rendimiento:** Procesador ESP32 de doble núcleo, 240 MHz, con 520 KB de SRAM y 4 MB de Flash, compatible con FreeRTOS.
- **Comunicación inalámbrica:** Admite Wi-Fi (802.11 b/g/n) y Bluetooth (BLE y transmisión de audio).
- **Ricos sensores y módulos periféricos:** Incluye un sensor de temperatura y humedad, un acelerómetro y giroscopio de seis ejes, un sensor de luz, un micrófono, un timbre y una pantalla de matriz de puntos LED RGB de 5x7.
- **Fuerte capacidad de ampliación:** Ofrece 19 E/S digitales, 7 pines táctiles, 2 DAC y 13 salidas PWM.
- **Diseño de bajo consumo:** Adecuado para aplicaciones de bajo consumo alimentadas por baterías.

## **Especificaciones técnicas**

### **1. Fuente de alimentación**

- **Métodos de fuente de alimentación:**
    - Alimentación USB
    - Alimentación CC (conector PH2.0)
    - Fuente de alimentación a través de puertos de E/S Golden Finger
- **Voltaje de funcionamiento:**3,3 V
- **Corriente máxima de funcionamiento:** 1000 mA (todos los LED encendidos)
    
### **2.Microcontrolador**

- **Modelo de chip:** ESP32-D0WDQ6 (procesador dual-core)
- **Velocidad del reloj:** Hasta 240MHz
- **SRAM:** 520 KB
- **Flash:** 4 MB

### **3. Comunicación inalámbrica**

- **Wi-Fi:**
    - Protocolo: 802.11 b/g/n (admite 802.11n con una velocidad máxima de 150 Mbps)
    - Rango de frecuencia de funcionamiento: 2412 ~ 2484 MHz
- **Bluetooth:**
    - Protocolo: Cumple con los estándares Bluetooth v4.2 BR/EDR y BLE
    - Audio: Admite audio CVSD y SBC

![](./images/foxbit_back_oficial.png)

![](./images/foxbit_front_oficial.png)

![](./images/foxbit_details.png)

![](./images/foxbit_usb_cpu.png)

![](./images/foxbit_display_sensor2.png)


## Ejemplos

* IDEA: Usar medida de consumo con la pantalla encendida y distintos niveles de brillo. Calibrar usando el medidor de consumo USB
* [Ejemplos de la documentación de Keyestudio](https://github.com/javacasm/foxbit/tree/main/codigo)