from dexpi.specificator.dsl import *

Core = MODEL(name='Core')
DATA_TYPES = Core.DataTypes
PHYSICAL_QUANTITIES = Core.PhysicalQuantities

Process = MODEL(
    name='Process',
    uri='http://www.dexpi.org/specification/2.0/Process')
ENUMERATIONS = Process.Enumerations
PROCESS = Process.Process = PACKAGE()

#---------------
#   ProcessModel
#---------------

Process.ProcessModel = CONCRETE_CLASS(
    superTypes=[Core.ConceptualModel],
    #TODO: description
    description='''
    ''')

Process.ProcessModel.ProcessSteps = COMPOSITION_PROPERTY(
    description=r'''
        The  :sp:element:`ProcessSteps <Process.Process.ProcessStep>`
        of the <OWNER>.''',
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




#--------------
#   Composition
#--------------

PROCESS.Composition = CONCRETE_CLASS()

PROCESS.Composition.Basis = DATA_PROPERTY(
    type=ENUMERATIONS.CompositionBasis,
    lower=1,
    upper=1)

PROCESS.Composition.Display = DATA_PROPERTY(
    type=ENUMERATIONS.CompositionDisplay,
    lower=1,
    upper=1)

PROCESS.Composition.Fraction = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PercentageUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=17.,
            Unit=PHYSICAL_QUANTITIES.PercentageUnit.Percent)))

PROCESS.Composition.MassFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=270.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.Composition.MoleFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MoleFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=8.5,
            Unit=PHYSICAL_QUANTITIES.MoleFlowRateUnit.KilomolePerSecond)))

#---------------------
#   InformationVariant
#---------------------

PROCESS.InformationVariant = CONCRETE_CLASS()

PROCESS.InformationVariant.BooleanValue = DATA_PROPERTY(
    type=BUILTIN.Boolean,
    lower=1,
    upper=1)

PROCESS.InformationVariant.DoubleValue = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.InformationVariant.IntegerValue = DATA_PROPERTY(
    type=BUILTIN.Integer,
    lower=1,
    upper=1)

PROCESS.InformationVariant.VariantType = DATA_PROPERTY(
    type=ENUMERATIONS.InformationVariantType,
    lower=1,
    upper=1)

PROCESS.InformationVariant.VectorSize = DATA_PROPERTY(
    type=BUILTIN.Integer,
    lower=1,
    upper=1)

#--------------------------
#   InstrumentationActivity
#--------------------------

PROCESS.InstrumentationActivity = ABSTRACT_CLASS()

PROCESS.InstrumentationActivity.Description = DATA_PROPERTY(
    type=DATA_TYPES.MultiLanguageString,
    lower=1,
    upper=1)

PROCESS.InstrumentationActivity.Identifier = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.InstrumentationActivity.Label = DATA_PROPERTY(
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=1,
    upper=1)

#-----------------------------------
#   InstrumentationActivity subtypes
#-----------------------------------

PROCESS.CalculatingProcessVariable = ABSTRACT_CLASS(
    superTypes=[PROCESS.InstrumentationActivity]
    )

PROCESS.CalculatingRatio = CONCRETE_CLASS(
    superTypes=[PROCESS.CalculatingProcessVariable]
    )

PROCESS.CalculatingRatio.Gain = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.CalculatingRatio.Offset = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.CalculatingRatio.OutputValue = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.CalculatingSplitRange = CONCRETE_CLASS(
    superTypes=[PROCESS.CalculatingProcessVariable]
    )

PROCESS.CalculatingSplitRange.InputValue = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.CalculatingSplitRange.Output1Value = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.CalculatingSplitRange.Output2Value = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.CalculatingSplitRange.SplitValue = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.TransformingProcessVariable = CONCRETE_CLASS(
    superTypes=[PROCESS.CalculatingProcessVariable]
    )

PROCESS.TransformingProcessVariable.Gain = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.TransformingProcessVariable.InputValue = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.TransformingProcessVariable.Offset = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.TransformingProcessVariable.OutputValue = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.ControllingProcessVariable = CONCRETE_CLASS(
    superTypes=[PROCESS.InstrumentationActivity]
    )

PROCESS.ControllingProcessVariable.InputValue = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.ControllingProcessVariable.OutputValue = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.ControllingProcessVariable.Setpoint = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.ConveyingSignal = CONCRETE_CLASS(
    superTypes=[PROCESS.InstrumentationActivity]
    )

PROCESS.ConveyingSignal.InformationValue = COMPOSITION_PROPERTY(
    type=PROCESS.InformationVariant,
    lower=1,
    upper=1)

PROCESS.MeasuringProcessVariable = CONCRETE_CLASS(
    superTypes=[PROCESS.InstrumentationActivity]
    )

PROCESS.MeasuringProcessVariable.InputValue = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.MeasuringProcessVariable.MeasuredVariable = DATA_PROPERTY(
    type=ENUMERATIONS.MeasuredQuantity,
    lower=1,
    upper=1)

PROCESS.MeasuringProcessVariable.OutputValue = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.MeasuringProcessVariable.ConnectionReference = REFERENCE_PROPERTY(
    type=PROCESS.ProcessConnection,
    lower=0,
    upper=1,
    # TODO check multiplicities
    oppositeLower=0,
    oppositeUpper=None)

