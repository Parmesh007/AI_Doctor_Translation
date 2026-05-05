{
  "product": {
    "name": "AI Doctor Translator – Patient Understanding Engine",
    "design_personality": {
      "keywords": [
        "warm village-clinic calm",
        "trustworthy not corporate",
        "high-legibility",
        "gentle craft (paper + ink)",
        "mobile-first",
        "60-second judge wow via transformation"
      ],
      "north_star": "Make the ‘before → after’ transformation feel like a relief moment: messy prescription becomes clear, spoken, and safe.",
      "anti_patterns": [
        "cold hospital blues everywhere",
        "sterile corporate gradients",
        "tiny text / cramped cards",
        "glass/transparent surfaces",
        "purple-heavy AI aesthetic"
      ]
    }
  },
  "visual_identity": {
    "style_fusion": {
      "layout_principle": "Bento grid + split-screen storytelling (Before/After) + sticky action rail on mobile",
      "material": "Solid surfaces with subtle paper grain; soft shadows; rounded corners; ‘stamp’ badges for risk",
      "accent_language": "Indian warmth via saffron/clay accents used sparingly; primary trust via muted teal",
      "illustration_direction": "Simple flat + soft shading (inclusive skin tones), minimal detail, friendly clinic cues (stethoscope, pill strip, calendar)"
    },
    "texture": {
      "usage": "Use a very subtle noise overlay on page backgrounds only (not on cards) to avoid flatness.",
      "tailwind_hint": "Add a pseudo-element overlay with opacity 0.04–0.06; keep it static (no animated noise)."
    }
  },
  "design_tokens": {
    "css_custom_properties": {
      "notes": "Main agent should replace the default shadcn tokens in /app/frontend/src/index.css :root and .dark with these HSL values. Keep solid surfaces (no transparency).",
      "light": {
        "--background": "36 33% 97%",
        "--foreground": "210 18% 12%",

        "--card": "0 0% 100%",
        "--card-foreground": "210 18% 12%",

        "--popover": "0 0% 100%",
        "--popover-foreground": "210 18% 12%",

        "--primary": "174 45% 28%",
        "--primary-foreground": "0 0% 98%",

        "--secondary": "36 25% 92%",
        "--secondary-foreground": "210 18% 14%",

        "--muted": "36 18% 93%",
        "--muted-foreground": "210 10% 38%",

        "--accent": "28 78% 55%",
        "--accent-foreground": "210 18% 12%",

        "--destructive": "0 74% 52%",
        "--destructive-foreground": "0 0% 98%",

        "--border": "30 18% 86%",
        "--input": "30 18% 86%",
        "--ring": "174 45% 28%",

        "--radius": "0.9rem",

        "--chart-1": "174 45% 28%",
        "--chart-2": "28 78% 55%",
        "--chart-3": "210 18% 20%",
        "--chart-4": "43 74% 66%",
        "--chart-5": "12 76% 61%"
      },
      "dark": {
        "--background": "210 18% 10%",
        "--foreground": "36 33% 96%",

        "--card": "210 18% 12%",
        "--card-foreground": "36 33% 96%",

        "--popover": "210 18% 12%",
        "--popover-foreground": "36 33% 96%",

        "--primary": "174 45% 45%",
        "--primary-foreground": "210 18% 10%",

        "--secondary": "210 14% 18%",
        "--secondary-foreground": "36 33% 96%",

        "--muted": "210 14% 18%",
        "--muted-foreground": "36 10% 72%",

        "--accent": "28 78% 58%",
        "--accent-foreground": "210 18% 10%",

        "--destructive": "0 62% 42%",
        "--destructive-foreground": "0 0% 98%",

        "--border": "210 12% 22%",
        "--input": "210 12% 22%",
        "--ring": "174 45% 45%",

        "--radius": "0.9rem",

        "--chart-1": "174 45% 45%",
        "--chart-2": "28 78% 58%",
        "--chart-3": "36 33% 90%",
        "--chart-4": "43 74% 66%",
        "--chart-5": "12 76% 61%"
      }
    },
    "semantic_colors_hex": {
      "notes": "Use these for non-token UI (charts, custom badges). Ensure contrast; prefer dark text on light surfaces.",
      "brand": {
        "teal_ink": "#1F5E5A",
        "teal": "#2F7D78",
        "saffron": "#E6A23A",
        "clay": "#C86B4A",
        "paper": "#FBF7F0",
        "ink": "#1B2426"
      },
      "risk": {
        "danger": "#C2413A",
        "danger_bg": "#FCE8E6",
        "caution": "#B7791F",
        "caution_bg": "#FFF4D6",
        "info": "#1E5AA8",
        "info_bg": "#E8F1FF",
        "success": "#1F7A4D",
        "success_bg": "#E7F7EE"
      }
    },
    "shadows": {
      "card": "shadow-[0_10px_30px_-18px_rgba(27,36,38,0.35)]",
      "floating": "shadow-[0_18px_50px_-28px_rgba(27,36,38,0.55)]",
      "focus_ring": "focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background"
    },
    "spacing": {
      "principle": "Use 2–3x more spacing than default. Prefer 16/20/24/32px steps.",
      "container": "px-4 sm:px-6 lg:px-8",
      "section": "py-10 sm:py-14",
      "card_padding": "p-4 sm:p-5",
      "tap_target": "min-h-[44px] min-w-[44px]"
    }
  },
  "typography": {
    "font_pairing": {
      "display": {
        "name": "Space Grotesk",
        "google_fonts": "https://fonts.google.com/specimen/Space+Grotesk",
        "usage": "H1/H2, key numbers, transformation labels (Before/After)"
      },
      "body": {
        "name": "Figtree",
        "google_fonts": "https://fonts.google.com/specimen/Figtree",
        "usage": "Body, UI labels, medicine instructions"
      },
      "script_fallbacks": {
        "notes": "Load Noto Sans families for Indian scripts; apply via lang attribute or per-language class on root.",
        "families": {
          "devanagari_hi_mr": "Noto Sans Devanagari",
          "tamil": "Noto Sans Tamil",
          "telugu": "Noto Sans Telugu",
          "bengali": "Noto Sans Bengali",
          "kannada": "Noto Sans Kannada",
          "gujarati": "Noto Sans Gujarati",
          "malayalam": "Noto Sans Malayalam",
          "punjabi": "Noto Sans Gurmukhi"
        },
        "css_stack": "font-family: var(--font-body), system-ui, -apple-system, Segoe UI, Roboto, Noto Sans, sans-serif;"
      }
    },
    "scale_tailwind": {
      "h1": "text-4xl sm:text-5xl lg:text-6xl font-semibold tracking-tight",
      "h2": "text-base md:text-lg text-muted-foreground",
      "section_title": "text-xl sm:text-2xl font-semibold tracking-tight",
      "card_title": "text-lg font-semibold",
      "body": "text-sm sm:text-base leading-relaxed",
      "small": "text-xs sm:text-sm text-muted-foreground"
    },
    "readability_rules": [
      "Default body line-height >= 1.55",
      "Avoid all-caps for Indian scripts; use sentence case",
      "Prefer 16px+ on mobile for instructions",
      "Numbers/dosage should be semibold and slightly larger"
    ]
  },
  "layout": {
    "grid": {
      "landing": "max-w-6xl mx-auto",
      "analyze_page": {
        "desktop": "lg:grid lg:grid-cols-12 lg:gap-6",
        "left_rail": "lg:col-span-4",
        "main": "lg:col-span-8",
        "mobile": "single column; sticky bottom voice bar when results exist"
      },
      "medicine_cards": "grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-4"
    },
    "before_after_story": {
      "principle": "Always show ‘Before’ as messy (paper, low contrast, slight skew) and ‘After’ as crisp cards.",
      "desktop_pattern": "Split view with resizable handle (shadcn resizable) OR side-by-side cards.",
      "mobile_pattern": "Segmented tabs: Before | After (shadcn tabs) with a persistent ‘After’ summary strip."
    }
  },
  "components": {
    "component_path": {
      "shadcn_primary": [
        "/app/frontend/src/components/ui/button.jsx",
        "/app/frontend/src/components/ui/card.jsx",
        "/app/frontend/src/components/ui/badge.jsx",
        "/app/frontend/src/components/ui/tabs.jsx",
        "/app/frontend/src/components/ui/textarea.jsx",
        "/app/frontend/src/components/ui/input.jsx",
        "/app/frontend/src/components/ui/slider.jsx",
        "/app/frontend/src/components/ui/progress.jsx",
        "/app/frontend/src/components/ui/skeleton.jsx",
        "/app/frontend/src/components/ui/separator.jsx",
        "/app/frontend/src/components/ui/scroll-area.jsx",
        "/app/frontend/src/components/ui/tooltip.jsx",
        "/app/frontend/src/components/ui/dialog.jsx",
        "/app/frontend/src/components/ui/sheet.jsx",
        "/app/frontend/src/components/ui/drawer.jsx",
        "/app/frontend/src/components/ui/resizable.jsx",
        "/app/frontend/src/components/ui/command.jsx",
        "/app/frontend/src/components/ui/sonner.jsx"
      ],
      "flowbite_optional": [
        "Flowbite file upload dropzone patterns (recreate with Tailwind + shadcn Card)"
      ],
      "21st_dev_optional": [
        "Use as inspiration for bento layouts and split panes; implement with Tailwind + shadcn primitives"
      ]
    },
    "patterns": {
      "language_picker": {
        "goal": "Native-script chips that are big, readable, and feel like ‘labels’ not tiny pills.",
        "build": "Use shadcn ToggleGroup (type=single) OR a custom chip list using Button variant=secondary.",
        "tailwind": {
          "wrap": "flex flex-wrap gap-2",
          "chip": "h-11 px-4 rounded-full text-sm sm:text-base border bg-card hover:bg-secondary data-[state=on]:bg-primary data-[state=on]:text-primary-foreground",
          "script": "[font-variant-ligatures:normal]"
        },
        "data_testids": {
          "container": "language-picker",
          "chip": "language-chip-<lang-code>"
        }
      },
      "upload_or_paste": {
        "build": "Tabs: ‘Photo’ and ‘Paste text’. Photo tab uses a Card-based dropzone with camera capture support.",
        "dropzone": {
          "surface": "Card with dashed border; icon + helper text; show thumbnail preview.",
          "tailwind": "rounded-2xl border-2 border-dashed border-border bg-card p-5 hover:bg-secondary/60",
          "states": {
            "drag_over": "ring-2 ring-ring",
            "error": "border-destructive ring-2 ring-destructive"
          }
        },
        "data_testids": {
          "tabs": "rx-input-tabs",
          "photo_tab": "rx-input-tab-photo",
          "text_tab": "rx-input-tab-text",
          "file_input": "rx-photo-file-input",
          "textarea": "rx-text-textarea"
        }
      },
      "analyze_cta": {
        "button": {
          "style": "Large, friendly, high-contrast; subtle press animation; no gradients.",
          "tailwind": "h-12 sm:h-14 px-5 sm:px-6 rounded-2xl text-base sm:text-lg font-semibold bg-primary text-primary-foreground hover:bg-primary/90 active:scale-[0.98]",
          "icon": "Use lucide-react (e.g., Sparkles, ScanText, Volume2)"
        },
        "data_testids": {
          "analyze": "analyze-button"
        }
      },
      "processing_state": {
        "goal": "Delightful ‘AI is cleaning’ animation without heavy GPU.",
        "build": "Use Progress + Skeleton + animated ‘ink-to-type’ shimmer bar.",
        "motion": {
          "pattern": "Show 3 steps: ‘Reading’, ‘Understanding’, ‘Translating’. Each step lights up.",
          "tailwind": "animate-pulse for skeleton; use Framer Motion for step highlight if added"
        },
        "data_testids": {
          "panel": "processing-panel",
          "progress": "processing-progress"
        }
      },
      "before_after_split": {
        "desktop": {
          "build": "ResizablePanelGroup horizontal: left ‘Before’ (image/raw text), right ‘After’ (cards).",
          "before_surface": "Paper look: slightly warm background, subtle border, tiny rotation.",
          "tailwind_before": "rounded-2xl border bg-[hsl(var(--secondary))] p-4 shadow-sm",
          "tailwind_after": "rounded-2xl border bg-card p-4"
        },
        "mobile": {
          "build": "Tabs with strong labels and a mini ‘After summary’ sticky chip row."
        },
        "labels": {
          "before": "Before (Doctor’s note)",
          "after": "After (Patient-friendly)"
        },
        "data_testids": {
          "container": "before-after",
          "before": "before-panel",
          "after": "after-panel"
        }
      },
      "medicine_card": {
        "build": "shadcn Card with a strong header row: medicine name + dosage + timing chips.",
        "hierarchy": [
          "Top row: Name (semibold) + dosage (badge)",
          "Second row: Purpose (1 line)",
          "Then: When/How, Duration, If skipped, Food note"
        ],
        "tailwind": {
          "card": "rounded-2xl border bg-card p-4 sm:p-5",
          "title_row": "flex items-start justify-between gap-3",
          "name": "text-lg font-semibold leading-snug",
          "dosage_badge": "rounded-full px-3 py-1 text-xs sm:text-sm bg-secondary text-secondary-foreground",
          "section_label": "text-xs uppercase tracking-wide text-muted-foreground",
          "section_text": "text-sm sm:text-base leading-relaxed",
          "divider": "my-3 h-px bg-border"
        },
        "micro_interactions": [
          "Hover (desktop): slight lift (translate-y-[-2px]) + shadow increase",
          "Tap (mobile): active scale 0.99",
          "‘Currently speaking’ state: left border accent + subtle background tint"
        ],
        "data_testids": {
          "card": "medicine-card-<index>",
          "name": "medicine-name-<index>",
          "purpose": "medicine-purpose-<index>",
          "timing": "medicine-timing-<index>"
        }
      },
      "risk_panel": {
        "build": "Card with severity sections + chips; always visible near top of results.",
        "severity_chip": {
          "danger": "bg-[#FCE8E6] text-[#7A1F1A] border border-[#F6B8B3]",
          "caution": "bg-[#FFF4D6] text-[#6B4A12] border border-[#F2D08A]",
          "info": "bg-[#E8F1FF] text-[#163E73] border border-[#B9D3FF]"
        },
        "tailwind": {
          "panel": "rounded-2xl border bg-card p-4 sm:p-5",
          "row": "flex flex-wrap gap-2",
          "chip": "inline-flex items-center gap-2 rounded-full px-3 py-1 text-xs sm:text-sm"
        },
        "data_testids": {
          "panel": "risk-panel",
          "chip": "risk-chip-<severity>-<index>"
        }
      },
      "voice_player": {
        "goal": "Big ‘Play in <Language>’ button + simple controls; highlight currently spoken medicine.",
        "build": "Card with primary Play/Pause, Restart, Speed slider (shadcn Slider), and a small queue list.",
        "tailwind": {
          "panel": "rounded-2xl border bg-card p-4 sm:p-5",
          "play": "h-12 sm:h-14 w-full rounded-2xl text-base sm:text-lg font-semibold",
          "controls": "mt-3 grid grid-cols-2 gap-3",
          "control_btn": "h-11 rounded-xl",
          "speed": "mt-4"
        },
        "speed_steps": [0.75, 1.0, 1.25],
        "speaking_highlight": "Add data-state='speaking' on the active medicine card; style with bg-secondary and border-primary.",
        "data_testids": {
          "panel": "voice-player",
          "play": "voice-play-button",
          "pause": "voice-pause-button",
          "restart": "voice-restart-button",
          "speed": "voice-speed-slider"
        }
      },
      "chat_panel": {
        "build": "Card with preset question chips (horizontal scroll) + input row.",
        "tailwind": {
          "panel": "rounded-2xl border bg-card p-4 sm:p-5",
          "chips": "flex gap-2 overflow-x-auto pb-2",
          "chip": "shrink-0 h-10 rounded-full px-4 bg-secondary text-secondary-foreground hover:bg-secondary/70",
          "messages": "mt-3 space-y-3",
          "bubble_user": "ml-auto max-w-[85%] rounded-2xl bg-primary text-primary-foreground px-4 py-3",
          "bubble_ai": "mr-auto max-w-[85%] rounded-2xl bg-secondary text-secondary-foreground px-4 py-3",
          "input_row": "mt-4 flex gap-2",
          "input": "h-11 rounded-xl",
          "send": "h-11 rounded-xl px-4"
        },
        "data_testids": {
          "panel": "chat-panel",
          "preset": "chat-preset-question-<index>",
          "input": "chat-input",
          "send": "chat-send-button",
          "message": "chat-message-<index>"
        }
      },
      "sample_gallery": {
        "goal": "One-tap judge demo. Show 6 sample prescriptions with dramatic before/after thumbnails.",
        "build": "Carousel (shadcn carousel) on mobile; grid on desktop.",
        "tailwind": {
          "card": "rounded-2xl border bg-card p-3",
          "thumb": "aspect-[4/3] rounded-xl bg-secondary"
        },
        "data_testids": {
          "gallery": "sample-gallery",
          "item": "sample-gallery-item-<index>"
        }
      }
    }
  },
  "motion": {
    "principles": [
      "Motion communicates progress + reassurance (never frantic)",
      "Prefer 150–220ms for hover, 220–320ms for panel transitions",
      "Use easing: cubic-bezier(0.2, 0.8, 0.2, 1)"
    ],
    "micro_interactions": {
      "buttons": "hover:brightness-[0.98] active:scale-[0.98] transition-colors duration-200",
      "cards": "hover:-translate-y-0.5 hover:shadow-[0_16px_40px_-26px_rgba(27,36,38,0.55)] transition-[box-shadow,transform] duration-200",
      "chips": "transition-colors duration-200",
      "split_view": "Resizable handle shows subtle glow on hover; add tooltip ‘Drag to compare’"
    },
    "loading": {
      "pattern": "Replace spinners with skeleton + stepper + progress bar.",
      "empty_state": "Use a friendly illustration + 1-line instruction + sample CTA"
    },
    "optional_library": {
      "name": "framer-motion",
      "why": "Entrance animations for Before/After reveal and stepper highlight.",
      "install": "npm i framer-motion",
      "usage_hint_js": "import { motion } from 'framer-motion'; use motion.div with initial/animate for opacity+y."
    }
  },
  "accessibility": {
    "requirements": [
      "WCAG AA contrast for all text",
      "Min tap target 44px",
      "Keyboard navigable: visible focus ring on all interactive elements",
      "Do not rely on color alone for risk: include icon + label (Danger/Caution/Info)",
      "Support prefers-reduced-motion: disable entrance animations and reduce pulses"
    ],
    "aria": {
      "voice": "Announce speaking state via aria-live polite (e.g., ‘Speaking: Paracetamol instructions’)",
      "upload": "File input must have label; dropzone should be a button role with keyboard activation"
    }
  },
  "imagery": {
    "image_urls": [
      {
        "category": "landing_hero_photo_optional",
        "description": "Respectful clinic team photo (fallback if illustration not available). Use with warm overlay and crop to faces/upper body.",
        "url": "https://images.pexels.com/photos/8460371/pexels-photo-8460371.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940"
      },
      {
        "category": "landing_trust_strip_photo_optional",
        "description": "Clinic team photo variant (Ahmedabad). Use small, not as hero.",
        "url": "https://images.pexels.com/photos/36035002/pexels-photo-36035002.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940"
      },
      {
        "category": "medicine_context_image_optional",
        "description": "Pill blister pack close-up for subtle background in sample gallery cards (use very low opacity).",
        "url": "https://images.unsplash.com/photo-1593672827643-a49f0af32d88?crop=entropy&cs=srgb&fm=jpg&ixid=M3w4NjY2NzN8MHwxfHNlYXJjaHwxfHxoYW5kcyUyMGhvbGRpbmclMjBtZWRpY2luZSUyMGJsaXN0ZXIlMjBwYWNrfGVufDB8fHxncmVlbnwxNzc3OTgwNDY1fDA&ixlib=rb-4.1.0&q=85"
      }
    ],
    "illustration_sources": {
      "preferred": [
        "Commission simple SVG illustration set (doctor + patient + prescription + speaker)",
        "LottieFiles: search ‘healthcare’, ‘doctor’, ‘medicine reminder’ (ensure license)"
      ],
      "lottie_fallback": {
        "library": "lottie-react",
        "install": "npm i lottie-react",
        "usage_hint_js": "import Lottie from 'lottie-react'; <Lottie animationData={...} loop />"
      }
    }
  },
  "page_blueprints": {
    "landing": {
      "sections": [
        {
          "name": "Hero: Live Prescription Transformer",
          "layout": "Two-column on desktop; stacked on mobile. Left: headline + subhead + CTA. Right: mini before/after demo card.",
          "cta": "Try a sample prescription",
          "tailwind": "bg-background"
        },
        {
          "name": "3-step How it works",
          "layout": "3 cards with icons: Upload → Choose language → Listen & understand",
          "tailwind": "grid grid-cols-1 sm:grid-cols-3 gap-4"
        },
        {
          "name": "Trust strip",
          "layout": "Badges: ‘Works on phone’, ‘10 Indian languages’, ‘Voice enabled’, ‘Risk checks’"
        },
        {
          "name": "Sample Rx gallery",
          "layout": "Carousel on mobile; grid on desktop; one-tap loads Analyze with prefilled sample"
        }
      ]
    },
    "analyze": {
      "hero": "This is the main wow page. Keep input + language + analyze above the fold on mobile.",
      "sections": [
        "Input panel (tabs)",
        "Language picker chips",
        "Analyze CTA + processing state",
        "Before/After split",
        "Risk panel (top of results)",
        "Medicine cards grid",
        "Voice player (sticky bottom on mobile when speaking)",
        "Chat panel"
      ]
    }
  },
  "implementation_notes_js": {
    "data_testid_rule": "Every button/input/chip/tab/interactive element must include data-testid in kebab-case.",
    "web_speech_api": {
      "notes": "Use SpeechSynthesisUtterance; provide speed via utterance.rate; highlight current medicine by index.",
      "ui": "Disable Play if no content; show toast on unsupported browsers (sonner)."
    },
    "performance": [
      "Prefer CSS-only effects; avoid heavy blur",
      "Use <img loading='lazy'> for gallery",
      "Keep Lottie optional and lightweight"
    ]
  },
  "instructions_to_main_agent": [
    "Replace default CRA App.css centering styles; do not use .App { text-align:center }. Remove/ignore App-header demo styles.",
    "Update /app/frontend/src/index.css tokens to the provided HSL values for warm clinic aesthetic.",
    "Add Google Fonts imports for Space Grotesk + Figtree + Noto Sans script families; apply per-language font via lang attribute or a language class on <html>/<body>.",
    "Build Analyze page around a strong Before/After split using shadcn Resizable (desktop) and Tabs (mobile).",
    "Implement risk chips with both color + icon + label; never color-only.",
    "Ensure all interactive and key informational elements include data-testid attributes (kebab-case).",
    "Use solid surfaces (bg-card/bg-background). No transparent cards; assume user may be on dark system theme.",
    "Use sonner for toasts; show helpful errors for unreadable images or missing language selection.",
    "Keep gradients minimal and only as a subtle hero background accent (<=20% viewport). Prefer solid paper background elsewhere."
  ]
}

