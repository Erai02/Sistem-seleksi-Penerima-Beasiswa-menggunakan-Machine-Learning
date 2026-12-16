"""Optional regression on the authorized local working copy; never run on import."""
import os

import pytest


@pytest.mark.skipif(os.environ.get('UJI_INDIVIDUAL_RISET') != '1',
                    reason='regresi data asli dijalankan terpisah dari suite sintetis')
@pytest.mark.parametrize('digits,weights,seed,split,ntrain,ntest,total_s', [
    ('0088', [1,1,9,9,4], 88, '70:30', 77,33, 5.614985989),
    ('0080', [1,1,9,1,1], 80, '70:30', 77,33, 6.076365553),
    ('0083', [1,1,9,4,4], 83, '80:20', 88,22, 5.839389536),
    ('0153', [1,2,6,4,4],153, '80:20', 88,22, 5.099123945),
])
def test_authorized_research_regression(digits,weights,seed,split,ntrain,ntest,total_s):
    from app import create_app
    from app.individual import cohort
    from app.store import db
    from ml.individual import experiment
    from scripts import desktop as d

    state = d.state_for(d.ROOT, create=False)

    assert d.check_research() and d.ready(state / 'research')
    source = d.database_path(state / 'research')
    # Use the active working copy and web cohort projection, but forbid writes
    # at SQLite open time. No account, archive or model is created by this test.
    site = create_app({'SCHEMA_RELATIONAL': True,
                       'SQLALCHEMY_DATABASE_URI': 'sqlite:///' + source.as_uri() + '?mode=ro&uri=true',
                       'SQLALCHEMY_ENGINE_OPTIONS': {'hide_parameters': True}})
    with site.app_context():
        try:
            columns, records = cohort()
        finally:
            db.session.remove(); db.engine.dispose()
    sheet, report = experiment(digits, columns, records)
    assert report['n_valid'] == 110 and report['n_excluded'] == 0
    assert [code for code, _ in sorted(records)[:3]] == ['A001', 'A003', 'A004']
    assert sheet['profile']['weights'] == weights and sheet['profile']['seed'] == seed
    assert report['split'] == split and (report['n_train'], report['n_test']) == (ntrain,ntest)
    assert sheet['sum_s'] == pytest.approx(total_s, rel=0, abs=0.51e-9)
    assert set(report['models']) == {'MLPClassifier','DecisionTreeClassifier'}
    for metrics in report['models'].values():
        assert sum(row['support'] for row in metrics['per_class'].values()) == ntest
    if digits == '0088':
        assert abs(report['threshold'] - 1.944069882) <= 0.51e-9
        for model, matrix, accuracy in [('MLPClassifier', [[14,2],[0,17]],93.94),
                                        ('DecisionTreeClassifier',[[15,1],[3,14]],87.88)]:
            assert report['models'][model]['confusion_matrix'] == matrix
            assert round(report['models'][model]['accuracy']*100,2) == accuracy
