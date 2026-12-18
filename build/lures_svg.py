# Hand-drawn lure illustrations (viewBox 0 0 120 48) and retrieve paths (viewBox 0 0 320 130: surface y=24, bottom y=112).
# The angler stands on the right; the lure lands on the left and is worked back toward them.

HOOK = '<path d="M{x},{y} q0,9 -6,9 q-5,0 -5,-5" fill="none" stroke="#c9d1d4" stroke-width="1.6" stroke-linecap="round"/>'

def treble(x, y):
    return (f'<g stroke="#c9d1d4" stroke-width="1.5" fill="none" stroke-linecap="round">'
            f'<path d="M{x},{y} v7"/><path d="M{x},{y+7} q-6,0 -6,-5"/><path d="M{x},{y+7} q6,0 6,-5"/></g>')

DRAW = {
    "spinner": f'''
      <defs><linearGradient id="g-spin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff6d8"/><stop offset=".5" stop-color="#d9b25a"/><stop offset="1" stop-color="#8a6a28"/></linearGradient></defs>
      <path d="M8,24 H104" stroke="#9aa4a8" stroke-width="1.2"/>
      <ellipse cx="34" cy="18" rx="17" ry="9" fill="url(#g-spin)" transform="rotate(-18 34 18)"/>
      <rect x="52" y="20" width="26" height="8" rx="4" fill="#c58c2d"/>
      <circle cx="82" cy="24" r="4" fill="#d7352b"/>
      {treble(92, 24)}''',
    "minnow": '''
      <defs><linearGradient id="g-min" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2d6f8f"/><stop offset=".45" stop-color="#bfe3ee"/><stop offset="1" stop-color="#f5fbfd"/></linearGradient></defs>
      <path d="M14,24 Q20,12 52,12 Q90,12 100,24 Q90,34 52,34 Q20,34 14,24Z" fill="url(#g-min)"/>
      <path d="M100,24 l12,-8 v16z" fill="#2d6f8f"/>
      <path d="M14,22 l-10,4 l10,3z" fill="#d9e8ec" opacity=".85"/>
      <circle cx="24" cy="21" r="3.4" fill="#f2c230"/><circle cx="24" cy="21" r="1.6" fill="#111"/>
      <path d="M50,34 v6 q-4,2 -5,-2 M78,33 v6 q-4,2 -5,-2" stroke="#c9d1d4" stroke-width="1.4" fill="none"/>''',
    "softPlasticTexas": '''
      <path d="M10,24 l9,-5 v10z" fill="#6c7378"/>
      <path d="M19,24 C34,10 44,36 60,22 S86,12 96,26 S108,36 114,26" fill="none" stroke="#3f6e2c" stroke-width="9" stroke-linecap="round"/>
      <path d="M19,24 C34,10 44,36 60,22 S86,12 96,26" fill="none" stroke="#6fa24a" stroke-width="3" stroke-linecap="round" opacity=".7"/>''',
    "popper": f'''
      <defs><linearGradient id="g-pop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4e7c8"/><stop offset="1" stop-color="#e05a2b"/></linearGradient></defs>
      <path d="M16,14 Q60,10 92,20 L92,28 Q60,38 16,34 Z" fill="url(#g-pop)"/>
      <ellipse cx="16" cy="24" rx="5" ry="10" fill="#7a2a12"/>
      <circle cx="28" cy="20" r="3" fill="#111"/>
      <path d="M92,22 q14,-6 22,-2 q-8,4 -22,8z" fill="#f2f2f2" opacity=".85"/>
      {treble(54, 32)}''',
    "frog": '''
      <path d="M22,24 Q30,10 56,11 Q80,12 84,24 Q80,36 56,37 Q30,38 22,24Z" fill="#4c8b3a"/>
      <path d="M30,22 Q50,30 80,24 Q70,34 50,34 Q36,32 30,22Z" fill="#e9e4c4"/>
      <circle cx="30" cy="16" r="4" fill="#e9e4c4"/><circle cx="30" cy="16" r="2" fill="#111"/>
      <path d="M84,20 q16,-10 30,-6 M84,28 q16,10 30,6" stroke="#4c8b3a" stroke-width="4" fill="none" stroke-linecap="round"/>
      <path d="M26,24 q-6,-8 -2,-12 M26,24 q-6,8 -2,12" stroke="#c9d1d4" stroke-width="1.6" fill="none"/>''',
    "crankbait": f'''
      <defs><linearGradient id="g-crk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b5a1e"/><stop offset=".5" stop-color="#c7d43a"/><stop offset="1" stop-color="#f4a62a"/></linearGradient></defs>
      <path d="M8,20 l12,-4 v14z" fill="#e8eef0" opacity=".9"/>
      <path d="M20,24 Q24,8 54,8 Q86,9 98,24 Q86,40 54,40 Q24,40 20,24Z" fill="url(#g-crk)"/>
      <path d="M44,12 v26 M58,11 v28 M72,13 v24" stroke="#2c4416" stroke-width="2" opacity=".45"/>
      <circle cx="32" cy="20" r="4" fill="#f2c230"/><circle cx="32" cy="20" r="2" fill="#111"/>
      {treble(52, 40)}{treble(86, 34)}''',
    "glowSpoon": '''
      <defs><radialGradient id="g-glow" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#eaffc4"/><stop offset=".6" stop-color="#9ef06c"/><stop offset="1" stop-color="#3f8a2c"/></radialGradient>
      <filter id="f-glow" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="3"/></filter></defs>
      <path d="M18,24 Q40,6 78,14 Q98,20 98,24 Q98,28 78,34 Q40,42 18,24Z" fill="#9ef06c" filter="url(#f-glow)" opacity=".7"/>
      <path d="M18,24 Q40,6 78,14 Q98,20 98,24 Q98,28 78,34 Q40,42 18,24Z" fill="url(#g-glow)"/>
      <circle cx="16" cy="24" r="2.5" fill="none" stroke="#c9d1d4" stroke-width="1.4"/>
      <g stroke="#c9d1d4" stroke-width="1.5" fill="none"><path d="M100,24 h6"/><path d="M106,24 q6,0 6,-5"/><path d="M106,24 q6,0 6,5"/></g>''',
    "footballJig": '''
      <ellipse cx="22" cy="26" rx="10" ry="7" fill="#5a4a3a"/>
      <circle cx="19" cy="24" r="2" fill="#f2c230"/>
      <path d="M30,22 C50,8 60,40 84,18 M30,26 C52,18 60,46 86,30 M30,30 C50,34 62,48 84,40" stroke="#7a4a2a" stroke-width="3" fill="none" stroke-linecap="round"/>
      <path d="M78,24 C92,14 100,34 114,24" stroke="#3a5a2a" stroke-width="7" fill="none" stroke-linecap="round"/>
      <path d="M30,20 q4,-10 10,-8" stroke="#c9d1d4" stroke-width="1.6" fill="none"/>''',
    "dropShot": '''
      <path d="M60,2 V40" stroke="#9aa4a8" stroke-width="1.2"/>
      <path d="M60,14 q8,0 8,6 q0,6 -6,5" stroke="#c9d1d4" stroke-width="1.5" fill="none"/>
      <path d="M68,18 C80,12 92,22 104,16" stroke="#b46aa8" stroke-width="5" fill="none" stroke-linecap="round"/>
      <path d="M54,40 h12 l-2,7 h-8z" fill="#6c7378"/>''',
}

