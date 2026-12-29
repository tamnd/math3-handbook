---
title: "Bài tập"
source: content/G26-convex-geometry/08-isoperimetric/exercises.md
source_hash: "3bc266f3"
translator: agent
reviewed_by: ""
---

::: exercise exr:isym-boxes {level=1}
Không dùng @thm:isym-isoperimetric, hãy chứng minh rằng trong các hình chữ nhật có chu vi $L$, hình vuông có diện tích lớn nhất, và trong các hộp ba chiều có diện tích mặt $S$, hình lập phương có thể tích lớn nhất.
:::

::: exercise exr:isym-cylinder {level=1}
Một hình trụ bán kính $r$ và chiều cao $h$ có $S = 2\pi r^2 + 2\pi r h$ và $V = \pi r^2 h$. Hãy chứng minh rằng thương $S^3/(36\pi V^2)$ nhỏ nhất khi $h = 2r$, và khi đó giá trị của nó là $1.5$.
:::

::: exercise exr:isym-corner {level=1}
Hai bức tường gặp nhau theo một góc vuông dọc theo các nửa trục dương của mặt phẳng, và một sợi dây dài $\ell$ có một đầu trên mỗi bức tường. Xét các miền $K = \{(x, y) : 0 \le x \le a, \ 0 \le y \le f(x)\}$, trong đó $f \ge 0$ là một hàm lõm, liên tục và không tăng trên $[0, a]$, và $f(0) > 0$. Sợi dây gồm đồ thị của $f$ và đoạn thẳng đứng tại $x = a$. Hãy chứng minh rằng diện tích của $K$ không vượt quá $\ell^2/\pi$, và dấu bằng chỉ xảy ra với một phần tư hình tròn.
:::

::: exercise exr:isym-parallel {level=1}
Cho $K$ là một vật thể lồi trong mặt phẳng có chu vi $L$ và diện tích $A$. Hãy chứng minh rằng $K + tB$ có chu vi $L + 2\pi t$ và diện tích $A + Lt + \pi t^2$, và $L^2 - 4\pi A$ không thay đổi khi ta thay $K$ bằng $K + tB$.
:::

::: exercise exr:isym-two-ropes {level=1}
Một sợi dây có độ dài $\ell$ được cắt thành hai đoạn, và mỗi đoạn bao quanh một mảnh đất lồi. Hãy chứng minh rằng tổng diện tích nhỏ hơn $\ell^2/(4\pi)$ khi cả hai đoạn đều có độ dài dương.
:::

::: exercise exr:isym-polygons {level=2 compute=true}
Hãy chứng minh rằng đa giác đều $m$ cạnh thỏa $L^2/(4\pi A) = m \tan(\pi/m)/\pi$. Hãy tính các số này với $m = 3, \dots, 8$ bằng một chương trình, và chứng minh rằng chúng giảm về $1$.
:::

::: exercise exr:isym-ellipse {level=2}
Hãy chứng minh rằng ảnh đối xứng hóa Steiner của một hình elip theo mọi hướng là một hình elip có cùng diện tích.
:::

::: exercise exr:isym-cauchy {level=2}
Hãy dùng @eq:mixv-mean-shadow để đưa ra một chứng minh thứ hai cho phần 4 của @prop:isym-surface-area.
:::

::: exercise exr:isym-lean-rectangle {level=2 lean=true}
Hãy chứng minh trong Lean rằng $16ab \le (2a + 2b)^2$ với mọi số thực $a$ và $b$. Khi $a, b > 0$, đây là bất đẳng thức đẳng chu cho các hình chữ nhật, với hằng số $16$ thay cho $4\pi$. Hãy dùng `four_mul_le_sq_add`.
:::

::: exercise exr:isym-triangle {level=2}
Hãy dùng công thức Heron để chứng minh rằng trong các tam giác có chu vi $L$, tam giác đều có diện tích lớn nhất, và diện tích đó bằng $L^2/(12\sqrt3)$.
:::

::: exercise exr:isym-nonconvex {level=2}
Cho $A \subseteq \mathbb{R}^2$ là một tập compact có biên là một đường gấp khúc đóng với các cạnh $e_1, \dots, e_k$. Hãy chứng minh rằng $\sum_j |e_j| \ge \operatorname{per}(\operatorname{conv} A)$. Hãy dùng độ dài của các hình chiếu của các cạnh lên các đường thẳng.
:::

::: exercise exr:isym-urysohn-flat {level=2}
Cho $K$ là một vật thể lồi không có điểm trong. Hãy chứng minh rằng dấu bằng xảy ra trong @eq:isym-urysohn khi và chỉ khi $K$ là một điểm.
:::

