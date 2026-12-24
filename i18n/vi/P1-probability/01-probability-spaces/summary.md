---
title: Tóm tắt
source: content/P1-probability/01-probability-spaces/summary.md
source_hash: "2dbf662d"
translator: agent
reviewed_by: ""
---

- Một phép thử ngẫu nhiên có một không gian mẫu $\Omega$ gồm các kết cục. Biến cố là các tập kết cục, và “hoặc”, “và”, “không” trở thành hợp, giao và phần bù (@sec:ps-outcomes-events).
- Các phép thử vô hạn cần nhiều hơn phép đếm. Đồng xu tung đến khi ra mặt ngửa lần đầu cần tính cộng tính cho một họ đếm được các biến cố. Với vô hạn lần tung và với mũi phi tiêu, mỗi kết cục có xác suất 0, nên xác suất phải được cho trên các tập (@sec:ps-beyond-finite).
- Một σ-đại số chứa $\Omega$ và đóng với phép lấy phần bù và hợp đếm được (@def:sigma-algebra). Các phần tử của nó là các biến cố (@def:event-general). σ-đại số $\sigma(\mathcal{C})$ là σ-đại số nhỏ nhất chứa $\mathcal{C}$.
- Một độ đo xác suất có $\mathbb{P}(\Omega) = 1$ và cộng tính đếm được (@def:probability-space). Các mô hình hữu hạn là không gian xác suất (@prop:finite-space-is-probability-space).
- Từ các tiên đề: $\mathbb{P}(A^c) = 1 - \mathbb{P}(A)$, tính đơn điệu, và $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B) - \mathbb{P}(A \cap B)$ (@thm:probability-properties). Cận hợp $\mathbb{P}(\bigcup_n A_n) \le \sum_n \mathbb{P}(A_n)$ đúng với mọi biến cố (@thm:union-bound).
- Xác suất liên tục dọc theo các biến cố tăng và giảm (@thm:continuity-of-probability). Điều này cho các giới hạn như $\mathbb{P}(\text{không bao giờ ra mặt ngửa}) = 0$.
- Trên một tập đếm được, một xác suất cũng chính là một hàm trọng số $p$ với $\sum p(\omega) = 1$ (@def:discrete-probability-space). Không có cách chọn công bằng một số tự nhiên.
- Xác suất đều trên $[0, 1]$ gán cho mỗi khoảng độ dài của nó (@def:uniform-interval). Nó tồn tại trên các tập Borel (@thm:uniform-interval-exists, chứng minh trong N6). Các điểm và các tập đếm được có xác suất 0. Cây kim của Buffon cắt một đường thẳng với xác suất $\frac{2\ell}{\pi d}$.
- Không xác suất công bằng nào đo được mọi tập con của $[0, 1)$: một tập Vitali không có xác suất (@thm:no-uniform-all-subsets). Đó là lý do một không gian xác suất phải chỉ rõ σ-đại số của nó.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Omega$ | không gian mẫu, tập mọi kết cục | @sec:ps-outcomes-events |
| $\mathcal{F}$ | một σ-đại số trên không gian mẫu, họ các biến cố | @sec:ps-axioms |
| $\mathbb{P}(A)$ | xác suất của biến cố $A$ | @sec:ps-axioms |
| $\sigma(\mathcal{C})$ | σ-đại số sinh bởi một họ tập | @sec:ps-axioms |
| $\mathcal{B}(\mathbb{R})$ | σ-đại số các tập Borel, sinh bởi các khoảng | @sec:ps-axioms |
