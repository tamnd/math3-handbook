---
title: "Bài tập"
source: content/F8-model-theory/08-omitting-types/exercises.md
source_hash: "28751931"
translator: agent
reviewed_by: ""
---

::: exercise exr:omty-two-names {level=1}
Cho $T$ là lý thuyết của $(\mathbb{Q}, <, 0, 1)$, với các hằng cho $0$ và $1$. Tìm mọi kiểu trong $S_1(T)$, và với mỗi kiểu, đưa ra một công thức cô lập kiểu ấy.
:::

::: exercise exr:omty-naturals-order {level=1}
Đặt $T = \operatorname{Th}(\mathbb{N}, <)$. Tìm các công thức $\delta_n(x)$ sao cho $n$ là nghiệm duy nhất của $\delta_n$ trong $\mathbb{N}$. Chỉ ra rằng $\mathbb{N}$ là một mô hình nguyên tố của $T$, và rằng $S_1(T)$ vô hạn.
:::

::: exercise exr:omty-three-points {level=1}
Cho $T$ là lý thuyết của một tập vô hạn trong ngôn ngữ rỗng. Liệt kê các kiểu trong $S_3(T)$, và với mỗi kiểu, đưa ra một công thức cô lập kiểu ấy.
:::

::: exercise exr:omty-bell {level=1}
Đặt $B_n = \lvert S_n(T) \rvert$ với lý thuyết $T$ của @exr:omty-three-points, và đặt $B_0 = 1$. Chỉ ra rằng $B_{n+1} = \sum_{k=0}^{n} \binom{n}{k} B_k$. Gợi ý: hãy xét lớp của vị trí $n + 1$. Tính $B_1, \dots, B_5$.
:::

::: exercise exr:omty-finite-acl {level=2}
Cho $T$ là một lý thuyết đầy đủ $\aleph_0$-phạm trù trong một ngôn ngữ đếm được, cho $\mathfrak{M} \models T$ và cho $A \subseteq M$ hữu hạn. Chỉ ra rằng $\operatorname{acl}(A)$ (@def:mstr-closure) hữu hạn. Dùng kết quả này để chỉ ra một lần nữa rằng $\operatorname{Th}(\mathbb{Z}, S)$ không phải là $\aleph_0$-phạm trù.
:::

::: exercise exr:omty-colors {level=2}
Cho $r \geq 1$. Cho $T_r$ nói rằng $<$ là một thứ tự trù mật không có điểm đầu mút và các quan hệ một ngôi $U_1, \dots, U_r$ chia miền thành $r$ tập rời nhau. Lý thuyết này cũng nói rằng mỗi $U_j$ là trù mật: giữa hai điểm có một điểm của $U_j$.

1. Cho $\mathfrak{A}, \mathfrak{B}$ là các mô hình đếm được. Chỉ ra rằng mỗi ánh xạ từ một tập con hữu hạn của $A$ vào $B$ bảo toàn thứ tự và các màu thì mở rộng được thành một đẳng cấu.
2. Chỉ ra rằng $T_r$ có một mô hình đếm được. Từ đó suy ra rằng $T_r$ đầy đủ và $\aleph_0$-phạm trù.
3. Chỉ ra rằng $\lvert S_n(T_r) \rvert = \sum_{k=1}^{n} S(n, k) \, k! \, r^k$. Tính $\lvert S_1(T_2) \rvert$ và $\lvert S_2(T_2) \rvert$.
:::

::: exercise exr:omty-groups {level=2}
Cho $G$ là một nhóm vô hạn có lý thuyết là $\aleph_0$-phạm trù.

1. Chỉ ra rằng mỗi phần tử của $G$ có cấp hữu hạn, và rằng các cấp này bị chặn. Gợi ý: kiểu của $a$ xác định cấp của $a$.
2. Từ đó suy ra rằng không trường vô hạn nào có lý thuyết là $\aleph_0$-phạm trù.
:::

::: exercise exr:omty-integer-names {level=2}
Cho $T$ là lý thuyết các thứ tự trù mật không có điểm đầu mút với các hằng $c_i$ với $i \in \mathbb{Z}$, cùng với các câu $c_i < c_{i+1}$. Chỉ ra rằng $T$ đầy đủ và $I(T, \aleph_0) = 9$.
:::

::: exercise exr:omty-few-models {level=2}
Cho $T$ là một lý thuyết đầy đủ trong một ngôn ngữ đếm được có $I(T, \aleph_0) \leq \aleph_0$.

1. Chỉ ra rằng $T$ nhỏ, mà không dùng Mục 8.8.
2. Đặt $T = \operatorname{Th}(\mathbb{Z}, S)$. Chỉ ra rằng mỗi mô hình đếm được là hợp của $k$ bản sao rời nhau của $\mathbb{Z}$, với $1 \leq k \leq \aleph_0$. Từ đó suy ra rằng $T$ nhỏ.
3. Tìm mô hình nguyên tố và mô hình bão hòa đếm được của $T$ này. (Theo @exr:omty-scott, $I(T, \aleph_0) = \aleph_0$.)
:::

