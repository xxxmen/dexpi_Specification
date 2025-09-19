Core = MODEL(name='Core')
DATA_TYPES = Core.DataTypes
PHYSICAL_QUANTITIES = Core.PhysicalQuantities

Plant = MODEL(name='Plant')
PLANT_ENUMS = Plant.Enumerations
INSTRUMENTATION = Plant.Instrumentation
PIPING = Plant.Piping
PLANT_STRUCTURE = Plant.PlantStructure

#TODO: description
EQUIPMENT = Plant.Equipment = PACKAGE()
PLANT_TEMPLATES = TEMPLATE_MODEL(name='PlantTemplates')




###################
#   BASIC EQUIPMENT
###################

#----------
#   Chamber
#----------

EQUIPMENT.Chamber = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=JORD_RDL.CHAMBER,
    templates=[
        PLANT_TEMPLATES.Height,
        PLANT_TEMPLATES.InsideDiameter,
        PLANT_TEMPLATES.Length,
        PLANT_TEMPLATES.LowerLimitDesignPressure,
        PLANT_TEMPLATES.LowerLimitDesignTemperature,
        PLANT_TEMPLATES.MaterialOfConstructionCode,
        PLANT_TEMPLATES.NominalDiameter,
        PLANT_TEMPLATES.NominalDiameterTypeRepresentation,
        #TODO: example subtagname 'Chamber1'
        PLANT_TEMPLATES.SubTagName,
        PLANT_TEMPLATES.UpperLimitDesignPressure,
        PLANT_TEMPLATES.UpperLimitDesignTemperature,
        PLANT_TEMPLATES.Width])

EQUIPMENT.Chamber.ChamberDescription = DATA_PROPERTY(
    rdl=DEXPI_RDL.CHAMBER_DESCRIPTION_ASSIGNMENT_CLASS,
    description=r'''
        The description of the <OWNER>.
    ''',
    type=DATA_TYPES.MultiLanguageString,
    lower=0,
    upper=1,
    exampleValue=DATA_TYPES.MultiLanguageString(
        SingleLanguageStrings=[
            DATA_TYPES.SingleLanguageString(
                Language='en',
                Value='jacket chamber')]))

EQUIPMENT.Chamber.ChamberFunction = DATA_PROPERTY(
    rdl=DEXPI_RDL.CHAMBER_FUNCTION_SPECIALIZATION,
    description=r'''
        A specialization indicating the function of the <OWNER>.
    ''',
    type=PLANT_ENUMS.ChamberFunctionClassification,
    lower=0,
    upper=1,
    exampleValue=PLANT_ENUMS.ChamberFunctionClassification.Heating)

EQUIPMENT.Chamber.ChamberFunctionRepresentation = DATA_PROPERTY(
    rdl=DEXPI_RDL.CHAMBER_FUNCTION_ASSIGNMENT_CLASS,
    description=r'''
        A short textual description of the function of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='cooling')

#---------------
#   ChamberOwner
#---------------

EQUIPMENT.ChamberOwner = ABSTRACT_CLASS(
    description=r'''
        An object that can have chambers.
    ''')

EQUIPMENT.ChamberOwner.Chambers = COMPOSITION_PROPERTY(
    description=r'''
        The :sp:element:`Chambers <!Plant.Equipment.Chamber>` of the <!OWNER>.
    ''',
    type=EQUIPMENT.Chamber,
    lower=0,
    upper=None)

#---------
#   Nozzle
#---------

EQUIPMENT.Nozzle = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject,
                INSTRUMENTATION.ActuatingElectricalLocation,
                INSTRUMENTATION.SensingLocation,
                PIPING.PipingNodeOwner,
                PIPING.PipingSourceItem,
                PIPING.PipingTargetItem],
    rdl=JORD_RDL.NOZZLE,
    description=r'''
        A projecting short piece of pipe that is attached to another (hollow) body.
    ''',
    templates=[
        #TODO: example 'N2'
        PLANT_TEMPLATES.SubTagName])

EQUIPMENT.Nozzle.NominalPressureNumericalValueRepresentation = DATA_PROPERTY(
    rdl=DEXPI_RDL.NOMINAL_PRESSURE_NUMERICAL_VALUE_REPRESENTATION_ASSIGNMENT_CLASS,
    description=r'''
        A readable representation of the numerical value of the nominal
        pressure of the <OWNER>, without any type or unit of measure.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='40')

EQUIPMENT.Nozzle.NominalPressureRepresentation = DATA_PROPERTY(
    rdl=DEXPI_RDL.NOMINAL_PRESSURE_REPRESENTATION_ASSIGNMENT_CLASS,
    description=r'''
        A readable representation of the nominal pressure of the <OWNER>. It normally contains
        a numerical value and a type or unit of measure.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='PN 40')

EQUIPMENT.Nozzle.NominalPressureStandard = DATA_PROPERTY(
    rdl=DEXPI_RDL.NOMINAL_PRESSURE_STANDARD_SPECIALIZATION,
    description=r'''
        The nominal pressure of the <OWNER>, given as a reference to a
        nominal pressure standard and value.
    ''',
    type=PLANT_ENUMS.NominalPressureStandardClassification,
    lower=0,
    upper=1,
    exampleValue=PLANT_ENUMS.NominalPressureStandardClassification.En1333Pn40Artefact)

EQUIPMENT.Nozzle.NominalPressureTypeRepresentation = DATA_PROPERTY(
    rdl=DEXPI_RDL.NOMINAL_PRESSURE_TYPE_REPRESENTATION_ASSIGNMENT_CLASS,
    description=r'''
        A readable representation of the type or unit of measure of the nominal pressure of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='PN')

EQUIPMENT.Nozzle.Chamber = REFERENCE_PROPERTY(
    description=r'''
        The :sp:element:`~Plant.Equipment.Chamber` at which the <!OWNER> is located, if
        applicable. The :sp:element:`!~Plant.Equipment.Chamber` must be a component of the same object
        as the :sp:element:`!~Plant.Equipment.Nozzle`.
    ''',
    type=EQUIPMENT.Chamber,
    lower=0,
    upper=1,
    oppositeLower=0,
    oppositeUpper=None)

EQUIPMENT.AccessNozzle = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Nozzle],
    rdl=DEXPI_RDL.ACCESS_NOZZLE,
    description=r'''
        A :sp:element:`~Plant.Equipment.Nozzle` intended to enable or facilitate access to the interior of its owner.
        This comprises especially inspection holes like manholes, handholes, and sight holes (for equipment); see
        :sp:element:`~Plant.Piping.SightGlass` for piping components.
    ''')

EQUIPMENT.InstrumentNozzle = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Nozzle],
    rdl=JORD_RDL.INSTRUMENT_NOZZLE,
    description=r'''
        A :sp:element:`~Plant.Equipment.Nozzle` intended for connecting an instrument
        (from
        `<http://data.posccaesar.org/rdl/RDS431675630>`_).
    ''')

EQUIPMENT.ProcessNozzle = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Nozzle],
    rdl=JORD_RDL.PROCESS_NOZZLE,
    description=r'''
        A :sp:element:`~Plant.Equipment.Nozzle` intended to enable transfer of process material
        (from
        `<http://data.posccaesar.org/rdl/RDS4316825252>`_).
    ''')

#--------------
#   NozzleOwner
#--------------

EQUIPMENT.NozzleOwner = ABSTRACT_CLASS(
    description=r'''
        An object that can have nozzles.
    ''')

EQUIPMENT.NozzleOwner.Nozzles = COMPOSITION_PROPERTY(
    description=r'''
        The nozzles of the <!OWNER>.
    ''',
    type=EQUIPMENT.Nozzle,
    lower=0,
    upper=None)

#------------------
#   TaggedPlantItem
#------------------

EQUIPMENT.TaggedPlantItem = ABSTRACT_CLASS(
    superTypes=[Core.ConceptualObject,
                PLANT_STRUCTURE.TechnicalItem],
    description=r'''
        A fully tagged item in a plant.
    ''')

EQUIPMENT.TaggedPlantItem.TagName = DATA_PROPERTY(
    rdl=DEXPI_RDL.TAG_NAME_ASSIGNMENT_CLASS,
    description=r'''
        The tag number of the <OWNER>. See also <OWNER.TagNamePrefix>,
        <OWNER.TagNameSequenceNumber>, and <OWNER.TagNameSuffix>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='P4714-A')

EQUIPMENT.TaggedPlantItem.TagNamePrefix = DATA_PROPERTY(
    rdl=DEXPI_RDL.TAG_NAME_PREFIX_ASSIGNMENT_CLASS,
    description=r'''
        The prefix part of the tag number of the <OWNER>. For example, the
        prefix of the tag number "P4714-A" is "P". The prefix often indicates
        the type of the equipment item, e.g., "P" can indicate a pump. See also
        <OWNER.TagName>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='P')

EQUIPMENT.TaggedPlantItem.TagNameSequenceNumber = DATA_PROPERTY(
    rdl=DEXPI_RDL.TAG_NAME_SEQUENCE_NUMBER_ASSIGNMENT_CLASS,
    description=r'''
        The sequence number part of the tag number of the <OWNER>. For example,
        the sequence number of the tag number "P4714-A" is "4714".
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='4714')

EQUIPMENT.TaggedPlantItem.TagNameSuffix = DATA_PROPERTY(
    rdl=DEXPI_RDL.TAG_NAME_SUFFIX_ASSIGNMENT_CLASS,
    description=r'''
        The suffix part of the tag number of an <OWNER> item. For example, the
        suffix of the tag number "P4714-A" is "A".
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='A')

EQUIPMENT.TransmissionDriver = ABSTRACT_CLASS(
    description=r'''
        A Driver applied to drive :sp:element:`TransmissionSystems <Plant.Equipment.TransmissionSystem>`.
    ''')

EQUIPMENT.TransmissionSystem = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject,
                EQUIPMENT.TransmissionDriver],
    rdl=JORD_RDL.TRANSMISSION_SYSTEM,
    description=r'''
        A rotating equipment system that can transmit mechanical power from its
        :sp:element:`~Plant.Equipment.TransmissionSystem.Driver` to driven :sp:element:`~Plant.Equipment.Equipment`
        by means of an assembly of transmission components and auxiliaries.
    ''',
    templates=[PLANT_TEMPLATES.SubTagName])

EQUIPMENT.TransmissionSystem.Driver = REFERENCE_PROPERTY(
    description=r'''
        The :sp:element:`~Plant.Equipment.TransmissionDriver` that drives the <!OWNER>.
    ''',
    type=EQUIPMENT.TransmissionDriver,
    lower=0,
    upper=1,
    oppositeLower=0,
    oppositeUpper=1)

