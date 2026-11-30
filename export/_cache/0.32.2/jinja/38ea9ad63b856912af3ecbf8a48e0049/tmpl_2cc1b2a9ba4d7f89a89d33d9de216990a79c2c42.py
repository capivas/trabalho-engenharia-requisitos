from jinja2.runtime import LoopContext, Macro, Markup, Namespace, TemplateNotFound, TemplateReference, TemplateRuntimeError, Undefined, escape, identity, internalcode, markup_join, missing, str_join
name = 'components/table_editor/icons.jinja'

def root(context, missing=missing):
    resolve = context.resolve_or_missing
    undefined = environment.undefined
    concat = environment.concat
    cond_expr_undefined = Undefined
    if 0: yield None
    pass
    yield '<template id="template-table-editor-icons">\n  <span js-table_editor-icon="insert-above">'
    template = environment.get_template('icons/ico16_arrow_up.svg', 'components/table_editor/icons.jinja')
    gen = template.root_render_func(template.new_context(context.get_all(), True, {}))
    try:
        for event in gen:
            yield event
    finally: gen.close()
    yield '</span>\n  <span js-table_editor-icon="insert-below">'
    template = environment.get_template('icons/ico16_arrow_down.svg', 'components/table_editor/icons.jinja')
    gen = template.root_render_func(template.new_context(context.get_all(), True, {}))
    try:
        for event in gen:
            yield event
    finally: gen.close()
    yield '</span>\n  <span js-table_editor-icon="insert-left">'
    template = environment.get_template('icons/ico16_arrow_left.svg', 'components/table_editor/icons.jinja')
    gen = template.root_render_func(template.new_context(context.get_all(), True, {}))
    try:
        for event in gen:
            yield event
    finally: gen.close()
    yield '</span>\n  <span js-table_editor-icon="insert-right">'
    template = environment.get_template('icons/ico16_arrow_right.svg', 'components/table_editor/icons.jinja')
    gen = template.root_render_func(template.new_context(context.get_all(), True, {}))
    try:
        for event in gen:
            yield event
    finally: gen.close()
    yield '</span>\n  <span js-table_editor-icon="delete">'
    template = environment.get_template('icons/ico16_delete.svg', 'components/table_editor/icons.jinja')
    gen = template.root_render_func(template.new_context(context.get_all(), True, {}))
    try:
        for event in gen:
            yield event
    finally: gen.close()
    yield '</span>\n</template>'

blocks = {}
debug_info = '3=12&4=19&5=26&6=33&7=40'