::: exercise exr:omty-class-sizes {level=2}
Cho $T$ nói rằng $E$ là một quan hệ tương đương có đúng một lớp có cỡ $n$ với mỗi $n \geq 1$.

1. Gọi $\mathfrak{M}_k$ là mô hình đếm được có $k$ lớp vô hạn, $0 \leq k \leq \aleph_0$. Chỉ ra rằng mỗi mô hình đếm được đẳng cấu với đúng một $\mathfrak{M}_k$.
2. Chỉ ra rằng Duplicator thắng trò chơi $m$ vòng (@def:dfn-ef-game) trên $\mathfrak{M}_j$ và $\mathfrak{M}_k$. Gợi ý: hãy xử lý như nhau mọi lớp có cỡ ít nhất $m$. Từ đó suy ra rằng $T$ đầy đủ và $I(T, \aleph_0) = \aleph_0$.
3. Chỉ ra rằng $\mathfrak{M}_0$ là mô hình nguyên tố và $\mathfrak{M}_{\aleph_0}$ là mô hình bão hòa đếm được.
:::

::: exercise exr:omty-real-field {level=2}
Đặt $T = \operatorname{RCF}$ (đầy đủ theo Chương 6) và $p_\infty(x) = \{\bar{n} < x : n \in \mathbb{N}\}$, với $\bar{n} = 1 + \dots + 1$.

1. Chỉ ra rằng $\mathbb{R}$ bỏ qua $p_\infty$, nên $p_\infty$ không cô lập.
2. Chỉ ra rằng một trường đóng thực thực hiện $p_\infty$ khi và chỉ khi trường ấy thực hiện $\{0 < x\} \cup \{\bar{n} \cdot x < 1 : n \geq 1\}$.
3. Chỉ ra rằng mỗi trường đóng thực $\aleph_0$-bão hòa thực hiện $p_\infty$.
:::

::: exercise exr:omty-singletons {level=2}
Cho $\mathcal{L}$ có các quan hệ một ngôi $P_n$ với $n \in \mathbb{N}$ và các hằng $c_\alpha$ với $\alpha < \omega_1$. Cho $T$ nói rằng các $c_\alpha$ đôi một khác nhau và mỗi $P_n$ có nhiều nhất một phần tử. Đặt $\Sigma(x) = \{\neg P_n(x) : n \in \mathbb{N}\}$.

1. Chỉ ra rằng mỗi mô hình của $T$ thực hiện $\Sigma$, và rằng $\Sigma$ không cô lập trên $T$.
2. Gọi $T_0 \subseteq T$ là tập các câu không nhắc đến hằng nào. Tìm một mô hình của $T_0$ bỏ qua $\Sigma$. Vì sao không mô hình nào như vậy có thể mở rộng ngôn ngữ thành một mô hình của $T$?
:::

::: exercise exr:omty-binary-space {level=2}
Cho $T$ là lý thuyết các không gian vectơ vô hạn trên $\mathbb{F}_2$, như trong Mục 8.6.

1. Cho $b$ liệt kê các phần tử khác nhau của một bộ $a$ gồm $n$ phần tử. Chỉ ra rằng mẫu và không gian $W_b$ xác định $\operatorname{tp}(a)$, và rằng $W_b$ không chứa $e_i - e_j$ nào với $i \neq j$.
2. Gọi $P(k)$ là số các không gian con của $\mathbb{F}_2^k$ không chứa $e_i - e_j$ nào. Tính tay $P(1)$, $P(2)$ và $P(3)$. Kiểm tra rằng $\sum_k S(n, k) \, P(k)$ cho $2, 5, 16$ với $n = 1, 2, 3$, và kiểm tra số $16$ bằng cách đếm mọi không gian con của $\mathbb{F}_2^3$.
:::

::: exercise exr:omty-between {level=3}
Trên $\mathbb{Q}$, cho $B(x, y, z)$ có nghĩa là $x < y < z$ hoặc $z < y < x$, và đặt $T = \operatorname{Th}(\mathbb{Q}, B)$.

1. Chỉ ra rằng các tự đẳng cấu của $(\mathbb{Q}, B)$ là các song ánh tăng và các song ánh giảm của $\mathbb{Q}$.
2. Chỉ ra rằng $T$ là $\aleph_0$-phạm trù.
3. Đặt $F_n = \lvert S_n(\mathrm{DLO}) \rvert$, nên $F_n = 1, 3, 13, 75$ với $n = 1, \dots, 4$. Chỉ ra rằng $\lvert S_n(T) \rvert = (F_n + 1)/2$, từ đó ta được $1, 2, 7, 38$.
:::

