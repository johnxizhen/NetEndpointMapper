from django.contrib import admin
from django.http import HttpResponse
from .models import SwitchInventory,ArpTable,EndpointTable
import csv,datetime

class ExportFunction:
    def export_as_csv(self, request, queryset):
        meta = self.model._meta
        field_names = [field.name for field in meta.fields]
        
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename={}'.format(meta)
        writer = csv.writer(response)

        writer.writerow(field_names)
        for obj in queryset:
            row = writer.writerow([getattr(obj,field) for field in field_names])
        return response

    export_as_csv.short_description = "Export Selected as CSV"



@admin.register(EndpointTable)
class ArpTableAdminView(admin.ModelAdmin, ExportFunction):
    list_display = ('location', 'ip', 'mac', 'vlan','switch','interface','last_seen')
    list_filter = ['location','vlan']
    search_fields = ['ip', 'mac', 'switch']
    actions = ['export_as_csv']
    