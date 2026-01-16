"""SQLAlchemy trick that makes it easy to implement timestamp columns.

Usage::

    from bag.sqlalchemy.created_changed import created_changed, CreatedChanged

    @created_changed
    class MyModel(BaseModel, CreatedChanged):
        ...
"""

from datetime import datetime

from sqlalchemy import DateTime, event
from sqlalchemy.orm import Mapped, mapped_column

class CreatedChanged:
    """Mixin class that adds ``created`` and ``changed`` columns.

    Must be used together with the ``@created_changed`` class decorator.
    """

    created: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    changed: Mapped[datetime] = mapped_column(DateTime, nullable=False)


def created_changed(cls):  # noqa
    """Decorate ``cls`` to update *created* and *changed* automatically.

    If you use SQLAlchemy inheritance, apply this decorator to subclasses.
    """

    def _set_created_and_changed(mapper, connection, instance):
        instance.created = instance.changed = datetime.utcnow()

    def _set_changed(mapper, connection, instance):
        instance.changed = datetime.utcnow()

    event.listen(cls, "before_insert", _set_created_and_changed)
    event.listen(cls, "before_update", _set_changed)
    return cls
