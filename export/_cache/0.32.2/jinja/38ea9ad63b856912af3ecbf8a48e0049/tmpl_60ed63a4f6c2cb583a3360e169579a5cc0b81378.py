from jinja2.runtime import LoopContext, Macro, Markup, Namespace, TemplateNotFound, TemplateReference, TemplateRuntimeError, Undefined, escape, identity, internalcode, markup_join, missing, str_join
name = 'components/autocomplete/item.jinja'

def root(context, missing=missing):
    resolve = context.resolve_or_missing
    undefined = environment.undefined
    concat = environment.concat
    cond_expr_undefined = Undefined
    if 0: yield None
    l_0_item_value = resolve('item_value')
    l_0_item_disabled = resolve('item_disabled')
    l_0_item_kind = resolve('item_kind')
    l_0_item_title = resolve('item_title')
    try:
        t_1 = environment.tests['defined']
    except KeyError:
        @internalcode
        def t_1(*unused):
            raise TemplateRuntimeError("No test named 'defined' found.")
    pass
    def macro():
        t_2 = []
        pass
        return concat(t_2)
    caller = Macro(environment, macro, None, (), False, False, False, context.eval_ctx.autoescape)
    yield context.call(environment.extensions['strictdoc.export.html.jinja.assert_extension.AssertExtension']._assert, t_1((undefined(name='item_value') if l_0_item_value is missing else l_0_item_value)), 'item_value is defined', caller=caller)
    yield '<li class="autocomplete_item" role="option"'
    if (t_1((undefined(name='item_disabled') if l_0_item_disabled is missing else l_0_item_disabled)) and (undefined(name='item_disabled') if l_0_item_disabled is missing else l_0_item_disabled)):
        pass
        yield ' aria-disabled="true"'
    yield ' data-autocompletable-value="'
    yield escape((undefined(name='item_value') if l_0_item_value is missing else l_0_item_value))
    yield '"'
    if t_1((undefined(name='item_kind') if l_0_item_kind is missing else l_0_item_kind)):
        pass
        yield ' data-autocompletable-kind="'
        yield escape((undefined(name='item_kind') if l_0_item_kind is missing else l_0_item_kind))
        yield '"'
    yield '>'
    if t_1((undefined(name='item_title') if l_0_item_title is missing else l_0_item_title)):
        pass
        yield '<span class="autocomplete_item_uid">'
        yield escape((undefined(name='item_value') if l_0_item_value is missing else l_0_item_value))
        yield '</span> '
        yield escape((undefined(name='item_title') if l_0_item_title is missing else l_0_item_title))
    else:
        pass
        yield escape((undefined(name='item_value') if l_0_item_value is missing else l_0_item_value))
    if t_1((undefined(name='item_kind') if l_0_item_kind is missing else l_0_item_kind)):
        pass
        yield ' <span class="autocomplete_item_kind">'
        yield escape((undefined(name='item_kind') if l_0_item_kind is missing else l_0_item_kind))
        yield '</span>'
    yield '</li>'

blocks = {}
debug_info = '19=21&21=28&22=32&23=34&25=40&26=43&28=48&30=49'