---
title: Iđêan và iđêan nguyên tố của một địa phương hóa
source: content/A7-commutative-algebra/02-localization/03-lclz-ideals.md
source_hash: "0fa69479"
translator: agent
reviewed_by: ""
---

Một đồng cấu vành chuyển iđêan theo cả hai chiều. Theo chiều xuôi, một iđêan sinh ra một iđêan của vành đích. Theo chiều ngược, nghịch ảnh của một iđêan là một iđêan.

::: definition def:lclz-extended-contracted (Iđêan mở rộng và iđêan co)
Cho $\varphi : A \to B$ là một đồng cấu vành. Với một iđêan $I$ của $A$, **iđêan mở rộng** là iđêan $\varphi(I)B$ của $B$ sinh bởi $\varphi(I)$. Với một iđêan $J$ của $B$, **iđêan co** là $\varphi^{-1}(J)$, một iđêan của $A$.
:::

::: lean def:lclz-extended-contracted
:::

Co của một iđêan nguyên tố là nguyên tố, vì $A/\varphi^{-1}(J)$ nhúng vào $B/J$. Mở rộng của một iđêan nguyên tố không nhất thiết là nguyên tố: $(3)$ mở rộng thành $3\mathbb{Z}[i]$, một iđêan nguyên tố, nhưng $(5)$ mở rộng thành $(2 + i)(2 - i)\mathbb{Z}[i]$, iđêan này không nguyên tố. Với $\iota : A \to S^{-1}A$, mở rộng của $I$ là $S^{-1}I = \{a/s : a \in I, s \in S\}$, và mọi iđêan của $S^{-1}A$ đều là một mở rộng.

::: lemma lem:lclz-ideals (Các iđêan của $S^{-1}A$)
1. Mọi iđêan $J$ của $S^{-1}A$ là mở rộng của co của nó: $J = S^{-1}(\iota^{-1}(J))$.
2. Với một iđêan $I$ của $A$, ta có $S^{-1}I = S^{-1}A$ đúng khi $I \cap S \neq \emptyset$.
:::

::: proof
1. Nếu $a/s \in J$ thì $a/1 = (s/1)(a/s) \in J$, nên $a \in \iota^{-1}(J)$ và $a/s \in S^{-1}(\iota^{-1}(J))$. Bao hàm thức kia đúng vì $J$ là một iđêan.
2. Nếu $s \in I \cap S$ thì $1 = s/s \in S^{-1}I$. Nếu $1/1 = a/s$ với $a \in I$ thì $u(s - a) = 0$ với một $u \in S$ nào đó, nên $us = ua$ nằm trong $I \cap S$.
:::

::: lean lem:lclz-ideals
:::

Hợp thành theo thứ tự kia có thể lớn lên. Co của $S^{-1}I$ là tập các $a \in A$ sao cho $sa \in I$ với một $s \in S$ nào đó. Thật vậy, $a/1 = b/s$ với $b \in I$ cho $u(sa - b) = 0$, nên $usa = ub \in I$, và $sa \in I$ cho $a/1 = sa/s$. Với $I = (6)$ trong $\mathbb{Z}$ và $S$ là các lũy thừa của $2$, co này là $(3)$, vì $2 \cdot 3 \in I$. Vậy các iđêan của $S^{-1}A$ tương ứng với các iđêan $I$ của $A$ bằng co của $S^{-1}I$, chứ không phải với mọi iđêan của $A$.

::: theorem thm:lclz-prime-correspondence (Các iđêan nguyên tố của một địa phương hóa)
Các ánh xạ $\mathfrak{p} \mapsto S^{-1}\mathfrak{p}$ và $\mathfrak{q} \mapsto \iota^{-1}(\mathfrak{q})$ là các song ánh ngược nhau giữa các iđêan nguyên tố của $A$ không giao với $S$ và các iđêan nguyên tố của $S^{-1}A$. Cả hai đều bảo toàn quan hệ bao hàm.
:::

::: lean thm:lclz-prime-correspondence
:::

Chứng minh là @exr:lclz-prime-correspondence. Một chiều dùng @lem:lclz-ideals: co $\iota^{-1}(\mathfrak{q})$ là một iđêan nguyên tố, nó không giao với $S$ vì mỗi $\iota(s)$ là phần tử khả nghịch, và nó mở rộng trở lại thành $\mathfrak{q}$. @fig:lclz-correspondence vẽ trường hợp $S$ là tập các số nguyên nguyên tố cùng nhau với $6$.

::: figure fig:lclz-correspondence {fig=a7-lclz-correspondence width=0.9}
Các iđêan nguyên tố của $\mathbb{Z}$ và của $S^{-1}\mathbb{Z}$, với $S$ là các số nguyên nguyên tố cùng nhau với $6$. Các iđêan nguyên tố $(0)$, $(2)$ và $(3)$ không giao với $S$ và đi qua $S^{-1}\mathbb{Z}$. Mỗi iđêan nguyên tố $(p)$ khác chứa $p \in S$, nên nó mở rộng thành cả vành.
:::