EQUIPMENT.TransmissionSystem.GearBoxes = COMPOSITION_PROPERTY(
    description=r'''
        The gear boxes that are components of the <!OWNER>.
    ''',
    type=EQUIPMENT.GearBox,
    lower=0,
    upper=None)

EQUIPMENT.GearBox = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=JORD_RDL.GEARBOX,
    description=r'''
        An artefact that consists of a gear casing with an arrangement of two or
        more gear-wheels transmitting rotating motion from the input shaft to
        the output shaft.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignInletPower,
        PLANT_TEMPLATES.DesignInletRotationalFrequency,
        PLANT_TEMPLATES.DesignOutletPower,
        PLANT_TEMPLATES.SubTagName])

EQUIPMENT.GearBox.DesignOutletRotationalFrequency = DATA_PROPERTY(
    rdl=DEXPI_RDL.DESIGN_OUTLET_ROTATIONAL_FREQUENCY,
    description='''
        The outlet rotational frequency for which the <OWNER> is designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.RotationalFrequencyUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=840,
        Unit=PHYSICAL_QUANTITIES.RotationalFrequencyUnit.ReciprocalMinute))

#------------
#   Equipment
#------------

EQUIPMENT.Equipment = ABSTRACT_CLASS(
    superTypes=[EQUIPMENT.ChamberOwner,
                EQUIPMENT.NozzleOwner,
                EQUIPMENT.TaggedPlantItem,
                EQUIPMENT.TransmissionDriver],
    # TODO: Description? What about tagged plant item?
    description=r'''
        An apparatus or machine.
    ''')

EQUIPMENT.Equipment.DrivingTransmissionSystem = REFERENCE_PROPERTY(
    description=r'''
        The :sp:element:`~Plant.Equipment.TransmissionSystem` that drives the <!OWNER>.
        If given, it must be among the :sp:element:`~Plant.Equipment.Equipment.TransmissionSystems`
        of the same <!OWNER>.
    ''',
    type=EQUIPMENT.TransmissionSystem,
    lower=0,
    upper=1,
    oppositeLower=0,
    oppositeUpper=1)

EQUIPMENT.Equipment.DryingChambers = COMPOSITION_PROPERTY(
    description=r'''
        The DryingChambers of the <!OWNER>.
    ''',
    type=EQUIPMENT.DryingChamber,
    lower=0,
    upper=None)

EQUIPMENT.Equipment.EquipmentDescription = DATA_PROPERTY(
    rdl=JORD_RDL.EQUIPMENT_DESCRIPTION_ASSIGNMENT_CLASS,
    description=r'''
        A short description of the <OWNER> in natural language.
    ''',
    type=DATA_TYPES.MultiLanguageString,
    lower=0,
    upper=1,
    exampleValue=DATA_TYPES.MultiLanguageString(
        SingleLanguageStrings=[
            DATA_TYPES.SingleLanguageString(
                Language='de',
                Value='Prozessgaskühler'),
            DATA_TYPES.SingleLanguageString(
                Language='en',
                Value='process gas cooler')]))

EQUIPMENT.Equipment.Motors = COMPOSITION_PROPERTY(
    description=r'''
        The motors that are components of the <!OWNER>.
    ''',
    type=EQUIPMENT.MotorAsComponent,
    lower=0,
    upper=None)

EQUIPMENT.Equipment.Mounts = COMPOSITION_PROPERTY(
    description=r'''
        The :sp:element:`Mounts <Plant.Equipment.Mount>` that are attached to the <!OWNER>.
    ''',
    type=EQUIPMENT.Mount,
    lower=0,
    upper=None)

EQUIPMENT.Equipment.SprayNozzles = COMPOSITION_PROPERTY(
    description=r'''
        The :sp:element:`SprayNozzles <!Plant.Equipment.SprayNozzle>` of the <!OWNER>.
    ''',
    type=EQUIPMENT.SprayNozzle,
    lower=0,
    upper=None)

EQUIPMENT.Equipment.TransmissionSystems = COMPOSITION_PROPERTY(
    description=r'''
        The :sp:name:`TransmissionSystems` that are components of the <!OWNER>.
    ''',
    type=EQUIPMENT.TransmissionSystem,
    lower=0,
    upper=None)

EQUIPMENT.Equipment.Vents = COMPOSITION_PROPERTY(
    description=r'''
        The :sp:name:`EquipmentVents` that are components of the <!OWNER>.
    ''',
    type=EQUIPMENT.EquipmentVent,
    lower=0,
    upper=None)




########################
#   EQUIPMENT COMPONENTS
########################

#----------------
#   AgitatorRotor
#----------------

EQUIPMENT.AgitatorRotor = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=DEXPI_RDL.AGITATOR_ROTOR,
    description=r'''
        The machine component that is the rotating portion of an
        :sp:element:`~Plant.Equipment.Agitator`.
    ''',
    templates=[
        PLANT_TEMPLATES.Chamber,
        PLANT_TEMPLATES.Diameter,
        PLANT_TEMPLATES.MaterialOfConstructionCode])

EQUIPMENT.AgitatorRotor.LengthToMountingFlange = DATA_PROPERTY(
    rdl=DEXPI_RDL.LENGTH_TO_MOUNTING_FLANGE,
    description='''
        The length to the mounting flange of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=80,
        Unit=PHYSICAL_QUANTITIES.LengthUnit.Centimetre))

EQUIPMENT.AgitatorRotor.RotorType = DATA_PROPERTY(
    rdl=DEXPI_RDL.ROTOR_TYPE_ASSIGNMENT_CLASS,
    description=r'''
        The rotor type of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='xy1')

#-----------------------------
#   ColumnInternalsArrangement
#-----------------------------

EQUIPMENT.ColumnInternalsArrangement = ABSTRACT_CLASS(
    superTypes=[Core.ConceptualObject],
    description=r'''
        The internals of a column, e.g., trays or packings.
    ''')

EQUIPMENT.ColumnPackingsArrangement = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.ColumnInternalsArrangement],
    rdl=DEXPI_RDL.COLUMN_PACKINGS_ARRANGEMENT,
    description=r'''
        The packings of a column.
    ''',
    templates=[
        PLANT_TEMPLATES.Height,
        PLANT_TEMPLATES.MaterialOfConstructionCode])

EQUIPMENT.ColumnPackingsArrangement.NumberOfPackings = DATA_PROPERTY(
    rdl=DEXPI_RDL.NUMBER_OF_PACKINGS,
    description=r'''
        The number of packings in the <OWNER>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.Integer,
    lower=0,
    upper=1,
    exampleValue=300)

EQUIPMENT.ColumnPackingsArrangement.PackingType = DATA_PROPERTY(
    rdl=DEXPI_RDL.PACKING_TYPE_ASSIGNMENT_CLASS,
    description=r'''
        The type of the packings in the <OWNER>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='rings')

#----------------
#   ColumnSection
#----------------

EQUIPMENT.ColumnSection = ABSTRACT_CLASS(
    superTypes=[Core.ConceptualObject],
    description=r'''
        A column section.
    ''',
    templates=[
        PLANT_TEMPLATES.Height,
        PLANT_TEMPLATES.InsideDiameter])

EQUIPMENT.ColumnSection.Internals = COMPOSITION_PROPERTY(
    description=r'''
        The :sp:element:`~Plant.Equipment.ColumnInternalsArrangement` of the <!OWNER>.
    ''',
    type=EQUIPMENT.ColumnInternalsArrangement,
    lower=0,
    upper=1)

EQUIPMENT.ColumnTraysArrangement = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.ColumnInternalsArrangement],
    rdl=DEXPI_RDL.COLUMN_TRAYS_ARRANGEMENT,
    description=r'''
        The trays of a column.
    ''',
    templates=[PLANT_TEMPLATES.MaterialOfConstructionCode])

EQUIPMENT.ColumnTraysArrangement.NumberOfTrays = DATA_PROPERTY(
    rdl=DEXPI_RDL.NUMBER_OF_TRAYS,
    description=r'''
        The number of trays in the <OWNER>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.Integer,
    lower=0,
    upper=1,
    exampleValue=16)

EQUIPMENT.ColumnTraysArrangement.TrayType = DATA_PROPERTY(
    rdl=DEXPI_RDL.TRAY_TYPE_ASSIGNMENT_CLASS,
    description=r'''
        The type of the trays in the <OWNER>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='sieve trays')

EQUIPMENT.TaggedColumnSection = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.ColumnSection,
                EQUIPMENT.TaggedPlantItem],
    rdl=DEXPI_RDL.COLUMN_SECTION,
    description=r'''
        A fully tagged column section.
    ''')

EQUIPMENT.SubTaggedColumnSection = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.ColumnSection],
    rdl=DEXPI_RDL.COLUMN_SECTION,
    description=r'''
        A sub tagged column section.
    ''',
    templates=[
        #TODO: example 'Section1'
        PLANT_TEMPLATES.SubTagName])

EQUIPMENT.Displacer = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=DEXPI_RDL.DISPLACER,
    description=r'''
        An object that has the purpose of displacing a fluid.
    ''',
    templates=[
        PLANT_TEMPLATES.Chamber,
        PLANT_TEMPLATES.MaterialOfConstructionCode,
        PLANT_TEMPLATES.StageIdentifier])

EQUIPMENT.Displacer.VolumePerStroke = DATA_PROPERTY(
    rdl=JORD_RDL.VOLUME_PER_STROKE,
    description='''
        The volume per stroke of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.VolumeUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=80,
        Unit=PHYSICAL_QUANTITIES.VolumeUnit.CentimetreCubed))

#-------------
#   FilterUnit
#-------------

EQUIPMENT.FilterUnit = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=DEXPI_RDL.FILTER_UNIT,
    description=r'''
        The filtering unit as part of a filter.
    ''',
    templates=[
        PLANT_TEMPLATES.Chamber,
        PLANT_TEMPLATES.Efficiency,
        PLANT_TEMPLATES.MaterialOfConstructionCode,
        PLANT_TEMPLATES.UpperLimitPermeableParticleDiameter])

EQUIPMENT.FilterUnit.FilterArea = DATA_PROPERTY(
    rdl=DEXPI_RDL.FILTER_AREA,
    description='''
        The filter area of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.AreaUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=6,
        Unit=PHYSICAL_QUANTITIES.AreaUnit.MetreSquared))

