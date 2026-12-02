from src.analysis import load_data

def test_experiment_assignment():
    d=load_data()
    assert len(d)==3200 and d.visitor_id.is_unique
    assert d.variant.value_counts().to_dict()=={'Control':1600,'Treatment':1600}
    assert d.loc[d.converted==0,'revenue_eur'].eq(0).all()
