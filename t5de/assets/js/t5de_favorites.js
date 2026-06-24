(function () {
    var STORAGE_KEY = "t5de.favorites";

    function getFavorites() {
        try {
            var raw = window.localStorage.getItem(STORAGE_KEY);
            return raw ? JSON.parse(raw) : [];
        } catch (e) {
            return [];
        }
    }

    function saveFavorites(favs) {
        try {
            window.localStorage.setItem(STORAGE_KEY, JSON.stringify(favs));
        } catch (e) {
        }
    }

    function isFavorite(pid) {
        var favs = getFavorites();
        return favs.indexOf(String(pid)) !== -1;
    }

    function toggleFavorite(pid) {
        var favs = getFavorites();
        var spid = String(pid);
        var idx = favs.indexOf(spid);
        if (idx === -1) {
            favs.push(spid);
        } else {
            favs.splice(idx, 1);
        }
        saveFavorites(favs);
        return idx === -1;
    }

    window.t5deFavorites = {
        get: getFavorites,
        is: isFavorite,
        toggle: toggleFavorite
    };

    // UI integration will be handled by the patch
})();
