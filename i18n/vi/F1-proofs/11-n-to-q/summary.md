---
title: Tóm tắt
source: content/F1-proofs/11-n-to-q/summary.md
source_hash: "d46133d4"
translator: agent
reviewed_by: ""
---

- Một hệ Peano là một tập có một phần tử đầu $z$ và một bước đơn ánh $s$, sao cho $z$ không là một giá trị của $s$ và tiên đề quy nạp đúng (@def:peano-system). Mỗi tiên đề đều cần thiết: bỏ bất kỳ tiên đề nào cũng cho phép các hệ của @ex:nq-not-peano.
- Định lý đệ quy (@thm:recursion-theorem) nói rằng với mỗi $a \in X$ và mỗi $g \colon X \to X$ có đúng một $f \colon \mathbb{N} \to X$ với $f(0) = a$ và $f(s(n)) = g(f(n))$. Chứng minh của nó lấy tập nhỏ nhất các cặp mà hai quy tắc bắt buộc phải có, và chỉ ra rằng đó là đồ thị của một hàm.
- Phép cộng và phép nhân trên $\mathbb{N}$ đến từ định lý đệ quy: $m + s(n) = s(m + n)$ và $m \cdot s(n) = mn + m$ (@eq:nq-add, @eq:nq-mul). Các quy tắc của chúng, chẳng hạn tính giao hoán và luật giản ước, suy ra bằng quy nạp (@prop:nat-add-comm, @prop:nq-add-cancel, @prop:nq-mul-rules). Thứ tự $m \leq n$, nghĩa là $n = m + k$, là một thứ tự toàn phần, không có số nào nằm giữa $m$ và $s(m)$ (@prop:nq-nat-order).
- Các số nguyên là các lớp của các cặp $(a, b)$ các số tự nhiên theo quan hệ $a + d = b + c$. Tích $[(a, b)] \cdot [(c, d)] = [(ac + bd, ad + bc)]$ xác định tốt (@prop:nq-int-mul), và $\mathbb{Z}$ là một vành giao hoán không có ước của không, với một thứ tự toàn phần (@prop:nq-int-rules). Âm nhân âm thành dương là do định nghĩa này.
- Các số hữu tỉ là các lớp của các cặp trong $\mathbb{Z} \times \mathbb{Z}^{*}$ theo quan hệ $ad = bc$ (@def:rat-pair). Các quy tắc về phân số xác định tốt, và $\mathbb{Q}$ là một trường sắp thứ tự (@prop:rat-pair-field-ops). Mỗi số hữu tỉ có đúng một cặp ở dạng tối giản (@prop:nq-lowest-terms), và khai triển thập phân của nó lặp lại, theo nguyên lý chuồng bồ câu (@prop:nq-decimal-repeats).
- Tập các số hữu tỉ có bình phương nhỏ hơn 2 bị chặn trên. Nó không có phần tử lớn nhất, và các cận trên của nó không có phần tử nhỏ nhất, nên nó không có cận trên nhỏ nhất trong $\mathbb{Q}$ (@prop:rationals-gap). Ánh xạ $N(b) = \frac{b^2 + 2}{2b}$ cho các cận trên hữu tỉ khép dần về $\sqrt2$.
- Các số thực phải tạo thành một trường sắp thứ tự đầy đủ chứa $\mathbb{Q}$. N1 lấy điều này làm tiên đề, và ta có thể xây dựng các số thực từ $\mathbb{Q}$ bằng các lát cắt Dedekind hoặc bằng các lớp dãy Cauchy. Mỗi bước của chuỗi $\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$ được thêm một phép toán hoặc một tính chất và mất một tính chất khác.
- Trong Lean, một kiểu quy nạp với các hàm tạo `zero` và `succ` là một hệ Peano, một định nghĩa đệ quy là một hàm định nghĩa bằng so khớp mẫu, và một chứng minh bằng quy nạp là tactic `induction`. Kiểu `ℚ` của Mathlib lưu mỗi số hữu tỉ ở dạng tối giản.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{N}$ | tập các số tự nhiên 0, 1, 2, và cứ thế | @sec:peano-axioms |
| $\mathbb{Z}$ | tập các số nguyên ..., -2, -1, 0, 1, 2, và cứ thế | @sec:integer-pairs |
| $\mathbb{Z}^{*}$ | tập các số nguyên khác 0 | @sec:rationals |
| $\mathbb{Q}$ | trường các số hữu tỉ | @sec:rationals |
