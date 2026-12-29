# Braccis — sitio web

**En línea:** https://santinogobbi07-hash.github.io/braccis/
**Repositorio:** https://github.com/santinogobbi07-hash/braccis

Para actualizar el sitio: guardás los cambios, y desde GitHub Desktop
hacés `Commit` y después `Push`. En un minuto se ve en línea.

> ### ⚠️ Esta dirección está oculta para Google, a propósito
>
> Las cinco páginas tienen `<meta name="robots" content="noindex, nofollow">`
> porque esta dirección es una **muestra temporal**: si se da de baja, un
> link ya indexado seguiría apareciendo en las búsquedas durante semanas.
>
> El archivo para la dirección definitiva (`braccis.com.ar`) lo arma
> `herramientas/armar_entrega.py`, que ya saca esa línea. Ver "Publicarlo".

### Cómo darlo de baja

| Qué querés | Dónde | Resultado |
|---|---|---|
| Que deje de verse el sitio | Settings → Pages → Source: `None` | El link muere, el código queda |
| Que no se vea el código | Settings → General → Change visibility | El link **también** muere (Pages gratis necesita repo público) |
| Borrar todo | Settings → Danger Zone → Delete this repository | Desaparece |

Lo que **no** se puede deshacer: si alguien ya clonó o descargó el
repositorio, esa copia queda. Y todo lo que estuvo en un commit sigue en
el historial aunque después se borre el archivo — por eso nunca hay que
subir contraseñas ni claves, ni siquiera "un ratito".

Sitio estático (HTML + CSS + JavaScript, sin frameworks ni build).
Se abre haciendo doble clic en `index.html` y se publica gratis.

---

## Estructura

```
Braccis/
├── index.html          Portada
├── catalogo.html       Catálogo con filtros y buscador
├── contacto.html       Formulario y datos de contacto
├── arrepentimiento.html   Botón de arrepentimiento
├── privacidad.html     Política de privacidad
├── _headers            Cabeceras de seguridad (las lee Cloudflare)
├── _config.yml         Qué archivos NO publica GitHub Pages
├── css/
│   └── styles.css      Todos los estilos
├── js/
│   ├── config.js       ← DATOS DE LA EMPRESA (editar acá)
│   ├── productos.js    ← LAS PRENDAS (editar acá)
│   ├── catalogo.js     Motor del catálogo (no hace falta tocarlo)
│   ├── hoja.js         Lee el Google Sheets y el video (no hace falta tocarlo)
│   ├── carrito.js      Carrito y pedido por WhatsApp (no hace falta tocarlo)
│   ├── contacto.js     Formulario (no hace falta tocarlo)
│   ├── arrepentimiento.js  Botón de arrepentimiento (no hace falta tocarlo)
│   ├── proteccion.js   Que nadie meta el sitio adentro de otro
│   └── main.js         Menú, animaciones (no hace falta tocarlo)
├── img/
│   ├── prendas/        Fotos de las prendas (salieron de los PDF)
│   └── colores/        Muestras de color recortadas de los PDF
├── video/              Video de portada (ver LEEME.txt)
├── docs/               Catálogo PDF para descargar
├── catalogos/          Los PDF originales (no se suben)
├── descargas/          El .zip para subir a Cloudflare
└── herramientas/
    ├── armar_entrega.py      Arma ese .zip
    ├── generar_catalogo.py   Lee los PDF y regenera el catálogo
    ├── armar_plantilla.js    Arma la plantilla del Google Sheets
    └── armar_pdf.py          Arma el catálogo PDF liviano
```

**Con el Google Sheets armado, el día a día se hace desde ahí.** En el
código solo se toca `js/config.js` si cambian los datos de contacto.

Las 53 prendas y sus fotos ya están cargadas, sacadas de los cuatro
catálogos PDF (JEANS, CAP REMERAS, HILO y CAMISAS).

---

## 1. Cargar los datos de la empresa

Abrí `js/config.js` y completá lo que está entre comillas.
Con eso se actualiza el header, el footer, la página de contacto
y todos los botones de WhatsApp de una sola vez.

El único dato con truco es el WhatsApp: va **solo números, con código
de país y sin el 15**.

| Número real        | Cómo se escribe   |
|--------------------|-------------------|
| (011) 15-5555-1234 | `5491155551234`   |
| (0341) 15-666-7777 | `5493416667777`   |

