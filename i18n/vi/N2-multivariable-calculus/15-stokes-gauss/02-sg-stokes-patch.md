---
title: Định lý Stokes cho một mảnh
source: content/N2-multivariable-calculus/15-stokes-gauss/02-sg-stokes-patch.md
source_hash: "d0fb4424"
translator: agent
reviewed_by: ""
---

Cho $R = [a, b] \times [c, d]$ là một hình chữ nhật trong mặt phẳng $uv$, và cho $\mathbf{r}$ ánh xạ $R$ vào không gian. Biên định hướng dương $\partial R$ của @def:positively-oriented-boundary lần lượt chạy dọc theo bốn cạnh của $R$. Ảnh của nó là một đường cong đóng trong không gian,
$$ \mathbf{r}(\partial R) : \quad \text{bốn đường cong } \mathbf{r}(u, c), \ \mathbf{r}(b, v), \ \mathbf{r}(u, d), \ \mathbf{r}(a, v) , $$
với $u$ tăng trên đường thứ nhất, $v$ tăng trên đường thứ hai, $u$ giảm trên đường thứ ba và $v$ giảm trên đường thứ tư. Ta gọi nó là [đường cong biên]{.idx} của mảnh. @fig:sg-stokes-patch cho thấy một mảnh, đường cong biên của nó và pháp tuyến $\mathbf{N} = \mathbf{r}_u \times \mathbf{r}_v$ của nó. Nếu bạn đi dọc theo đường cong biên với đầu hướng theo $\mathbf{N}$, mặt nằm ở bên trái của bạn. Đây là [quy tắc bàn tay phải]{.idx}: khi các ngón tay của bàn tay phải cong theo đường cong biên, ngón cái chỉ theo $\mathbf{N}$.

::: figure fig:sg-stokes-patch {fig=n2-stokes-patch width=0.95}
(a) Hình chữ nhật $R = [0, 1] \times [0, 1]$ và biên định hướng dương của nó. (b) Ảnh của nó qua mảnh $\mathbf{r}(u, v) = (u, v, 0.3 + 0.4 \sin(2.5u) \cos(2v))$, đường cong biên $\mathbf{r}(\partial R)$ với các mũi tên đến từ $\partial R$, và pháp tuyến $\mathbf{N} = \mathbf{r}_u \times \mathbf{r}_v$ tại điểm $\mathbf{r}(0.5, 0.5)$. Các định hướng khớp nhau theo quy tắc bàn tay phải.
:::

## Định lý

::: lemma lem:sg-curl-antisymmetric (Rot và đạo hàm)
Cho $\mathbf{F}$ thuộc lớp $C^1$ trên một tập mở $U \subseteq \mathbb{R}^3$, cho $J = D\mathbf{F}(\mathbf{x})$ là ma trận Jacobi của nó tại một điểm $\mathbf{x}$ của $U$, và cho $\mathbf{c} = \operatorname{curl} \mathbf{F}(\mathbf{x})$. Khi đó với mọi vectơ $\mathbf{w}$, $\mathbf{v}$ và $\mathbf{u}$ của $\mathbb{R}^3$,
$$ (J - J^{\mathsf{T}}) \mathbf{w} = \mathbf{c} \times \mathbf{w} , \qquad \mathbf{v} \cdot J \mathbf{u} - \mathbf{u} \cdot J \mathbf{v} = \mathbf{c} \cdot (\mathbf{u} \times \mathbf{v}) . $$
:::

