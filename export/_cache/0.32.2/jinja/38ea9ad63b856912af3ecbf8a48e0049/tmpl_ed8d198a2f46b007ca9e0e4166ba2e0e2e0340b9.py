from jinja2.runtime import LoopContext, Macro, Markup, Namespace, TemplateNotFound, TemplateReference, TemplateRuntimeError, Undefined, escape, identity, internalcode, markup_join, missing, str_join
name = 'autocomplete/link/stream_autocomplete_link.jinja.html'

def root(context, missing=missing):
    resolve = context.resolve_or_missing
    undefined = environment.undefined
    concat = environment.concat
    cond_expr_undefined = Undefined
    if 0: yield None
    l_0_targets = resolve('targets')
    pass
    for (l_1_uid, l_1_title, l_1_kind) in (undefined(name='targets') if l_0_targets is missing else l_0_targets):
        _loop_vars = {}
        pass
        yield '\n'
        l_2_item_value = l_1_uid
        l_2_item_title = l_1_title
        l_2_item_kind = l_1_kind
        pass
        template = environment.get_template('components/autocomplete/item.jinja', 'autocomplete/link/stream_autocomplete_link.jinja.html')
        gen = template.root_render_func(template.new_context(context.get_all(), True, {'item_kind': l_2_item_kind, 'item_title': l_2_item_title, 'item_value': l_2_item_value, 'kind': l_1_kind, 'title': l_1_title, 'uid': l_1_uid}))
        try:
            for event in gen:
                yield event
        finally: gen.close()
        l_2_item_value = l_2_item_title = l_2_item_kind = missing
    l_1_uid = l_1_title = l_1_kind = missing

blocks = {}
debug_info = '1=12&2=20'