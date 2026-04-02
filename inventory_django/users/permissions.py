from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['admin']

class IsManager(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['manager', 'admin']


class IsStaff(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['staff', 'manager', 'admin']