::: exercise exr:omty-scott {level=3}
Cho $T$ nói rằng quan hệ hai ngôi $R$ là đồ thị của một song ánh $S$ không có chu trình, tức là $S^m(x) \neq x$ với $m \geq 1$. Mỗi mô hình là hợp của các bản sao rời nhau của $(\mathbb{Z}, R)$. Đặt $\delta(u, v) = m$ nếu $v = S^m(u)$, và $\delta(u, v) = \infty$ nếu không có $m$ nào như vậy, với $\lvert \infty \rvert = \infty$. Các bộ $a$ trong $\mathfrak{A}$ và $b$ trong $\mathfrak{B}$ có cùng độ dài là *$k$-gần nhau* nếu với mọi $i, j$, các giá trị $\delta(a_i, a_j)$ và $\delta(b_i, b_j)$ bằng nhau hoặc cả hai đều có giá trị tuyệt đối ít nhất là $2^{k+1}$.

1. Chỉ ra rằng $a_i \mapsto b_i$ là một đẳng cấu bộ phận nếu $a$ và $b$ là $0$-gần nhau.
2. Cho $a$ và $b$ là $(k+1)$-gần nhau, và cho $c \in A$. Tìm $c' \in B$ sao cho $ac$ và $bc'$ là $k$-gần nhau. Gợi ý: phần tử $c$ có gần một $a_i$ nào đó không?
3. Từ đó suy ra rằng $T$ đầy đủ.
4. Cho $\mathfrak{A}$ có hai bản sao và $\mathfrak{B}$ có một bản sao. Cho $a$ là hai điểm thuộc hai bản sao khác nhau, và cho $b$ là hai điểm có $\delta(b_1, b_2) = d$ hữu hạn. Chỉ ra rằng Spoiler thắng từ $(a, b)$ khi còn $m$ vòng, nếu $2^m \geq \lvert d \rvert$.
:::

::: exercise exr:omty-prime-divisors {level=3}
Đặt $T = \operatorname{Th}(\mathfrak{N})$. Với một tập $X$ gồm các số nguyên tố, đặt
$$ \Sigma_X(x) = \{\bar{p} \mid x : p \in X\} \cup \{\neg (\bar{p} \mid x) : p \notin X, \ p \text{ nguyên tố}\} , $$
trong đó $\bar{p} \mid x$ là công thức $\exists y \, (\bar{p} \cdot y = x)$.

1. Chỉ ra rằng mỗi $\Sigma_X$ là một kiểu bộ phận của $T$.
2. Chỉ ra trực tiếp, không dùng @cor:omty-not-small, rằng $T$ có $2^{\aleph_0}$ mô hình đếm được, sai khác một đẳng cấu.
3. Vì sao tất cả các mô hình ấy, trừ $\mathfrak{N}$, có cùng một kiểu thứ tự?
4. Với những $X$ nào thì $\Sigma_X$ được thực hiện trong $\mathfrak{N}$? Những $\Sigma_X$ nào là cô lập?
:::

::: exercise exr:omty-exactly-n {level=4 source=vaught1961}
Cho $n \geq 3$ và $r = n - 2$. Cho $T$ là lý thuyết $T_r$ của @exr:omty-colors với các hằng $c_i$ với $i \in \mathbb{N}$, cùng với các câu $c_i < c_{i+1}$ và $U_1(c_i)$. Chỉ ra rằng $T$ đầy đủ và $I(T, \aleph_0) = n$. Với $n = 3$, đây là @prop:omty-ehrenfeucht.
:::

::: exercise exr:omty-triangle-free {level=2 compute=true}
Hãy dùng gói `types`. Cho $T$ là lý thuyết của đồ thị đếm được không có tam giác trong Chương 9, đồ thị chứa mỗi đồ thị hữu hạn không có tam giác. Giả sử, như Chương 9 chứng minh, rằng $T$ có tính chất khử lượng từ và mỗi đồ thị hữu hạn không có tam giác đều xuất hiện. Vậy các mảnh là các đồ thị như vậy trên $\{1, \dots, k\}$.

1. Đếm tay các đồ thị này với $k \leq 4$: bạn sẽ tìm được $1, 2, 7, 41$.
2. Tính $\lvert S_n(T) \rvert$ với $n \leq 6$ bằng `CountTypes` và `TriangleFree`. Lý thuyết $T$ có phải là $\aleph_0$-phạm trù không?
:::

## Cùng trao đổi

- Một người bạn nói: “Một kiểu mà mỗi mô hình đều thực hiện thì phải có một công thức kéo theo kiểu ấy.” Khi nào câu này đúng? Hãy xem @ex:omty-uncountable.
- *Giảng lại.* Dùng ba mô hình của Ehrenfeucht để giải thích vì sao mô hình nguyên tố là nhỏ nhất và mô hình bão hòa là lớn nhất.
- So sánh chứng minh của định lý bỏ qua kiểu với chứng minh của định lý đầy đủ trong F2. Có gì mới?