# TODO: any type instead of PhysicalQuantity
PROCESS.MeasuringProcessVariable.MeasuredVariableReference = REFERENCE_PROPERTY(
    type=Core.QualifiedValue[{'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity}],
    lower=0,
    upper=1,
    # TODO check multiplicities
    oppositeLower=0,
    oppositeUpper=None)

PROCESS.MeasuringProcessVariable.ProcessStepDetailReference = REFERENCE_PROPERTY(
    type=PROCESS.ProcessStepDetail,
    lower=0,
    upper=1,
    # TODO check multiplicities
    oppositeLower=0,
    oppositeUpper=None)

PROCESS.MeasuringProcessVariable.ProcessStepReference = REFERENCE_PROPERTY(
    type=PROCESS.ProcessStep,
    lower=0,
    upper=1,
    # TODO check multiplicities
    oppositeLower=0,
    oppositeUpper=None)

#--------------------------------
#   InstrumentationSystemActivity
#--------------------------------

PROCESS.InstrumentationSystemActivity = CONCRETE_CLASS()

PROCESS.InstrumentationSystemActivity.Description = DATA_PROPERTY(
    type=DATA_TYPES.MultiLanguageString,
    lower=1,
    upper=1)

PROCESS.InstrumentationSystemActivity.Identifier = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.InstrumentationSystemActivity.Label = DATA_PROPERTY(
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.InstrumentationSystemActivity.InstrumentationActivities = COMPOSITION_PROPERTY(
    type=PROCESS.InstrumentationActivity,
    lower=1,
    upper=None)

#---------------------------
#   ListOfMaterialComponents
#---------------------------

PROCESS.ListOfMaterialComponents = CONCRETE_CLASS()

PROCESS.ListOfMaterialComponents.Component = REFERENCE_PROPERTY(
    type=PROCESS.MaterialComponent,
    lower=1,
    upper=None,
    # TODO check multiplicities
    oppositeLower=1,
    oppositeUpper=1)

#--------------------
#   MaterialComponent
#--------------------

PROCESS.MaterialComponent = ABSTRACT_CLASS()

PROCESS.MaterialComponent.Description = DATA_PROPERTY(
    type=DATA_TYPES.MultiLanguageString,
    lower=1,
    upper=1)

PROCESS.MaterialComponent.Identifier = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.MaterialComponent.Label = DATA_PROPERTY(
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.CustomMaterialComponent = CONCRETE_CLASS(
    superTypes=[PROCESS.MaterialComponent]
    )

PROCESS.CustomMaterialComponent.ProjectReference = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.PureMaterialComponent = CONCRETE_CLASS(
    superTypes=[PROCESS.MaterialComponent]
    )

PROCESS.PureMaterialComponent.ChEBI_identifier = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.PureMaterialComponent.IUPAC_identifier = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

#----------------
#   MaterialState
#----------------

PROCESS.MaterialState = CONCRETE_CLASS()

PROCESS.MaterialState.Description = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.MaterialState.Identifier = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.MaterialState.Label = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.MaterialState.Phase = REFERENCE_PROPERTY(
    type=PROCESS.MaterialStateType,
    lower=0,
    upper=None,
    # TODO check multiplicities
    oppositeLower=1,
    oppositeUpper=1)

PROCESS.MaterialState.State = REFERENCE_PROPERTY(
    type=PROCESS.MaterialStateType,
    lower=0,
    upper=1,
    # TODO check multiplicities
    oppositeLower=1,
    oppositeUpper=1)

#--------------------
#   MaterialStateType
#--------------------

PROCESS.MaterialStateType = CONCRETE_CLASS()

PROCESS.MaterialStateType.composition = REFERENCE_PROPERTY(
    type=PROCESS.Composition,
    lower=1,
    upper=1,
    # TODO check multiplicities
    oppositeLower=1,
    oppositeUpper=1)

PROCESS.MaterialStateType.Density = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.DensityUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=5400.,
            Unit=PHYSICAL_QUANTITIES.DensityUnit.KilogramPerMetreCubed)))

PROCESS.MaterialStateType.Description = DATA_PROPERTY(
    type=DATA_TYPES.MultiLanguageString,
    lower=1,
    upper=1)

PROCESS.MaterialStateType.Identifier = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.MaterialStateType.Label = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.MaterialStateType.MassFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=1820.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.MaterialStateType.SpecificEnthalpy = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassSpecificEnergyUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=419.,
            Unit=PHYSICAL_QUANTITIES.MassSpecificEnergyUnit.KilojoulesPerKilogram)))

PROCESS.MaterialStateType.Viscosity = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.DynamicViscosityUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=0.000281,
            Unit=PHYSICAL_QUANTITIES.DynamicViscosityUnit.PascalSecond)))

PROCESS.MaterialStateType.VolumeFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VolumeFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=2.8,
            Unit=PHYSICAL_QUANTITIES.VolumeFlowRateUnit.LitrePerSecond)))

#-------------------
#   MaterialTemplate
#-------------------

PROCESS.MaterialTemplate = CONCRETE_CLASS()

PROCESS.MaterialTemplate.Description = DATA_PROPERTY(
    type=DATA_TYPES.MultiLanguageString,
    lower=1,
    upper=1)

PROCESS.MaterialTemplate.Identifier = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.MaterialTemplate.Label = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.MaterialTemplate.NumberOfMaterialComponents = DATA_PROPERTY(
    type=BUILTIN.Integer,
    lower=1,
    upper=1)

PROCESS.MaterialTemplate.NumberOfPhases = DATA_PROPERTY(
    type=BUILTIN.Integer,
    lower=1,
    upper=1)

PROCESS.MaterialTemplate.PhaseLabel = DATA_PROPERTY(
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=None)

PROCESS.MaterialTemplate.ListOfComponents = REFERENCE_PROPERTY(
    type=PROCESS.ListOfMaterialComponents,
    lower=1,
    upper=1,
    # TODO check multiplicities
    oppositeLower=1,
    oppositeUpper=1)

#-------
#   Port
#-------

PROCESS.Port = ABSTRACT_CLASS()

PROCESS.Port.Description = DATA_PROPERTY(
    type=DATA_TYPES.MultiLanguageString,
    lower=0,
    upper=1)

PROCESS.Port.NominalDirection = DATA_PROPERTY(
    type=ENUMERATIONS.PortDirection,
    lower=1,
    upper=1)

PROCESS.Port.Identifier = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.Port.SubReference = COMPOSITION_PROPERTY(
    type=PROCESS.Port,
    # TODO check multiplicities
    lower=0,
    upper=None)

PROCESS.Port.ConnectorReference = REFERENCE_PROPERTY(
    type=PROCESS.ProcessConnection,
    lower=1,
    upper=1,
    # TODO check multiplicities
    oppositeLower=0,
    oppositeUpper=1)

PROCESS.Port.SuperReference = REFERENCE_PROPERTY(
    type=PROCESS.Port,
    lower=0,
    upper=1,
    # TODO check multiplicities
    oppositeLower=0,
    oppositeUpper=None)

PROCESS.EnergyPort = CONCRETE_CLASS(
    superTypes=[PROCESS.Port]
    )

PROCESS.ElectricalEnergyPort = CONCRETE_CLASS(
    superTypes=[PROCESS.EnergyPort]
    )

PROCESS.ElectricalEnergyPort.Role = DATA_PROPERTY(
    type=ENUMERATIONS.ElectricalEnergyPortRole,
    lower=0,
    upper=None,
    exampleValue=[ENUMERATIONS.ElectricalEnergyPortRole.Power]
    )

PROCESS.MechanicalEnergyPort = CONCRETE_CLASS(
    superTypes=[PROCESS.EnergyPort]
    )

PROCESS.MechanicalEnergyPort.Role = DATA_PROPERTY(
    type=ENUMERATIONS.MechanicalEnergyPortRole,
    lower=0,
    upper=None,
    exampleValue=[ENUMERATIONS.MechanicalEnergyPortRole.Input]
    )

PROCESS.ThermalEnergyPort = CONCRETE_CLASS(
    superTypes=[PROCESS.EnergyPort]
    )

PROCESS.ThermalEnergyPort.Role = DATA_PROPERTY(
    type=ENUMERATIONS.ThermalEnergyPortRole,
    lower=0,
    upper=None,
    exampleValue=[ENUMERATIONS.ThermalEnergyPortRole.Output]
    )

PROCESS.InformationPort = CONCRETE_CLASS(
    superTypes=[PROCESS.Port]
    )

PROCESS.InformationPort.Role = DATA_PROPERTY(
    type=ENUMERATIONS.InformationPortRole,
    lower=0,
    upper=None,
    exampleValue=[ENUMERATIONS.InformationPortRole.Setpoint]
    )

PROCESS.MaterialPort = CONCRETE_CLASS(
    superTypes=[PROCESS.Port]
    )

PROCESS.MaterialPort.Role = DATA_PROPERTY(
    type=ENUMERATIONS.MaterialPortRole,
    lower=0,
    upper=None,
    exampleValue=[ENUMERATIONS.MaterialPortRole.Sidedraw]
    )

PROCESS.MaterialPort.MaterialTemplateReference = REFERENCE_PROPERTY(
    type=PROCESS.MaterialTemplate,
    lower=0,
    upper=1,
    # TODO check multiplicities
    oppositeLower=1,
    oppositeUpper=1)

#--------------------
#   ProcessConnection
#--------------------

PROCESS.ProcessConnection = ABSTRACT_CLASS()

PROCESS.ProcessConnection.Description = DATA_PROPERTY(
    type=DATA_TYPES.MultiLanguageString,
    lower=0,
    upper=1)

