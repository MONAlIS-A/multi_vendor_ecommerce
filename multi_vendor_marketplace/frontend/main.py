
from nicegui import ui

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------

ui.colors(primary='#059669')

ui.query('body').classes('bg-slate-50')

# -----------------------------
# NAVIGATION BAR
# -----------------------------

with ui.header().classes(
    'bg-white text-slate-900 items-center '
    'px-8 py-3 shadow-sm'
):
    ui.label('MARKETPLACE').classes(
        'text-2xl font-bold text-emerald-600'
    )

    ui.space()

    ui.input(
        placeholder='Search products...'
    ).props('outlined rounded dense').classes(
        'w-80'
    )

    ui.button(
        'Categories',
        icon='category'
    ).props('flat color=dark')

    ui.button(
        'My Cart',
        icon='shopping_cart'
    ).props('flat color=dark')

    ui.button(
        'Login'
    ).props('unelevated color=primary')


# -----------------------------
# HERO SECTION
# -----------------------------

with ui.column().classes(
    'w-full max-w-7xl mx-auto px-6 py-10'
):

    with ui.row().classes(
        'w-full bg-emerald-950 rounded-2xl '
        'p-10 items-center justify-between'
    ):

        with ui.column().classes(
            'gap-4 max-w-xl'
        ):

            ui.label(
                'THE MARKETPLACE'
            ).classes(
                'text-emerald-300 font-semibold'
            )

            ui.label(
                'Discover Products.\\nShop Smarter.'
            ).classes(
                'text-white text-5xl font-bold'
            )

            ui.label(
                'Explore thousands of products '
                'from trusted independent sellers.'
            ).classes(
                'text-emerald-100 text-base'
            )

            ui.button(
                'Explore Products',
                icon='arrow_forward'
            ).props(
                'unelevated color=positive'
            )

        ui.image(
            'https://images.unsplash.com/'
            'photo-1441986300917-64674bd600d8'
            '?auto=format&fit=crop&w=900&q=80'
        ).classes(
            'w-96 h-64 rounded-xl object-cover'
        )


    # -----------------------------
    # CATEGORY SECTION
    # -----------------------------

    ui.label(
        'Shop by Category'
    ).classes(
        'text-2xl font-bold text-slate-900 mt-10'
    )

    categories = [
        ('Electronics', 'devices'),
        ('Fashion', 'checkroom'),
        ('Home & Living', 'chair'),
        ('Accessories', 'watch'),
    ]

    with ui.grid(columns=4).classes('w-full gap-4'):

        for name, icon in categories:

            with ui.card().classes(
                'w-full p-5 items-center '
                'shadow-sm hover:shadow-md'
            ):
                ui.icon(
                    icon,
                    size='2rem'
                ).classes('text-emerald-600')

                ui.label(name).classes(
                    'font-semibold text-slate-800'
                )


    # -----------------------------
    # FEATURED PRODUCTS
    # -----------------------------

    ui.label(
        'Trending Products'
    ).classes(
        'text-2xl font-bold text-slate-900 mt-10'
    )

    products = [
        {
            'name': 'Premium Headphones',
            'price': '$89.00',
            'image': (
                'https://images.unsplash.com/'
                'photo-1505740420928-5e560c06d30e'
                '?auto=format&fit=crop&w=600&q=80'
            )
        },
        {
            'name': 'Modern Watch',
            'price': '$120.00',
            'image': (
                'https://images.unsplash.com/'
                'photo-1523275335684-37898b6baf30'
                '?auto=format&fit=crop&w=600&q=80'
            )
        },
        {
            'name': 'Classic Sneakers',
            'price': '$75.00',
            'image': (
                'https://images.unsplash.com/'
                'photo-1542291026-7eec264c27ff'
                '?auto=format&fit=crop&w=600&q=80'
            )
        },
        {
            'name': 'Travel Backpack',
            'price': '$65.00',
            'image': (
                'https://images.unsplash.com/'
                'photo-1553062407-98eeb64c6a62'
                '?auto=format&fit=crop&w=600&q=80'
            )
        }
    ]

    with ui.grid(columns=4).classes('w-full gap-5'):

        for product in products:

            with ui.card().classes(
                'w-full overflow-hidden '
                'shadow-sm hover:shadow-lg'
            ):

                ui.image(
                    product['image']
                ).classes(
                    'w-full h-52 object-cover'
                )

                with ui.column().classes('p-3 gap-2'):

                    ui.label(
                        product['name']
                    ).classes(
                        'font-semibold text-slate-800'
                    )

                    ui.label(
                        product['price']
                    ).classes(
                        'text-xl font-bold text-emerald-600'
                    )

                    ui.button(
                        'Add to Cart',
                        icon='shopping_cart'
                    ).props(
                        'outline color=primary'
                    ).classes('w-full')


# -----------------------------
# FOOTER
# -----------------------------

with ui.footer().classes(
    'bg-slate-900 text-white p-6'
):
    ui.label(
        '© 2026 Marketplace. All rights reserved.'
    )


# -----------------------------
# START APPLICATION
# -----------------------------

ui.run(
    title='Marketplace',
    port=8080,
    reload=True
)
