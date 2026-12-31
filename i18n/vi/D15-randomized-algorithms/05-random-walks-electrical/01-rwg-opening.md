---
title: "Một bước ngẫu nhiên trên một đồ thị nhỏ"
source: content/D15-randomized-algorithms/05-random-walks-electrical/01-rwg-opening.md
source_hash: "88e018ed"
translator: agent
reviewed_by: ""
---

Xét chu trình $C_4$ với các đỉnh $0, 1, 2, 3$ theo thứ tự này quanh chu trình. Một người đi bộ bắt đầu ở đỉnh $0$. Ở mỗi bước, người đó tung một đồng xu cân đối và đi tới một trong hai đỉnh kề. Trung bình cần bao nhiêu bước để tới góc đối diện $2$ rồi trở về $0$?

::: example ex:rwg-c4 (Chu trình $C_4$ bằng phân tích bước đầu)
Gọi $h(x)$ là số bước trung bình từ đỉnh $x$ tới đỉnh $2$. Khi đó $h(2) = 0$. Từ mọi đỉnh khác, người đi bộ đi một bước, rồi cần thêm $h$ của đỉnh mới. Vậy $h(0) = 1 + \frac{1}{2}h(1) + \frac{1}{2}h(3)$ và $h(1) = 1 + \frac{1}{2}h(0) + \frac{1}{2}h(2)$, còn $h(3) = h(1)$ do đối xứng. Phương trình thứ nhất cho $h(0) = 1 + h(1)$, và phương trình thứ hai cho $h(1) = 1 + \frac{1}{2}(1 + h(1))$. Vậy $h(1) = 3$ và $h(0) = 4$. Do đối xứng, đường về từ $2$ tới $0$ cũng mất trung bình $4$ bước. Thời gian trung bình để đi rồi trở về là $8$.
:::

Bây giờ hãy thêm dây cung từ $0$ tới $2$, để mỗi đỉnh $0$ và $2$ có ba đỉnh kề. Cùng phương pháp đó cho $h(0) = 1 + \frac{1}{3}(h(1) + h(3) + 0)$ và $h(1) = 1 + \frac{1}{2}h(0)$. Với $h(3) = h(1)$, ta được $h(0) = \frac{5}{2}$ và $h(1) = \frac{9}{4}$. Thời gian trung bình để đi rồi trở về bây giờ là $5$. @fig:rwg-c4 cho thấy cả hai đồ thị với các giá trị của $h$.

Có một cách thứ hai để có được các số $8$ và $5$. Hãy biến mỗi cạnh thành một dây dẫn có điện trở một ôm, và nối một bộ pin vào $0$ và $2$. Trên $C_4$, dòng điện có hai đường có điện trở $2$ mắc song song, nên điện trở giữa $0$ và $2$ là $1$. Với dây cung thì có ba đường, có điện trở $2$, $2$ và $1$, và điện trở là $1/(\frac{1}{2} + \frac{1}{2} + 1) = \frac{1}{2}$. Bây giờ hãy nhân với hai lần số cạnh: $2 \cdot 4 \cdot 1 = 8$ và $2 \cdot 5 \cdot \frac{1}{2} = 5$. Đây không phải là may mắn: @sec:rwg-commute chứng minh rằng thời gian trung bình để đi từ $u$ tới $v$ rồi trở về luôn bằng $2m$ lần điện trở giữa $u$ và $v$.

::: check chk:rwg-opening

1. Trên $C_4$, điện trở giữa hai đỉnh kề nhau $0$ và $1$ là bao nhiêu? Hãy dùng nó để đoán thời gian trung bình để đi từ $0$ tới $1$ rồi trở về.
:::
