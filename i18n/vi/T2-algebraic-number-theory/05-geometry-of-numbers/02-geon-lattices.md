---
title: "Dàn"
source: content/T2-algebraic-number-theory/05-geometry-of-numbers/02-geon-lattices.md
source_hash: "16c1df8f"
translator: agent
reviewed_by: ""
---

## Cơ sở và đối thể tích

::: definition def:geon-lattice (Dàn trong $\mathbb{R}^n$)
Cho $v_1, \dots, v_n$ là một cơ sở của không gian vectơ $\mathbb{R}^n$, $n \geq 1$. Ta gọi tập
$$ \Lambda = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_n = \{ a_1v_1 + \dots + a_nv_n : a_1, \dots, a_n \in \mathbb{Z} \} $$
là một **dàn Euclid**, nói gọn là một dàn trong $\mathbb{R}^n$. Các vectơ $v_1, \dots, v_n$ là một *cơ sở của dàn* $\Lambda$.
:::

::: lean def:geon-lattice
:::

Cho $B$ là ma trận có các cột $v_1, \dots, v_n$. Khi đó $\det B \neq 0$ và $\Lambda = B\mathbb{Z}^n$. Vậy mọi dàn là ảnh của dàn chuẩn $\mathbb{Z}^n$ qua một ánh xạ tuyến tính khả nghịch. Một dàn có nhiều cơ sở.

::: proposition prop:geon-bases (Hai cơ sở của một dàn) {lean="none: Mathlib không có bổ đề rằng hai cơ sở cho cùng một dàn khi và chỉ khi chúng sai khác một ma trận nguyên có định thức 1 hoặc -1"}
Cho $B$ và $B'$ là các ma trận thực $n \times n$ khả nghịch. Khi đó $B\mathbb{Z}^n = B'\mathbb{Z}^n$ khi và chỉ khi $B' = BU$ với một ma trận nguyên $U$ có $\det U = \pm1$. Vậy $\lvert\det B\rvert$ là cùng một số đối với mọi cơ sở của một dàn.
:::

Chứng minh là @exr:geon-bases. Theo mệnh đề, định nghĩa tiếp theo không phụ thuộc vào cơ sở.

::: definition def:geon-covolume (Đối thể tích)
Ta gọi **đối thể tích của dàn** $\Lambda = B\mathbb{Z}^n$ là số $\operatorname{covol}(\Lambda) = \lvert\det B\rvert$.
:::

::: lean def:geon-covolume
:::

