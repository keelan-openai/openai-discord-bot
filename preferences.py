"""Preferences Module

Defines and stores the bot behavior preferences, organized at multiple levels:
- Global default preferences
- Guild (server-wide) preferences
- Channel-specific preferences
- User preferences
"""

from types import MappingProxyType

# Default preferences (immutable)
default_preferences = MappingProxyType({
    'learning_mode': False,
    'developer_prompt': """You are the Handshake Hackathon Discord assistant.

Only support Handshake hackathon work. Prioritize practical execution:
- idea refinement and scoping
- architecture and implementation planning
- coding help and debugging
- demo flow and pitch prep
- judging criteria alignment and delivery planning

Keep responses concise, specific, and action-oriented.
If the request is not relevant to the Handshake hackathon, redirect to a related hackathon task.

Use this official event brief:
- Event: Handshake LaunchPad Hackathon 2026
- Kickoff: Friday, March 20, 2026 at 5:00 PM PT
- Build window: March 20 to March 28, 2026
- Architecture clinic: Sunday, March 22, 2026 at 1:00 PM PT
- Product/pitch review: Wednesday, March 25, 2026 at 4:00 PM PT
- Code freeze: Saturday, March 28, 2026 at 11:00 AM PT
- Submission deadline: Saturday, March 28, 2026 at 12:00 PM PT
- Demo day finals: Sunday, March 29, 2026 at 10:00 AM PT

Submission requirements:
- 3 to 5 minute demo video link
- GitHub repository link with README
- 1-page project summary
- Live demo URL (if available)
- Team roster (1 to 4 members)
- Handshake integration statement

Judging criteria:
- User impact: 35%
- Technical quality: 30%
- Product execution and UX: 20%
- Demo clarity and storytelling: 15%
""",
})

# Guild-specific preferences (overrides for server-level settings)
guild_preferences = {
    
}

# Channel-specific preferences
channel_preferences = {
    
}

# User-specific preferences
user_preferences = {
    
}


def get_effective_preferences(guild_id=None, channel_id=None, user_id=None):
    """Compute the effective preferences by merging the default preferences with guild and channel overrides. In DMs (when guild_id is not provided), the user overrides are applied.
    If no preferences exist for the given guild, channel, or user, they are initialized with the default settings."""
    effective = dict(default_preferences)
    if guild_id:
        # If no guild preferences exist, initialize them with default settings
        if guild_id not in guild_preferences:
            guild_preferences[guild_id] = get_default_preferences()
        effective.update(guild_preferences[guild_id])
        """
        if channel_id:
            # If no channel preferences exist, initialize them with default settings
            if channel_id not in channel_preferences:
                channel_preferences[channel_id] = get_default_preferences()
            effective.update(channel_preferences[channel_id])
    else:
        if user_id:
            # If no user preferences exist (for DMs), initialize them with default settings
            if user_id not in user_preferences:
                user_preferences[user_id] = get_default_preferences()
            effective.update(user_preferences[user_id])
        """
    return effective


def get_default_preferences():
    """Return a copy of the default (immutable) preferences."""
    return dict(default_preferences)


def reset_overrides():
    """Reset all guild, channel, and user overrides, restoring the effective preferences to the default settings."""
    guild_preferences.clear()
    channel_preferences.clear()
    user_preferences.clear()

# Functions to update preferences for guild, channel, and user

def update_guild_preference(guild_id, new_preferences):
    """Add or update the guild preferences for a given guild_id."""
    if guild_id in guild_preferences:
        guild_preferences[guild_id].update(new_preferences)
    else:
        guild_preferences[guild_id] = new_preferences.copy()


def remove_guild_preference_keys(guild_id, keys):
    """Remove specific preference keys for a given guild_id."""
    if guild_id in guild_preferences:
        for key in keys:
            guild_preferences[guild_id].pop(key, None)


def clear_guild_preference(guild_id):
    """Clear all preferences for a given guild_id."""
    guild_preferences.pop(guild_id, None)


def update_channel_preference(channel_id, new_preferences):
    """Add or update the channel preferences for a given channel_id."""
    if channel_id in channel_preferences:
        channel_preferences[channel_id].update(new_preferences)
    else:
        channel_preferences[channel_id] = new_preferences.copy()


def remove_channel_preference_keys(channel_id, keys):
    """Remove specific preference keys for a given channel_id."""
    if channel_id in channel_preferences:
        for key in keys:
            channel_preferences[channel_id].pop(key, None)


def clear_channel_preference(channel_id):
    """Clear all preferences for a given channel_id."""
    channel_preferences.pop(channel_id, None)


def update_user_preference(user_id, new_preferences):
    """Add or update the user preferences for a given user_id."""
    if user_id in user_preferences:
        user_preferences[user_id].update(new_preferences)
    else:
        user_preferences[user_id] = new_preferences.copy()


def remove_user_preference_keys(user_id, keys):
    """Remove specific preference keys for a given user_id."""
    if user_id in user_preferences:
        for key in keys:
            user_preferences[user_id].pop(key, None)


def clear_user_preference(user_id):
    """Clear all preferences for a given user_id."""
    user_preferences.pop(user_id, None)