# Retrieve paths (SVG path data) and per-lure animation duration in seconds.
PATH = {
    "spinner": ("M24,24 C34,44 46,58 70,60 L296,60", 6),
    "minnow": ("M24,24 Q48,58 80,58 l14,-8 l12,10 l30,0 l14,-8 l12,10 l30,0 l14,-8 l12,10 L296,56", 8),
    "softPlasticTexas": ("M24,24 L44,108 q14,-34 28,0 q14,-34 28,0 q14,-34 28,0 q14,-34 28,0 q14,-34 28,0 q14,-34 28,0 q14,-34 28,0 L296,108", 9),
    "popper": ("M24,24 L60,24 L66,24 L110,24 L116,24 L160,24 L166,24 L210,24 L216,24 L296,24", 8),
    "frog": ("M24,24 q12,-10 24,0 q12,-10 24,0 q12,-10 24,0 q12,-10 24,0 q12,-10 24,0 q12,-10 24,0 q12,-10 24,0 q12,-10 24,0 q12,-10 24,0 q12,-10 24,0 L296,24", 8),
    "crankbait": ("M24,24 Q70,96 130,100 l12,-12 l8,10 Q220,96 296,40", 7),
    "glowSpoon": ("M24,24 L42,104 L70,62 Q84,74 98,104 L126,62 Q140,74 154,104 L182,62 Q196,74 210,104 L238,62 Q252,74 266,104 L296,70", 9),
    "footballJig": ("M24,24 L40,108 L90,108 q10,-20 20,0 L170,108 q10,-20 20,0 L250,108 q10,-20 20,0 L296,108", 10),
    "dropShot": ("M160,92 l0,-5 l0,5 l0,-5 l0,5", 2.4),
}
