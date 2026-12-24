---
title: Xoắn, tự do và cyclic
source: content/A4-rings/09-pid-modules/08-snf-corollaries.md
source_hash: "212016b7"
translator: agent
reviewed_by: ""
---

Định lý cấu trúc trả lời hầu hết các câu hỏi về một môđun hữu hạn sinh trên một miền iđêan chính. Mục này gom các câu trả lời mà các chương sau dùng đến.

::: corollary cor:snf-torsion-free (Môđun không xoắn là tự do)
Một môđun hữu hạn sinh trên một miền iđêan chính không có phần tử xoắn nào ngoài $0$ thì tự do.
:::

::: proof
Trong @thm:snf-structure, mỗi hạng tử $R/(d_i)$ với $d_i$ không khả nghịch có phần tử xoắn $1 + (d_i) \neq 0$, vì $d_i \cdot 1 \in (d_i)$ và $d_i \neq 0$. Vậy một môđun không xoắn có $t = 0$, và $M \cong R^s$.
:::

::: lean cor:snf-torsion-free
:::

Cả hai điều kiện đều quan trọng. Môđun $\mathbb{Q}$ trên $\mathbb{Z}$ không xoắn, nhưng nó không hữu hạn sinh và không tự do (@prop:modh-q-not-free). Iđêan $(2, x)$ của $\mathbb{Z}[x]$ không xoắn và hữu hạn sinh, nhưng $\mathbb{Z}[x]$ không phải miền iđêan chính, và iđêan này không tự do (@pit:snf-not-pid).

::: corollary cor:snf-torsion-split (Phần xoắn tách ra được)
Cho $M$ là một môđun hữu hạn sinh trên một miền iđêan chính $R$. Khi đó $M_{\mathrm{tors}}$ là một môđun con hữu hạn sinh, $M / M_{\mathrm{tors}}$ tự do với hạng $s$, và $M \cong M_{\mathrm{tors}} \oplus R^s$.
:::

::: proof
Chứng minh của @thm:snf-uniqueness đã tìm ra $M_{\mathrm{tors}} \cong R/(d_1) \oplus \dots \oplus R/(d_t)$ và $M / M_{\mathrm{tors}} \cong R^s$. Dãy $0 \to M_{\mathrm{tors}} \to M \to R^s \to 0$ chẻ ra theo @prop:modh-free-splits, vì $R^s$ tự do.
:::

Môđun con xoắn là một phần của $M$, nhưng một phần bù tự do của nó thì không. @fig:snf-torsion-free cho thấy $M = \mathbb{Z} \oplus \mathbb{Z}/6$. Môđun con xoắn là $0 \oplus \mathbb{Z}/6$. Cả $\mathbb{Z}(1, 0)$ và $\mathbb{Z}(1, 1)$ đều là phần bù của nó, và chúng là hai môđun con khác nhau.

::: figure fig:snf-torsion-free {fig=a4-snf-torsion-free width=0.85}
Môđun $\mathbb{Z} \oplus \mathbb{Z}/6$ dưới dạng sáu hàng ngang các số nguyên, hàng $b$ ứng với lớp $b$ modulo $6$, với $a$ từ $0$ đến $8$. Môđun con xoắn là cột $a = 0$. Trái: phần bù $\mathbb{Z}(1, 0)$ là hàng $b = 0$. Phải: phần bù $\mathbb{Z}(1, 1)$ leo lên một hàng sau mỗi bước và quay vòng từ hàng $5$ về hàng $0$. Mỗi phần bù gặp cột $a = 0$ chỉ tại $(0, 0)$.
:::

Định lý cấu trúc cũng cho số phần tử sinh nhỏ nhất. Trên một trường, đó là số chiều. Trên một miền iđêan chính, một cận dưới đến từ một trường. Với một $p$ bất khả quy, thương $M / pM$ là một không gian vectơ trên $R/(p)$, và một tập phần tử sinh của $M$ được ánh xạ lên một tập sinh của $M/pM$.

::: proposition prop:snf-generators (Số phần tử sinh nhỏ nhất)
Cho $M \cong R^s \oplus R/(d_1) \oplus \dots \oplus R/(d_t)$ như trong @thm:snf-structure. Khi đó $M$ có thể được sinh bởi $s + t$ phần tử, và không thể ít hơn.
:::

::: proof
Ảnh của cơ sở chính tắc của $R^s$ và của $1$ trong mỗi $R/(d_i)$ sinh ra $M$, nên $s + t$ phần tử là đủ.