PROCESS.ProcessConnection.Identifier = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.ProcessConnection.Label = DATA_PROPERTY(
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.ProcessConnection.Source = REFERENCE_PROPERTY(
    type=PROCESS.Port,
    lower=1,
    upper=1,
    # TODO check multiplicities
    oppositeLower=0,
    oppositeUpper=1)

PROCESS.ProcessConnection.Target = REFERENCE_PROPERTY(
    type=PROCESS.Port,
    lower=1,
    upper=1,
    # TODO check multiplicities
    oppositeLower=0,
    oppositeUpper=1)

PROCESS.EnergyFlow = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessConnection]
    )

PROCESS.EnergyFlow.Duty = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=200.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.ElectricalEnergyFlow = CONCRETE_CLASS(
    superTypes=[PROCESS.EnergyFlow]
    )

# TODO: check if QualifiedValue 
PROCESS.ElectricalEnergyFlow.Frequency = DATA_PROPERTY(
    type=PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.ElectricalFrequencyUnit}],
    lower=1,
    upper=1)

PROCESS.ElectricalEnergyFlow.NumberOfPhases = DATA_PROPERTY(
    type=BUILTIN.Integer,
    lower=1,
    upper=1)

PROCESS.ElectricalEnergyFlow.Voltage = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VoltageUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=230,
            Unit=PHYSICAL_QUANTITIES.VoltageUnit.Volt)))

PROCESS.MechanicalEnergyFlow = CONCRETE_CLASS(
    superTypes=[PROCESS.EnergyFlow]
    )

PROCESS.MechanicalEnergyFlow.RotationalFrequency = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.RotationalFrequencyUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=900.,
            Unit=PHYSICAL_QUANTITIES.RotationalFrequencyUnit.ReciprocalMinute)))

PROCESS.MechanicalEnergyFlow.Torque = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MomentOfForceUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=120.,
            Unit=PHYSICAL_QUANTITIES.MomentOfForceUnit.NewtonMetre)))

PROCESS.ThermalEnergyFlow = CONCRETE_CLASS(
    superTypes=[PROCESS.EnergyFlow]
    )

PROCESS.ThermalEnergyFlow.Temperature = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TemperatureUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=120.,
            Unit=PHYSICAL_QUANTITIES.TemperatureUnit.DegreeCelsius)))

PROCESS.InformationFlow = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessConnection]
    )

PROCESS.InformationFlow.InformationValue = COMPOSITION_PROPERTY(
    type=PROCESS.InformationVariant,
    lower=1,
    upper=1)

#--------------
#   ProcessStep
#--------------

PROCESS.ProcessStep = ABSTRACT_CLASS()

PROCESS.ProcessStep.SubProcessSteps = COMPOSITION_PROPERTY(
    description=r'''
        The  :sp:element:`ProcessSteps <Process.Process.ProcessStep>`
        of the <OWNER>.''',
    type=PROCESS.ProcessStep,
    lower=0,
    upper=None)

PROCESS.ProcessStep.AmbientPressure = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PressureAbsoluteUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=1.01325,
            Unit=PHYSICAL_QUANTITIES.PressureAbsoluteUnit.Bar)))

PROCESS.ProcessStep.AmbientTemperature = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TemperatureUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=20.,
            Unit=PHYSICAL_QUANTITIES.TemperatureUnit.DegreeCelsius)))

PROCESS.ProcessStep.Description = DATA_PROPERTY(
    type=DATA_TYPES.MultiLanguageString,
    lower=0,
    upper=1)

PROCESS.ProcessStep.Identifier = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.ProcessStep.Label = DATA_PROPERTY(
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1)

PROCESS.ProcessStep.HierarchyLevel = DATA_PROPERTY(
    type=BUILTIN.Undefined | ENUMERATIONS.ProcessStepHierarchyLevel,
    lower=0,
    upper=1,
    exampleValue=ENUMERATIONS.ProcessStepHierarchyLevel.UnitOperation)

PROCESS.ProcessStep.Ports = COMPOSITION_PROPERTY(
    type=PROCESS.Port,
    lower=0,
    upper=None)

PROCESS.ProcessStep.Pressure = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PressureAbsoluteUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=2.2,
            Unit=PHYSICAL_QUANTITIES.PressureAbsoluteUnit.Bar)))

PROCESS.ProcessStep.ProcessStepDetails = COMPOSITION_PROPERTY(
    type=PROCESS.ProcessStepDetail,
    lower=0,
    upper=None)

PROCESS.ProcessStep.Temperature = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TemperatureUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=76.,
            Unit=PHYSICAL_QUANTITIES.TemperatureUnit.DegreeCelsius)))

#-----------------------
#   ProcessStep subtypes
#-----------------------

PROCESS.Emitting = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.Emitting.MassFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=7.4,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.Emitting.VolumeFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VolumeFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=0.9,
            Unit=PHYSICAL_QUANTITIES.VolumeFlowRateUnit.LitrePerSecond)))

PROCESS.ExchangingThermalEnergy = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.ExchangingThermalEnergy.Area = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.AreaUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=14000.,
            Unit=PHYSICAL_QUANTITIES.AreaUnit.CentimetreSquared)))

PROCESS.ExchangingThermalEnergy.ColdFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=17.2,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.ExchangingThermalEnergy.Duty = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=80.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.ExchangingThermalEnergy.HeatTransferCoefficient = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.HeatTransferCoefficientUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=18.,
            Unit=PHYSICAL_QUANTITIES.HeatTransferCoefficientUnit.KilowattPerMetreSquaredKelvin)))

PROCESS.ExchangingThermalEnergy.HeatTransferResistance = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.HeatTransferResistanceUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=0.000056,
            Unit=PHYSICAL_QUANTITIES.HeatTransferResistanceUnit.MetreSquaredKelvinPerWatt)))

PROCESS.ExchangingThermalEnergy.HotFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=22.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.ExchangingThermalEnergy.Method = DATA_PROPERTY(
    type=ENUMERATIONS.HeatExchangeMethod,
    lower=1,
    upper=1)

PROCESS.ExchangingThermalEnergy.SkinTemperature = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TemperatureUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=293.15,
            Unit=PHYSICAL_QUANTITIES.TemperatureUnit.DegreeCelsius)))

PROCESS.ExchangingThermalEnergy.TemperatureDifference = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TemperatureUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=42.,
            Unit=PHYSICAL_QUANTITIES.TemperatureUnit.Kelvin)))

PROCESS.Flaring = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.Flaring.Duty = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=92.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.Flaring.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=83.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.Flaring.SkinTemperature = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TemperatureUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=293.15,
            Unit=PHYSICAL_QUANTITIES.TemperatureUnit.DegreeCelsius)))

PROCESS.FormingSolidMaterial = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.FormingSolidMaterial.Duty = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=92.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.FormingSolidMaterial.FeedParticleSize = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ParticleSizeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=0.5,
            Unit=PHYSICAL_QUANTITIES.ParticleSizeUnit.Millimetre)))

PROCESS.FormingSolidMaterial.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=76.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.FormingSolidMaterial.Power = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=92.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.FormingSolidMaterial.ProductParticleSize = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ParticleSizeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=2.6,
            Unit=PHYSICAL_QUANTITIES.ParticleSizeUnit.Millimetre)))

PROCESS.Extruding = CONCRETE_CLASS(
    superTypes=[PROCESS.FormingSolidMaterial]
    )

PROCESS.Pelletizing = CONCRETE_CLASS(
    superTypes=[PROCESS.FormingSolidMaterial]
    )

