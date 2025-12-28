tools = [{
    'type': 'function',
    'function': {
        'name': 'indian_scout_bobber_info',
        'description': 'Fetches and returns detailed information about the 2026 Indian Scout Bobber motorcycle from the official Indian Motorcycle media site.'
    }
},
{
    'type': 'function',
    'function': {
        'name': 'indian_sport_scout_rt_info',
        'description': 'Fetches and returns detailed information about the 2026 Indian Sport Scout RT motorcycle from the official Indian Motorcycle media site.'
    }
},
{
    'type': 'function',
    'function': {
        'name': 'indian_super_scout_info',
        'description': 'Fetches and returns detailed information about the 2026 Indian Super Scout motorcycle from the official Indian Motorcycle media site.'
    }
},
{
    'type': 'function',
    'function': {
        'name': 'motorcycle_prices',
        'description': 'Fetches and returns detailed information about motorcycle prices in the user\'s area.',
        'parameters': {
            'type': 'object',
            'properties': {
                'motorcycle': {
                    'type': 'string',
                    'description': 'The make and model of the motorcycle to retrieve price information for.',
                }
            },
            'required': ['motorcycle']
        }
    }
}]