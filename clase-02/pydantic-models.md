# Pydantic Models (Version larga en Markdown)

Fuente original:
https://pydantic.dev/docs/validation/latest/concepts/models/

Nota:
Este documento es una adaptacion extensa en espanol de la pagina, organizada para estudio. No es una copia literal del HTML.

## Indice
- 1. Que es un model en Pydantic
- 2. Que significa "validation" en Pydantic
- 3. Uso basico
- 4. Metodos y atributos clave de `BaseModel`
- 5. Conversion de datos
- 6. Extra data (`ignore`, `forbid`, `allow`)
- 7. Modelos anidados
- 8. Rebuilding de schema (`model_rebuild`)
- 9. Validacion en modo Python, JSON y strings
- 10. Crear modelos sin validacion (`model_construct`)
- 11. Custom `__init__` y `model_post_init`
- 12. Manejo de errores (`ValidationError`)
- 13. Instancias arbitrarias y `from_attributes`
- 14. Copia de modelos (`model_copy`)
- 15. Generic models
- 16. Creacion dinamica (`create_model`)
- 17. `RootModel` y root types custom
- 18. Faux immutability (`frozen`)
- 19. Abstract base classes
- 20. Field ordering
- 21. Atributos excluidos automaticamente
- 22. Firma de modelo (`inspect.signature`)
- 23. Pattern matching estructural
- 24. Copias de atributos durante validacion
- 25. Recomendaciones practicas

## 1) Que es un model en Pydantic
Un model en Pydantic es una clase que hereda de `BaseModel` y define campos con type hints.

Sirve para:
- Validar entrada no confiable
- Convertir/coaccionar tipos cuando corresponde
- Serializar salida de forma consistente
- Generar JSON Schema

En otras palabras: define contrato de datos + runtime validation.

## 2) Que significa "validation" en Pydantic
En Pydantic, "validation" incluye mas que verificar reglas:
- Parseo
- Coercion
- Construccion de una instancia valida

Idea clave:
Pydantic garantiza que el resultado final cumpla tipos/restricciones. No garantiza que el input original estuviera bien tipado.

## 3) Uso basico
```python
from pydantic import BaseModel, ConfigDict

class User(BaseModel):
    id: int
    name: str = 'Jane Doe'
    model_config = ConfigDict(str_max_length=10)

u = User(id='123')
assert u.id == 123
assert u.name == 'Jane Doe'
assert u.model_dump() == {'id': 123, 'name': 'Jane Doe'}
```

## 4) Metodos y atributos clave de BaseModel
Metodos mas usados:
- `model_validate(obj)`
- `model_validate_json(raw_json)`
- `model_validate_strings(dict_de_strings)`
- `model_dump()`
- `model_dump_json()`
- `model_copy(deep=False)`
- `model_json_schema()`
- `model_construct(...)`
- `model_rebuild()`

Atributos utiles:
- `model_fields`
- `model_computed_fields`
- `model_extra`
- `model_fields_set`

## 5) Conversion de datos
Pydantic convierte datos cuando puede hacerlo de forma consistente con el tipo declarado.

```python
from pydantic import BaseModel

class M(BaseModel):
    a: int
    b: float
    c: str

print(M(a=3.0, b='2.72', c=b'binary data').model_dump())
# {'a': 3, 'b': 2.72, 'c': 'binary data'}
```

Para desactivar coerciones, usar strict mode.

## 6) Extra data
Controlado por `ConfigDict(extra=...)`:
- `ignore` (default): ignora campos desconocidos
- `forbid`: error si hay campos extra
- `allow`: conserva extras en `__pydantic_extra__`

```python
from pydantic import BaseModel, ConfigDict

class A(BaseModel):
    x: int
    model_config = ConfigDict(extra='allow')

a = A(x=1, y='z')
print(a.model_dump())
# {'x': 1, 'y': 'z'}
```

`model_validate()` y similares permiten override puntual con argumento `extra=...`.

## 7) Modelos anidados
```python
from typing import Optional
from pydantic import BaseModel

class Foo(BaseModel):
    count: int
    size: Optional[float] = None

class Bar(BaseModel):
    apple: str = 'x'
    banana: str = 'y'

class Spam(BaseModel):
    foo: Foo
    bars: list[Bar]

m = Spam(foo={'count': 4}, bars=[{'apple': 'x1'}, {'apple': 'x2'}])
print(m.model_dump())
```