PROCESS.GeneratingFlow = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.GeneratingFlow.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=92.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.GeneratingFlow.PressureDifference = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PressureAbsoluteUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=2.2,
            Unit=PHYSICAL_QUANTITIES.PressureAbsoluteUnit.Bar)))

PROCESS.Coalescing = CONCRETE_CLASS(
    superTypes=[PROCESS.IncreasingParticleSize]
    )

PROCESS.Compressing = CONCRETE_CLASS(
    superTypes=[PROCESS.GeneratingFlow]
    )

PROCESS.Compressing.CompressionRatio = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.Compressing.Method = DATA_PROPERTY(
    type=ENUMERATIONS.CompressionMethod,
    lower=1,
    upper=1)

PROCESS.Compressing.NumberOfStages = DATA_PROPERTY(
    type=BUILTIN.Integer,
    lower=1,
    upper=1)

PROCESS.Compressing.PolytropicEfficiency = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PercentageUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=82.,
            Unit=PHYSICAL_QUANTITIES.PercentageUnit.Percent)))

PROCESS.Compressing.PolytropicHead = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=1800.,
            Unit=PHYSICAL_QUANTITIES.LengthUnit.Metre)))

PROCESS.Compressing.ShaftPower = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=80.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.Pumping = CONCRETE_CLASS(
    superTypes=[PROCESS.GeneratingFlow]
    )

PROCESS.Pumping.Head = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=7.6,
            Unit=PHYSICAL_QUANTITIES.LengthUnit.Metre)))

PROCESS.Pumping.Method = DATA_PROPERTY(
    type=ENUMERATIONS.PumpingMethod,
    lower=1,
    upper=1)

PROCESS.Pumping.VolumeFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VolumeFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=12.,
            Unit=PHYSICAL_QUANTITIES.VolumeFlowRateUnit.LitrePerSecond)))

PROCESS.IncreasingParticleSize = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.IncreasingParticleSize.FeedParticleSize = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ParticleSizeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=0.2,
            Unit=PHYSICAL_QUANTITIES.ParticleSizeUnit.Millimetre)))

PROCESS.IncreasingParticleSize.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=82.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.IncreasingParticleSize.LiquidFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=34.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.IncreasingParticleSize.Power = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=820.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.IncreasingParticleSize.ProductParticleSize = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ParticleSizeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=8.,
            Unit=PHYSICAL_QUANTITIES.ParticleSizeUnit.Millimetre)))

PROCESS.IncreasingParticleSize.SolidsFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=48.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.Agglomerating = CONCRETE_CLASS(
    superTypes=[PROCESS.IncreasingParticleSize],
    rdls=['http://data.15926.org/rdl/RDS9696932'],
    description='''
        A solids-processing process for :sp:element:`~Process.Process.IncreasingParticleSize` in
        which particles bind together and coalesce into larger particles, held together by
        relatively weak forces.

        See also :sp:element:`~Process.Process.Flocculating` and
        :sp:element:`~Process.Process.Pelletizing`. Note that
        :sp:element:`~!Process.Process.Pelletizing` is a subtype of
        :sp:element:`~Process.Process.FormingSolidMaterial`.'''
    )

PROCESS.Agglomerating.PressingForce = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ForceUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=10000.,
            Unit=PHYSICAL_QUANTITIES.ForceUnit.Newton)))

PROCESS.Agglomerating.RotationalFrequency = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.RotationalFrequencyUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=120.,
            Unit=PHYSICAL_QUANTITIES.RotationalFrequencyUnit.ReciprocalMinute)))

PROCESS.Crystallizing = CONCRETE_CLASS(
    superTypes=[PROCESS.IncreasingParticleSize]
    )

PROCESS.Crystallizing.Duty = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=4.6,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.Flocculating = CONCRETE_CLASS(
    superTypes=[PROCESS.IncreasingParticleSize]
    )

PROCESS.Mixing = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.Humidifying = CONCRETE_CLASS(
    superTypes=[PROCESS.Mixing]
    )

PROCESS.Humidifying.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=45.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.Humidifying.WaterFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=8.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.Kneading = CONCRETE_CLASS(
    superTypes=[PROCESS.Mixing]
    )

PROCESS.Kneading.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=120.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.Kneading.Power = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=920.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.Kneading.RotationalFrequency = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.RotationalFrequencyUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=150.,
            Unit=PHYSICAL_QUANTITIES.RotationalFrequencyUnit.ReciprocalMinute)))

PROCESS.MixingSimple = CONCRETE_CLASS(
    superTypes=[PROCESS.Mixing]
    )

PROCESS.RotaryMixing = CONCRETE_CLASS(
    superTypes=[PROCESS.Mixing]
    )

PROCESS.RotaryMixing.Power = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=190.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.RotaryMixing.RotationalFrequency = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.RotationalFrequencyUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=300.,
            Unit=PHYSICAL_QUANTITIES.RotationalFrequencyUnit.ReciprocalMinute)))

PROCESS.StaticMixing = CONCRETE_CLASS(
    superTypes=[PROCESS.Mixing]
    )

PROCESS.Packaging = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.ReactingChemicals = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.ReactingChemicals.Method = DATA_PROPERTY(
    type=ENUMERATIONS.ReactionProcessType,
    lower=1,
    upper=1)

PROCESS.ReactingChemicals.Volume = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VolumeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=4200.,
            Unit=PHYSICAL_QUANTITIES.VolumeUnit.CentimetreCubed)))

PROCESS.ReducingParticleSize = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.ReducingParticleSize.FeedParticleSize = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ParticleSizeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=80.,
            Unit=PHYSICAL_QUANTITIES.ParticleSizeUnit.Millimetre)))

PROCESS.ReducingParticleSize.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=90.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.ReducingParticleSize.Power = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=80.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.ReducingParticleSize.ProductParticleSize = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ParticleSizeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=6.,
            Unit=PHYSICAL_QUANTITIES.ParticleSizeUnit.Millimetre)))

PROCESS.Crushing = CONCRETE_CLASS(
    superTypes=[PROCESS.ReducingParticleSize]
    )

PROCESS.CustomMilling = CONCRETE_CLASS(
    superTypes=[PROCESS.ReducingParticleSize]
    )

PROCESS.Cutting = CONCRETE_CLASS(
    superTypes=[PROCESS.ReducingParticleSize]
    )

PROCESS.Grinding = CONCRETE_CLASS(
    superTypes=[PROCESS.ReducingParticleSize]
    )

PROCESS.Milling = CONCRETE_CLASS(
    superTypes=[PROCESS.ReducingParticleSize]
    )

PROCESS.RemovingThermalEnergy = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.RemovingThermalEnergy.Area = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.AreaUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=7500.,
            Unit=PHYSICAL_QUANTITIES.AreaUnit.CentimetreSquared)))

PROCESS.RemovingThermalEnergy.Duty = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=120.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.RemovingThermalEnergy.HeatTransferCoefficient = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.HeatTransferCoefficientUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=25.5,
            Unit=PHYSICAL_QUANTITIES.HeatTransferCoefficientUnit.KilowattPerMetreSquaredKelvin)))

PROCESS.RemovingThermalEnergy.HeatTransferResistance = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.HeatTransferResistanceUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=0.0000392,
            Unit=PHYSICAL_QUANTITIES.HeatTransferResistanceUnit.MetreSquaredKelvinPerWatt)))

PROCESS.RemovingThermalEnergy.Method = DATA_PROPERTY(
    type=ENUMERATIONS.HeatExchangeMethod,
    lower=1,
    upper=1)

