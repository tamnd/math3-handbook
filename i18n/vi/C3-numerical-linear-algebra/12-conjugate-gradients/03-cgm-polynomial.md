---
title: Chuẩn năng lượng và đa thức
source: content/C3-numerical-linear-algebra/12-conjugate-gradients/03-cgm-polynomial.md
source_hash: "db7d5e6a"
translator: agent
reviewed_by: ""
---

Tính tối ưu của CG là một mệnh đề về vectơ. Mục này biến nó thành một mệnh đề về đa thức, và mục sau giải mệnh đề đó.

## Đa thức phần dư

Một vectơ của $\mathcal{K}_k(A, b)$ có dạng $q(A) b$ với một đa thức $q$ bậc nhỏ hơn $k$. Với $b = A x^{*}$, sai số của nó là
$$ x^{*} - q(A) b = \bigl( I - A q(A) \bigr) x^{*} = p(A) e_0 , \qquad p(\lambda) = 1 - \lambda q(\lambda) . $$
Như ở Chương 11, gọi $\mathcal{P}_k^0$ là tập các đa thức thực $p$ bậc không quá $k$ với $p(0) = 1$. Mọi $p \in \mathcal{P}_k^0$ đều xuất hiện theo cách này, nên tính tối ưu @eq:cgm-pythagoras nói rằng $\lVert e_k \rVert_A = \min_{p \in \mathcal{P}_k^0} \lVert p(A) e_0 \rVert_A$. Đây là nửa đầu của @prop:itm-cg-polynomial, ở đó C1 viết $\mathcal{P}_k$ thay cho $\mathcal{P}_k^0$.

Viết $e_0 = \sum_i c_i u_i$ với các vectơ riêng trực chuẩn $u_i$ của $A$. Khi đó
$$ \lVert p(A) e_0 \rVert_A^{2} = \sum_{i = 1}^{n} \lambda_i c_i^{2} \, p(\lambda_i)^{2} . $$ {#eq:cgm-weighted}
Vậy CG giải một bài toán bình phương tối thiểu có trọng số cho các đa thức trên các trị riêng, với các trọng số $\lambda_i c_i^{2}$. Chặn @eq:itm-cg-minmax của C1 thay tổng có trọng số bằng $p(\lambda_i)^{2}$ lớn nhất:
$$ \frac{\lVert e_k \rVert_A}{\lVert e_0 \rVert_A} \le \min_{p \in \mathcal{P}_k^0} \max_{i} \lvert p(\lambda_i) \rvert . $$ {#eq:cgm-minmax}
Vế phải không phụ thuộc vào $b$. Với mỗi $k$ có một điểm xuất phát làm cho đẳng thức xảy ra, nên @eq:cgm-minmax là chặn tốt nhất chỉ dùng các trị riêng qua vị trí của chúng [@greenbaum1997].

## Các không điểm là các giá trị Ritz

Đa thức $p_k$ của bước $k$, với $e_k = p_k(A) e_0$, có một mô tả đơn giản. Theo @eq:cgm-galerkin, $r_k = p_k(A) b$ là một bội của $v_{k + 1}$. Chương 10 đã chỉ ra rằng $v_{k + 1}$ là một bội của $\pi_k(A) v_1$, trong đó $\pi_k$ là đa thức đặc trưng của ma trận Lanczos (@sec:arn-lanczos). Một đa thức bậc không quá $k$ được xác định bởi vectơ $p(A) b$ miễn là $k$ nhỏ hơn bậc của đa thức tối tiểu của $b$. Do đó $p_k$ là một bội của $\pi_k$, và $p_k(0) = 1$ cố định nó:
$$ p_k(\lambda) = \frac{\pi_k(\lambda)}{\pi_k(0)} = \prod_{j = 1}^{k} \Bigl( 1 - \frac{\lambda}{\theta_j^{(k)}} \Bigr) , $$ {#eq:cgm-ritz-poly}
trong đó $\theta_1^{(k)}, \dots, \theta_k^{(k)}$ là các giá trị Ritz của bước $k$, tức các trị riêng của $J_k$. CG đặt các không điểm của đa thức của nó tại các giá trị Ritz. Khi một giá trị Ritz gần một trị riêng, số hạng tương ứng của @eq:cgm-weighted gần như bị loại bỏ. @sec:cgm-superlinear dùng điều này.

## Sự kết thúc

Nếu $A$ có $d$ trị riêng phân biệt, đa thức có không điểm tại tất cả chúng nằm trong $\mathcal{P}_d^0$, và @eq:cgm-minmax cho $e_d = 0$. Đây là @cor:itm-cg-distinct. Điều tương tự đúng khi $e_0$ chỉ có thành phần dọc theo $d$ trị riêng. Với một ma trận $2 \times 2$, CG kết thúc sau hai bước, như @fig:cgm-conjugate cho thấy.

Trong thực tế $n$ lớn và $d$ gần $n$, nên sự kết thúc ít quan trọng hơn tốc độ trước khi kết thúc. Giá trị nhỏ nhất trên tập rời rạc $\{\lambda_i\}$ khó tính nếu không biết các trị riêng. Nếu ta chỉ biết rằng chúng nằm trong một khoảng $[a, b]$ với $a > 0$, ta có thể chặn giá trị nhỏ nhất trên tập đó bằng giá trị nhỏ nhất trên cả khoảng. Đó là bài toán của mục sau.

::: check chk:cgm-polynomial
1. Vì sao $p(0) = 1$ đúng với mọi đa thức phần dư?
2. Những trị riêng nào ít quan trọng trong @eq:cgm-weighted khi $e_0$ trơn, với $c_i$ nhỏ ứng với các $\lambda_i$ lớn?
3. Tìm $p_1$ cho CG trên ví dụ $2 \times 2$ của @exr:cgm-hand từ $\theta_1^{(1)} = \delta_1$.
:::
