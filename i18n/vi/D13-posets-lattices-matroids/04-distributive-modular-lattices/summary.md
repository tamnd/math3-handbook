---
title: "Tóm tắt"
source: content/D13-posets-lattices-matroids/04-distributive-modular-lattices/summary.md
source_hash: "7a6f3930"
translator: agent
reviewed_by: ""
---

- Một dàn là một tập sắp thứ tự trong đó hai phần tử bất kỳ có một hội $x \vee y$ và một giao $x \wedge y$. Hai phép toán này tuân theo bốn luật, và ngược lại một tập với hai phép toán tuân theo các luật đó là một dàn (@prop:dml-laws). Một dàn con là một tập con đóng đối với cả hai phép toán, và một đồng cấu dàn bảo toàn cả hai phép toán.
- Các tập đóng của một hệ tập đóng lập thành một dàn, với giao là giao của các tập hợp và hội là bao đóng của hợp (@prop:dml-closure-operator). Mỗi dàn hữu hạn đều nhận được theo cách này, từ các tập dưới $\mathord{\downarrow} x$ (@prop:dml-representation).
- Một dàn là dàn môđula nếu $x \vee (y \wedge z) = (x \vee y) \wedge z$ mỗi khi $x \le z$. Các không gian con của một không gian vectơ và các nhóm con chuẩn tắc của một nhóm lập thành các dàn môđula (@prop:dml-subspaces). Một dàn là dàn môđula khi và chỉ khi nó không có dàn con nào đẳng cấu với ngũ giác $N_5$ (@thm:dml-pentagon). Trong một dàn môđula, các đoạn $[a \wedge b, a]$ và $[b, a \vee b]$ đẳng cấu với nhau (@thm:dml-transposition).
- Một dàn là dàn phân phối nếu $x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z)$ với mọi $x, y, z$, và khi đó luật đối ngẫu cũng đúng (@prop:dml-two-laws). Một dàn là dàn phân phối khi và chỉ khi nó không có dàn con nào đẳng cấu với $N_5$ hoặc với hình thoi $M_3$ (@thm:dml-diamond). Trong một dàn phân phối, $x \wedge a = x \wedge b$ và $x \vee a = x \vee b$ cho $a = b$ (@cor:dml-cancellation).
- Một dàn là dàn nửa môđula nếu $x \wedge y \lessdot x$ kéo theo $y \lessdot x \vee y$. Một dàn hữu hạn là dàn nửa môđula khi và chỉ khi nó phân bậc và $\rho(x) + \rho(y) \ge \rho(x \vee y) + \rho(x \wedge y)$ (@thm:dml-semimodular). Nó là dàn môđula khi và chỉ khi điều này đúng với dấu bằng (@cor:dml-both-sides). Dàn phân hoạch $\Pi_n$ là dàn nửa môđula, và nó không phải là dàn môđula khi $n \ge 4$ (@prop:dml-partitions).
- Trong một dàn môđula hữu hạn, mọi phân tích không thừa của một phần tử thành các phần tử bất khả quy đối với hội có cùng số các hạng tử (@thm:dml-kurosh-ore). Trong một dàn phân phối, phân tích đó là duy nhất.
- Một dàn môđula hữu hạn là dàn có phần bù khi và chỉ khi nó là dàn nguyên tử, và khi đó nó là dàn có phần bù tương đối (@prop:dml-atomistic). Một dàn phân phối hữu hạn có phần bù là một dàn Boole $B_n$ (@cor:dml-boolean).
- Ba phần tử của một dàn phân phối sinh ra một dàn con có nhiều nhất 18 phần tử, mỗi phần tử là một hội của các giao, và cận 18 đạt được (@prop:dml-free-distributive).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $M_3$ | hình thoi, dàn có $\hat{0}$, $\hat{1}$ và ba phần tử đôi một không so sánh được nằm giữa chúng | @sec:dml-opening |
| $N_5$ | ngũ giác, dàn có các phần tử $\hat{0} < a < c < \hat{1}$ và $\hat{0} < b < \hat{1}$, trong đó $b$ không so sánh được với $a$ và với $c$ | @sec:dml-operations |
| $\mathord{\downarrow} x$ | tập mọi $y$ với $y \le x$ | @sec:dml-closure |
| $x \lessdot y$ | $y$ phủ $x$ | @sec:dml-modular |
| $\overline{X}$ | bao đóng của một tập $X$, tập đóng nhỏ nhất chứa $X$ | @sec:dml-closure |
| $\rho(x)$ | hạng của một phần tử $x$ của một dàn phân bậc, độ dài của mỗi xích tối đại của $[\hat{0}, x]$ | @sec:dml-semimodular |
| $\operatorname{Irr}(L)$ | tập các phần tử bất khả quy đối với hội của một dàn $L$ | @sec:dml-decompositions |
