---
title: Tóm tắt
source: content/F1-proofs/06-relations/summary.md
source_hash: "bdd0c02e"
translator: agent
reviewed_by: ""
---

- Một quan hệ từ $A$ đến $B$ là một tập con $R$ của $A \times B$, và $a \mathrel{R} b$ nghĩa là $(a, b) \in R$ (@def:relation). Một quan hệ trên một tập hữu hạn là một bảng gồm các số 0 và 1, hoặc một đồ thị có hướng. Đồ thị của một hàm là một quan hệ có đúng một cặp cho mỗi phần tử của tập xác định. Mọi quan hệ đều có quan hệ ngược $R^{-1}$.
- Một quan hệ trên $A$ có thể phản xạ, đối xứng, phản đối xứng và bắc cầu (@def:reflexive, @def:rel-symmetric, @def:antisymmetric, @def:transitive). Bạn chứng minh mỗi tính chất bằng các phần tử tùy ý và bác bỏ nó bằng một phản ví dụ.
- Một quan hệ tương đương là quan hệ phản xạ, đối xứng và bắc cầu (@def:equivalence-relation). Các lớp $[a]$ của nó khác rỗng, và hai lớp hoặc bằng nhau hoặc rời nhau; $[a] = [b]$ đúng khi $a \sim b$ (@prop:class-equal-or-disjoint). Đồng dư theo môđun $n$ là ví dụ chính.
- Một phân hoạch của $A$ là một tập gồm các tập con khác rỗng, đôi một rời nhau, có hợp bằng $A$ (@def:partition). Quan hệ tương đương và phân hoạch mang cùng một dữ liệu (@thm:equivalence-partition).
- Tập thương $A/{\sim}$ là tập các lớp (@def:quotient-set). Một quy tắc trên tập thương là xác định tốt khi các đại diện tương đương cho cùng một giá trị, và khi đó nó là một hàm (@prop:well-defined-quotient-map). Phép cộng và phép nhân trên $\mathbb{Z}_n$ xác định tốt, và các số nguyên là các lớp của các cặp số tự nhiên (@def:int-pair, @prop:int-from-pairs).
- Một thứ tự bộ phận là quan hệ phản xạ, phản đối xứng và bắc cầu (@def:partial-order), và một thứ tự toàn phần là một thứ tự bộ phận trong đó hai phần tử bất kỳ đều so sánh được (@def:total-order). Một biểu đồ Hasse vẽ một thứ tự bộ phận hữu hạn qua các quan hệ phủ của nó.
- Một phần tử lớn nhất nằm trên mọi phần tử; một phần tử tối đại không có gì nằm trên nó. Một cận trên của $S$ nằm trên mọi phần tử của $S$, và cận trên nhỏ nhất $\sup S$ là cận trên bé nhất trong các cận trên (@def:least-upper-bound). Nó là duy nhất khi tồn tại (@prop:lub-unique), và trong $\mathbb{Q}$ nó có thể không tồn tại.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a \mathrel{R} b$ | $a$ có quan hệ $R$ với $b$ | @sec:relations-as-pairs |
| $R^{-1}$ | quan hệ ngược của $R$ | @sec:relations-as-pairs |
| $\Delta_A$ | đường chéo của $A$, tức quan hệ bằng nhau | @sec:relations-as-pairs |
| $a \sim b$ | $a$ tương đương với $b$ | @sec:equivalence-classes |
| $a \equiv b \pmod{n}$ | $a$ đồng dư với $b$ theo môđun $n$ | @sec:equivalence-classes |
| $[a]$ | lớp tương đương của $a$ | @sec:equivalence-classes |
| $A/{\sim}$ | tập thương của $A$ theo $\sim$ | @sec:quotient-sets |
| $\mathbb{Z}_n$ | các số nguyên theo môđun $n$ | @sec:quotient-sets |
| $a \preceq b$ | $a$ nằm dưới $b$ trong một thứ tự bộ phận | @sec:orders-hasse |
| $a \prec b$ | $a \preceq b$ và $a \neq b$ | @sec:orders-hasse |
| $\sup S$ | cận trên nhỏ nhất của $S$ | @sec:upper-bounds |
| $\inf S$ | cận dưới lớn nhất của $S$ | @sec:upper-bounds |
