import numpy as np

def read_xyz(filename):
    xyz = []
    with open(filename) as file:
        for i, line in enumerate(file):
            if i<2:
                continue
            element = line[0:3].strip()
            positions = line[3:]
            positions=positions.split('      ')
            x = float(positions[0].strip())
            y = float(positions[1].strip())
            z = float(positions[2].strip())
            thing = [element, x, y, z]
            xyz.append(thing)
    return xyz

def write_xyz(array, filename):
    natoms = len(array)
    
    file = open(filename, 'w')
    
    file.write(f'{natoms}\n')
    file.write('\n')
    
    file.close()
    
    with open(filename, 'a') as file:
        for line in array:
            file.write(line[0] + f'{line[1]:12.8f} {line[2]:12.8f} {line[3]:12.8f}\n')
            
        file.close()
    
    return

def cut(filename, dist, coeff_x=1.0, coeff_y=1.0, coeff_z=1.0):
    positions = read_xyz(filename)
    
    fixed = []
    for atom in positions:
        x = atom[1]
        y = atom[2]
        z = atom[3]

        if ((coeff_x*x+coeff_y*y+coeff_z*z) < 50):
            fixed.append(atom)
            
    write_xyz(fixed, filename[0:-4]+ '_cut.xyz') 
    
    print(filename)
    
    return
