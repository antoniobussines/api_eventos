
ENDPOINT EVENTOS

## nombre  
event 
## METHOD  
POST 
## DESCRIPCION  
sirve para generar eventos que por configuracion tendran el estado pendiente
## TIPO 
Json
## ESTRUCTURA_BODY  
{ "nombre" : "nombre_evento"}


--------------------------------------------------------------------------------


## nombre
event/id_evento
## METHOD
PUT
## DESCRIPCION
actualiza el estado del evento de piendiente a completado
## TIPO
no necesita
## ESTRUCTURA_BODY
no necesita

...............................................................................


## nombre
event/id_evento
## METHOD
DELETE
## DESCRIPCION
sirve para eliminar el evento
## TIPO
no necesita
## ESTRUCTURA_BODY
no necesita


----------------------------------------------------------------------------------

Auths

-----------------------------------------------------------------------------------

## nombre
auth/crearUser
## METHOD
POST
## DESCRIPCION
sirve para crear usuario
## TIPO
JSON
## ESTRUCTURA BODY
{"nombre" : "juan", "contrasena" : "1234", "rol" : "user/admin"}


------------------------------------------------------------------------------------


## nombre
auth/login
## METHOD
POST
## DESCRIPCION
se comprueba que el usuario se encuentra en la bd de usuarios si es asi genera un tocken de acceso para usar los eventos
## TIPO
from-encode
## ESTRUCTURA BODY
username luis
password 1234

-----------------------------------------------------------------------------------------

events

------------------------------------------------------------------------------------------

## NOMBRE
eventos
## METHOD
GET
## DESCRIPCION
muestra todos los eventos generados
## TIPO
necesesita autenticacion 
Authorization | Bearer tocken generado en login 
## ESTRUCTURA BODY
no necesita


----------------------------------------------------------------------------------------------


## NOMBRE
eventos/reporte/id_evento
## METHOD
GET
## DESCRIPCION
permite mostrar un evento en especifico
## TIPO
necesesita autenticacion 
Authorization | Bearer tocken generado en login 
## ESTRUCTURA BODY
no necesita

--------------------------------------------------------------------------------------------------

exportacion

---------------------------------------------------------------------------------------------------


## NOMBRE 
solo pon el tipo de aechivo 
## METHOD
POST
## DESCRIPCION
exporta los datos de la tabla eventos a 3 tipos de formato 
## TIPO 
Authorization | Bearer tocken generado en login 
## ESTRUCTURA BODY
no necesita
