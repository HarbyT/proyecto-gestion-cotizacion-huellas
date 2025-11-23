# Generated manually to preserve data during field renames

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('cotizaciones', '0001_initial'),
    ]

    operations = [
        # Add new fields to Cotizacion
        migrations.AddField(
            model_name='cotizacion',
            name='titulo',
            field=models.CharField(blank=True, max_length=200, verbose_name='Título de la cotización'),
        ),
        migrations.AddField(
            model_name='cotizacion',
            name='forma_pago',
            field=models.CharField(blank=True, max_length=200, verbose_name='Forma de pago'),
        ),
        migrations.AddField(
            model_name='cotizacion',
            name='validez_cotizacion',
            field=models.CharField(blank=True, max_length=100, verbose_name='Validez de la cotización'),
        ),
        migrations.AddField(
            model_name='cotizacion',
            name='margen_utilidad',
            field=models.DecimalField(decimal_places=2, default=30, max_digits=5, verbose_name='Margen de utilidad (%)'),
        ),
        migrations.AddField(
            model_name='cotizacion',
            name='incluir_iva',
            field=models.BooleanField(default=True, verbose_name='Incluir IVA'),
        ),
        
        # Rename DetalleCotizacion fields to preserve data
        migrations.RenameField(
            model_name='detallecotizacion',
            old_name='descripcion',
            new_name='descripcion_personalizada',
        ),
        migrations.RenameField(
            model_name='detallecotizacion',
            old_name='cantidad',
            new_name='cantidad_minima',
        ),
        
        # Add new fields to DetalleCotizacion
        migrations.AddField(
            model_name='detallecotizacion',
            name='tipo_papel',
            field=models.CharField(blank=True, max_length=100, verbose_name='Tipo de papel'),
        ),
        migrations.AddField(
            model_name='detallecotizacion',
            name='gramaje',
            field=models.CharField(blank=True, max_length=50, verbose_name='Gramaje'),
        ),
        migrations.AddField(
            model_name='detallecotizacion',
            name='tamaño_personalizado',
            field=models.CharField(blank=True, max_length=100, verbose_name='Tamaño personalizado'),
        ),
        migrations.AddField(
            model_name='detallecotizacion',
            name='acabados_personalizados',
            field=models.TextField(blank=True, verbose_name='Acabados personalizados'),
        ),
        migrations.AddField(
            model_name='detallecotizacion',
            name='tiempo_produccion',
            field=models.CharField(blank=True, max_length=100, verbose_name='Tiempo de producción'),
        ),
    ]
