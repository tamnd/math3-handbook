---
title: Xoắn và linh hóa tử
source: content/A4-rings/08-modules/07-modh-torsion.md
source_hash: "5637bf4a"
translator: agent
reviewed_by: ""
---

## Linh hóa tử

Trong một không gian vectơ, $cv = 0$ với $c \neq 0$ buộc $v = 0$. Trong một môđun điều này không đúng: $3 \cdot 2 = 0$ trong $\mathbb{Z}/6$. Các vô hướng triệt tiêu một phần tử tạo thành một iđêan.

Với một phần tử $m$ của một $R$-môđun $M$, *linh hóa tử* của nó là
$$ \operatorname{Ann}(m) = \{ r \in R : rm = 0 \} , $$
và linh hóa tử của $M$ là $\operatorname{Ann}(M) = \{ r \in R : rm = 0 \text{ với mọi } m \in M \}$. Cả hai đều là iđêan của $R$: nếu $rm = sm = 0$, thì $(ar + s)m = a(rm) + sm = 0$ với mọi $a \in R$. Đây không phải linh hóa tử của một không gian con trong không gian đối ngẫu của A2, Chương 3, vốn là một tập các dạng tuyến tính.

::: proposition prop:modh-cyclic (Môđun cyclic)
Cho $m$ là một phần tử của một $R$-môđun. Khi đó $Rm \cong R / \operatorname{Ann}(m)$. Vậy một môđun cyclic đẳng cấu với $R/I$ với một iđêan $I$, và $I$ là linh hóa tử của nó.
:::

::: proof
Ánh xạ $\varphi: R \to Rm$, $\varphi(r) = rm$, là một đồng cấu toàn ánh, và hạt nhân của nó là $\operatorname{Ann}(m)$. Áp dụng định lý đẳng cấu thứ nhất. Linh hóa tử của môđun $R/I$ là $I$, vì $r(a + I) = I$ với mọi $a$ khi và chỉ khi $r \cdot 1 \in I$.
:::

::: lean prop:modh-cyclic
:::

Với $R = \mathbb{Z}$, đây là khẳng định của A3 rằng một nhóm cyclic là $\mathbb{Z}/n$ hoặc $\mathbb{Z}$. Với một toán tử $T$ và một vectơ $v$, nó nói rằng không gian con cyclic căng bởi $v, Tv, T^2 v, \dots$ đẳng cấu với $F[x]/(p)$, trong đó $p$ là đa thức monic có bậc nhỏ nhất với $p(T)v = 0$.

## Xoắn

Từ đây đến hết mục này $R$ là một miền nguyên.

::: definition def:modh-torsion (Xoắn)
Cho $R$ là một miền nguyên và $M$ là một $R$-môđun. Một phần tử $m \in M$ là một **phần tử xoắn của môđun** khi $rm = 0$ với một $r \neq 0$ nào đó trong $R$, tức là khi $\operatorname{Ann}(m) \neq 0$. Tập các phần tử xoắn của $M$ được viết là $M_{\mathrm{tors}}$. Môđun $M$ là một **môđun xoắn** khi $M_{\mathrm{tors}} = M$, và nó *không xoắn* khi $M_{\mathrm{tors}} = 0$.
:::

::: lean def:modh-torsion
:::

Với $R = \mathbb{Z}$, đây là các phần tử xoắn và nhóm con xoắn của một nhóm abel (A3, @def:fab-torsion).

::: proposition prop:modh-torsion-submodule (Môđun con xoắn)
Cho $R$ là một miền nguyên và $M$ là một $R$-môđun. Khi đó $M_{\mathrm{tors}}$ là một môđun con của $M$, và $M / M_{\mathrm{tors}}$ không xoắn.
:::

::: proof
Phần tử $0$ là phần tử xoắn, vì $1 \cdot 0 = 0$. Cho $m, n$ là các phần tử xoắn, với $am = 0$ và $bn = 0$ với $a, b \in R$ khác không. Khi đó $ab \neq 0$, vì $R$ là một miền nguyên, và với mỗi $r \in R$,
$$ ab(rm + n) = rb(am) + a(bn) = 0 . $$
Vậy $rm + n$ là phần tử xoắn, và $M_{\mathrm{tors}}$ qua được phép kiểm tra môđun con.

