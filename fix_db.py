from app import db, app, List

app.app_context().push()

if not List.query.filter_by(name='Personal').first():
    db.session.add(List(name='Personal'))
    db.session.commit()
    print('Personal list added')
    
lists = List.query.all()
print(f'Lists in DB: {[l.name for l in lists]}')
