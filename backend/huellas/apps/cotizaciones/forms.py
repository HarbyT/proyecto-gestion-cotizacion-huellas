from django import forms
from django.forms import inlineformset_factory
from .models import Cotizacion, DetalleCotizacion
from apps.clientes.models import Cliente
from apps.productos.models import Producto

class CotizacionForm(forms.ModelForm):
    """Formulario para crear/editar cotizaciones"""
    
    class Meta:
        model = Cotizacion
        fields = [
            'cliente',
            'titulo',
            'descripcion', 
            'observaciones',
            'condiciones_pago',
            'tiempo_entrega',
            'forma_pago',
            'validez_cotizacion',
            'margen_utilidad',
            'descuento_porcentaje',
            'incluir_iva',
            'iva_porcentaje',
            'fecha_vencimiento'
        ]
        widgets = {
            'cliente': forms.Select(attrs={
                'class': 'form-select',
                'required': True
            }),
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Título de la cotización'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Descripción general de la cotización...'
            }),
            'observaciones': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Observaciones adicionales...'
            }),
            'condiciones_pago': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Ej: 50% anticipo, 50% contra entrega'
            }),
            'tiempo_entrega': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: 5-7 días hábiles'
            }),
            'forma_pago': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Transferencia bancaria, efectivo'
            }),
            'validez_cotizacion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: 30 días'
            }),
            'margen_utilidad': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0,
                'max': 1000,
                'step': 0.01
            }),
            'descuento_porcentaje': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0,
                'max': 100,
                'step': 0.01
            }),
            'incluir_iva': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'iva_porcentaje': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0,
                'max': 100,
                'step': 0.01
            }),
            'fecha_vencimiento': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            })
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Configurar queryset de clientes activos
        self.fields['cliente'].queryset = Cliente.objects.filter(activo=True).order_by('nombre')
        
        # Hacer algunos campos opcionales
        self.fields['titulo'].required = False
        self.fields['descripcion'].required = False
        self.fields['observaciones'].required = False
        self.fields['condiciones_pago'].required = False
        self.fields['tiempo_entrega'].required = False
        self.fields['forma_pago'].required = False
        self.fields['validez_cotizacion'].required = False
        
        # Configurar labels
        self.fields['cliente'].label = "Cliente"
        self.fields['titulo'].label = "Título de la Cotización"
        self.fields['descripcion'].label = "Descripción"
        self.fields['observaciones'].label = "Observaciones"
        self.fields['condiciones_pago'].label = "Condiciones de pago"
        self.fields['tiempo_entrega'].label = "Tiempo de entrega"
        self.fields['forma_pago'].label = "Forma de pago"
        self.fields['validez_cotizacion'].label = "Validez de la cotización"
        self.fields['margen_utilidad'].label = "Margen de utilidad (%)"
        self.fields['descuento_porcentaje'].label = "Descuento general (%)"
        self.fields['incluir_iva'].label = "Incluir IVA"
        self.fields['iva_porcentaje'].label = "IVA (%)"
        self.fields['fecha_vencimiento'].label = "Fecha de vencimiento"

class DetalleCotizacionForm(forms.ModelForm):
    """Formulario para detalles de cotización"""
    
    class Meta:
        model = DetalleCotizacion
        fields = [
            'producto',
            'nombre_producto',
            'descripcion_personalizada',
            'tipo_papel',
            'gramaje',
            'tamaño_personalizado',
            'acabados_personalizados',
            'cantidad_minima',
            'costo_unitario',
            'precio_unitario',
            'tiempo_produccion'
        ]
        widgets = {
            'producto': forms.Select(attrs={
                'class': 'form-select producto-select'
            }),
            'nombre_producto': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del producto'
            }),
            'descripcion_personalizada': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Descripción personalizada del producto'
            }),
            'tipo_papel': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Bond, Propalcote, Couché'
            }),
            'gramaje': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: 90g, 150g'
            }),
            'tamaño_personalizado': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: A4, Carta, 10x15cm'
            }),
            'acabados_personalizados': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Ej: Barniz UV, laminado mate'
            }),
            'cantidad_minima': forms.NumberInput(attrs={
                'class': 'form-control cantidad-input',
                'min': 1,
                'value': 1
            }),
            'costo_unitario': forms.NumberInput(attrs={
                'class': 'form-control costo-input',
                'min': 0,
                'step': 0.01
            }),
            'precio_unitario': forms.NumberInput(attrs={
                'class': 'form-control precio-input',
                'min': 0,
                'step': 0.01
            }),
            'tiempo_produccion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: 3-5 días hábiles'
            })
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Configurar queryset de productos activos
        self.fields['producto'].queryset = Producto.objects.filter(activo=True).order_by('nombre')
        
        # Hacer algunos campos opcionales
        self.fields['nombre_producto'].required = False
        self.fields['descripcion_personalizada'].required = False
        self.fields['tipo_papel'].required = False
        self.fields['gramaje'].required = False
        self.fields['tamaño_personalizado'].required = False
        self.fields['acabados_personalizados'].required = False
        self.fields['tiempo_produccion'].required = False
        
        # Configurar labels
        self.fields['producto'].label = "Producto"
        self.fields['nombre_producto'].label = "Nombre"
        self.fields['descripcion_personalizada'].label = "Descripción personalizada"
        self.fields['tipo_papel'].label = "Tipo de papel"
        self.fields['gramaje'].label = "Gramaje"
        self.fields['tamaño_personalizado'].label = "Tamaño"
        self.fields['acabados_personalizados'].label = "Acabados personalizados"
        self.fields['cantidad_minima'].label = "Cantidad mínima"
        self.fields['costo_unitario'].label = "Costo unitario"
        self.fields['precio_unitario'].label = "Precio unitario"
        self.fields['tiempo_produccion'].label = "Tiempo de producción"

# Formset para manejar múltiples detalles
DetalleCotizacionFormSet = inlineformset_factory(
    Cotizacion,
    DetalleCotizacion,
    form=DetalleCotizacionForm,
    extra=1,  # Número de formularios vacíos adicionales
    min_num=1,  # Mínimo un detalle
    validate_min=True,
    can_delete=True,  # Permitir eliminar detalles
    fields=[
        'producto',
        'nombre_producto',
        'descripcion_personalizada',
        'tipo_papel',
        'gramaje',
        'tamaño_personalizado',
        'acabados_personalizados',
        'cantidad_minima',
        'costo_unitario',
        'precio_unitario',
        'tiempo_produccion'
    ]
)

class CotizacionBusquedaForm(forms.Form):
    """Formulario para buscar y filtrar cotizaciones"""
    
    ESTADOS_CHOICES = [('', 'Todos los estados')] + Cotizacion.ESTADOS
    
    codigo = forms.CharField(
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Código de cotización'
        })
    )
    
    cliente = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Nombre del cliente'
        })
    )
    
    estado = forms.ChoiceField(
        choices=ESTADOS_CHOICES,
        required=False,
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )
    
    fecha_desde = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
    )
    
    fecha_hasta = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
    )