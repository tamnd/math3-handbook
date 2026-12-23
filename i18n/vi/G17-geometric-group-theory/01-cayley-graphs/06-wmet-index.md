---
title: "Các nhóm con có chỉ số hữu hạn"
source: content/G17-geometric-group-theory/01-cayley-graphs/06-wmet-index.md
source_hash: "57b78a6b"
translator: agent
reviewed_by: ""
---

Nhìn từ xa, các số nguyên chẵn trông giống như toàn bộ các số nguyên. Mục này chứng minh rằng một nhóm con có chỉ số hữu hạn có chung các tính chất hữu hạn với cả nhóm. Chứng minh đếm các ô của phức Cayley.

## Phần tử sinh và từ quan hệ

Cho $H$ là một nhóm con của $G$ có chỉ số hữu hạn $m$. Ta dùng các lớp kề phải $Hg$, vì các cạnh của đồ thị Cayley nhân từ bên phải: các cạnh mang nhãn $s$ đi từ $Hg$ đến $Hgs$ (@fig:wmet-index).

::: figure fig:wmet-index {fig=g17-wmet-index width=0.95}
Nhóm con $H = \langle a^2, b, aba^{-1} \rangle$ có chỉ số $2$ trong $F_2$, gồm các từ có một số chẵn chữ cái $a^{\pm 1}$. (a) Hình cầu bán kính $4$ trong đồ thị Cayley của $F_2$, với các cạnh từ $g$ đến $ga$, sang phải, và đến $gb$, lên trên. Các chấm đặc nằm trong $H$, các chấm rỗng nằm trong lớp kề còn lại $Ha$. (b) Thương của đồ thị Cayley theo $H$ có một đỉnh cho mỗi lớp kề. Trong $4$ cạnh của nó, một cạnh là một cây tối đại (nét đậm), và $3$ cạnh còn lại cho các phần tử sinh tự do của $H$.
:::

::: theorem thm:wmet-finite-index (Chỉ số hữu hạn và phép trình bày hữu hạn)
Cho $H$ là một nhóm con có chỉ số hữu hạn $m$ trong $G$.

1. Nếu $G$ hữu hạn sinh thì $H$ hữu hạn sinh.
2. Nếu $G$ có trình bày hữu hạn thì $H$ có trình bày hữu hạn. Nếu $G$ có một phép trình bày với $k$ phần tử sinh và $l$ từ quan hệ thì $H$ có một phép trình bày với $m(k - 1) + 1$ phần tử sinh và $ml$ từ quan hệ.
:::

::: proof
Cho $\langle S \mid R \rangle$ là một phép trình bày của $G$ với $k$ chữ cái, trong đó $k$ hữu hạn nhưng $R$ có thể vô hạn. Gọi $X$ là phức Cayley của nó. Theo @thm:wmet-cayley-complex, phức này đơn liên, và $G$ tác động lên nó bằng một tác động phủ. Nhóm con $H$ cũng vậy, và theo @thm:covr-orbit, thương $X_H = H \backslash X$ có $\pi_1(X_H) \cong H$.

Phức $X_H$ có $m$ đỉnh, một đỉnh cho mỗi lớp kề phải. Cũng theo cách đó, nó có $mk$ cạnh, và $m$ đĩa cho mỗi $r \in R$. Đồ thị của nó liên thông và hữu hạn, nên có một cây tối đại với $m - 1$ cạnh (@lem:svk-maximal-tree). Theo @thm:svk-graph-free, nhóm của đồ thị là tự do trên $mk - (m - 1) = m(k - 1) + 1$ cạnh nằm ngoài cây. Theo @thm:svk-attach-cell, mỗi đĩa thêm một từ quan hệ. Vậy $H$ được sinh bởi $m(k - 1) + 1$ phần tử, và nếu $R$ có $l$ phần tử thì $ml$ từ quan hệ là đủ.
:::

