---
title: Tóm tắt
source: content/C3-numerical-linear-algebra/06-eigenvalue-perturbation/summary.md
source_hash: "8a9375ee"
translator: agent
reviewed_by: ""
---

- Một trị riêng đơn dịch chuyển khoảng $\kappa(\lambda) \lVert E \rVert$, và một vectơ riêng dịch chuyển khoảng $\lVert E \rVert$ chia cho một khoảng cách (@def:ept-left-eigenvector, @alg:ept-eigencondition).
- Định lý Bauer-Fike chặn độ dịch chuyển bằng $\kappa(V) \lVert E \rVert$, và định lý Henrici chặn nó bằng độ lệch khỏi tính chuẩn tắc, với một căn bậc $n$ (@def:ept-departure, @thm:ept-henrici).
- Các trị riêng Hermite dịch chuyển nhiều nhất $\lVert E \rVert$, và $\lVert E \rVert_F$ theo tổng bình phương. Một thương Rayleigh cách một trị riêng không quá $\lVert r \rVert$, và không quá $\lVert r \rVert^{2}$ chia cho một khoảng cách (@thm:ept-hoffman-wielandt, @prop:ept-residual, @prop:ept-kato-temple).
- Một không gian con bất biến quay nhiều nhất $\lVert E \rVert$ chia cho khoảng cách tới các trị riêng còn lại, đo bằng các góc chính tắc (@def:ept-canonical-angles, @thm:ept-davis-kahan).
- Giả phổ $\Lambda_\varepsilon(A)$ chứa các trị riêng của mọi $A + E$ với $\lVert E \rVert < \varepsilon$, tức là các điểm có $\sigma_{\min}(z I - A) < \varepsilon$ (@thm:ept-pseudospectra, @prop:ept-normal-pseudospectra, @alg:ept-pseudospectra-grid).
- Miền giá trị số là lồi và chứa các trị riêng. Với một ma trận $2 \times 2$, nó là một hình elip đóng (@prop:ept-spectrum-in-field, @prop:ept-elliptical-range, @thm:ept-toeplitz-hausdorff, @alg:ept-field-boundary).
- Hoành độ số là tốc độ tăng ban đầu của $\lVert e^{tA} \rVert$. Hằng số Kreiss chặn dưới $\sup_k \lVert A^k \rVert$ và, sai khác thừa số $e n$, chặn trên nó (@thm:ept-kreiss).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{dep}(A)$ | độ lệch khỏi tính chuẩn tắc của $A$ | @sec:ept-normality |
| $\Theta(\mathcal{X}, \mathcal{Y})$ | ma trận đường chéo gồm các góc chính tắc giữa $\mathcal{X}$ và $\mathcal{Y}$ | @sec:ept-subspaces |
| $\Lambda_\varepsilon(A)$ | $\varepsilon$-giả phổ của $A$ | @sec:ept-pseudospectra |
| $W(A)$ | miền giá trị số của $A$ | @sec:ept-field |
| $\omega(A)$ | hoành độ số của $A$ | @sec:ept-field |
| $K(A)$ | hằng số Kreiss của $A$ | @sec:ept-field |
