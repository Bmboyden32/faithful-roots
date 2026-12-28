
/* =========================================================
   FAITHFUL ROOTS
   From Dust to Glory

   Every name. Every generation. One story.

   File: src/theme.js
   Version: 0.1.0

   Centralized appearance and theme management.
   ========================================================= */

(function () {

    "use strict";


    /* =====================================================
       1. THEME DEFINITIONS
       ===================================================== */

    const THEMES = Object.freeze({

        "ancient-scripture": {
            name: "Ancient Scripture",
            mode: "light"
        },

        "garden-of-eden": {
            name: "Garden of Eden",
            mode: "light"
        },

        "jerusalem": {
            name: "Jerusalem",
            mode: "light"
        },

        "kingdom-of-judah": {
            name: "Kingdom of Judah",
            mode: "dark"
        },

        "dead-sea-scrolls": {
            name: "Dead Sea Scrolls",
            mode: "light"
        },

        "olive-and-cedar": {
            name: "Olive & Cedar",
            mode: "dark"
        },

        "dust-to-glory": {
            name: "Dust to Glory",
            mode: "dark"
        },

        "tabernacle": {
            name: "The Tabernacle",
            mode: "dark"
        },

        "high-contrast": {
            name: "High Contrast",
            mode: "accessibility"
        }

    });


    /* =====================================================
       2. DEFAULT APPEARANCE SETTINGS

       Light and dark defaults remain provisional.
       ===================================================== */

    const DEFAULT_LIGHT_THEME = "ancient-scripture";

    const DEFAULT_DARK_THEME = "dust-to-glory";

    const DEFAULT_PREFERENCES = Object.freeze({

        theme: "system",

        textSize: "100"

    });

    const VALID_TEXT_SIZES = Object.freeze([

        "90",
        "100",
        "112.5",
        "125",
        "150"

    ]);

    const STORAGE_KEY = "faithful-roots:appearance";

    const root = document.documentElement;


    /* =====================================================
       3. DEVICE APPEARANCE DETECTION
       ===================================================== */

    const deviceAppearance =
        typeof window.matchMedia === "function"
            ? window.matchMedia(
                "(prefers-color-scheme: dark)"
            )
            : null;

    function devicePrefersDark() {

        return Boolean(
            deviceAppearance &&
            deviceAppearance.matches
        );

    }


    /* =====================================================
       4. PREFERENCE VALIDATION
       ===================================================== */

    function isValidTheme(theme) {

        return (

            typeof theme === "string" &&

            (
                theme === "system" ||

                Object.prototype.hasOwnProperty.call(
                    THEMES,
                    theme
                )
            )

        );

    }

    function isValidTextSize(textSize) {

        return VALID_TEXT_SIZES.includes(
            String(textSize)
        );

    }

    function validatePreferences(preferences) {

        const input =
            preferences &&
            typeof preferences === "object"
                ? preferences
                : {};

        return {

            theme: isValidTheme(input.theme)
                ? input.theme
                : DEFAULT_PREFERENCES.theme,

            textSize: isValidTextSize(input.textSize)
                ? String(input.textSize)
                : DEFAULT_PREFERENCES.textSize

        };

    }


    /* =====================================================
       5. LOAD SAVED PREFERENCES
       ===================================================== */

    function loadPreferences() {

        try {

            const saved =
                window.localStorage.getItem(
                    STORAGE_KEY
                );

            if (!saved) {

                return {
                    ...DEFAULT_PREFERENCES
                };

            }

            return validatePreferences(
                JSON.parse(saved)
            );

        } catch (error) {

            console.warn(
                "Faithful Roots: Appearance preferences " +
                "could not be loaded.",
                error
            );

            return {
                ...DEFAULT_PREFERENCES
            };

        }

    }


    /* =====================================================
       6. SAVE APPEARANCE PREFERENCES
       ===================================================== */

    function savePreferences(preferences) {

        try {

            window.localStorage.setItem(

                STORAGE_KEY,

                JSON.stringify(
                    validatePreferences(preferences)
                )

            );

            return true;

        } catch (error) {

            console.warn(
                "Faithful Roots: Appearance preferences " +
                "could not be saved.",
                error
            );

            return false;

        }

    }


    /* =====================================================
       7. RESOLVE ACTIVE THEME
       ===================================================== */

    function resolveTheme(preference) {

        if (preference === "system") {

            return devicePrefersDark()

                ? DEFAULT_DARK_THEME

                : DEFAULT_LIGHT_THEME;

        }

        if (isValidTheme(preference)) {

            return preference;

        }

        return DEFAULT_LIGHT_THEME;

    }

    function getThemeName(theme) {

        const resolvedTheme =
            resolveTheme(theme);

        return THEMES[resolvedTheme].name;

    }


    /* =====================================================
       8. INTERNAL APPEARANCE STATE
       ===================================================== */

    let activePreferences =
        loadPreferences();

    let initialized = false;

    let controls = null;


    /* =====================================================
       9. APPLY THEME TO DOCUMENT
       ===================================================== */

    function applyDocumentAppearance() {

        root.dataset.theme =
            resolveTheme(
                activePreferences.theme
            );

        root.dataset.textSize =
            activePreferences.textSize;

    }


    /* =====================================================
       10. EARLY THEME INITIALIZATION

       This runs before the main stylesheets are loaded
       to minimize flashing of the default appearance.
       ===================================================== */

    applyDocumentAppearance();


    /* =====================================================
       11. UPDATE BROWSER THEME COLOUR
       ===================================================== */

    function updateBrowserThemeColour() {

        const themeColour = document.querySelector(
            'meta[name="theme-color"]'
        );

        if (!themeColour) {

            return;

        }

        const background = window

            .getComputedStyle(root)

            .getPropertyValue(
                "--color-background"
            )

            .trim();

        if (background) {

            themeColour.setAttribute(

                "content",

                background

            );

        }

    }


    /* =====================================================
       12. APPEARANCE CHANGE EVENTS

       Other application modules can listen for this
       event when they need to update graph styling,
       timelines or additional interface components.
       ===================================================== */

    function notifyAppearanceChanged() {

        document.dispatchEvent(

            new CustomEvent(

                "faithful-roots:appearance-changed",

                {

                    detail: {

                        preference:
                            activePreferences.theme,

                        theme:
                            resolveTheme(
                                activePreferences.theme
                            ),

                        textSize:
                            activePreferences.textSize

                    }

                }

            )

        );

    }


    /* =====================================================
       13. STATUS MESSAGES
       ===================================================== */

    function setStatus(message) {

        if (!controls || !controls.status) {

            return;

        }

        controls.status.textContent = message;

    }

    function getActiveAppearanceDescription() {

        const name = getThemeName(
            activePreferences.theme
        );

        const textSize =
            activePreferences.textSize;

        const deviceDescription =

            activePreferences.theme === "system"

                ? " (following device appearance)"

                : "";

        return (

            name +

            deviceDescription +

            " — Text size: " +

            textSize +

            "%."

        );

    }


    /* =====================================================
       14. THEME PREVIEW
       ===================================================== */

    function updatePreview() {

        if (!controls) {

            return;

        }

        const selectedTheme =
            controls.themeSelect.value;

        const resolvedTheme =
            resolveTheme(selectedTheme);

        controls.preview.dataset.theme =
            resolvedTheme;

        controls.preview.setAttribute(

            "aria-label",

            "Theme preview: " +

            THEMES[resolvedTheme].name

        );

    }


    /* =====================================================
       15. SYNCHRONIZE APPEARANCE CONTROLS
       ===================================================== */

    function synchronizeControls() {

        if (!controls) {

            return;

        }

        controls.themeSelect.value =
            activePreferences.theme;

        controls.textSizeSelect.value =
            activePreferences.textSize;

        updatePreview();

    }


    /* =====================================================
       16. READ SELECTED APPEARANCE
       ===================================================== */

    function readSelectedPreferences() {

        if (!controls) {

            return {
                ...activePreferences
            };

        }

        return validatePreferences({

            theme:
                controls.themeSelect.value,

            textSize:
                controls.textSizeSelect.value

        });

    }


    /* =====================================================
       17. APPLY APPEARANCE PREFERENCES
       ===================================================== */

    function applyPreferences(preferences) {

        activePreferences =
            validatePreferences(preferences);

        applyDocumentAppearance();

        updateBrowserThemeColour();

        const saved =
            savePreferences(activePreferences);

        synchronizeControls();

        notifyAppearanceChanged();

        return saved;

    }


    /* =====================================================
       18. HANDLE APPLY BUTTON
       ===================================================== */

    function handleApply(event) {

        event.preventDefault();

        const selectedPreferences =
            readSelectedPreferences();

        const saved =
            applyPreferences(
                selectedPreferences
            );

        if (saved) {

            setStatus(

                "Appearance saved. " +

                getActiveAppearanceDescription()

            );

        } else {

            setStatus(

                "Appearance applied for this session, " +

                "but browser storage is unavailable. " +

                getActiveAppearanceDescription()

            );

        }

    }


    /* =====================================================
       19. HANDLE CANCEL BUTTON
       ===================================================== */

    function handleCancel() {

        synchronizeControls();

        setStatus(

            "Unapplied changes cancelled. " +

            getActiveAppearanceDescription()

        );

    }


    /* =====================================================
       20. RESTORE DEFAULT APPEARANCE
       ===================================================== */

    function handleReset() {

        const saved =
            applyPreferences(
                DEFAULT_PREFERENCES
            );

        if (saved) {

            setStatus(

                "Default appearance restored and saved. " +

                getActiveAppearanceDescription()

            );

        } else {

            setStatus(

                "Default appearance restored for this " +

                "session, but browser storage is unavailable."

            );

        }

    }


    /* =====================================================
       21. HANDLE THEME PREVIEW CHANGES
       ===================================================== */

    function handleThemeSelection() {

        updatePreview();

        const name = getThemeName(
            controls.themeSelect.value
        );

        setStatus(

            "Previewing " +

            name +

            ". Select Apply Appearance to save your changes."

        );

    }


    /* =====================================================
       22. HANDLE TEXT SIZE CHANGES
       ===================================================== */

    function handleTextSizeSelection() {

        setStatus(

            "Text size selected: " +

            controls.textSizeSelect.value +

            "%. Select Apply Appearance to apply and save."

        );

    }


    /* =====================================================
       23. RESPOND TO DEVICE APPEARANCE CHANGES

       Explicitly selected themes, including High
       Contrast, must not be overridden by changes
       to the device appearance.
       ===================================================== */

    function handleDeviceAppearanceChange() {

        if (activePreferences.theme === "system") {

            applyDocumentAppearance();

            updateBrowserThemeColour();

            notifyAppearanceChanged();

            const hasPendingChanges = controls && (

                controls.themeSelect.value !==
                    activePreferences.theme ||

                controls.textSizeSelect.value !==
                    activePreferences.textSize

            );

            if (!hasPendingChanges) {

                setStatus(

                    "Device appearance updated. " +

                    getActiveAppearanceDescription()

                );

            }

        }

        if (

            controls &&

            controls.themeSelect.value === "system"

        ) {

            updatePreview();

        }

    }


    /* =====================================================
       24. INITIALIZE APPEARANCE CONTROLS
       ===================================================== */

    function initialize() {

        if (initialized) {

            return true;

        }

        controls = {

            form: document.getElementById(
                "appearance-form"
            ),

            fieldset: document.getElementById(
                "appearance-controls"
            ),

            themeSelect: document.getElementById(
                "theme-select"
            ),

            textSizeSelect: document.getElementById(
                "text-size-select"
            ),

            preview: document.getElementById(
                "theme-preview"
            ),

            cancelButton: document.getElementById(
                "cancel-appearance"
            ),

            resetButton: document.getElementById(
                "reset-appearance"
            ),

            status: document.getElementById(
                "appearance-status"
            )

        };


        /* Verify required interface elements. */

        const requiredControls =
            Object.values(controls);

        if (requiredControls.some(
            element => !element
        )) {

            console.warn(

                "Faithful Roots: One or more appearance " +

                "controls could not be located."

            );

            controls = null;

            return false;

        }


        /* Connect appearance controls. */

        controls.form.addEventListener(

            "submit",

            handleApply

        );

        controls.themeSelect.addEventListener(

            "change",

            handleThemeSelection

        );

        controls.textSizeSelect.addEventListener(

            "change",

            handleTextSizeSelection

        );

        controls.cancelButton.addEventListener(

            "click",

            handleCancel

        );

        controls.resetButton.addEventListener(

            "click",

            handleReset

        );


        /* Monitor device appearance changes. */

        if (deviceAppearance) {

            if (

                typeof deviceAppearance.addEventListener

                    === "function"

            ) {

                deviceAppearance.addEventListener(

                    "change",

                    handleDeviceAppearanceChange

                );

            } else if (

                typeof deviceAppearance.addListener

                    === "function"

            ) {

                deviceAppearance.addListener(

                    handleDeviceAppearanceChange

                );

            }

        }


        /* Restore the active appearance. */

        applyDocumentAppearance();

        synchronizeControls();

        updateBrowserThemeColour();


        /* Enable the appearance controls. */

        controls.fieldset.disabled = false;

        initialized = true;

        setStatus(

            "Current appearance: " +

            getActiveAppearanceDescription()

        );

        notifyAppearanceChanged();

        return true;

    }


    /* =====================================================
       25. PUBLIC THEME MANAGEMENT INTERFACE

       The application initialization module will call
       initialize() after the HTML document is ready.
       ===================================================== */

    window.FaithfulRootsTheme = Object.freeze({

        initialize,

        getPreferences: function () {

            return {
                ...activePreferences
            };

        },

        getActiveTheme: function () {

            return resolveTheme(
                activePreferences.theme
            );

        },

        getActiveThemeName: function () {

            return getThemeName(
                activePreferences.theme
            );

        },

        getAvailableThemes: function () {

            return Object.entries(THEMES).map(

                ([id, theme]) => ({

                    id,

                    name: theme.name,

                    mode: theme.mode

                })

            );

        }

    });

})();


/* =========================================================
   END OF FAITHFUL ROOTS THEME MANAGEMENT
   ========================================================= */
