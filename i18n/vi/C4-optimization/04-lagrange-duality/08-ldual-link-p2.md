---
title: "Liên kết: entropy cực đại và hợp lý cực đại"
source: content/C4-optimization/04-lagrange-duality/08-ldual-link-p2.md
source_hash: "60d9d72b"
translator: agent
reviewed_by: ""
---

Các bài toán đối ngẫu của @sec:ldual-applications là những bài toán quen thuộc của thống kê dưới một dạng khác. Mục này đọc chúng bằng các ước lượng của P2. Các chương sau không phụ thuộc vào mục này.

## Hai cách nhìn họ mũ {#sec:ldual-link-mle link=P2}

Trên một tập hữu hạn các kết cục với thống kê $T(k) = f_k$, các phân phối $p_\theta$ của @prop:ldual-max-entropy tạo thành một [[exponential-family|họ mũ]] ở dạng tự nhiên (@def:pest-exponential-family), với $h = 1$, tham số tự nhiên $\theta$ và lôgarit hằng số chuẩn hóa $A(\theta) = \log Z(\theta)$. Lấy một mẫu các kết cục $k_1, \dots, k_n$, và cho $m = \frac1n \sum_i f_{k_i}$ là trung bình mẫu của $T$. Log hợp lý của $\theta$ là
$$ \ell_n(\theta) = \sum_i \big( \langle \theta, f_{k_i} \rangle - \log Z(\theta) \big) = -n \big( \log Z(\theta) - \langle \theta, m \rangle \big) = -n \, \phi(\theta) . $$
Vậy ước lượng hợp lý cực đại trong họ là điểm cực tiểu của hàm đối ngẫu $\phi$ của bài toán entropy cực đại. Điều kiện của nó, dạng $d$ tham số của @prop:mle-expfam, nói rằng trung bình của $T$ dưới $\hat\theta$ bằng trung bình mẫu. Đó chính là điều kiện $\nabla \phi(\theta^*) = 0$ trong chứng minh của @prop:ldual-max-entropy. Hai bài toán là một cặp đối ngẫu. Entropy cực đại chọn một phân phối dưới các ràng buộc về trung bình. Hợp lý cực đại chọn một tham số trong một họ, không có ràng buộc nào. Các giá trị tối ưu của chúng bằng nhau: entropy lớn nhất là $H(p_{\hat\theta}) = \phi(\hat\theta) = -\ell_n(\hat\theta) / n$.

Khe đối ngẫu có một tên trong P2. Với một phân phối $p$ có các trung bình $m$,
$$ \log Z(\theta) - \langle \theta, m \rangle - H(p) = \sum_k p_k \log \frac{p_k}{p_\theta(k)} = D(p \,\|\, p_\theta) , $$
là [[kullback-leibler-divergence|độ phân kỳ Kullback-Leibler]]. Cận @eq:ldual-entropy-bound là bất đẳng thức Gibbs @thm:mle-gibbs, và khe bằng không khi và chỉ khi $p = p_\theta$. Chứng minh tính vững của MLE trong P2 dùng cùng bất đẳng thức này cho phân phối thật và mô hình.

Đối ngẫu Fenchel của @sec:ldual-fenchel xử lý các ước lượng có phạt của P2 theo cùng cách. Ước lượng ridge của @def:ols-ridge cực tiểu hóa $\frac12 \lVert Ax - b \rVert^2 + \frac\tau2 \lVert x \rVert^2$, theo ký hiệu của chương này. Bài toán đối ngẫu Fenchel của nó là cực đại hóa $\langle b, y \rangle - \frac12 \lVert y \rVert^2 - \frac{1}{2\tau} \lVert A^{\mathsf T} y \rVert^2$, có nghiệm $y^* = \tau (A A^{\mathsf T} + \tau I)^{-1} b$, và @eq:ldual-fenchel-kkt cho
$$ x^* = \tfrac1\tau A^{\mathsf T} y^* = A^{\mathsf T} (A A^{\mathsf T} + \tau I)^{-1} b . $$
Đây là cùng ước lượng $(A^{\mathsf T} A + \tau I)^{-1} A^{\mathsf T} b$, viết bằng một ma trận cỡ $m \times m$ thay cho một ma trận cỡ $n \times n$. Đó là dạng rẻ hơn khi số quan sát ít hơn số tham số, và nó chỉ dùng dữ liệu qua các tích trong, như SVM với hạt nhân. Bài toán đối ngẫu lasso @eq:ldual-lasso-dual đóng cùng vai trò cho hàm phạt chuẩn 1.
