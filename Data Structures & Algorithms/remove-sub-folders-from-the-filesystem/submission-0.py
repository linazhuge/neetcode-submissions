class Solution:
    def removeSubfolders(self, folder: List[str]) -> List[str]:
        folder.sort()
        res = []

        res.append(folder[0])
        prev = folder[0]

        for i in range(1, len(folder)):
            if not folder[i].startswith(prev) or folder[i][len(prev)] != '/':
                res.append(folder[i])
                prev = folder[i]

        return res