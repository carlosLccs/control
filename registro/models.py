from django.db import models

class Visitante(models.Model):
    PISOS_CHOICES = [
    ('PB', 'Planta Baja'),
    ('1', 'Piso 1'),  # Cambiado de 1 a '1'
    ('2', 'Piso 2'),  # Cambiado de 2 a '2'
    ('3', 'Piso 3'),  # Cambiado de 3 a '3'
    ('4', 'Piso 4'),  # Cambiado de 4 a '4'
    ('5', 'Piso 5'),  # Cambiado de 5 a '5'
    ('6', 'Piso 6'),  # Cambiado de 6 a '6'
    ('7', 'Piso 7'),  # Cambiado de 7 a '7'
    ('8', 'Piso 8'),  # Cambiado de 8 a '8'
    ('9', 'Piso 9'),  # Cambiado de 9 a '9'
    ('10', 'Piso 10'),  # Cambiado de 10 a '10'
    ('PH', 'Penthouse'),
]
    
    DIRECCIONES_POR_PISO = {
        'PB': [
            ('atencion_contribuyente', 'Atención al Contribuyente'),
        ],
        1: [
            ('informatica', 'Informática'),
            
        ],
        2: [
            ('supra', 'Supra'),
            ('planificacion', 'Planificación y Presupuesto'),
        ],
        3: [
            ('despacho', 'Despacho'),
            ('consultoria', 'Consultoría Jurídica'),
        ],
        4: [
            ('solvencia', 'Solvencia'),
            ('recaudacion', 'Recaudación'),
            ('contribuyente_especial', 'Contribuyente Especial'),
            ('concilacion', 'Concilación'),
            ('cancelar_impuesto', 'Cancelar Impuesto'),
        ],
        5: [
            ('administracion', 'Administración'),
            ('comunicacion_social', 'Comunicación Social'),
        ],
        6: [
            ('rrhh', 'Recursos Humanos'),
            ('tecnologia', 'Tecnología'),
        ],
        7: [
            ('prueba', 'Prueba'),
        ],
        8: [
            ('policia_caracas', 'Policía de Caracas'),
            ('bienes_municipales', 'Bienes Municipales'),
        ],
        9: [
            ('transcaracas', 'Transcaracas'),
            ('servicios_generales', 'Servicios Generales'),
        ],
        10: [
            ('imgrad', 'IMGRAD'),
        ],
        'PH': [
            ('consultoria_juridica', 'Consultoría Jurídica'),
        ]
    }
    nombre_apellido = models.CharField(max_length=100, verbose_name='Nombre y Apellido')
    cedula = models.CharField(max_length=20, verbose_name='Cédula de Identidad')
    fecha = models.DateField(auto_now_add=True)
    hora = models.TimeField(auto_now_add=True)
    numero_celular = models.CharField(max_length=15, verbose_name='Número de Celular')
    piso = models.CharField(choices=PISOS_CHOICES)
    direccion = models.CharField(max_length=50)
    observacion = models.CharField(blank=True, null=True, max_length=200, verbose_name='Observación')
    foto = models.ImageField(upload_to='fotos_visitantes/')

    def __str__(self):
        return f"{self.nombre_apellido} - {self.cedula}"
    
    def get_direcciones_choices(self):
        if self.piso == 'PB':
            return self.DIRECCIONES_PISOPB
        elif self.piso == 1:
            return self.DIRECCIONES_PISO1
        elif self.piso == 2:
            return self.DIRECCIONES_PISO2
        elif self.piso == 3:
            return self.DIRECCIONES_PISO3
        elif self.piso == 4:
            return self.DIRECCIONES_PISO4
        elif self.piso == 5:
            return self.DIRECCIONES_PISO5
        elif self.piso == 6:
            return self.DIRECCIONES_PISO6
        elif self.piso == 7:
            return self.DIRECCIONES_PISO7
        elif self.piso == 8:
            return self.DIRECCIONES_PISO8
        elif self.piso == 9:
            return self.DIRECCIONES_PISO9
        elif self.piso == 10:
            return self.DIRECCIONES_PISO10
        elif self.piso == 'PH':
            return self.DIRECCIONES_PISOPH
        return []