# TODO: check name
EQUIPMENT.FilterUnit.LowerLimitAllowableSolidsConcentration = DATA_PROPERTY(
    rdl=DEXPI_RDL.LOWER_LIMIT_ALLOWABLE_SOLIDS_CONCENTRATION,
    description='''
        The lower limit for the concentration for solids.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.PercentageUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=10,
        Unit=PHYSICAL_QUANTITIES.PercentageUnit.Percent))

EQUIPMENT.FilterUnit.LowerLimitPermeableParticleDiameter = DATA_PROPERTY(
    rdl=DEXPI_RDL.LOWER_LIMIT_PERMEABLE_PARTICLE_DIAMETER,
    description='''
        The lower limit for the particle size.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=50,
        Unit=PHYSICAL_QUANTITIES.LengthUnit.Micrometre))

EQUIPMENT.FilterUnit.NumberOfFilterElements = DATA_PROPERTY(
    rdl=DEXPI_RDL.NUMBER_OF_FILTER_ELEMENTS,
    description=r'''
        The number of filter elements in the <OWNER>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.Integer,
    lower=0,
    upper=1,
    exampleValue=36)

# TODO: check name
EQUIPMENT.FilterUnit.UpperLimitAllowableSolidsConcentration = DATA_PROPERTY(
    rdl=DEXPI_RDL.UPPER_LIMIT_ALLOWABLE_SOLIDS_CONCENTRATION,
    description='''
        The upper limit for the concentration for solids.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.PercentageUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=30,
        Unit=PHYSICAL_QUANTITIES.PercentageUnit.Percent))

#---------------------
#   HeatExchangerRotor
#---------------------

EQUIPMENT.HeatExchangerRotor = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=DEXPI_RDL.HEAT_EXCHANGER_ROTOR,
    description=r'''
        A rotor as a component of a :sp:element:`~Plant.Equipment.HeatExchanger`.
    ''',
    templates=[
        PLANT_TEMPLATES.Chamber,
        PLANT_TEMPLATES.MaterialOfConstructionCode])

EQUIPMENT.Impeller = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=JORD_RDL.IMPELLER,
    description=r'''
        An energy converter component that is an assembly of rotating vanes
        within an enclosure which is used to impart energy to or derive energy
        from a fluid through dynamic force (from
        `<http://data.posccaesar.org/rdl/RDS414539>`_).
    ''',
    templates=[
        PLANT_TEMPLATES.Chamber,
        PLANT_TEMPLATES.Diameter,
        PLANT_TEMPLATES.MaterialOfConstructionCode,
        PLANT_TEMPLATES.StageIdentifier])

#------------------------
#   MixingElementAssembly
#------------------------

EQUIPMENT.MixingElementAssembly = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=DEXPI_RDL.MIXING_ELEMENT_ASSEMBLY,
    description=r'''
        Assembly of mixing elements as part of a mixer.
    ''',
    templates=[
        PLANT_TEMPLATES.Chamber,
        PLANT_TEMPLATES.MaterialOfConstructionCode])

EQUIPMENT.MixingElementAssembly.NumberOfMixingElements = DATA_PROPERTY(
    rdl=DEXPI_RDL.NUMBER_OF_MIXING_ELEMENTS,
    description=r'''
        The number of mixing elements in the <OWNER>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.Integer,
    lower=0,
    upper=1,
    exampleValue=5)

EQUIPMENT.Mount = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject,
                INSTRUMENTATION.SensingLocation],
    rdl=DEXPI_RDL.MOUNT,
    description=r'''
        An object that is capable of supporting something that is mounted on it.''',
    details=r'''        
        A mount is attached to a piece of :sp:element:`~Plant.Equipment.Equipment`
        and can explicitly be used as a :sp:element:`~Plant.Instrumentation.SensingLocation`.
    ''',
    templates=[
        PLANT_TEMPLATES.SubTagName])

EQUIPMENT.Mount.MountedObject = REFERENCE_PROPERTY(
    description=r'''
        The object that is mounted.
    ''',
    type=INSTRUMENTATION.MeasuringElement,
    lower=0,
    upper=1,
    oppositeLower=0,
    oppositeUpper=1)

#-------------
#   TubeBundle
#-------------

EQUIPMENT.TubeBundle = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=JORD_RDL.TUBE_BUNDLE,
    templates=[PLANT_TEMPLATES.Chamber])

EQUIPMENT.TubeBundle.NumberOfTubes = DATA_PROPERTY(
    rdl=JORD_RDL.NUMBER_OF_TUBES,
    description=r'''
        The number of tubes of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.Integer,
    lower=0,
    upper=1,
    exampleValue=36)

EQUIPMENT.TubeBundle.TubeLength = DATA_PROPERTY(
    rdl=JORD_RDL.TUBE_LENGTH,
    description='''
        The length of the tubes of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=2200,
        Unit=PHYSICAL_QUANTITIES.LengthUnit.Millimetre))

EQUIPMENT.TubeBundle.TubeMaterialOfConstructionCode = DATA_PROPERTY(
    rdl=DEXPI_RDL.TUBE_MATERIAL_OF_CONSTRUCTION_CODE_ASSIGNMENT_CLASS,
    description=r'''
        A code that gives the material of construction of the tubes of the
        <OWNER>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='1.4306')

EQUIPMENT.TubeBundle.TubeNominalDiameterNumericalValueRepresentation = DATA_PROPERTY(
    rdl=DEXPI_RDL.TUBE_NOMINAL_DIAMETER_NUMERICAL_VALUE_REPRESENTATION_ASSIGNMENT_CLASS,
    description=r'''
        A readable representation of the numerical value of the nominal diameter
        of the tubes.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='25')

EQUIPMENT.TubeBundle.TubeNominalDiameterRepresentation = DATA_PROPERTY(
    rdl=DEXPI_RDL.TUBE_NOMINAL_DIAMETER_REPRESENTATION_ASSIGNMENT_CLASS,
    description=r'''
        A readable representation of the nominal diameter of the tubes.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='DN 25')

EQUIPMENT.TubeBundle.TubeNominalDiameterStandard = DATA_PROPERTY(
    rdl=DEXPI_RDL.TUBE_NOMINAL_DIAMETER_STANDARD_SPECIALIZATION,
    description=r'''
        The nominal diameter of the tubes, given as a reference to a nominal
        diameter standard and value.
    ''',
    type=PLANT_ENUMS.NominalDiameterStandardClassification,
    lower=0,
    upper=1,
    exampleValue=PLANT_ENUMS.NominalDiameterStandardClassification.Din2448ObjectDn25)

EQUIPMENT.TubeBundle.TubeNominalDiameterTypeRepresentation = DATA_PROPERTY(
    rdl=DEXPI_RDL.TUBE_NOMINAL_DIAMETER_TYPE_REPRESENTATION_ASSIGNMENT_CLASS,
    description=r'''
        A readable representation of the type of the nominal diameter of the
        tubes.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='DN')




################################
#   EQUIPMENT TYPES AND SUBTYPES
################################

EQUIPMENT.Agitator = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.AGITATOR,
    description=r'''
        An Agitator is a dynamic mixer that stirs or shakes fluids by reaction
        force from moving vanes.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower])

EQUIPMENT.Agitator.Rotor = COMPOSITION_PROPERTY(
    description=r'''
        The rotor of the <!OWNER>.
    ''',
    type=EQUIPMENT.AgitatorRotor,
    lower=0,
    upper=1)

#------------
#   01 Vessel
#------------

EQUIPMENT.Vessel = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.VESSEL,
    description=r'''
        A container intended for storage and/or processing of fluids or
        solids.
    ''',
    templates=[
        #TODO: check name NominalCapacity(Volume)
        PLANT_TEMPLATES.NominalCapacityVolume])

EQUIPMENT.Vessel.ColumnSections = REFERENCE_PROPERTY(
    description=r'''
        The column sections of the <!OWNER>, if applicable.
    ''',
    type=EQUIPMENT.TaggedColumnSection,
    lower=0,
    upper=None,
    oppositeLower=0,
    oppositeUpper=1)

EQUIPMENT.Vessel.Agitator = REFERENCE_PROPERTY(
    description=r'''
        The :sp:element:`~Plant.Equipment.Agitator` of the <!OWNER>, if applicable.
    ''',
    type=EQUIPMENT.Agitator,
    lower=0,
    upper=1,
    oppositeLower=0,
    oppositeUpper=1)

#------------------------------
#   01 Vessel -> PressureVessel
#------------------------------

EQUIPMENT.PressureVessel = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Vessel],
    rdl=JORD_RDL.PRESSURE_VESSEL,
    templates=[PLANT_TEMPLATES.CylinderLength])

#--------------------
#   01 Vessel -> Silo
#--------------------

EQUIPMENT.Silo = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Vessel],
    rdl=JORD_RDL.SILO,
    description=r'''
        A :sp:element:`~Plant.Equipment.Vessel` with a conical shape that is intended to store
        solids in bulk (from
        `<http://data.15926.org/rdl/RDS1022399>`_).
    ''')

#--------------------
#   01 Vessel -> Tank
#--------------------

EQUIPMENT.Tank = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Vessel],
    rdl=JORD_RDL.TANK,
    templates=[PLANT_TEMPLATES.CylinderLength])

#--------------------
#    02 ProcessColumn
#--------------------

EQUIPMENT.ProcessColumn = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.PROCESS_COLUMN,
    templates=[PLANT_TEMPLATES.NominalCapacityVolume])

EQUIPMENT.ProcessColumn.ColumnSections = COMPOSITION_PROPERTY(
    description=r'''
        The column sections of the <!OWNER>.
    ''',
    type=EQUIPMENT.SubTaggedColumnSection,
    lower=0,
    upper=None)

#--------------------
#    03 HeatExchanger
#--------------------

EQUIPMENT.HeatExchanger = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.HEAT_EXCHANGER,
    description=r'''
        An apparatus or machine that has the capability of heat exchanging (from
        `<http://data.15926.org/rdl/RDS304199>`_).
    ''',
    templates=[
        PLANT_TEMPLATES.DesignHeatFlowRate,
        PLANT_TEMPLATES.DesignHeatTransferArea,
        PLANT_TEMPLATES.DesignHeatTransferCoefficient])

EQUIPMENT.HeatExchanger.Agitator = REFERENCE_PROPERTY(
    description=r'''
        The :sp:element:`~Plant.Equipment.Agitator` of the <!OWNER>, if applicable.
    ''',
    type=EQUIPMENT.Agitator,
    lower=0,
    upper=1,
    oppositeLower=0,
    oppositeUpper=1)

