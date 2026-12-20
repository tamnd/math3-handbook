---
title: "Liên hệ: đa thức Chebyshev và gradient liên hợp"
source: content/C4-optimization/07-acceleration/06-nest-link-c1.md
source_hash: "dc2b40e6"
translator: agent
reviewed_by: ""
---

Trên một hàm bậc hai, mọi phương pháp của chương này áp dụng một đa thức của ma trận lên sai số ban đầu. C1 và C3 tìm đa thức tốt nhất như vậy, và điều này cho một cách nhìn thứ hai về tăng tốc. Các chương sau không phụ thuộc vào mục này.

## Các phương pháp như những đa thức {#sec:nest-link-cg link=C1,C3}

Cho $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$, trong đó $A$ đối xứng với các trị riêng nằm trong $[\mu, L]$ và $0 < \mu < L$. Khi đó $\nabla f(x) = A(x - x^*)$. Lấy một phương pháp theo mô hình @def:nest-first-order-model và đặt $e_0 = x_0 - x^*$. Bằng quy nạp theo $k$, các gradient $\nabla f(y_j)$ với $j < k$ nằm trong [[krylov-subspace|không gian con Krylov]] sinh bởi $A e_0, \dots, A^k e_0$, nên @eq:nest-krylov cho
$$ x_k - x^* = p_k(A) \, e_0 , \qquad \deg p_k \le k , \quad p_k(0) = 1 . $$ {#eq:nest-poly}
Đây là bước đầu tiên của chứng minh @thm:itm-cg-chebyshev. Phương pháp hạ gradient với bước $1/L$ có $p_k(\lambda) = (1 - \lambda/L)^k$. Quả cầu nặng có $p_{k+1} = (1 + \beta - \alpha\lambda) p_k - \beta p_{k-1}$ với $p_0 = p_{-1} = 1$, tức là khối $2 \times 2$ @eq:nest-block. Vì $A$ có một cơ sở trực chuẩn gồm các vectơ riêng và $f(x) - f^* = \frac12 (x - x^*)^{\mathsf T} A (x - x^*)$,
$$ f(x_k) - f^* \le \max_{\mu \le \lambda \le L} p_k(\lambda)^2 \, \bigl( f(x_0) - f^* \bigr) . $$ {#eq:nest-poly-bound}
Vậy câu hỏi là: một đa thức với $p(0) = 1$ có thể nhỏ đến đâu trên $[\mu, L]$?

### Câu trả lời của Chebyshev

[[chebyshev-polynomial|Đa thức Chebyshev]] $T_k$ của N3 (@def:bap-chebyshev-t trong C1) có $\lvert T_k \rvert \le 1$ trên $[-1, 1]$ và tăng nhanh ở bên ngoài. Ánh xạ $y(\lambda) = (L + \mu - 2\lambda)/(L - \mu)$ đưa $[\mu, L]$ lên $[-1, 1]$ và đưa $0$ tới $\sigma = (\kappa + 1)/(\kappa - 1) > 1$. Đa thức
$$ c_k(\lambda) = \frac{T_k(y(\lambda))}{T_k(\sigma)} $$ {#eq:nest-chebyshev}
có bậc $k$, giá trị $1$ tại $0$, và $\lvert c_k \rvert \le 1/T_k(\sigma)$ trên $[\mu, L]$. Theo tính chất cực tiểu (@thm:bap-chebyshev-minimal, ở dạng @eq:cit-chebyshev-p của C3), không đa thức nào khác có bậc không quá $k$ với $p(0) = 1$ có giá trị lớn nhất nhỏ hơn trên đó. Chứng minh của @thm:itm-cg-chebyshev tính được $\sigma + \sqrt{\sigma^2 - 1} = (\sqrt\kappa + 1)/(\sqrt\kappa - 1)$, nên
$$ \frac{1}{T_k(\sigma)} \le 2 \Bigl( \frac{\sqrt\kappa - 1}{\sqrt\kappa + 1} \Bigr)^k . $$ {#eq:nest-chebyshev-bound}
Đây là hệ số của quả cầu nặng trong @thm:nest-heavy-ball-quadratic. Bình phương của nó là hệ số của cận dưới @thm:nest-lower-strong, mà hàm xấu nhất là một hàm bậc hai. Vậy trên các hàm bậc hai, hệ số đó không thể cải thiện được. @fig:nest-chebyshev vẽ $c_8$ với $\kappa = 100$ bên cạnh tám bước gradient.

::: figure fig:nest-chebyshev {fig=c4-nest-chebyshev width=0.8}
Đa thức $c_8$ của @eq:nest-chebyshev với $[\mu, L] = [1, 100]$, và đa thức $(1 - \lambda/100)^8$ của tám bước gradient với bước $1/L$. Trên dải tô bóng phía trên $[1, 100]$, $c_8$ đạt $\pm 0.386$ tại chín điểm. Đa thức gradient bằng $0.923$ tại $\lambda = 1$ (dấu chấm).
:::

Bảng cho giá trị lớn nhất của $\lvert p_8 \rvert$ trên $[1, 100]$. Cận @eq:nest-chebyshev-bound là $2 (9/11)^8 = 0.402$.

| phương pháp | $\max_{[1, 100]} \lvert p_8 \rvert$ |
| --- | --- |
| phương pháp hạ gradient với bước $1/L$ | $0.923$ |
| động lượng hằng, @alg:nest-agd-strong | $0.775$ |
| quả cầu nặng của @thm:nest-heavy-ball-quadratic | $3.12$ |
| đa thức Chebyshev $c_8$ | $0.386$ |

Quả cầu nặng có hệ số đúng là $9/11$ nhưng khởi đầu tệ. Tại $\lambda = L$, khối của nó có trị riêng kép $-9/11$, và hệ thức truy hồi cho $p_k(L) = (1 + 20k/11)(-9/11)^k$, bằng $3.12$ tại $k = 8$. Thừa số $k$ đến từ một khối Jordan, nên bán kính phổ (@thm:man-gelfand) chỉ cho tốc độ ở giới hạn.

### Phép lặp Chebyshev và động lượng

Các đa thức $c_k$ thỏa hệ thức truy hồi ba số hạng của $T_k$, và C3 biến nó thành [[chebyshev-semi-iteration|phép lặp Chebyshev]] (@def:cit-chebyshev-iteration). Với $\gamma = 2/(\mu + L)$ và $r_k = -\nabla f(x_k)$, bước của nó là
$$ x_{k+1} = x_k - \omega_{k+1} \gamma \, \nabla f(x_k) + (\omega_{k+1} - 1)(x_k - x_{k-1}) , $$ {#eq:nest-chebyshev-step}
một bước quả cầu nặng @eq:nest-heavy-ball với $\alpha_k = \omega_{k+1} \gamma$ và $\beta_k = \omega_{k+1} - 1$ thay đổi theo $k$. Các trọng số $\omega_{k+1} = 1/\bigl( 1 - \omega_k/(4\sigma^2) \bigr)$ bắt đầu từ $\omega_1 = 1$ và $\omega_2 = 1/\bigl( 1 - 1/(2\sigma^2) \bigr)$, và từ $\omega_2$ trở đi chúng giảm tới điểm bất động $\omega_\infty = 2(\kappa + 1)/(\sqrt\kappa + 1)^2$ của ánh xạ này. Ở giới hạn
$$ \beta_\infty = \omega_\infty - 1 = \Bigl( \frac{\sqrt\kappa - 1}{\sqrt\kappa + 1} \Bigr)^2 , \qquad \alpha_\infty = \omega_\infty \gamma = \frac{4}{(\sqrt L + \sqrt\mu)^2} , $$
chính là các tham số của @thm:nest-heavy-ball-quadratic. Vậy quả cầu nặng của Polyak là phép lặp Chebyshev với các hệ số bị cố định ở giá trị giới hạn của chúng. Việc cố định làm mất khởi đầu tốt nhất, như bảng cho thấy.

Cả hai phương pháp đều cần $\mu$ và $L$, và cách nhìn đa thức chỉ đúng cho các hàm bậc hai. Phương pháp Nesterov giữ tốc độ của nó cho mọi hàm $L$-trơn, $\mu$-lồi mạnh. Cái giá là một hằng số trong số mũ: hệ số được bảo đảm cho khoảng cách giá trị của nó là $1 - 1/\sqrt\kappa$, so với khoảng $1 - 4/\sqrt\kappa$ cho $c_k$ trong @eq:nest-poly-bound.

### Gradient liên hợp

[[conjugate-gradient|Phương pháp gradient liên hợp]] của A2 chọn đa thức tốt nhất cho chính ma trận đang xét, chứ không phải cho khoảng. Theo @thm:nla-cg-optimal, điểm $x_k$ của nó cực tiểu hóa $\lVert x - x^* \rVert_A$ trên không gian Krylov. Vậy nó làm tốt ít nhất bằng $c_k$, và điều này cho @eq:itm-cg-bound.

- Gradient liên hợp đạt tốc độ Chebyshev mà không cần biết $\mu$ và $L$.
- Nó nhanh hơn khi các trị riêng tụ thành cụm. Với $m$ trị riêng phân biệt, đa thức có các nghiệm này cho $e_m = 0$. Trên @eq:gdes-valley phương pháp kết thúc sau $2$ bước từ mọi điểm xuất phát, so với $84$ bước của động lượng hằng từ $(1, 1)$ (`TestCounts` kiểm tra con số $84$).
- Nó chỉ dùng được cho các hàm bậc hai, vì chứng minh dùng việc mọi gradient đều là ảnh qua cùng một ma trận. Các biến thể phi tuyến mất tính tối ưu [@nocedal2006, Chapter 5].

::: check chk:nest-link-cg
Cho $\mu = 1$ và $L = 4$. Viết $c_2$ của @eq:nest-chebyshev và tìm giá trị lớn nhất của nó trên $[1, 4]$. So sánh nó với cận @eq:nest-chebyshev-bound và với hai bước gradient có bước $2/(\mu + L)$. Sau đó tìm hai bước $h_0$ và $h_1$ sao cho hai bước gradient với chúng có đa thức $c_2$.
:::