::: proof
Ma trận $J$ có phần tử $\partial F_i / \partial x_j$ ở hàng $i$ và cột $j$. Tọa độ thứ nhất của $(J - J^{\mathsf{T}}) \mathbf{w}$ là
$$ (P_y - Q_x) w_2 + (P_z - R_x) w_3 = c_2 w_3 - c_3 w_2 , $$
tọa độ thứ nhất của $\mathbf{c} \times \mathbf{w}$. Hai tọa độ còn lại là cùng phép tính với các chữ cái được hoán vị vòng quanh. Với công thức thứ hai, $\mathbf{v} \cdot J\mathbf{u} - \mathbf{u} \cdot J\mathbf{v} = \mathbf{v} \cdot J\mathbf{u} - \mathbf{v} \cdot J^{\mathsf{T}}\mathbf{u} = \mathbf{v} \cdot (\mathbf{c} \times \mathbf{u})$. Theo quy tắc của tích hỗn tạp trong A1 (@prop:triple-product), biểu thức này bằng $\mathbf{c} \cdot (\mathbf{u} \times \mathbf{v})$.
:::

::: lean lem:sg-curl-antisymmetric
:::

::: theorem thm:stokes-patch (Định lý Stokes cho một mảnh) {lean="none: chứng minh cần chuyển tích phân đường về hình chữ nhật và tính đối xứng của các đạo hàm riêng cấp hai của r, và chứng minh này dài"}
Cho $R = [a, b] \times [c, d]$, và cho $\mathbf{r}$ là một ánh xạ thuộc lớp $C^2$ từ một tập mở chứa $R$ vào $\mathbb{R}^3$. Cho $\mathbf{F}$ là một trường vectơ thuộc lớp $C^1$ trên một tập mở $U$ chứa $\mathbf{r}(R)$. Khi đó
$$ \oint_{\mathbf{r}(\partial R)} \mathbf{F} \cdot d\mathbf{r} = \iint_R \operatorname{curl} \mathbf{F}\big( \mathbf{r}(u, v) \big) \cdot \big( \mathbf{r}_u \times \mathbf{r}_v \big) \, du \, dv . $$ {#eq:sg-stokes-patch}
Nếu $\mathbf{r}$ là một mảnh mặt chính quy trên $R$ với ảnh $S$, vế phải là thông lượng $\iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S}$ của @def:flux-integral.
:::

Công thức @eq:sg-stokes-patch là **định lý Stokes**. Chứng minh chuyển tích phân đường về hình chữ nhật, áp dụng định lý Green ở đó, và tính rot vô hướng xuất hiện bằng quy tắc dây chuyền.

::: proof
Định nghĩa hai hàm trên một tập mở chứa $R$:
$$ p(u, v) = \mathbf{F}\big( \mathbf{r}(u, v) \big) \cdot \mathbf{r}_u(u, v) , \qquad q(u, v) = \mathbf{F}\big( \mathbf{r}(u, v) \big) \cdot \mathbf{r}_v(u, v) . $$
Chúng thuộc lớp $C^1$, vì $\mathbf{F}$ thuộc lớp $C^1$ và $\mathbf{r}$ thuộc lớp $C^2$.

Trước hết ta chuyển tích phân đường. Cho $t \mapsto (u(t), v(t))$ chạy dọc theo một cạnh của $\partial R$. Ảnh $t \mapsto \mathbf{r}(u(t), v(t))$ của nó có vận tốc $\mathbf{r}_u u' + \mathbf{r}_v v'$ theo quy tắc dây chuyền (@thm:chain-rule-rn). Vậy
$$ \mathbf{F}(\mathbf{r}) \cdot \frac{d}{dt} \mathbf{r}\big( u(t), v(t) \big) = p \, u' + q \, v' , $$
và tích phân đường của $\mathbf{F}$ dọc theo ảnh của cạnh bằng tích phân đường của trường phẳng $(p, q)$ dọc theo cạnh đó. Cộng bốn cạnh lại, ta được
$$ \oint_{\mathbf{r}(\partial R)} \mathbf{F} \cdot d\mathbf{r} = \int_{\partial R} p \, du + q \, dv . $$

