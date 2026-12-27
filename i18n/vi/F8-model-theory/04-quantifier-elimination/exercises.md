---
title: "Bài tập"
source: content/F8-model-theory/04-quantifier-elimination/exercises.md
source_hash: "91bfc18e"
translator: agent
reviewed_by: ""
---

::: exercise exr:qelm-between {level=1}
Khử các lượng từ trong $\operatorname{DLO}$, và chứng minh cả hai chiều.

1. $\exists x \, (x < a \wedge b < x)$
2. $\exists x \, (x < a \wedge x < b \wedge c < x \wedge \neg x = d)$
:::

::: exercise exr:qelm-two-points {level=1}
1. Khử lượng từ khỏi $\exists x \, (\neg x = a \wedge \neg x = b)$ modulo $T_\infty$.
2. Làm tương tự modulo lý thuyết các tập có đúng hai phần tử.
:::

::: exercise exr:qelm-binary-space {level=1}
Cho $V$ là một không gian vectơ vô hạn trên $\mathbb{F}_2$ và $v \in V$. Liệt kê mọi tập con của $V$ định nghĩa được trên $\{v\}$. Có bao nhiêu tập con như vậy?
:::

::: exercise exr:qelm-three-x {level=1}
Giải $\exists x \, (a < 3x \wedge 3x < b)$ trong $\mathbb{Z}$ bằng cách chia trường hợp theo số dư của $a$ theo môđun $3$. Viết kết quả thành một công thức không có lượng từ của $\mathcal{L}_{\mathbb{Z}}$.
:::

::: exercise exr:qelm-integer-order {level=2}
1. Chỉ ra rằng $\operatorname{Th}(\mathbb{Z}, <)$ không có tính chất khử lượng từ.
2. Thêm các ký hiệu hàm cho $S(x) = x + 1$ và cho hàm ngược $S^{-1}$. Chỉ ra rằng lý thuyết của $(\mathbb{Z}, <, S, S^{-1})$ có tính chất khử lượng từ.
:::

::: exercise exr:qelm-first-element {level=2}
Cho $T$ là lý thuyết các thứ tự tuyến tính trù mật có phần tử đầu tiên và không có phần tử cuối cùng, trong ngôn ngữ $\{<\}$. Chỉ ra rằng $T$ không có tính chất khử lượng từ. Tìm một ngôn ngữ có thêm một ký hiệu trong đó lý thuyết này có tính chất khử lượng từ.
:::

::: exercise exr:qelm-divisible {level=2}
Cho $T$ là lý thuyết các nhóm abel chia được không xoắn $G \neq 0$ trong ngôn ngữ $\{+, -, 0\}$. Chỉ ra rằng $T$ có tính chất khử lượng từ. Chỉ ra rằng $T$ là bạn mô hình của lý thuyết các nhóm abel không xoắn.
:::

::: exercise exr:qelm-even {level=2}
Chỉ ra rằng không thể định nghĩa tập các số chẵn trong $(\mathbb{Z}, +, <, 0, 1)$ bằng một công thức không có lượng từ, kể cả khi dùng tham số.
:::

::: exercise exr:qelm-inductive {level=2}
Chỉ ra rằng một lý thuyết đầy đủ theo mô hình là lý thuyết quy nạp. Nêu một lý thuyết quy nạp không đầy đủ theo mô hình.
:::

::: exercise exr:qelm-not-model-complete {level=2}
Nêu một lý thuyết đầy đủ nhưng không đầy đủ theo mô hình. Gợi ý: so sánh $\mathbb{Z}$ với tập các số chẵn.
:::

::: exercise exr:qelm-fields {level=2}
Chỉ ra rằng một trường đóng tồn tại đối với lý thuyết các trường thì đóng đại số.
:::

::: exercise exr:qelm-frobenius {level=2}
1. Bằng phép khử lượng từ, tìm số lớn nhất không có dạng $4x + 7y$ với các số nguyên $x, y \geq 0$.
2. Làm tương tự với $ax + by$, trong đó $a, b \geq 2$ không có ước nguyên tố chung.
:::

::: exercise exr:qelm-equivalence {level=2}
1. Cho $T$ là lý thuyết của một quan hệ tương đương $E$ có vô hạn lớp, trong đó mọi lớp đều vô hạn. Chỉ ra rằng $T$ có tính chất khử lượng từ và đầy đủ.
2. Bây giờ cho mỗi lớp có đúng hai phần tử. Khử lượng từ khỏi $\exists x \, (E(x, a) \wedge \neg x = a \wedge \neg x = b)$.
:::

