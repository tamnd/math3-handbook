---
title: Tóm tắt
source: content/N2-multivariable-calculus/06-higher-derivatives/summary.md
source_hash: "5907a158"
translator: agent
reviewed_by: ""
---

- Các đạo hàm riêng cấp hai của $f$ tại $\mathbf{a}$ lập thành ma trận Hesse $H_f(\mathbf{a})$, là ma trận Jacobi của gradient (@def:hessian).
- Nếu các đạo hàm riêng hỗn hợp $f_{xy}$ và $f_{yx}$ tồn tại gần một điểm và liên tục tại điểm đó, thì chúng bằng nhau tại đó (@thm:schwarz). Chứng minh viết sai phân kép $S(h, k)$ theo hai cách. Vậy ma trận Hesse của một hàm thuộc lớp $C^2$ là đối xứng (@prop:hessian-symmetric). Không có tính liên tục, các đạo hàm riêng hỗn hợp có thể khác nhau (@ex:hder-peano-counterexample).
- Một hàm thuộc lớp $C^k$ nếu mọi đạo hàm riêng cấp đến $k$ của nó tồn tại và liên tục (@def:class-ck-rn). Tổng, tích, thương và hàm hợp của các hàm như vậy thuộc lớp $C^k$, và với chúng thứ tự của các đạo hàm riêng không quan trọng.
- Dọc theo một đoạn thẳng, $\varphi(t) = f(\mathbf{a} + t\mathbf{h})$ có $\varphi'' = \mathbf{h}^{\mathsf T} H_f \mathbf{h}$, và công thức Taylor của N1 cho $\varphi$ cho công thức Taylor cấp hai trong $\mathbb{R}^n$: $f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot \mathbf{h} + \tfrac12 \mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \mathbf{h} + o(\lVert \mathbf{h} \rVert^2)$ (@thm:taylor-second-order-rn).
- Với đa chỉ số, công thức Taylor cấp $k$ có dạng $f(\mathbf{a} + \mathbf{h}) = \sum_{|\alpha| \le k} \partial^\alpha f(\mathbf{a}) \, \mathbf{h}^\alpha / \alpha! + o(\lVert \mathbf{h} \rVert^k)$, là công thức một biến với $\alpha$ thay cho $k$ (@thm:taylor-higher-order-rn).
- Toán tử Laplace $\Delta f$ là vết của ma trận Hesse, và một hàm điều hòa có $\Delta f = 0$ (@def:laplacian, @def:harmonic). Công thức năm điểm xấp xỉ $\Delta u$ với sai số cấp $h^2$ (@prop:hder-five-point). Một hàm với $\Delta u > 0$ không có cực đại địa phương (@prop:hder-no-interior-max), và một hàm điều hòa trên một tập bị chặn đạt giá trị lớn nhất trên biên.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H_f(\mathbf{a})$ | ma trận Hesse của một hàm $f$ tại một điểm $\mathbf{a}$ | @sec:hder-hessian |
| $\partial^\alpha$ | đạo hàm riêng theo đa chỉ số $\alpha$ | @sec:hder-multi-index |
| $\Delta$ | toán tử Laplace của một hàm, vết của ma trận Hesse của nó | @sec:hder-laplacian |
