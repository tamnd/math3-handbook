---
title: "Bài tập"
source: content/G13-schemes/09-line-bundles-and-divisors/exercises.md
source_hash: "095c8561"
translator: agent
reviewed_by: ""
---

::: exercise exr:lbd-number {level=1}
Tìm ước của $12/35$ trên $\operatorname{Spec}\mathbb{Z}$. Những số hữu tỉ nào có ước $0$?
:::

::: exercise exr:lbd-line-function {level=1}
Tìm ước của $xy/(x + y)^2$ trên $\mathbb{P}^1_k$ với các tọa độ thuần nhất $x, y$, và kiểm tra bậc của nó.
:::

::: exercise exr:lbd-cubic {level=1}
Cho $C \subset \mathbb{P}^2_k$ là đường cong của một dạng bất khả quy $F$ bậc $3$. Tìm lớp của nó trong $\operatorname{Cl}(\mathbb{P}^2_k)$, và một hàm cho thấy $C \sim L_1 + L_2 + L_3$ với ba đường thẳng.
:::

::: exercise exr:lbd-two-lines {level=1}
Tìm nhóm lớp của $\mathbb{P}^2_k$ bỏ đi hai đường thẳng khác nhau, và tất cả các phần tử khả nghịch trên tập mở này.
:::

::: exercise exr:lbd-square {level=2}
Cho $A = \mathbb{Z}[\sqrt{-5}]$, $w = 1 + \sqrt{-5}$ và $P = (2, w)$ như trong @sec:lbd-opening.

1. Tính $P^2$, và tìm một phần tử sinh.
2. Hàm chuyển của $\widetilde{P}$ là $g = w/2$ trên $D(6)$. Chứng tỏ rằng $g^2 = v_3/v_2$ với một phần tử khả nghịch $v_2$ trên $D(2)$ và một phần tử khả nghịch $v_3$ trên $D(3)$.
:::

::: exercise exr:lbd-quadric-class {level=2}
Cho $k$ là một trường. Chứng tỏ rằng $\operatorname{Cl}(\mathbb{P}^1_k \times_k \mathbb{P}^1_k) \cong \mathbb{Z}^2$, và tìm các phần tử sinh. Tìm lớp của đường chéo.
:::

::: exercise exr:lbd-open-affine-space {level=2}
Cho $U$ là một tập con mở khác rỗng của $\mathbb{A}^n_k$. Chứng tỏ rằng $\operatorname{Cl}(U) = 0$ và $\operatorname{Pic}(U) = 0$. Điều này có đúng với mỗi lược đồ con đóng nguyên và chuẩn tắc của $\mathbb{A}^n_k$ không?
:::

::: exercise exr:lbd-two-sections {level=2}
Lấy hai trong các lát cắt $x_0^2, x_0x_1, x_1^2$ của $\mathcal{O}(2)$ trên $\mathbb{P}^1_k$. Với mỗi cách chọn, hãy cho biết chúng có sinh ra $\mathcal{O}(2)$ hay không. Mô tả cấu xạ đến $\mathbb{P}^1_k$ mà chúng cho, trên $\mathbb{P}^1_k$ hoặc bên ngoài các điểm cơ sở, và ảnh của cấu xạ này.
:::

::: exercise exr:lbd-segre {level=2}
Tìm kéo lùi của $\mathcal{O}(1)$ qua phép nhúng Segre $\mathbb{P}^m_k \times_k \mathbb{P}^n_k \to \mathbb{P}^{mn + m + n}_k$ và qua phép nhúng Veronese $\mathbb{P}^n_k \to \mathbb{P}^N_k$ bằng tất cả các đơn thức bậc $d$. Những ước nào trên $\mathbb{P}^n_k$ là các kéo lùi của các siêu phẳng qua phép nhúng Veronese?
:::

::: exercise exr:lbd-random-functions {level=2 compute=true}
Cho $k = \mathbb{F}_p$, và cho $f, g \in k[t]$ là các đa thức khác không có bậc nhiều nhất là $8$.

