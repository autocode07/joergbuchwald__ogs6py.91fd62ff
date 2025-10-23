# -*- coding: utf-8 -*-
"""
Copyright (c) 2012-2021, OpenGeoSys Community (http://www.opengeosys.org)
            Distributed under a Modified BSD License.
              See accompanying file LICENSE or
              http://www.opengeosys.org/project/license

"""
# pylint: disable=C0103, R0902, R0914, R0913
from ogs6py.classes import build_tree

class Media(build_tree.BuildTree):
    """
    Class for defining a media material properties."
    """

    def _generate_generic_property(self, args):
        property_parameters = {}
        for parameter in self.properties[args["type"]]:
            property_parameters[parameter] = {
                    'tag': parameter,
                    'text': args[parameter],
                    'attr': {},
                    'children': {}
                }
        return property_parameters
    def _generate_linear_property(self, args):
        property_parameters = {}
        for parameter in self.properties[args["type"]]:
            property_parameters[parameter] = {
                    'tag': parameter,
                    'text': args[parameter],
                    'attr': {},
                    'children': {}
                }
        for var, param in args["independent_variables"].items():
            property_parameters[f"independent_variable{var}"] = {
                    'tag': 'independent_variable',
                    'text': '',
                    'attr': {},
                    'children': {}
                }
            indep_var = property_parameters[f"independent_variable{var}"]['children']
            indep_var['variable_name'] = {
                    'tag': 'variable_name',
                    'text': var,
                    'attr': {},
                    'children': {}
                }
            attributes = ['reference_condition','slope']
            for attrib in attributes:
                indep_var[attrib] = {
                    'tag': attrib,
                    'text': str(param[attrib]),
                    'attr': {},
                    'children': {}
                }
        return property_parameters
    def _generate_function_property(self, args):
        property_parameters = {}
        for parameter in self.properties[args["type"]]:
            property_parameters[parameter] = {
                    'tag': parameter,
                    'text': "",
                    'attr': {},
                    'children': {}
                }
        property_parameters["value"]["children"]["expression"] = {
                    'tag': "expression",
                    'text': args["expression"],
                    'attr': {},
                    'children': {}
                }
        for dvar in args["dvalues"]:
            property_parameters[f"dvalue{dvar}"] = {
                    'tag': "dvalue",
                    'text': "",
                    'attr': {},
                    'children': {}
                }
            property_parameters[f"dvalue{dvar}"]["children"]["variable_name"] = {
                    'tag': "variable_name",
                    'text': dvar,
                    'attr': {},
                    'children': {}
                }
            property_parameters[f"dvalue{dvar}"]["children"]["expression"] = {
                    'tag': "expression",
                    'text': args["dvalues"][dvar]["expression"],
                    'attr': {},
                    'children': {}
                }
        return property_parameters
    def _generate_exponential_property(self, args):
        property_parameters = {}
        for parameter in self.properties[args["type"]]:
            property_parameters[parameter] = {
                    'tag': parameter,
                    'text': args[parameter],
                    'attr': {},
                    'children': {}
                }
        property_parameters["exponent"] = {
                    'tag': 'exponent',
                    'text': '',
                    'attr': {},
                    'children': {}
                }
        indep_var = property_parameters["exponent"]['children']
        indep_var['variable_name'] = {
                    'tag': 'variable_name',
                    'text': args["exponent"]["variable_name"],
                    'attr': {},
                    'children': {}
                }
        attributes = ['reference_condition','factor']
        for attrib in attributes:
            indep_var[attrib] = {
                    'tag': attrib,
                    'text': str(args["exponent"][attrib]),
                    'attr': {},
                    'children': {}
                }
        return property_parameters

    def add_property(self, **args):
        """
        Adds a property to medium/phase

        Parameters
        ----------
        medium_id : `int` or `str`
        phase_type : `str`
        name : `str`
        type : `str`
        value : `float` or `str`
        exponent : `float` or `str`
        cutoff_value : `float` or `str`
        independent_variable : `str`
        reference_condition : `float` or `str`
        reference_value : `float` or `str`
        slope : `float` or `str`
        parameter_name : `str`
        """
        self._convertargs(args)
        if "medium_id" in args:
            try:
                medium = self.tree['media']['children'][args['medium_id']]
            except KeyError:
                self.tree['media']['children'][args['medium_id']] = {
                        'tag': 'medium',
                        'text': '',
                        'attr': {
                        'id': args['medium_id']},
                        'children': {}
                }
                medium = self.tree['media']['children'][args['medium_id']]
            if "phase_type" in args:
                if not 'phases' in medium['children']:
                    medium['children']['phases'] = {
                        'tag': 'phases',
                        'text': '',
                        'attr': {},
                        'children': {}
                    }
                try:
                    phase_ = medium['children']['phases']['children'][
                        args['phase_type']]
                except KeyError:
                    medium['children']['phases']['children'][
                        args['phase_type']] = {
                            'tag': 'phase',
                            'text': '',
                            'attr': {},
                            'children': {}
                        }
                    phase_ = medium['children']['phases']['children'][
                        args['phase_type']]
                    phase_['children'][args['phase_type']] = {
                        'tag': 'type',
                        'text': args['phase_type'],
                        'attr': {},
                        'children': {}
                    }
                    phase_['children']['properties'] = {
                        'tag': 'properties',
                        'text': '',
                        'attr': {},
                        'children': {}
                    }
            else:
                try:
                    _ = medium['children']['properties']
                except KeyError:
                    medium['children']['properties'] = {
                        'tag': 'properties',
                        'text': '',
                        'attr': {},
                        'children': {}
                    }
                phase_ = medium
            phase = phase_['children']['properties']['children']
            phase[args['name']] = {
                'tag': 'property',
                'text': '',
                'attr': {},
                'children': {}
            }
            base_property_param = ["name", "type"]
            for param in base_property_param:
                phase[args['name']]['children'][param] = {
                    'tag': param,
                    'text': args[param],
                    'attr': {},
                    'children': {}
            }
            try:
                if args['type'] == "Linear":
                    phase[args['name']]['children'].update(self._generate_linear_property(args))
                elif args['type'] == "Exponential":
                    phase[args['name']]['children'].update(self._generate_exponential_property(args))
                elif args['type'] == "Function":
                    phase[args['name']]['children'].update(self._generate_function_property(args))
                else:
                    phase[args['name']]['children'].update(self._generate_generic_property(args))
            except KeyError:
                print("Material property parameters incomplete for")
                if "phase_type" in args:
                    print(f"Medium {args['medium_id']}->{args['phase_type']}->{args['name']}[{args['type']}]")
                else:
                    print(f"Medium {args['medium_id']}->{args['name']}[{args['type']}]")
