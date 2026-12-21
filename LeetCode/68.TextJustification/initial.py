class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        z = 0
        lines = [[]]
        width = [0]
        for i in words:
            if len(i)+width[z]+(1 if len(lines[z]) > 0 else 0)>maxWidth:
                lines.append([i])
                width.append(len(i))
                z+=1
            else:
                lines[z].append(i)
                width[z]+=len(i)+(1 if len(lines[z]) > 1 else 0)
        lines[-1].append(" "*maxWidth)
        output = []
        for i in range(len(lines)-1):
            line_space_width = 1
            extra_width = maxWidth-width[i]
            m = len(lines[i])
            if m > 1:
                line_space_width+=(extra_width//(m-1))
            nplusone = maxWidth-width[i]-(line_space_width-1)*(m-1)
            s = ""
            for j in range(len(lines[i])):
                s+=lines[i][j]
                s+=(" "*line_space_width)
                if nplusone > 0:
                    s+=" "
                nplusone-=1
            s+=" "*maxWidth
            output.append(s[:maxWidth])
        output.append(" ".join(lines[-1])[:maxWidth])
        return output