from rest_framework.permissions import (
    SAFE_METHODS,
    BasePermission,
    IsAuthenticated,
    IsAdminUser,
)


class PetsWritePermission(BasePermission):
    message = "Editing pets is restricted to the author only."

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        # Allow only pet owner or staff for updates/deletes
        return request.user.is_staff or obj.user == request.user
