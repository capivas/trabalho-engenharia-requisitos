from jinja2.runtime import LoopContext, Macro, Markup, Namespace, TemplateNotFound, TemplateReference, TemplateRuntimeError, Undefined, escape, identity, internalcode, markup_join, missing, str_join
name = 'autocomplete/uid/stream_autocomplete_uid.jinja.html'

def root(context, missing=missing):
    resolve = context.resolve_or_missing
    undefined = environment.undefined
    concat = environment.concat
    cond_expr_undefined = Undefined
    if 0: yield None
    l_0_nodes = resolve('nodes')
    pass
    for l_1_node in (undefined(name='nodes') if l_0_nodes is missing else l_0_nodes):
        _loop_vars = {}
        pass
        yield '\n'
        l_2_item_value = environment.getattr(l_1_node, 'reserved_uid')
        l_2_item_title = (environment.getattr(l_1_node, 'reserved_title') or '')
        pass
        template = environment.get_template('components/autocomplete/item.jinja', 'autocomplete/uid/stream_autocomplete_uid.jinja.html')
        gen = template.root_render_func(template.new_context(context.get_all(), True, {'item_title': l_2_item_title, 'item_value': l_2_item_value, 'node': l_1_node}))
        try:
            for event in gen:
                yield event
        finally: gen.close()
        l_2_item_value = l_2_item_title = missing
    l_1_node = missing

blocks = {}
debug_info = '1=12&2=19'