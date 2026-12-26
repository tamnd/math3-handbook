---
title: Tóm tắt
source: content/F14-monoidal-categories/04-hopf-algebras/summary.md
source_hash: "0837960c"
translator: agent
reviewed_by: ""
---

- Một vật vị nhóm tác động lên các môđun (@def:hpfm-module), và các hàm tử monoidal lỏng bảo toàn các vị nhóm và các môđun (@prop:hpfm-lax-monoid).
- Mỗi ánh xạ trong $\mathsf{Ord}$ là một tổng của các tích lặp. Vậy một vị nhóm trong một phạm trù monoidal ngặt cũng chính là một hàm tử monoidal ngặt từ $\mathsf{Ord}$ (@thm:hpfm-universal-monoid).
- Một đối vị nhóm là một vị nhóm lật ngược. Trong một phạm trù có các tích hữu hạn, mỗi vật có đúng một cấu trúc đối vị nhóm (@prop:hpfm-set-comonoid). Trong không gian vectơ, đối vị nhóm là đối đại số.
- Các ánh xạ từ một đối vị nhóm đến một vị nhóm lập thành một vị nhóm với tích chập (@prop:hpfm-convolution). Các phần tử kiểu nhóm khác nhau thì độc lập tuyến tính (@prop:hpfm-grouplike).
- Trong một song đại số, $\Delta$ và $\varepsilon$ là các đồng cấu đại số, hay cũng thế, $\mu$ và $\eta$ là các cấu xạ đối đại số (@prop:hpfm-bialgebra).
- Ánh xạ đối cực là nghịch đảo của ánh xạ đồng nhất đối với tích chập. Nó là duy nhất, nó đảo thứ tự của phép nhân và của phép đối nhân, và $S^2 = 1$ nếu $H$ giao hoán hoặc đối giao hoán (@thm:hpfm-antipode).
- Vị nhóm Hopf trong tập hợp là nhóm (@prop:hpfm-set-hopf). Một song đại số là một đại số Hopf khi và chỉ khi ánh xạ trượt của nó là song ánh (@thm:hpfm-shear).
- Đại số Taft $H_{n, q}$ có số chiều $n^2$ và có ánh xạ đối cực cấp $2n$ (@thm:hpfm-taft).
- Đối ngẫu của một đại số Hopf hữu hạn chiều là một đại số Hopf (@thm:hpfm-dual).
- Một đại số Frobenius, xem như một môđun, đẳng cấu với không gian đối ngẫu của nó. Nó cũng có một phép đối nhân với $a \Delta(b) = \Delta(ab) = \Delta(a) b$ (@thm:hpfm-frobenius).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathsf{Mod}_M(\mathcal{C})$ | phạm trù các môđun trên vật vị nhóm $M$ | @sec:hpfm-monoids |
| $\mathsf{Ord}$ | phạm trù các tập hữu hạn có thứ tự $n$, với tổng $m \oplus n$ làm tích tensor | @sec:hpfm-monoids |
| $\mu_k$ | tích của $k$ nhân tử trong một vật vị nhóm | @sec:hpfm-monoids |
| $\Delta$, $\varepsilon$ | phép đối nhân và đối đơn vị | @sec:hpfm-coalgebras |
| $c_1 \otimes c_2$ | cùng với một dấu tổng, phép đối nhân của $c$ trong ký hiệu Sweedler | @sec:hpfm-coalgebras |
| $f * g$ | tích chập của $f$ và $g$ | @sec:hpfm-coalgebras |
| $G(C)$, $P(C)$ | tập các phần tử kiểu nhóm và tập các phần tử nguyên thủy | @sec:hpfm-coalgebras, @sec:hpfm-bialgebras |
| $S$ | ánh xạ đối cực | @sec:hpfm-antipode |
| $\beta$ | ánh xạ trượt $x \otimes y \mapsto \sum x_1 \otimes x_2 y$ | @sec:hpfm-hopf-monoids |
| $H_{n, q}$ | đại số Taft | @sec:hpfm-taft |
| $\widehat{G}$ | nhóm các đặc trưng của $G$ | @sec:hpfm-frobenius |
| $\tau$, $a \tau$ | một dạng Frobenius, dạng $x \mapsto \tau(xa)$ | @sec:hpfm-frobenius |