Tiếp theo, định lý Green cho hình chữ nhật (@thm:green-rectangle) biến tích phân này thành $\iint_R (q_u - p_v) \, du \, dv$. Ta tính hàm dưới dấu tích phân. Viết $J = D\mathbf{F}(\mathbf{r}(u, v))$. Theo quy tắc dây chuyền và quy tắc tích cho tích vô hướng,
$$ q_u = J\mathbf{r}_u \cdot \mathbf{r}_v + \mathbf{F}(\mathbf{r}) \cdot \mathbf{r}_{vu} , \qquad p_v = J\mathbf{r}_v \cdot \mathbf{r}_u + \mathbf{F}(\mathbf{r}) \cdot \mathbf{r}_{uv} . $$
Ánh xạ $\mathbf{r}$ thuộc lớp $C^2$, nên $\mathbf{r}_{uv} = \mathbf{r}_{vu}$ theo định lý Schwarz (@thm:schwarz), và các số hạng thứ hai triệt tiêu nhau. Theo @lem:sg-curl-antisymmetric với $\mathbf{u} = \mathbf{r}_u$ và $\mathbf{v} = \mathbf{r}_v$,
$$ q_u - p_v = \mathbf{r}_v \cdot J\mathbf{r}_u - \mathbf{r}_u \cdot J\mathbf{r}_v = \operatorname{curl} \mathbf{F}(\mathbf{r}) \cdot (\mathbf{r}_u \times \mathbf{r}_v) . $$
Đây là hàm dưới dấu tích phân của @eq:sg-stokes-patch. Câu cuối của định lý là @def:flux-integral với $D = R$.
:::

Định lý không cần $\mathbf{r}$ là đơn ánh, và nó không cần $\mathbf{N} \ne \mathbf{0}$. Điều này làm nó hữu ích cho các mặt như hình tròn và nửa mặt cầu, mà các ánh xạ tự nhiên của chúng trên một hình chữ nhật không là đơn ánh trên biên. Khi một cạnh của $R$ được ánh xạ thành một điểm duy nhất, ảnh của nó đóng góp 0 vào tích phân đường. Khi hai cạnh được ánh xạ lên cùng một đường cong theo hai chiều ngược nhau, các đóng góp của chúng triệt tiêu nhau. Trong cả hai trường hợp, đường cong biên rút gọn thành bờ mà ta nhìn thấy.

::: example ex:sg-stokes-paraboloid (Một paraboloid)
Cho $\mathbf{F} = (z, x, y)$, và cho $S$ là phần của paraboloid $z = 1 - x^2 - y^2$ nằm trên mặt phẳng $xy$. Dùng ánh xạ $\mathbf{r}(s, \theta) = (s \cos\theta, \ s \sin\theta, \ 1 - s^2)$ trên $R = [0, 1] \times [0, 2\pi]$. Cạnh $s = 0$ đi đến điểm đỉnh $(0, 0, 1)$. Các cạnh $\theta = 0$ và $\theta = 2\pi$ đi đến cùng một đường cong theo hai chiều ngược nhau. Cạnh $s = 1$ đi đến đường tròn đơn vị trong mặt phẳng $xy$, ngược chiều kim đồng hồ. Vậy tích phân đường là lưu số quanh đường tròn đơn vị. Với $\mathbf{r} = (\cos\theta, \sin\theta, 0)$, ta được $\mathbf{F} = (0, \cos\theta, \sin\theta)$ và
$$ \oint \mathbf{F} \cdot d\mathbf{r} = \int_0^{2\pi} (0, \cos\theta, \sin\theta) \cdot (-\sin\theta, \cos\theta, 0) \, d\theta = \int_0^{2\pi} \cos^2\theta \, d\theta = \pi . $$
Ở vế kia, $\operatorname{curl} \mathbf{F} = (1 - 0, \ 1 - 0, \ 1 - 0) = (1, 1, 1)$, và
$$ \mathbf{r}_s \times \mathbf{r}_\theta = (\cos\theta, \sin\theta, -2s) \times (-s \sin\theta, s \cos\theta, 0) = (2s^2 \cos\theta, \ 2s^2 \sin\theta, \ s) . $$
Các số hạng chứa $\cos\theta$ và $\sin\theta$ có tích phân bằng 0 trên $[0, 2\pi]$, nên thông lượng là $\int_0^{2\pi} \int_0^1 s \, ds \, d\theta = \pi$. Hai vế bằng nhau. Pháp tuyến có tọa độ thứ ba dương, nên nó hướng lên, và đường tròn chạy ngược chiều kim đồng hồ khi nhìn từ trên xuống, đúng như quy tắc bàn tay phải.
:::

