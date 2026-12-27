---
title: "Tích và cấp của một không điểm"
source: content/N24-integral-equations/02-fredholm-determinant/06-fdet-products.md
source_hash: "2c58a5b7"
translator: agent
reviewed_by: ""
---

Với các ma trận, $\det((I - A)(I - B)) = \det(I - A) \det(I - B)$. Với các toán tử tích phân, tích $(I - A)(I - B)$ lại có dạng $I - C$, với $C = A + B - AB$. Nếu $A$ và $B$ có các nhân liên tục $a$ và $b$, thì $C$ có nhân liên tục
$$ c(x, y) = a(x, y) + b(x, y) - \int_a^b a(x, z) \, b(z, y) \, dz . $$ {#eq:fdet-product-kernel}
Trong công thức này, các cận $a, b$ của tích phân là hai đầu mút của đoạn. Chứng minh của quy tắc tích quay về các ma trận. Chứng minh ấy dùng việc @thm:fdet-limit cho phép thay đổi nhân.

::: theorem thm:fdet-product (Quy tắc tích) {lean="none: Mathlib có quy tắc tích cho ma trận nhưng không có định thức Fredholm"}
Cho $A$ và $B$ là các toán tử với các nhân liên tục $a$ và $b$ trên một đoạn, và cho $c$ là nhân @eq:fdet-product-kernel của $C = A + B - AB$. Khi đó
$$ D_c(1) = D_a(1) \, D_b(1) . $$
:::

::: proof
Gọi $\ell$ là độ dài của đoạn. Lấy $n$ nút $x_i$ với bước $h = \frac \ell n$, và đặt $A_n = (h \, a(x_i, x_j))$ và $B_n = (h \, b(x_i, x_j))$. Khi đó $(I - A_n)(I - B_n) = I - (A_n + B_n - A_n B_n)$, và phần tử $i, j$ của dấu ngoặc cuối là $h \, c_n(x_i, x_j)$ với
$$ c_n(x, y) = a(x, y) + b(x, y) - h \sum_{l=1}^n a(x, x_l) \, b(x_l, y) . $$
Hàm $c_n$ liên tục. Hàm ba biến $a(x, z) \, b(z, y)$ liên tục đều, nên các tổng hội tụ tới tích phân đều theo $x$ và $y$. Do đó $c_n \to c$ đều. Trong $\det(I - A_n) \det(I - B_n) = \det(I - (h \, c_n(x_i, x_j)))$, cho $n \to \infty$ và dùng phần 2 của @thm:fdet-limit với $\lambda = 1$ ba lần. Ở lần thứ ba, các nhân $c_n$ thay đổi.
:::

Định thức với một tham số cũng có dạng này, vì $D_k(\lambda) = D_{\lambda k}(1)$.

## Bội

Mỗi không điểm của $D$ có một cấp, và bây giờ ta tìm ý nghĩa của cấp ấy. Không phải lúc nào cấp cũng là số nghiệm của $u = \lambda_0 K u$. Với các ma trận, cấp của không điểm $\lambda_0$ của $\det(I - \lambda A)$ là bội đại số của trị riêng $\frac1{\lambda_0}$. Đây là số chiều của không gian các vectơ riêng suy rộng, tức là các vectơ $u$ sao cho $(I - \lambda_0 A)^p u = 0$ với một số $p$ nào đó. Điều tương tự đúng với các nhân.

Cho $\lambda_0$ là một giá trị đặc trưng, và xét toán tử compact $\lambda_0 K$ trên $C[a, b]$. Theo @prop:fred-chains, có một số $p$ với
$$ N = \ker (I - \lambda_0 K)^p = \ker (I - \lambda_0 K)^{p+1} = \cdots , \qquad R = \operatorname{ran} (I - \lambda_0 K)^p = \operatorname{ran} (I - \lambda_0 K)^{p+1} = \cdots . $$
Vậy $N$ là không gian của tất cả các $u \in C[a, b]$ sao cho $(I - \lambda_0 K)^q u = 0$ với một số $q$ nào đó. Không gian này có số chiều hữu hạn, và $R$ đóng, theo @thm:fred-riesz. Ta gọi $\dim N$ là *bội* của $\lambda_0$, và cũng là bội của trị riêng $\mu_0 = \frac{1}{\lambda_0}$.

::: theorem thm:fdet-multiplicity (Cấp của một không điểm) {lean="none: Mathlib không có định thức Fredholm"}
Cho $k$ liên tục trên $[a, b]^2$ và cho $\lambda_0$ là một giá trị đặc trưng. Cấp của không điểm $\lambda_0$ của $D$ là số chiều của
$$ N = \{ u \in C[a, b] : (I - \lambda_0 K)^p u = 0 \text{ với một } p \ge 1 \} . $$
:::

Kế hoạch của chứng minh có bốn bước:

1. Tách $C[a, b] = N \oplus R$, với phép chiếu $P$ lên $N$ dọc theo $R$.
2. Tách $K = PK + (I - P)K$. Phần thứ nhất có một nhân suy biến, và tích của hai phần bằng 0.
3. Vậy $D$ là một tích của hai định thức, theo quy tắc tích.
4. Thừa số thứ nhất là $(1 - \lambda/\lambda_0)^{\dim N}$, và thừa số thứ hai khác 0 tại $\lambda_0$.

::: proof
*Bước 1.* Viết $S = (I - \lambda_0 K)^p$. Nếu $x \in N \cap R$, thì $x = Sy$ và $S^2 y = 0$. Vậy $y \in \ker S^2 = \ker S$, và $x = 0$. Với $x$ bất kỳ, ta có $Sx \in R = \operatorname{ran} S^2$, nên $Sx = S^2 y$ với một $y$ nào đó. Khi đó $x - Sy \in \ker S = N$, và $x = (x - Sy) + Sy$. Vậy $C[a, b] = N \oplus R$. Gọi $P$ là phép chiếu lên $N$ dọc theo $R$. Phép chiếu này bị chặn: nó là hợp của ánh xạ thương $C[a, b] \to C[a, b]/R$, bị chặn vì $R$ đóng, với nghịch đảo của song ánh $N \to C[a, b]/R$ giữa các không gian có số chiều hữu hạn. Toán tử $K$ giao hoán với $S$, nên $K$ biến $N$ vào $N$ và $R$ vào $R$. Do đó $PK = KP$.

*Bước 2.* Cho $e_1, \dots, e_m$ là một cơ sở của $N$, vậy $m = \dim N$, và viết $Pu = \sum_i f_i(u) \, e_i$ với các phiếm hàm tuyến tính bị chặn $f_i$ trên $C[a, b]$. Hàm $y \mapsto k(\cdot, y)$ là một ánh xạ liên tục từ $[a, b]$ vào không gian $C[a, b]$. Vậy tích phân $Ku = \int_a^b k(\cdot, y) u(y) \, dy$ là một giới hạn của các tổng hữu hạn theo chuẩn của $C[a, b]$, và ta có thể đưa $f_i$ vào trong tích phân:
$$ PKu = \sum_{i=1}^m e_i \int_a^b \beta_i(y) \, u(y) \, dy , \qquad \beta_i(y) = f_i \big( k(\cdot, y) \big) . $$
Các hàm $\beta_i$ liên tục. Vậy $A = PK$ có nhân suy biến $a(x, y) = \sum_i e_i(x) \, \beta_i(y)$ với các hàm liên tục, và $B = K - PK = (I - P)K$ có nhân liên tục $b = k - a$. Vì $K$ và $P$ giao hoán, $AB = PK(I - P)K = P(I - P)K^2 = 0$. Nhân của $AB$ liên tục và toán tử của nhân này bằng 0. Vậy nhân này bằng 0.

*Bước 3.* Với mỗi $\lambda$, ta có $(I - \lambda A)(I - \lambda B) = I - \lambda A - \lambda B + \lambda^2 AB = I - \lambda K$. Theo @thm:fdet-product,
$$ D_k(\lambda) = D_a(\lambda) \, D_b(\lambda) . $$

*Bước 4.* Theo @eq:fdet-degenerate-determinant, $D_a(\lambda) = \det(I - \lambda A')$ với ma trận $A'_{ij} = \int \beta_i e_j = f_i(Ke_j)$. Đây là ma trận của hạn chế của $K$ trên $N$ trong cơ sở $e_1, \dots, e_m$. Trên $N$ ta có $(I - \lambda_0 K)^p = 0$, nên trị riêng duy nhất của $A'$ là $\frac1{\lambda_0}$, và $D_a(\lambda) = (1 - \lambda/\lambda_0)^m$.

Giả sử $D_b(\lambda_0) = 0$. Theo @thm:fdet-zeros, có một $u \ne 0$ với $u = \lambda_0 B u = \lambda_0 (I - P)Ku$. Vậy $u$ thuộc ảnh của $I - P$, tức là thuộc $R$, và $Pu = 0$. Khi đó $PKu = KPu = 0$, và $u = \lambda_0 K u$. Vậy $u \in N \cap R = \{0\}$, mâu thuẫn. Do đó $D_b(\lambda_0) \ne 0$, và không điểm $\lambda_0$ của $D_k$ có cấp $m$.
:::

Vậy các không điểm của $D$, mỗi không điểm được lặp lại theo cấp của nó, là các số $\frac{1}{\mu_j}$, trong đó $\mu_j$ là các trị riêng khác 0 của $K$, mỗi trị riêng được lặp lại theo bội của nó.

Các không gian $N$ trong $L^2[a, b]$ cũng chính là các không gian ấy. Theo công thức nhị thức, $(I - \lambda_0 K)^p = I - \tilde K$, trong đó $\tilde K$ có một nhân liên tục. Vậy mỗi $u \in L^2[a, b]$ với $u = \tilde K u$ là liên tục. Ta có thể nói về các trị riêng của $K$ và về các bội của chúng mà không cần chọn không gian.

::: example ex:fdet-double-zero (Một không điểm kép với một nghiệm)
Trên $[0, 1]$, cho $\varphi_1(x) = 1$ và $\varphi_2(x) = \sqrt2 \cos \pi x$. Hai hàm này trực chuẩn: $\int \varphi_i \varphi_j = \delta_{ij}$. Với một số thực $\varepsilon$, đặt
$$ k_\varepsilon(x, y) = \varphi_1(x) \varphi_1(y) + \varphi_2(x) \varphi_2(y) + \varphi_1(x) \varphi_2(y) + \varepsilon \, \varphi_2(x) \varphi_1(y) . $$
Trong cơ sở $\varphi_1, \varphi_2$, toán tử có ma trận $\begin{bmatrix} 1 & 1 \\ \varepsilon & 1 \end{bmatrix}$, nên $D(\lambda) = (1 - \lambda)^2 - \varepsilon \lambda^2$.

Với $\varepsilon = 0$, có một không điểm kép tại $\lambda = 1$. Phương trình $u = Ku$ chỉ có các nghiệm $u = c\varphi_1$. Nhưng $(I - K)^2 \varphi_2 = 0$, nên $N$ là bao tuyến tính của $\varphi_1$ và $\varphi_2$, và số chiều của $N$ là 2. Với $\varepsilon > 0$, không điểm kép tách thành hai không điểm $\frac{1}{1 \pm \sqrt\varepsilon}$. Một thay đổi cỡ $\varepsilon = 0.01$ của nhân làm các không điểm dịch chuyển khoảng $0.1$. Với $\varepsilon < 0$, hai không điểm không là số thực (@fig:fdet-multiplicity).
:::

::: figure fig:fdet-multiplicity {fig=n24-fdet-multiplicity width=0.78}
Định thức $D(\lambda) = (1 - \lambda)^2 - \varepsilon\lambda^2$ của @ex:fdet-double-zero ở gần $\lambda = 1$. Nét liền: $\varepsilon = 0$, một không điểm kép. Nét đứt: $\varepsilon = 0.01$, hai không điểm ở gần $0.909$ và $1.111$. Nét chấm: $\varepsilon = -0.01$, không có không điểm thực.
:::

::: check chk:fdet-products
1. Cho $a$ là một nhân liên tục với $D_a(1) \ne 0$. Chỉ ra rằng $(I - A)^{-1} = I - B$ với một nhân liên tục $b$, và $D_b(1) = \frac{1}{D_a(1)}$.
2. Cho $k$ liên tục, thực và đối xứng. Chỉ ra rằng $(I - \lambda_0 K)^2 u = 0$ kéo theo $(I - \lambda_0 K)u = 0$. Trong trường hợp này, một không điểm của $D$ có cấp bằng bao nhiêu?
3. Tìm $N$ và cấp của không điểm của $D$ cho $k(x, y) = \cos(x - y)$ trên $[0, 2\pi]$.
:::
