---
title: "Liên kết: bổ sung đầy đủ không gian mêtric"
source: content/A7-commutative-algebra/08-completion-artin-rees/09-acmp-link-n3.md
source_hash: "daff35e7"
translator: agent
reviewed_by: ""
---

N3 bổ sung đầy đủ một không gian mêtric bằng cách thêm vào giới hạn của các dãy Cauchy của nó. Bạn đọc nào biết N3 có thể thấy rằng chương này làm đúng việc đó, cho một khoảng cách sinh ra từ một iđêan. Các mục khác không phụ thuộc vào mục này.

## Khoảng cách của một iđêan {#sec:acmp-link-n3-distance link=N3}

Cho $M$ là một $A$-môđun với $\bigcap_n I^nM = 0$. Với $x \neq y$, có một $n \ge 0$ lớn nhất với $x - y \in I^nM$. Đặt
$$ d(x, y) = 2^{-n} \quad \text{với } x - y \in I^nM , \; x - y \notin I^{n+1}M , \qquad d(x, x) = 0 . $$ {#eq:acmp-distance}
Khi $x - y \notin IM$ ta có $n = 0$ và $d(x, y) = 1$, vì $I^0M = M$. Nếu $x - y \in I^mM$ và $y - z \in I^nM$, thì $x - z \in I^{\min(m, n)}M$. Vậy $d(x, z) \le \max(d(x, y), d(y, z))$, và $d$ là một siêu mêtric (@def:ms-ultrametric). Nếu giao khác $0$, đặt $d(x, y) = 0$ khi $x - y$ nằm trong giao đó. Khi đó các điểm khác nhau có thể có khoảng cách $0$, và $d$ chỉ là một giả mêtric.

Hình cầu đóng bán kính $2^{-n}$ tâm $x$ là lớp kề $x + I^nM$, nên $d$ cho tôpô $I$-adic. Với $\mathbb{Z}$ và $I = (5)$, các hình cầu tạo thành cây trong @fig:acmp-metric. Khoảng cách ở đây là $2^{-n}$, còn khoảng cách 5-adic của N3 (@def:ms-p-adic) là $5^{-n}$. Cả hai có cùng các hình cầu và cùng các dãy Cauchy. Thay $2$ bởi một cơ số bất kỳ lớn hơn $1$ cũng cho cùng các hình cầu.

::: figure fig:acmp-metric {fig=a7-acmp-metric width=0.85}
Khoảng cách trên $\mathbb{Z}$ sinh bởi $I = (5)$, vẽ thành một cây với một số số nguyên làm lá. Khoảng cách giữa hai lá phụ thuộc vào tầng nơi hai đường đi của chúng gặp nhau. Hai số nguyên cùng lớp modulo $25$ có khoảng cách không quá $1/4$.
:::

Một dãy $(m_n)$ trong $M$ là một dãy Cauchy (@def:cmpl-cauchy) khi với mỗi $n$, mọi số hạng đủ xa đều trùng nhau modulo $I^nM$. Vậy với mỗi $n$ nó có một lớp $x_n \in M/I^nM$, và $(x_n)$ là một phần tử của $\hat{M}$. Ngược lại, với một phần tử $(x_n)$ của $\hat{M}$, các $m_n \in M$ bất kỳ nằm trong các lớp $x_n$ tạo thành một dãy Cauchy. Hai dãy Cauchy có cùng giới hạn trong phép bổ sung đầy đủ của N3 (@def:cmpl-completion) khi và chỉ khi chúng cho cùng một $(x_n)$. Vậy bổ sung đầy đủ của không gian mêtric $M$ là môđun $\hat{M}$. Khoảng cách của nó là @eq:acmp-distance với hạt nhân của $\hat{M} \to M/I^nM$ thay cho $I^nM$. Với khoảng cách này, $\hat{M}$ luôn là một không gian mêtric đầy đủ. Đó chính là khoảng cách $I$-adic của $\hat{M}$ khi $I$ hữu hạn sinh, theo @prop:acmp-complete.

Với $\mathbb{Z}$ và $(p)$, ta được vành $\mathbb{Z}_p$ của N3 (@def:cmpl-p-adic-numbers). Ở đó @prop:cmpl-hensel-five đã tìm nghiệm của $x^2 + 1$ trong $\mathbb{Z}_5$ theo các bước của @sec:acmp-opening. Việc nâng modulo $p^n$, mỗi bước một chữ số, là @thm:zn-hensel trong T1.
