# -*- coding: utf-8 -*-
"""
/***************************************************************************
 Irrigation Calc
                                 A QGIS plugin
 Ferramentas para calculos de irrigacao
 ***************************************************************************/
"""

def classFactory(iface):
    """Load IrrigationCalc class from file IrrigationCalc.

    :param iface: A QGIS interface instance.
    :type iface: QgsInterface
    """
    from .irrigation_calc import IrrigationCalc
    return IrrigationCalc(iface)
