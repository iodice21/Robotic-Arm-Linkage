# -*- coding: mbcs -*-
from abaqus import *
from abaqusConstants import *
from caeModules import *
import regionToolset
import mesh
import csv
import math

Mdb()
session.viewports['Viewport: 1'].setValues(displayedObject=None)

stepFile = mdb.openStep('C:/temp/Modello_Lightweight.STEP', scaleFromFile=OFF)
mdb.models['Model-1'].PartFromGeometryFile(
    name='Modello_Lightweight',
    geometryFile=stepFile,
    combine=False,
    dimensionality=THREE_D,
    type=DEFORMABLE_BODY
)
p = mdb.models['Model-1'].parts['Modello_Lightweight']

mdb.models['Model-1'].Material(name='SS')
mdb.models['Model-1'].materials['SS'].Density(table=((7.9e-09, ), ))
mdb.models['Model-1'].materials['SS'].Elastic(table=((210000.0, 0.3), ))

mdb.models['Model-1'].HomogeneousSolidSection(
    name='Section-1',
    material='SS',
    thickness=None
)

cells = p.cells.getSequenceFromMask(mask=('[#1 ]', ), )
region = p.Set(cells=cells, name='Set-1')
p.SectionAssignment(
    region=region,
    sectionName='Section-1',
    offset=0.0,
    offsetType=MIDDLE_SURFACE,
    offsetField='',
    thicknessAssignment=FROM_SECTION
)

a = mdb.models['Model-1'].rootAssembly
a.DatumCsysByDefault(CARTESIAN)
a.Instance(name='Modello_Lightweight-1', part=p, dependent=ON)
a.ReferencePoint(point=(0.0, 0.0, -150.0))

mdb.models['Model-1'].StaticStep(name='Step-1', previous='Initial')

r1 = a.referencePoints
region1 = a.Set(referencePoints=(r1[4], ), name='m_Set-1')
s1 = a.instances['Modello_Lightweight-1'].faces
region2 = a.Surface(
    side1Faces=s1.getSequenceFromMask(mask=('[#2000010 ]', ), ),
    name='s_Surf-1'
)
mdb.models['Model-1'].Coupling(
    name='Constraint-1',
    controlPoint=region1,
    surface=region2,
    influenceRadius=WHOLE_SURFACE,
    couplingType=KINEMATIC,
    alpha=0.0,
    localCsys=None,
    u1=ON, u2=ON, u3=ON,
    ur1=OFF, ur2=OFF, ur3=OFF
)

f1 = a.instances['Modello_Lightweight-1'].faces
faces1 = f1.getSequenceFromMask(mask=('[#79e0 ]', ), )
e1 = a.instances['Modello_Lightweight-1'].edges
edges1 = e1.getSequenceFromMask(mask=('[#0 #2 ]', ), )
region_bc = a.Set(edges=edges1, faces=faces1, name='Set-2')
mdb.models['Model-1'].EncastreBC(
    name='BC-1',
    createStepName='Step-1',
    region=region_bc,
    localCsys=None
)

F2 = -965.93
F3 = -258.85
total_force_mag = math.sqrt(F2**2 + F3**2)

region_load = a.Set(referencePoints=(r1[4], ), name='Set-3')
mdb.models['Model-1'].ConcentratedForce(
    name='Load-1',
    createStepName='Step-1',
    region=region_load,
    cf2=F2,
    cf3=F3,
    distributionType=UNIFORM,
    field='',
    localCsys=None
)

p.setMeshControls(regions=cells, elemShape=TET, technique=FREE)
p.setElementType(
    regions=(cells, ),
    elemTypes=(
        mesh.ElemType(elemCode=C3D20R),
        mesh.ElemType(elemCode=C3D15),
        mesh.ElemType(elemCode=C3D10)
    )
)