::: exercise exr:isym-shadow {level=2}
Cho $K \subseteq \mathbb{R}^n$ là một vật thể lồi và $u$ là một vectơ đơn vị. Hãy chứng minh rằng $S(K) \ge 2 |K | u^\perp|_{n-1}$.
:::

::: exercise exr:isym-quadrilateral {level=3}
Cho $a, b, c, d > 0$. Hãy chứng minh rằng diện tích $A$ của mọi tứ giác lồi với các cạnh $a, b, c, d$ theo thứ tự này thỏa
$$ 16 A^2 \le (-a + b + c + d)(a - b + c + d)(a + b - c + d)(a + b + c - d) , $$
và dấu bằng xảy ra khi và chỉ khi các đỉnh của nó nằm trên một đường tròn.
:::

::: exercise exr:isym-hurwitz {level=3}
Với một hàm liên tục $f : \mathbb{R} \to \mathbb{C}$ có chu kỳ $2\pi$, đặt $\hat f_n = \frac{1}{2\pi} \int_0^{2\pi} f(s) e^{-ins} \, ds$. (a) Hãy dùng @cor:sw-trigonometric để chứng minh đẳng thức Parseval $\frac{1}{2\pi} \int_0^{2\pi} |f|^2 \, ds = \sum_n |\hat f_n|^2$. (b) Cho $z = x + iy$ là một hàm thuộc lớp $C^1$, có chu kỳ $2\pi$ và thỏa $|z'| = 1$, và đặt $F = \int_0^{2\pi} x y' \, ds$. Hãy chứng minh rằng $F \le \pi$, và dấu bằng xảy ra khi và chỉ khi $z(s) = c + e^{i(s + s_0)}$ với một $c \in \mathbb{C}$ và một $s_0 \in \mathbb{R}$ nào đó. (c) Cho $K$ là một vật thể lồi trong mặt phẳng có điểm trong, với chu vi $L$ và diện tích $A$. Cho $\gamma : \mathbb{R} \to \mathbb{R}^2$ là một hàm thuộc lớp $C^1$, thỏa $|\gamma'| = 1$, có chu kỳ $\ell > 0$, và là một song ánh từ $[0, \ell)$ lên $\partial K$. Hãy suy ra $L^2 \ge 4\pi A$ từ (b) và @thm:green-elementary.
:::

::: exercise exr:isym-bonnesen-r {level=3}
Cho $K$ là một vật thể lồi trong mặt phẳng. Hãy chứng minh rằng $L^2 - 4\pi A \ge (L - 2\pi r)^2$ và $L^2 - 4\pi A \ge (2\pi R - L)^2$, và suy ra @eq:isym-bonnesen từ hai cận này. Với hình vuông đơn vị, cận nào trong ba cận là tốt nhất?
:::

::: exercise exr:isym-tetrahedra {level=3}
(a) Hãy chứng minh rằng mọi tứ diện có cùng bốn pháp tuyến của mặt tối đa đều là ảnh vị tự của nhau, và nếu một trong các tứ diện đó là tứ diện đều, thì mỗi tứ diện đó có $S^3/V^2 = 216\sqrt3 = 374.12$. (b) Hãy chứng minh rằng mọi hình hộp đều thỏa $S^3 \ge 216 V^2$, và dấu bằng chỉ xảy ra với các hình lập phương.
:::

::: exercise exr:isym-honeycomb {level=4 source=hales2001}
(a) Hãy chứng minh rằng chu vi của đa giác đều $m$ cạnh có diện tích $1$ là $2\sqrt{m \tan(\pi/m)}$, và chu vi này giảm theo $m$. (b) Trong các phép lát mặt phẳng bằng các tam giác đều, các hình vuông và các lục giác đều có diện tích $1$, hãy tìm độ dài của các cạnh tính cho mỗi ô. (c) Hãy dùng @thm:isym-lindelof trong mặt phẳng và tính lồi của $\tan$ để chứng minh rằng trong các đa giác lồi $m$ cạnh có diện tích $1$, đa giác đều có chu vi nhỏ nhất. (d) Hãy giải thích vì sao các phần (a) đến (c) không chứng minh định lý tổ ong của Hales.
:::

## Cùng trao đổi

1. Bất đẳng thức đẳng chu so sánh một đại lượng của biên với một đại lượng của phần bên trong. Bạn muốn so sánh những cặp đại lượng nào khác của một vật thể?
2. Phép đối xứng hóa Steiner cho một chứng minh không có trường hợp dấu bằng xảy ra, còn bất đẳng thức Brunn-Minkowski cho một chứng minh có trường hợp đó. Một chứng minh cần gì để cho được trường hợp dấu bằng xảy ra?
3. Lindelöf cố định các hướng của các mặt tối đa. Điều gì sẽ thay đổi nếu ta cố định số mặt tối đa thay cho các hướng của chúng?