PROCESS.RemovingThermalEnergy.SkinTemperature = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TemperatureUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=320.,
            Unit=PHYSICAL_QUANTITIES.TemperatureUnit.DegreeCelsius)))

PROCESS.RemovingThermalEnergy.TemperatureDifference = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TemperatureUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=95.,
            Unit=PHYSICAL_QUANTITIES.TemperatureUnit.Kelvin)))

PROCESS.Cooling = CONCRETE_CLASS(
    superTypes=[PROCESS.RemovingThermalEnergy]
    )

PROCESS.Separating = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.Separating.ProductRecovery = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PercentageUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=35.,
            Unit=PHYSICAL_QUANTITIES.PercentageUnit.Percent)))

PROCESS.Separating.SeparationEfficiency = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PercentageUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=98.,
            Unit=PHYSICAL_QUANTITIES.PercentageUnit.Percent)))

PROCESS.Separating.WasteInProduct = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PercentageUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=4.,
            Unit=PHYSICAL_QUANTITIES.PercentageUnit.Percent)))

PROCESS.SeparatingByElectromagneticForce = CONCRETE_CLASS(
    superTypes=[PROCESS.Separating]
    )

PROCESS.SeparatingByElectromagneticForce.ParticleSize = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ParticleSizeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=0.4,
            Unit=PHYSICAL_QUANTITIES.ParticleSizeUnit.Millimetre)))

PROCESS.SeparatingByElectromagneticForce.Power = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=35.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.SeparatingByElectrostaticForce = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingByElectromagneticForce]
    )

PROCESS.SeparatingByElectrostaticForce.RotationalFrequency = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.RotationalFrequencyUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=220.,
            Unit=PHYSICAL_QUANTITIES.RotationalFrequencyUnit.ReciprocalMinute)))

PROCESS.SeparatingByElectrostaticForce.Velocity = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VelocityUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=8.,
            Unit=PHYSICAL_QUANTITIES.VelocityUnit.MetrePerSecond)))

PROCESS.SeparatingByMagneticForce = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingByElectromagneticForce]
    )

PROCESS.SeparatingByMagneticForce.FieldIntensity = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MagneticFieldIntensityUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=14.5,
            Unit=PHYSICAL_QUANTITIES.MagneticFieldIntensityUnit.KiloamperePerMetre)))

# TODO: qualified?
PROCESS.SeparatingByMagneticForce.RotationalFrequency = DATA_PROPERTY(
    type=PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.RotationalFrequencyUnit}],
    lower=1,
    upper=1)

PROCESS.SeparatingByMagneticForce.Velocity = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VelocityUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=9.,
            Unit=PHYSICAL_QUANTITIES.VelocityUnit.MetrePerSecond)))

PROCESS.SeparatingByFlash = CONCRETE_CLASS(
    superTypes=[PROCESS.Separating]
    )

PROCESS.SeparatingByPhaseSeparation = CONCRETE_CLASS(
    superTypes=[PROCESS.Separating]
    )

PROCESS.SeparatingByCentrifugalForce = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingByPhaseSeparation]
    )

PROCESS.SeparatingByCentrifugalForce.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=67.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.SeparatingByCentrifugalForce.ParticleSize = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ParticleSizeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=0.9,
            Unit=PHYSICAL_QUANTITIES.ParticleSizeUnit.Millimetre)))

PROCESS.SeparatingByCentrifugalForce.Power = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=120.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.SeparatingByCentrifugalForce.RotationalFrequency = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.RotationalFrequencyUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=300.,
            Unit=PHYSICAL_QUANTITIES.RotationalFrequencyUnit.ReciprocalMinute)))

PROCESS.SeparatingByCyclonicMotion = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingByPhaseSeparation]
    )

PROCESS.SeparatingByCyclonicMotion.ParticleSize = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ParticleSizeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=1.2,
            Unit=PHYSICAL_QUANTITIES.ParticleSizeUnit.Millimetre)))

PROCESS.SeparatingByGravity = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingByPhaseSeparation]
    )

PROCESS.SeparatingByGravity.ParticleSize = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ParticleSizeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=0.8,
            Unit=PHYSICAL_QUANTITIES.ParticleSizeUnit.Millimetre)))

PROCESS.SeparatingByPhysicalProcess = CONCRETE_CLASS(
    superTypes=[PROCESS.Separating]
    )

PROCESS.Absorbing = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingByPhysicalProcess],
    rdls=[
        'http://data.15926.org/rdl/RDS9698327',
        'http://data.15926.org/rdl/RDS9707552',
        'http://data.15926.org/rdl/RDS10799884',
        'http://data.15926.org/rdl/RDS9679517'],
    description='''
        A subtype of :sp:element:`~Process.Process.SeparatingByPhysicalProcess` where separation is
        based on mass transfer of material from a gas to a liquid. This type is also used to
        represent desorbing, where the mass transfer is from the liquid to the gas.'''
    )

PROCESS.Adsorbing = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingByPhysicalProcess],
    rdls=[
        'http://data.15926.org/rdl/RDS9697067'],
    description='''
        A subtype of :sp:element:`~Process.Process.SeparatingByPhysicalProcess` where separation is
        based on mass transfer of material from a fluid to the surface of a solid. This type is also
        used to represent the reverse process, where the mass transfer is from the surface to the
        fluid.'''
    )

PROCESS.SeparatingByContact = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingByPhysicalProcess]
    )

PROCESS.SeparatingByIonExchange = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingByPhysicalProcess]
    )

PROCESS.SeparatingBySurfaceTension = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingByPhysicalProcess]
    )

PROCESS.SeparatingBySurfaceTension.FrotherFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=12.2,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.SeparatingBySurfaceTension.GasFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=7.8,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.SeparatingBySurfaceTension.ParticleSize = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ParticleSizeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=0.8,
            Unit=PHYSICAL_QUANTITIES.ParticleSizeUnit.Millimetre)))

PROCESS.SeparatingBySurfaceTension.PulpDensity = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PercentageUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=48.,
            Unit=PHYSICAL_QUANTITIES.PercentageUnit.Percent)))

PROCESS.SeparatingBySurfaceTension.SurfactantFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=22.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.SeparatingBySurfaceTension.Volume = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VolumeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=2200.,
            Unit=PHYSICAL_QUANTITIES.VolumeUnit.CentimetreCubed)))

PROCESS.SeparatingBySurfaceTension.pH = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.pHUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=6.1,
            Unit=PHYSICAL_QUANTITIES.pHUnit.pH)))

PROCESS.SeparatingByThermalProcess = CONCRETE_CLASS(
    superTypes=[PROCESS.Separating]
    )

PROCESS.SeparatingByThermalProcess.Duty = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=90.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.Distilling = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingByThermalProcess]
    )

PROCESS.Distilling.BottomPressure = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PressureAbsoluteUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=2.2,
            Unit=PHYSICAL_QUANTITIES.PressureAbsoluteUnit.Bar)))

PROCESS.Distilling.BottomTemperature = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TemperatureUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=98.,
            Unit=PHYSICAL_QUANTITIES.TemperatureUnit.DegreeCelsius)))

PROCESS.Distilling.CondenserDuty = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=72.9,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.Distilling.Diameter = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=42.,
            Unit=PHYSICAL_QUANTITIES.LengthUnit.Centimetre)))

PROCESS.Distilling.Height = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=90.,
            Unit=PHYSICAL_QUANTITIES.LengthUnit.Centimetre)))

