from rest_framework.permissions import BasePermission

class IsAdminUser(BasePermission):
    """
    Permission personalizzato che permette l'accesso solo agli admin
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_admin

class IsOwnerOrAdmin(BasePermission):
    """
    Permission che permette l'accesso al proprietario dei dati o agli admin
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        # Gli admin possono vedere tutto
        if request.user.is_admin:
            return True
        # Gli utenti normali possono vedere solo i propri dati
        return obj.user == request.user