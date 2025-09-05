from repositories.feature_flag_repository import FeatureFlagRepository


def is_feature_enabled(key: str) -> bool:
    """Return True if feature flag 'key' is enabled."""
    try:
        return FeatureFlagRepository.is_enabled(key)
    except Exception:
        # safe default: disabled to prevent bleeding
        return False