Tambien soporta modelos recursivos/self-referencing (forward annotations).

## 8) Rebuilding de schema
Si usas referencias adelantadas que aun no existen al definir la clase, podes necesitar `model_rebuild()`.

```python
from pydantic import BaseModel, PydanticUserError

class Foo(BaseModel):
    x: 'Bar'

try:
    Foo.model_json_schema()
except PydanticUserError:
    pass

class Bar(BaseModel):
    pass

Foo.model_rebuild()
print(Foo.model_json_schema())
```

En V2 reemplaza `update_forward_refs()` de V1.

## 9) Validacion en tres modos
Pydantic valida en:

1. Python mode
- Constructor `__init__`
- `model_validate()`

2. JSON mode
- `model_validate_json()`

3. Strings mode
- `model_validate_strings()`

Ejemplo comparado:
```python
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ValidationError

class User(BaseModel):
    id: int
    name: str = 'John Doe'
    signup_ts: Optional[datetime] = None

print(User.model_validate({'id': 123, 'name': 'James'}))

try:
    User.model_validate_json('{"id": 123, "name": 123}')
except ValidationError as e:
    print(e)

print(User.model_validate_strings({'id': '123', 'name': 'James'}))
```

## 10) `model_construct()` (sin validacion)
`model_construct()` crea instancias sin ejecutar validadores ni conversiones.

Casos posibles:
- Data ya validada
- Evitar side-effects de validadores
- Casos de performance muy especificos

Advertencias:
- Puede crear instancias invalidas
- No convierte dicts anidados a modelos automaticamente
- Con `extra='forbid'` no lanza error; ignora extras

## 11) Custom `__init__` y `model_post_init`
Se puede definir `__init__`, pero no es recomendado para logica de validacion porque podes perder controles (`strict`, `extra`, contexto, etc.).

Patron recomendado: usar validadores o `model_post_init`.

```python
from typing import Any
from pydantic import BaseModel

class MyModel(BaseModel):
    id: int

    def model_post_init(self, context: Any) -> None:
        # post-procesamiento seguro
        pass
```

## 12) Error handling
Cuando falla la validacion, Pydantic lanza un unico `ValidationError` con todas las fallas.

```python
from pydantic import BaseModel, ValidationError

class Model(BaseModel):
    list_of_ints: list[int]
    a_float: float

data = {
    'list_of_ints': ['1', 2, 'bad'],
    'a_float': 'not a float',
}

try:
    Model(**data)
except ValidationError as e:
    print(e)
```

## 13) Instancias arbitrarias y `from_attributes`
Ex "ORM mode".
Permite validar objetos leyendo atributos en lugar de dict keys.

```python
from pydantic import BaseModel, ConfigDict

class Pet(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str
```

Muy util con SQLAlchemy u ORMs similares.

## 14) `model_copy`
```python
from pydantic import BaseModel

class BarModel(BaseModel):
    whatever: int

class FooBarModel(BaseModel):
    banana: float
    foo: str
    bar: BarModel

m = FooBarModel(banana=3.14, foo='hello', bar={'whatever': 123})

print(m.model_copy(update={'banana': 0}))
print(id(m.bar) == id(m.model_copy().bar))           # True (shallow)
print(id(m.bar) == id(m.model_copy(deep=True).bar))  # False (deep)
```

## 15) Generic models
Pydantic soporta genericos con sintaxis clasica (`Generic[T]`) y nueva (PEP 695 en Python 3.12+).

```python
from typing import Generic, TypeVar
from pydantic import BaseModel

T = TypeVar('T')

class Response(BaseModel, Generic[T]):
    data: T

print(Response[int](data=1))
print(Response[str](data='ok'))
```

Puntos importantes:
- Las clases parametrizadas se cachean
- Heredan config/validadores/serializacion
- Evitar `isinstance(x, GenericModel[int])` directo; mejor subclass parametrizada

### 15.1 Unparametrized type variables
Si no parametrizas:
- Con bound/constraints/default: se usan esas referencias
- Sin bound: fallback a `Any`

Puede haber data loss en casos no parametrizados.

### 15.2 Serializacion de genericos no parametrizados
Con upper bounds/defaults, la serializacion puede no incluir todos los campos esperados del subtipo concreto.

Para controlar esto, revisar `SerializeAsAny`.

