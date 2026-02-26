import random

class CrosswordGenerator:
    def __init__(self, words, max_width=20, max_height=20):
        self.words = [w.strip().upper() for w in words if len(w) > 1]
        self.max_width = max_width
        self.max_height = max_height
        self.grid = {}  # (x, y) -> char
        self.placed_words = []  # list of {word, x, y, direction, intersections}

    def generate(self):
        if not self.words:
            return None
        
        # Sort words by length descending
        remaining_words = sorted(self.words, key=len, reverse=True)
        
        # Try multiple attempts to find a good grid
        best_grid = None
        best_placed_count = -1
        
        for _ in range(10): # 10 attempts
            self.grid = {}
            self.placed_words = []
            
            # Shuffle remaining list to get different starts
            words_to_place = remaining_words[:]
            random.shuffle(words_to_place)
            
            # Place the first word in the middle
            first_word = words_to_place.pop(0)
            self._place_word(first_word, 0, 0, 'H')
            
            # Place subsequent words
            placed_one = True
            while words_to_place and placed_one:
                placed_one = False
                for i, word in enumerate(words_to_place):
                    best_pos = self._find_best_position(word)
                    if best_pos:
                        self._place_word(word, best_pos['x'], best_pos['y'], best_pos['dir'])
                        words_to_place.pop(i)
                        placed_one = True
                        break
            
            if len(self.placed_words) > best_placed_count:
                best_placed_count = len(self.placed_words)
                # Normalize grid and results
                best_grid = self._normalize_grid()
                
        return best_grid

    def _find_best_position(self, word):
        best_pos = None
        max_intersections = -1
        
        # Iterate over all placed words
        for placed in self.placed_words:
            # Check every character in the word to place
            for idx, char in enumerate(word):
                # Check every character in the already placed word
                for p_idx, p_char in enumerate(placed['word']):
                    if char == p_char:
                        # Potential intersection!
                        # Calculate starting x, y for the new word
                        if placed['dir'] == 'H':
                            # New word must be vertical
                            new_x = placed['x'] + p_idx
                            new_y = placed['y'] - idx
                            new_dir = 'V'
                        else:
                            # New word must be horizontal
                            new_x = placed['x'] - idx
                            new_y = placed['y'] + p_idx
                            new_dir = 'H'
                        
                        if self._is_valid_placement(word, new_x, new_y, new_dir):
                            intersections = self._count_intersections(word, new_x, new_y, new_dir)
                            if intersections > max_intersections:
                                max_intersections = intersections
                                best_pos = {'x': new_x, 'y': new_y, 'dir': new_dir}
        
        return best_pos

    def _is_valid_placement(self, word, x, y, direction):
        # 1. Total Grid Bounds Check (optional, but good practice)
        if direction == 'H':
            if x < -self.max_width or x + len(word) > self.max_width: return False
        else:
            if y < -self.max_height or y + len(word) > self.max_height: return False

        for i, char in enumerate(word):
            cur_x = x + (i if direction == 'H' else 0)
            cur_y = y + (0 if direction == 'H' else i)
            
            # If cell is already occupied, it MUST match the current char
            if (cur_x, cur_y) in self.grid:
                if self.grid[(cur_x, cur_y)] != char:
                    return False
                # If it matches, we are fine here (intersection point)
                continue

            # If cell is empty, it MUST NOT have any neighbors that are occupied
            # except for the previous/next cell in the SAME word
            # Neighbors to check based on direction
            if direction == 'H':
                # Check Top, Bottom
                neighbors = [(cur_x, cur_y - 1), (cur_x, cur_y + 1)]
                # Check Left (if it's the start)
                if i == 0: neighbors.append((cur_x - 1, cur_y))
                # Check Right (if it's the end)
                if i == len(word) - 1: neighbors.append((cur_x + 1, cur_y))
            else:
                # Check Left, Right
                neighbors = [(cur_x - 1, cur_y), (cur_x + 1, cur_y)]
                # Check Top (if it's the start)
                if i == 0: neighbors.append((cur_x, cur_y - 1))
                # Check Bottom (if it's the end)
                if i == len(word) - 1: neighbors.append((cur_x, cur_y + 1))
            
            for nx, ny in neighbors:
                if (nx, ny) in self.grid:
                    return False

        return True

    def _count_intersections(self, word, x, y, direction):
        count = 0
        for i, char in enumerate(word):
            cur_x = x + (i if direction == 'H' else 0)
            cur_y = y + (0 if direction == 'H' else i)
            if (cur_x, cur_y) in self.grid:
                count += 2 # Prefer intersections
        return count

    def _place_word(self, word, x, y, direction):
        for i, char in enumerate(word):
            cur_x = x + (i if direction == 'H' else 0)
            cur_y = y + (0 if direction == 'H' else i)
            self.grid[(cur_x, cur_y)] = char
        self.placed_words.append({'word': word, 'x': x, 'y': y, 'dir': direction})

    def _normalize_grid(self):
        if not self.grid: return None
        
        min_x = min(x for x, y in self.grid.keys())
        max_x = max(x for x, y in self.grid.keys())
        min_y = min(y for x, y in self.grid.keys())
        max_y = max(y for x, y in self.grid.keys())
        
        width = max_x - min_x + 1
        height = max_y - min_y + 1
        
        # Create 2D array
        matrix = [['' for _ in range(width)] for _ in range(height)]
        for (x, y), char in self.grid.items():
            matrix[y - min_y][x - min_x] = char
            
        # Update placed words with normalized coordinates
        normalized_words = []
        for pw in self.placed_words:
            normalized_words.append({
                'word': pw['word'],
                'x': pw['x'] - min_x,
                'y': pw['y'] - min_y,
                'dir': pw['dir']
            })
            
        # Assign numbers
        # Sort starts by Y then X
        starts = sorted(set((pw['x'], pw['y']) for pw in normalized_words), key=lambda p: (p[1], p[0]))
        
        for i, (px, py) in enumerate(starts):
            num = i + 1
            for pw in normalized_words:
                if pw['x'] == px and pw['y'] == py:
                    pw['number'] = num

        return {
            'matrix': matrix,
            'words': normalized_words,
            'width': width,
            'height': height
        }

# Example usage:
# gen = CrosswordGenerator(['APPLE', 'BANANA', 'CHERRY', 'DATE', 'EGGPLANT'])
# result = gen.generate()
