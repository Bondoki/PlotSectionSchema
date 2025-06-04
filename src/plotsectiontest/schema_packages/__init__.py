from nomad.config.models.plugins import SchemaPackageEntryPoint
from pydantic import Field


class PlotSectionSchemaPackageEntryPoint(SchemaPackageEntryPoint):
    parameter: int = Field(0, description='Custom configuration parameter')

    def load(self):
        from plotsectiontest.schema_packages.schema_package import m_package

        return m_package


plotsectiontesting = PlotSectionSchemaPackageEntryPoint(
    name='PlotSectionTest',
    description='New schema package entry point configuration for testing .',
)
