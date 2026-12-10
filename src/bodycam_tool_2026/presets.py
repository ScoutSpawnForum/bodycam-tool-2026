"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'ESP': 'Bodycam entry called ESP.',
    'Aimbot': 'Preset Aimbot on the Bodycam page.',
    'No Recoil 3wc': 'Bodycam entry called No Recoil 3wc.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# znun-ce07
