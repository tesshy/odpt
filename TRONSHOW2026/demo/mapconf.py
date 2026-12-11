"""Kepler.gl Widget の地図設定を短く書くための小さなヘルパー。

ノートブックでは次のように使います。

    from keplergl import KeplerGl
    from mapconf import config, point, geojson

    KeplerGl(height=600, data={"バス停": df},
             config=config([point("バス停", color_by="trips")], lat=36.4, lon=139.1, zoom=10))

レイヤーの色や大きさは、地図の左のパネルからあとで自由に変えられます。
"""

_SEQ = ["#C3D3EE", "#9DB8E6", "#8FB3E8", "#5B8ED6", "#1F5FBF", "#0B3C8C"]  # 少ない→多い


def _hex(c):
    c = c.lstrip("#")
    return [int(c[i:i + 2], 16) for i in (0, 2, 4)]


def _range(colors=None, color_map=None):
    if color_map:
        return {"name": "custom", "type": "custom", "category": "Custom",
                "colors": list(color_map.values()),
                "colorMap": [[k, v] for k, v in color_map.items()]}
    colors = colors or _SEQ
    return {"name": "custom", "type": "sequential", "category": "Custom", "colors": colors}


def _channels(color_by, color_type, color_map, size_by=None):
    ch = {"colorField": None, "colorScale": "quantile", "sizeField": None, "sizeScale": "sqrt",
          "strokeColorField": None, "strokeColorScale": "quantile"}
    if color_by:
        ch["colorField"] = {"name": color_by, "type": color_type}
        ch["colorScale"] = "customOrdinal" if color_map else ("ordinal" if color_type == "string" else "quantile")
    if size_by:
        ch["sizeField"] = {"name": size_by, "type": "integer"}
    return ch


def point(data_id, label=None, color="#1F5FBF", color_by=None, color_type="integer",
          color_map=None, colors=None, size_by=None, radius=6, opacity=0.8, lat="lat", lng="lon"):
    """緯度・経度の列から点を描くレイヤー。color_map={値: 色} で値ごとの色を指定できる。"""
    return {
        "id": f"{data_id}_point", "type": "point",
        "config": {
            "dataId": data_id, "label": label or data_id, "color": _hex(color), "isVisible": True,
            "columns": {"lat": lat, "lng": lng},
            "visConfig": {"radius": radius, "opacity": opacity, "filled": True, "outline": False,
                          "thickness": 1, "radiusRange": [2, 30], "colorRange": _range(colors, color_map)},
        },
        "visualChannels": _channels(color_by, color_type, color_map, size_by),
    }


def geojson(data_id, label=None, color="#1F5FBF", color_by=None, color_type="string",
            color_map=None, colors=None, opacity=0.8, filled=True, stroke="#FFFFFF",
            thickness=0.5, stroked=True):
    """ポリゴンや線（geometry列）を描くレイヤー。線は stroke の色で描かれる。"""
    return {
        "id": f"{data_id}_geojson", "type": "geojson",
        "config": {
            "dataId": data_id, "label": label or data_id, "color": _hex(color), "isVisible": True,
            "columns": {"geojson": "geometry"},
            "visConfig": {"opacity": opacity, "strokeOpacity": 0.9, "thickness": thickness,
                          "strokeColor": _hex(stroke), "filled": filled, "stroked": stroked,
                          "colorRange": _range(colors, color_map),
                          "strokeColorRange": _range(colors, color_map)},
        },
        "visualChannels": _channels(color_by, color_type, color_map),
    }


def config(layers, lat, lon, zoom):
    """レイヤーの一覧と、最初に表示する位置（緯度・経度・ズーム）から設定を作る。"""
    return {"version": "v1", "config": {
        "visState": {"layers": layers},
        "mapState": {"latitude": lat, "longitude": lon, "zoom": zoom, "pitch": 0, "bearing": 0},
        "mapStyle": {"styleType": "positron"},
    }}
