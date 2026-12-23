---
title: "Bài tập"
source: content/G8-riemannian-geometry/10-space-forms/exercises.md
source_hash: "293cbea2"
translator: agent
reviewed_by: ""
---

::: exercise exr:scc-volume {level=1}
Tìm thể tích của $L(p, q)$ và $\mathbb{R}P^3$ với $K = 1$. Nhóm $SO(3)$ có thể tích nào nếu mêtric được nhân với một hằng số sao cho phép quay một góc $\theta \le \pi$ có khoảng cách $\theta$ đến $1$? Khi đó $K$ là bao nhiêu?
:::

::: exercise exr:scc-area {level=1}
1. Tìm diện tích của một mặt đóng có định hướng có giống $g \ge 2$ với $K = -1$, và với $K = k < 0$.
2. Một mặt hyperbolic đóng với $K = -1$ được cắt thành $N$ tam giác có mọi góc bằng $\frac{\pi}{7}$. Tìm $N$ với giống $3$.
:::

::: exercise exr:scc-seven {level=1}
Trong các không gian thấu kính $L(7, 1), \dots, L(7, 6)$, những không gian nào đẳng cự với nhau? Có bao nhiêu không gian khác nhau?
:::

::: exercise exr:scc-spherical-triangle {level=1}
1. Dùng @eq:scc-angle-law để chứng minh rằng tổng các góc của một tam giác trong $S^2$ lớn hơn $\pi$.
2. Một tam giác trong $S^2$ có ba góc $120°$. Tìm diện tích và cạnh của nó. Bao nhiêu tam giác như vậy lấp đầy mặt cầu?
:::

::: exercise exr:scc-hyperboloid {level=2}
Chứng minh @eq:scc-side-law với $k = -1$ bằng mô hình hyperboloid.
:::

::: exercise exr:scc-orientable {level=2}
Chứng minh rằng mỗi dạng không gian cầu có số chiều lẻ đều định hướng được.
:::

::: exercise exr:scc-rpn {level=2}
Chứng minh rằng nhóm đẳng cự của $\mathbb{R}P^n$, $n \ge 2$, là $O(n+1)/\{1, -1\}$, và nó đẳng cấu với $SO(n+1)$ khi $n$ chẵn.
:::

::: exercise exr:scc-even-order {level=2}
Cho một nhóm hữu hạn $G$ tác động tự do và liên tục lên một không gian $X$ như trong @prop:lef-free-action.

1. Chứng minh rằng $|G|$ là ước của $\chi(X)$. Hãy dùng việc $\frac{1}{|G|}\sum_{g \in G} \operatorname{tr}(g)$ là số chiều của không gian các vectơ cố định, với mỗi biểu diễn của $G$.
2. Điều gì suy ra cho $S^n$ và cho $S^n \times S^n$ với $n$ chẵn? Phần nào của @thm:scc-even không suy ra được?
3. Tìm một nhóm cấp $4$ tác động tự do bằng các phép đẳng cự lên $S^2 \times S^2$.
:::

::: exercise exr:scc-klein-group {level=2}
Cho $\Gamma = \langle \alpha, \beta \rangle$ là nhóm của $K_{a,b}$ trong @eq:scc-klein.

1. Chứng minh rằng $\alpha\beta\alpha^{-1} = \beta^{-1}$, và mỗi phần tử là $\beta^l\alpha^m$ với đúng một cặp số nguyên $l$, $m$.
2. Chứng minh rằng $\langle \alpha^2, \beta \rangle \cong \mathbb{Z}^2$ có chỉ số $2$.
3. Mặt $\mathbb{R}^2/\langle \alpha, \beta^2 \rangle$ là mặt nào? Chai Klein có là phủ hai lá của chính nó không?
:::

::: exercise exr:scc-quaternion {level=3}
Cho $Q_8$ tác động lên $S^3$ bằng phép nhân từ bên trái, và đặt $M = S^3/Q_8$.

