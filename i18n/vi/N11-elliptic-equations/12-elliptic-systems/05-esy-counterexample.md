---
title: "Phản ví dụ của De Giorgi"
source: content/N11-elliptic-equations/12-elliptic-systems/05-esy-counterexample.md
source_hash: "16de8d06"
translator: agent
reviewed_by: ""
---

## Một nghiệm không bị chặn

Trong Chương 9, các hệ số chỉ đo được và bị chặn, vậy mà các nghiệm liên tục. Chứng minh của chính De Giorgi có từ năm 1957. Mười một năm sau, ông chỉ ra rằng điều này sai với hệ khi số chiều $n \ge 3$.

Ý tưởng là ghép các thành phần với nhau càng chặt càng tốt. Với một trường $u \colon B_1 \to \mathbb{R}^n$, ta cộng vào năng lượng $|\nabla u|^2$ bình phương của *một* số, là tổng các phần tử của $\nabla u$ với các trọng số phụ thuộc vào hướng của $x$.

::: theorem thm:esy-de-giorgi (Phản ví dụ của De Giorgi)
Cho $n = N \ge 3$, và với $x \ne 0$ đặt $\omega = \frac{x}{|x|}$ và
$$ B(x) = (n - 2) I + n \, \omega \otimes \omega , \qquad A(x) \xi = \xi + (B(x) : \xi) \, B(x) , \qquad A_{ij}^{\alpha\beta} = \delta_{ij} \delta_{\alpha\beta} + B_{i\alpha} B_{j\beta} . $$ {#eq:esy-dg-system}
Khi đó $A$ đối xứng, trơn ở ngoài điểm $0$ và bị chặn, và nó thỏa mãn điều kiện Legendre với
$$ |\xi|^2 \le A(x) \xi : \xi \le \big( 1 + n^2 (n - 1) \big) |\xi|^2 . $$ {#eq:esy-dg-bounds}
Đặt
$$ u(x) = \frac{x}{|x|^\gamma} , \qquad \gamma = \frac n2 \Big( 1 - \frac{1}{\sqrt{(2n - 2)^2 + 1}} \Big) . $$ {#eq:esy-dg-exponent}
Khi đó $1 < \gamma < \frac n2$, và $u \in H^1(B_1; \mathbb{R}^n)$ là một nghiệm yếu của $\operatorname{div}(A \nabla u) = 0$ trong $B_1$. Nghiệm này không bị chặn.
:::

*Kế hoạch.* Ở ngoài điểm $0$, mọi thứ đều trơn. Divergence của thông lượng là một bội của $|x|^{-\gamma-1} \omega$, và hệ số nhân là một đa thức bậc hai theo $\gamma$. Số trong @eq:esy-dg-exponent là nghiệm của đa thức này. Điểm $0$ nhỏ đến mức chỉ cần năng lượng hữu hạn là ta có thể bỏ qua nó.

::: proof
*Các hệ số.* Ta có $A \xi : \eta = \xi : \eta + (B : \xi)(B : \eta)$. Biểu thức này đối xứng theo $\xi$ và $\eta$, và $|\xi|^2 \le A\xi : \xi \le (1 + |B|^2) |\xi|^2$. Vì $I : I = n$ và $I : (\omega \otimes \omega) = |\omega \otimes \omega|^2 = 1$,
$$ |B|^2 = (n-2)^2 n + 2 (n - 2) n + n^2 = n^3 - n^2 = n^2 (n - 1) . $$
*Thông lượng.* Đặt $r = |x| > 0$. Từ $\partial_i r = \omega_i$ ta được
$$ \nabla u = r^{-\gamma} \big( I - \gamma \, \omega \otimes \omega \big) , \qquad B : \nabla u = r^{-\gamma} \big( (n - 2)(n - \gamma) + n (1 - \gamma) \big) = (n - 1)(n - 2\gamma) \, r^{-\gamma} . $$ {#eq:esy-dg-gradient}
Đặt $c = (n - 1)(n - 2\gamma)$. Khi đó
$$ A \nabla u = r^{-\gamma} \big( a I + b \, \omega \otimes \omega \big) , \qquad a = 1 + (n - 2) c , \quad b = nc - \gamma . $$
*Divergence.* Ta có $\sum_i \partial_i (r^{-\gamma} \delta_{i\alpha}) = -\gamma r^{-\gamma - 1} \omega_\alpha$ và $\operatorname{div} \omega = \frac{n-1}{r}$. Đạo hàm theo hướng $\omega$ của $\omega_\alpha$ bằng $0$, còn của $r$ bằng $1$. Vậy
$$ \operatorname{div} \big( r^{-\gamma} ( a I + b \, \omega \otimes \omega ) \big) = r^{-\gamma - 1} \big( -\gamma a + (n - 1 - \gamma) b \big) \, \omega . $$ {#eq:esy-dg-divergence}
Thay $a$ và $b$ vào. Các số hạng không có $c$ là $-\gamma - \gamma (n - 1 - \gamma) = -\gamma (n - \gamma)$. Hệ số của $c$ là $n (n - 1 - \gamma) - \gamma (n - 2) = (n - 1)(n - 2\gamma)$, lại chính là $c$. Vậy biểu thức trong ngoặc bằng
$$ c^2 - \gamma (n - \gamma) = (n - 1)^2 (n - 2\gamma)^2 - \gamma (n - \gamma) . $$ {#eq:esy-dg-polynomial}
*Số mũ.* Đặt $s = \gamma (n - \gamma)$. Khi đó $(n - 2\gamma)^2 = n^2 - 4s$, và @eq:esy-dg-polynomial bằng $0$ khi và chỉ khi
$$ \gamma (n - \gamma) \, \big( (2n - 2)^2 + 1 \big) = n^2 (n - 1)^2 . $$ {#eq:esy-dg-identity}
Nghiệm nhỏ hơn của phương trình này là số trong @eq:esy-dg-exponent. Nó nhỏ hơn $\frac n2$. Nó lớn hơn $1$ nếu $s$ lớn hơn $1 \cdot (n - 1)$, vì $\gamma \mapsto \gamma (n - \gamma)$ tăng trên $[0, \frac n2]$. Điều này có nghĩa là $n^2 (n - 1) > (2n - 2)^2 + 1$, hay $(n - 1)(n - 2)^2 > 1$, và điều đó đúng với $n \ge 3$.

*Điểm $0$.* Theo @eq:esy-dg-gradient, $|\nabla u|^2 = r^{-2\gamma} \big( n - 1 + (1 - \gamma)^2 \big)$, và $2\gamma < n$. Vậy $\nabla u$ bình phương khả tích, và $u \in H^1(B_1; \mathbb{R}^n)$ như trong chứng minh của @prop:esb-powers: tích phân trên $\partial B_\varepsilon$ không vượt quá $C \varepsilon^{n - \gamma}$. Nếu $\varphi \in C_c^\infty(B_1; \mathbb{R}^n)$ bằng $0$ ở gần điểm $0$, ta lấy tích phân từng phần và được $\int A \nabla u : \nabla \varphi \, dx = 0$. Các hàm $\varphi$ như vậy trù mật trong $H_0^1(B_1; \mathbb{R}^n)$ (@exr:esb-point-capacity), và tích phân liên tục theo $\varphi$.

Cuối cùng, $|u(x)| = |x|^{1 - \gamma} \to \infty$ khi $x \to 0$.
:::

::: example ex:esy-dg-numbers (Số mũ khi số chiều nhỏ)
Bảng sau cho $\gamma$, khoảng dư $n - 2\gamma$ còn lại trong năng lượng, và giá trị lớn nhất $a_1$ của dạng trên các ma trận đơn vị.

| $n$ | $\gamma$ | $n - 2\gamma$ | $a_1$ |
| --- | --- | --- | --- |
| $3$ | $1.1362$ | $0.7276$ | $19$ |
| $4$ | $1.6712$ | $0.6576$ | $49$ |
| $5$ | $2.1899$ | $0.6202$ | $101$ |

Với $n = 3$, độ dài $|u| = |x|^{-0.1362}$ tăng chậm (@fig:esy-de-giorgi). Nó bằng $2.56$ khi $|x| = 10^{-3}$ và bằng $6.56$ khi $|x| = 10^{-6}$. Với $n$ lớn, nó tăng nhanh tới mức mà năng lượng hữu hạn cho phép, sai khác một lũy thừa $r^{1/4}$: số $n - 2\gamma = n / \sqrt{(2n-2)^2 + 1}$ tiến tới $\frac12$ (@fig:esy-exponent).
:::

::: figure fig:esy-de-giorgi {fig=n11-esy-de-giorgi width=0.95}
Nghiệm của De Giorgi $u = x \, |x|^{-\gamma}$ với $n = 3$. (a) Trường trên một mặt phẳng qua $0$. Các mũi tên hướng ra xa $0$ và dài hơn ở gần điểm đó. (b) Độ dài $|u| = r^{1 - \gamma}$ theo $r = |x|$, với $\gamma = 1.1362$. Đường nét đứt là $|x|$, ứng với một trường trơn có cùng các giá trị khi $r = 1$.
:::

::: figure fig:esy-exponent {fig=n11-esy-exponent width=0.75}
Số mũ $\gamma$ của @eq:esy-dg-exponent với $n = 2, \dots, 8$. Đường trên là $\frac n2$, giới hạn để năng lượng hữu hạn. Đường dưới là $1$, giới hạn để nghiệm bị chặn.
:::

## Ví dụ nói lên điều gì

Trên mặt cầu $\partial B_1$ ta có $u(x) = x$. Dạng của $A$ đối xứng và dương, và chứng minh của @prop:ewk-minimum vẫn dùng được cho những hệ như vậy. Vậy $u$ là hàm cực tiểu duy nhất của
$$ \int_{B_1} \Big( |\nabla v|^2 + (B(x) : \nabla v)^2 \Big) dx \qquad \text{trên mọi } v \in H^1(B_1; \mathbb{R}^n) \text{ với } v - x \in H_0^1(B_1; \mathbb{R}^n) . $$ {#eq:esy-dg-energy}
Hàm dưới dấu tích phân là một dạng toàn phương lồi của $\nabla v$, và các giá trị biên trơn đến mức tối đa. Vậy mà hàm cực tiểu tiến ra vô cực tại một điểm.

::: remark rem:esy-where (Các chứng minh của Chương 9 hỏng ở đâu)
Cả hai chứng minh đều dùng các hàm thử như $\zeta^2 (u - k)_+$ trong phương trình. Với một hệ, ta có thể lấy hàm thử $\varphi = \zeta^2 (u^1 - k)_+ e_1$, chỉ có thành phần thứ nhất. Khi đó $A \nabla u : \nabla \varphi$ bằng
$$ \sum_i (A \nabla u)_i^1 \, \partial_i \varphi^1 = \sum_i \Big( \sum_j A_{ij}^{11} \, \partial_j u^1 + \sum_{\beta \ge 2} \sum_j A_{ij}^{1\beta} \, \partial_j u^\beta \Big) \, \partial_i \varphi^1 . $$
Tổng thứ nhất là điều ta đã có với một phương trình. Tổng thứ hai chứa gradient của các thành phần khác trên tập $\{ u^1 > k \}$, và không có gì nói rằng các gradient đó nhỏ ở đấy. Hàm thử $\zeta^2 (u - m)$ dùng mọi thành phần cùng một lúc. Nó cho bất đẳng thức Caccioppoli trên các hình cầu, nhưng không cho bất đẳng thức đó trên các tập mức.
:::

::: remark rem:esy-close (Hệ số gần với hằng số)
Sự ghép yếu không gây hại. Cho $a > 0$, $0 < \gamma_0 < 1$, và giả sử $|A(x) \xi - a \xi| \le \varepsilon a |\xi|$ với mọi $\xi$ và hầu khắp $x$. Nếu $\varepsilon$ đủ nhỏ, với ngưỡng chỉ phụ thuộc vào $n$, $N$ và $\gamma_0$, thì mọi nghiệm yếu của $\operatorname{div}(A \nabla u) = 0$ liên tục Hölder với số mũ $\gamma_0$ trên các tập compact. Để chứng minh, ta so sánh $u$ với các nghiệm $v$ của $\operatorname{div}(a \nabla v) = 0$, như trong Bước 1 của chứng minh của @thm:esy-linear, với $\varepsilon^2$ thay cho $R_0^{2\gamma}$ và $b = n - 2 + 2\gamma_0$. Sau đó dùng bất đẳng thức Poincaré và @thm:esc-campanato. Vậy trong mọi ví dụ kiểu De Giorgi, tỉ số $\frac{a_1}{a_0}$ cách $1$ một khoảng dương.
:::

Với $n = 2$, công thức cho $\gamma < 1$, và nghiệm liên tục Hölder. Đây không phải là ngẫu nhiên, như ta sẽ thấy trong @sec:esy-plane.

::: check chk:esy-counterexample
1. Kiểm tra @eq:esy-dg-identity với $n = 3$ và $\gamma = 1.1362$.
2. Nghiệm lớn hơn của @eq:esy-dg-identity là $n - \gamma$. Vì sao $x \, |x|^{-(n - \gamma)}$ không mâu thuẫn với tính duy nhất của hàm cực tiểu?
3. Ánh xạ $A$ trong @eq:esy-dg-system có liên tục tại $0$ không?
4. Với những số mũ $p$ nào thì $\nabla u \in L^p(B_1)$, nếu $n = 3$? So sánh với @thm:ecz-meyers.
:::
