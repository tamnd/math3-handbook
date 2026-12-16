---
title: Tóm tắt
source: content/N5-complex-analysis/01-holomorphic/summary.md
source_hash: "f83c813e"
translator: agent
reviewed_by: ""
---

- Số phức là các cặp số thực với phép nhân @eq:hol-product, và chúng lập thành một trường với $i^2 = -1$ (@def:hol-complex-field, @thm:hol-field). Phép liên hợp và môđun thỏa $z\bar z = |z|^2$, $|zw| = |z||w|$ và bất đẳng thức tam giác (@def:hol-conjugate, @def:hol-modulus, @thm:hol-triangle). Không có thứ tự nào trên $\mathbb{C}$ tương thích với các phép toán của trường (@prop:hol-no-order).
- Một acgumen của $z \neq 0$ là một góc $\theta$ với $z = |z|(\cos\theta + i\sin\theta)$, và acgumen chính là acgumen nằm trong $(-\pi, \pi]$ (@def:hol-argument, @def:hol-principal-arg). Một tích nhân các môđun và cộng các acgumen (@prop:hol-polar-product), từ đó có công thức de Moivre và $n$ căn của mỗi $w \neq 0$ (@prop:hol-roots). Acgumen chính liên tục ngoài nửa trục thực âm và nhảy một lượng $2\pi$ khi đi qua nó (@prop:hol-arg-continuous).
- Với khoảng cách $|z - w|$, $\mathbb{C}$ là không gian mêtric đầy đủ $\mathbb{R}^2$. Một miền là một tập mở liên thông khác rỗng, và mỗi miền liên thông bằng các đường gấp khúc (@def:hol-region, @prop:hol-region-polygonal).
- Mặt phẳng mở rộng thêm điểm $\infty$ (@def:hol-extended-plane). Phép chiếu nổi biến nó lên mặt cầu đơn vị (@def:hol-stereographic). Khoảng cách dây cung biến nó thành một không gian mêtric compact (@def:hol-riemann-sphere, @prop:hol-sphere-compact), và các đường tròn và đường thẳng của mặt phẳng biến thành các đường tròn của mặt cầu (@thm:hol-stereographic-circles).
- Một hàm khả vi phức tại $a$ khi tỉ sai phân với một số gia phức có giới hạn (@def:hol-complex-differentiable). Các quy tắc của N1 vẫn đúng (@prop:hol-rules), và $\bar z$ không khả vi phức ở đâu cả (@prop:hol-conjugate-nowhere).
- Một hàm khả vi phức khi và chỉ khi nó có một đạo hàm toàn phần là một phép quay và một phép co giãn, tức là khi các phương trình Cauchy-Riemann đúng (@thm:hol-cauchy-riemann). Các đạo hàm riêng liên tục thỏa các phương trình cho một đạo hàm phức (@thm:hol-cr-sufficient). Với các đạo hàm Wirtinger, các phương trình có dạng $\partial f / \partial \bar z = 0$ (@def:hol-wirtinger).
- Hàm chỉnh hình là hàm khả vi phức trên một tập mở, và hàm nguyên là hàm khả vi phức trên toàn bộ $\mathbb{C}$ (@def:hol-holomorphic, @def:hol-entire). Trên một miền, $f' = 0$ hoặc phần thực, phần ảo hay môđun không đổi làm cho $f$ là hàm hằng (@thm:hol-zero-derivative, @prop:hol-modulus-constant). Phần thực và phần ảo là điều hòa (@cor:hol-harmonic-parts).
- Ảnh của các đường lưới và các đường mức thể hiện một hàm một biến phức trong mặt phẳng (@alg:hol-grid-image). Nơi $f' \neq 0$, các đường mức của phần thực và phần ảo cắt nhau theo góc vuông (@cor:hol-orthogonal-levels).