PROCESS.Distilling.Level = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=8.2,
            Unit=PHYSICAL_QUANTITIES.LengthUnit.Centimetre)))

PROCESS.Distilling.PressureDifference = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PressureAbsoluteUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=0.9,
            Unit=PHYSICAL_QUANTITIES.PressureAbsoluteUnit.Bar)))

PROCESS.Distilling.RefluxRatio = DATA_PROPERTY(
    type=BUILTIN.Double,
    lower=1,
    upper=1)

PROCESS.Distilling.TopPressure = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PressureAbsoluteUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=1.3,
            Unit=PHYSICAL_QUANTITIES.PressureAbsoluteUnit.Bar)))

PROCESS.Distilling.TopTemperature = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TemperatureUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=71.0,
            Unit=PHYSICAL_QUANTITIES.TemperatureUnit.DegreeCelsius)))

PROCESS.StabilizingDistilling = CONCRETE_CLASS(
    superTypes=[PROCESS.Distilling]
    )

PROCESS.StrippingDistilling = CONCRETE_CLASS(
    superTypes=[PROCESS.Distilling]
    )

PROCESS.VacuumDistilling = CONCRETE_CLASS(
    superTypes=[PROCESS.Distilling]
    )

PROCESS.Drying = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingByThermalProcess]
    )

PROCESS.Drying.Area = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.AreaUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=3420.,
            Unit=PHYSICAL_QUANTITIES.AreaUnit.CentimetreSquared)))

PROCESS.Drying.GasMassFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=25.8,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.Drying.SolidsMassFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=11.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.Evaporating = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingByThermalProcess]
    )

PROCESS.Evaporating.Area = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.AreaUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=1200.,
            Unit=PHYSICAL_QUANTITIES.AreaUnit.CentimetreSquared)))

PROCESS.Evaporating.EvaporationRate = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=11.2,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.SeparatingMechanically = CONCRETE_CLASS(
    superTypes=[PROCESS.Separating]
    )

PROCESS.Filtering = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingMechanically]
    )

PROCESS.Filtering.ParticleSize = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ParticleSizeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=0.8,
            Unit=PHYSICAL_QUANTITIES.ParticleSizeUnit.Millimetre)))

PROCESS.Filtering.PermeateFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=18.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.Filtering.PressureDifference = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PressureAbsoluteUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=2.8,
            Unit=PHYSICAL_QUANTITIES.PressureAbsoluteUnit.Bar)))

PROCESS.Sieving = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingMechanically]
    )

PROCESS.Sieving.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=80.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.Sieving.ParticleSize = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ParticleSizeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=2.5,
            Unit=PHYSICAL_QUANTITIES.ParticleSizeUnit.Millimetre)))

PROCESS.Sieving.Power = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=50.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.Skimming = CONCRETE_CLASS(
    superTypes=[PROCESS.SeparatingMechanically]
    )

PROCESS.Sink = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.Sink.SourceReference = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.Source = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.Source.SinkReference = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.Splitting = ABSTRACT_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.SplittingEnergy = CONCRETE_CLASS(
    superTypes=[PROCESS.Splitting]
    )

PROCESS.SplittingEnergy.Capacity = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=75.,
            Unit=PHYSICAL_QUANTITIES.MassUnit.Kilogram)))

PROCESS.SplittingMaterial = CONCRETE_CLASS(
    superTypes=[PROCESS.Splitting]
    )

PROCESS.SplittingMaterial.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=32.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.SteeringFlow = ABSTRACT_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.SteeringFlow.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=40.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.SteeringFlow.VolumeFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VolumeFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=1.5,
            Unit=PHYSICAL_QUANTITIES.VolumeFlowRateUnit.LitrePerSecond)))

PROCESS.BlowingDown = CONCRETE_CLASS(
    superTypes=[PROCESS.SteeringFlow]
    )

PROCESS.Draining = CONCRETE_CLASS(
    superTypes=[PROCESS.SteeringFlow]
    )

PROCESS.FeedingMaterial = CONCRETE_CLASS(
    superTypes=[PROCESS.SteeringFlow]
    )

PROCESS.FeedingMaterial.Capacity = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=24.,
            Unit=PHYSICAL_QUANTITIES.MassUnit.Kilogram)))

PROCESS.LimitingFlow = CONCRETE_CLASS(
    superTypes=[PROCESS.SteeringFlow]
    )

PROCESS.LimitingFlow.PressureDifference = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PressureAbsoluteUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=1.9,
            Unit=PHYSICAL_QUANTITIES.PressureAbsoluteUnit.Bar)))

PROCESS.PreventingBackflow = CONCRETE_CLASS(
    superTypes=[PROCESS.SteeringFlow]
    )

PROCESS.PreventingBackflow.ClosingTime = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TimeIntervalUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=800.,
            Unit=PHYSICAL_QUANTITIES.TimeIntervalUnit.Millisecond)))

# TODO: qualified?
PROCESS.PreventingBackflow.PressureDifference = DATA_PROPERTY(
    type=PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.PressureAbsoluteUnit}],
    lower=1,
    upper=1)

PROCESS.RegulatingFlow = CONCRETE_CLASS(
    superTypes=[PROCESS.SteeringFlow]
    )

PROCESS.RegulatingFlow.ClosingTime = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TimeIntervalUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=750.,
            Unit=PHYSICAL_QUANTITIES.TimeIntervalUnit.Millisecond)))

PROCESS.RegulatingFlow.OpeningTime = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TimeIntervalUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=1200.,
            Unit=PHYSICAL_QUANTITIES.TimeIntervalUnit.Millisecond)))

PROCESS.RegulatingFlow.PressureDifference = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PressureAbsoluteUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=2.5,
            Unit=PHYSICAL_QUANTITIES.PressureAbsoluteUnit.Bar)))

PROCESS.RelievingOverpressure = CONCRETE_CLASS(
    superTypes=[PROCESS.SteeringFlow]
    )

PROCESS.RelievingVacuum = CONCRETE_CLASS(
    superTypes=[PROCESS.SteeringFlow]
    )

PROCESS.RelievingVacuumAndOverpressure = CONCRETE_CLASS(
    superTypes=[PROCESS.SteeringFlow]
    )

PROCESS.ShuttingOffFlow = CONCRETE_CLASS(
    superTypes=[PROCESS.SteeringFlow]
    )

PROCESS.ShuttingOffFlow.ClosingTime = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TimeIntervalUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=720.,
            Unit=PHYSICAL_QUANTITIES.TimeIntervalUnit.Millisecond)))

PROCESS.ShuttingOffFlow.OpeningTime = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TimeIntervalUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=1100.,
            Unit=PHYSICAL_QUANTITIES.TimeIntervalUnit.Millisecond)))

PROCESS.ShuttingOffFlow.PressureDifference = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PressureAbsoluteUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=3.4,
            Unit=PHYSICAL_QUANTITIES.PressureAbsoluteUnit.Bar)))

PROCESS.Storing = ABSTRACT_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.Storing.Volume = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VolumeUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=8.,
            Unit=PHYSICAL_QUANTITIES.VolumeUnit.MetreSquared)))

PROCESS.StoringFluids = CONCRETE_CLASS(
    superTypes=[PROCESS.Storing]
    )

PROCESS.StoringFluids.Level = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=250.,
            Unit=PHYSICAL_QUANTITIES.LengthUnit.Centimetre)))

PROCESS.StoringInPressureVessel = CONCRETE_CLASS(
    superTypes=[PROCESS.StoringFluids]
    )

