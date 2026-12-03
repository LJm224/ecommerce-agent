from server.contracts.tools import Search
from server.knowledge.models import chunks
from server.knowledge.service import search_knowledge


def test_source_filters_and_no_match(db):
    db.execute(chunks.insert().values(source='doc1', version=2, product='A', category='尺寸',
                                      keywords='尺寸', snippet='模拟样品长度为十厘米。'))
    assert search_knowledge(db, Search(query='尺寸', product='A')).hits[0].version == 2
    assert not search_knowledge(db, Search(query='尺寸', product='B')).hits
    assert not search_knowledge(db, Search(query='价格')).hits
