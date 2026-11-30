from jinja2.runtime import LoopContext, Macro, Markup, Namespace, TemplateNotFound, TemplateReference, TemplateRuntimeError, Undefined, escape, identity, internalcode, markup_join, missing, str_join
name = 'features/project_configuration/main.jinja'

def root(context, missing=missing):
    resolve = context.resolve_or_missing
    undefined = environment.undefined
    concat = environment.concat
    cond_expr_undefined = Undefined
    if 0: yield None
    l_0_view_object = resolve('view_object')
    l_0_exclude_doc_paths_configured = l_0_exclude_doc_paths_gitignore = l_0_exclude_source_paths_configured = l_0_exclude_source_paths_gitignore = missing
    try:
        t_1 = environment.filters['length']
    except KeyError:
        @internalcode
        def t_1(*unused):
            raise TemplateRuntimeError("No filter named 'length' found.")
    try:
        t_2 = environment.filters['list']
    except KeyError:
        @internalcode
        def t_2(*unused):
            raise TemplateRuntimeError("No filter named 'list' found.")
    try:
        t_3 = environment.filters['reject']
    except KeyError:
        @internalcode
        def t_3(*unused):
            raise TemplateRuntimeError("No filter named 'reject' found.")
    try:
        t_4 = environment.filters['select']
    except KeyError:
        @internalcode
        def t_4(*unused):
            raise TemplateRuntimeError("No filter named 'select' found.")
    try:
        t_5 = environment.tests['none']
    except KeyError:
        @internalcode
        def t_5(*unused):
            raise TemplateRuntimeError("No test named 'none' found.")
    pass
    yield '<div class="main" data-testid="project-configuration-page">\n  <div class="dashboard">\n    <div class="dashboard-main">\n      <div class="dashboard-block">\n        \n          <div class="sdoc-table_key_value imbedded">\n\n          <div class="sdoc-table_key_value-subgrid" data-testid="project-configuration-main-values">\n            '
    for l_1_key_value_pair in [{'Key': 'Configuration file', 'Value': context.call(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'render_path'), context.call(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'active_configuration_path')), 'project-configuration-config-file-path')}, {'Key': 'Project title', 'Value': environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'project_title')}, {'Key': 'Server host', 'Value': environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'server_host')}, {'Key': 'Server port', 'Value': environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'server_port')}]:
        _loop_vars = {}
        pass
        yield '\n              '
        template = environment.get_template('components/table_key_value/index.jinja', 'features/project_configuration/main.jinja')
        gen = template.root_render_func(template.new_context(context.get_all(), True, {'key_value_pair': l_1_key_value_pair, 'exclude_doc_paths_configured': l_0_exclude_doc_paths_configured, 'exclude_doc_paths_gitignore': l_0_exclude_doc_paths_gitignore, 'exclude_source_paths_configured': l_0_exclude_source_paths_configured, 'exclude_source_paths_gitignore': l_0_exclude_source_paths_gitignore}))
        try:
            for event in gen:
                yield event
        finally: gen.close()
        yield '\n            '
    l_1_key_value_pair = missing
    yield '\n          </div>\n\n          <div class="sdoc-table_key_value-subgrid" data-testid="project-configuration-features-values">\n            '
    for l_1_key_value_pair in [{'Section': 'Features'}, {'Key': 'Project features', 'Value': context.call(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_features_display'))}]:
        _loop_vars = {}
        pass
        yield '\n              '
        template = environment.get_template('components/table_key_value/index.jinja', 'features/project_configuration/main.jinja')
        gen = template.root_render_func(template.new_context(context.get_all(), True, {'key_value_pair': l_1_key_value_pair, 'exclude_doc_paths_configured': l_0_exclude_doc_paths_configured, 'exclude_doc_paths_gitignore': l_0_exclude_doc_paths_gitignore, 'exclude_source_paths_configured': l_0_exclude_source_paths_configured, 'exclude_source_paths_gitignore': l_0_exclude_source_paths_gitignore}))
        try:
            for event in gen:
                yield event
        finally: gen.close()
        yield '\n            '
    l_1_key_value_pair = missing
    yield '\n          </div>\n\n          <div class="sdoc-table_key_value-subgrid" data-testid="project-configuration-additional-values">\n            '
    for l_1_key_value_pair in [{'Section': 'Configuration'}, {'Key': 'Lazy document loading threshold', 'Value': environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'lazy_document_loading_threshold')}, {'Append': markup_join((context.call(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'default_lazy_document_loading_threshold')), ' by default.', ))}, {'Key': 'Output directory', 'Value': context.call(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'render_path'), environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'output_dir'), 'project-configuration-output-dir-path')}, {'Key': 'Grammar aliases', 'Value': environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'grammars')}, {'Key': 'Custom CSS path', 'Value': (context.call(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'render_path'), environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'custom_css_path'), 'project-configuration-custom-css-path') if environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'custom_css_path') else 'None')}, {'Key': 'Favicon path', 'Value': (context.call(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'render_path'), environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'favicon_path'), 'project-configuration-favicon-path') if environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'favicon_path') else 'None')}]:
        _loop_vars = {}
        pass
        yield '\n              '
        template = environment.get_template('components/table_key_value/index.jinja', 'features/project_configuration/main.jinja')
        gen = template.root_render_func(template.new_context(context.get_all(), True, {'key_value_pair': l_1_key_value_pair, 'exclude_doc_paths_configured': l_0_exclude_doc_paths_configured, 'exclude_doc_paths_gitignore': l_0_exclude_doc_paths_gitignore, 'exclude_source_paths_configured': l_0_exclude_source_paths_configured, 'exclude_source_paths_gitignore': l_0_exclude_source_paths_gitignore}))
        try:
            for event in gen:
                yield event
        finally: gen.close()
        yield '\n            '
    l_1_key_value_pair = missing
    yield '\n          </div>\n\n        </div>\n\n      </div>\n    </div>\n\n    <div class="dashboard-aside" data-testid="project-tree-configuration">\n      <div class="dashboard-block">\n        \n\n        '
    if t_1(environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'input_paths')):
        pass
        yield '\n          <b>Input paths:</b>\n          '
        for l_1_path_ in environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'input_paths'):
            _loop_vars = {}
            pass
            yield '\n            '
            yield escape(context.call(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'render_path'), l_1_path_, 'project-configuration-input-path', _loop_vars=_loop_vars))
            yield '<br/>\n          '
        l_1_path_ = missing
        yield '\n        '
    yield '\n\n        '
    l_0_exclude_doc_paths_configured = t_2(context.eval_ctx, t_3(context, environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'exclude_doc_paths'), 'in', environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'exclude_paths_from_gitignore')))
    context.vars['exclude_doc_paths_configured'] = l_0_exclude_doc_paths_configured
    context.exported_vars.add('exclude_doc_paths_configured')
    yield '\n        '
    l_0_exclude_doc_paths_gitignore = t_2(context.eval_ctx, t_4(context, environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'exclude_doc_paths'), 'in', environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'exclude_paths_from_gitignore')))
    context.vars['exclude_doc_paths_gitignore'] = l_0_exclude_doc_paths_gitignore
    context.exported_vars.add('exclude_doc_paths_gitignore')
    yield '\n        '
    if (t_1(environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'include_doc_paths')) or t_1((undefined(name='exclude_doc_paths_configured') if l_0_exclude_doc_paths_configured is missing else l_0_exclude_doc_paths_configured))):
        pass
        yield '\n          <p>Document paths:</p>\n          <ul>\n            '
        for l_1_path_ in environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'include_doc_paths'):
            _loop_vars = {}
            pass
            yield '\n              <li style="list-style-type: \'✔️    \'">'
            yield escape(l_1_path_)
            yield '</li>\n            '
        l_1_path_ = missing
        yield '\n            '
        for l_1_path_ in (undefined(name='exclude_doc_paths_configured') if l_0_exclude_doc_paths_configured is missing else l_0_exclude_doc_paths_configured):
            _loop_vars = {}
            pass
            yield '\n              <li style="list-style-type: \'⛔    \'">'
            yield escape(l_1_path_)
            yield '</li>\n            '
        l_1_path_ = missing
        yield '\n          </ul>\n        '
    yield '\n\n        '
    if t_1((undefined(name='exclude_doc_paths_gitignore') if l_0_exclude_doc_paths_gitignore is missing else l_0_exclude_doc_paths_gitignore)):
        pass
        yield '\n          <details class="dashboard-excluded-via-gitignore">\n            <summary>⛔ Excluded via .gitignore ('
        yield escape(t_1((undefined(name='exclude_doc_paths_gitignore') if l_0_exclude_doc_paths_gitignore is missing else l_0_exclude_doc_paths_gitignore)))
        yield ')</summary>\n            <ul>\n              '
        for l_1_path_ in (undefined(name='exclude_doc_paths_gitignore') if l_0_exclude_doc_paths_gitignore is missing else l_0_exclude_doc_paths_gitignore):
            _loop_vars = {}
            pass
            yield '\n                <li style="list-style-type: \'⛔    \'">'
            yield escape(l_1_path_)
            yield '</li>\n              '
        l_1_path_ = missing
        yield '\n            </ul>\n          </details>\n        '
    yield '\n\n\n      </div>\n      <div class="dashboard-block">\n        \n\n        '
    if (not t_5(environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'source_root_path'))):
        pass
        yield '\n          <b>Source root path:</b>\n          '
        yield escape(context.call(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'render_path'), environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'source_root_path'), 'project-configuration-source-root-path'))
        yield '\n        '
    yield '\n\n        '
    l_0_exclude_source_paths_configured = t_2(context.eval_ctx, t_3(context, environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'exclude_source_paths'), 'in', environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'exclude_paths_from_gitignore')))
    context.vars['exclude_source_paths_configured'] = l_0_exclude_source_paths_configured
    context.exported_vars.add('exclude_source_paths_configured')
    yield '\n        '
    l_0_exclude_source_paths_gitignore = t_2(context.eval_ctx, t_4(context, environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'exclude_source_paths'), 'in', environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'exclude_paths_from_gitignore')))
    context.vars['exclude_source_paths_gitignore'] = l_0_exclude_source_paths_gitignore
    context.exported_vars.add('exclude_source_paths_gitignore')
    yield '\n        '
    if (t_1(environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'include_source_paths')) or t_1((undefined(name='exclude_source_paths_configured') if l_0_exclude_source_paths_configured is missing else l_0_exclude_source_paths_configured))):
        pass
        yield '\n          <p>Source paths:</p>\n          <ul>\n            '
        for l_1_path_ in environment.getattr(environment.getattr((undefined(name='view_object') if l_0_view_object is missing else l_0_view_object), 'project_config'), 'include_source_paths'):
            _loop_vars = {}
            pass
            yield '\n              <li style="list-style-type: \'✔️    \'">'
            yield escape(l_1_path_)
            yield '</li>\n            '
        l_1_path_ = missing
        yield '\n            '
        for l_1_path_ in (undefined(name='exclude_source_paths_configured') if l_0_exclude_source_paths_configured is missing else l_0_exclude_source_paths_configured):
            _loop_vars = {}
            pass
            yield '\n              <li style="list-style-type: \'⛔    \'">'
            yield escape(l_1_path_)
            yield '</li>\n            '
        l_1_path_ = missing
        yield '\n          </ul>\n        '
    yield '\n\n        '
    if t_1((undefined(name='exclude_source_paths_gitignore') if l_0_exclude_source_paths_gitignore is missing else l_0_exclude_source_paths_gitignore)):
        pass
        yield '\n          <details class="dashboard-excluded-via-gitignore">\n            <summary>⛔ Excluded via .gitignore ('
        yield escape(t_1((undefined(name='exclude_source_paths_gitignore') if l_0_exclude_source_paths_gitignore is missing else l_0_exclude_source_paths_gitignore)))
        yield ')</summary>\n            <ul>\n              '
        for l_1_path_ in (undefined(name='exclude_source_paths_gitignore') if l_0_exclude_source_paths_gitignore is missing else l_0_exclude_source_paths_gitignore):
            _loop_vars = {}
            pass
            yield '\n                <li style="list-style-type: \'⛔    \'">'
            yield escape(l_1_path_)
            yield '</li>\n              '
        l_1_path_ = missing
        yield '\n            </ul>\n          </details>\n        '
    yield '\n      </div>\n    </div>\n  </div>\n</div>'

blocks = {}
debug_info = '9=44&15=48&20=57&24=61&29=70&38=74&51=83&53=86&54=90&58=95&59=99&60=103&63=106&64=110&66=114&67=118&72=123&74=126&76=128&77=132&88=137&90=140&93=143&94=147&95=151&98=154&99=158&101=162&102=166&107=171&109=174&111=176&112=180'