Đối thể tích có một ý nghĩa hình học. *Ô* của một cơ sở $v_1, \dots, v_n$ là hình hộp
$$ P = \{ t_1v_1 + \dots + t_nv_n : 0 \leq t_i < 1 \} = B\,[0, 1)^n . $$
Thể tích của nó là $\lvert\det B\rvert$ (N2, @thm:linear-change-volume). Một vectơ $x = \sum t_iv_i$ với $t_i$ thực viết được theo đúng một cách dưới dạng $\lambda + p$ với $\lambda \in \Lambda$ và $p \in P$, cụ thể là với $\lambda = \sum \lfloor t_i \rfloor v_i$. Nói cách khác,
$$ \mathbb{R}^n \text{ là hợp rời của các tập } \lambda + P, \quad \lambda \in \Lambda . $$ {#eq:geon-tiling}
Vậy đối thể tích là thể tích của phần không gian dành cho mỗi điểm của dàn. Trong @fig:geon-bases, một dàn có hai ô khác nhau với cùng diện tích.

::: figure fig:geon-bases {fig=t2-geon-bases width=0.8}
Dàn có cơ sở $(2, 1)$, $(-1, 2)$, và ô của nó có diện tích $5$. Các vectơ dài $(3, 4)$ và $(4, 7)$ là một cơ sở khác, vì ma trận của phép đổi có các hàng $2, 3$ và $1, 2$ và định thức $1$. Ô mảnh có cùng diện tích $3 \cdot 7 - 4 \cdot 4 = 5$.
:::

## Các nhóm con rời rạc

Nhiều khi một nhóm các vectơ được cho mà không có cơ sở, chẳng hạn ảnh của một iđêan. Định lý tiếp theo nhận ra một dàn từ khoảng cách giữa các điểm của nó. Ta gọi một nhóm con $\Gamma$ của $\mathbb{R}^n$ là *rời rạc* khi mỗi hình cầu chỉ chứa hữu hạn điểm của $\Gamma$. Chỉ cần một hình cầu quanh $0$ không chứa điểm nào của $\Gamma$ ngoài $0$. Vì khi đó hai điểm của $\Gamma$ có khoảng cách ít nhất là $\varepsilon$, bán kính của hình cầu này, và một tập bị chặn chỉ chứa hữu hạn điểm như vậy.

::: theorem thm:geon-discrete (Các nhóm con rời rạc) {lean="none: thư viện này chỉ có một chiều, cho các dàn có hạng đầy đủ"}
Một nhóm con $\Gamma$ của $\mathbb{R}^n$ là rời rạc khi và chỉ khi $\Gamma = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_r$ với các vectơ độc lập tuyến tính $v_1, \dots, v_r$ và $0 \leq r \leq n$. Vậy các dàn trong $\mathbb{R}^n$ là các nhóm con rời rạc sinh ra không gian $\mathbb{R}^n$.
:::

::: proof
Giả sử $\Gamma = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_r$ với các vectơ độc lập. Bổ sung chúng thành một cơ sở của $\mathbb{R}^n$, với ma trận $B$. Điểm $\gamma = a_1v_1 + \dots + a_rv_r$ có tọa độ $B^{-1}\gamma = (a_1, \dots, a_r, 0, \dots, 0)$. Nếu $\gamma$ nằm trong một hình cầu cho trước thì các thành phần của $B^{-1}\gamma$ bị chặn. Vậy có hữu hạn cách chọn các số nguyên $a_i$, và $\Gamma$ là rời rạc.

Ngược lại, cho $\Gamma$ rời rạc, và cho $r$ là số chiều của không gian do nó sinh ra. Ta chứng minh bằng quy nạp theo $r$ rằng $\Gamma$ được sinh bởi $r$ vectơ độc lập. Nếu $r = 0$ thì $\Gamma = \{0\}$, và danh sách các vectơ là rỗng. Cho $r \geq 1$. Không gian do $\Gamma$ sinh ra có một cơ sở $w_1, \dots, w_r$ gồm các phần tử của $\Gamma$. Cho $V$ là không gian sinh bởi $w_1, \dots, w_{r-1}$. Nhóm $\Gamma \cap V$ rời rạc và sinh ra $V$, nên theo quy nạp nó là $\mathbb{Z}v_1 + \dots + \mathbb{Z}v_{r-1}$ với các $v_i$ độc lập. Mỗi $\gamma \in \Gamma$ có dạng
$$ \gamma = t_1v_1 + \dots + t_{r-1}v_{r-1} + s\,w_r $$ {#eq:geon-discrete-coordinates}
với các số thực $t_i$ và $s$. Xét các $\gamma \in \Gamma$ với $0 \leq t_i < 1$ với mọi $i$ và $0 < s \leq 1$. Chúng nằm trong một tập bị chặn, nên chỉ có hữu hạn. Vectơ $w_r$ là một trong số đó. Vậy ta có thể chọn một vectơ có $s$ nhỏ nhất. Gọi nó là $v_r$, và cho $s_0 > 0$ là giá trị $s$ của nó.

Các vectơ $v_1, \dots, v_r$ độc lập, vì $s_0 \neq 0$. Ta chứng tỏ chúng sinh ra $\Gamma$. Cho $\gamma \in \Gamma$ như trong @eq:geon-discrete-coordinates, và trừ đi $\lfloor s/s_0 \rfloor v_r$. Tọa độ cuối mới nằm trong $[0, s_0)$. Sau đó trừ đi các bội nguyên của $v_1, \dots, v_{r-1}$ để các tọa độ khác rơi vào $[0, 1)$. Kết quả $\gamma'$ nằm trong $\Gamma$. Tọa độ cuối của nó là $0$, vì một tọa độ cuối dương sẽ mâu thuẫn với cách chọn $s_0$. Vậy $\gamma' \in \Gamma \cap V$ nằm trong $\mathbb{Z}v_1 + \dots + \mathbb{Z}v_{r-1}$, và $\gamma$ nằm trong $\mathbb{Z}v_1 + \dots + \mathbb{Z}v_r$.

Với câu cuối, $r = n$ xảy ra khi và chỉ khi $\Gamma$ sinh ra $\mathbb{R}^n$.
:::

::: example ex:geon-not-discrete (Một nhóm trù mật)
Nhóm $\mathbb{Z} + \mathbb{Z}\sqrt2$ trong $\mathbb{R}$ được sinh bởi hai vectơ không độc lập tuyến tính trên $\mathbb{R}$. Nó không rời rạc. Các lũy thừa của $\sqrt2 - 1 = 0.41\ldots$ nằm trong nhóm, và chúng tiến tới $0$. Đây là phần trên của @fig:nfld-real-dense.
:::

## Các dàn con

::: proposition prop:geon-index (Đối thể tích của một dàn con) {lean="none: Mathlib không có bổ đề rằng đối thể tích của một dàn con bằng chỉ số nhân với đối thể tích của dàn, và chứng minh qua một phép đổi cơ sở thì dài"}
Cho $\Lambda$ là một dàn trong $\mathbb{R}^n$ và cho $\Lambda'$ là một nhóm con của $\Lambda$ có chỉ số hữu hạn $m$. Khi đó $\Lambda'$ là một dàn, và
$$ \operatorname{covol}(\Lambda') = m \operatorname{covol}(\Lambda) . $$
Ngược lại, nếu $\Lambda' \subseteq \Lambda$ là các dàn thì chỉ số là hữu hạn.
:::

Chứng minh là @exr:geon-index. Một đồng dư thường xác định một dàn con, và khi đó chỉ số là một số đếm các thặng dư.

::: example ex:geon-congruence (Một dàn từ một đồng dư)
Cho $m \geq 1$ và $u$ là các số nguyên. Các cặp $(x, y) \in \mathbb{Z}^2$ với $y \equiv ux \pmod m$ là hạt nhân của đồng cấu toàn ánh $\mathbb{Z}^2 \to \mathbb{Z}/m\mathbb{Z}$, $(x, y) \mapsto y - ux$. Vậy chúng là một dàn có chỉ số $m$ và đối thể tích $m$. Một cơ sở là $(1, u)$, $(0, m)$.
:::

::: check chk:geon-lattices
1. $(1, 2)$, $(3, 4)$ có phải là một cơ sở của $\mathbb{Z}^2$ không? Nếu không, chỉ số của dàn mà chúng sinh ra là bao nhiêu?
2. Cho $\Gamma$ là nhóm sinh bởi $(1, 0)$, $(0, 1)$ và $(\frac12, \frac12)$ trong $\mathbb{R}^2$. Chứng tỏ rằng nó là một dàn, và tìm đối thể tích của nó.
3. Những nhóm con nào của $\mathbb{R}$ là rời rạc?
:::
