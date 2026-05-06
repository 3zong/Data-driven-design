import c4d
import csv
import math
import random

def main():
    doc = c4d.documents.GetActiveDocument()

    csv_path = r"C:\Users\zhong\Desktop\design_data (2).csv"

    #  Create main container (entire system)
    parent = c4d.BaseObject(c4d.Onull)
    parent.SetName("CRYSTAL_SYSTEM")
    doc.InsertObject(parent)

    with open(csv_path, newline='') as f:
        reader = csv.DictReader(f)

        i = 0

        for row in reader:

            #  Density control (reduce clutter)
            if i % 2 != 0:
                i += 1
                continue

            length = float(row['length'])
            img_cluster = int(row['img_cluster'])
            text_cluster = int(row['text_cluster'])

            # ️ Spiral backbone (acts as spatial core)
            angle = i * 0.45
            radius = 900 + length * 150

            x = math.cos(angle) * radius
            z = math.sin(angle) * radius
            y = i * 120 + text_cluster * 300

            base_pos = c4d.Vector(x, y, z)

            #  Create core node (architectural fragment)
            node = c4d.BaseObject(c4d.Onull)
            node.SetAbsPos(base_pos)
            node.SetName(f"core_{i}")
            node.InsertUnder(parent)

            #  Growth directions (crystal branching logic)
            directions = [
                c4d.Vector(1, 0.2, 0),
                c4d.Vector(0, 1, 0),
                c4d.Vector(0.5, 0.5, 1)
            ]

            for d in directions:

                d = d.GetNormalized()

                #  Primary branch (main structural extension)
                branch_length = 300 + length * 80
                base = base_pos + d * branch_length

                #  Secondary growth (hierarchical structure)
                for j in range(3):

                    #  Add randomness to avoid overlapping
                    jitter = c4d.Vector(
                        random.uniform(-80, 80),
                        random.uniform(-100, 100),
                        random.uniform(-80, 80)
                    )

                    pos = base + c4d.Vector(
                        d.x * j * 200,
                        j * (200 + length * 60),
                        d.z * j * 200
                    ) + jitter

                    #  Geometry selection based on dataset
                    if img_cluster == 0:
                        obj = c4d.BaseObject(c4d.Osphere)
                    elif img_cluster == 1:
                        obj = c4d.BaseObject(c4d.Ocube)
                    else:
                        obj = c4d.BaseObject(c4d.Ocone)

                    #  Scale variation (growth simulation)
                    scale = 0.4 + length * 0.12 + j * 0.25
                    obj.SetAbsScale(c4d.Vector(scale, scale, scale))

                    obj.SetAbsPos(pos)

                    #  Orientation aligned with growth direction
                    obj.SetRelRot(c4d.Vector(
                        d.y,
                        angle + j * 0.3,
                        d.x
                    ))

                    obj.InsertUnder(node)

            i += 1

    c4d.EventAdd()


if __name__ == '__main__':
    main()