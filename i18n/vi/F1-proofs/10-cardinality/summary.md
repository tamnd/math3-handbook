---
title: Tóm tắt
source: content/F1-proofs/10-cardinality/summary.md
source_hash: "a9d96c69"
translator: agent
reviewed_by: ""
---

- Hai tập là cùng lực lượng, $A \approx B$, khi có một song ánh giữa chúng (@def:equinumerous). Quan hệ $\approx$ có tính phản xạ, đối xứng và bắc cầu (@prop:card-equinumerous-equivalence). Một tập vô hạn có thể cùng lực lượng với một tập con thực sự của chính nó, như $\mathbb{N}$ với các số chẵn, và như khách sạn ở đầu chương với các phòng của nó sau một lần chuyển phòng.
- Một tập là hữu hạn khi nó cùng lực lượng với một tập $\{1, \dots, n\}$ nào đó (@def:finite-set). Không có đơn ánh nào từ $\{1, \dots, n + 1\}$ tới $\{1, \dots, n\}$ (@thm:no-injection-succ), nên số phần tử $\lvert A \rvert$ được xác định tốt, và nguyên lý chuồng bồ câu đúng (@cor:card-pigeonhole). Một tập hữu hạn không cùng lực lượng với một tập con thực sự, và một tập mà $\mathbb{N}$ có đơn ánh vào là vô hạn.
- Một tập là đếm được khi nó hữu hạn hoặc cùng lực lượng với $\mathbb{N}$ (@def:countable). Với một tập khác rỗng, điều này đúng khi và chỉ khi có một đơn ánh vào $\mathbb{N}$, và khi và chỉ khi có một toàn ánh từ $\mathbb{N}$ (@prop:countable-iff-injection). Các tập con và các ảnh của tập đếm được là đếm được.
- Hàm ghép cặp Cantor $\pi(m, n) = T(m + n) + n$ là một song ánh $\mathbb{N} \times \mathbb{N} \to \mathbb{N}$ (@prop:card-pairing), và @alg:pairing tính nó cùng hàm ngược của nó. Các tập $\mathbb{Z}$ và $\mathbb{Q}$ là đếm được (@thm:rationals-countable), và cây Calkin-Wilf liệt kê các số hữu tỉ dương không lặp lại (@prop:card-calkin-wilf).
- Các tích hữu hạn, các hợp đếm được và các danh sách hữu hạn của một tập đếm được là đếm được (@prop:card-product-countable, @prop:card-countable-union, @prop:card-finite-sequences). Chứng minh cho hợp đếm được dùng tiên đề chọn đếm được.
- Một tập là không đếm được khi nó không phải là một tập đếm được (@def:uncountable). Lập luận đường chéo chứng minh rằng tập $\{0, 1\}^{\mathbb{N}}$ các dãy gồm các số 0 và 1 là không đếm được (@thm:cantor-diagonal). Nhờ hàm chỉ thị $\chi_S$, tập $\mathcal{P}(\mathbb{N})$ cũng vậy, và $\mathbb{R}$ cũng vậy.
- Không có hàm $A \to \mathcal{P}(A)$ nào là toàn ánh (@thm:cantor-power-set), nên $A \prec \mathcal{P}(A)$ với mỗi tập $A$ (@cor:card-power-larger), và không có cỡ lớn nhất. Chứng minh này là nghịch lý Russell được biến thành một định lý.
- Nếu $A \preceq B$ và $B \preceq A$, thì $A \approx B$ (@thm:schroeder-bernstein). Các đơn ánh theo cả hai chiều thường dễ tìm hơn một song ánh. Chẳng hạn $[0, 1] \approx (0, 1)$ và $\mathbb{R} \approx \mathcal{P}(\mathbb{N})$.
- Cỡ của $\mathbb{N}$ là $\aleph_0$. Giả thuyết continuum, nói rằng không có tập nào có cỡ nằm ngặt giữa $\mathbb{N}$ và $\mathbb{R}$, không chứng minh được cũng không bác bỏ được từ các tiên đề thông thường của tập hợp. Tiên đề chọn làm cho hai tập bất kỳ so sánh được với nhau.
- Trong Lean, một song ánh là một tương đương `α ≃ β`, tức một hàm cùng với hàm ngược của nó. Mathlib có `Countable`, `Nat.pair`, `Function.cantor_surjective` và `Function.Embedding.schroeder_bernstein`, và lập luận đường chéo cũng như định lý Cantor mỗi cái chỉ cần vài dòng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A \approx B$ | $A$ cùng lực lượng với $B$: có một song ánh từ $A$ tới $B$ | @sec:same-size |
| $\lvert A \rvert$ | số phần tử của một tập hữu hạn $A$ | @sec:finite-sets |
| $\chi_S$ | hàm chỉ thị của một tập con $S$, nhận giá trị 1 trên $S$ và 0 ngoài $S$ | @sec:diagonal-argument |
| $A \preceq B$ | $A$ lớn không quá $B$: có một đơn ánh từ $A$ tới $B$ | @sec:cantor-theorem |
| $A \prec B$ | $A$ nhỏ hơn $B$: $A \preceq B$ và $A$ không cùng lực lượng với $B$ | @sec:cantor-theorem |
| $\aleph_0$ | alep không, cỡ của $\mathbb{N}$ và của mỗi tập vô hạn đếm được | @sec:continuum-choice |
