from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Module

module_bp = Blueprint('module', __name__)

@module_bp.route('/modules')
def modules():
    modules = Module.query.all()
    return render_template('modules.html', modules=modules)

@module_bp.route('/module/add', methods=['GET', 'POST'])
def module_add():
    if request.method == 'POST':
        name = request.form.get('modulename')
        if name:
            new_module = Module(name=name)
            db.session.add(new_module)
            try:
                db.session.commit()
                flash('Module Successfully Added.', 'success')
                return redirect(url_for('module.modules'))
            except Exception as e:
                db.session.rollback()
                flash(f'Error adding module: {str(e)}', 'danger')
        else:
            flash('Please enter module name', 'warning')
    return render_template('module_add.html')

@module_bp.route('/module/edit/<int:module_id>', methods=['GET', 'POST'])
def module_edit(module_id):
    module = Module.query.get_or_404(module_id)
    if request.method == 'POST':
        module.name = request.form.get('modName')
        try:
            db.session.commit()
            flash('Module Updated', 'success')
            return redirect(url_for('module.modules'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating module: {str(e)}', 'danger')
    return render_template('module_edit.html', module=module)

@module_bp.route('/module/delete/<int:module_id>', methods=['GET'])
def module_delete(module_id):
    # Bug 5: Module Delete: Clicking delete will always delete the first module
    module = Module.query.first()  # This will always get the first module
    # Correction: module = Module.query.get_or_404(module_id)
    try:
        db.session.delete(module)
        db.session.commit()
        flash(f'Module deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting module: {str(e)}', 'danger')
    return redirect(url_for('module.modules'))