---

## 1 bis. Administrar el sitio desde Google Sheets

Precios, nombres, fotos, prendas ocultas y el video de portada se manejan
desde un Google Sheets. **No hace falta tocar código.**

### Armarlo por primera vez (una sola vez, 10 minutos)

1. Entrá a [sheets.google.com](https://sheets.google.com) con la cuenta de
   la empresa → **Hoja de cálculo en blanco**. Arriba a la izquierda,
   ponele de nombre **Braccis – Catálogo**.
2. **Archivo → Importar → Subir** → elegí el archivo
   `herramientas/plantilla-productos.csv` (ya trae las 53 prendas cargadas).
   En la ventana que aparece elegí **"Reemplazar hoja actual"** → **Importar datos**.
3. Abajo, en la pestaña de la hoja, clic derecho → **Cambiar nombre** →
   escribí **Productos** (exacto, con mayúscula).
4. Abajo a la izquierda, el **+** para agregar otra pestaña. Nombrala
   **Ajustes** y escribí:

   | | A | B |
   |---|---|---|
   | 1 | clave | valor |
   | 2 | video_portada | portada.mp4 |

   (Si todavía no hay video, dejá B2 vacío.)
5. **Archivo → Compartir → Publicar en la Web**.
   - En el primer desplegable elegí **Productos**.
   - En el segundo, **Valores separados por comas (.csv)**.
   - Clic en **Publicar** → **Aceptar**. Copiá el link que aparece.
   - Abajo, en "Contenido publicado y configuración", dejá tildado
     **"Volver a publicar automáticamente cuando se hagan cambios"**.
6. Repetí el paso 5 eligiendo **Ajustes** en el primer desplegable.
   Copiá ese segundo link.
7. Pegá los dos links en `js/config.js`, en `sheetProductos` y
   `sheetAjustes`, y subí el cambio (GitHub Desktop → Commit → Push).

### Uso de todos los días

| Columna | Qué poner | Ejemplo |
|---|---|---|
| **id (no tocar)** | Nunca se cambia. Es cómo el sitio reconoce cada prenda | `somos` |
| **codigo** | El código del catálogo | `27V2205` |
| **nombre** | Como se ve en la web | `Remera Somos` |
| **categoria** | Remeras, Camisas, Blusas, Tejidos o Jeans | `Remeras` |
| **precio** | Solo el número. Acepta con o sin puntos | `18500` o `18.500` |
| **foto** | El link de Google Drive de la foto (ver abajo), o el nombre de un archivo de `img/prendas/` | `https://drive.google.com/file/d/…` |
| **visible** | `si` se muestra · `no` se oculta · `agotado` se muestra con cartel y sin poder comprarse | `agotado` |
| **talles** | Separados por coma | `S, M, L, XL` |
| **descripcion** | Un renglón | `Remera de algodón...` |

- **Sin stock**: si falta un talle, borralo de la columna `talles`. Si
  falta la prenda entera, escribí `agotado` en `visible`: sigue a la vista
  con un cartel, sin botón de compra, y el botón de WhatsApp pregunta
  cuándo vuelve. Si alguien la tenía en el carrito, sale sola.
  **No borres la fila**: se pierden las fotos de colores y los datos.
- **Celda vacía = queda lo que ya estaba.** Si no ponés precio, dice
  "Consultar precio".
- **Prenda nueva**: agregá una fila abajo de todo, **dejá el `id` vacío**
  (se arma solo con el nombre: "Remera Luna" → `remera-luna`) y completá
  nombre, categoria, precio, foto, visible, talles y colores. Sin nombre y
  foto no aparece. Si después le cambian el nombre, cambia el id y se cae
  de los carritos que la tenían guardada.
- **Colores** (columna J): separados por coma, "Negro, Blanco". Los que ya
  tenían bolita del catálogo la conservan; los nuevos aparecen por nombre.
- **Fotos por color** (columna K, `fotos_color`): "Color: foto", separados
  por coma o uno por renglón. La foto como en la columna foto (nombre de
  archivo o enlace de Drive). Al elegir ese color en la ficha cambia la
  foto grande, y el carrito muestra esa foto. Se cargaron las 39 prendas
  cuyas fotos muestran claramente el color; un color sin foto no cambia
  la imagen.

### Cómo cargar una foto desde Google Drive

1. Entrá a [drive.google.com](https://drive.google.com) y subí la foto
   (arrastrarla alcanza). Conviene una carpeta "Fotos Braccis".
2. Clic derecho en la foto → **Compartir** → **Compartir**.
3. Abajo, en "Acceso general", cambiá **Restringido** por
   **Cualquier persona con el vínculo**. ⚠️ Sin esto la foto no se ve en la web.
4. **Copiar vínculo** → **Listo**.
5. Pegá ese link en la columna **foto** de la prenda.

El sitio convierte solo el link de Drive en la imagen, y la achica a
1200 px, así que no importa si la foto original pesa mucho.

Por seguridad **solo se aceptan fotos de Google Drive** (o archivos de
`img/prendas/`). Un link de cualquier otra página se ignora y queda la foto
que ya estaba. Si la foto de Drive no está compartida, en la web aparece un
recuadro con la inicial de la prenda en vez de una imagen rota: es la señal
de que hay que revisar el permiso.
- **Los cambios tardan unos 5 minutos** en verse en la web: es la demora
  de Google al volver a publicar. Si no aparecen, esperá y recargá.
- ⚠️ **Todo lo que está en ese Sheets es público** (cualquiera con el link
  lo puede ver). No pongas costos, datos de proveedores ni nada privado.
- ⚠️ **No cambies los títulos de las columnas** ni los nombres de las
  pestañas. Si el sitio no los encuentra, muestra los datos viejos.

Si el Sheets se rompe o Google no responde, **el sitio sigue funcionando**
con los datos de `js/productos.js`, sin precios.

La plantilla se puede regenerar con `node herramientas/armar_plantilla.js`.

---

## 1 ter. Carrito, pedido por WhatsApp y catálogo PDF

- **Carrito**: en la ficha de cada prenda se elige talle (y color si tiene),
  la cantidad (con − / + o escribiendo el número, hasta 999) y se agrega.
  El botón dice cuántas se agregan ("Agregar 3 al carrito") y, si esa
  prenda con ese talle ya estaba en el carrito, avisa cuántas hay. El
  carrito queda guardado en el navegador del cliente.
- **Venta mayorista**: desde `EMPRESA.mayoristaDesde` unidades (hoy 12,
  **valor de ejemplo: confirmar con Braccis**), la ficha ofrece consultar
  precios mayoristas por WhatsApp y el carrito muestra la casilla "Es una
  compra mayorista". Si la marcan, el mensaje empieza con "Es una compra
  MAYORISTA" y el total se aclara como "a precio minorista". Los precios
  mayoristas no se publican: se pasan por WhatsApp. En 0 no se ofrece.
- **Tipo de pedido**: el mensaje de WhatsApp empieza siempre con
  `TIPO DE PEDIDO: MINORISTA` o `TIPO DE PEDIDO: MAYORISTA`.
- **Canal de WhatsApp**: si `EMPRESA.canalWhatsapp` tiene el link del canal,
  al tocar "Finalizar pedido" aparece una ventana superpuesta "¿Ya te
  sumaste a nuestro canal?" con "Unirme al canal" y "Finalizar pedido" (recién ese botón abre WhatsApp). La cruz, el fondo oscuro o
  Escape vuelven al carrito sin enviar. Vacío = no aparece y el pedido va
  directo. Conectado al canal BRACCIS JEANS.
- **Finalizar pedido**: pide el teléfono obligatorio y abre WhatsApp con
  el mensaje listo, dirigido al número de `js/config.js`:
  > Hola, mi teléfono es 11 5555-1234. Pedido: 1x Remera Somos · Talle M ·
  > Negro ($ 18.500), 1x Jeans Recto Kady · Talle 28 ($ 32.000). Total: $ 50.500
- **No cobra**: el pago se arregla por WhatsApp.
- **Video de portada**: ver `video/LEEME.txt`.
- **Catálogo PDF desde la planilla**: en la pestaña **Ajustes**, fila
  `catalogo_pdf`, se pega el enlace de Google Drive del PDF (compartido con
  "Cualquier persona con el enlace"). Todos los botones "Catálogo PDF" pasan
  a abrir ese archivo. Vacío = se usa el de `docs/`.
- **Catálogo PDF**: `docs/catalogo-braccis-pv2027.pdf`, botón en el menú
  y en la página de catálogo. Con una colección nueva se regenera con
  `python herramientas/armar_pdf.py`.

---

## 1 quater. Datos legales (venta online en Argentina)

> No reemplaza el consejo de un contador o abogado: que Braccis lo confirme.

En el pie de todas las páginas hay tres links que pide la Ley 24.240 de
Defensa del Consumidor:

- **Botón de arrepentimiento** (`arrepentimiento.html`, Res. 424/2020): la
  clienta completa un formulario y la solicitud llega por WhatsApp.
  **Braccis tiene que contestar cada una dentro de las 24 horas con un
  número de trámite.** La clienta tiene 10 días corridos y la devolución
  no le cuesta nada (el envío de vuelta lo paga Braccis).
- **Política de privacidad** (`privacidad.html`, Ley 25.326). Si algún día
  se agrega Google Analytics, un pixel de Meta, newsletter o el formulario
  por mail, hay que actualizar ese texto.
- **Defensa del consumidor: reclamos**: link oficial, en `EMPRESA.reclamos`.

Los datos de la empresa se cargan en `js/config.js` y aparecen solos en el
pie; mientras estén vacíos no se ven:

| Dato | Campo en `config.js` |
|---|---|
| Razón social (como figura en ARCA) | `razonSocial` |
| CUIT | `cuit` |
| Link del QR de Data fiscal (formulario 960 de ARCA) | `dataFiscal` |
| Dirección completa, con número | `direccion` |

---

## 2. Cargar prendas

Todas las prendas están en `js/productos.js`, una por renglón.
Para cargar una nueva, copiá un renglón existente y cambiá los textos:

```js
{
  id: "delfina",                  // único, sin espacios ni acentos
  nombre: "Remera Delfina",
  codigo: "382072",
  categoria: "remeras",           // tiene que existir en CATEGORIAS
  precio: 18500,                  // o null si no se muestra precio
  descripcion: "Remera de algodón peinado, corte holgado.",
  tela: "100% algodón",
  talles: ["S", "M", "L", "XL"],
  colores: [
    { nombre: "Crudo", hex: "#f2ece3" },
    { nombre: "Negro", hex: "#1f1b18" }
  ],
  foto: "img/prendas/delfina.jpg",
  destacado: true                 // true = aparece en la portada
}
```

Detalles que conviene saber:

- Los campos que quedan vacíos (`""` o `[]`) simplemente **no se muestran**,
  no rompen nada. Se puede cargar de a poco.
- Si `foto` queda en `""`, se ve un placeholder rayado con la inicial.
- `destacado: true` la sube a la portada. Poné hasta 8.
- Para agregar una categoría nueva, sumala arriba de todo en `CATEGORIAS`
  y usá ese `id` en las prendas.

### Fotos

Guardalas en `img/prendas/` con nombre simple y sin acentos
(`sunflower.jpg`, `jeans-kady.jpg`). Recomendado: **formato vertical 3:4**
(ej. 900×1200 px), JPG de menos de 300 KB para que el sitio cargue rápido.

---

## 2 bis. Cargar una colección nueva desde un PDF

Cuando llegue un catálogo nuevo no hace falta cargar todo a mano:

1. Copiá el PDF a `catalogos/`.
2. Abrí `herramientas/generar_catalogo.py` y agregá una línea por prenda
   en la lista `PRENDAS`, con el número de página del PDF donde está.
3. Corré:

```bash
python herramientas/generar_catalogo.py
```

El script saca la foto de cada página, la recorta a 900×1200, la guarda
en `img/prendas/` y reescribe `js/productos.js` entero.

Una sola vez, antes de la primera corrida:

```bash
pip install pymupdf pillow
```

**Ojo:** el script *pisa* `js/productos.js`. Si cargaste precios a mano
en ese archivo, pasalos al script antes de volver a correrlo.

---

## 3. Formulario de contacto

Viene funcionando de entrada sin necesidad de servidor: al enviarlo,
**arma el mensaje y lo abre en WhatsApp**.

Si preferís recibir los mensajes por mail:

1. Entrá a [formspree.io](https://formspree.io) y creá una cuenta gratis.
2. Creá un formulario nuevo con el mail donde querés recibirlos.
3. Copiá la URL que te da (algo como `https://formspree.io/f/xxxxxxx`).
4. Pegala en `js/config.js`, en `formEndpoint`.
5. Habilitá esa dirección en las reglas de seguridad: en `connect-src`,
   agregá `https://formspree.io` en las cinco páginas y en `_headers`. Sin
   esto el navegador bloquea el envío. Hoy está afuera a propósito, porque
   no se usa.
6. Actualizá `privacidad.html`: los datos pasan a llegar también por mail.

---

## 4. Ver el sitio mientras se trabaja

Doble clic en `index.html` alcanza para la mayoría de los casos.

Para verlo como se va a ver publicado (con las rutas bien resueltas),
desde la carpeta del proyecto:

```bash
python -m http.server 5173
```

Y abrir `http://localhost:5173` en el navegador.

---

## 5. Publicarlo

### La dirección definitiva: Cloudflare Pages

Es la opción elegida para `braccis.com.ar`: gratis, y lee el archivo
`_headers`, que activa todas las protecciones.

1. Armar el archivo:

   ```bash
   python herramientas/armar_entrega.py
   ```

   Deja `descargas/Braccis-pagina-para-subir.zip` con solo lo que forma el
   sitio, la dirección definitiva puesta y sin el "no indexar". Si el
   dominio es otro, se le pasa: `armar_entrega.py https://otro.com.ar`.
   Antes de guardar controla que no falte nada y que las reglas de
   seguridad coincidan en todos lados.
2. En Cloudflare: **Workers & Pages → Create application → Drag and drop
   your files** y arrastrar ese .zip, sin descomprimirlo.
3. Para actualizar: armar el .zip de nuevo y, en el proyecto, **Create a
   new deployment**.

El dominio se registra en [NIC Argentina](https://nic.ar) y se delega a los
servidores que indica Cloudflare.

### La muestra: GitHub Pages

Es la dirección que está en línea hoy. Se actualiza sola con cada `Commit`
y `Push` desde GitHub Desktop.

- **El repositorio tiene que ser público**: GitHub Pages gratis no funciona
  con repositorios privados. Cuando `braccis.com.ar` esté andando, conviene
  pasarlo a privado (la muestra se apaga, el código no se pierde).
- **GitHub Pages ignora `_headers`.** Por eso las reglas de carga también
  están escritas dentro de cada página, y `js/proteccion.js` cubre lo de
  los marcos. La conexión segura (HTTPS) la obliga GitHub por su cuenta.
- `_config.yml` dice qué archivos no se publican (este README, las
  herramientas).

---

## Sobre los colores

Las bolitas de color que se ven en el catálogo **son recortes del propio PDF**,
no colores elegidos a mano. Según la cápsula, el catálogo dibuja una cosa u otra:

- **Remeras**: el circulito es una foto de la tela
- **Camisas y poleras**: el circulito es la prenda puesta, en ese color
- **Hilo**: no hay circulito. El catálogo lista los colores solo por escrito

Por eso hay prendas que muestran bolitas y otras que muestran solo el nombre
del color. **Es a propósito.** De los 140 colores del catálogo, 81 tienen
muestra dibujada y 59 no.

Cuando el PDF no trae la muestra, no se inventa: va el nombre y nada más.
Si la empresa pasa los colores reales, se pueden cargar a mano en
`js/productos.js` agregando `muestra: "..."` al color que corresponda.

---

## Sobre los textos del sitio

Casi todo lo que se lee en la web sale de los catálogos: el logo, la frase
*"Piezas que te acompañan siempre"*, *"Diseños que te acompañan, calidad que
te representa"* y el nombre de la colección (Primavera–Verano 2027, SS-27).

**Regla para no meter la pata: no inventar texto de marca.** Si hace falta
decir algo nuevo, que sea un dato verificable (cuántas prendas hay, qué
cápsulas la componen) o que lo confirme la empresa.

Hubo tres frases inventadas que ya se sacaron, porque no hay forma de saber
si son ciertas: *"diseñada y confeccionada en Argentina"*, *"trabajamos con
telas seleccionadas y series cortas"* y *"Hecho en Argentina"*. Si la empresa
confirma que fabrica en el país, se pueden poner de vuelta.

---

## Seguridad

Última revisión completa: 29/12/2026.

El sitio es estático: no tiene servidor propio, ni base de datos, ni
usuarios, ni contraseñas, ni pagos. **No hay un "backend" que atacar.** Ese
papel lo cumplen la planilla de Google (precios, stock y fotos) y las
cuentas desde donde se maneja todo.

**Lo único que se guarda es el carrito**, en el navegador de cada persona
(`localStorage`): qué prendas, qué talle, qué color y cuántas. Nunca sale
de su compu o celular. **El teléfono que escribe para finalizar el pedido
no se guarda**: se usa para armar el mensaje de WhatsApp y nada más.
No hay cookies ni analítica.

### Qué está cubierto

| Riesgo | Cómo está resuelto |
|---|---|
| Código escondido en los datos | Todo lo que sale de `productos.js` y de la planilla se escapa antes de mostrarse (`esc()` en `catalogo.js`) |
| Cualquier otra forma de meter código | Reglas de carga (CSP) en cada página y en `_headers`: se prohíbe todo y se habilita solo lo que el sitio usa. Sin programas de terceros, sin código ni estilos sueltos |
| Alguien se mete en la planilla | Las fotos, el video y el PDF solo se aceptan del propio sitio o de Google Drive, los precios solo aceptan números y hay topes de tamaño: no puede ejecutar nada ni mandar a las clientas a otra página. **Sí podría cambiar textos, precios, fotos y el PDF** (por otros de Google Drive): por eso importa quién la puede editar |
| Google no responde o la planilla se rompe | Si lo que llega no es una planilla, se ignora y quedan los datos de `productos.js` |
| Tocar sin querer los códigos de la planilla | La columna `id`, los títulos y los nombres de los ajustes avisan antes de dejarse cambiar |
| Otra página muestra el sitio adentro suyo para hacerse pasar por Braccis | `js/proteccion.js` lo esconde. En Cloudflare, además, `frame-ancestors` |
| Datos personales escritos en la dirección | `form-action 'none'`: los formularios no se envían a ningún lado, arman un mensaje de WhatsApp |
| Carrito manipulado | Se valida al leerlo: solo textos y cantidades enteras |
| Enlaces a otros sitios | `rel="noopener"`, y no se les avisa desde qué página llega cada persona |
| Robots de spam en los formularios | Campo trampa invisible en `contacto.html` y `arrepentimiento.html` |
| Link de Data fiscal mal pegado | Solo se acepta un link de `afip.gob.ar` o `arca.gob.ar` |
| Contraseñas o claves en el código | Ninguna, tampoco en el historial |
| Archivos internos en la web publicada | `_config.yml` los deja afuera de GitHub Pages, y al .zip de Cloudflare entra solo el sitio |

Las reglas de carga están repetidas en las cinco páginas y en `_headers`.
Si se cambia una, hay que cambiarla en los seis lugares:
`armar_entrega.py` avisa y no arma el archivo si no coinciden.

### Lo que la página no puede evitar

- **El pedido llega como un mensaje de WhatsApp, y la clienta lo puede
  editar antes de mandarlo.** Antes de cobrar, siempre comparar los precios
  y el total con la lista.
- **Las pestañas `productos` y `Ajustes` las puede leer cualquiera** que
  tenga el link: nunca poner ahí costos, proveedores, datos de clientas ni
  notas internas. Una pestaña nueva no queda pública sola (comprobado),
  pero para algo privado conviene otra planilla.
- **El mayor riesgo está en las cuentas, no en el código.** Quien entre a
  una de estas cambia todo, así que todas necesitan verificación en dos
  pasos: Google (la planilla y Drive), GitHub, Cloudflare, el WhatsApp que
  recibe los pedidos e Instagram.
- Editar la planilla: solo personas puntuales, nunca "cualquiera con el
  link puede editar".

### Cuando el dominio propio esté andando

- Renovación automática del dominio: si vence, lo puede registrar otro.
- Si no se van a mandar mails desde `@braccis.com.ar`, declararlo en el DNS
  para que nadie pueda hacerse pasar: `TXT` en la raíz `v=spf1 -all`, `TXT`
  en `_dmarc` `v=DMARC1; p=reject` y un `MX` nulo (`0 .`).
- Después de unas semanas sin problemas, subir `Strict-Transport-Security`
  a un año en `_headers`.
- Pasar este repositorio a privado.

### Queda a criterio de ustedes

- **La tipografía se carga desde Google.** Funciona bien, pero Google ve la
  IP de cada visitante. Se puede evitar guardando las fuentes en el sitio.
