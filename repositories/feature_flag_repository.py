from models.feature_flag import FeatureFlag
from extensions import db


class FeatureFlagRepository:
    @staticmethod
    def get_flag(key):
        return FeatureFlag.query.filter_by(key=key).first()

    @staticmethod
    def is_enabled(key):
        f = FeatureFlagRepository.get_flag(key)
        return f.enabled if f else False

    @staticmethod
    def set_flag(key, enabled, description=None):
        f = FeatureFlagRepository.get_flag(key)
        if not f:
            f = FeatureFlag(key=key, enabled=enabled, description=description)
            db.session.add(f)
        else:
            f.enabled = enabled
            if description is not None:
                f.description = description
        db.session.commit()
        return f
