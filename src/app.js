
/* =========================================================
   FAITHFUL ROOTS
   From Dust to Glory

   Every name. Every generation. One story.

   File: src/app.js
   Version: 0.1.0

   Main application initialization and coordination.
   ========================================================= */

"use strict";


/* =========================================================
   1. APPLICATION CONFIGURATION
   ========================================================= */

const APP = Object.freeze({

    name: "Faithful Roots",

    subtitle: "From Dust to Glory",

    tagline: "Every name. Every generation. One story.",

    version: "0.1.0",

    status: "In development",

    canon: "66-book Protestant Bible",

    repository:
        "https://github.com/Bmboyden32/faithful-roots",

    website:
        "https://bmboyden32.github.io/faithful-roots/"

});


/* =========================================================
   2. APPLICATION STATE
   ========================================================= */

const state = {

    initialized: false,

    currentSection: "home",

    appearanceReady: false,

    activeTheme: null,

    textSize: "100"

};


/* =========================================================
   3. APPLICATION VERSION
   ========================================================= */

function updateApplicationVersion() {

    const versionElement =
        document.getElementById("application-version");

    if (versionElement) {

        versionElement.textContent = APP.version;

    }

    document.querySelectorAll(

        ".version-label, .footer-version"

    ).forEach(element => {

        element.textContent =

            "Version " +

            APP.version +

            " — " +

            APP.status;

    });

}


/* =========================================================
   4. ACCESSIBILITY INITIALIZATION
   ========================================================= */

function initializeAccessibility() {

    const mainContent =
        document.getElementById("main-content");

    /*
       Allow the main content to receive focus when
       users activate the keyboard skip link.
    */

    if (mainContent) {

        mainContent.setAttribute("tabindex", "-1");

    }

}


/* =========================================================
   5. CURRENT NAVIGATION SECTION
   ========================================================= */

function getCurrentSection() {

    const hash = window.location.hash.slice(1);

    if (

        !hash ||

        hash === "top" ||

        hash === "main-content"

    ) {

        return "home";

    }

    if (document.getElementById(hash)) {

        return hash;

    }

    return null;

}


/* =========================================================
   6. NAVIGATION INDICATORS
   ========================================================= */

function updateNavigation() {

    const section = getCurrentSection();

    state.currentSection = section;

    const navigationLinks =
        document.querySelectorAll(
            ".primary-navigation a"
        );

    navigationLinks.forEach(link => {

        const target =
            link.getAttribute("href");

        if (section && target === "#" + section) {

            link.setAttribute(
                "aria-current",
                "location"
            );

        } else {

            link.removeAttribute("aria-current");

        }

    });

}


/* =========================================================
   7. NAVIGATION INITIALIZATION
   ========================================================= */

function initializeNavigation() {

    updateNavigation();

    window.addEventListener(

        "hashchange",

        updateNavigation

    );

}


/* =========================================================
   8. APPEARANCE CHANGE HANDLING
   ========================================================= */

function handleAppearanceChanged(event) {

    if (!event.detail) {

        return;

    }

    state.activeTheme =
        event.detail.theme;

    state.textSize =
        event.detail.textSize;

}


/* =========================================================
   9. APPEARANCE ERROR HANDLING
   ========================================================= */

function showAppearanceError() {

    const status =
        document.getElementById(
            "appearance-status"
        );

    const controls =
        document.getElementById(
            "appearance-controls"
        );

    if (controls) {

        controls.disabled = true;

    }

    if (status) {

        status.textContent =

            "Appearance settings could not be initialized. " +

            "The rest of the website remains available. " +

            "Try refreshing the page.";

    }

    state.appearanceReady = false;

}


/* =========================================================
   10. THEME MANAGEMENT INITIALIZATION
   ========================================================= */

function initializeAppearance() {

    try {

        const themeManager =
            window.FaithfulRootsTheme;

        if (

            !themeManager ||

            typeof themeManager.initialize !== "function"

        ) {

            throw new Error(
                "Theme management module is unavailable."
            );

        }

        const initialized =
            themeManager.initialize();

        if (!initialized) {

            throw new Error(
                "Appearance controls could not be initialized."
            );

        }

        state.activeTheme =
            themeManager.getActiveTheme();

        state.textSize =
            themeManager.getPreferences().textSize;

        state.appearanceReady = true;

        return true;

    } catch (error) {

        console.error(

            "Faithful Roots: Appearance initialization failed.",

            error

        );

        showAppearanceError();

        return false;

    }

}


/* =========================================================
   11. APPLICATION INITIALIZATION
   ========================================================= */

function initializeApplication() {

    if (state.initialized) {

        return;

    }

    console.info(

        APP.name +

        " — Version " +

        APP.version

    );

    updateApplicationVersion();

    initializeAccessibility();

    initializeNavigation();

    document.addEventListener(

        "faithful-roots:appearance-changed",

        handleAppearanceChanged

    );

    initializeAppearance();

    state.initialized = true;

    console.info(

        "Faithful Roots: Initial application shell is ready."

    );

    if (!state.appearanceReady) {

        console.warn(

            "Faithful Roots: Running without active " +

            "appearance controls."

        );

    }

}


/* =========================================================
   12. PUBLIC APPLICATION INTERFACE

   Provides read-only application information for
   diagnostics and future application modules.
   ========================================================= */

window.FaithfulRoots = Object.freeze({

    getInfo: function () {

        return {
            ...APP
        };

    },

    getState: function () {

        return {
            ...state
        };

    }

});


/* =========================================================
   13. START APPLICATION

   Initialize only after the HTML document is ready.
   ========================================================= */

if (document.readyState === "loading") {

    document.addEventListener(

        "DOMContentLoaded",

        initializeApplication,

        { once: true }

    );

} else {

    initializeApplication();

}


/* =========================================================
   END OF FAITHFUL ROOTS APPLICATION INITIALIZATION
   ========================================================= */
