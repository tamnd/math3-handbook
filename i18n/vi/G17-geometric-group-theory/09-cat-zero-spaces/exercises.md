---
title: "Bài tập"
source: content/G17-geometric-group-theory/09-cat-zero-spaces/exercises.md
source_hash: "544d104e"
translator: agent
reviewed_by: ""
---

::: exercise exr:catz-tripod {level=1}
Một kiềng ba chân có các chân dài $1, 2, 3$. Tính ba trung tuyến của nó, và so sánh chúng với các trung tuyến của tam giác so sánh.
:::

::: exercise exr:catz-circle {level=1}
Chứng minh rằng một đường tròn có độ dài $L$ không phải là một không gian CAT(0). Tìm $p, x, y$ và một trung điểm $m$ mà với chúng @eq:catz-cn sai.
:::

::: exercise exr:catz-max-norm {level=1}
Chứng minh rằng $\mathbb{R}^2$ với khoảng cách $\max(|x_1 - y_1|, |x_2 - y_2|)$ không phải là một không gian CAT(0). Tìm mọi trung điểm của $(0, 0)$ và $(2, 0)$.
:::

::: exercise exr:catz-tree-lengths {level=1}
Nhóm tự do trên $a, b$ tác động lên cây là đồ thị Cayley của nó. Tìm độ dài tịnh tiến và trục của $a$, $ab$ và $aba^{-1}$.
:::

::: exercise exr:catz-convex-subset {level=2}
Chứng minh rằng một tập con lồi của một không gian CAT(0) là một không gian CAT(0). Mặt phẳng bỏ đi một đĩa mở có phải là một không gian như vậy không, nếu khoảng cách được cho bởi độ dài của các đường đi?
:::

::: exercise exr:catz-limit {level=2}
Cho $g$ là một phép đẳng cự của một không gian CAT(0) $X$ và $x \in X$. Chứng minh rằng $\frac1n d(x, g^nx) \to \ell(g)$. Hãy so sánh $m$ và $gm$ với $m$ là trung điểm của $[x, gx]$.
:::

::: exercise exr:catz-convex-distance {level=2}
Chứng minh @eq:catz-convex. Cho $C$ là một tập con lồi của một không gian CAT(0). Chứng minh rằng khoảng cách đến $C$ là một hàm lồi trên mỗi đường trắc địa.
:::

::: exercise exr:catz-genus-two {level=2}
Dán ba hình vuông theo các từ $abAP$, $pBqD$ và $cdCQ$. Chứng minh rằng kết quả là một mặt có giống $2$ với một đỉnh. Một mặt đóng có giống $g \geq 2$ được ghép từ các hình vuông, với ít nhất năm hình vuông tại mỗi đỉnh. Mặt này có thể có nhiều nhất bao nhiêu đỉnh?
:::

::: exercise exr:catz-two-trees {level=3}
Cho $F$ là nhóm tự do hạng $2$ và $T$ là cây của nó. Chứng minh rằng $F \times F$ tác động một cách hình học lên $T \times T$. Với hai đường thẳng $c, c'$ qua đỉnh $1$ của $T$, tập $c \times c'$ là một mặt phẳng phẳng. Khi nào một nhóm con $\mathbb{Z}^2$ của $F \times F$ tác động lên nó với thương compact?
:::

::: exercise exr:catz-central {level=3}
Cho $z$ là một phần tử cấp vô hạn thuộc tâm của một nhóm CAT(0) $G$. Tìm một đồng cấu $\varphi \colon G \to \mathbb{Z}$ với $\varphi(z) \neq 0$, và một nhóm con $N \times \langle z \rangle$ có chỉ số hữu hạn. Vì sao điều này một lần nữa loại trừ nhóm Heisenberg?
:::

::: exercise exr:catz-braids {level=3}
Chứng minh rằng nhóm bện $B_3$ của @eq:pres-braid-group là $\langle x, y \mid x^2 = y^3 \rangle$. Dán một dải có chiều rộng $1$ vào hai đường tròn, một cạnh quấn hai vòng quanh đường tròn thứ nhất và cạnh kia quấn ba vòng quanh đường tròn thứ hai. Chứng minh rằng $B_3$ tác động một cách hình học lên tích của một cây và một đường thẳng.
:::

::: exercise exr:catz-solvable {level=4 source=gromollwolf1971}
Cho $S$ là một nhóm con giải được của một nhóm CAT(0) $G$. Chứng minh rằng $S$ là hữu hạn sinh và có một nhóm con abel chỉ số hữu hạn. Trước hết hãy xét một dãy tăng các nhóm con mà mỗi nhóm có một nhóm con abel chỉ số hữu hạn, và chứng minh rằng dãy này dừng lại.
:::

::: exercise exr:catz-random-centre {level=2 compute=true}
Lấy $1000$ đỉnh ngẫu nhiên của một cây ngẫu nhiên có $5000$ đỉnh, và $1000$ điểm ngẫu nhiên của một đĩa bán kính $3$ trong $\mathbb{H}^2$. Tính bán kính ngoại tiếp và một nửa khoảng cách lớn nhất.
:::

::: exercise exr:catz-lean-cn {level=2 lean=true}
Chứng minh trong Lean rằng @eq:catz-cn là một đẳng thức trong mỗi không gian vectơ thực có tích trong.
:::

## Cùng trao đổi

1. Một người đo đạc chỉ biết khoảng cách giữa các điểm. Làm thế nào người đó phát hiện được rằng mình không sống trên một mặt cầu?
2. Hai con kiến đi dọc theo hai đường thẳng song song trong một không gian CAT(0). Chúng có thể nói gì về không gian ở giữa?
