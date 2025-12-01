"""
Design Tokens for FI Dashboard
Centralized design system values for colors, spacing, typography, shadows, and radii.
"""

# ============================================
# COLOR SYSTEM
# ============================================

COLORS = {
    # Surfaces/Backgrounds
    "bg_app": "#e8edf5",
    "bg_primary": "#F3F5F7",  # Light gray background
    "bg_secondary": "#FFFFFF",  # White cards
    "bg_tertiary": "#E5E7EB",  # Light gray elements
    "surface_main": "#ffffff",
    "surface_sidebar": "#fdf4ec",
    "surface_card": "#ffffff",
    "surface_pill": "#f4f6fb",
    
    # Text
    "text_main": "#111827",
    "text_primary": "#111827",  # Dark text
    "text_secondary": "#6B7280",  # Medium gray
    "text_tertiary": "#9CA3AF",  # Light gray
    "text_muted": "#6b7280",
    "text_soft": "#9ca3af",
    
    # Accents
    "accent_mint": "#7fc8b5",
    "accent_mint_soft": "#eafffc",
    "accent_lime": "#d9f2a6",
    "accent_lime_soft": "#fcffe9",
    "accent_peach": "#f4c3a1",
    "accent_peach_soft": "#fff4ec",
    "accent_teal": "#5FAD81",  # Primary teal
    "accent_teal_soft": "#d7f0ec",
    "accent_red": "#ef4444",
    "accent_amber": "#f59e0b",
    
    # Status colors
    "positive": "#10B981",  # Green for positive changes
    "negative": "#EF4444",  # Red for negative changes
    "warning": "#F59E0B",  # Orange for warnings
    
    # Shadows
    "shadow": "rgba(0, 0, 0, 0.1)",
    
    # Borders & lines
    "border_subtle": "#e5e7eb",
}

# Gradient definitions
GRADIENTS = {
    "sidebar": "linear-gradient(180deg, #fff7ef 0%, #fdf4ec 40%, #fff 100%)",
    "mint": "linear-gradient(180deg, #eafffc 0%, #c1ece2 100%)",
    "lime": "linear-gradient(180deg, #fcffe9 0%, #e5f4b3 100%)",
    "peach": "linear-gradient(180deg, #fff4ec 0%, #f4c3a1 100%)",
    "teal": "linear-gradient(135deg, #6b9e9a 0%, #81c3b5 100%)",
}

# ============================================
# SPACING SCALE (4-point base)
# ============================================

SPACING = {
    "xs": "4px",
    "sm": "8px",
    "md": "12px",
    "lg": "16px",
    "xl": "24px",
    "2xl": "32px",
    "3xl": "48px",
}

# ============================================
# BORDER RADII
# ============================================

RADII = {
    "sm": "16px",
    "md": "20px",
    "lg": "24px",
    "pill": "9999px",
}

# ============================================
# SHADOWS
# ============================================

SHADOWS = {
    "sm": "0 4px 10px rgba(15, 23, 42, 0.05)",
    "md": "0 12px 24px rgba(15, 23, 42, 0.08)",
    "lg": "0 18px 40px rgba(15, 23, 42, 0.08)",
}

# ============================================
# TYPOGRAPHY
# ============================================

TYPOGRAPHY = {
    "font_family": '"Inter", system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif',
    
    # Font sizes
    "text_xs": "11px",
    "text_sm": "12px",
    "text_base": "13px",
    "text_md": "14px",
    "text_lg": "16px",
    "text_xl": "18px",
    "text_2xl": "24px",
    "text_3xl": "28px",
    
    # Font weights
    "weight_normal": "400",
    "weight_medium": "500",
    "weight_semibold": "600",
    "weight_bold": "700",
    
    # Letter spacing
    "tracking_tight": "-0.03em",
    "tracking_normal": "0",
}

# ============================================
# LAYOUT DIMENSIONS
# ============================================

LAYOUT = {
    "shell_max_width": "1400px",
    "shell_padding_x": "32px",
    "shell_padding_y": "24px",
    "shell_margin": "48px",
    "sidebar_width": "240px",
    "grid_gap": "32px",
}

# ============================================
# RESPONSIVE BREAKPOINTS
# ============================================

BREAKPOINTS = {
    "mobile": "640px",
    "tablet": "1024px",
    "desktop": "1400px",
}
