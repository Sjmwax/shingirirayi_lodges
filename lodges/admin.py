from django.contrib import admin
from django.utils.html import format_html
from .models import Branch, BranchPhoto, RoomType, RoomTypePhoto, Room, RoomPhoto, Booking


class BranchPhotoInline(admin.TabularInline):
    model = BranchPhoto
    extra = 1
    fields = ('image', 'order', 'photo_preview')
    readonly_fields = ('photo_preview',)
    
    def photo_preview(self, obj):
        if obj.image:
            return format_html(f'<img src="{obj.image.url}" width="100" height="100" />')
        return 'No image'
    photo_preview.short_description = 'Preview'


class RoomTypePhotoInline(admin.TabularInline):
    model = RoomTypePhoto
    extra = 1
    fields = ('image', 'order', 'photo_preview')
    readonly_fields = ('photo_preview',)
    
    def photo_preview(self, obj):
        if obj.image:
            return format_html(f'<img src="{obj.image.url}" width="100" height="100" />')
        return 'No image'
    photo_preview.short_description = 'Preview'


class RoomPhotoInline(admin.TabularInline):
    model = RoomPhoto
    extra = 1
    fields = ('image', 'order', 'photo_preview')
    readonly_fields = ('photo_preview',)
    
    def photo_preview(self, obj):
        if obj.image:
            return format_html(f'<img src="{obj.image.url}" width="100" height="100" />')
        return 'No image'
    photo_preview.short_description = 'Preview'


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'phone', 'photo_preview', 'photo_count')
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'city')
        }),
        ('Contact Details', {
            'fields': ('phone', 'email')
        }),
        ('Description & Photo', {
            'fields': ('description', 'photo')
        }),
        ('Address', {
            'fields': ('address',),
            'classes': ('collapse',)
        }),
    )
    inlines = [BranchPhotoInline]
    
    def photo_preview(self, obj):
        if obj.photo:
            return format_html(f'<img src="{obj.photo.url}" width="50" height="50" />')
        return 'No photo'
    photo_preview.short_description = 'Main Photo'
    
    def photo_count(self, obj):
        return f"{obj.photos.count()}/5 photos"
    photo_count.short_description = 'Gallery'


@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'photo_preview', 'photo_count')
    fieldsets = (
        ('Room Type Information', {
            'fields': ('name', 'price')
        }),
        ('Description & Photo', {
            'fields': ('description', 'photo')
        }),
    )
    inlines = [RoomTypePhotoInline]
    
    def photo_preview(self, obj):
        if obj.photo:
            return format_html(f'<img src="{obj.photo.url}" width="50" height="50" />')
        return 'No photo'
    photo_preview.short_description = 'Main Photo'
    
    def photo_count(self, obj):
        return f"{obj.photos.count()}/3 photos"
    photo_count.short_description = 'Gallery'


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('number', 'branch', 'room_type', 'is_available', 'photo_count')
    list_filter = ('branch', 'room_type', 'is_available')
    fieldsets = (
        ('Room Information', {
            'fields': ('number', 'branch', 'room_type', 'is_available')
        }),
    )
    inlines = [RoomPhotoInline]
    
    def photo_count(self, obj):
        return f"{obj.photos.count()}/5 photos"
    photo_count.short_description = 'Gallery'


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('guest_name', 'email', 'phone', 'branch', 'room_type', 'check_in', 'check_out', 'created_at')
    list_filter = ('created_at', 'check_in', 'branch', 'room_type')
    search_fields = ('guest_name', 'email', 'phone')
    readonly_fields = ('created_at',)
    fieldsets = (
        ('Guest Information', {
            'fields': ('guest_name', 'email', 'phone')
        }),
        ('Booking Details', {
            'fields': ('branch', 'room_type', 'room', 'check_in', 'check_out')
        }),
        ('System Info', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
