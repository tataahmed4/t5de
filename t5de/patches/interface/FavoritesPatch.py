from ...patch import InterfacePatch


class FavoritesPatch(InterfacePatch):
    def __init__(self):
        super(FavoritesPatch, self).__init__()

        self.register('FAVORITES_LOAD_JS', 'shop/ShopMode.js', r'var categoryNames = \[\];')
        self.register('FAVORITES_ADD_UI', 'shop/ShopMode.js', r'class="more-info')
        self.register('FAVORITES_ADD_SELECTOR', 'shop/ShopMode.js', r'dialog\.elMoreInfo =')
        self.register('FAVORITES_ADD_LOGIC', 'shop/ShopMode.js', r'var categoryNames = \[\];')
        self.register('FAVORITES_ADD_CSS', 'shop/style.css', r'.more-info')

    def setup(self, context):
        self.deploy_asset('js/t5de_favorites.js', 't5de/t5de_favorites.js', context)

    def patch(self, context):
        if context.pattern == 'FAVORITES_LOAD_JS':
            context.write('(function () {\n', indent=2)
            context.write('if (window.t5deFavorites) return;\n', indent=3)
            context.write('var s = document.createElement("script");\n', indent=3)
            context.write('s.src = "../t5de/t5de_favorites.js";\n', indent=3)
            context.write('document.getElementsByTagName("head")[0].appendChild(s);\n', indent=3)
            context.write('})();\n', indent=2)
            context.write(context.line)
        elif context.pattern == 'FAVORITES_ADD_UI':
            # We assume we are in a template string or similar concatenation
            line = context.line.strip()
            if line.endswith('+'):
                context.write(context.line)
                context.write('\'<button class="t5de-btn t5de-btn-secondary t5de-favorite" data-ui-name="FavoriteButton">★</button>\' +\n', indent=2)
            else:
                # If it doesn't end with +, we might need a different approach, but following ShopModePatch style:
                context.write(context.line.replace("'>", "' +\n      '<button class=\"t5de-btn t5de-btn-secondary t5de-favorite\" data-ui-name=\"FavoriteButton\">★</button>\'>"))
        elif context.pattern == 'FAVORITES_ADD_SELECTOR':
            context.write(context.line)
            context.write('dialog.elFavoriteButton = dialog.innerElement.querySelector("button.t5de-favorite");\n', indent=1)
        elif context.pattern == 'FAVORITES_ADD_LOGIC':
            context.write('if (typeof product !== "undefined" && dialog.elFavoriteButton) {\n', indent=2)
            context.write('var favBtn = dialog.elFavoriteButton;\n', indent=3)
            context.write('var favPid = product.id;\n', indent=3)
            context.write('var updateFavStyle = function() {\n', indent=3)
            context.write('if (window.t5deFavorites && window.t5deFavorites.is(favPid)) {\n', indent=4)
            context.write('favBtn.style.color = "#ffcc00";\n', indent=5)
            context.write('} else {\n', indent=4)
            context.write('favBtn.style.color = "";\n', indent=5)
            context.write('}\n', indent=4)
            context.write('};\n', indent=3)
            context.write('updateFavStyle();\n', indent=3)
            context.write('dialog.elFavoriteButton.onclick = function(e) {\n', indent=3)
            context.write('if (e) { e.stopPropagation(); }\n', indent=4)
            context.write('if (window.t5deFavorites) {\n', indent=4)
            context.write('window.t5deFavorites.toggle(favPid);\n', indent=5)
            context.write('updateFavStyle();\n', indent=5)
            context.write('}\n', indent=4)
            context.write('};\n', indent=3)
            context.write('}\n', indent=2)
            context.write(context.line)
        elif context.pattern == 'FAVORITES_ADD_CSS':
            context.write('.t5de-favorite {\n')
            context.write('    font-size: calc(18px * var(--scale)) !important;\n')
            context.write('    padding: 0 calc(8px * var(--scale)) !important;\n')
            context.write('    min-width: auto !important;\n')
            context.write('    margin-left: calc(5px * var(--scale));\n')
            context.write('    vertical-align: middle;\n')
            context.write('}\n\n')
            context.write(context.line)
