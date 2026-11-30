from jinja2.runtime import LoopContext, Macro, Markup, Namespace, TemplateNotFound, TemplateReference, TemplateRuntimeError, Undefined, escape, identity, internalcode, markup_join, missing, str_join
name = 'features/project_configuration/path.jinja'

def root(context, missing=missing):
    resolve = context.resolve_or_missing
    undefined = environment.undefined
    concat = environment.concat
    cond_expr_undefined = Undefined
    if 0: yield None
    l_0_testid = resolve('testid')
    l_0_external_path = resolve('external_path')
    l_0_internal_path = resolve('internal_path')
    pass
    yield '<code class="dashboard-path" data-js-path-reveal data-testid="'
    yield escape((undefined(name='testid') if l_0_testid is missing else l_0_testid))
    yield '">'
    if (undefined(name='external_path') if l_0_external_path is missing else l_0_external_path):
        pass
        yield '<span class="dashboard-path-external" data-js-path-reveal-control data-testid="'
        yield escape((undefined(name='testid') if l_0_testid is missing else l_0_testid))
        yield '-external" aria-expanded="false" role="button" tabindex="0" title="Click to reveal">…</span><span class="dashboard-path-external-full">'
        yield escape((undefined(name='external_path') if l_0_external_path is missing else l_0_external_path))
        yield '</span>'
    yield '<span class="dashboard-path-internal">'
    yield escape((undefined(name='internal_path') if l_0_internal_path is missing else l_0_internal_path))
    yield '</span>\n</code>'

blocks = {}
debug_info = '1=15&2=17&3=20&5=25'