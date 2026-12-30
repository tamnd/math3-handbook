---
title: "Cùng một luật hai lần"
source: content/D13-posets-lattices-matroids/11-tutte-polynomial/01-ttp-opening.md
source_hash: "22738fbf"
translator: agent
reviewed_by: ""
---

Lấy lại đồ thị $G$ của @sec:mtd-opening: các đỉnh $1, 2, 3, 4$ và năm cạnh
$$ a = 12, \quad b = 13, \quad c = 23, \quad d = 24, \quad e = 34 . $$
Đó là $K_4$ bỏ đi cạnh $14$. Ta đếm các cây khung và các cách tô màu đúng của nó, và xem hai số đếm này được lập ra như thế nào.

## Cây khung

Cho $\tau(H)$ là số cây khung của một đa đồ thị $H$. Với một cạnh $f$ không phải là khuyên, các cây khung của $H$ chia thành hai nhóm. Các cây không chứa $f$ là các cây khung của $H \setminus f$. Một cây chứa $f$ trở thành một cây khung của $H / f$ khi ta co $f$, và mỗi cây khung của $H / f$ đến từ đúng một cây như vậy. Vậy
$$ \tau(H) = \tau(H \setminus f) + \tau(H / f) . $$
Ở đây $H / f$ giữ lại mọi cạnh khác, như trong @sec:mdm-minors: một cạnh song song với $f$ trở thành một khuyên. Một khuyên không nằm trong cây khung nào, nên với một khuyên $f$, thay vào đó ta có $\tau(H) = \tau(H \setminus f)$.

@fig:ttp-tree áp dụng luật này cho $G$, trước hết với $f = c$, rồi với $f = a$ ở cả hai nhánh. Bốn đồ thị ở dưới cùng đủ nhỏ để đếm bằng mắt. Đường đi có $1$ cây khung và tam giác có $3$ cây khung. Trong đồ thị thứ ba, cạnh $b$ là một cầu, và một trong hai cạnh song song $d, e$ đi cùng nó, nên có $2$ cây. Trong đồ thị thứ tư, $b$ là một khuyên, và lại có $2$ cây. Vậy
$$ \tau(G) = 1 + 3 + 2 + 2 = 8 . $$

::: figure fig:ttp-tree {fig=d13-ttp-tree width=0.95}
Cây các đồ thị nhỏ cho $G$, tức là $K_4$ bỏ đi cạnh $14$. Một bước sang trái xóa một cạnh, và một bước sang phải co cạnh đó: trước hết là cạnh $c$, sau đó là cạnh $a$. Mỗi lá ghi số cây khung của nó và đa thức sắc độ $P$ của nó.
:::

## Tô màu

Cho $P(H, t)$ là số cách tô màu đúng $H$ bằng $t$ màu. Cùng cây đó cũng tính được số này. Theo @thm:vcol-deletion-contraction, ở dạng cho đa đồ thị của @sec:glt-characteristic, ta có $P(H, t) = P(H \setminus f, t) - P(H / f, t)$ với mỗi cạnh $f$ không phải là khuyên. Các lá của @fig:ttp-tree có
$$ P = t(t-1)^3, \quad t(t-1)(t-2), \quad t(t-1)^2, \quad 0 , $$
giá trị cuối cùng bằng $0$ vì một khuyên không cho phép cách tô màu đúng nào. Cây cho ta
$$ P(G, t) = \bigl( t(t-1)^3 - t(t-1)(t-2) \bigr) - \bigl( t(t-1)^2 - 0 \bigr) = t(t-1)(t-2)^2 . $$
Bạn có thể kiểm tra trực tiếp điều này: tô tam giác $1, 2, 3$ theo $t(t-1)(t-2)$ cách, rồi cho đỉnh $4$ một màu bất kỳ khác các màu của $2$ và $3$.

## Một lượt đi, nhiều số đếm

Cả hai số đếm đi xuống theo cùng một cây. Chúng chỉ khác nhau ở hai chỗ: dấu của bước ($+$ cho cây khung, $-$ cho tô màu) và các giá trị ở các lá. Các đồ thị ở dưới cùng không cần nhỏ như vậy. Ta có thể đi tiếp cho đến khi mọi cạnh đều là một khuyên hoặc một cầu, và khi đó mỗi lá là một danh sách các khuyên và các cầu.

Vậy câu hỏi của chương là thế này. Có một đa thức nào ghi lại toàn bộ lượt đi, sao cho mỗi số đếm loại này là một giá trị của nó không? Lượt đi không duy nhất, vì ta có thể chọn các cạnh theo thứ tự bất kỳ. Vậy ta còn phải thấy vì sao câu trả lời không phụ thuộc vào thứ tự. @sec:ttp-rank-polynomial định nghĩa đa thức đó bằng một tổng hoàn toàn không dùng thứ tự nào, và @sec:ttp-recursion chỉ ra rằng nó tuân theo luật của lượt đi.

::: check chk:ttp-opening

1. Dùng luật cho cây khung với $f = c$ để tìm trực tiếp $\tau(G \setminus c)$ và $\tau(G / c)$. Đó là những đồ thị nào?
2. Trong lá thứ ba của @fig:ttp-tree, xóa và co cầu $b$. Luật cho cây khung cho kết quả gì, và vì sao $\tau(H \setminus b) = 0$?
3. Tìm $P(G, 3)$ và liệt kê các cách tô màu bằng các màu $1, 2, 3$ gán màu $1$ cho đỉnh $1$ và màu $2$ cho đỉnh $2$.
:::
