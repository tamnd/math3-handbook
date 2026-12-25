---
title: Địa phương hóa môđun
source: content/A7-commutative-algebra/02-localization/04-lclz-modules.md
source_hash: "79a6f62f"
translator: agent
reviewed_by: ""
---

A6 đã địa phương hóa các môđun trên một vành giao hoán bất kỳ. Với một $A$-môđun $M$, môđun $S^{-1}M$ gồm các lớp $m/s$, với $m/s = m'/s'$ khi $u(s'm - sm') = 0$ với một $u \in S$ nào đó (A6, @def:injf-localized-module). Nó là một môđun trên vành $S^{-1}A$. A6 đã chứng minh ba sự kiện mà chương này dùng suốt.

1. Có đẳng cấu $S^{-1}A \otimes_A M \cong S^{-1}M$, cho bởi $(a/s) \otimes m \mapsto am/s$ (A6, @thm:injf-localization-tensor). Vậy $S^{-1}M$ là phép đổi vành cơ sở của $M$ dọc theo $\iota$ (A6, @def:tnsm-extension-of-scalars).
2. Phép địa phương hóa biến dãy khớp thành dãy khớp (A6, @prop:injf-localization-exact).
3. Do đó $S^{-1}A$ là một $A$-môđun phẳng.

Sự kiện 1 có một phiên bản cho vành. Cho $\varphi : A \to B$ là một đồng cấu vành, và $T = \varphi(S)$. Khi đó $S^{-1}B$, địa phương hóa của $B$ xem như một $A$-môđun, là vành $T^{-1}B$. Đẳng cấu $S^{-1}A \otimes_A B \to T^{-1}B$, $(a/s) \otimes b \mapsto \varphi(a)b/\varphi(s)$, bảo toàn tích, nên nó là một đẳng cấu vành. Với $B = A/I$ nó cho
$$ S^{-1}(A/I) \cong S^{-1}A / S^{-1}I , \qquad (A/I)_{\mathfrak{p}} \cong A_{\mathfrak{p}} / IA_{\mathfrak{p}} . $$ {#eq:lclz-quotient}
Vậy phép địa phương hóa và phép chuyển qua thương có thể làm theo thứ tự nào cũng được.

Với $\mathbb{Z} \to \mathbb{Z}[i]$ và $S = \mathbb{Z} \setminus (5)$, vành $\mathbb{Z}_{(5)} \otimes_{\mathbb{Z}} \mathbb{Z}[i]$ là $\mathbb{Z}[i]$ với mọi số nguyên nguyên tố cùng nhau với $5$ được nghịch đảo. Theo @thm:lclz-prime-correspondence, các iđêan nguyên tố của nó là các iđêan nguyên tố của $\mathbb{Z}[i]$ giao với $\mathbb{Z}$ theo $(0)$ hoặc $(5)$. Một iđêan nguyên tố khác không chứa chuẩn $\alpha\bar\alpha \neq 0$ của mỗi phần tử khác không $\alpha$ của nó, nên chỉ có $(0)$ nằm trên $(0)$. Nằm trên $(5)$ là $(2 + i)$ và $(2 - i)$, theo @sec:prsp-opening. Vậy vành này có hai iđêan tối đại và không phải vành địa phương. @sec:lclz-fibres sẽ trở lại với những vành như vậy.

Nhờ tính khớp, nhiều phép dựng giao hoán với phép địa phương hóa.

::: proposition prop:lclz-operations (Địa phương hóa và các phép toán trên môđun con)
Cho $N$ và $P$ là các môđun con của $M$, và $I$ là một iđêan của $A$. Khi đó, bên trong $S^{-1}M$ và $S^{-1}A$,

1. $S^{-1}(N + P) = S^{-1}N + S^{-1}P$;
2. $S^{-1}(N \cap P) = S^{-1}N \cap S^{-1}P$;
3. $S^{-1}(M/N) \cong S^{-1}M / S^{-1}N$;
4. $S^{-1}\operatorname{rad}(I) = \operatorname{rad}(S^{-1}I)$.
:::

::: proof
Do tính khớp, $S^{-1}N \to S^{-1}M$ là đơn ánh, nên $S^{-1}N$ là một môđun con của $S^{-1}M$. Phần 1 đúng vì $(n + p)/s = n/s + p/s$, và một tổng $n/s + p/t$ bằng $(tn + sp)/st$. Với phần 3, ta địa phương hóa dãy khớp $0 \to N \to M \to M/N \to 0$. Với phần 2, dãy $0 \to N \cap P \to M \to M/N \oplus M/P$ là khớp. Phép địa phương hóa giữ nó khớp và giao hoán với tổng trực tiếp hữu hạn, theo sự kiện 1. Cùng với phần 3, điều này nói rằng $S^{-1}(N \cap P)$ là hạt nhân của $S^{-1}M \to S^{-1}M/S^{-1}N \oplus S^{-1}M/S^{-1}P$, tức là $S^{-1}N \cap S^{-1}P$. Phần 4 là @exr:lclz-radical.
:::

::: lean prop:lclz-operations
:::

Chẳng hạn, $\operatorname{nil}(S^{-1}A) = S^{-1}\operatorname{nil}(A)$, theo phần 4 với $I = 0$. Phép địa phương hóa không giao hoán với giao vô hạn. Trong $\mathbb{Z}$ các iđêan $(p)$ với mọi số nguyên tố $p$ có giao bằng $0$, nhưng trong $\mathbb{Q} = S^{-1}\mathbb{Z}$, với $S = \mathbb{Z} \setminus \{0\}$, mỗi $S^{-1}(p)$ đều là $\mathbb{Q}$.

::: example ex:lclz-axes (Các vành địa phương của hai trục)
Cho $A = k[x, y]/(xy)$, vành của hai trục. Tại $\mathfrak{p} = (x, y - 1)$, một điểm trên trục $y$ cách xa gốc tọa độ, phần tử $y \notin \mathfrak{p}$ là phần tử khả nghịch của $A_{\mathfrak{p}}$. Vậy ở đó $x = xy/y = 0$, và theo @eq:lclz-quotient
$$ A_{\mathfrak{p}} \cong k[x, y]_{(x, y - 1)}/(x) \cong k[y]_{(y - 1)} , $$
đó là vành địa phương của đường thẳng tại điểm $1$. Nó là một miền nguyên. Tại gốc tọa độ $\mathfrak{m} = (x, y)$, cả $x$ và $y$ vẫn khác không, vì mỗi phần tử khác không của $A$ triệt tiêu $x$ đều nằm trong $(y) \subseteq \mathfrak{m}$. Vì $xy = 0$ nên vành $A_{\mathfrak{m}}$ không phải miền nguyên. Phép địa phương hóa nhìn thấy rằng hai nhánh chỉ gặp nhau tại gốc tọa độ.
:::

Các điều kiện hữu hạn cũng chuyển qua địa phương hóa. Nếu $m_1, \dots, m_n$ sinh ra $M$ thì $m_1/1, \dots, m_n/1$ sinh ra $S^{-1}M$, vì $m/s = (1/s)(m/1)$.

::: proposition prop:lclz-noetherian (Địa phương hóa của vành Noether)
Nếu $A$ là vành Noether thì $S^{-1}A$ cũng vậy.
:::

::: proof
Cho $J$ là một iđêan của $S^{-1}A$. Iđêan $\iota^{-1}(J)$ của $A$ có các phần tử sinh $a_1, \dots, a_n$. Theo @lem:lclz-ideals, $J = S^{-1}(\iota^{-1}(J))$, nên $a_1/1, \dots, a_n/1$ sinh ra $J$.
:::

::: lean prop:lclz-noetherian
:::

Vậy $k[x, y]_{(x, y)}$, $\mathbb{Z}_{(p)}$ và mọi $A_f$ với $A$ Noether đều là vành Noether. Chiều ngược lại sai: @exr:lclz-product-fields cho một vành không Noether, dù mọi địa phương hóa của nó tại một iđêan nguyên tố đều là trường.

::: check chk:lclz-modules
1. Tìm $(\mathbb{Z}/12)_{(2)}$ như một $\mathbb{Z}$-môđun, và $\mathbb{Q} \otimes_{\mathbb{Z}} \mathbb{Z}/12$.
2. Tìm $(k[x]/(x^2 - x))_{(x)}$ nhờ @eq:lclz-quotient.
3. Cho $N = (4)$ và $P = (6)$ trong $M = \mathbb{Z}$. Kiểm tra phần 2 của @prop:lclz-operations tại iđêan nguyên tố $(2)$.
:::
