from jinja2.runtime import LoopContext, Macro, Markup, Namespace, TemplateNotFound, TemplateReference, TemplateRuntimeError, Undefined, escape, identity, internalcode, markup_join, missing, str_join
name = 'components/field_widgets/icons.jinja'

def root(context, missing=missing):
    resolve = context.resolve_or_missing
    undefined = environment.undefined
    concat = environment.concat
    cond_expr_undefined = Undefined
    if 0: yield None
    pass
    yield '<template id="template-field-widgets-icons">\n  <span js-field_widgets-icon="edit">'
    template = environment.get_template('icons/ico16_edit.svg', 'components/field_widgets/icons.jinja')
    gen = template.root_render_func(template.new_context(context.get_all(), True, {}))
    try:
        for event in gen:
            yield event
    finally: gen.close()
    yield '</span>\n  <span js-field_widgets-icon="format">'
    template = environment.get_template('icons/ico16_wrench.svg', 'components/field_widgets/icons.jinja')
    gen = template.root_render_func(template.new_context(context.get_all(), True, {}))
    try:
        for event in gen:
            yield event
    finally: gen.close()
    yield '</span>\n  <span js-field_widgets-icon="table">'
    template = environment.get_template('icons/ico16_table.svg', 'components/field_widgets/icons.jinja')
    gen = template.root_render_func(template.new_context(context.get_all(), True, {}))
    try:
        for event in gen:
            yield event
    finally: gen.close()
    yield '</span>\n  <span js-field_widgets-icon="link">'
    template = environment.get_template('icons/ico16_link.svg', 'components/field_widgets/icons.jinja')
    gen = template.root_render_func(template.new_context(context.get_all(), True, {}))
    try:
        for event in gen:
            yield event
    finally: gen.close()
    yield '</span>\n  <span js-field_widgets-icon="anchor">'
    template = environment.get_template('icons/ico16_anchor.svg', 'components/field_widgets/icons.jinja')
    gen = template.root_render_func(template.new_context(context.get_all(), True, {}))
    try:
        for event in gen:
            yield event
    finally: gen.close()
    yield '</span>\n</template>'

blocks = {}
debug_info = '5=12&6=19&7=26&8=33&9=40'