Các phần tử sinh được cho một cách tường minh. Một cạnh mang nhãn $s$ nằm ngoài cây cho phần tử $t s (t')^{-1} \in H$, trong đó $t$ và $t'$ là các từ dọc theo cây từ $H$ đến hai đầu của cạnh. Trong @fig:wmet-index, điều này cho $b$, $aba^{-1}$ và $a^2$.

Một nhóm tự do có tập từ quan hệ rỗng, và phép đếm là công thức của Schreier (@prop:pres-schreier-index). Với $\mathbb{Z}^2$, thương $X_H$ là một xuyến được ghép từ $m$ hình vuông.

Các nhóm con có chỉ số vô hạn thì khác: G5 đã chứng minh rằng nhóm con hoán tử của $F_2$ là tự do có hạng vô hạn.

::: lemma lem:wmet-finitely-many (Đếm các nhóm con có chỉ số hữu hạn)
Cho $m \ge 1$.

1. Một nhóm hữu hạn sinh chỉ có hữu hạn nhóm con có chỉ số $m$.
2. Mỗi nhóm con $H$ có chỉ số $m$ trong một nhóm $G$ chứa một nhóm con chuẩn tắc $N$ của $G$ với $[G : N] \le m!$.
:::

::: proof
Cho $H$ có chỉ số $m$. Đánh số các lớp kề trái của $H$ từ $1$ đến $m$, với số $1$ cho $H$. Phép nhân bên trái hoán vị chúng, nên nó cho một đồng cấu $\varphi \colon G \to S_m$, và $H$ là tập các $g$ có $\varphi(g)(1) = 1$. Vậy $\varphi$ xác định $H$. Hạt nhân $N$ của $\varphi$ nằm trong $H$, và $G/N$ nhúng được vào $S_m$. Đây là phần 2. Nếu $k$ phần tử sinh ra $G$ thì một đồng cấu được xác định bởi ảnh của chúng. Vậy có không quá $(m!)^k$ đồng cấu đến $S_m$, và số nhóm con có chỉ số $m$ không lớn hơn số đồng cấu đó.
:::

## Các nhóm giống nhau sai khác chỉ số hữu hạn

::: definition def:wmet-commensurable (Nhóm thông ước với nhau)
Hai nhóm $G_1$ và $G_2$ là hai **nhóm thông ước với nhau** nếu có các nhóm con $H_1 \le G_1$ và $H_2 \le G_2$ có chỉ số hữu hạn với $H_1 \cong H_2$.
:::

Đây là một quan hệ tương đương. Để chứng minh tính bắc cầu, giả sử $H_1 \cong H_2$ với các nhóm con của $G_1$ và $G_2$, và $K_2 \cong K_3$ với các nhóm con của $G_2$ và $G_3$, tất cả đều có chỉ số hữu hạn. Khi đó $H_2 \cap K_2$ có chỉ số hữu hạn trong $G_2$. Các bản sao của nó trong $H_1$ và trong $K_3$ đẳng cấu với nhau, và chúng có chỉ số hữu hạn trong $G_1$ và $G_3$.

::: example ex:wmet-free-commensurable (Các nhóm tự do)
Với $k \ge 2$, xét các từ trong $F_2$ mà các số mũ của $a$ có tổng chia hết cho $k - 1$. Chúng tạo thành một nhóm con có chỉ số $k - 1$. Nhóm con này là tự do có hạng $(k - 1)(2 - 1) + 1 = k$. Vậy tất cả các nhóm tự do $F_k$ với $k \ge 2$ đều thông ước với nhau. Chúng không thông ước với $\mathbb{Z}$. Lý do là một nhóm con có chỉ số hữu hạn trong $\mathbb{Z}$ là cyclic vô hạn, còn một nhóm con có chỉ số hữu hạn trong $F_k$ có hạng ít nhất là $k$.
:::

::: definition def:wmet-virtually (Tính chất ảo)
Cho $P$ là một tính chất của nhóm. Ta nói rằng một nhóm có **tính chất ảo** $P$, hay nhóm đó là $P$ ảo, nếu nó có một nhóm con có chỉ số hữu hạn với tính chất $P$.
:::

Các nhóm tầm thường ảo là các nhóm hữu hạn. Nhóm nhị diện vô hạn được sinh bởi các phép phản xạ của $\mathbb{R}$ qua $0$ và qua $\frac12$. Nó là $\mathbb{Z}$ ảo, vì các phép tịnh tiến của nó tạo thành một nhóm con có chỉ số $2$. Nhóm này không abel, nhưng nó abel ảo. Định lý Gromov, cột mốc của cuốn sách này, nói rằng một nhóm hữu hạn sinh có tăng trưởng đa thức thì lũy linh ảo.

Theo @thm:wmet-finite-index, các tính chất “hữu hạn sinh” và “có trình bày hữu hạn” truyền xuống các nhóm con $H$ có chỉ số hữu hạn. Chúng cũng truyền lên. Các phần tử sinh của $H$ cùng với một phần tử từ mỗi lớp kề của $H$ sinh ra $G$, còn với các phép trình bày, xem @exr:wmet-extension.

::: check chk:wmet-index
1. Cho $H$ có chỉ số $3$ trong một nhóm với $2$ phần tử sinh và $1$ từ quan hệ. Phép trình bày nào của $H$ được cho bởi @thm:wmet-finite-index?
2. Hai nhóm $\mathbb{Z}^2$ và $\mathbb{Z}$ có thông ước với nhau không?
3. Nhóm $F_2$ có bao nhiêu nhóm con có chỉ số $2$?
:::
