---
title: Sự phụ thuộc khả vi
source: content/N4-ordinary-differential-equations/04-dependence/04-dep-differentiable.md
source_hash: "785a41b0"
translator: agent
reviewed_by: ""
---

Mục trước đã tìm được một ứng viên cho đạo hàm của nghiệm theo giá trị ban đầu, với giả thiết rằng đạo hàm tồn tại. Mục này chứng minh rằng nó tồn tại khi $D_{\mathbf{x}} \mathbf{f}$ liên tục. Chứng minh là lần dùng thứ hai của phương pháp trong @lem:dep-near: so sánh hai nghiệm, nhưng lần này với xấp xỉ tuyến tính, và chặn phần dư bằng bất đẳng thức Grönwall.

## Định lý

Cho $U \subseteq \mathbb{R} \times \mathbb{R}^n$ mở, và cho $\mathbf{f}$ và $D_{\mathbf{x}} \mathbf{f}$ liên tục trên $U$. Khi đó $\mathbf{f}$ Lipschitz địa phương theo $\mathbf{x}$ (@prop:exu-c1-lipschitz). Cố định $t_0$. Với $\boldsymbol{\xi}$ sao cho $(t_0, \boldsymbol{\xi}) \in U$, gọi $\mathbf{x}(t; \boldsymbol{\xi})$ là nghiệm cực đại với $\mathbf{x}(t_0; \boldsymbol{\xi}) = \boldsymbol{\xi}$, và gọi $X(t; \boldsymbol{\xi})$ là nghiệm của phương trình biến phân @eq:dep-variational dọc theo nó. Như trong @prop:dep-flow-continuous, tập $\Omega_{t_0}$ các cặp $(t, \boldsymbol{\xi})$ mà tại đó $\mathbf{x}(t; \boldsymbol{\xi})$ xác định là tập mở. Trên $\mathbb{R}^{n \times n}$ ta dùng chuẩn toán tử.

