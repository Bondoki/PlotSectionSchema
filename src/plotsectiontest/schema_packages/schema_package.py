from typing import (
    TYPE_CHECKING,
)

if TYPE_CHECKING:
    from nomad.datamodel.datamodel import (
        EntryArchive,
    )
    from structlog.stdlib import (
        BoundLogger,
    )

from nomad.config import config
from nomad.datamodel.metainfo.plot import PlotSection, PlotlyFigure
from nomad.metainfo import Quantity, Section, SubSection, SchemaPackage
from nomad.metainfo.metainfo import SubSection, MEnum
import plotly.express as px
from nomad.datamodel.data import Schema


configuration = config.get_plugin_entry_point(
    'plotsectiontest.schema_packages:plotsectiontesting'
)

m_package = SchemaPackage()


class MeasurementExample(PlotSection, Schema):
    '''
    Class with PlotSection also shown in OverviewClass.
    '''
    m_def = Section(
        a_eln={
            "overview": True,
        },
    )

    def normalize(self, archive, logger):
        # Otherwise create plot
        fig = px.scatter(x=[0, 1, 2, 3, 4], y=[0, 1, 4, 9, 16])

        self.figures = []
        self.figures.append(PlotlyFigure(label='Measurement Example:', figure=fig.to_plotly_json()))
        super().normalize(archive, logger)


class OverviewClass(Schema):
    '''
    Class for overview of measurement section.
    '''
    m_def = Section()

    Measurement_type = Quantity(
        type=MEnum(['NMR', 'XRD', 'other']),
        a_eln={
            "component": "RadioEnumEditQuantity"
        },
    )

    Measurement_Example = SubSection(
        section_def=MeasurementExample.m_def,
        repeats=True,
    )


m_package.__init_metainfo__()
