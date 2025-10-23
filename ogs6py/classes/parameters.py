# -*- coding: utf-8 -*-
"""
Copyright (c) 2012-2021, OpenGeoSys Community (http://www.opengeosys.org)
            Distributed under a Modified BSD License.
              See accompanying file LICENSE or
              http://www.opengeosys.org/project/license

"""
# pylint: disable=C0103, R0902, R0914, R0913
from ogs6py.classes import build_tree

class Parameters(build_tree.BuildTree):
    """
    Class for managing the parameters section of the project file.
    """

    def __init__(self):
        super().__init__()
        self.tree = {"parameters": {"parameter": []}}

    def add_parameter(self, **args):
        """
        Adds a parameter

        Parameters
        ----------
        name : `str`
        type : `str`
        value : `float` or `str`
        values : `float` or `str`
        expression : `str`
        curve : `str`
        parameter : `str`
        mesh : `str`
        field_name : `str`
        time : `list`
        parameter_name : `list`
        use_local_coordinate_system : `bool` or `str`
        """
        parameter = {}
        
        # Add attributes if provided
        if "name" in args:
            parameter["@name"] = args["name"]
        if "type" in args:
            parameter["@type"] = args["type"]
        
        # Add child elements based on parameter type
        for key, value in args.items():
            if key not in ["name", "type"]:
                if key == "use_local_coordinate_system" and isinstance(value, bool):
                    parameter[key] = str(value).lower()
                elif key in ["time", "parameter_name"] and isinstance(value, list):
                    parameter[key] = value
                else:
                    parameter[key] = value
        
        self.tree["parameters"]["parameter"].append(parameter)