Với hai loại địa phương hóa chính, định lý có dạng như sau. Các iđêan nguyên tố không giao với $\{1, f, f^2, \dots\}$ là các iđêan nguyên tố không chứa $f$, nên $\operatorname{Spec} A_f$ tương ứng với tập mở cơ bản $D(f)$ (@eq:prsp-basic-open). Các iđêan nguyên tố không giao với $A \setminus \mathfrak{p}$ là các iđêan nguyên tố nằm trong $\mathfrak{p}$, nên $\operatorname{Spec} A_{\mathfrak{p}}$ tương ứng với các iđêan nguyên tố nằm trong $\mathfrak{p}$. Với gốc tọa độ của mặt phẳng, đó là gốc tọa độ, các đường cong đi qua nó và điểm tổng quát (@fig:lclz-at-prime). Trong cả hai trường hợp, song ánh là ánh xạ $\operatorname{Spec} S^{-1}A \to \operatorname{Spec} A$ của @prop:prsp-functorial, nên nó liên tục.

::: figure fig:lclz-at-prime {fig=a7-lclz-at-prime width=0.6}
Các iđêan nguyên tố của $k[x, y]$ nằm trong $\mathfrak{m} = (x, y)$, được vẽ qua các điểm thực của chúng. Điểm $\mathfrak{m}$, các đường cong đi qua nó, như $V(y - x)$, $V(x + 2y)$ và $V(y - x^2)$, và điểm tổng quát $(0)$ còn lại trong $k[x, y]_{\mathfrak{m}}$. Một đường cong không đi qua gốc tọa độ thì bị mất.
:::

A4, Mục 3.7 đã chứng minh rằng $\mathbb{Z}_{(p)}$ có một iđêan tối đại duy nhất (A4, @prop:idom-local), và phát biểu điều tương tự cho mọi $R_P$. Sau đây là chứng minh.

::: proposition prop:lclz-local (Vành $A_{\mathfrak{p}}$ là vành địa phương)
Cho $\mathfrak{p}$ là một iđêan nguyên tố của $A$. Khi đó $A_{\mathfrak{p}}$ là một vành địa phương, và iđêan tối đại của nó là $\mathfrak{p}A_{\mathfrak{p}} = \{a/s : a \in \mathfrak{p}, s \notin \mathfrak{p}\}$.
:::

::: proof
Nếu $a \notin \mathfrak{p}$ thì $a/s$ là phần tử khả nghịch với nghịch đảo $s/a$. Nếu $a/s$ khả nghịch, với $(a/s)(b/t) = 1$, thì $u(ab - st) = 0$ với một $u \notin \mathfrak{p}$ nào đó. Vậy $uab = ust \notin \mathfrak{p}$, và $a \notin \mathfrak{p}$. Mọi phần tử của $\mathfrak{p}A_{\mathfrak{p}}$ đều có dạng $a/s$ với $a \in \mathfrak{p}$, vì $\sum a_i/s_i$ có một mẫu số chung. Vậy các phần tử không khả nghịch của $A_{\mathfrak{p}}$ là các phần tử của iđêan $\mathfrak{p}A_{\mathfrak{p}}$, và $A_{\mathfrak{p}}$ là vành địa phương (A6, @def:flen-local-ring).
:::

::: lean prop:lclz-local
:::

Phép tương ứng bảo toàn độ dài của các xích, nên nó tính được độ cao. Điều này thực hiện lời hứa của Chương 1 rằng độ cao của một iđêan nguyên tố là một số chiều.

::: proposition prop:lclz-height (Độ cao là số chiều của vành địa phương)
Với mọi iđêan nguyên tố $\mathfrak{p}$ của $A$, ta có $\operatorname{ht}(\mathfrak{p}) = \dim A_{\mathfrak{p}}$.
:::

::: proof
Theo @thm:lclz-prime-correspondence, các xích $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_n = \mathfrak{p}$ gồm các iđêan nguyên tố của $A$ tương ứng với các xích iđêan nguyên tố của $A_{\mathfrak{p}}$ kết thúc tại $\mathfrak{p}A_{\mathfrak{p}}$. Mọi xích iđêan nguyên tố của $A_{\mathfrak{p}}$ đều nằm trong $\mathfrak{p}A_{\mathfrak{p}}$, theo @prop:lclz-local, nên việc thêm $\mathfrak{p}A_{\mathfrak{p}}$ vào đỉnh không làm nó ngắn đi. Vậy các cận trên đúng của độ dài bằng nhau (@def:prsp-height, @def:prsp-krull-dimension).
:::

::: lean prop:lclz-height
:::

Chẳng hạn, $\mathbb{Z}_{(p)}$ có số chiều $1$, và $(\mathbb{Z}/12)_{(2)} \cong \mathbb{Z}/4$ có số chiều $0$. Trong $k[x, y]$, xích $(0) \subsetneq (x) \subsetneq (x, y)$ cho thấy $\operatorname{ht}(x, y) \ge 2$, và Chương 6 chứng minh dấu bằng.

::: check chk:lclz-ideals
1. Liệt kê các iđêan nguyên tố của $\mathbb{Z}_{(3)}$ và của $\mathbb{Z}_6$.
2. Những iđêan nguyên tố nào của $k[x, y]$ còn lại trong $k[x, y]_{(x)}$? Số chiều của nó là bao nhiêu?
3. Mở rộng iđêan nguyên tố $(3)$ của $\mathbb{Z}$ lên $\mathbb{Z}[\tfrac13]$.
:::
