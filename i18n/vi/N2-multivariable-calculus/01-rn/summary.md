---
title: Tóm tắt
source: content/N2-multivariable-calculus/01-rn/summary.md
source_hash: "d8cfe0ef"
translator: agent
reviewed_by: ""
---

- Một điểm của $\mathbb{R}^n$ là một bộ $(x_1, \dots, x_n)$ gồm các số thực. Ta cộng các điểm và nhân chúng với các số theo từng tọa độ, như với vectơ, và mỗi điểm là $x_1 \mathbf{e}_1 + \dots + x_n \mathbf{e}_n$.
- Chuẩn Euclid $\lVert \mathbf{x} \rVert = \sqrt{x_1^2 + \dots + x_n^2}$ là độ dài của một vectơ. Bất đẳng thức Cauchy-Schwarz $|\mathbf{x} \cdot \mathbf{y}| \le \lVert \mathbf{x} \rVert \lVert \mathbf{y} \rVert$ cho bất đẳng thức tam giác (@prop:rn-cauchy-schwarz-sums).
- Khoảng cách $d(\mathbf{x}, \mathbf{y}) = \lVert \mathbf{x} - \mathbf{y} \rVert$ dương với hai điểm khác nhau, đối xứng, và thỏa mãn bất đẳng thức tam giác (@prop:rn-distance-rules). Hiệu của mỗi tọa độ không vượt quá khoảng cách.
- Một chuẩn là một hàm có ba quy tắc của độ dài. Chuẩn max $\lVert \mathbf{x} \rVert_\infty$ và chuẩn 1 $\lVert \mathbf{x} \rVert_1$ là các chuẩn, và $\lVert \mathbf{x} \rVert_\infty \le \lVert \mathbf{x} \rVert \le \lVert \mathbf{x} \rVert_1 \le n \lVert \mathbf{x} \rVert_\infty$ (@prop:rn-norm-inequalities).
- Hai chuẩn bất kỳ trên $\mathbb{R}^n$ đều tương đương (@thm:norms-equivalent). Vậy giới hạn, tập mở và tính liên tục trong chương sau không phụ thuộc vào chuẩn. Trên các không gian hàm, điều này sai.
- Chuẩn toán tử $\lVert T \rVert$ là hệ số kéo dãn lớn nhất $\lVert T\mathbf{x} \rVert / \lVert \mathbf{x} \rVert$ của một ánh xạ tuyến tính. Nó không vượt quá chuẩn Frobenius và bằng giá trị kỳ dị lớn nhất. Nó thỏa mãn $\lVert ST \rVert \le \lVert S \rVert \lVert T \rVert$ (@prop:rn-operator-norm-rules).
- Mỗi ánh xạ tuyến tính $T$ của $\mathbb{R}^n$ thỏa mãn $\lVert T\mathbf{x} - T\mathbf{y} \rVert \le \lVert T \rVert \lVert \mathbf{x} - \mathbf{y} \rVert$, nên nó liên tục (@prop:linear-maps-continuous).
- Một siêu phẳng $\mathbf{a} \cdot \mathbf{x} = b$ với $\mathbf{a} \ne \mathbf{0}$ có số chiều $n - 1$ và vectơ pháp tuyến $\mathbf{a}$. Khoảng cách từ một điểm $\mathbf{q}$ tới nó là $|\mathbf{a} \cdot \mathbf{q} - b| / \lVert \mathbf{a} \rVert$ (@prop:rn-distance-hyperplane).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{R}^n$ | không gian các bộ $n$ số thực | @sec:rn-points |
| $\mathbf{e}_i$ | vectơ thứ $i$ của cơ sở chính tắc của $\mathbb{R}^n$ | @sec:rn-points |
| $\lVert \mathbf{x} \rVert$ | chuẩn Euclid của một vectơ, độ dài của nó | @sec:rn-norm |
| $d(\mathbf{x}, \mathbf{y})$ | khoảng cách Euclid giữa hai điểm của $\mathbb{R}^n$, chuẩn của hiệu của chúng | @sec:rn-norm |
| $\lVert \mathbf{x} \rVert_\infty$ | chuẩn max của một vectơ, giá trị tuyệt đối lớn nhất của một tọa độ | @sec:rn-other-norms |
| $\lVert \mathbf{x} \rVert_1$ | chuẩn 1 của một vectơ, tổng các giá trị tuyệt đối của các tọa độ | @sec:rn-other-norms |
| $\lVert T \rVert$ | chuẩn toán tử của một ánh xạ tuyến tính, hệ số kéo dãn lớn nhất của nó | @sec:rn-linear-maps |