## Ý nghĩa của rot

Bây giờ ta có thể chứng minh @eq:sg-curl-limit. Cho $\mathbf{n}$ là một vectơ đơn vị, và chọn các vectơ đơn vị $\mathbf{a}$ và $\mathbf{b}$ sao cho $\mathbf{a}$, $\mathbf{b}$, $\mathbf{n}$ trực chuẩn và $\mathbf{a} \times \mathbf{b} = \mathbf{n}$. Hình tròn $D_\rho$ bán kính $\rho$ quanh $\mathbf{p}$ trong mặt phẳng trực giao với $\mathbf{n}$ là ảnh của $[0, \rho] \times [0, 2\pi]$ qua
$$ \mathbf{r}(s, \theta) = \mathbf{p} + s \cos\theta \, \mathbf{a} + s \sin\theta \, \mathbf{b} . $$

::: proposition prop:sg-curl-circulation (Rot như mật độ lưu số) {lean="none: chứng minh cần định lý Stokes cho một mảnh, mà thư viện này chưa phát biểu"}
Cho $\mathbf{F}$ thuộc lớp $C^1$ trên một tập mở $U$ chứa điểm $\mathbf{p}$, và cho $\mathbf{n}$, $D_\rho$ và $\mathbf{r}$ như trên. Cho $C_\rho$ là đường tròn biên của $D_\rho$, được chạy bởi $\theta \mapsto \mathbf{r}(\rho, \theta)$. Khi đó @eq:sg-curl-limit đúng.
:::

::: proof
Ở đây $\mathbf{r}_s \times \mathbf{r}_\theta = (\cos\theta \, \mathbf{a} + \sin\theta \, \mathbf{b}) \times s(-\sin\theta \, \mathbf{a} + \cos\theta \, \mathbf{b}) = s (\cos^2\theta + \sin^2\theta) \, \mathbf{a} \times \mathbf{b} = s \, \mathbf{n}$. Như trong @ex:sg-stokes-paraboloid, đường cong biên của $\mathbf{r}$ rút gọn thành $C_\rho$. Vậy @thm:stokes-patch cho
$$ \oint_{C_\rho} \mathbf{F} \cdot d\mathbf{r} = \int_0^{2\pi} \int_0^\rho g\big( \mathbf{r}(s, \theta) \big) \, s \, ds \, d\theta , \qquad g = \mathbf{n} \cdot \operatorname{curl} \mathbf{F} . $$
Cho $\varepsilon > 0$. Hàm $g$ liên tục, nên $\lvert g(\mathbf{x}) - g(\mathbf{p}) \rvert < \varepsilon$ trên $D_\rho$ khi $\rho$ nhỏ. Tích phân của $s$ trên $[0, \rho] \times [0, 2\pi]$ bằng $\pi \rho^2$. Vậy vế phải khác $\pi \rho^2 g(\mathbf{p})$ không quá $\pi \rho^2 \varepsilon$, và chia cho $\pi \rho^2$ ta được giới hạn.
:::

::: check chk:sg-stokes-patch
1. Kiểm chứng @thm:stokes-patch với $\mathbf{F} = (-y, x, 0)$ và nửa trên của mặt cầu đơn vị, với ánh xạ $\mathbf{r}(\varphi, \theta)$ của tọa độ cầu trên $[0, \pi/2] \times [0, 2\pi]$. Những cạnh nào của hình chữ nhật đóng góp vào tích phân đường?
2. Cho $\mathbf{r}(u, v) = (v, u, 0)$ trên $[0, 1]^2$. Tính $\mathbf{r}_u \times \mathbf{r}_v$ và chiều của đường cong biên. Kiểm tra quy tắc bàn tay phải.
:::
