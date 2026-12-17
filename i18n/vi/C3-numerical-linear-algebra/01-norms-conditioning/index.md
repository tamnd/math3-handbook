---
title: Chuẩn và tính điều kiện
source: content/C3-numerical-linear-algebra/01-norms-conditioning/index.md
source_hash: "61908e68"
translator: agent
reviewed_by: ""
---

Lấy ma trận có các hàng $(1, 1)$ và $(1, 1 + 10^{-10})$. Hai hàng của nó gần như song song, nên hai phương trình của $Ax = b$ mô tả hai đường thẳng cắt nhau dưới một góc nhỏ. Với $b = (2, 2 + 10^{-10})$, nghiệm là $x = (1, 1)$. Thay đổi phần tử thứ hai của $b$ một lượng $10^{-10}$, thành $2 + 2 \cdot 10^{-10}$, và nghiệm trở thành $(0, 2)$. Một thay đổi ở chữ số thứ mười một của dữ liệu đã làm thay đổi chữ số đầu tiên của đáp số. @fig:cond-opening cho thấy cùng hiệu ứng với một góc lớn hơn, để mắt có thể nhìn thấy.

::: figure fig:cond-opening {fig=c3-cond-opening width=0.8}
Các đường thẳng $x_1 + x_2 = 2$ và $x_1 + 1.2 x_2 = 2.2$ cắt nhau tại $(1, 1)$. Khi vế phải của đường thứ hai đổi từ $2.2$ thành $2.4$ (nét đứt), giao điểm dời tới $(0, 2)$. Ở đây $\delta = 0.2$ và $\kappa_\infty(A) = (2 + \delta)^2/\delta = 24.2$. Với $\delta = 10^{-10}$, không thể phân biệt hai đường thẳng trong hình, và $\kappa_\infty(A) \approx 4 \cdot 10^{10}$.
:::

Ở đây không có thuật toán nào đáng trách. Chính bài toán phóng đại các thay đổi của dữ liệu, và số điều kiện $\kappa(A) = \lVert A \rVert \, \lVert A^{-1} \rVert$ đo mức phóng đại đó. Chương này làm cho phép đo ấy chính xác. Nó cần các chuẩn của vectơ và của ma trận với nhiều dạng hơn những gì A1 và A2 đã dùng, nên nó bắt đầu với chúng. Sau đó nó tìm số điều kiện của các bài toán cơ bản của đại số tuyến tính. Nó chứng minh rằng $1/\kappa(A)$ là khoảng cách tương đối từ $A$ tới ma trận suy biến gần nhất. Tiếp theo nó đo các thay đổi theo từng phần tử, điều dẫn tới số điều kiện Skeel và phép co giãn các hàng. Mục cuối vẽ số điều kiện của hai họ ma trận nổi tiếng.

Các chương trình nằm trong `examples/C3/mat/` và `examples/C3/norms/`, và mỗi hình được vẽ bởi một chương trình trong `figs/C3/`, chương trình này kiểm tra các số liệu của hình.

## Mục tiêu

Sau chương này, bạn có thể:

- tính các chuẩn $p$ của một vectơ, chứng minh bất đẳng thức Hölder, và tìm đối ngẫu của một chuẩn;
- nói khi nào một chuẩn là tuyệt đối hoặc đơn điệu, và chứng minh rằng hai tính chất này là một;
- tính các chuẩn 1, 2, $\infty$ và Frobenius của một ma trận, và chặn một chuẩn bằng các chuẩn khác;
- định nghĩa các chuẩn bất biến unita, và tính các chuẩn Schatten và Ky Fan từ các giá trị kỳ dị;
- tìm số điều kiện của $x \mapsto Ax$, của $b \mapsto A^{-1} b$ và của $A \mapsto A^{-1}$;
- chứng minh định lý nhiễu cho $Ax = b$ với các thay đổi của $A$ và $b$, và chỉ ra rằng nó là sắc;
- chứng minh rằng $1/\kappa(A)$ là khoảng cách tương đối từ $A$ tới các ma trận suy biến;
- tính số điều kiện Skeel, và dùng phép co giãn các hàng để làm $\kappa_\infty$ nhỏ;
- giải thích vì sao các ma trận Hilbert và Vandermonde có điều kiện xấu, và chúng trở nên như vậy nhanh đến mức nào.

## Kiến thức cần có

Từ N2 bạn cần [[norm|chuẩn]] trên $\mathbb{R}^n$ (@def:rn-norm), [[max-norm|chuẩn max]] và [[one-norm|chuẩn 1]] (@def:max-norm), [[equivalent-norms|các chuẩn tương đương]] (@def:equivalent-norms) và [[operator-norm|chuẩn toán tử]] (@def:operator-norm). Từ A1 bạn cần [[singular-value|các giá trị kỳ dị]] (@def:singular-value), phân tích giá trị kỳ dị (@thm:svd) và ảnh của mặt cầu đơn vị (@prop:ellipse). Bạn cũng cần [[spectral-norm|chuẩn phổ]] và [[frobenius-norm|chuẩn Frobenius]] (@thm:norm-sigma), [[condition-number|số điều kiện]] (@def:condition-number) và định lý Eckart và Young (@thm:eckart-young). Từ A2 bạn cần các chuẩn toán tử và công thức của chúng (@def:man-operator-norm, @prop:man-norm-formulas), [[spectral-radius|bán kính phổ]] (@prop:man-rho-norm), bổ đề về các ma trận gần một ma trận khả nghịch (@lem:man-near-invertible) và định lý nhiễu (@thm:man-perturbation). Từ C1 bạn cần [[relative-condition-number|số điều kiện tương đối]] (@def:flp-condition-number), [[unit-roundoff|đơn vị làm tròn]] $u$, [[hilbert-matrix|ma trận Hilbert]] (@def:bap-hilbert), [[vandermonde-matrix|ma trận Vandermonde]] và [[chebyshev-points|các điểm Chebyshev]].
