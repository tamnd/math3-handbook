---
title: "Đầy đủ hóa là phẳng"
source: content/A7-commutative-algebra/12-flatness/07-flt-completion.md
source_hash: "2d80440f"
translator: agent
reviewed_by: ""
---

Cho $\hat{A}$ là đầy đủ hóa $I$-adic của một vành $A$ (@def:acmp-completion). Với một môđun hữu hạn sinh $M$ trên một vành Noether, Chương 8 đã chứng minh hai sự kiện. Phép đầy đủ hóa biến các dãy khớp ngắn gồm những môđun hữu hạn sinh thành dãy khớp (@thm:acmp-exact), và $\alpha_M : \hat{A} \otimes_A M \to \hat{M}$ là một đẳng cấu (@prop:acmp-tensor). Không sự kiện nào trong hai sự kiện này mở rộng được cho mọi môđun. Chẳng hạn, lấy $A = \mathbb{Z}$ và $I = (p)$. Khi đó $\hat{A} \otimes \mathbb{Q} = \mathbb{Z}_p \otimes \mathbb{Q} \ne 0$, trong khi $\hat{\mathbb{Q}} = 0$ vì $p^n\mathbb{Q} = \mathbb{Q}$. Dù vậy, $\hat{A} \otimes_A -$ vẫn khớp trên mọi môđun, vì tính phẳng chỉ cần được kiểm tra trên các iđêan.

::: proposition prop:flt-completion (Đầy đủ hóa là phẳng)
Cho $A$ là một vành Noether, $I$ là một iđêan và $\hat{A}$ là đầy đủ hóa $I$-adic của $A$.

1. Vành $\hat{A}$ phẳng trên $A$.
2. Vành $\hat{A}$ phẳng trung thành trên $A$ đúng khi $I$ nằm trong căn Jacobson của $A$, tức là trong mọi iđêan tối đại.
:::

::: proof
1. Cho $J$ là một iđêan của $A$. Nó hữu hạn sinh, vì $A$ là Noether. Theo phần 2 của @thm:acmp-exact cho $0 \to J \to A \to A/J \to 0$, ánh xạ $\hat{J} \to \hat{A}$ là đơn ánh. Hình vuông
$$ \begin{array}{ccc} \hat{A} \otimes_A J & \longrightarrow & \hat{A} \otimes_A A \\ \downarrow & & \downarrow \\ \hat{J} & \longrightarrow & \hat{A} \end{array} $$ {#eq:flt-completion-square}
giao hoán, và các ánh xạ dọc $\alpha_J$ và $\alpha_A$ của nó là các đẳng cấu theo @prop:acmp-tensor. Vậy $\hat{A} \otimes_A J \to \hat{A}$ là đơn ánh, và $\hat{A}$ phẳng theo @thm:flt-ideal-criterion.
2. Cho $\mathfrak{m}$ là một iđêan tối đại. Theo @thm:tnsm-quotient của A6 và @prop:acmp-tensor, $\hat{A}/\mathfrak{m}\hat{A}$ là đầy đủ hóa $I$-adic của $A/\mathfrak{m}$. Nếu $I \subseteq \mathfrak{m}$, thì $I^n(A/\mathfrak{m}) = 0$ với $n \ge 1$, và đầy đủ hóa là $A/\mathfrak{m} \neq 0$. Nếu $I \not\subseteq \mathfrak{m}$, thì $I(A/\mathfrak{m}) = A/\mathfrak{m}$, và đầy đủ hóa là $0$. Vậy $\mathfrak{m}\hat{A} \ne \hat{A}$ đúng với mọi $\mathfrak{m}$ khi và chỉ khi $I$ nằm trong tất cả chúng. Áp dụng @thm:flt-faithful.
:::

::: lean prop:flt-completion
:::

Hai phần trông như sau với $A = \mathbb{Z}$ và $I = (p)$. Vành $\mathbb{Z}_p$ các số nguyên $p$-adic là phẳng trên $\mathbb{Z}$, điều này cũng suy ra từ việc nó không có xoắn. Nó không phẳng trung thành, vì $\ell\mathbb{Z}_p = \mathbb{Z}_p$ với mọi số nguyên tố $\ell \neq p$. Đồng cấu $\mathbb{Z}_{(p)} \to \mathbb{Z}_p$ là phẳng trung thành. Vậy một hệ tuyến tính trên $\mathbb{Z}_{(p)}$ có nghiệm trong $\mathbb{Z}_p$ thì có nghiệm trong $\mathbb{Z}_{(p)}$, theo nhận xét sau @eq:flt-contract. Các phương trình phi tuyến thì khác: $x^2 = 2$ có nghiệm trong $\mathbb{Z}_7$, theo bổ đề Hensel, và không có nghiệm trong $\mathbb{Z}_{(7)}$. Tương tự, $k[x] \to k[[x]]$ là phẳng với đầy đủ hóa $(x)$-adic, và $k[x]_{(x)} \to k[[x]]$ là phẳng trung thành.

Cho $(A, \mathfrak{m})$ là một vành địa phương Noether và $\hat{A}$ là đầy đủ hóa $\mathfrak{m}$-adic của nó. Đó là một vành địa phương Noether với iđêan tối đại $\mathfrak{m}\hat{A}$ (@thm:acmp-noetherian, @prop:acmp-local). Vậy $A \to \hat{A}$ là một đồng cấu địa phương phẳng, và vành thớ $\hat{A}/\mathfrak{m}\hat{A}$ của nó là một trường. Do đó @eq:flt-dimension cho $\dim \hat{A} = \dim A$, điều mà Chương 9 đã chứng minh bằng các hàm Hilbert-Samuel (@cor:hsam-completion). Và @eq:flt-contract lại cho $J\hat{A} \cap A = J$ với mọi iđêan $J$ (@cor:acmp-embeds).

Chứng minh cần một vành Noether cho @thm:acmp-exact, vốn dựa trên bổ đề Artin-Rees, và cho @prop:acmp-tensor.

::: check chk:flt-completion
1. Cho $A = \mathbb{Z}/6$ và $I = (2)$. Tìm $\hat{A}$, và kiểm tra cả hai phần của @prop:flt-completion.
2. Đồng cấu $k[x, y] \to k[[x, y]]$ có phẳng trung thành không?
3. Vì sao $\hat{\mathbb{Q}} = 0$ không mâu thuẫn với việc $\mathbb{Z}_p$ phẳng trên $\mathbb{Z}$?
:::
