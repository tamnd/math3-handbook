---
title: "Những phương trình không có điểm"
source: content/A11-algebraic-groups/01-affine-group-schemes/01-agsc-opening.md
source_hash: "d0543b06"
translator: agent
reviewed_by: ""
---

Nhóm $\mathrm{SL}_2$ là một quy tắc. Với mỗi $k$-đại số giao hoán $R$, quy tắc này cho nhóm $\mathrm{SL}_2(R)$ gồm các ma trận có các phần tử $a, b, c, d \in R$ và $ad - bc = 1$. Một đồng cấu đại số $u \colon R \to R'$, áp dụng cho từng phần tử, giữ định thức $1$ và tương thích với các tích. Vậy đồng cấu này cho một đồng cấu nhóm $\mathrm{SL}_2(u)$, và $\mathrm{SL}_2$ là một hàm tử từ các đại số đến các nhóm (@fig:agsc-functor).

::: figure fig:agsc-functor {fig=a11-agsc-functor width=0.9}
Một lược đồ nhóm afin như một hàm tử: một ánh xạ đại số $u \colon R \to R'$ cho ánh xạ nhóm $G(u) \colon G(R) \to G(R')$, ánh xạ này gửi một điểm $g \colon \mathcal{O}(G) \to R$ đến $u \circ g$.
:::

Một điểm của $\mathrm{SL}_2$ trên $R$ cũng chính là một đồng cấu đại số
$$ \mathcal{O}(\mathrm{SL}_2) = k[a, b, c, d]/(ad - bc - 1) \longrightarrow R , $$
vì một đồng cấu như vậy được xác định bởi ảnh của các phần tử sinh. Vậy $\mathrm{SL}_2$ là một lược đồ nhóm afin theo nghĩa của F14 (@def:tnag-group-scheme).

## Tại sao lại là mọi đại số

Nhóm $\mathrm{SL}_2(\mathbb{F}_p)$ có $p(p^2 - 1)$ phần tử. Con số này đếm các điểm trên một trường. Trên $k[\varepsilon]$ ta có thể hỏi về các điểm có ảnh là $1$ qua phép $\varepsilon \mapsto 0$. Đó là các ma trận $1 + \varepsilon X$ với $\det(1 + \varepsilon X) = 1 + \varepsilon \operatorname{tr} X = 1$, nên chúng tạo thành không gian $\mathfrak{sl}_2$ gồm các $X$ có $\operatorname{tr} X = 0$. Mục 1.5 dựng đại số Lie theo cách này cho mọi nhóm.

Với các nhóm khác, các điểm trên các trường gần như không cho biết gì. Cho $\operatorname{char} k = p > 0$ và $\mu_p(R) = \{ x \in R : x^p = 1 \}$. Khi đó $\mu_p(K) = \{1\}$ với mỗi trường $K \supseteq k$, nhưng đại số $k[x]/\big((x - 1)^p\big)$ có số chiều $p$, còn nhóm tầm thường có đại số $k$.

## Câu hỏi của chương

Đại số thấy điều gì mà các điểm không thấy? Đại số thấy một đại số Lie tại $e$ (Mục 1.5) và thấy nhóm có trơn hay không (Mục 1.6). Đại số thấy các nhóm hữu hạn chỉ có một điểm, như $\mu_p$, $\alpha_p$ và các hạt nhân Frobenius (Mục 1.3 và 1.8). Trên một trường đóng đại số, các điểm xác định đúng các nhóm trơn (Mục 1.7).

::: check chk:agsc-opening
1. Những ma trận $1 + \varepsilon X$ nào nằm trong $\mathrm{GL}_2(k[\varepsilon])$?
2. Tìm mọi $x \in \mathbb{F}_3[\varepsilon]$ với $x^3 = 1$.
3. Cho $k$ có đặc số $0$ và $n \geq 1$. Đại số $k[x]/(x^n - 1)$ có rút gọn không?
:::
