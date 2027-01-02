---
title: 'Một ma trận cấp $p$'
source: content/A11-algebraic-groups/03-jordan-decomposition-groups/01-jdgr-opening.md
source_hash: "dc725a48"
translator: agent
reviewed_by: ""
---

Cho $u = 1 + E_{12} \in \mathrm{GL}_2$, ma trận có các hàng $(1, 1)$ và $(0, 1)$. Ta xét các lũy thừa của ma trận này trong hai đặc số, và ta so sánh chúng với các lũy thừa của một ma trận đường chéo.

## Các lũy thừa của $u$

Vì $E_{12}^2 = 0$, ta có $(1 + aE_{12})(1 + bE_{12}) = 1 + (a + b)E_{12}$. Vậy $u^m = 1 + mE_{12}$ với mỗi $m \in \mathbb{Z}$, trong đó $m$ chỉ phần tử $m \cdot 1 \in k$. Ánh xạ $a \mapsto 1 + aE_{12}$ là một đẳng cấu nhóm đại số từ $\mathbb{G}_a$ lên $U_2$, và ánh xạ này đưa $m$ đến $u^m$.

Cho $\operatorname{char} k = p > 1$. Khi đó $u^p = 1 + pE_{12} = 1$, và $u \neq 1$, nên $u$ có cấp $p$. Các lũy thừa của $u$ tạo thành tập hữu hạn $\{1 + aE_{12} : a \in \mathbb{F}_p\}$. Một tập hữu hạn điểm là đóng, nên tập này là bao đóng của chính nó, một nhóm con đóng có $p$ phần tử và số chiều $0$.

Cho $\operatorname{char} k = 0$. Khi đó các phần tử $m \cdot 1$ với $m \in \mathbb{Z}$ đôi một khác nhau, nên $u$ có cấp vô hạn. Một tập con đóng của đường thẳng $k$ khác $k$ là tập không điểm của một đa thức khác không, nên tập con đó hữu hạn. Vậy bao đóng của $\mathbb{Z} \cdot 1$ trong $\mathbb{G}_a$ là $\mathbb{G}_a$, và bao đóng của các lũy thừa của $u$ là $U_2$, một nhóm liên thông có số chiều $1$.

## Các lũy thừa của một ma trận đường chéo

Bây giờ cho $s = \operatorname{diag}(2, 1)$, với $\operatorname{char} k \neq 2$, để $s$ khả nghịch. Các lũy thừa của $s$ là $\operatorname{diag}(2^m, 1)$. Ánh xạ $a \mapsto \operatorname{diag}(a, 1)$ là một đẳng cấu từ $\mathbb{G}_m$ lên một nhóm con đóng của $\mathrm{GL}_2$. Trong đặc số $0$ các số $2^m$ đôi một khác nhau. Một tập con đóng của $\mathbb{G}_m$ khác $\mathbb{G}_m$ là hữu hạn, nên bao đóng của các lũy thừa của $s$ là một bản sao của $\mathbb{G}_m$. Trong đặc số $p > 2$ phần tử $2$ nằm trong $\mathbb{F}_p^\times$, nên $s$ có một cấp hữu hạn $m$. Cấp này chia hết $p - 1$, nên $m \neq 0$ trong $k$.

Vậy cả $u$ và $s$ đều có cấp hữu hạn trong đặc số $p > 2$, và có cấp vô hạn trong đặc số $0$. Sự khác nhau nằm ở chỗ khác. Bao đóng của các lũy thừa của $u$ là $\mathbb{G}_a$ hoặc một nhóm hữu hạn cấp $p$. Bao đóng của các lũy thừa của $s$ là $\mathbb{G}_m$ hoặc một nhóm hữu hạn có cấp $m$ với $m \neq 0$ trong $k$. Ma trận $u - 1$ lũy linh, và $s$ chéo hóa được.

## Câu hỏi

Các từ "chéo hóa được" và "lũy linh" mô tả ma trận, nên chúng phụ thuộc vào một phép nhúng vào $\mathrm{GL}_n$. Cùng nhóm $\mathbb{G}_a$ đó có những phép nhúng khác. Trong đặc số $0$ ánh xạ $t \mapsto 1 + tE_{12} + tE_{23} + \frac{t^2}{2}E_{13}$ là một đồng cấu đơn ánh $\mathbb{G}_a \to \mathrm{GL}_3$, như bạn có thể kiểm tra bằng tích của hai ma trận như vậy. Một lần nữa $1$ đi đến một ma trận $v$ với $v - 1$ lũy linh.

Câu hỏi của chương này là điều này có luôn xảy ra hay không. "Nửa đơn" hoặc "lũy đơn" có phải là một tính chất của một phần tử của một nhóm đại số, mà mỗi đồng cấu và mỗi phép nhúng đều giữ, hay không? Mục 3.3 trả lời là có. Sau đó Mục 3.6 giải thích hai bao đóng của mục này.

::: check chk:jdgr-opening
1. Cho $\operatorname{char} k = 5$. Tìm cấp của $u = 1 + E_{12}$ và cấp của $\operatorname{diag}(2, 1)$.
2. Kiểm tra rằng $t \mapsto 1 + tE_{12} + tE_{23} + \frac{t^2}{2}E_{13}$ là một đồng cấu $\mathbb{G}_a \to \mathrm{GL}_3$ khi $\operatorname{char} k = 0$.
3. Cho $\operatorname{char} k = 3$. Tìm mọi lũy thừa của $-u$, trong đó $u = 1 + E_{12}$, và cấp của $-u$.
:::
