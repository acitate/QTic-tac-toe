from copy import deepcopy

class Board:
    """
    The board of the game, as a data structure.
    """

    def __init__(self):
        self.cells = [
            [None, None, None],
            [None, None, None],
            [None, None, None]
        ]


    def get_cell(self, row, col):
        """
        Get value of a cell
        
        :param row: horizontal index of target cell
        :param col: vertical index of target cell
        """

        return self.cells[row][col]


    def is_empty(self, row, col):
        """
        Check if a cell is empty

        :param row: horizontal index of target cell
        :param col: vertical index of target cell
        """

        return self.cells[row][col] == None


    def get_empty_cells(self): 
        """
        Get a list of all empty cells in the board in two-tupple format: (row, col)
        """

        empty = []
        for row in range(3):
            for col in range(3):
                if self.is_empty(row, col):
                    empty.append(tuple([row, col]))

        return empty


    def place_mark(self, row, col, player):
        """
        Place a mark at a cell.
        
        :param row: horizontal index of target cell
        :param col: vertical index of target cell
        :param player: Mark to place. ('X' or 'O')
        """

        if not((0 <= row < 3) and (0 <= col < 3)): # Check boundary
            print(f"Coordinate ({row}, {col}) is out of bounds!")
            return
        
        if not(self.is_empty(row, col)): # Check cell 
            print(f"Cell ({row}, {col}) is full!")
            return
        
        self.cells[row][col] = player


    def remove_mark(self, row, col):
        """
        Remove the mark of a cell.

        :param row: horizontal index of target cell
        :param col: vertical index of target cell
        """

        self.cells[row][col] = None

    
    def copy(self):
        """
        Return a copy of the board.
        """

        copy = Board()
        copy.cells = deepcopy(self.cells)
        return copy


    def clear(self):
        """
        Reset the board.        
        """

        self.__init__()