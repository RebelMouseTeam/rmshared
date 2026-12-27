from pytest import fixture

from rmshared.content.taxonomy import posts
from rmshared.content.taxonomy import users
from rmshared.content.taxonomy import sections

from rmshared.content.taxonomy.sql.descriptors import scopes
from rmshared.content.taxonomy.sql.descriptors import options
from rmshared.content.taxonomy.sql.descriptors.beans import Descriptor
from rmshared.content.taxonomy.sql.descriptors.registry import Registry


class TestRegistry:
    POST_ID_DESCRIPTOR = Descriptor(
        scope=scopes.Entity(posts.guids.Post),
        subject=posts.fields.Id(),
        aliases=('id',),
        options=frozenset({options.Id(), options.SingleValue()}),
    )
    POST_STATUS_DESCRIPTOR = Descriptor(
        scope=scopes.Entity(posts.guids.Post),
        subject=posts.fields.Status(),
        aliases=('status',),
        options=frozenset({options.SingleValue()}),
    )
    USER_ID_DESCRIPTOR = Descriptor(
        scope=scopes.Entity(users.guids.UserProfile),
        subject=users.fields.Id(),
        aliases=('id',),
        options=frozenset({options.Id(), options.SingleValue()}),
    )

    @fixture
    def registry(self) -> Registry:
        return Registry(descriptors=(self.POST_ID_DESCRIPTOR, self.USER_ID_DESCRIPTOR, self.POST_STATUS_DESCRIPTOR))

    def test_it_should_find_all_in_scope(self, registry: Registry):
        descriptors = registry.find_all_in_scope(scope=scopes.Entity(posts.guids.Post))
        assert descriptors == (self.POST_ID_DESCRIPTOR, self.POST_STATUS_DESCRIPTOR)

    def test_it_should_find_all_in_scope_without_descriptors(self, registry: Registry):
        descriptors = registry.find_all_in_scope(scope=scopes.Entity(sections.guids.Section))
        assert descriptors == ()