#----------------------------------------
#    03 HeatExchanger -> AirCoolingSystem
#----------------------------------------

EQUIPMENT.AirCoolingSystem = CONCRETE_CLASS(
    description=AUTO,
    superTypes=[EQUIPMENT.HeatExchanger],
    rdl=JORD_RDL.AIR_COOLING_SYSTEM,
    templates=[
        PLANT_TEMPLATES.DesignPower,
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower])

EQUIPMENT.AirCoolingSystem.Rotor = COMPOSITION_PROPERTY(
    description=r'''
        The rotor of the <!OWNER>.
    ''',
    type=EQUIPMENT.HeatExchangerRotor,
    lower=0,
    upper=1)

#------------------------------------------
#    03 HeatExchanger -> PlateHeatExchanger
#------------------------------------------

EQUIPMENT.PlateHeatExchanger = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.HeatExchanger],
    rdl=DEXPI_RDL.PLATE_HEAT_EXCHANGER,
    description=r'''
        A heat exchanger that uses metal plates to transfer heat between two fluids.
    ''',
    templates=[PLANT_TEMPLATES.NumberOfPlates])

EQUIPMENT.PlateHeatExchanger.PlateHeight = DATA_PROPERTY(
    rdl=DEXPI_RDL.PLATE_HEIGHT,
    description='''
        The height of the plates in the <OWNER>.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=850,
        Unit=PHYSICAL_QUANTITIES.LengthUnit.Millimetre))

EQUIPMENT.PlateHeatExchanger.PlateWidth = DATA_PROPERTY(
    rdl=DEXPI_RDL.PLATE_WIDTH,
    description='''
        The width of the plates in the <OWNER>.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=1100,
        Unit=PHYSICAL_QUANTITIES.LengthUnit.Millimetre))

#-------------------------------------------
#    03 HeatExchanger -> SpiralHeatExchanger
#-------------------------------------------

EQUIPMENT.SpiralHeatExchanger = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.HeatExchanger],
    rdl=DEXPI_RDL.SPIRAL_HEAT_EXCHANGER,
    description=r'''
        A :sp:element:`~Plant.Equipment.HeatExchanger` in which a pair of plates is formed into a
        spiral.
    ''')

#------------------------------------------
#    03 HeatExchanger -> ThinFilmEvaporator
#------------------------------------------

EQUIPMENT.ThinFilmEvaporator = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.HeatExchanger],
    rdl=DEXPI_RDL.THIN_FILM_EVAPORATOR,
    description=r'''
        A :sp:element:`~Plant.Equipment.HeatExchanger` and evaporator for the purification of
        temperature-sensitive products by evaporation, where a thin film of the
        liquid product on the inner side of a vertical evaporation pipe is
        generated by a rotating wiper system.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignPower,
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower])

EQUIPMENT.ThinFilmEvaporator.Rotor = COMPOSITION_PROPERTY(
    description=r'''
        The rotor of the <!OWNER>.
    ''',
    type=EQUIPMENT.HeatExchangerRotor,
    lower=0,
    upper=1)

#--------------------------------------------
#    03 HeatExchanger -> TubularHeatExchanger
#--------------------------------------------

EQUIPMENT.TubularHeatExchanger = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.HeatExchanger],
    rdl=JORD_RDL.TUBULAR_HEAT_EXCHANGER,
    templates=[PLANT_TEMPLATES.TemaStandardType,
               PLANT_TEMPLATES.TubeBundle])

#-------------
#    04 Heater
#-------------

EQUIPMENT.Heater = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.HEATER,
    description=r'''
        An apparatus or machine that has the capability of heating.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignHeatFlowRate,
        PLANT_TEMPLATES.DesignMassFlowRate,
        PLANT_TEMPLATES.DesignVolumeFlowRate])

EQUIPMENT.Heater.DesignOutletPressure = DATA_PROPERTY(
    rdl=JORD_RDL.OUTLET_DESIGN_PRESSURE,
    description='''
        The outlet pressure for which the <OWNER> is designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.PressureGaugeUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=-0.5,
        Unit=PHYSICAL_QUANTITIES.PressureGaugeUnit.Bar))

EQUIPMENT.Heater.DesignOutletTemperature = DATA_PROPERTY(
    rdl=JORD_RDL.OUTLET_DESIGN_TEMPERATURE,
    description='''
        The outlet temperature for which the <OWNER> is designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.TemperatureUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=-45,
        Unit=PHYSICAL_QUANTITIES.TemperatureUnit.DegreeCelsius))

#-----------------------
#    04 Heater -> Boiler
#-----------------------

EQUIPMENT.Boiler = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Heater],
    rdl=JORD_RDL.BOILER,
    description=r'''
        A :sp:element:`~Plant.Equipment.Heater` that brings a liquid to its boiling point.
    ''')

EQUIPMENT.Furnace = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Heater],
    rdl=JORD_RDL.FURNACE,
    description=AUTO)

EQUIPMENT.SteamGenerator = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Heater],
    rdl=JORD_RDL.STEAM_GENERATOR,
    description=AUTO)

#-------------
#    04 Burner
#-------------

EQUIPMENT.Burner = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.BURNER,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignPower])

#-------------------------------
#    04 Heater -> ElectricHeater
#-------------------------------

EQUIPMENT.ElectricHeater = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Heater],
    rdl=JORD_RDL.ELECTRIC_HEATER,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignHeatTransferArea,
        PLANT_TEMPLATES.DesignHeatTransferCoefficient,
        PLANT_TEMPLATES.DesignPower,
        PLANT_TEMPLATES.TubeBundle])

#----------------------
#    04 WasteGasEmitter
#----------------------

EQUIPMENT.WasteGasEmitter = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=DEXPI_RDL.WASTE_GAS_EMITTER,
    description=r'''
        A physical object that is intended to release/emit waste gas from the
        process.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignVolumeFlowRate])

EQUIPMENT.Chimney = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.WasteGasEmitter],
    rdl=DEXPI_RDL.CHIMNEY,
    description=r'''
        A :sp:element:`~Plant.Equipment.WasteGasEmitter` that is intended to transport waste gas
        to a high location in the atmosphere.
    ''')

EQUIPMENT.Flare = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.WasteGasEmitter],
    rdl=DEXPI_RDL.FLARE,
    description=r'''
        An artefact and waste gas emitter that is intended to burn waste gas in
        secure distance from the plant or platform.
    ''')

#-------------
#    06 Filter
#-------------

EQUIPMENT.Filter = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.FILTER,
    description=r'''
        An apparatus or machine that is capable of filtering (from
        `<http://data.15926.org/rdl/RDS300689>`_).
    ''')

#-----------------------------
#    06 Filter -> LiquidFilter
#-----------------------------

EQUIPMENT.LiquidFilter = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Filter],
    rdl=DEXPI_RDL.LIQUID_FILTER,
    description=r'''
        A filter that is specifically designed to filter a liquid.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignCapacityVolumeFlowRate,
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower,
        PLANT_TEMPLATES.FilterUnit,
        PLANT_TEMPLATES.UpperLimitAllowableDesignPressureDrop])

#--------------------------
#    06 Filter -> GasFilter
#--------------------------

EQUIPMENT.GasFilter = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Filter],
    rdl=JORD_RDL.GAS_FILTER,
    description=r'''
        A filter that is specifically designed to filter a gas.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignCapacityVolumeFlowRate,
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower,
        PLANT_TEMPLATES.FilterUnit,
        PLANT_TEMPLATES.UpperLimitAllowableDesignPressureDrop])

#------------
#    12 Mixer
#------------

EQUIPMENT.Mixer = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=DEXPI_RDL.MIXER,
    description=r'''
        An apparatus or machine that has the capability of mixing (from
        `<http://data.15926.org/rdl/RDS222370>`_).
    ''')

EQUIPMENT.Mixer.MixingElementAssemblies = COMPOSITION_PROPERTY(
    description=r'''
        The mixing element assemblies of the <!OWNER>, if applicable.
    ''',
    type=EQUIPMENT.MixingElementAssembly,
    lower=0,
    upper=None)

#---------------------------
#    12 Mixer -> StaticMixer
#---------------------------

EQUIPMENT.StaticMixer = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Mixer],
    rdl=JORD_RDL.STATIC_MIXER,
    description=r'''
        A physical object that is intended to mix fluid by means of diverging
        the flow with static obstacles or by increasing locally the velocity.
    ''',
    templates=[
        PLANT_TEMPLATES.UpperLimitAllowableDesignPressureDrop])

#---------------------------
#    12 Mixer -> RotaryMixer
#---------------------------

EQUIPMENT.RotaryMixer = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Mixer],
    rdl=DEXPI_RDL.ROTARY_MIXER,
    description=r'''
        A :sp:element:`~Plant.Equipment.Mixer` machine that mixes by means of rotating components.
    ''',
    templates=[
        PLANT_TEMPLATES.UpperLimitAllowableDesignPressureDrop,
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower])

#-----------------------
#    12 Mixer -> Kneader
#-----------------------

EQUIPMENT.Kneader = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Mixer],
    rdl=DEXPI_RDL.KNEADER,
    description=r'''
        A machine that is capable of mixing and working into a uniform mass by,
        or as if by, folding, pressing, and stretching.
    ''',
    templates=[
        PLANT_TEMPLATES.UpperLimitAllowableDesignPressureDrop,
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower])

#-----------
#    15 Pump
#-----------

EQUIPMENT.Pump = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.PUMP,
    description=r'''
        A machine that is capable of pumping but may require parts and
        subsystems for that capability.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignVolumeFlowRate,
        PLANT_TEMPLATES.DifferentialPressure])

EQUIPMENT.Pump.DesignPressureHead = DATA_PROPERTY(
    rdl=DEXPI_RDL.DESIGN_PRESSURE_HEAD,
    description='''
        The pressure head for which the <OWNER> is designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=40,
        Unit=PHYSICAL_QUANTITIES.LengthUnit.Metre))

#------------------------------
#    15 Pump -> CentrifugalPump
#------------------------------

EQUIPMENT.CentrifugalPump = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Pump],
    rdl=JORD_RDL.CENTRIFUGAL_PUMP,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower,
        PLANT_TEMPLATES.Impellers])

#-------------------------
#    15 Pump -> RotaryPump
#-------------------------

EQUIPMENT.RotaryPump = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Pump],
    rdl=JORD_RDL.ROTARY_PUMP,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower,
        PLANT_TEMPLATES.Displacers])

#--------------------------------
#    15 Pump -> ReciprocatingPump
#--------------------------------

EQUIPMENT.ReciprocatingPump = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Pump],
    rdl=JORD_RDL.RECIPROCATING_PUMP,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower,
        PLANT_TEMPLATES.Displacers])

#--------------------------
#    15 Pump -> EjectorPump
#--------------------------

EQUIPMENT.EjectorPump = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Pump],
    rdl=JORD_RDL.EJECTOR_PUMP,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignCapacityMotiveFluid])

#-----------------
#    16 Compressor
#-----------------

EQUIPMENT.Compressor = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.COMPRESSOR,
    description=r'''
        A machine that has the capability of compressing a gas.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignVolumeFlowRate,
        PLANT_TEMPLATES.DifferentialPressure])

