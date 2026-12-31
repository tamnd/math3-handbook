---
title: Các nguyên lý biến phân và bất đẳng thức Weyl
source: content/A17-matrix-analysis/02-weyl-inequalities/index.md
source_hash: "a840792d"
translator: agent
reviewed_by: ""
---

Bạn biết các trị riêng của hai ma trận Hermite $A$ và $B$. Bạn biết gì về các trị riêng của $A + B$? Các trị riêng của $A$ và của $B$ không xác định được chúng, vì các vectơ riêng của $A$ và $B$ có thể nằm ở nhiều vị trí. @fig:wmin-opening cho thấy ví dụ nhỏ nhất. Ma trận $A$ có các trị riêng $2$ và $0$, ma trận $B$ có các trị riêng $1$ và $0$, và $B$ quay. Hai trị riêng của $A + B$ dịch chuyển, nhưng trị riêng lớn hơn luôn nằm giữa $2$ và $3$.

::: figure fig:wmin-opening {fig=a17-wmin-opening width=0.95}
Các trị riêng của $A + B$ với $A = \operatorname{diag}(2, 0)$ và $B$ là phép chiếu lên đường thẳng có góc $\theta$, với $0 \le \theta \le \pi$. Đường cong trên là $\lambda_1(A + B)$, và nó luôn nằm trong dải từ $2$ tới $3$. Đường cong dưới là $\lambda_2(A + B)$, và nó luôn nằm trong dải từ $0$ tới $1$. Hai đường cong đối xứng qua độ cao $3/2$, vì tổng của chúng là vết $3$.
:::

Chương này trả lời một phần câu hỏi đó. Theo định lý Courant và Fischer, mỗi trị riêng là một giá trị lớn nhất của các giá trị nhỏ nhất của $x^*Ax$ trên các không gian con. Từ sự kiện này suy ra các bất đẳng thức của H. Weyl, Ky Fan và H. Wielandt. Cùng phương pháp ấy so sánh một ma trận với các ma trận nén của nó và với một thay đổi hạng một, và ở đó mỗi cặp dãy đan xen đều xuất hiện. Tiếp theo là các giá trị kỳ dị, và mục cuối chứng minh một định lý của H. Huang về hình lập phương.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết tổng của $k$ trị riêng lớn nhất của một ma trận Hermite, và mọi tổng các trị riêng của nó, thành một giá trị cực trị trên các không gian con;
- chứng minh các bất đẳng thức Weyl cùng trường hợp đẳng thức, và dùng chúng để chặn các trị riêng của một tổng;
- chứng minh rằng các trị riêng của một ma trận nén và của một thay đổi hạng một đan xen, và dựng một ma trận cho hai dãy đan xen cho trước;
- chuyển các bất đẳng thức này sang các ma trận tương đẳng và sang các giá trị kỳ dị;
- chứng minh định lý Huang về hình lập phương bằng tính đan xen.

## Kiến thức cần có

Từ A1 bạn cần các ma trận [[positive-semidefinite|nửa xác định dương]] (@def:positive-semidefinite), [[rayleigh-quotient|thương Rayleigh]] (@thm:rayleigh), [[singular-value|giá trị kỳ dị]] (@def:singular-value), và [[trace|vết]]. Bạn cũng cần định lý của nó về số chiều của tổng các không gian con (@thm:dimension-of-sum) và định lý hạng và số khuyết (@thm:rank-nullity-maps). Từ A2 bạn cần các ma trận Hermite và các trị riêng thực của chúng (@def:cip-self-adjoint, @thm:cip-self-adjoint-real), và các toán tử dương trên $\mathbb{C}$ (@def:spec-positive-operator). Bạn cũng cần định lý phổ (@thm:spec-complex), quá trình Gram-Schmidt trên $\mathbb{C}$ (@alg:cip-gram-schmidt) và luật quán tính cho các dạng Hermite (@thm:form-hermitian-inertia). Hai chủ đề cuối từ A2 là chuẩn toán tử (@def:man-operator-norm) và Mục 13.5 về trị riêng của các ma trận Hermite: định lý Courant và Fischer (@thm:man-courant-fischer), cận Weyl (@cor:man-weyl) và tính đan xen Cauchy (@cor:man-interlacing). Từ N3 bạn cần định lý Heine và Borel (@thm:cpt-heine-borel) và định lý giá trị cực trị trên một tập compact (@thm:mcont-extreme-value).

Chương này không dùng kết quả nào của Chương 1. Mục 2.1 tới 2.4 là phần lõi, và các chương sau dùng chúng nhiều nhất, cùng với Mục 2.5 và 2.7.
