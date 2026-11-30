from strictdoc.core.project_config import ProjectConfig

def create_config() -> ProjectConfig:
	return ProjectConfig(
		project_title="Sistema de Agendamento - Clínica Multiprofissional",
		project_features=[
			"TABLE_SCREEN",
			"TRACEABILITY_SCREEN",
			"DEEP_TRACEABILITY_SCREEN",
			"TRACEABILITY_MATRIX_SCREEN",
			"PROJECT_STATISTICS_SCREEN",
			"SEARCH",
			"DIFF"
		],
		include_doc_paths=[
			"/requisitos/**"
		]
	)