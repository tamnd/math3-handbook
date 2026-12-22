---
title: "Liên thông"
source: content/G8-riemannian-geometry/02-levi-civita-connection/02-lcc-connections.md
source_hash: "3aa2ec89"
translator: agent
reviewed_by: ""
---

Hai quy tắc của Mục 2.1 có nghĩa với các lát cắt của một phân thớ vectơ bất kỳ.

Cho $\pi \colon E \to M$ là một phân thớ vectơ hạng $r$ (@def:vbd-vector-bundle), và gọi $\Gamma(E)$ là không gian các lát cắt trơn của nó. Ta cũng cho phép các phân thớ vectơ phức. Các thớ của chúng là những không gian vectơ phức có số chiều $r$, và các tầm thường hóa địa phương của chúng tuyến tính phức trên các thớ.

::: definition def:lcc-connection (Liên thông)
Một **liên thông trên phân thớ vectơ** $E \to M$ là một ánh xạ $\nabla \colon \mathfrak{X}(M) \times \Gamma(E) \to \Gamma(E)$, viết là $(X, s) \mapsto \nabla_X s$, cộng tính theo $X$ và theo $s$, và thỏa mãn với mỗi hàm trơn $f$
$$ \nabla_{fX} s = f \, \nabla_X s , \qquad \nabla_X(fs) = (Xf) \, s + f \, \nabla_X s . $$ {#eq:lcc-connection}
Lát cắt $\nabla_X s$ là đạo hàm hiệp biến của $s$ dọc theo $X$. Với một phân thớ phức, $\nabla_X$ tuyến tính trên $\mathbb{C}$, và trong quy tắc thứ hai $f$ có thể nhận giá trị phức.
:::

::: example ex:lcc-trivial (Phân thớ tầm thường)
Một lát cắt của $M \times \mathbb{R}^r$ là một vectơ $s = (s^1, \dots, s^r)$ gồm các hàm. Ánh xạ $\nabla_X s = Xs = (Xs^1, \dots, Xs^r)$ là một liên thông, gọi là liên thông tầm thường. Cho $A$ là một ma trận $r \times r$ gồm các $1$-dạng trên $M$. Khi đó $\nabla_X s = Xs + A(X) s$ cũng là một liên thông, vì số hạng thêm vào tuyến tính trên các hàm theo cả $X$ lẫn $s$.
:::

::: example ex:lcc-projection (Phép chiếu)
Cho $M$ là một đa tạp con của $\mathbb{R}^N$. Một trường vectơ $Y$ trên $M$ là một ánh xạ $M \to \mathbb{R}^N$ với $Y_p \in T_pM$. Đặt $\nabla_X Y = (XY)^\top$, tức là hình chiếu vuông góc của đạo hàm thông thường lên không gian tiếp xúc. Vì $f Y$ cũng là một trường tiếp xúc, ta có $(X(fY))^\top = (Xf) Y + f (XY)^\top$. Vậy $\nabla$ là một liên thông trên $TM$. Cách này cũng dùng được cho mỗi phân thớ con của $M \times \mathbb{R}^N$, chẳng hạn phân thớ pháp. Ta gọi nó là liên thông cho bởi phép chiếu.
:::

## Một liên thông có tính địa phương

::: lemma lem:lcc-local (Tính địa phương)
Cho $\nabla$ là một liên thông trên $E$, và cho $p \in M$. Giá trị $(\nabla_X s)_p$ chỉ phụ thuộc vào vectơ $X_p$ và vào các giá trị của $s$ trong một lân cận của $p$, dù lân cận đó nhỏ đến đâu.
:::

::: proof
Do tính cộng tính, ta phải chứng minh rằng $(\nabla_X s)_p = 0$ nếu $s = 0$ gần $p$, và cũng vậy nếu $X_p = 0$.

Giả sử $s = 0$ trên một tập mở $U \ni p$. Lấy một hàm trơn $f$ với $f(p) = 1$ và có giá nằm trong $U$. Khi đó $fs = 0$, nên $0 = \nabla_X(fs)_p = (Xf)(p) \, s_p + f(p) (\nabla_X s)_p = (\nabla_X s)_p$.

Giả sử $X_p = 0$. Lấy một bản đồ $(U, (x^i))$ tại $p$ với $X = X^i \partial_i$ trên $U$, và một hàm $\chi$ với $\chi(p) = 1$ và có giá nằm trong $U$. Các trường $\chi \partial_i$ và các hàm $\chi X^i$ được xác định trên toàn bộ $M$ nếu ta mở rộng chúng bằng $0$. Bây giờ $\chi^2 X = (\chi X^i)(\chi \partial_i)$, nên $(\nabla_X s)_p = (\nabla_{\chi^2 X} s)_p = X^i(p) \, (\nabla_{\chi \partial_i} s)_p = 0$.
:::

Vậy $\nabla_v s \in E_p$ có nghĩa với một vectơ $v \in T_pM$ và một lát cắt $s$ chỉ xác định gần $p$. Đặc biệt, một liên thông trên $E$ thu hẹp được lên mỗi tập mở.

## Tất cả các liên thông trên một phân thớ

Nửa sau của chứng minh cho một sự kiện tổng quát. Cho $A \colon \mathfrak{X}(M) \times \Gamma(E) \to \Gamma(E)$ tuyến tính trên các hàm theo cả hai đối số. Khi đó $A(X, s)_p$ chỉ phụ thuộc vào $X_p$ và $s_p$. Vậy $A$ là một $1$-dạng trên $M$ với giá trị trong phân thớ $\operatorname{End} E$, có thớ tại $p$ là không gian các ánh xạ tuyến tính $E_p \to E_p$. Nói ngắn gọn, một ánh xạ tuyến tính trên các hàm là một tensor.

::: proposition prop:lcc-affine (Không gian các liên thông)
1. Mỗi phân thớ vectơ đều có một liên thông.
2. Nếu $\nabla$ và $\nabla'$ là các liên thông trên $E$, thì $A = \nabla' - \nabla$ là một $1$-dạng với giá trị trong $\operatorname{End} E$. Ngược lại, $\nabla + A$ là một liên thông với mỗi $A$ như vậy.
:::

::: proof
Với phần 2, lấy quy tắc thứ hai cho $\nabla'$ trừ đi quy tắc thứ hai cho $\nabla$. Các số hạng $(Xf) s$ triệt tiêu nhau, nên $A(X, fs) = f A(X, s)$. Cả hai liên thông đều tuyến tính trên các hàm theo $X$, nên $A$ là một tensor. Chiều ngược lại dùng cùng phép tính đó.

Với phần 1, phủ $M$ bởi các tập mở $U_\alpha$ mà trên đó $E$ có một khung. Khung này cho một liên thông tầm thường $\nabla^\alpha$ trên $E|_{U_\alpha}$, như trong @ex:lcc-trivial. Cho $(\chi_\alpha)$ là một phân hoạch đơn vị ứng với phủ này (@thm:pou-partition-exists), và đặt $\nabla_X s = \sum_\alpha \chi_\alpha \nabla^\alpha_X s$. Quy tắc tích của $\nabla$ có số hạng $\sum_\alpha \chi_\alpha (Xf) s = (Xf) s$, vì $\sum_\alpha \chi_\alpha = 1$. Các quy tắc khác đúng với từng số hạng.
:::

Vậy các liên thông trên $E$ tạo thành một không gian afin không có gốc tự nhiên nào. Các phép tịnh tiến của nó là các $1$-dạng với giá trị trong $\operatorname{End} E$.

## Ma trận của một liên thông

Cho $s_1, \dots, s_r$ là một khung của $E$ trên một tập mở $U$. Mỗi $\nabla_X s_j$ là một tổ hợp của các $s_i$, với các hệ số tuyến tính trên các hàm theo $X$. Vậy có các $1$-dạng $\omega^i_j$ trên $U$ với
$$ \nabla_X s_j = \omega^i_j(X) \, s_i . $$ {#eq:lcc-connection-forms}
Các dạng $\omega^i_j$ là các **dạng liên thông** của $\nabla$ trong khung đó, và $\omega = (\omega^i_j)$ là ma trận của chúng. Chỉ số trên là hàng, nên cột $j$ chứa đạo hàm của $s_j$. Với một lát cắt $s = y^j s_j$, quy tắc tích cho
$$ \nabla_X s = \big( X y^i + \omega^i_j(X) \, y^j \big) s_i , \qquad \text{viết gọn là} \quad \nabla s = dy + \omega y $$ {#eq:lcc-local-formula}
với $y$ là cột các thành phần. Trên phân thớ tiếp xúc với khung $\partial_1, \dots, \partial_n$ của một bản đồ, người ta viết
$$ \nabla_{\partial_i} \partial_j = \Gamma^k_{ij} \, \partial_k , \qquad \omega^k_j = \Gamma^k_{ij} \, dx^i . $$ {#eq:lcc-gamma}
Các hàm $\Gamma^k_{ij}$ là các ký hiệu Christoffel của $\nabla$ trong bản đồ đó. Chỉ số dưới thứ nhất là hướng của đạo hàm. Khi đó
$$ \nabla_X Y = \big( X Y^k + \Gamma^k_{ij} X^i Y^j \big) \partial_k . $$ {#eq:lcc-nabla-chart}

::: proposition prop:lcc-connection-matrix (Đổi khung)
Cho $s'_j = a^i_j s_i$ là một khung thứ hai trên $U$, với $a$ là một ma trận khả nghịch gồm các hàm. Khi đó ma trận của $\nabla$ trong khung mới là
$$ \omega' = a^{-1} \, da + a^{-1} \omega \, a . $$ {#eq:lcc-change-of-frame}
:::

::: proof
Theo quy tắc tích, $\nabla s'_j = da^i_j \, s_i + a^k_j \, \omega^i_k \, s_i = (da + \omega a)^i_j \, s_i$. Khung cũ là $s_i = (a^{-1})^l_i \, s'_l$. Vậy $\nabla s'_j = \big( a^{-1}(da + \omega a) \big)^l_j \, s'_l$, và ma trận trong ngoặc là $\omega'$.
:::

Số hạng $a^{-1} \, da$ là phần hiệu chỉnh chứa các đạo hàm cấp hai trong @eq:lcc-second-derivatives, ở đó $a$ là một ma trận Jacobi.

::: example ex:lcc-polar (Tọa độ cực trên mặt phẳng)
Trên $\mathbb{R}^2 \setminus \{0\}$, liên thông tầm thường có $\omega = 0$ trong khung $\partial_x, \partial_y$. Các vectơ đơn vị $e_1 = \partial_r$ và $e_2 = \frac{1}{r} \partial_\theta$ có các thành phần
$$ a = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix} , \qquad \omega' = a^{-1} \, da = \begin{pmatrix} 0 & -d\theta \\ d\theta & 0 \end{pmatrix} . $$
Vậy $\nabla e_1 = d\theta \, e_2$ và $\nabla e_2 = -d\theta \, e_1$.
:::

::: example ex:lcc-sphere-frame (Mặt cầu)
Trên mặt cầu đơn vị bỏ đi hai cực, lấy $e_1 = \partial_\varphi$, hướng về phía nam, và $e_2 = \frac{1}{\sin\varphi} \partial_\theta$, hướng về phía đông. Mục 2.1 đã tính liên thông cho bởi phép chiếu: dọc theo một vĩ tuyến, $\nabla_{\partial_\theta} e_2 = -\cos\varphi \, e_1$. Tương tự, $\partial_\theta e_1 = \cos\varphi \, e_2$ trong $\mathbb{R}^3$. Dọc theo một kinh tuyến, $e_2$ là hằng, và đạo hàm của $e_1$ vuông góc với mặt cầu. Vậy
$$ \omega = \begin{pmatrix} 0 & -\cos\varphi \, d\theta \\ \cos\varphi \, d\theta & 0 \end{pmatrix} . $$ {#eq:lcc-sphere-forms}
:::

::: pitfall pit:lcc-not-tensor
Các ký hiệu Christoffel không phải là các thành phần của một tensor. Với mỗi điểm $p$, thậm chí có một khung với $\omega_p = 0$: chỉ cần lấy $a$ với $a(p) = I$ và $da_p = -\omega_p$ trong @eq:lcc-change-of-frame.
:::

::: check chk:lcc-connections
1. Cho $\nabla$ là một liên thông trên $TM$ với $M$ là một đa tạp Riemann. Với một trường vectơ $Z$ cố định, $\nabla'_X Y = \nabla_X Y + \langle X, Y \rangle Z$ có phải là một liên thông không? Còn $\nabla'_X Y = 2 \nabla_X Y$ thì sao?
2. Một phân thớ đường thực có một lát cắt $s$ không triệt tiêu tại điểm nào của $U$, với $\nabla s = \omega s$. Dạng liên thông trong khung $e^h s$ là gì?
3. Tính các ký hiệu Christoffel của liên thông tầm thường của mặt phẳng trong tọa độ $(r, \theta)$ từ @ex:lcc-polar.
:::