1. Tìm $\mathrm{vol}(M)$ và $H_1(M)$, và chứng minh rằng các phép đẳng cự của $M$ tác động bắc cầu.
2. Chứng minh rằng nhóm đẳng cự của $M$ đẳng cấu với $S_3 \times SO(3)$. Bạn có thể dùng việc mỗi phần tử của $O(4)$ là $x \mapsto pxq^{-1}$ hoặc $x \mapsto p\bar{x}q^{-1}$ với các quaternion đơn vị $p$, $q$.
:::

::: exercise exr:scc-noncompact {level=3}
Cho $M$ là một mặt đầy đủ liên thông có mêtric phẳng và không compact. Chứng minh rằng $M$ là mặt phẳng, một mặt trụ $\mathbb{R}^2/\langle (x, y) \mapsto (x + c, y) \rangle$ hoặc một dải Möbius $\mathbb{R}^2/\langle (x, y) \mapsto (x + c, -y) \rangle$. Chứng minh rằng một điểm hoặc một đường trắc địa đóng của $M$ là một co rút biến dạng của $M$.
:::

::: exercise exr:scc-hw-homology {level=3}
Chứng minh rằng $H_1$ của đa tạp Hantzsche-Wendt là $(\mathbb{Z}/4)^2$.
:::

::: exercise exr:scc-opposite {level=3}
Dán các cạnh đối diện của một đa giác đều có $N$ cạnh bằng các phép tịnh tiến, trong một hình học mà ở đó điều kiện của @thm:scc-gluing được thỏa mãn.

1. Cho $N = 4g$ với $g \ge 2$. Chứng minh rằng mọi đỉnh nằm trong một lớp. Tìm góc, bán kính ngoại tiếp và giống.
2. Cho $N = 4g + 2$ với $g \ge 1$. Chứng minh rằng có hai lớp đỉnh. Tìm góc và giống. Điều gì xảy ra với $g = 1$?
:::

::: exercise exr:scc-seifert-weber {level=3}
Đánh số các mặt của một khối mười hai mặt: $0$ là mặt trên cùng, $1, \dots, 5$ là các mặt kề với nó theo thứ tự, và $f'$ đối diện với $f$. Dán $f'$ với $f$ bằng phép xoay $\frac{3}{10}$ vòng. Chứng minh rằng các cạnh tạo thành sáu lớp, mỗi lớp năm cạnh. Sau đó suy ra từ $\chi = 0$ rằng có một lớp đỉnh.
:::

::: exercise exr:scc-buser {level=4 source=buser1985}
Đưa ra một chứng minh thứ hai cho Bước 3 của @thm:scc-bieberbach, không dùng Bước 1. Giả sử $\Gamma$ có các phần tử với $0 < |A - 1| \le \frac12$, và lấy một $g$ như vậy có $|a|$ nhỏ nhất. Gọi $E$ là không gian các vectơ $x$ với $|(A - 1)x| = |A - 1|\,|x|$. Xét các $h \in \Gamma$ có $|B - 1|$ nhỏ và có $b$ gần $E$ hơn là gần $E^\perp$. Lấy một $b \ne 0$ ngắn nhất, và xét $[g, h]$. Sau đó so sánh chứng minh của bạn với chứng minh hình học trong bài báo.
:::

::: exercise exr:scc-wolf {level=4 source=wolf2011}
Tra danh sách các nhóm hữu hạn tác động tự do bằng các phép đẳng cự lên $S^3$. Đó là các nhóm hữu hạn là $\pi_1$ của một dạng không gian cầu có số chiều $3$. Với mỗi nhóm của danh sách, kiểm tra rằng nó thật sự tác động theo cách này.
:::

::: exercise exr:scc-words {level=2 compute=true}
Tính mọi từ rút gọn có không quá $8$ chữ cái trong nhóm của hình bát giác bằng các số chính xác. Liệt kê mười độ dài nhỏ nhất của các đường trắc địa đóng, mỗi độ dài cùng với số chữ cái ít nhất. Làm sao bạn biết rằng không thiếu độ dài nào?
:::

::: exercise exr:scc-lean {level=2 lean=true}
Chứng minh trong Lean bước của @thm:scc-even với $n = 2$.

```lean
open Matrix in
example (A : Matrix (Fin 3) (Fin 3) ℝ) (h : A * Aᵀ = 1) (hd : A.det = 1) :
    (A - 1).det = 0 := by
  sorry
```
:::