PROCESS.StoringInTank = CONCRETE_CLASS(
    superTypes=[PROCESS.StoringFluids]
    )

PROCESS.StoringSolids = CONCRETE_CLASS(
    superTypes=[PROCESS.Storing]
    )

PROCESS.StoringInSilo = CONCRETE_CLASS(
    superTypes=[PROCESS.StoringSolids]
    )

PROCESS.StoringElectricalEnergy = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.StoringElectricalEnergy.ChargeCapacity = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.EnergyUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=300.,
            Unit=PHYSICAL_QUANTITIES.EnergyUnit.Kilojoule)))

PROCESS.StoringElectricalEnergy.ChargeCurrent = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ElectricCurrentUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=12.,
            Unit=PHYSICAL_QUANTITIES.ElectricCurrentUnit.Ampere)))

PROCESS.StoringElectricalEnergy.DischargeCurrent = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ElectricCurrentUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=24.,
            Unit=PHYSICAL_QUANTITIES.ElectricCurrentUnit.Ampere)))

PROCESS.StoringElectricalEnergy.Voltage = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VoltageUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=18.,
            Unit=PHYSICAL_QUANTITIES.VoltageUnit.Volt)))

PROCESS.StoringInBattery = CONCRETE_CLASS(
    superTypes=[PROCESS.StoringElectricalEnergy]
    )


PROCESS.StoringThermalEnergy = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.SupplyingFluids = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.SupplyingFluids.Capacity = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=25.,
            Unit=PHYSICAL_QUANTITIES.MassUnit.Kilogram)))

PROCESS.SupplyingFluids.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=2.4,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.SupplyingElectricalEnergy = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.SupplyingElectricalEnergy.Efficiency = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PercentageUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=84.,
            Unit=PHYSICAL_QUANTITIES.PercentageUnit.Percent)))

PROCESS.SupplyingElectricalEnergy.Power = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=800.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.SupplyingElectricalEnergy.Voltage = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VoltageUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=230.,
            Unit=PHYSICAL_QUANTITIES.VoltageUnit.Volt)))

PROCESS.GeneratingACPower = CONCRETE_CLASS(
    superTypes=[PROCESS.SupplyingElectricalEnergy]
    )

# TODO: check if qualified
PROCESS.GeneratingACPower.Frequency = DATA_PROPERTY(
    type=PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.ElectricalFrequencyUnit}],
    lower=1,
    upper=1)

PROCESS.GeneratingCustom = CONCRETE_CLASS(
    superTypes=[PROCESS.SupplyingElectricalEnergy]
    )

PROCESS.GeneratingDCPower = CONCRETE_CLASS(
    superTypes=[PROCESS.SupplyingElectricalEnergy]
    )

PROCESS.GeneratingInFuelCell = CONCRETE_CLASS(
    superTypes=[PROCESS.SupplyingElectricalEnergy]
    )

PROCESS.GeneratingInFuelCell.FuelFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=12.2,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.SupplyingMechanicalEnergy = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.SupplyingMechanicalEnergy.Efficiency = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PercentageUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=72.,
            Unit=PHYSICAL_QUANTITIES.PercentageUnit.Percent)))

PROCESS.SupplyingMechanicalEnergy.RotationalFrequency = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.RotationalFrequencyUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=900.,
            Unit=PHYSICAL_QUANTITIES.RotationalFrequencyUnit.ReciprocalMinute)))

PROCESS.SupplyingMechanicalEnergy.ShaftPower = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=200.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.DrivingByEngine = CONCRETE_CLASS(
    superTypes=[PROCESS.SupplyingMechanicalEnergy]
    )

PROCESS.DrivingByEngine.FuelFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=18.5,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.DrivingByEngine.Method = DATA_PROPERTY(
    type=ENUMERATIONS.EngineDriveMethod,
    lower=1,
    upper=1)

PROCESS.DrivingByMotor = CONCRETE_CLASS(
    superTypes=[PROCESS.SupplyingMechanicalEnergy]
    )

PROCESS.DrivingByMotor.Method = DATA_PROPERTY(
    type=ENUMERATIONS.MotorDriveMethod,
    lower=1,
    upper=1)

PROCESS.DrivingByTurbine = CONCRETE_CLASS(
    superTypes=[PROCESS.SupplyingMechanicalEnergy]
    )

PROCESS.DrivingByTurbine.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=102.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.DrivingByTurbine.Method = DATA_PROPERTY(
    type=ENUMERATIONS.TurbineDriveMethod,
    lower=1,
    upper=1)

PROCESS.DrivingByTurbine.PressureDifference = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PressureAbsoluteUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=3.7,
            Unit=PHYSICAL_QUANTITIES.PressureAbsoluteUnit.Bar)))

PROCESS.SupplyingSolids = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.SupplyingSolids.Capacity = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=30.,
            Unit=PHYSICAL_QUANTITIES.MassUnit.Kilogram)))

PROCESS.SupplyingSolids.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=180.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.SupplyingThermalEnergy = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.SupplyingThermalEnergy.Area = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.AreaUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=700.,
            Unit=PHYSICAL_QUANTITIES.AreaUnit.CentimetreSquared)))

PROCESS.SupplyingThermalEnergy.Duty = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=60.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.SupplyingThermalEnergy.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=120.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.SupplyingThermalEnergy.HeatTransferCoefficient = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.HeatTransferCoefficientUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=45.,
            Unit=PHYSICAL_QUANTITIES.HeatTransferCoefficientUnit.KilowattPerMetreSquaredKelvin)))

PROCESS.SupplyingThermalEnergy.HeatTransferResistance = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.HeatTransferResistanceUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=0.000022,
            Unit=PHYSICAL_QUANTITIES.HeatTransferResistanceUnit.MetreSquaredKelvinPerWatt)))

PROCESS.SupplyingThermalEnergy.Method = DATA_PROPERTY(
    type=ENUMERATIONS.HeatExchangeMethod,
    lower=1,
    upper=1)

PROCESS.SupplyingThermalEnergy.SkinTemperature = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TemperatureUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=40.,
            Unit=PHYSICAL_QUANTITIES.TemperatureUnit.DegreeCelsius)))

PROCESS.SupplyingThermalEnergy.TemperatureDifference = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TemperatureUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=22.5,
            Unit=PHYSICAL_QUANTITIES.TemperatureUnit.Kelvin)))

PROCESS.Boiling = CONCRETE_CLASS(
    superTypes=[PROCESS.SupplyingThermalEnergy]
    )

PROCESS.Boiling.Efficiency = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PercentageUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=78.,
            Unit=PHYSICAL_QUANTITIES.PercentageUnit.Percent)))

PROCESS.GeneratingSteam = CONCRETE_CLASS(
    superTypes=[PROCESS.SupplyingThermalEnergy]
    )

PROCESS.HeatingElectrical = CONCRETE_CLASS(
    superTypes=[PROCESS.SupplyingThermalEnergy]
    )

PROCESS.HeatingElectrical.Current = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.ElectricCurrentUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=800.,
            Unit=PHYSICAL_QUANTITIES.ElectricCurrentUnit.Ampere)))

PROCESS.HeatingElectrical.Efficiency = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PercentageUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=92.,
            Unit=PHYSICAL_QUANTITIES.PercentageUnit.Percent)))

PROCESS.HeatingElectrical.Power = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=184.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.HeatingElectrical.Voltage = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VoltageUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=230.,
            Unit=PHYSICAL_QUANTITIES.VoltageUnit.Volt)))

