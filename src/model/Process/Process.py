from dexpi.specificator.dsl import *

Process = MODEL(
    name='Process',
    uri='http://www.dexpi.org/specification/2.0/Process',
    description='''
        Types for the representation of chemical processes and associated graphical representations.
        ''')

Core = MODEL(name='Core')

#---------------
#   ProcessModel
#---------------

#  TODO: description
Process.ProcessModel = CONCRETE_CLASS(
    superTypes=[Core.ConceptualModel])

Process.ProcessModel.ProcessSteps = COMPOSITION_PROPERTY(
    description=r'''
        The :sp:element:`ProcessSteps <Process.Process.ProcessStep>` of the <OWNER>.''',
    type=Process.Process.ProcessStep,
    lower=0,
    upper=None)

Process.ProcessModel.Streams = COMPOSITION_PROPERTY(
    description=r'''
        The  :sp:element:`Streams <Process.Process.Stream>`
        of the <OWNER>.''',
    type=Process.Process.Stream,
    lower=0,
    upper=None)
