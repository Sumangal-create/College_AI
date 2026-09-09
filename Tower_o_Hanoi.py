def Tower(n,src,helper,dest):
    if n==1:
        print(f"Disk Trasnferred from {src} to {dest}")

    Tower(n-1,src,dest,helper)
    print(f"Disk number {n} transferred from {src} to {dest}")
    Tower(n-1,helper,src,dest)

n=3
src="S"
helper="H"
dest="D"

Tower(n,src,helper,dest)