#-------------------------------
#    16 Compressor -> AirEjector
#-------------------------------

EQUIPMENT.AirEjector = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Compressor],
    rdl=JORD_RDL.AIR_EJECTOR,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignCapacityMotiveFluid,
        PLANT_TEMPLATES.Impellers])

#------------------------------------
#    16 Compressor -> AxialCompressor
#------------------------------------

EQUIPMENT.AxialCompressor = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Compressor],
    rdl=JORD_RDL.AXIAL_COMPRESSOR,
    description=r'''
        A :sp:element:`~Plant.Equipment.Compressor` in which the gas is accelerated by the action
        of a bladed rotor and where the main flow is along the rotation axis of
        the rotor.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower,
        PLANT_TEMPLATES.Impellers])

#------------------------------------------
#    16 Compressor -> CentrifugalCompressor
#------------------------------------------

EQUIPMENT.CentrifugalCompressor = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Compressor],
    rdl=JORD_RDL.CENTRIFUGAL_COMPRESSOR,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower,
        PLANT_TEMPLATES.Impellers])

#--------------------------------------------
#    16 Compressor -> ReciprocatingCompressor
#--------------------------------------------

EQUIPMENT.ReciprocatingCompressor = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Compressor],
    rdl=JORD_RDL.RECIPROCATING_COMPRESSOR,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower,
        PLANT_TEMPLATES.Displacers])

#-------------------------------------
#    16 Compressor -> RotaryCompressor
#-------------------------------------

EQUIPMENT.RotaryCompressor = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Compressor],
    rdl=JORD_RDL.ROTARY_COMPRESSOR,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower,
        PLANT_TEMPLATES.Displacers])

#--------------------------------
#    18 TransportConveyingLifting
#--------------------------------

EQUIPMENT.StationaryTransportSystem = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=DEXPI_RDL.STATIONARY_TRANSPORT_SYSTEM,
    description=r'''
        A transport system that is intended to transport, store or load/unload
        material and that, as a whole, remains in one place.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignPower])

EQUIPMENT.Conveyor = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.StationaryTransportSystem],
    rdl=JORD_RDL.CONVEYOR,
    description=r'''
        A machine that is capable of conveying material.
    ''',
    templates=[
        PLANT_TEMPLATES.ConveyingDistance,
        PLANT_TEMPLATES.DesignCapacityMassFlowRate,
        PLANT_TEMPLATES.DesignRotationalSpeed])

EQUIPMENT.Conveyor.ConveyorType = DATA_PROPERTY(
    rdl=DEXPI_RDL.CONVEYOR_TYPE_ASSIGNMENT_CLASS,
    description=r'''
        The type of the conveyor.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='Chain Conveyor')

EQUIPMENT.Lift = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.StationaryTransportSystem],
    rdl=JORD_RDL.LIFT,
    description=r'''
        A :sp:element:`~Plant.Equipment.StationaryTransportSystem` for transporting persons or
        things from one level to another (from
        `<http://data.posccaesar.org/rdl/RDS13601120>`_).
    ''',
    templates=[
        PLANT_TEMPLATES.UpperLimitLoadCapacity,
        PLANT_TEMPLATES.UpperLimitVolumeCapacity])

EQUIPMENT.Lift.DischargeHead = DATA_PROPERTY(
    rdl=DEXPI_RDL.DISCHARGE_HEAD,
    description='''
        The length of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=2,
        Unit=PHYSICAL_QUANTITIES.LengthUnit.Metre))

EQUIPMENT.LoadingUnloadingSystem = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.StationaryTransportSystem],
    #TODO: rdl
    #rdl=getattr(JORD, 'LOADING_-_UNLOADING_SYSTEM'),
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.UpperLimitDischargeHead,
        PLANT_TEMPLATES.UpperLimitLoadCapacity])

EQUIPMENT.LoadingUnloadingSystem.UpperLimitConveyingDistance = DATA_PROPERTY(
    rdl=DEXPI_RDL.UPPER_LIMIT_CONVEYING_DISTANCE,
    description='''
        The upper limit for the conveying distance of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=37,
        Unit=PHYSICAL_QUANTITIES.LengthUnit.Centimetre))

#-------------------------
#    MobileTransportSystem
#-------------------------

EQUIPMENT.MobileTransportSystem = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=DEXPI_RDL.MOBILE_TRANSPORT_SYSTEM,
    description=r'''
        A mobile system that is intended to transport, store or load/unload
        material.
    ''',
    templates=[
        PLANT_TEMPLATES.UpperLimitLoadCapacity,
        PLANT_TEMPLATES.UpperLimitVolumeCapacity])

#------------------------------------------
#    MobileTransportSystem -> ForkliftTruck
#------------------------------------------

EQUIPMENT.ForkliftTruck = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.MobileTransportSystem],
    rdl=JORD_RDL.FORKLIFT_TRUCK,
    description=r'''
        A :sp:element:`~Plant.Equipment.MobileTransportSystem` and vehicle with power operated
        prongs that can be raised and lowered by will, for loading, transporting
        and unloading goods (from
        `<http://data.15926.org/rdl/RDS11590075>`_).
    ''',
    templates=[
        PLANT_TEMPLATES.UpperLimitDischargeHead])

#---------------------------------------
#    MobileTransportSystem -> RailWaggon
#---------------------------------------

EQUIPMENT.RailWaggon = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.MobileTransportSystem],
    rdl=JORD_RDL.RAIL_WAGGON,
    description=r'''
        A non self driving vehicle and mobile transport system intended to ride on rails.
    ''')

#---------------------------------
#    MobileTransportSystem -> Ship
#---------------------------------

EQUIPMENT.Ship = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.MobileTransportSystem],
    rdl=JORD_RDL.SHIP,
    description=r'''
        A watercraft and :sp:element:`~Plant.Equipment.MobileTransportSystem` that is a sea-going
        vessel of considerable size.
    ''')

#--------------------------------------
#    MobileTransportSystem -> Container
#--------------------------------------

EQUIPMENT.TransportableContainer = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.MobileTransportSystem],
    rdl=JORD_RDL.TRANSPORTABLE_CONTAINER,
    description=AUTO)

#----------------------------------
#    MobileTransportSystem -> Truck
#----------------------------------

EQUIPMENT.Truck = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.MobileTransportSystem],
    rdl=JORD_RDL.TRUCK,
    description=AUTO)

#-------------------
#    PackagingSystem
#-------------------

EQUIPMENT.PackagingSystem = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=DEXPI_RDL.PACKAGING_SYSTEM,
    description=r'''
        A system that is intended for the preparation of goods for transport,
        warehousing, logistics, sale, and end use (from
        `<http://data.15926.org/rdl/RDS2228725>`_).
    ''',
    templates=[
        PLANT_TEMPLATES.DesignCapacityMassFlowRate,
        PLANT_TEMPLATES.DesignPower])

EQUIPMENT.PackagingSystem.DesignCapacityPackagingUnits = DATA_PROPERTY(
    rdl=DEXPI_RDL.DESIGN_CAPACITY_PACKAGING_UNITS,
    description='''
        The capacity for the number of packaging units per time for which the
        <OWNER> is designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.NumberPerTimeIntervalUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=140,
        Unit=PHYSICAL_QUANTITIES.NumberPerTimeIntervalUnit.ReciprocalSecond))

EQUIPMENT.PackagingSystem.PackagingSystemType = DATA_PROPERTY(
    rdl=DEXPI_RDL.PACKAGING_SYSTEM_TYPE_ASSIGNMENT_CLASS,
    description=r'''
        The packaging system type of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='Automated Packaging.')

#----------
#    Feeder
#----------

EQUIPMENT.Feeder = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.FEEDER,
    description=r'''
        A closed fluid transporter that is a gathering line tied into a trunk
        line (from
        `<http://data.15926.org/rdl/RDS300644>`_).
    ''',
    templates=[
        PLANT_TEMPLATES.DesignMassFlowRate,
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower])

EQUIPMENT.Feeder.UpperLimitDesignParticleSize = DATA_PROPERTY(
    rdl=DEXPI_RDL.UPPER_LIMIT_DESIGN_PARTICLE_SIZE,
    description='''
        The upper limit for the particle size for which the <OWNER> is
        designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=47,
        Unit=PHYSICAL_QUANTITIES.LengthUnit.Micrometre))

#---------------
#    SprayNozzle
#---------------

EQUIPMENT.SprayNozzle = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=JORD_RDL.SPRAY_NOZZLE,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.Chamber,
         PLANT_TEMPLATES.DesignVolumeFlowRate,
        #TODO: example 'SprayNozzle1'
        PLANT_TEMPLATES.SubTagName])

#-------------
#    BlowerFan
#-------------

EQUIPMENT.Blower = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.BLOWER,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignDifferentialPressure,
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower,
        PLANT_TEMPLATES.DesignVolumeFlowRate])

EQUIPMENT.Fan = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.FAN,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignDifferentialPressure,
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower,
        PLANT_TEMPLATES.DesignVolumeFlowRate])

#----------------------------
#    BlowerFan -> AxialBlower
#----------------------------

EQUIPMENT.AxialBlower = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Blower],
    rdl=JORD_RDL.AXIAL_BLOWER,
    description=AUTO,
    templates=[PLANT_TEMPLATES.Impellers])

#----------------------------------
#    BlowerFan -> CentrifugalBlower
#----------------------------------

EQUIPMENT.CentrifugalBlower = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Blower],
    rdl=JORD_RDL.CENTRIFUGAL_BLOWER,
    description=r'''
        A blower in which one ore more impellers accelerate the flow and where
        the main flow through the impeller is radial.
    ''',
    templates=[PLANT_TEMPLATES.Impellers])

#-------------------------
#    BlowerFan -> AxialFan
#-------------------------

