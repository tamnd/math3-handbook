---
title: Linh hóa tử và giá
source: content/A7-commutative-algebra/02-localization/06-lclz-support.md
source_hash: "fe5bd73f"
translator: agent
reviewed_by: ""
---

Môđun $k[x]/(x)$ trên $k[x]$ “sống” tại điểm $(x)$: tại mọi iđêan nguyên tố $\mathfrak{p}$ khác, phần tử $x$ là phần tử khả nghịch của $k[x]_{\mathfrak{p}}$ và triệt tiêu địa phương hóa. Tập các điểm mà tại đó một môđun không triệt tiêu là giá của nó.

::: definition def:lclz-annihilator (Linh hóa tử của một môđun)
**Linh hóa tử của một môđun** $M$ trên $A$ là iđêan $\operatorname{Ann}(M) = \{a \in A : am = 0 \text{ với mọi } m \in M\}$.
:::

::: lean def:lclz-annihilator
:::

::: definition def:lclz-support (Giá của một môđun)
**Giá của một môđun** $M$ trên $A$ là tập $\operatorname{Supp} M = \{\mathfrak{p} \in \operatorname{Spec} A : M_{\mathfrak{p}} \neq 0\}$.
:::

::: lean def:lclz-support
:::

Theo @prop:lclz-exact-local, $M = 0$ đúng khi $\operatorname{Supp} M$ rỗng. Với một môđun cyclic $A/I$, linh hóa tử là $I$. Theo @eq:lclz-quotient, $(A/I)_{\mathfrak{p}} = A_{\mathfrak{p}}/IA_{\mathfrak{p}}$, và theo @lem:lclz-ideals môđun này bằng $0$ đúng khi $I$ giao với $A \setminus \mathfrak{p}$, tức là khi $I \not\subseteq \mathfrak{p}$. Vậy
$$ \operatorname{Supp}(A/I) = V(I) . $$ {#eq:lclz-supp-cyclic}

::: theorem thm:lclz-support (Giá của một môđun hữu hạn sinh)
Cho $M$ là một $A$-môđun hữu hạn sinh. Khi đó $\operatorname{Supp} M = V(\operatorname{Ann}(M))$. Nói riêng, $\operatorname{Supp} M$ là tập đóng.
:::

::: proof
Cho $\mathfrak{p}$ là một iđêan nguyên tố với $\operatorname{Ann}(M) \not\subseteq \mathfrak{p}$, và chọn $a \in \operatorname{Ann}(M)$ với $a \notin \mathfrak{p}$. Khi đó $m/s = am/(as) = 0$ với mọi $m/s \in M_{\mathfrak{p}}$, nên $\mathfrak{p} \notin \operatorname{Supp} M$. Nửa này không cần tính hữu hạn.

Ngược lại, cho $m_1, \dots, m_n$ sinh ra $M$, và giả sử $M_{\mathfrak{p}} = 0$. Khi đó mỗi $m_i/1 = 0$, nên $u_i m_i = 0$ với một $u_i \notin \mathfrak{p}$ nào đó. Tích $u = u_1 \cdots u_n$ không nằm trong $\mathfrak{p}$ và triệt tiêu mọi $m_i$, nên $u \in \operatorname{Ann}(M)$ và $\operatorname{Ann}(M) \not\subseteq \mathfrak{p}$.
:::

::: lean thm:lclz-support
:::

Hai môđun trên mặt phẳng cho thấy giá nhìn thấy những gì (@fig:lclz-support). Với $k[x, y]/(xy)$, giá là $V(xy)$, hai trục. Với $k[x, y]/(x^2, xy)$, giá là $V(x^2, xy) = V(x)$, trục $y$, vì một iđêan nguyên tố chứa $x^2$ thì chứa $x$. Môđun này khác $k[x, y]/(x)$, nhưng chỉ tại gốc tọa độ. Tại một iđêan nguyên tố $\mathfrak{p} \ni x$ với $y \notin \mathfrak{p}$, phần tử $y$ khả nghịch, nên $x = xy/y$ nằm trong $(x^2, xy)A_{\mathfrak{p}}$, và hai địa phương hóa trùng nhau. Giá quên mất điểm nhúng này, điểm đã gặp trong @ex:prsp-embedded.

::: figure fig:lclz-support {fig=a7-lclz-support width=0.9}
Các giá được vẽ qua các điểm thực của chúng. Hình (a): giá của $k[x, y]/(xy)$, hai trục. Hình (b): giá của $k[x, y]/(x^2, xy)$, trục $y$. Vòng tròn đánh dấu gốc tọa độ, điểm duy nhất mà tại đó môđun này lớn hơn $k[x, y]/(x)$.
:::

Tương tự, $k[x]/(x^2)$ và $k[x]/(x)$ có cùng giá $\{(x)\}$ trên $k[x]$, dù môđun thứ nhất có số chiều $2$ trên $k$. Khi không hữu hạn sinh, giá không nhất thiết là $V(\operatorname{Ann}(M))$, và không nhất thiết đóng. Với $\mathbb{Q}$ trên $\mathbb{Z}$ mọi thứ vẫn ổn: $\operatorname{Ann}(\mathbb{Q}) = 0$, và $\mathbb{Q}_{\mathfrak{p}} = \mathbb{Q} \neq 0$ tại mọi iđêan nguyên tố, nên $\operatorname{Supp}\mathbb{Q} = \operatorname{Spec}\mathbb{Z} = V(0)$. Nhưng $\operatorname{Supp}(\mathbb{Q}/\mathbb{Z})$ là tập các iđêan nguyên tố khác không, và tập này không đóng (@exr:lclz-support-qz).

::: proposition prop:lclz-support-exact (Giá trong một dãy khớp)
Với một dãy khớp $0 \to M' \to M \to M'' \to 0$, ta có $\operatorname{Supp} M = \operatorname{Supp} M' \cup \operatorname{Supp} M''$.
:::

::: proof
Dãy $0 \to M'_{\mathfrak{p}} \to M_{\mathfrak{p}} \to M''_{\mathfrak{p}} \to 0$ là khớp. Vậy $M_{\mathfrak{p}} = 0$ đúng khi $M'_{\mathfrak{p}} = 0$ và $M''_{\mathfrak{p}} = 0$.
:::

::: lean prop:lclz-support-exact
:::

Vậy giá của $M \oplus N$ là $\operatorname{Supp} M \cup \operatorname{Supp} N$. Với $\mathbb{Z}/12 \cong \mathbb{Z}/4 \oplus \mathbb{Z}/3$, giá là $\{(2), (3)\}$, đúng như $V(12)$ dự đoán. Tương tự, giá của $k[x]/(x^2(x - 1))$ trên $k[x]$ là $V(x^2(x - 1)) = \{(x), (x - 1)\}$. Tại $(x)$ thừa số $x - 1$ là phần tử khả nghịch, và vành địa phương là $k[x]_{(x)}/(x^2)$, có một phần tử lũy linh. Tại $(x - 1)$ nó là $k[x]_{(x - 1)}/(x - 1) \cong k$.

::: check chk:lclz-support
1. Tìm giá của $\mathbb{Z}/60$ trên $\mathbb{Z}$, và của $\mathbb{Z} \oplus \mathbb{Z}/2$.
2. Tìm $\operatorname{Ann}(\mathbb{Z}/4 \oplus \mathbb{Z}/6)$ và giá của môđun này.
3. Trên $k[x, y]$, tìm giá của $k[x, y]/(x) \oplus k[x, y]/(y - 1)$.
:::