1. Viết một chương trình tìm ước của $f/g$ trên $\mathbb{P}^1_k$, với một mục cho mỗi đa thức bất khả quy monic và một mục cho điểm $\infty$. Kiểm tra với $1000$ cặp ngẫu nhiên và $p = 2, 3, 5$ rằng bậc là $0$.
2. Tìm một hàm mà tổng các cấp, khi bỏ các nhân tử $[\kappa(x) : k]$, khác $0$.
3. Chứng tỏ rằng một đa thức ngẫu nhiên có bậc nhiều nhất là $8$, kể cả $0$, có trung bình một không điểm trong $\mathbb{F}_p$. Ở đây mỗi không điểm bội chỉ được đếm một lần. So sánh với chương trình.
:::

::: exercise exr:lbd-lean {level=2 lean=true}
Phát biểu và chứng minh trong Lean rằng $v(ab) = v(a) + v(b)$ với cấp $v$ của một vành định giá rời rạc, trong đó giá trị tại $0$ là $\infty$.
:::

::: lean exr:lbd-lean
:::

::: exercise exr:lbd-cone-n {level=3}
Cho $k$ là một trường, $n \geq 1$ và $A = k[u, v, w]/(uv - w^n)$.

1. Chứng tỏ rằng $u \mapsto s^n$, $v \mapsto t^n$, $w \mapsto st$ cho một đẳng cấu từ $A$ lên vành con của $k[s, t]$ sinh bởi các đơn thức $s^at^b$ với $a \equiv b \pmod n$ như một không gian vectơ.
2. Chứng tỏ rằng $A$ là đóng nguyên, kể cả khi đặc số của $k$ chia hết $n$.
3. Chứng minh @eq:lbd-cone-n và $\operatorname{Cl}(\operatorname{Spec} A) \cong \mathbb{Z}/n$.
:::

::: exercise exr:lbd-ample-quadric {level=3}
Cho $k$ là một trường và $X = \mathbb{P}^1_k \times_k \mathbb{P}^1_k$. Chứng tỏ rằng $\mathcal{O}(a, b)$ sinh bởi các lát cắt toàn cục khi và chỉ khi $a, b \geq 0$, và dồi dào khi và chỉ khi $a, b > 0$. Chứng tỏ rằng mỗi bó dồi dào $\mathcal{O}(a, b)$ là rất dồi dào đối với $k$.
:::

::: exercise exr:lbd-cusp {level=3}
Cho $C \subset \mathbb{P}^2_k$ là đường cong $y^2z = x^3$ với điểm lùi $c = (0 : 0 : 1)$, và $\nu : \mathbb{P}^1_k \to C$ là cấu xạ $t \mapsto (t^2 : t^3 : 1)$. *Bậc* của một bó khả nghịch $\mathcal{L}$ trên $C$ là số $d$ mà $\nu^\ast\mathcal{L} \cong \mathcal{O}(d)$.

1. Chứng tỏ rằng $\nu$ là một đẳng cấu trên $C \setminus \{c\}$, và $\mathcal{O}_{C, c}$ gồm các $g \in k[t]_{(t)}$ với $g'(0) = 0$.
2. Với $a \in k^\times \cup \{\infty\}$, đặt $P_a = \nu(a)$. Chứng tỏ rằng $\mathcal{O}_C(P_a) \cong \mathcal{O}_C(P_b)$ chỉ khi $a = b$. Suy ra rằng $\operatorname{Pic}(C)$ không đẳng cấu với $\mathbb{Z}$, với mỗi trường $k$.
3. Chứng tỏ rằng hạt nhân của bậc đẳng cấu với nhóm cộng của $k$.
:::

::: exercise exr:lbd-point-ideal {level=3}
Cho $k$ là một trường.

