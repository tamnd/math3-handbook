---
title: "Bài tập"
source: content/G17-geometric-group-theory/02-quasi-isometries/exercises.md
source_hash: "1eec2af1"
translator: agent
reviewed_by: ""
---

::: exercise exr:qiso-sine {level=1}
Chứng minh rằng $f(x) = 2x + \sin x$ là một tựa đẳng cự của $\mathbb{R}$. Hãy cho các hằng số với $C = 0$, và các hằng số với $L = 2$.
:::

::: exercise exr:qiso-square {level=1}
Chứng minh rằng $f(x) = x^2$ không phải là một phép nhúng tựa đẳng cự của $\mathbb{R}$ vào $\mathbb{R}$.
:::

::: exercise exr:qiso-bounded {level=1}
Chứng minh rằng một không gian mêtric tựa đẳng cự với một điểm khi và chỉ khi nó bị chặn.
:::

::: exercise exr:qiso-translations {level=1}
Với những $v \in \mathbb{R}^2$ nào thì tác động $n \cdot x = x + nv$ của $\mathbb{Z}$ lên mặt phẳng là hình học?
:::

::: exercise exr:qiso-composite {level=2}
Cho $f_1 \colon X \to Y$ và $f_2 \colon Y \to Z$ là các phép nhúng tựa đẳng cự với các hằng số $(L_1, C_1)$ và $(L_2, C_2)$. Chứng minh rằng $f_2 \circ f_1$ là một phép nhúng tựa đẳng cự với các hằng số của @eq:qiso-composite. Chứng minh rằng nó là một tựa đẳng cự với các hằng số $(L_1L_2, L_2C_1 + 2C_2)$ nếu $f_1$ và $f_2$ là các tựa đẳng cự.
:::

::: exercise exr:qiso-half-line {level=2}
Chứng minh rằng không có phép nhúng tựa đẳng cự nào của $\mathbb{R}$ vào $[0, \infty)$. Đừng giả sử rằng ánh xạ liên tục.
:::

::: exercise exr:qiso-dihedral {level=2}
Cho $D_\infty$ là nhóm các phép đẳng cự của $\mathbb{R}$ sinh bởi các ánh xạ $x \mapsto -x$ và $x \mapsto 1 - x$. Chứng minh bằng hai cách rằng nó tựa đẳng cự với $\mathbb{Z}$.
:::

::: exercise exr:qiso-polygon {level=2}
Với $n \geq 5$, hãy dựng một hình $n$ cạnh đều trong $\mathbb{H}^2$ có tổng các góc bằng $2\pi$. Chứng minh rằng cạnh $s$ và bán kính đường tròn ngoại tiếp $R$ của nó thỏa mãn $\cosh \frac{s}{2} = \cot \frac{\pi}{n}$ và $\cosh R = \cot^2 \frac{\pi}{n}$. Tính cả hai cho mặt có giống $3$. Điều gì xảy ra với $s$ khi $n$ lớn?
:::

::: exercise exr:qiso-heisenberg {level=3}
Chứng minh rằng không có phép nhúng tựa đẳng cự nào của nhóm Heisenberg $H(\mathbb{Z})$ vào $\mathbb{Z}^3$. Hãy so sánh số điểm trong các hình cầu.
:::

::: exercise exr:qiso-tree-plane {level=3}
Chứng minh rằng không có phép nhúng tựa đẳng cự nào của $\mathbb{H}^2$ vào cây $T_3$. Hãy nhìn ảnh của hai cung của một đường tròn lớn giữa hai điểm đối diện nhau.
:::

::: exercise exr:qiso-tree-cone {level=3}
Cho $k \geq 3$. Một cung là ảnh của một đường đơn ánh. Chứng minh rằng hai điểm bất kỳ của $\operatorname{Cone}_\omega(T_k)$ là hai đầu của đúng một cung. Chứng minh rằng với mỗi điểm, $\operatorname{Cone}_\omega(T_k)$ bỏ đi điểm đó có ít nhất ba thành phần liên thông đường.
:::

::: exercise exr:qiso-volume {level=4 source=milnor1968}
Cho $M$ là một đa tạp Riemann compact liên thông. Cho phủ phổ dụng $X$ của nó có mêtric Riemann được nâng từ $M$, và cho $V(s)$ là thể tích của một hình cầu bán kính $s$ quanh $x_0 \in X$. Cho $b(s)$ là số phần tử của $\pi_1(M)$ có độ dài từ không quá $s$. Chứng minh rằng có một hằng số $A$ với
$$ b(s) \leq A \, V(As + A) \quad \text{và} \quad V(s) \leq A \, b(As + A) \qquad \text{với mọi } s \geq 0 . $$
Bạn có thể dùng việc mỗi hình cầu trong $X$ có thể tích hữu hạn.
:::

::: exercise exr:qiso-orbit-constants {level=2 compute=true}
Cho $g = 2$. Lập danh sách của @alg:qiso-octagon với $n = 5$ và giữ lại $5000$ phần tử đầu tiên. Tính $L$ tốt nhất của @alg:qiso-constants cho các cặp $(|\gamma|, d(0, \gamma 0))$ và $C = 0, 1, 2, 3$. Vế nào trong hai vế của @eq:qiso-embedding quyết định? Hằng số $L$ nào dùng được cho cả nhóm?
:::

::: exercise exr:qiso-lean-composite {level=2 lean=true}
Chứng minh trong Lean ước lượng trên của @exr:qiso-composite: nếu $d(f_1(x), f_1(x')) \leq L_1 d(x, x') + C_1$ với mọi $x, x'$, và tương tự với $f_2$, thì ánh xạ hợp thành thỏa mãn ước lượng đó với $L_1L_2$ và $L_2C_1 + C_2$.
:::

## Cùng trao đổi

1. Hãy giải thích cho một người bạn chỉ biết mặt phẳng Euclid vì sao $\mathbb{Z}^2$ và $\mathbb{R}^2$ có cùng hình dạng. Hãy giải thích cả vì sao một cây có ba cạnh tại mỗi đỉnh lại có hình dạng khác. Đừng dùng công thức nào.
2. Một dự án nhỏ: vẽ cách lát $\mathbb{Z}^2$ bằng các bản sao của một hình gồm $5$ ô vuông, một bản sao cho mỗi phần tử của một nhóm con chỉ số $5$. Ánh xạ nào từ $\mathbb{Z}^2$ đến nhóm con đưa mỗi ô vuông đến bản sao chứa nó? Tìm các hằng số của nó, và so sánh các hình khác nhau.
