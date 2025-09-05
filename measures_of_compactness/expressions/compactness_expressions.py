"""
/***************************************************************************
 *                                                                         *
 *   This program is free software; you can redistribute it and/or modify  *
 *   it under the terms of the GNU General Public License as published by  *
 *   the Free Software Foundation; either version 2 of the License, or     *
 *   (at your option) any later version.                                   *
 *                                                                         *
 ***************************************************************************/
"""

from qgis.core import (
    qgsfunction,
    Qgis,
    QgsGeometry,
    QgsCircle,
    QgsGeos
    )

# if Qgis.QGIS_VERSION_INT > 34200 :
#     from qgis.core import QgsGeos

from math import (tau,
                   pi,
                   sqrt)


FOUR_PI = 4 * pi # Caching, slight optimization 

@qgsfunction(group='Compactness', referenced_columns=[])
def compactness_pp(geometry):
    A = geometry.area()    
    P = geometry.length()
    
    return (FOUR_PI * A ) / (P * P)

@qgsfunction(group='Compactness', referenced_columns=[])
def compactness_schwartz(geometry):
    A = geometry.area()    
    P = geometry.length()
    
    return 1 / (P / ( tau * sqrt(A/pi) ) )


@qgsfunction(group='Compactness', referenced_columns=[])
def compactness_reock(geometry):
    A = geometry.area()    
    A_mbc = geometry.minimalEnclosingCircle().area()
    
    return A / A_mbc

@qgsfunction(group='Compactness', referenced_columns=[])
def compactness_box_reock(geometry):
    A = geometry.area()    
    A_bbox = geometry.boundingBox().area()
    
    return A / A_bbox

if Qgis.QGIS_VERSION_INT > 34200 :
    def maximum_inscribed_circle(geometry:QgsGeometry) -> QgsGeometry:
        geos_geo = QgsGeos(geometry.get())
        epsilon = 0.00000001
        line_string = geos_geo.maximumInscribedCircle(epsilon)[0]
        
        return (
            QgsGeometry( 
                QgsCircle.fromCenterPoint(
                    line_string.pointN(0), line_string.pointN(-1)
                ).toPolygon()
            )
        )
    @qgsfunction(group='Compactness', referenced_columns=[])
    def compactness_skew(geometry):
        A = geometry.area()    
        
        # mic = maximum inscribed circle
        A_mic = maximum_inscribed_circle(geometry).area()
        # mbc = minimal bounding circle
        A_mbc = geometry.minimalEnclosingCircle().area()
        
        return A_mic / A_mbc


@qgsfunction(group='Compactness', referenced_columns=[])
def compactness_lw(geometry):
    A = geometry.area()    
    bbox = geometry.boundingBox()

    # We define width as the shortest side 
    width = min(bbox.height(), bbox.width())
    length = min(bbox.height(), bbox.width())
    
    return width / length