::: exercise exr:qelm-no-product {level=3}
Chỉ ra rằng không công thức nào của $\{+, -, 0, <\}$ với tham số định nghĩa được phép nhân trong $\mathbb{R}$. Gợi ý: một công thức như vậy sẽ dẫn tới một định nghĩa của parabol $y = x^2$. Hãy xét một điểm của parabol không nằm trên đường thẳng nào trong hữu hạn đường thẳng.
:::

::: exercise exr:qelm-dense-codense {level=3}
Cho $T$ là lý thuyết các thứ tự tuyến tính trù mật không có điểm đầu mút, có một vị từ một ngôi $P$, sao cho giữa hai điểm khác nhau luôn có một điểm thuộc $P$ và một điểm không thuộc $P$.

1. Nêu một mô hình đếm được. Chỉ ra rằng $T$ có tính chất khử lượng từ và đầy đủ.
2. Chỉ ra rằng $T$ là bạn mô hình của lý thuyết các thứ tự tuyến tính có một vị từ một ngôi.
:::

::: exercise exr:qelm-steps {level=3}
Cho $\varphi$ là một công thức sau bước 1 của @alg:qelm-cooper, với $n$ công thức nguyên tử có $x$. Các hệ số của $x$ có giá trị tuyệt đối không vượt quá $A$, và mọi $m$ trong các công thức $D_m$ không vượt quá $M$, trong đó $A, M \geq 1$.

1. Chỉ ra rằng $\Delta \leq (AM)^n$. Bước 5 kết hợp nhiều nhất bao nhiêu công thức?
2. Cho $\varphi$ là $y_1 < p_1 x \wedge \dots \wedge y_n < p_n x$ với $n$ số nguyên tố đầu tiên. Tìm $\Delta$. Một dạng ngắn không có lượng từ của $\exists x \, \varphi$ là gì?
3. Tìm một cận cho $\Delta$ không phụ thuộc vào $n$.
:::

::: exercise exr:qelm-groups {level=4}
Cho $G$ là một nhóm đóng tồn tại, và gọi $\chi(x, y)$ là công thức $\forall z \, (zx = xz \to zy = yz)$.

1. Cho $\psi(x)$ là một công thức không có lượng từ và không có tham số, được thỏa mãn bởi một bộ nào đó trong một nhóm $K$ nào đó. Chỉ ra rằng có một bộ trong $G$ thỏa mãn công thức này. Gợi ý: $G \times K$. Từ đó suy ra rằng $G$ chứa một bản sao của mỗi nhóm hữu hạn.
2. Dùng tính compact để chỉ ra rằng $G$ có một mở rộng sơ cấp $G'$ với các phần tử $a \neq 1$ và $c$ sao cho $\chi(a, c)$ đúng và $c$ không phải là một lũy thừa của $a$.
3. Cho $G'$ là một nhóm bất kỳ, $a \neq 1$, và giả sử $c$ không phải là một lũy thừa của $a$. Gọi $H$ là nhóm mọi hoán vị của tập $G'$, và đồng nhất $g \in G'$ với ánh xạ $x \mapsto gx$. Tìm một phần tử $t \in H$ giao hoán với $a$ và không giao hoán với $c$. Gợi ý: chỉ làm thay đổi các lũy thừa của $a$.
4. Chỉ ra rằng lý thuyết của $G$ không đầy đủ theo mô hình.
:::

::: exercise exr:qelm-three-coins {level=2 compute=true}
Hãy dùng gói `presburger`. Với những số nguyên $c \geq 0$ nào, phương trình $6x + 10y + 15z = c$ có một nghiệm gồm các số nguyên $x, y, z \geq 0$? Hãy để chương trình chứng minh cả việc danh sách tìm được đã đủ. Sau đó kiểm tra bằng tay số lớn nhất còn thiếu.
:::

::: exercise exr:qelm-lean {level=2 lean=true}
Cho $X$ là một kiểu vô hạn. Chứng minh trong Lean hai trường hợp của phép khử một lượng từ trong các tập vô hạn: với `s : Finset X`, phát biểu `∃ x, x = a ∧ ∀ b ∈ s, x ≠ b` tương đương với `a ∉ s`, và `∃ x, ∀ b ∈ s, x ≠ b` đúng.
:::

## Cùng trao đổi

- Một người bạn nói: “Phép khử lượng từ làm cho một lý thuyết trở thành quyết định được.” Còn thiếu hai điều gì? Hãy xem @prop:qelm-every-theory.
- *Giảng lại.* Vẽ mặt cong trong @fig:qelm-opening, và giải thích cho một người bạn vì sao “có một $x$” là một cái bóng.
- Dự án: Viết một chương trình cho $\operatorname{DOAG}$. Điều gì thay cho các số $t + 1, \dots, t + \Delta$?
