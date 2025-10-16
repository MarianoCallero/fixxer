from antlr4 import *

class JavaParserBase(Parser):
    def __init__(self, input_stream, output=None):
        super().__init__(input_stream)
    
    def DoLastRecordComponent(self):
        """
        Verifica si el último componente de record es válido.
        Retorna True si es válido, False en caso contrario.
        """
        try:
            ctx = self.getContext()
            
            # Verificar si tenemos el contexto correcto
            if not self._isRecordComponentListContext(ctx):
                return True
            
            # Obtener componentes de record
            record_components = self._getRecordComponents(ctx)
            
            if not record_components:
                return True
            
            # Verificar que ELLIPSIS solo aparezca en el último componente
            for i, component in enumerate(record_components):
                if self._hasEllipsis(component) and i + 1 < len(record_components):
                    return False
            
            return True
            
        except Exception as e:
            # Log del error si es necesario
            # print(f"Error en DoLastRecordComponent: {e}")
            return True  # Valor por defecto seguro
    
    def _isRecordComponentListContext(self, ctx):
        """Verifica si el contexto es RecordComponentListContext"""
        return (hasattr(ctx, 'recordComponent') and 
                'RecordComponentList' in ctx.__class__.__name__)
    
    def _getRecordComponents(self, ctx):
        """Obtiene la lista de componentes de record del contexto"""
        if hasattr(ctx, 'recordComponent'):
            components = ctx.recordComponent()
            return components if components else []
        return []
    
    def _hasEllipsis(self, component):
        """Verifica si un componente tiene ELLIPSIS"""
        if hasattr(component, 'ELLIPSIS'):
            ellipsis = component.ELLIPSIS()
            return ellipsis is not None
        return False