## 16) Creacion dinamica de modelos
Con `create_model()` podes definir campos en runtime.

```python
from pydantic import BaseModel, create_model

DynamicFoobar = create_model('DynamicFoobar', foo=str, bar=(int, 123))
```

Tambien admite:
- `__base__`
- `__config__`
- `__validators__`

Atencion: evaluar anotaciones dinamicas puede ejecutar codigo segun contexto de introspeccion.

## 17) `RootModel` y custom root types
`RootModel` permite modelos cuya raiz es una lista/dict/etc.

```python
from pydantic import RootModel

Pets = RootModel[list[str]]
print(Pets(['dog', 'cat']))
print(Pets.model_validate(['dog', 'cat']))
print(Pets.model_json_schema())
```

Podes agregar `__iter__` / `__getitem__` para ergonomia.

## 18) Faux immutability (`frozen`)
`ConfigDict(frozen=True)` evita reasignacion de atributos del modelo.

Pero si un campo es mutable (ej. dict), su contenido interno igual puede mutar.

```python
from pydantic import BaseModel, ConfigDict

class Foo(BaseModel):
    model_config = ConfigDict(frozen=True)
    a: str
    b: dict

f = Foo(a='hello', b={'apple': 'pear'})
# f.a = 'x'  -> error
f.b['apple'] = 'grape'  # permitido (mutabilidad interna)
```

## 19) Abstract base classes
Se puede combinar `BaseModel` con `abc.ABC`.

```python
import abc
from pydantic import BaseModel

class AbstractModel(BaseModel, abc.ABC):
    a: str

    @abc.abstractmethod
    def run(self):
        pass
```

## 20) Field ordering
El orden de campos impacta en:
- JSON Schema
- orden de errores
- orden de serializacion (`model_dump`)

## 21) Atributos excluidos automaticamente

### 21.1 `ClassVar`
Los `ClassVar` no son fields del modelo.

### 21.2 Private attrs
Atributos con prefijo `_`:
- No son fields
- No se validan como input
- No aparecen en schema

Se gestionan con `PrivateAttr` y/o `model_post_init`.

## 22) Model signature
Pydantic genera una firma de funcion para el constructor en base a fields y aliases.

Util para:
- introspeccion
- FastAPI
- tools de testing/generacion

Si alias/nombre no son identificadores validos, puede aparecer `**data`.

## 23) Structural pattern matching
Compatible con `match/case` de Python 3.10+.

```python
from pydantic import BaseModel

class Pet(BaseModel):
    name: str
    species: str

a = Pet(name='Bones', species='dog')
match a:
    case Pet(species='dog', name=dog_name):
        print(f'{dog_name} is a dog')
    case _:
        print('No dog matched')
```

## 24) Attribute copies
Durante validacion, en muchos casos Pydantic copia valores de entrada para poder convertir sin mutar el objeto original.

No siempre copia (por ejemplo, al pasar ciertas instancias de modelo).

Se puede ajustar comportamiento con `revalidate_instances`.

## 25) Recomendaciones practicas
1. Defini `extra` explicitamente (`forbid` en capas de borde suele ser buena opcion).
2. Usa `model_validate_json` para payload JSON crudo.
3. No uses `model_construct` por defecto; medi primero con profiling.
4. Si hay forward refs/generics complejos, usa `model_rebuild` en un punto controlado.
5. Usa tipos concretos (`list`, `dict`) para performance mas predecible.
6. Apoyate en `ValidationError` para observabilidad de datos malos.

## Links relacionados
- Fields: https://pydantic.dev/docs/validation/latest/concepts/fields/
- Types: https://pydantic.dev/docs/validation/latest/concepts/types/
- JSON Schema: https://pydantic.dev/docs/validation/latest/concepts/json_schema/
- JSON: https://pydantic.dev/docs/validation/latest/concepts/json/
- Validators: https://pydantic.dev/docs/validation/latest/concepts/validators/
- Config: https://pydantic.dev/docs/validation/latest/concepts/config/
- Serialization: https://pydantic.dev/docs/validation/latest/concepts/serialization/
- Strict mode: https://pydantic.dev/docs/validation/latest/concepts/strict_mode/
- Dataclasses: https://pydantic.dev/docs/validation/latest/concepts/dataclasses/
- Performance: https://pydantic.dev/docs/validation/latest/concepts/performance/
