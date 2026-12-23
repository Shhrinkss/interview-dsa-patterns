"""BFS / DFS on a grid pattern.

When to use it
--------------
Treat each cell as a node connected to its (usually 4) neighbours.
DFS (recursion or a stack) is natural for "how big / how many
connected regions" questions; BFS (a queue, expanding level by level)
is the tool when the question asks for the *shortest* path in an
unweighted grid. Mark cells visited so each cell is processed once.

Classic clues: "number of islands", "flood fill", "shortest path in
a maze / binary matrix", "rotting oranges" (multi-source BFS).
"""

from __future__ import annotations

from collections import deque

_DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def num_islands(grid: list[list[str]]) -> int:
    """Count islands of ``"1"`` cells connected up/down/left/right.

    The input grid is not modified; visited land is tracked in a set.
    An empty grid (or rows of length 0) has 0 islands.

    Time: O(rows * cols). Space: O(rows * cols) worst case for visited.
    """
    if not grid or not grid[0]:
        return 0
    rows, cols = len(grid), len(grid[0])
    visited: set[tuple[int, int]] = set()
    islands = 0

    def dfs(r: int, c: int) -> None:
        stack = [(r, c)]
        visited.add((r, c))
        while stack:
            cr, cc = stack.pop()
            for dr, dc in _DIRECTIONS:
                nr, nc = cr + dr, cc + dc
                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and grid[nr][nc] == "1"
                    and (nr, nc) not in visited
                ):
                    visited.add((nr, nc))
                    stack.append((nr, nc))

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in visited:
                islands += 1
                dfs(r, c)
    return islands


def flood_fill(
    image: list[list[int]], sr: int, sc: int, new_color: int
) -> list[list[int]]:
    """Recolour the connected region containing ``(sr, sc)``.

    Returns a new image; the input is left unchanged. If the start
    cell already has ``new_color`` (or is out of bounds), a copy of
    the image is returned as-is.

    Time: O(rows * cols). Space: O(rows * cols) for the copy/queue.
    """
    result = [row[:] for row in image]
    if not result or not result[0]:
        return result
    rows, cols = len(result), len(result[0])
    if not (0 <= sr < rows and 0 <= sc < cols):
        return result
    old_color = result[sr][sc]
    if old_color == new_color:
        return result

    queue: deque[tuple[int, int]] = deque([(sr, sc)])
    result[sr][sc] = new_color
    while queue:
        r, c = queue.popleft()
        for dr, dc in _DIRECTIONS:
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and result[nr][nc] == old_color
            ):
                result[nr][nc] = new_color
                queue.append((nr, nc))
    return result


def shortest_path_binary_matrix(grid: list[list[int]]) -> int:
    """Shortest clear path from top-left to bottom-right of a 0/1 grid.

    Cells with 0 are clear, 1 are blocked. Movement is allowed in all
    8 directions. The path length counts cells, including both ends.
    Returns -1 when no path exists.

    BFS level by level is what guarantees the first time we reach the
    target we used the fewest steps.

    Time: O(rows * cols). Space: O(rows * cols).
    """
    if not grid or not grid[0]:
        return -1
    rows, cols = len(grid), len(grid[0])
    if grid[0][0] == 1 or grid[rows - 1][cols - 1] == 1:
        return -1

    queue: deque[tuple[int, int, int]] = deque([(0, 0, 1)])
    visited = {(0, 0)}
    while queue:
        r, c, dist = queue.popleft()
        if r == rows - 1 and c == cols - 1:
            return dist
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and grid[nr][nc] == 0
                    and (nr, nc) not in visited
                ):
                    visited.add((nr, nc))
                    queue.append((nr, nc, dist + 1))
    return -1
