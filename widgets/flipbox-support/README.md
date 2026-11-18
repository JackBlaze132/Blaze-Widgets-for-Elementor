# Blaze Flipbox Support

This module powers the `blaze-flipbox` **Elementor layout template** (`templates/blaze-flipbox.json`).

## Why a helper widget?

Elementor has no public nested-elements API for third-party widgets, so a normal widget cannot contain dragged-in widgets. The flipbox is therefore built from native Elementor **Containers** and imported through Elementor's Template Library. Those containers cannot declare CSS/JS dependencies, so this tiny helper widget is included inside the template to:

- enqueue `blaze-widgets-flipbox` CSS and JS only when the flipbox is on the page;
- render the accessible flip button (`aria-pressed`, visible on hover/focus and always on touch).

The helper is hidden from the Elementor panel. If you delete it from a flipbox, the flip styling and button stop loading — re-import the template or add it back from a saved copy.

## Template structure

```text
root .blaze-flipbox                 perspective + min-height
└── .blaze-flipbox__flipper         rotating element
    ├── .blaze-flipbox__face--front empty drop zone
    └── .blaze-flipbox__face--back  empty drop zone
└── blaze-flipbox-support widget    flip button + asset dependencies
```

Drag any Elementor element into either face: Heading, Text Editor, Image, Icons, Buttons, inner Containers, and so on.

## Flip behaviour

- **Desktop:** hovering the card flips it (`.blaze-flipbox--hover`).
- **All devices:** the round button flips it and locks the state so hover cannot undo it.
- **Keyboard:** the button is focusable; Enter/Space flip, Escape resets.
- **Reduced motion:** transitions are disabled under `prefers-reduced-motion`.

Faces use `overflow: hidden`, so effects that extend outside a face (for example outside-position carousel arrows) may be clipped — prefer inside positioning.
