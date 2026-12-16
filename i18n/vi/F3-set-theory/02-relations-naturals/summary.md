---
title: Tóm tắt
source: content/F3-set-theory/02-relations-naturals/summary.md
source_hash: "ef3659ec"
translator: agent
reviewed_by: ""
---

- Cặp Kuratowski là $(a, b) = \{\{a\}, \{a, b\}\}$ (@def:zrel-kuratowski-pair). Nó thỏa $(a, b) = (c, d)$ khi và chỉ khi $a = c$ và $b = d$ (@thm:zrel-pair). Các tọa độ lấy lại được từ tập: $\bigcap p = \{a\}$, và $\bigcup p = \{a, b\}$.
- Tích $A \times B$ là một tập, được tách ra từ $\mathcal{P}(\mathcal{P}(A \cup B))$ bằng tiên đề tách (@prop:zrel-product-set, @def:zrel-product). Một quan hệ là một tập các cặp. Tập xác định và tập giá trị của nó nằm trong $\bigcup \bigcup R$, và nghịch đảo, các hợp thành, các thu hẹp và các ảnh của nó đều là tập.
- Một hàm là một quan hệ trong đó mỗi phần tử của tập xác định có đúng một giá trị (@def:zrel-function). Các hàm từ $A$ vào $B$ tạo thành tập $B^A \subseteq \mathcal{P}(A \times B)$ (@prop:zrel-functions-set). Các họ, hợp của chúng và tích của chúng đều là tập.
- Phép kế tiếp là $S(x) = x \cup \{x\}$ (@def:zrel-successor), và một tập là bắc cầu khi các phần tử của nó là tập con của nó (@def:zrel-transitive). Các số tự nhiên von Neumann là $0 = \emptyset$, $1 = \{0\}$, $2 = \{0, 1\}$, và $\omega$ là tập quy nạp nhỏ nhất (@def:zrel-omega). Mỗi số tự nhiên và $\omega$ đều bắc cầu (@prop:zrel-nat-transitive).
- Quy nạp trên $\omega$ suy ra từ định nghĩa của $\omega$ (@thm:zrel-omega-induction). $(\omega, 0, s)$ là một hệ Peano (@thm:zrel-omega-peano), và định lý đệ quy đúng trong ZF (@thm:zrel-recursion), với tiên đề thay thế khi các giá trị không nằm trong một tập cho trước.
- Phép cộng và phép nhân trên $\omega$ được định nghĩa bằng đệ quy, và các quy tắc của F1 đều đúng. Thứ tự là quan hệ thuộc: $m < n$ khi và chỉ khi $m \in n$, và khi đó $m \subsetneq n$ (@prop:zrel-order-membership). Mỗi tập khác rỗng các số tự nhiên có một phần tử nhỏ nhất (@prop:zrel-omega-well-ordered).
- $\mathbb{Z}$ và $\mathbb{Q}$ là thương của các tập cặp, và $\mathbb{R}$ là tập các lát cắt trong $\mathcal{P}(\mathbb{Q})$. Mỗi hệ số là một tập của ZF, và mỗi hệ chứa một bản sao của hệ đứng trước nó.
- @alg:zrel-pair và @alg:zrel-nat tính mã Ackermann của các cặp và của các số tự nhiên. Mã của $S(n)$ là $c(n) + 2^{c(n)}$.
- Trong Mathlib, `ZFSet.pair` là cặp Kuratowski, `ZFSet.prod` và `ZFSet.funs` là $A \times B$ và $B^A$, và `Ordinal.toZFSet` gửi mỗi số tự nhiên tới tập von Neumann của nó.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(a, b)$ | cặp Kuratowski $\{\{a\}, \{a, b\}\}$ | @sec:zrel-pairs |
| $A \times B$ | tập các cặp $(a, b)$ với $a \in A$ và $b \in B$ | @sec:zrel-relations |
| $\operatorname{dom} R$ | tập xác định của quan hệ $R$ | @sec:zrel-relations |
| $\operatorname{ran} R$ | tập giá trị của quan hệ $R$ | @sec:zrel-relations |
| $R^{-1}$ | nghịch đảo của quan hệ $R$ | @sec:zrel-relations |
| $S \circ R$ | hợp thành của các quan hệ $R$ và $S$ | @sec:zrel-relations |
| $R \restriction C$ | thu hẹp của $R$ trên tập $C$ | @sec:zrel-relations |
| $R[C]$ | ảnh của tập $C$ qua $R$ | @sec:zrel-relations |
| $A/E$ | tập các lớp của quan hệ tương đương $E$ trên $A$ | @sec:zrel-relations |
| $B^A$ | tập các hàm từ $A$ vào $B$ | @sec:zrel-functions |
| $\prod_{i \in I} A_i$ | tích của họ $(A_i)_{i \in I}$ | @sec:zrel-functions |
| $S(x)$ | số kế tiếp $x \cup \{x\}$ | @sec:zrel-von-neumann |
| $\omega$ | tập quy nạp nhỏ nhất, tập các số tự nhiên của ZF | @sec:zrel-von-neumann |
| $s$ | hàm kế tiếp $n \mapsto S(n)$ trên $\omega$ | @sec:zrel-recursion |