<General UI UX Design Guidelines>  
    - You must **not** apply universal transition. Eg: `transition: all`. This results in breaking transforms. Always add transitions for specific interactive elements like button, input excluding transforms
    - You must **not** center align the app container, ie do not add `.App { text-align: center; }` in the css file. This disrupts the human natural reading flow of text
   - NEVER: use AI assistant Emoji characters like`🤖🧠💭💡🔮🎯📚🎭🎬🎪🎉🎊🎁🎀🎂🍰🎈🎨🎰💰💵💳🏦💎🪙💸🤑📊📈📉💹🔢🏆🥇 etc for icons. Always use **FontAwesome cdn** or **lucid-react** library already installed in the package.json

 **GRADIENT RESTRICTION RULE**
NEVER use dark/saturated gradient combos (e.g., purple/pink) on any UI element.  Prohibited gradients: blue-500 to purple 600, purple 500 to pink-500, green-500 to blue-500, red to pink etc
NEVER use dark gradients for logo, testimonial, footer etc
NEVER let gradients cover more than 20% of the viewport.
NEVER apply gradients to text-heavy content or reading areas.
NEVER use gradients on small UI elements (<100px width).
NEVER stack multiple gradient layers in the same viewport.

**ENFORCEMENT RULE:**
    • Id gradient area exceeds 20% of viewport OR affects readability, **THEN** use solid colors

**How and where to use:**
   • Section backgrounds (not content backgrounds)
   • Hero section header content. Eg: dark to light to dark color
   • Decorative overlays and accent elements only
   • Hero section with 2-3 mild color
   • Gradients creation can be done for any angle say horizontal, vertical or diagonal

- For AI chat, voice application, **do not use purple color. Use color like light green, ocean blue, peach orange etc**

</Font Guidelines>

- Every interaction needs micro-animations - hover states, transitions, parallax effects, and entrance animations. Static = dead. 
   
- Use 2-3x more spacing than feels comfortable. Cramped designs look cheap.

- Subtle grain textures, noise overlays, custom cursors, selection states, and loading animations: separates good from extraordinary.
   
- Before generating UI, infer the visual style from the problem statement (palette, contrast, mood, motion) and immediately instantiate it by setting global design tokens (primary, secondary/accent, background, foreground, ring, state colors), rather than relying on any library defaults. Don't make the background dark as a default step, always understand problem first and define colors accordingly
    Eg: - if it implies playful/energetic, choose a colorful scheme
           - if it implies monochrome/minimal, choose a black–white/neutral scheme

**Component Reuse:**
	- Prioritize using pre-existing components from src/components/ui when applicable
	- Create new components that match the style and conventions of existing components when needed
	- Examine existing components to understand the project's component patterns before creating new ones

**IMPORTANT**: Do not use HTML based component like dropdown, calendar, toast etc. You **MUST** always use `/app/frontend/src/components/ui/ ` only as a primary components as these are modern and stylish component

**Best Practices:**
	- Use Shadcn/UI as the primary component library for consistency and accessibility
	- Import path: ./components/[component-name]

**Export Conventions:**
	- Components MUST use named exports (export const ComponentName = ...)
	- Pages MUST use default exports (export default function PageName() {...})

**Toasts:**
  - Use `sonner` for toasts"
  - Sonner component are located in `/app/src/components/ui/sonner.tsx`

Use 2–4 color gradients, subtle textures/noise overlays, or CSS-based noise to avoid flat visuals.
</General UI UX Design Guidelines>