PROCESS.HeatingInFurnace = CONCRETE_CLASS(
    superTypes=[PROCESS.SupplyingThermalEnergy]
    )

PROCESS.HeatingInFurnace.Efficiency = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PercentageUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=80.,
            Unit=PHYSICAL_QUANTITIES.PercentageUnit.Percent)))

PROCESS.HeatingInFurnace.FuelFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=12.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.TransportingElectricalEnergy = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.TransportingElectricalEnergy.Capacity = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=300.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.TransportingFluids = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.TransportingFluids.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=165.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.TransportingFluids.Length = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=24.,
            Unit=PHYSICAL_QUANTITIES.LengthUnit.Metre)))

PROCESS.TransportingFluids.PressureDifference = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PressureAbsoluteUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=3.8,
            Unit=PHYSICAL_QUANTITIES.PressureAbsoluteUnit.Bar)))

PROCESS.TransportingFluids.VolumeFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VolumeFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=20.,
            Unit=PHYSICAL_QUANTITIES.VolumeFlowRateUnit.LitrePerSecond)))

PROCESS.TransportingFluidsInChannel = CONCRETE_CLASS(
    superTypes=[PROCESS.TransportingFluids]
    )

PROCESS.TransportingFluidsInChannel.Depth = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=80.,
            Unit=PHYSICAL_QUANTITIES.LengthUnit.Centimetre)))

PROCESS.TransportingFluidsInChannel.Width = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=190.,
            Unit=PHYSICAL_QUANTITIES.LengthUnit.Centimetre)))

PROCESS.TransportingFluidsInHose = CONCRETE_CLASS(
    superTypes=[PROCESS.TransportingFluids]
    )

PROCESS.TransportingFluidsInHose.Diameter = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=7.5,
            Unit=PHYSICAL_QUANTITIES.LengthUnit.Centimetre)))

PROCESS.TransportingFluidsInPipe = CONCRETE_CLASS(
    superTypes=[PROCESS.TransportingFluids]
    )

PROCESS.TransportingFluidsInPipe.Diameter = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=12.,
            Unit=PHYSICAL_QUANTITIES.LengthUnit.Centimetre)))

PROCESS.TransportingSolids = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStep]
    )

PROCESS.TransportingSolids.Flow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=300.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.TransportingSolidsContinuously = CONCRETE_CLASS(
    superTypes=[PROCESS.TransportingSolids]
    )

PROCESS.TransportingSolidsContinuously.Power = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=30.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.TransportingSolidsContinuously.Velocity = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VelocityUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=2.,
            Unit=PHYSICAL_QUANTITIES.VelocityUnit.MetrePerSecond)))

PROCESS.TransportingSolidsDiscontinuously = CONCRETE_CLASS(
    superTypes=[PROCESS.TransportingSolids]
    )

PROCESS.TransportingSolidsDiscontinuously.BatchSize = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=12.,
            Unit=PHYSICAL_QUANTITIES.MassUnit.Kilogram)))

#--------------------
#   ProcessStepDetail
#--------------------

PROCESS.ProcessStepDetail = ABSTRACT_CLASS()

PROCESS.ProcessStepDetail.Description = DATA_PROPERTY(
    type=DATA_TYPES.MultiLanguageString,
    lower=1,
    upper=1)

PROCESS.ProcessStepDetail.Identifier = DATA_PROPERTY(
    type=BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.ProcessStepDetail.Label = DATA_PROPERTY(
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=1,
    upper=1)

PROCESS.ProcessStepDetail.Pressure = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PressureAbsoluteUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=2.2,
            Unit=PHYSICAL_QUANTITIES.PressureAbsoluteUnit.Bar)))

PROCESS.ProcessStepDetail.Temperature = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TemperatureUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=76.,
            Unit=PHYSICAL_QUANTITIES.TemperatureUnit.DegreeCelsius)))

#-----------------------------
#   ProcessStepDetail subtypes
#-----------------------------

PROCESS.Agitating = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStepDetail],
    rdls=['http://data.15926.org/rdl/RDS9697022'],
    description='''
        This :sp:element:`~Process.Process.ProcessStepDetail` provides shear forces to liquids in
        another process, with the purpose of mixing, increasing heat transfer rates or increasing
        mass transfer rates.'''    
    )

PROCESS.Agitating.RotationalFrequency = COMPOSITION_PROPERTY(
    description='''
        The rotational frequency of the <OWNER>.''',
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.RotationalFrequencyUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=120.,
            Unit=PHYSICAL_QUANTITIES.RotationalFrequencyUnit.ReciprocalMinute)))

PROCESS.Agitating.ShaftPower = COMPOSITION_PROPERTY(
    description='''
        The shaft power demand of the <OWNER>.''',
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=80.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.ContactingInPacking = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStepDetail]
    )

PROCESS.ContactingInPacking.Height = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=12.4,
            Unit=PHYSICAL_QUANTITIES.LengthUnit.Centimetre)))

PROCESS.ContactingInPacking.NumberOfTheoreticalStages = DATA_PROPERTY(
    type=BUILTIN.Integer,
    lower=1,
    upper=1)

PROCESS.ContactingOnTray = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStepDetail]
    )

PROCESS.ContactingOnTray.Number = DATA_PROPERTY(
    type=BUILTIN.Integer,
    lower=1,
    upper=1)

PROCESS.ContactingOnTray.Role = DATA_PROPERTY(
    type=ENUMERATIONS.TrayRole,
    lower=1,
    upper=1)

PROCESS.SupplyingThermalEnergyWithBurner = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessStepDetail]
    )

PROCESS.SupplyingThermalEnergyWithBurner.Duty = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PowerUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=65.,
            Unit=PHYSICAL_QUANTITIES.PowerUnit.Kilowatt)))

PROCESS.SupplyingThermalEnergyWithBurner.FuelConsumption = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=18.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

#---------
#   Stream
#---------

PROCESS.Stream = CONCRETE_CLASS(
    superTypes=[PROCESS.ProcessConnection]
    )

PROCESS.Stream.MassFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=45.,
            Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour)))

PROCESS.Stream.MaterialStateReference = REFERENCE_PROPERTY(
    type=PROCESS.MaterialState,
    lower=0,
    upper=1,
    # TODO check multiplicities
    oppositeLower=0,
    oppositeUpper=None)

PROCESS.Stream.MaterialTemplateReference = REFERENCE_PROPERTY(
    type=PROCESS.MaterialTemplate,
    lower=0,
    upper=1,
    # TODO check multiplicities
    oppositeLower=0,
    oppositeUpper=None)

PROCESS.Stream.Pressure = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.PressureAbsoluteUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=3.,
            Unit=PHYSICAL_QUANTITIES.PressureAbsoluteUnit.Bar)))

PROCESS.Stream.Temperature = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.TemperatureUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=52.,
            Unit=PHYSICAL_QUANTITIES.TemperatureUnit.DegreeCelsius)))

PROCESS.Stream.VolumeFlow = COMPOSITION_PROPERTY(
    type=Core.QualifiedValue[{
        'Type': BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
            {'UnitType': PHYSICAL_QUANTITIES.VolumeFlowRateUnit}]}],
    lower=0,
    upper=None,
    exampleValue=Core.QualifiedValue(
        Value=PHYSICAL_QUANTITIES.PhysicalQuantity(
            Value=2.4,
            Unit=PHYSICAL_QUANTITIES.VolumeFlowRateUnit.LitrePerSecond)))









