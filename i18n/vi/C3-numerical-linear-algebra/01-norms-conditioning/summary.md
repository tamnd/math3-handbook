---
title: Tóm tắt
source: content/C3-numerical-linear-algebra/01-norms-conditioning/summary.md
source_hash: "bcacd5e9"
translator: agent
reviewed_by: ""
---

- Số điều kiện $\kappa(A) = \lVert A \rVert \, \lVert A^{-1} \rVert$ chặn mức một thay đổi tương đối của dữ liệu của $Ax = b$ có thể làm dời $x$ (@eq:cond-kappa). Sai số thuận không quá khoảng số điều kiện nhân sai số ngược (@eq:cond-rule-of-thumb).
- Các chuẩn $p$ thỏa bất đẳng thức Hölder (@def:cond-p-norm, @thm:cond-holder). Mọi chuẩn có một chuẩn đối ngẫu, đối ngẫu của đối ngẫu là chính chuẩn đó, và mọi $x \ne 0$ có một vectơ đối ngẫu (@def:cond-dual-norm, @prop:cond-dual-dual). Một chuẩn là tuyệt đối khi và chỉ khi nó là đơn điệu (@prop:cond-absolute-monotone).
- Các chuẩn toán tử là tương thích, và một ma trận hạng một có chuẩn $\lVert a \rVert \, \lVert b \rVert_D$ (@def:cond-consistent-norm, @lem:cond-rank-one). Chuẩn 2 bị chặn bởi chuẩn 1 và chuẩn $\infty$ (@prop:cond-two-norm-bound) và được tính bằng phương pháp lũy thừa (@alg:cond-norm-two). Các chuẩn Schatten và Ky Fan chỉ phụ thuộc vào các giá trị kỳ dị (@def:cond-unitarily-invariant, @def:cond-schatten).
- Số điều kiện của $x \mapsto Ax$, $b \mapsto A^{-1} b$ và $A \mapsto A^{-1}$ không quá $\kappa(A)$, và số cuối bằng nó (@prop:cond-matvec, @prop:cond-inverse-condition). Với các thay đổi có cỡ tương đối $\varepsilon$ của $A$ và $b$, thay đổi tương đối của $x$ không quá $2 \varepsilon \kappa(A)/(1 - \varepsilon \kappa(A))$, và cận thứ nhất là sắc (@thm:cond-perturbation).
- Khoảng cách tương đối từ $A$ tới các ma trận suy biến là $1/\kappa(A)$ với mọi chuẩn toán tử, còn chính khoảng cách đó theo chuẩn 2 là $\sigma_n$ (@thm:cond-gastinel-kahan).
- Số điều kiện Skeel $\operatorname{cond}(A) = \lVert\, |A^{-1}| \, |A| \,\rVert_\infty$ không đổi khi các hàng được co giãn, và phép co giãn hàng tốt nhất làm $\kappa_\infty(DA)$ bằng nó (@def:cond-skeel, @thm:cond-bauer-scaling, @alg:cond-skeel).
- Với các ma trận Hilbert, $\kappa_\infty(H_n)$ tăng khoảng 34 lần mỗi bước, và được tính chính xác trong số học hữu tỉ (@alg:cond-hilbert-exact). Các ma trận Vandermonde cũng tăng theo hàm mũ, chậm hơn tại các điểm Chebyshev (@fig:cond-vandermonde).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lVert x \rVert_p$ | một chuẩn được gọi tên theo chỉ số dưới của nó: chuẩn $p$ của một vectơ, chuẩn toán tử của một ma trận, chuẩn Frobenius với $F$, một chuẩn Schatten với $S_p$, một chuẩn Ky Fan với $(k)$ và chuẩn đối ngẫu với $D$ | @sec:cond-vector-norms |
| $\kappa_p(A)$ | số điều kiện $\lVert A \rVert \, \lVert A^{-1} \rVert$ của một ma trận $A$ theo chuẩn được gọi tên bằng chỉ số dưới | @sec:cond-problems |
| $\lvert A \rvert$ | ma trận các mô đun của các phần tử của $A$, với các bất đẳng thức giữa những ma trận như vậy theo từng phần tử | @sec:cond-componentwise |
| $\operatorname{cond}(A)$ | số điều kiện Skeel $\lVert\, \lvert A^{-1} \rvert \, \lvert A \rvert \,\rVert_\infty$ của một ma trận $A$, và $\operatorname{cond}(A, x)$ là số điều kiện theo thành phần tại $x$ | @sec:cond-componentwise |