::: theorem thm:dep-differentiable (Sự phụ thuộc khả vi vào giá trị ban đầu)
Ánh xạ $(t, \boldsymbol{\xi}) \mapsto \mathbf{x}(t; \boldsymbol{\xi})$ thuộc lớp $C^1$ trên $\Omega_{t_0}$, và
$$ D_{\boldsymbol{\xi}} \mathbf{x}(t; \boldsymbol{\xi}) = X(t; \boldsymbol{\xi}) . $$ {#eq:dep-derivative}
Đặc biệt, dòng của một hệ ôtônôm với trường thuộc lớp $C^1$ thuộc lớp $C^1$ trên $\Omega$, và $D\varphi_t(\boldsymbol{\xi})$ là nghiệm của phương trình biến phân dọc theo $t \mapsto \varphi_t(\boldsymbol{\xi})$.
:::

::: proof
Cố định $\boldsymbol{\xi}$, và viết $\mathbf{x}(t) = \mathbf{x}(t; \boldsymbol{\xi})$, $A(t) = D_{\mathbf{x}} \mathbf{f}(t, \mathbf{x}(t))$ và $X(t) = X(t; \boldsymbol{\xi})$. Cho $t_1 > t_0$ nằm trong khoảng cực đại. Trường hợp $t_1 < t_0$ suy ra bằng cách đảo chiều thời gian, như trước.

*Bước 1: đạo hàm.* Lấy $r$, $K_r$, $L$ và $\delta$ như trong chứng minh của @lem:dep-near, và đặt $C = e^{L(t_1 - t_0)}$. Với $\lVert \mathbf{h} \rVert < \delta$ nghiệm $\mathbf{y}(t) = \mathbf{x}(t; \boldsymbol{\xi} + \mathbf{h})$ tồn tại trên $[t_0, t_1]$, và $\lVert \mathbf{y}(t) - \mathbf{x}(t) \rVert \le C \lVert \mathbf{h} \rVert$. Ánh xạ $D_{\mathbf{x}} \mathbf{f}$ liên tục trên tập compact $K_r$, nên nó bị chặn bởi một số $M > 0$ ở đó, và nó liên tục đều ở đó (@thm:uniform-continuity-rn). Cho $\eta > 0$, và lấy $\rho \in (0, r]$ sao cho $\lVert D_{\mathbf{x}} \mathbf{f}(t, \mathbf{u}) - D_{\mathbf{x}} \mathbf{f}(t, \mathbf{x}(t)) \rVert \le \eta$ mỗi khi $\lVert \mathbf{u} - \mathbf{x}(t) \rVert < \rho$.

Cho $\lVert \mathbf{h} \rVert < \min(\delta, \rho / C)$, và đặt
$$ \mathbf{r}(t) = \mathbf{y}(t) - \mathbf{x}(t) - X(t) \mathbf{h} . $$
Khi đó $\mathbf{r}(t_0) = \boldsymbol{\xi} + \mathbf{h} - \boldsymbol{\xi} - \mathbf{h} = \mathbf{0}$, và
$$ \mathbf{r}' = \mathbf{f}(t, \mathbf{y}) - \mathbf{f}(t, \mathbf{x}) - A(t) X(t) \mathbf{h} = \big[ \mathbf{f}(t, \mathbf{y}) - \mathbf{f}(t, \mathbf{x}) - A(t)(\mathbf{y} - \mathbf{x}) \big] + A(t) \mathbf{r} . $$
Với $t$ cố định, ánh xạ $\mathbf{g}(\mathbf{u}) = \mathbf{f}(t, \mathbf{u}) - A(t) \mathbf{u}$ trên quả cầu $B(\mathbf{x}(t), \rho)$ có đạo hàm $D_{\mathbf{x}} \mathbf{f}(t, \mathbf{u}) - D_{\mathbf{x}} \mathbf{f}(t, \mathbf{x}(t))$, với chuẩn không quá $\eta$. Quả cầu là tập lồi và chứa $\mathbf{x}(t)$ và $\mathbf{y}(t)$. Vậy theo @cor:chain-convex-lipschitz biểu thức trong ngoặc có chuẩn không quá $\eta \lVert \mathbf{y}(t) - \mathbf{x}(t) \rVert \le \eta C \lVert \mathbf{h} \rVert$. Lấy tích phân từ $t_0$:
$$ \lVert \mathbf{r}(t) \rVert \le \int_{t_0}^t \big( M \lVert \mathbf{r}(s) \rVert + \eta C \lVert \mathbf{h} \rVert \big) \, ds . $$
@cor:dep-gronwall-affine với các hằng số $0$, $M$ và $\eta C \lVert \mathbf{h} \rVert$ cho
$$ \lVert \mathbf{r}(t) \rVert \le \frac{\eta C}{M} \big( e^{M(t_1 - t_0)} - 1 \big) \lVert \mathbf{h} \rVert \qquad (t_0 \le t \le t_1) . $$
Hệ số đứng trước $\lVert \mathbf{h} \rVert$ nhỏ tùy ý, nhờ cách chọn $\eta$. Vậy $\mathbf{r}(t) / \lVert \mathbf{h} \rVert \to \mathbf{0}$ khi $\mathbf{h} \to \mathbf{0}$, đều theo $t \in [t_0, t_1]$. Đây là @eq:dep-derivative.

*Bước 2: tính liên tục của đạo hàm.* Cho $\boldsymbol{\eta}_k \to \boldsymbol{\xi}$, và cho $\mathbf{x}_k$, $A_k$ và $X_k$ ứng với $\boldsymbol{\eta}_k$. Theo @lem:dep-near, $\mathbf{x}_k \to \mathbf{x}$ đều trên $[t_0, t_1]$, và với $k$ lớn đồ thị của $\mathbf{x}_k$ nằm trong $K_r$. Theo tính liên tục đều của $D_{\mathbf{x}} \mathbf{f}$ trên $K_r$, $\varepsilon_k = \max_{[t_0, t_1]} \lVert A_k(t) - A(t) \rVert \to 0$. Theo @ex:dep-gronwall-norm, $\lVert X_k(t) \rVert \le e^{M(t_1 - t_0)} = B$. Hiệu $Z_k = X_k - X$ là nghiệm của
$$ Z_k' = A(t) Z_k + \big( A_k(t) - A(t) \big) X_k , \qquad Z_k(t_0) = 0 , $$
nên $\lVert Z_k(t) \rVert \le \int_{t_0}^t \big( M \lVert Z_k(s) \rVert + \varepsilon_k B \big) \, ds$, và @cor:dep-gronwall-affine cho $\lVert Z_k(t) \rVert \le (\varepsilon_k B / M)(e^{M(t_1 - t_0)} - 1) \to 0$, đều theo $t$. Cùng với tính liên tục của mỗi $X$ theo $t$, điều này chứng minh rằng $(t, \boldsymbol{\eta}) \mapsto X(t; \boldsymbol{\eta})$ liên tục.

*Bước 3: lớp $C^1$.* Các đạo hàm riêng của $\mathbf{x}(t; \boldsymbol{\xi})$ theo $\boldsymbol{\xi}$ là các cột của $X(t; \boldsymbol{\xi})$, và đạo hàm riêng theo $t$ là $\mathbf{f}(t, \mathbf{x}(t; \boldsymbol{\xi}))$. Cả hai đều liên tục trên $\Omega_{t_0}$, theo Bước 2 và @prop:dep-parameters. Theo @thm:c1-implies-differentiable ánh xạ thuộc lớp $C^1$.
:::

Với một trường ôtônôm thuộc lớp $C^1$, mỗi ánh xạ thời gian $t$ $\varphi_t$ thuộc lớp $C^1$ trên tập mở $W_t$, và ánh xạ ngược $\varphi_{-t}$ của nó cũng vậy. Vậy $\varphi_t$ là một [[diffeomorphism|vi phôi]] từ $W_t$ lên $W_{-t}$. Đạo hàm $X(t)$ của nó khả nghịch, và mục tiếp theo cho một công thức cho định thức của nó.

Giả thiết này là cần thiết. Trường $f(x) = |x|$ là Lipschitz nhưng không khả vi tại $0$, và dòng của nó là $\varphi_t(\xi) = \xi e^t$ với $\xi \ge 0$ và $\varphi_t(\xi) = \xi e^{-t}$ với $\xi < 0$. Với $t \ne 0$ ánh xạ thời gian $t$ có một góc nhọn tại $\xi = 0$, với các đạo hàm một phía $e^t$ và $e^{-t}$.

## Đạo hàm cấp cao

Nếu $\mathbf{f}$ có nhiều đạo hàm hơn thì nghiệm cũng vậy. Chứng minh áp dụng định lý cho hệ lớn hơn của $\mathbf{x}$ và $X$ cùng nhau.

::: corollary cor:dep-ck (Trường thuộc lớp $C^k$)
Cho $\mathbf{f}$ thuộc lớp $C^k$ trên $U$, với $k \ge 1$. Khi đó $(t, \boldsymbol{\xi}) \mapsto \mathbf{x}(t; \boldsymbol{\xi})$ thuộc lớp $C^k$ trên $\Omega_{t_0}$.
:::

::: proof
Quy nạp theo $k$. Trường hợp $k = 1$ là @thm:dep-differentiable. Cho $k \ge 2$, và xét hệ
$$ \mathbf{x}' = \mathbf{f}(t, \mathbf{x}) , \qquad Y' = D_{\mathbf{x}} \mathbf{f}(t, \mathbf{x}) Y $$
với $(\mathbf{x}, Y) \in \mathbb{R}^n \times \mathbb{R}^{n \times n}$. Vế phải của nó thuộc lớp $C^{k - 1}$. Theo giả thiết quy nạp, nghiệm của nó với giá trị ban đầu $(\boldsymbol{\xi}, \Xi)$ tại $t_0$ thuộc lớp $C^{k - 1}$ theo $(t, \boldsymbol{\xi}, \Xi)$. Với $\Xi = I$ các thành phần của nó là $\mathbf{x}(t; \boldsymbol{\xi})$ và $X(t; \boldsymbol{\xi})$. Vậy mọi đạo hàm riêng cấp một của $\mathbf{x}(t; \boldsymbol{\xi})$, tức là $\mathbf{f}(t, \mathbf{x}(t; \boldsymbol{\xi}))$ và các cột của $X(t; \boldsymbol{\xi})$, thuộc lớp $C^{k - 1}$, và $\mathbf{x}$ thuộc lớp $C^k$.
:::

Với một trường thuộc lớp $C^\infty$, chẳng hạn một trường đa thức hay con lắc, dòng thuộc lớp $C^\infty$.

## Tham số và thời điểm ban đầu

Mẹo của @prop:dep-parameters cho đạo hàm theo một tham số. Cho $\mathbf{f}(t, \mathbf{x}, \boldsymbol{\mu})$ thuộc lớp $C^1$, và viết $\mathbf{x}(t; \boldsymbol{\mu})$ cho nghiệm với một giá trị ban đầu cố định $\mathbf{x}(t_0) = \boldsymbol{\xi}$.

::: corollary cor:dep-parameter-derivative (Đạo hàm theo một tham số)
Nghiệm $\mathbf{x}(t; \boldsymbol{\mu})$ thuộc lớp $C^1$ theo $(t, \boldsymbol{\mu})$, và $Z(t) = D_{\boldsymbol{\mu}} \mathbf{x}(t; \boldsymbol{\mu})$, một ma trận $n \times m$, là nghiệm của
$$ Z' = D_{\mathbf{x}} \mathbf{f}\big(t, \mathbf{x}(t), \boldsymbol{\mu}\big) Z + D_{\boldsymbol{\mu}} \mathbf{f}\big(t, \mathbf{x}(t), \boldsymbol{\mu}\big) , \qquad Z(t_0) = 0 . $$ {#eq:dep-parameter-variational}
:::

::: proof
Hệ $\mathbf{x}' = \mathbf{f}(t, \mathbf{x}, \mathbf{m})$, $\mathbf{m}' = \mathbf{0}$ có vế phải thuộc lớp $C^1$ theo $(\mathbf{x}, \mathbf{m})$, với ma trận Jacobi $\begin{bmatrix} A(t) & B(t) \\ 0 & 0 \end{bmatrix}$, trong đó $A = D_{\mathbf{x}} \mathbf{f}$ và $B = D_{\boldsymbol{\mu}} \mathbf{f}$ dọc theo nghiệm. Theo @thm:dep-differentiable nghiệm của nó thuộc lớp $C^1$ theo giá trị ban đầu $(\boldsymbol{\xi}, \boldsymbol{\mu})$. Đạo hàm theo giá trị ban đầu của $\mathbf{m}$ là cột khối bên phải $\begin{bmatrix} Z \\ W \end{bmatrix}$ của nghiệm của phương trình biến phân, với giá trị ban đầu $\begin{bmatrix} 0 \\ I \end{bmatrix}$. Phương trình biến phân cho $W' = 0$, nên $W = I$, và khi đó $Z' = AZ + B$.
:::

Phương trình @eq:dep-parameter-variational là phương trình biến phân với một số hạng nguồn. Nghiệm của nó, theo phương pháp biến thiên hằng số của Chương 2 trong trường hợp hệ số hằng và của Chương 5 trong trường hợp tổng quát, là một tích phân của nguồn dọc theo nghiệm, được dòng tuyến tính mang về phía trước.

::: example ex:dep-secular (Một tần số sai)
Dao động tử $x'' = -\omega^2 x$ với $x(0) = 1$, $x'(0) = 0$ có nghiệm $x(t; \omega) = \cos \omega t$. Đạo hàm của nó theo $\omega$ là
$$ z(t) = \frac{\partial x}{\partial \omega} = -t \sin \omega t . $$
Ta cũng có thể tìm $z$ từ @eq:dep-parameter-variational mà không cần công thức cho $x$. Lấy đạo hàm $x'' = -\omega^2 x$ theo $\omega$: $z'' = -\omega^2 z - 2\omega x$, với $z(0) = z'(0) = 0$. Với $\omega = 1$ đây là $z'' + z = -2\cos t$, một dao động tử cưỡng bức ở trạng thái cộng hưởng, và nghiệm của nó tăng như $t$ (@prop:lsys-resonance). Biên độ của $z$ tăng không bị chặn, mặc dù mọi nghiệm $\cos \omega t$ đều bị chặn. Một sai số $\Delta\omega$ của tần số cho một sai số khoảng $t\, \Delta\omega$ của pha, và sau thời gian $\pi/\Delta\omega$ hai dao động có dấu ngược nhau.
:::

Các số hạng như $t \sin \omega t$, tăng theo thời gian mặc dù chuyển động bị chặn, được gọi là số hạng thế kỷ. Chúng cho thấy rằng thay đổi cấp một theo một tham số có thể tốt trong một thời gian dài nhưng vẫn không cho một chặn với mọi thời gian.

Đạo hàm theo thời điểm ban đầu được suy ra theo cùng cách. Nếu $\mathbf{x}(t; t_0, \boldsymbol{\xi})$ là nghiệm với $\mathbf{x}(t_0) = \boldsymbol{\xi}$ thì
$$ \frac{\partial \mathbf{x}}{\partial t_0}(t; t_0, \boldsymbol{\xi}) = -X(t) \, \mathbf{f}(t_0, \boldsymbol{\xi}) , $$
trong đó $X$ là nghiệm của phương trình biến phân với $X(t_0) = I$. Để thấy điều này, lưu ý rằng $\mathbf{x}(t; t_0 + s, \mathbf{x}(t_0 + s; t_0, \boldsymbol{\xi})) = \mathbf{x}(t; t_0, \boldsymbol{\xi})$, vì hai vế là cùng một nghiệm. Lấy đạo hàm theo $s$ tại $s = 0$ bằng quy tắc dây chuyền; đây là @exr:dep-initial-time.

::: check chk:dep-differentiable
1. Nghiệm của $x' = \mu x$, $x(0) = 1$ là $e^{\mu t}$. Hãy kiểm tra rằng $z = \partial x / \partial \mu$ là nghiệm của @eq:dep-parameter-variational.
2. Dòng của $x' = x^{1/3}$ gần $0$ có được @thm:dep-differentiable bao hàm không?
3. Tại sao chứng minh của @thm:dep-differentiable cần tính liên tục đều của $D_{\mathbf{x}} \mathbf{f}$ trên một tập compact, mà không chỉ tính liên tục của nó tại các điểm của nghiệm?
:::