e = p.edges
p.seedEdgeBySize(
    edges=e.getSequenceFromMask(mask=('[#0 #1540 ]', ), ),
    size=10.0,
    deviationFactor=0.1,
    minSizeFactor=0.1,
    constraint=FINER
)
p.seedEdgeBySize(
    edges=e.getSequenceFromMask(mask=('[#55400000 #1fe015 ]', ), ),
    size=3.0,
    deviationFactor=0.1,
    minSizeFactor=0.1,
    constraint=FINER
)
p.seedEdgeBySize(
    edges=e.getSequenceFromMask(mask=('[#ffc00000 #1fe03f ]', ), ),
    size=5.0,
    deviationFactor=0.1,
    minSizeFactor=0.1,
    constraint=FINER
)
p.seedEdgeBySize(
    edges=e.getSequenceFromMask(mask=('[#0:2 #48fff84 ]', ), ),
    size=3.0,
    deviationFactor=0.1,
    minSizeFactor=0.1,
    constraint=FINER
)
p.seedPart(size=5.0, deviationFactor=0.1, minSizeFactor=0.1)

p.generateMesh()
a.regenerate()

jobName = 'Job-1'
mdb.Job(
    name=jobName,
    model='Model-1',
    description='',
    type=ANALYSIS,
    atTime=None,
    waitMinutes=0,
    waitHours=0,
    queue=None,
    memory=90,
    memoryUnits=PERCENTAGE,
    getMemoryFromAnalysis=True,
    explicitPrecision=SINGLE,
    nodalOutputPrecision=SINGLE,
    echoPrint=OFF,
    modelPrint=OFF,
    contactPrint=OFF,
    historyPrint=OFF,
    userSubroutine='',
    scratch='',
    resultsFormat=ODB,
    numThreadsPerMpiProcess=1,
    multiprocessingMode=DEFAULT,
    numCpus=1,
    numGPUs=0
)
mdb.jobs[jobName].submit(consistencyChecking=OFF)
mdb.jobs[jobName].waitForCompletion()

# Post-processing
odb = session.openOdb(name=jobName + '.odb')
lastFrame = odb.steps['Step-1'].frames[-1]

mass_t = p.getMassProperties()['mass']
mass_g = mass_t * 1e6

max_mises = max([v.mises for v in lastFrame.fieldOutputs['S'].values])
ny = 876.0 / max_mises

disp_rp = lastFrame.fieldOutputs['U'].getSubset(region=odb.rootAssembly.nodeSets['M_SET-1']).values[0]
u1 = disp_rp.data[0]
u2 = disp_rp.data[1]
u3 = disp_rp.data[2]
u_rp = math.sqrt(u1**2 + u2**2 + u3**2)

max_deflection = max([v.magnitude for v in lastFrame.fieldOutputs['U'].values])
stiffness_rp = total_force_mag / u_rp
stiffness_max = total_force_mag / max_deflection

sum_rf1 = 0.0
sum_rf2 = 0.0
sum_rf3 = 0.0
if 'RF' in lastFrame.fieldOutputs:
    for v in lastFrame.fieldOutputs['RF'].values:
        if v.data is not None:
            sum_rf1 += v.data[0]
            sum_rf2 += v.data[1]
            sum_rf3 += v.data[2]

headers = [
    'Mass (g)', 'Mass (t)', 'Max Mises (MPa)', 'ny',
    'RP U1 (mm)', 'RP U2 (mm)', 'RP U3 (mm)', 'u_RP (mm)',
    'Max Deflection (mm)', 'Stiffness RP (N/mm)', 'Stiffness Max (N/mm)',
    'RF1 (N)', 'RF2 (N)', 'RF3 (N)'
]
row = [
    mass_g, mass_t, max_mises, ny,
    u1, u2, u3, u_rp,
    max_deflection, stiffness_rp, stiffness_max,
    sum_rf1, sum_rf2, sum_rf3
]

print('\n=== TABLE - Modello_Lightweight ===')
for h, val in zip(headers, row):
    print('{:<22}: {}'.format(h, val))
print('================================================\n')

csv_file = open('C:/temp/Results_Model_Lightweight.csv', 'w')
writer = csv.writer(csv_file)
writer.writerow(headers)
writer.writerow(row)
csv_file.close()

odb.close()
mdb.saveAs(pathName='C:/temp/Modello_Lightweight.cae')