1. Chứng tỏ rằng không có iđêan tối đại nào của $k[x, y]$ là khả nghịch.
2. Cho $\widetilde{X}$ là phép nổ của $\mathbb{A}^2_k$ tại gốc tọa độ, với ước ngoại lệ $E$. Chứng tỏ rằng $\operatorname{Pic}(\widetilde{X}) \cong \mathbb{Z}$, với phần tử sinh $\mathcal{O}(E)$.
3. Những đường cong $C$ nào qua gốc tọa độ có kéo lùi $b^{-1}(C) = E + C'$ với $C'$ không chứa $E$?
:::

::: exercise exr:lbd-constant-maps {level=3}
Cho $k$ là một trường và $0 \leq m < n$. Chứng tỏ rằng mỗi $k$-cấu xạ $\mathbb{P}^n_k \to \mathbb{P}^m_k$ là hằng, tức là nó phân tích qua một điểm hữu tỉ của $\mathbb{P}^m_k$.
:::

::: exercise exr:lbd-two-origins {level=3}
Cho $X$ là đường thẳng trên $k$ có hai gốc $o_1$ và $o_2$ (@ex:schm-two-origins).

1. Chứng tỏ rằng $\operatorname{Pic}(X) \cong \mathbb{Z}$.
2. Tìm các lớp của $\mathcal{O}_X(o_1)$ và $\mathcal{O}_X(o_2)$.
3. Những bó khả nghịch nào trên $X$ sinh bởi các lát cắt toàn cục? Có bó nào trong số đó dồi dào không?
:::

::: exercise exr:lbd-claborn {level=4 source=claborn1966}
Cho $A$ là một miền Dedekind với trường các thương $K$, và cho $T$ là một tập các iđêan tối đại của $A$, không phải là tất cả. Gọi $B$ là tập các $x \in K$ sao cho $v_{\mathfrak{p}}(x) \geq 0$ với mọi iđêan tối đại $\mathfrak{p} \notin T$.

1. Chứng tỏ rằng $\mathfrak{p}B = B$ với $\mathfrak{p} \in T$, và $\mathfrak{p}B \neq B$ với $\mathfrak{p} \notin T$.
2. Chứng tỏ rằng $J = (J \cap A)B$ với mỗi iđêan $J$ của $B$. Suy ra rằng $B$ là một miền Dedekind với các iđêan tối đại $\mathfrak{p}B$, $\mathfrak{p} \notin T$.
3. Chứng tỏ rằng $\operatorname{Cl}(B)$ là thương của $\operatorname{Cl}(A)$ theo nhóm con sinh bởi các lớp của các $\mathfrak{p} \in T$.
4. Lấy từ nguồn: với mỗi nhóm abel tự do $F$, có một miền Dedekind $A$ với $\operatorname{Cl}(A) \cong F$ mà trong đó mỗi lớp khác $0$ chứa một iđêan tối đại. Suy ra rằng mỗi nhóm abel là nhóm lớp của một miền Dedekind.
:::

## Cùng trao đổi

1. “Một phân thớ đường không có hàm, nhưng nó có các thương.” Hãy giải thích câu này với $\mathcal{O}(1)$ và với iđêan $(2, 1 + \sqrt{-5})$.
2. Các ước Weil dễ vẽ, còn các ước Cartier dễ kéo lùi. Tìm một ví dụ mà việc kéo lùi một ước Weil gặp khó khăn. Hãy dùng mặt nón.
3. Nhóm lớp của một vành các số nguyên và nhóm lớp của một đường cong nay có chung một định nghĩa. Những sự kiện nào về nhóm thứ nhất có một sự kiện tương ứng cho nhóm thứ hai, và những sự kiện nào không có?

Dự án: với các nón $uv = w^n$, $n \leq 6$, hãy tìm các phần tử sinh của các iđêan của $mL$ với $0 \leq m < n$, và hạng của các thớ thặng dư của chúng tại đỉnh. Đoán một quy tắc và chứng minh nó bằng các đơn thức $s^at^b$. Sau đó làm tương tự với vành con của $k[s, t]$ mà các đơn thức có bậc chia hết cho $3$ sinh ra như một không gian vectơ.