EQUIPMENT.AxialFan = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Fan],
    rdl=JORD_RDL.AXIAL_FAN,
    description=AUTO,
    templates=[PLANT_TEMPLATES.Impellers])

#--------------------------
#    BlowerFan -> RadialFan
#--------------------------

EQUIPMENT.RadialFan = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Fan],
    rdl=JORD_RDL.RADIAL_FAN,
    description=AUTO,
    templates=[PLANT_TEMPLATES.Impellers])

#---------
#    Screw
#---------

EQUIPMENT.Screw = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=JORD_RDL.SCREW,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.Diameter,
        PLANT_TEMPLATES.MaterialOfConstructionCode,
        PLANT_TEMPLATES.StageIdentifier])

#------------
#    Extruder
#------------

EQUIPMENT.Extruder = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.EXTRUDER,
    description=r'''
        A machine that has the capability of extruding (from
        `<http://data.15926.org/rdl/RDS394044551>`_).
    ''',
    templates=[
        PLANT_TEMPLATES.DesignMassFlowRate,
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower])

#---------------------------------
#    Extruder -> Rotating Extruder
#---------------------------------

EQUIPMENT.RotatingExtruder = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Extruder],
    rdl=JORD_RDL.AUGER_EXTRUDER,
    description=AUTO)

EQUIPMENT.RotatingExtruder.Screws = COMPOSITION_PROPERTY(
    description=r'''
        The screws of the <!OWNER>.
    ''',
    type=EQUIPMENT.Screw,
    lower=0,
    upper=None)

#--------------------------------------
#    Extruder -> Reciprocating Extruder
#--------------------------------------

EQUIPMENT.ReciprocatingExtruder = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Extruder],
    rdl=JORD_RDL.PISTON_EXTRUDER,
    description=AUTO,
    templates=[PLANT_TEMPLATES.Displacers])

#----------------
#    Agglomerator
#----------------

EQUIPMENT.Agglomerator = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=DEXPI_RDL.AGGLOMERATOR,
    description=r'''
        A machine that is capable of agglomerating. It is usually vertically
        aligned.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignMassFlowRate,
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower,
        PLANT_TEMPLATES.DesignVolumeFlowRate])

EQUIPMENT.Agglomerator.DesignLiquidFeedMassFlowRate = DATA_PROPERTY(
    rdl=DEXPI_RDL.DESIGN_LIQUID_FEED_MASS_FLOW_RATE,
    description='''
        The liquid feed mass flow rate for which the <OWNER> is designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=240,
        Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour))

EQUIPMENT.Agglomerator.DesignSolidFeedMassFlowRate = DATA_PROPERTY(
    rdl=DEXPI_RDL.DESIGN_SOLID_FEED_MASS_FLOW_RATE,
    description='''
        The solid feed mass flow rate for which the <OWNER> is designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=220,
        Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour))

#----------------------
#    Briquetting Roller
#----------------------

EQUIPMENT.BriquettingRoller = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=DEXPI_RDL.BRIQUETTING_ROLLER,
    description=r'''
        An element of an :sp:element:`~Plant.Equipment.Agglomerator` that compresses bulk material
        into briquettes.
    ''',
    templates=[
        PLANT_TEMPLATES.Diameter,
        PLANT_TEMPLATES.MaterialOfConstructionCode,
        PLANT_TEMPLATES.StageIdentifier])

#-------------------------------------------------
#    Agglomerator -> Rotating Pressure Agglomerator
#-------------------------------------------------

EQUIPMENT.RotatingPressureAgglomerator = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Agglomerator],
    rdl=DEXPI_RDL.ROTATING_PRESSURE_AGGLOMERATOR,
    description=r'''
        An :sp:element:`~Plant.Equipment.Agglomerator` which uses briquetting rollers to produce pressure
        and to form material.
    ''',
    templates=[
        PLANT_TEMPLATES.LowerLimitDesignPressingForce,
        PLANT_TEMPLATES.UpperLimitDesignPressingForce])

EQUIPMENT.RotatingPressureAgglomerator.BriquettingRollers = COMPOSITION_PROPERTY(
    description=r'''
        The briquetting rollers of the <!OWNER>.
    ''',
    type=EQUIPMENT.BriquettingRoller,
    lower=0,
    upper=None)

#-------------------------------------------------------
#    Agglomerator -> Reciprocating Pressure Agglomerator
#-------------------------------------------------------

EQUIPMENT.ReciprocatingPressureAgglomerator = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Agglomerator],
    rdl=DEXPI_RDL.RECIPROCATING_PRESSURE_AGGLOMERATOR,
    description=r'''
        An :sp:element:`~Plant.Equipment.Agglomerator` which uses pistons to produce pressure and to form material
        (from
        `<http://data.15926.org/rdl/RDS2228720>`_).
    ''',
    templates=[
        PLANT_TEMPLATES.Displacers,
        PLANT_TEMPLATES.LowerLimitDesignPressingForce,
        PLANT_TEMPLATES.UpperLimitDesignPressingForce])

#-------------------
#    Pelletizer Disc
#-------------------

EQUIPMENT.PelletizerDisc = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=DEXPI_RDL.PELLETING_DISC,
    description=r'''
        A rotating disc as a component of an :sp:element:`~Plant.Equipment.Agglomerator`.
    ''',
    templates=[
        PLANT_TEMPLATES.Diameter,
        PLANT_TEMPLATES.MaterialOfConstructionCode])

#------------------------------------------------
#    Agglomerator -> Rotating Growth Agglomerator
#------------------------------------------------

EQUIPMENT.RotatingGrowthAgglomerator = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Agglomerator],
    rdl=DEXPI_RDL.ROTATING_GROWTH_AGGLOMERATOR,
    description=r'''
        An :sp:element:`~Plant.Equipment.Agglomerator` which uses a pelletizer disc to produce pellets.
    ''')

EQUIPMENT.RotatingGrowthAgglomerator.PelletizerDisc = COMPOSITION_PROPERTY(
    description=r'''
        The pelletizing disc of the <!OWNER>.
    ''',
    type=EQUIPMENT.PelletizerDisc,
    lower=0,
    upper=1)

#--------
#    Mill
#--------

EQUIPMENT.Mill = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.MILL,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignCapacityMassFlowRate,
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower])

EQUIPMENT.Mill.LowerLimitDesignOutputParticleSize = DATA_PROPERTY(
    rdl=DEXPI_RDL.LOWER_LIMIT_DESIGN_OUTPUT_PARTICLE_SIZE,
    description='''
        The lower limit for the output particle size for which the <OWNER> is
        designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=7,
        Unit=PHYSICAL_QUANTITIES.LengthUnit.Micrometre))

EQUIPMENT.Mill.UpperLimitDesignInputParticleSize = DATA_PROPERTY(
    rdl=DEXPI_RDL.UPPER_LIMIT_DESIGN_INPUT_PARTICLE_SIZE,
    description='''
        The upper limit for the input particle size for which the <OWNER> is
        designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=47,
        Unit=PHYSICAL_QUANTITIES.LengthUnit.Micrometre))

EQUIPMENT.Mill.UpperLimitDesignOutputParticleSize = DATA_PROPERTY(
    rdl=DEXPI_RDL.UPPER_LIMIT_DESIGN_OUTPUT_PARTICLE_SIZE,
    description='''
        The upper limit for the output particle size for which the <OWNER> is
        designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=47,
        Unit=PHYSICAL_QUANTITIES.LengthUnit.Micrometre))
        
#-----------
#    Crusher
#-----------

EQUIPMENT.Crusher = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Mill],
    rdl=JORD_RDL.CRUSHER,
    description=AUTO)

EQUIPMENT.Crusher.CrusherElements = COMPOSITION_PROPERTY(
    description=r'''
        The crusher elements of the <!OWNER>.
    ''',
    type=EQUIPMENT.CrusherElement,
    lower=0,
    upper=None)

#----------------
#    Crusher Unit
#----------------

EQUIPMENT.CrusherElement = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=DEXPI_RDL.CRUSHER_UNIT,
    description=r'''
        A functional component of a :sp:element:`~Plant.Equipment.Crusher`.
    ''',
    templates=[
        PLANT_TEMPLATES.MaterialOfConstructionCode,
        PLANT_TEMPLATES.StageIdentifier])

EQUIPMENT.CrusherElement.CrusherElementType = DATA_PROPERTY(
    rdl=DEXPI_RDL.CRUSHER_ELEMENT_TYPE_ASSIGNMENT_CLASS,
    description=r'''
        The type of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='Cone Crusher')

#-------------------------
#    Mill -> Grinding Mill
#-------------------------

EQUIPMENT.Grinder = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Mill],
    rdl=DEXPI_RDL.GRINDER,
    description=r'''
        A :sp:element:`~Plant.Equipment.Mill` that has the capability of grinding.
    ''')

EQUIPMENT.Grinder.GrindingElements = COMPOSITION_PROPERTY(
    description=r'''
        The grinding elements of the <!OWNER>.
    ''',
    type=EQUIPMENT.GrindingElement,
    lower=0,
    upper=None)

#----------------------
#    Grinding Mill Unit
#----------------------

EQUIPMENT.GrindingElement = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=DEXPI_RDL.GRINDING_ELEMENT,
    description=r'''
        A functional component of a :sp:element:`~Plant.Equipment.Grinder`.
    ''',
    templates=[
        PLANT_TEMPLATES.MaterialOfConstructionCode,
        PLANT_TEMPLATES.StageIdentifier])

EQUIPMENT.GrindingElement.GrindingElementType = DATA_PROPERTY(
    rdl=DEXPI_RDL.GRINDING_ELEMENT_TYPE_ASSIGNMENT_CLASS,
    #TODO: check description; seems to be copied from crusher unit type
    description=r'''
        A code that gives the crusher unit type of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | BUILTIN.String,
    lower=0,
    upper=1,
    exampleValue='1.4306')

#--------------
#    Centrifuge
#--------------

EQUIPMENT.Centrifuge = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.CENTRIFUGE,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower,
        PLANT_TEMPLATES.DesignVolumeFlowRate])

#---------------------------
#    FilteringCentrifugeDrum
#---------------------------

EQUIPMENT.FilteringCentrifugeDrum = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=DEXPI_RDL.FILTERING_CENTRIFUGE_DRUM,
    description=r'''
        A drum being a component of a FilteringCentrifuge.
    ''',
    templates=[
        PLANT_TEMPLATES.Chamber,
        PLANT_TEMPLATES.Diameter,
        PLANT_TEMPLATES.MaterialOfConstructionCode])