Cho $m + M_{\mathrm{tors}}$ là một phần tử xoắn của thương, với $r(m + M_{\mathrm{tors}}) = 0$ và $r \neq 0$. Khi đó $rm$ là phần tử xoắn: $s(rm) = 0$ với một $s \neq 0$ nào đó. Vậy $(sr)m = 0$ với $sr \neq 0$, và $m$ là phần tử xoắn. Vậy $m + M_{\mathrm{tors}}$ bằng $0$ trong thương.
:::

::: lean prop:modh-torsion-submodule
:::

::: pitfall pit:modh-torsion-domain (Xoắn trên một vành có ước của không)
Chứng minh cần $ab \neq 0$. Trên $R = \mathbb{Z}/6$, lấy $M = R$. Các phần tử $2$ và $3$ là phần tử xoắn, vì $3 \cdot 2 = 0$ và $2 \cdot 3 = 0$. Tổng $5$ của chúng thì không: nó là một phần tử khả nghịch, và $r \cdot 5 = 0$ buộc $r = 0$. Vậy các phần tử xoắn của $M$ không tạo thành một môđun con.
:::

::: example ex:modh-torsion (Môđun con xoắn)
1. Trong $\mathbb{Z} \oplus \mathbb{Z}/4$, phần tử $(a, b)$ là phần tử xoắn khi và chỉ khi $a = 0$. Vậy môđun con xoắn là $0 \oplus \mathbb{Z}/4$, và thương là $\mathbb{Z}$.
2. Mọi phần tử của $\mathbb{Q}/\mathbb{Z}$ đều là phần tử xoắn: $b \cdot (a/b + \mathbb{Z}) = 0$. Vậy $\mathbb{Q}/\mathbb{Z}$ là một $\mathbb{Z}$-môđun xoắn, dù nó vô hạn.
3. Cho $V$ là một không gian vectơ có số chiều $n$ trên $F$ và $T$ là một toán tử trên $V$. Mỗi $v$ là phần tử xoắn trong $V_T$: $n + 1$ vectơ $v, Tv, \dots, T^n v$ phụ thuộc tuyến tính, điều này cho một $f$ khác không có bậc không quá $n$ với $f \cdot v = 0$. Vậy $V_T$ là một $F[x]$-môđun xoắn. Linh hóa tử của nó là iđêan sinh bởi đa thức tối tiểu của $T$.
4. Một môđun tự do trên một miền nguyên thì không xoắn. Nếu $r \sum_i r_i e_i = \sum_i (r r_i) e_i = 0$ với $r \neq 0$, thì mọi $r r_i = 0$, nên mọi $r_i = 0$.
:::

Chiều ngược của phần 4 không đúng: $\mathbb{Q}$ là một $\mathbb{Z}$-môđun không xoắn nhưng không tự do (@prop:modh-q-not-free). Chương 9 chỉ ra rằng nó đúng với các môđun hữu hạn sinh trên một miền iđêan chính. Ở đó mọi môđun hữu hạn sinh là tổng trực tiếp của môđun con xoắn của nó và một môđun tự do. Phần 1 của ví dụ là một trường hợp nhỏ.

::: check chk:modh-torsion
1. Tìm môđun con xoắn của $\mathbb{Z}/6 \oplus \mathbb{Z}^2$, như một $\mathbb{Z}$-môđun.
2. Tìm $\operatorname{Ann}(\mathbb{Z}/4 \oplus \mathbb{Z}/6)$, như một iđêan của $\mathbb{Z}$.
3. Cho $T(a, b) = (b, 0)$ trên $\mathbb{R}^2$. Tìm $\operatorname{Ann}((1, 0))$ và $\operatorname{Ann}((0, 1))$ trong $\mathbb{R}[x]$.
:::