Giả sử $t \geq 1$. Khi đó $d_1$ không khả nghịch, nên nó có một nhân tử bất khả quy $p$, và $p$ chia hết mọi $d_i$. Ta có $pR^s = (p)^s$, nên $R^s / pR^s \cong (R/(p))^s$. Với một hạng tử, $p(R/(d_i)) = (p)/(d_i)$ vì $(d_i) \subseteq (p)$, và do đó $(R/(d_i)) / p(R/(d_i)) \cong R/(p)$ theo định lý đẳng cấu thứ ba. Vậy $M / pM \cong (R/(p))^{s+t}$, một không gian vectơ có số chiều $s + t$ trên trường $R/(p)$. Nếu $m_1, \dots, m_k$ sinh ra $M$, các lớp của chúng sinh ra $M/pM$, nên $k \geq s + t$. Nếu $t = 0$ và $R$ không phải là trường, lấy một $p$ bất khả quy bất kỳ; cùng phép đếm cho $k \geq s$. Nếu $t = 0$ và $R$ là một trường, thì $M \cong R^s$ là một không gian vectơ có số chiều $s$, nên lại có $k \geq s$.
:::

::: corollary cor:snf-cyclic-test (Khi nào một môđun là cyclic)
Một môđun hữu hạn sinh trên một miền iđêan chính là cyclic khi và chỉ khi $s + t \leq 1$ trong @thm:snf-structure, tức là khi nó đẳng cấu với $R$ hoặc với $R/(d)$ với một $d$ nào đó. Đặc biệt, $\mathbb{Z}/m \oplus \mathbb{Z}/n$ là cyclic khi và chỉ khi $\gcd(m, n) = 1$.
:::

::: proof
Khẳng định thứ nhất là @prop:snf-generators với $s + t \leq 1$. Với khẳng định thứ hai, cho $g = \gcd(m, n)$ và $l = \operatorname{lcm}(m, n)$. Dạng chuẩn Smith của $\operatorname{diag}(m, n)$ là $\operatorname{diag}(g, l)$ theo @prop:snf-minors, vì $\Delta_1 = g$ và $\Delta_2 = mn$. Vậy $\mathbb{Z}/m \oplus \mathbb{Z}/n \cong \mathbb{Z}/g \oplus \mathbb{Z}/l$. Nếu $g = 1$, đây là $\mathbb{Z}/l$, là cyclic. Nếu $g > 1$, có hai nhân tử bất biến, $t = 2$, và nhóm không cyclic.
:::

::: example ex:snf-generators (Đếm phần tử sinh)
1. Nhóm $\mathbb{Z}/4 \oplus \mathbb{Z}/6$ có các nhân tử bất biến $2, 12$, nên nó cần $2$ phần tử sinh. Modulo $p = 2$ nó cho $(\mathbb{Z}/2)^2$. Modulo $p = 3$ nó chỉ cho $\mathbb{Z}/3$, nên cận từ một số nguyên tố có thể nhỏ hơn $s + t$. Số nguyên tố đúng là một số nguyên tố chia hết $d_1$.
2. Môđun $\mathbb{Q}[x]/(x^2) \oplus \mathbb{Q}[x]/(x - 1)$ là cyclic trên $\mathbb{Q}[x]$, vì $x^2$ và $x - 1$ nguyên tố cùng nhau. Nó đẳng cấu với $\mathbb{Q}[x]/(x^3 - x^2)$, sinh bởi $1$. Như một không gian vectơ trên $\mathbb{Q}$, nó cần $3$ phần tử sinh.
3. Một môđun con có thể cần nhiều phần tử sinh hơn môđun. Trên $R = \mathbb{Z}$ điều này không xảy ra: một nhóm con của $\mathbb{Z}^n$ tự do với hạng không quá $n$ theo @thm:snf-submodule-free. Trên $\mathbb{Z}[x]$, vành được sinh bởi $1$, nhưng iđêan $(2, x)$ của nó cần $2$ phần tử sinh.
:::

::: check chk:snf-corollaries
1. Môđun nào trong số $\mathbb{Z}/10 \oplus \mathbb{Z}/21$, $\mathbb{Z}/10 \oplus \mathbb{Z}/15$ và $\mathbb{Z} \oplus \mathbb{Z}/2$ là cyclic?
2. Tìm số phần tử sinh nhỏ nhất của $\mathbb{Z}/2 \oplus \mathbb{Z}/4 \oplus \mathbb{Z}/3 \oplus \mathbb{Z}/9 \oplus \mathbb{Z}$.
3. Trong $M = \mathbb{Z} \oplus \mathbb{Z}/2$, nêu hai môđun con khác nhau $F$ với $M = M_{\mathrm{tors}} \oplus F$.
:::