#-----------------------
#    FilteringCentrifuge
#-----------------------

EQUIPMENT.FilteringCentrifuge = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Centrifuge],
    rdl=DEXPI_RDL.FILTERING_CENTRIFUGE,
    description=r'''
        A centrifuge intended to separate solids from liquids by centrifugal
        process based on particle size.
    ''')

EQUIPMENT.FilteringCentrifuge.FilteringCentrifugeDrum = COMPOSITION_PROPERTY(
    description=r'''
        The filtering centrifuge drum of the <!OWNER>.
    ''',
    type=EQUIPMENT.FilteringCentrifugeDrum,
    lower=0,
    upper=1)

EQUIPMENT.FilteringCentrifuge.MinimumParticleSize = DATA_PROPERTY(
    rdl=DEXPI_RDL.MINIMUM_PARTICLE_SIZE,
    description='''
        The minimum particle size of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=7,
        Unit=PHYSICAL_QUANTITIES.LengthUnit.Micrometre))

#------------------------
#    SedimentalCentrifuge
#------------------------

EQUIPMENT.SedimentalCentrifuge = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Centrifuge],
    rdl=DEXPI_RDL.SEDIMENTAL_CENTRIFUGE,
    description=r'''
        A centrifuge that is intended to separate solids from liquids by
        a centrifugal process based on different densities.
    ''',
    templates=[
        PLANT_TEMPLATES.Efficiency])

EQUIPMENT.SedimentalCentrifuge.SedimentalCentrifugeDrum = COMPOSITION_PROPERTY(
    description=r'''
        The sedimental centrifuge drum of the <!OWNER>.
    ''',
    type=EQUIPMENT.SedimentalCentrifugeDrum,
    lower=0,
    upper=1)

#----------------------------
#    SedimentalCentrifugeDrum
#----------------------------

EQUIPMENT.SedimentalCentrifugeDrum = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=DEXPI_RDL.SEDIMENTAL_CENTRIFUGE_DRUM,
    description=r'''
        A :sp:name:`SedimentalCentrifugeDrum` is a drum and a component of a
        :sp:element:`~Plant.Equipment.SedimentalCentrifuge`.
    ''',
    templates=[
        PLANT_TEMPLATES.Chamber,
        PLANT_TEMPLATES.Diameter,
        PLANT_TEMPLATES.MaterialOfConstructionCode])

#------------------
#    Drying Chamber
#------------------

EQUIPMENT.DryingChamber = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=DEXPI_RDL.DRYING_CHAMBER,
    description=r'''
        A device that is a chamber, fixed or portable, for drying used as a
        component of an apparatus or a machine.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignVolumeFlowRate,
        PLANT_TEMPLATES.MaterialOfConstructionCode,
        PLANT_TEMPLATES.SubTagName])

EQUIPMENT.DryingChamber.Chamber = REFERENCE_PROPERTY(
    description=r'''
        The :sp:element:`~Plant.Equipment.Chamber` in which the <!OWNER> is located, if
        applicable. The :sp:element:`!~Plant.Equipment.Chamber` must be a component of the same object
        as the <!OWNER>.
    ''',
    type=EQUIPMENT.Chamber,
    lower=0,
    upper=1,
    #TODO: check all chamber multiplicities
    oppositeLower=0,
    oppositeUpper=1)

#---------
#    Dryer
#---------

EQUIPMENT.Dryer = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.DRIER,
    description=r'''
        An object that has the capability of drying (from
        `<http://data.15926.org/rdl/RDS1066939451>`_).
    ''',
    templates=[
        PLANT_TEMPLATES.DesignMassFlowRate,
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower,
        PLANT_TEMPLATES.DesignVolumeFlowRate])

#-----------------------------
#    Dryer -> Convection Dryer
#-----------------------------

EQUIPMENT.ConvectionDryer = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Dryer],
    rdl=DEXPI_RDL.CONVECTION_DRYER,
    description=r'''
        A :sp:element:`~Plant.Equipment.Dryer` that dries a material by bringing it in contact
        with a drying gas.
    ''')

EQUIPMENT.ConvectionDryer.AirConsumption = DATA_PROPERTY(
    rdl=JORD_RDL.AIR_CONSUMPTION,
    description='''
        The consumed air flow of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.VolumeFlowRateUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=40,
        Unit=PHYSICAL_QUANTITIES.VolumeFlowRateUnit.MetreCubedPerHour))

#---------------------------------
#    Dryer -> Heated Surface Dryer
#---------------------------------

EQUIPMENT.HeatedSurfaceDryer = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Dryer],
    rdl=DEXPI_RDL.HEATED_SURFACE_DRYER,
    description=r'''
        A :sp:element:`~Plant.Equipment.Dryer` that dries a material by radiation and/or
        conduction caused by a heated surface (from
        `<http://data.15926.org/rdl/RDS2228449>`_).
    ''')

EQUIPMENT.HeatedSurfaceDryer.HeatedSurfaceArea = DATA_PROPERTY(
    rdl=DEXPI_RDL.HEATED_SURFACE_AREA,
    description='''
        The heated surface area of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.AreaUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=6,
        Unit=PHYSICAL_QUANTITIES.AreaUnit.MetreSquared))

#-------------
#    Separator
#-------------

EQUIPMENT.Separator = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.SEPARATOR,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignVolumeFlowRate,
        PLANT_TEMPLATES.Efficiency,
        PLANT_TEMPLATES.UpperLimitAllowableDesignPressureDrop])

#-------------------------------------
#    Separator -> Electrical Separator
#-------------------------------------

EQUIPMENT.ElectricalSeparator = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Separator],
    rdl=DEXPI_RDL.ELECTRICAL_SEPARATOR,
    description=r'''
        A separator that uses electromagnetic, magnetic or electrostatic
        forces to separate phases.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignPower])

#----------------------------------------
#    Separator -> Gravitational Separator
#----------------------------------------

EQUIPMENT.GravitationalSeparator = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Separator],
    rdl=JORD_RDL.GRAVITY_SEPARATOR,
    description=r'''
        A fluid separator that is based on the difference in specific gravity
        for the substances to be separated (from
        `<http://data.15926.org/rdl/RDS16042131>`_).
    ''',
    templates=[
        PLANT_TEMPLATES.DesignPower,
        PLANT_TEMPLATES.DesignRotationalSpeed])

#-------------------------------------
#    Separator -> Mechanical Separator
#-------------------------------------

EQUIPMENT.MechanicalSeparator = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Separator],
    rdl=JORD_RDL.MECHANICAL_SEPARATOR,
    description=r'''
        A fluid separator in which mechanical separation of fluids take place
        (from
        `<http://data.posccaesar.org/rdl/RDS279134>`_).
    ''',
    templates=[
        PLANT_TEMPLATES.DesignPower])

#------------------------------------
#    Separator -> Scrubbing Separator
#------------------------------------

EQUIPMENT.ScrubbingSeparator = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Separator],
    rdl=DEXPI_RDL.SCRUBBING_SEPARATOR,
    description=r'''
        A separator that is intended to clean gas by washing the gas flow
        with water or with another liquid entering at the top of the vessel.
    ''')

#-----------------
#    Cooling Tower
#-----------------

EQUIPMENT.CoolingTower = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.COOLING_TOWER,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignHeatFlowRate,
        PLANT_TEMPLATES.DesignVolumeFlowRate])

#-----------------------
#    Cooling Tower Rotor
#-----------------------

EQUIPMENT.CoolingTowerRotor = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=DEXPI_RDL.COOLING_TOWER_ROTOR,
    description=r'''
        A rotor of a cooling tower.
    ''',
    templates=[
        PLANT_TEMPLATES.Chamber,
        PLANT_TEMPLATES.Diameter,
        PLANT_TEMPLATES.MaterialOfConstructionCode])
#TODO: restriction for chamber

#---------------------
#    Dry Cooling Tower
#---------------------

EQUIPMENT.DryCoolingTower = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.CoolingTower],
    rdl=JORD_RDL.DRY_COOLING_TOWER,
    description=r'''
        A :sp:element:`~Plant.Equipment.CoolingTower` that is an indirect contact heat exchanger
        where, by full utilization of dry surface coil sections, no direct
        contact (and no evaporation) occurs between air and water; hence the
        water is cooled totally by sensible heat transfer
        (from `<http://data.15926.org/rdl/RDS14072386>`_).
        
 
    ''',
    templates=[
        PLANT_TEMPLATES.CoolingTowerRotor,
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower])

#----------------
#    Spray Cooler
#----------------

EQUIPMENT.SprayCooler = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.CoolingTower],
    rdl=DEXPI_RDL.SPRAY_COOLER,
    description=r'''
        A :sp:element:`~Plant.Equipment.CoolingTower` that is based on spraying a coolant on a
        heated surface to be cooled.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignSprayFlowRate])

#---------------------
#    Wet Cooling Tower
#---------------------

EQUIPMENT.WetCoolingTower = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.CoolingTower],
    rdl=JORD_RDL.WET_COOLING_TOWER,
    description=r'''
        A :sp:element:`~Plant.Equipment.CoolingTower` that derives its primary cooling effect from
        the evaporation that takes place when air and water are brought into
        direct contact.
    ''',
    templates=[
        PLANT_TEMPLATES.CoolingTowerRotor,
        PLANT_TEMPLATES.DesignRotationalSpeed,
        PLANT_TEMPLATES.DesignShaftPower,
        PLANT_TEMPLATES.DesignSprayFlowRate])

#------------------
#    Screening Unit
#------------------

EQUIPMENT.SieveElement = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject],
    rdl=DEXPI_RDL.SIEVE_ELEMENT,
    description=r'''
        A screening unit that is a component of a sieve.
    ''',
    templates=[
        PLANT_TEMPLATES.Chamber,
        PLANT_TEMPLATES.Efficiency,
        PLANT_TEMPLATES.MaterialOfConstructionCode,
        PLANT_TEMPLATES.StageIdentifier,
        PLANT_TEMPLATES.UpperLimitPermeableParticleDiameter])

EQUIPMENT.SieveElement.ScreeningArea = DATA_PROPERTY(
    rdl=DEXPI_RDL.SCREENING_AREA,
    description='''
        The filter area of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.AreaUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=6,
        Unit=PHYSICAL_QUANTITIES.AreaUnit.MetreSquared))

#--------------------
#    Screening Device
#--------------------

EQUIPMENT.Sieve = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=DEXPI_RDL.SIEVE,
    description=r'''
        A device that removes particles from a fluid when the fluid passes
        through or separates particles or molecules according to their size.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignMassFlowRate])

