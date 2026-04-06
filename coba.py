# ================== CLASS GAME OBJECT ==================

class GameObject:
    # LIST GLOBAL UNTUK MENYIMPAN SEMUA OBJECT
    all_objects = []

    def __init__(self, symbol, row, col):
        self.symbol = symbol
        self.row = row
        self.col = col

        # SIMPAN OBJECT KE LIST
        GameObject.all_objects.append(self)
        print(f"Object {self.symbol} berhasil disimpan!")

    def printObject(self):
        print(f"Object {self.symbol} berada di posisi ({self.row}, {self.col})")


# ================== CLASS GRID ==================

class Grid:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.board = []

        # BUAT GRID KOSONG
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                row.append("-")
            self.board.append(row)

        # AUTO PLACE SEMUA OBJECT
        self.place_all_objects()

    def place_all_objects(self):
        for obj in GameObject.all_objects:
            if 0 <= obj.row < self.rows and 0 <= obj.col < self.cols:
                self.board[obj.row][obj.col] = obj.symbol
            else:
                print(f"Object {obj.symbol} di luar grid")

    def move_object(self, obj, new_row, new_col):
        if 0 <= new_row < self.rows and 0 <= new_col < self.cols:
            # HAPUS POSISI LAMA
            self.board[obj.row][obj.col] = "-"

            # UPDATE DATA OBJECT
            obj.row = new_row
            obj.col = new_col

            # TARUH DI POSISI BARU
            self.board[new_row][new_col] = obj.symbol
            print(f"Object {obj.symbol} berpindah ke ({new_row}, {new_col})")
        else:
            print("Objek tidak bisa keluar grid")

    def display(self):
        for row in self.board:
            print(" ".join(row))


# ================== PROGRAM UTAMA ==================

Zilong = GameObject("Z", 1, 1)
Bannet = GameObject("B", 0, 4)

grid = Grid(5, 5)

print("\nGrid awal:")
grid.display()

print("\nMemindahkan Zilong ke (3, 2):")
grid.move_object(Zilong, 3, 2)
grid.display()

print("\nMencoba memindahkan Zilong ke (10, 10):")
grid.move_object(Zilong, 10, 10)

print("\nPosisi objek:")
Zilong.printObject()
Bannet.printObject()