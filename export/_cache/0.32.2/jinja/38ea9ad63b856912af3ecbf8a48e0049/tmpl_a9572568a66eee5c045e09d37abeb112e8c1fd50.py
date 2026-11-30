from jinja2.runtime import LoopContext, Macro, Markup, Namespace, TemplateNotFound, TemplateReference, TemplateRuntimeError, Undefined, escape, identity, internalcode, markup_join, missing, str_join
name = 'autocomplete/field/stream_autocomplete_field.jinja.html'

def root(context, missing=missing):
    resolve = context.resolve_or_missing
    undefined = environment.undefined
    concat = environment.concat
    cond_expr_undefined = Undefined
    if 0: yield None
    l_0_values = resolve('values')
    pass
    for (l_1_value, l_1_is_selected) in (undefined(name='values') if l_0_values is missing else l_0_values):
        _loop_vars = {}
        pass
        yield '\n'
        l_2_item_value = l_1_value
        l_2_item_disabled = l_1_is_selected
        pass
        template = environment.get_template('components/autocomplete/item.jinja', 'autocomplete/field/stream_autocomplete_field.jinja.html')
        gen = template.root_render_func(template.new_context(context.get_all(), True, {'item_disabled': l_2_item_disabled, 'item_value': l_2_item_value, 'is_selected': l_1_is_selected, 'value': l_1_value}))
        try:
            for event in gen:
                yield event
        finally: gen.close()
        l_2_item_value = l_2_item_disabled = missing
    l_1_value = l_1_is_selected = missing

blocks = {}
debug_info = '1=12&2=19'