EQUIPMENT.Sieve.SieveElements = COMPOSITION_PROPERTY(
    description=r'''
        The sieve elements of the <!OWNER>.
    ''',
    type=EQUIPMENT.SieveElement,
    lower=0,
    upper=None)

#--------------------
#    Revolving Screen
#--------------------

EQUIPMENT.RevolvingSieve = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Sieve],
    rdl=DEXPI_RDL.REVOLVING_SIEVE,
    description=r'''
        A revolving sieve that intends to sift out finer from
        coarser parts.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignRotationalFrequency,
        PLANT_TEMPLATES.DesignShaftPower])

#---------------------
#    Stationary Screen
#---------------------

EQUIPMENT.StationarySieve = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Sieve],
    rdl=DEXPI_RDL.STATIONARY_SCREEN,
    description=r'''
        A :sp:element:`~Plant.Equipment.Sieve` consisting of rakes or sieves, that, during
        operation, remains in a fixed position (from
        `<http://data.15926.org/rdl/RDS2226669>`_).
    ''')

#--------------------
#    Vibrating Screen
#--------------------

EQUIPMENT.VibratingSieve = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Sieve],
    rdl=DEXPI_RDL.VIBRATING_SCREEN,
    description=r'''
        A :sp:element:`~Plant.Equipment.Sieve` where the product to be sieved is transported over
        the mesh by vibration of the latter (from
        `<http://data.15926.org/rdl/RDS2226670>`_).
    ''',
    templates=[
        PLANT_TEMPLATES.DesignPower])

#-----------
#    Weigher
#-----------

EQUIPMENT.Weigher = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=DEXPI_RDL.WEIGHER,
    description=r'''
        A functional object that is capable of weighing.
    ''',
    templates=[
        PLANT_TEMPLATES.DesignMassFlowRate,
        PLANT_TEMPLATES.DesignPower])

#-----------------
#    Batch Weigher
#-----------------

EQUIPMENT.BatchWeigher = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Weigher],
    rdl=DEXPI_RDL.BATCH_WEIGHER,
    description=r'''
        A :sp:element:`~Plant.Equipment.Weigher` that is operating in batch mode.
    ''')

EQUIPMENT.BatchWeigher.DesignCapacityWeighingQuantities = DATA_PROPERTY(
    rdl=DEXPI_RDL.DESIGN_CAPACITY_WEIGHING_QUANTITIES,
    description='''
        The capacity for the number of weighing quantities per time for which the
        <OWNER> is designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.NumberPerTimeIntervalUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=42,
        Unit=PHYSICAL_QUANTITIES.NumberPerTimeIntervalUnit.ReciprocalSecond))

EQUIPMENT.BatchWeigher.UpperLimitDesignLoad = DATA_PROPERTY(
    rdl=DEXPI_RDL.UPPER_LIMIT_DESIGN_LOAD,
    description='''
        The upper limit for the load for which the <OWNER> is designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.MassUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=900,
        Unit=PHYSICAL_QUANTITIES.MassUnit.Kilogram))

#----------------------
#    Continuous Weigher
#----------------------

EQUIPMENT.ContinuousWeigher = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Weigher],
    rdl=DEXPI_RDL.CONTINUOUS_WEIGHER,
    description=r'''
        A :sp:element:`~Plant.Equipment.Weigher` that weighs a mass flow rate in continuous mode.
    ''')

EQUIPMENT.ContinuousWeigher.BeltWidth = DATA_PROPERTY(
    rdl=DEXPI_RDL.BELT_WIDTH,
    description='''
        The belt width of the <OWNER>.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.LengthUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=180,
        Unit=PHYSICAL_QUANTITIES.LengthUnit.Centimetre))

#---------
#    Motor
#---------

EQUIPMENT.Motor = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.MOTOR,
    description=r'''
        A driver that is powered by electricity or internal combustion (from
        `<http://data.15926.org/rdl/RDS7191198>`_).
    ''',
    templates=[
        PLANT_TEMPLATES.NominalPower,
        PLANT_TEMPLATES.NominalRotationalFrequency])

EQUIPMENT.AlternatingCurrentMotor = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Motor],
    rdl=JORD_RDL.ALTERNATING_CURRENT_MOTOR,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.AlternatingCurrentFrequency,
        PLANT_TEMPLATES.NominalVoltage])

EQUIPMENT.CombustionEngine = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Motor],
    rdl=JORD_RDL.COMBUSTION_ENGINE,
    description=AUTO,
    templates=[PLANT_TEMPLATES.FuelType])

EQUIPMENT.DirectCurrentMotor = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Motor],
    rdl=JORD_RDL.DIRECT_CURRENT_MOTOR,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.NominalVoltage])

#--------------------
#    MotorAsComponent
#--------------------

EQUIPMENT.MotorAsComponent = CONCRETE_CLASS(
    superTypes=[Core.ConceptualObject,
                EQUIPMENT.TransmissionDriver],
    rdl=DEXPI_RDL.MOTOR_AS_COMPONENT,
    description=r'''
        A driver that is powered by electricity or internal combustion and is
        used as component of an apparatus or of a machine.
    ''',
    templates=[
        PLANT_TEMPLATES.NominalPower,
        PLANT_TEMPLATES.NominalRotationalFrequency,
        PLANT_TEMPLATES.SubTagName])

EQUIPMENT.AlternatingCurrentMotorAsComponent = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.MotorAsComponent],
    rdl=DEXPI_RDL.ALTERNATING_CURRENT_MOTOR_AS_COMPONENT,
    description=r'''
        An electric motor driven by alternating electric current that is used as
        a component of an apparatus or of a machine.
    ''',
    templates=[
        PLANT_TEMPLATES.AlternatingCurrentFrequency,
        PLANT_TEMPLATES.NominalVoltage])

EQUIPMENT.CombustionEngineAsComponent = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.MotorAsComponent],
    rdl=DEXPI_RDL.COMBUSTION_ENGINE_AS_COMPONENT,
    description=r'''
        An engine intended to deliver power by means of burning fuels that is 
        used as component of an apparatus or of a machine.
    ''',
    templates=[PLANT_TEMPLATES.FuelType])

EQUIPMENT.DirectCurrentMotorAsComponent = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.MotorAsComponent],
    rdl=DEXPI_RDL.DIRECT_CURRENT_MOTOR_AS_COMPONENT,
    description=r'''
        An electric motor for operation by direct current that is used as
        component of an apparatus or of a machine.
    ''',
    templates=[PLANT_TEMPLATES.NominalVoltage])

#-------------
#    Generator
#-------------

EQUIPMENT.ElectricGenerator = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.ELECTRIC_GENERATOR,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.DesignInletPower,
        PLANT_TEMPLATES.DesignInletRotationalFrequency,
        PLANT_TEMPLATES.DesignOutletPower])

EQUIPMENT.ElectricGenerator.DesignOutletVoltage = DATA_PROPERTY(
    rdl=DEXPI_RDL.DESIGN_OUTLET_VOLTAGE,
    description='''
        The outlet voltage for which the <OWNER> is designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.VoltageUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=600,
        Unit=PHYSICAL_QUANTITIES.VoltageUnit.Volt))

EQUIPMENT.AlternatingCurrentGenerator = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.ElectricGenerator],
    rdl=JORD_RDL.ALTERNATING_CURRENT_GENERATOR,
    description=AUTO,
    templates=[
        PLANT_TEMPLATES.AlternatingCurrentFrequency])

EQUIPMENT.DirectCurrentGenerator = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.ElectricGenerator],
    rdl=DEXPI_RDL.DIRECT_CURRENT_GENERATOR,
    description=r'''
        An :sp:element:`~Plant.Equipment.ElectricGenerator` and current generator for the
        production of direct current (DC).
    ''')

#-----------
#    Turbine
#-----------

EQUIPMENT.Turbine = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Equipment],
    rdl=JORD_RDL.TURBINE,
    description=r'''
        An object that is a rotary mechanical device that extracts energy from a
        fluid flow and converts it into useful work (from
        `<http://data.15926.org/rdl/RDS313289>`_).
    ''',
    templates=[
        PLANT_TEMPLATES.DesignRotationalFrequency,
        PLANT_TEMPLATES.DesignPower])

EQUIPMENT.GasTurbine = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Turbine],
    rdl=DEXPI_RDL.GAS_TURBINE,
    description=r'''
        A machine that is a rotary mechanical device extracting energy from a
        gas flow and converting it into useful work.
    ''',
    templates=[PLANT_TEMPLATES.FuelType])

EQUIPMENT.SteamTurbine = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Turbine],
    rdl=JORD_RDL.STEAM_TURBINE,
    description=AUTO)

EQUIPMENT.SteamTurbine.DesignInletMassFlow = DATA_PROPERTY(
    rdl=DEXPI_RDL.DESIGN_INLET_MASS_FLOW,
    description='''
        The inlet mass flow for which the <OWNER> is designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.MassFlowRateUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=800,
        Unit=PHYSICAL_QUANTITIES.MassFlowRateUnit.KilogramPerHour))

EQUIPMENT.SteamTurbine.DesignInletVolumeFlow = DATA_PROPERTY(
    rdl=DEXPI_RDL.DESIGN_INLET_VOLUME_FLOW,
    description='''
        The inlet volume flow for which the <OWNER> is designed.
    ''',
    type=BUILTIN.Undefined | PHYSICAL_QUANTITIES.PhysicalQuantity[
        {'UnitType': PHYSICAL_QUANTITIES.VolumeFlowRateUnit}],
    lower=0,
    upper=1,
    exampleValue=PHYSICAL_QUANTITIES.PhysicalQuantity(
        Value=2.8,
        Unit=PHYSICAL_QUANTITIES.VolumeFlowRateUnit.LitrePerSecond))

#--------
#    Vent
#--------

EQUIPMENT.Vent = ABSTRACT_CLASS(
    superTypes=[Core.ConceptualObject],
    #TODO: rdl
    rdl=None,
    description=r'''
        An object that has the capability of venting by being or having an opening that allows
        air, smoke, or gas to enter or leave a closed space to relief pressure and prevent vacuum.
    ''')

EQUIPMENT.EquipmentVent = CONCRETE_CLASS(
    superTypes=[EQUIPMENT.Vent],
    rdl=JORD_RDL.CASING_VENT,
    description=r'''
        A :sp:element:`~Plant.Equipment.Vent` that is intended to release the pressure in a
        casing or to prevent airlocks in a fluid, and also acts as valve to release air trapped
        in the casing.
    ''')



