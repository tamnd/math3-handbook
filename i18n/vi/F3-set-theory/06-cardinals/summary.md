---
title: Tóm tắt
source: content/F3-set-theory/06-cardinals/summary.md
source_hash: "ec8fc2d1"
translator: agent
reviewed_by: ""
---

- Một số thứ tự đầu là một số thứ tự không cùng lực lượng với một số thứ tự nhỏ hơn, và một bản số là một số thứ tự đầu (@def:crd-initial-ordinal, @def:crd-cardinal). Với một tập $A$ có một thứ tự tốt, $|A|$ là số thứ tự nhỏ nhất cùng lực lượng với $A$, và $|A| \le |B|$ đúng khi $A \preceq B$ (@prop:crd-compare).
- Định lý Hartogs cho, với mỗi tập $A$, số thứ tự nhỏ nhất $h(A)$ không đơn ánh vào $A$, mà không dùng tiên đề chọn (@thm:crd-hartogs). Bản số kế tiếp là $\kappa^+ = h(\kappa)$.
- Các aleph là $\omega_0 = \omega$, $\omega_{\alpha + 1} = \omega_\alpha^+$ và $\omega_\lambda = \sup_{\alpha < \lambda} \omega_\alpha$ (@def:crd-aleph). Chúng liệt kê mỗi bản số vô hạn đúng một lần, theo thứ tự (@prop:crd-alephs). Số thứ tự $\omega_1$ là tập các số thứ tự đếm được.
- Tổng và tích của các bản số là lực lượng của một hợp rời và của một tích (@def:crd-sum, @def:crd-product). Chúng giao hoán và kết hợp, và phép nhân phân phối đối với phép cộng (@prop:crd-laws). Hàm ghép cặp của Cantor chứng tỏ $\aleph_0 \cdot \aleph_0 = \aleph_0$ (@alg:crd-cantor-pairing).
- Thứ tự chính tắc liệt kê các cặp số thứ tự theo từng lớp vỏ (@def:crd-canonical-order, @prop:crd-canonical-order, @alg:crd-canonical-order). Trên $\omega_\alpha \times \omega_\alpha$ nó có kiểu $\omega_\alpha$, nên $\kappa \cdot \kappa = \kappa$ với mỗi $\kappa$ vô hạn (@thm:crd-hessenberg). Do đó $\kappa + \lambda = \kappa \cdot \lambda = \max(\kappa, \lambda)$ khi một trong hai vô hạn và cả hai khác không (@prop:crd-max).
- Lũy thừa $\kappa^\lambda$ là lực lượng của tập các hàm từ $\lambda$ tới $\kappa$ (@def:crd-power). Nó thỏa mãn $\kappa^{\lambda + \mu} = \kappa^\lambda \cdot \kappa^\mu$ và $(\kappa^\lambda)^\mu = \kappa^{\lambda \cdot \mu}$ (@prop:crd-power-laws). $|\mathcal{P}(A)| = 2^{|A|}$, và $\kappa < 2^\kappa$.
- $|\mathbb{R}| = 2^{\aleph_0} = \aleph_0^{\aleph_0} = \mathfrak{c}$, và $|\mathbb{R}^n| = \mathfrak{c}$ (@prop:crd-continuum).
- Một hợp của $|I|$ tập có lực lượng nhiều nhất $\kappa$ có lực lượng nhiều nhất $|I| \cdot \kappa$. Chứng minh chọn một cách liệt kê cho mỗi tập (@thm:crd-union-bound). Bản số $\aleph_\omega$ là hợp của đếm được các tập nhỏ hơn.
- Các số beth là $\beth_0 = \aleph_0$, $\beth_{\alpha + 1} = 2^{\beth_\alpha}$ và cận trên nhỏ nhất tại các số thứ tự giới hạn (@def:crd-beth). $|C(\mathbb{R})| = \beth_1$, và $|\mathbb{R}^{\mathbb{R}}| = |\mathcal{P}(\mathbb{R})| = \beth_2$ (@prop:crd-continuous-functions).
- Trong Mathlib, `Cardinal.mk`, `Cardinal.mul_eq_self`, `Cardinal.add_eq_max`, `Cardinal.cantor`, `Cardinal.aleph`, `Cardinal.beth`, `Cardinal.power_def` và `Cardinal.mk_real` phát biểu các sự kiện của chương này.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lvert A \rvert$ | bản số của một tập $A$, số thứ tự nhỏ nhất cùng lực lượng với $A$ | @sec:crd-cardinals |
| $\omega_\alpha$ | số thứ tự đầu có chỉ số $\alpha$, bản số vô hạn thứ $\alpha$ xem như một số thứ tự | @sec:crd-hartogs |
| $\aleph_\alpha$ | aleph $\alpha$, bản số vô hạn có chỉ số $\alpha$ | @sec:crd-hartogs |
| $h(A)$ | số Hartogs của $A$, số thứ tự nhỏ nhất không đơn ánh vào $A$ | @sec:crd-hartogs |
| $\kappa^{+}$ | bản số kế tiếp của $\kappa$, bản số nhỏ nhất lớn hơn $\kappa$ | @sec:crd-hartogs |
| $\mathfrak{c}$ | bản số của continuum, 2 mũ aleph không | @sec:crd-exponentiation |
| $\beth_\alpha$ | beth $\alpha$, số beth có chỉ số $\alpha$ | @sec:crd-beth |
