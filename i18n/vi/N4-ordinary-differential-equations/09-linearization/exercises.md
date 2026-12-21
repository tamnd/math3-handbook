---
title: "Bài tập"
source: content/N4-ordinary-differential-equations/09-linearization/exercises.md
source_hash: "eac89a3a"
translator: agent
reviewed_by: ""
---

::: exercise exr:lzn-jacobians {level=1}
Tìm mọi điểm cân bằng của mỗi hệ, ma trận Jacobi tại mỗi điểm, và loại của tuyến tính hóa (@thm:lsys-classification).

1. $x' = y$, $y' = x - x^3$.
2. $x' = x(2 - x - y)$, $y' = y(x - 1)$.
3. $x' = y - x^2$, $y' = x - y$.
:::

::: exercise exr:lzn-damped-pendulum {level=1}
Với con lắc @eq:lzn-pendulum với $c \ge 0$, hãy tìm tuyến tính hóa tại mỗi điểm cân bằng $(k\pi, 0)$, $k \in \mathbb{Z}$, và loại của nó với $c = 0$, $0 < c < 2$, $c = 2$ và $c > 2$. Những điểm cân bằng nào là hyperbolic?
:::

::: exercise exr:lzn-hyperbolic {level=1}
Gốc tọa độ có phải là một điểm cân bằng hyperbolic không? Nếu phải, @thm:lzn-hartman-grobman nói gì về nó?

1. $x' = -x + y^2$, $y' = -2y + x^2$.
2. $x' = y$, $y' = -x^3 - y$.
3. $x' = x(1 - y)$, $y' = y(x - 1)$, tại điểm cân bằng $(1, 1)$ thay cho gốc tọa độ.
4. $x' = \sin(x + y)$, $y' = e^x - 1$.
:::

::: exercise exr:lzn-lotka-volterra {level=1}
Hệ vật săn mồi và con mồi Lotka-Volterra với các hằng số dương $a$, $b$, $c$, $d$ là $x' = x(a - b y)$, $y' = y(-c + d x)$.

1. Tìm hai điểm cân bằng trong góc phần tư đóng và các tuyến tính hóa của chúng.
2. Chứng tỏ rằng điểm cân bằng nằm bên trong góc phần tư không hyperbolic.
3. Chứng tỏ rằng $H(x, y) = d x - c \ln x + b y - a \ln y$ không đổi dọc theo các nghiệm trong góc phần tư mở. Chương 11 dùng $H$ để chứng tỏ rằng các quỹ đạo ở đó là các đường cong đóng.
:::

::: exercise exr:lzn-competition-rates {level=2}
Hai loài cạnh tranh theo $x' = x(1 - x - a y)$, $y' = y(1 - b x - y)$ với $a, b > 0$ và $ab \ne 1$.

1. Tìm các điểm cân bằng trên các trục và loại của chúng.
2. Chứng tỏ rằng có một điểm cân bằng $(x^*, y^*)$ bên trong góc phần tư đúng khi $1 - a$ và $1 - b$ cùng dấu với $1 - ab$, và tìm điểm đó.
3. Chứng tỏ rằng ma trận Jacobi của nó có vết $-(x^* + y^*)$ và định thức $x^* y^* (1 - ab)$.
4. Phân loại nó với $a = b = \frac12$ và với $a = b = 2$. Trong trường hợp nào hai loài có thể cùng chung sống?
:::

::: exercise exr:lzn-sir-threshold {level=2}
Xét mô hình SIR @eq:lzn-sir với $\rho = \gamma / \beta$ và điểm xuất phát $(S_0, I_0)$ với $S_0, I_0 > 0$.

1. Chứng tỏ rằng nếu $S_0 > \rho$, giá trị lớn nhất của $I$ là $I_{\max} = I_0 + S_0 - \rho \ln S_0 - \rho + \rho \ln \rho$.
2. Chứng tỏ rằng $I(t) \to 0$ và $S(t)$ dần tới một giới hạn $S_\infty > 0$, là nghiệm của $S_\infty - \rho \ln S_\infty = I_0 + S_0 - \rho \ln S_0$.
3. Với $\beta = 0.5$, $\gamma = 0.2$, $S_0 = 0.99$ và $I_0 = 0.01$, hãy tính $I_{\max}$ và $S_\infty$, giá trị sau bằng phương pháp Newton.
:::

::: exercise exr:lzn-stable-manifold {level=2}
Xét $x' = x$, $y' = -y + x^2$.

1. Giải hệ với $(x(0), y(0)) = (x_0, y_0)$.
2. Tìm tập ổn định và tập không ổn định của gốc tọa độ, và kiểm tra rằng chúng tiếp xúc với các đường thẳng vectơ riêng.
3. Tìm một liên hợp có dạng $\mathbf{h}(x, y) = (x, y + c x^2)$ giữa hệ và tuyến tính hóa của nó.
:::

::: exercise exr:lzn-hopf-polar {level=2}
1. Giải $r' = \mu r - r^3$ với $r(0) = r_0 > 0$ với $\mu > 0$. Gợi ý: $w = r^{-2}$ là nghiệm của một phương trình tuyến tính. Chứng tỏ rằng $r(t) \to \sqrt\mu$.
2. Với hệ dưới tới hạn $r' = \mu r + r^3$, $\theta' = 1$ với $\mu < 0$, hãy tìm quỹ đạo tuần hoàn, và chứng tỏ rằng các nghiệm bên trong nó dần tới $\mathbf{0}$ và các nghiệm bên ngoài nó không bị chặn.
3. Điều gì xảy ra trong hệ dưới tới hạn với $\mu > 0$?
:::

::: exercise exr:lzn-saddle-node {level=2}
Xét @eq:lzn-saddle-node tại $r = 0$, tức là $x' = -x^2$, $y' = -y$.

1. Giải hệ.
2. Tìm tập ổn định của $\mathbf{0}$, và chứng tỏ rằng một số nghiệm xuất phát gần $\mathbf{0}$ tùy ý không bị chặn.
3. Vẽ chân dung pha, và so sánh nó với các chân dung pha với $r < 0$ và $r > 0$.
:::

::: exercise exr:lzn-flow-derivative {level=2}
Với @eq:lzn-quadratic-saddle, hãy tính $D\varphi_t(\boldsymbol{\xi})$ với mọi $\boldsymbol{\xi} = (x_0, y_0)$ từ công thức nghiệm. Kiểm tra rằng nó bằng $e^{tA}$ tại $\boldsymbol{\xi} = \mathbf{0}$, và tại $\boldsymbol{\xi} = (1, 0)$ nó là nghiệm của phương trình biến phân $X' = D\mathbf{f}(\varphi_t(\boldsymbol{\xi})) X$ với $X(0) = I$.
:::

::: exercise exr:lzn-compute {level=2 compute=true}
Lập trình @alg:lzn-unstable-manifold, hoặc dùng gói Go `manifold`, cho phương trình Duffing tắt dần $x' = y$, $y' = x - x^3 - \delta y$ với $\delta = 0.1$.

1. Tìm các trị riêng và các vectơ riêng đơn vị tại điểm yên ngựa $\mathbf{0}$.
2. Tính nhánh của đa tạp không ổn định đi ra về bên phải. Tìm hai điểm quay đầu đầu tiên của nó theo $x$ và giá trị của $H = \frac12 y^2 - \frac12 x^2 + \frac14 x^4$ tại điểm thứ nhất, và điểm cuối của nó.
3. Tính nhánh của đa tạp ổn định đi vào từ phía bên trái, bắt đầu tại $-\varepsilon \mathbf{v}_s$ và tích phân ngược thời gian. Tìm ba giao điểm đầu tiên của nó với trục $y = 0$.
4. Kiểm tra chương trình của bạn với $\delta = 0$, khi đó nhánh không ổn định bên phải tới được $x = \sqrt 2$.
:::

::: exercise exr:lzn-lean {level=2 lean=true}
Trường con lắc không có tắt dần là $\mathbf{f}(x_1, x_2) = (x_2, -\sin x_1)$. Hãy chứng minh trong Lean, với `HasFDerivAt` và `fderiv`, rằng đạo hàm của nó tại $(0, 0)$ là ánh xạ tuyến tính $(y_1, y_2) \mapsto (y_2, -y_1)$, ánh xạ có ma trận $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$.
:::

::: lean exr:lzn-lean
:::

::: exercise exr:lzn-quadratic-form {level=3}
Giả sử mọi trị riêng của ma trận thực $A$ có phần thực âm.

1. Chứng tỏ rằng $P = \int_0^\infty e^{t A^\mathsf{T}} e^{tA} \, dt$ hội tụ, đối xứng và xác định dương, và $A^\mathsf{T} P + P A = -I$.
2. Cho $\mathbf{f}(\mathbf{p} + \mathbf{y}) = A\mathbf{y} + \mathbf{r}(\mathbf{y})$ như trong @eq:lzn-remainder, và $V(\mathbf{y}) = \mathbf{y}^\mathsf{T} P \mathbf{y}$. Chứng tỏ rằng $\frac{d}{dt} V(\mathbf{y}(t)) \le -\frac12 |\mathbf{y}(t)|^2$ dọc theo các nghiệm với $|\mathbf{y}|$ nhỏ, và suy ra @thm:lzn-attracting với một tốc độ $\mu > 0$ nào đó.
3. Tìm $P$ với $A = \begin{pmatrix} -1 & 4 \\ 0 & -1 \end{pmatrix}$ bằng cách giải $A^\mathsf{T} P + P A = -I$.
:::

::: exercise exr:lzn-unstable-not-stable {level=3}
Cho $\mathbf{p}$ là một điểm cân bằng, và giả sử $A = D\mathbf{f}(\mathbf{p})$ có một trị riêng với phần thực dương. Chứng tỏ rằng có một $\delta > 0$ sao cho mọi lân cận của $\mathbf{p}$ chứa một điểm mà nghiệm của nó rời quả cầu bán kính $\delta$ tâm $\mathbf{p}$. Gợi ý: viết $\mathbb{R}^n = E_+ \oplus E_-$, trong đó $E_+$ ứng với các trị riêng có phần thực dương (@thm:jor-decomposition), dùng các tích trong thích nghi trên cả hai phần, và khảo sát $V = |\mathbf{u}|_*^2 - |\mathbf{v}|_*^2$ với $\mathbf{y} = \mathbf{u} + \mathbf{v}$.
:::

::: exercise exr:lzn-sinks-conjugate {level=3}
Cho $B = \begin{pmatrix} -1 & -4 \\ 4 & -1 \end{pmatrix}$, và cho $R(\theta)$ là phép quay góc $\theta$.

1. Chứng tỏ rằng $e^{tB} = e^{-t} R(4t)$.
2. Chứng tỏ rằng $\mathbf{h}(\mathbf{y}) = R(-4 \ln |\mathbf{y}|) \mathbf{y}$ với $\mathbf{y} \ne \mathbf{0}$, $\mathbf{h}(\mathbf{0}) = \mathbf{0}$, là một phép đồng phôi của $\mathbb{R}^2$ với $\mathbf{h}(e^{-t}\mathbf{y}) = e^{tB} \mathbf{h}(\mathbf{y})$. Vậy điểm nút ổn định $\mathbf{y}' = -\mathbf{y}$ và điểm tiêu ổn định $\mathbf{y}' = B\mathbf{y}$ là liên hợp tôpô.
3. Chứng tỏ rằng $\mathbf{h}$ không khả vi tại $\mathbf{0}$.
:::

::: exercise exr:lzn-unstable-manifold {level=3}
Xét $x' = -x + y^2$, $y' = y$.

1. Tìm tập không ổn định và tập ổn định của gốc tọa độ.
2. Đảo ngược thời gian và đổi tên $x$ và $y$ cho nhau. Chứng tỏ rằng hệ mới có dạng @eq:lzn-planar-saddle, và tập ổn định của nó là tập không ổn định của hệ cũ với các tọa độ đổi chỗ cho nhau. Vì sao @prop:lzn-planar-saddle không áp dụng trực tiếp được, và phép cắt nào làm cho nó áp dụng được?
3. Tìm một liên hợp trơn với tuyến tính hóa.
:::

::: exercise exr:lzn-hartman-paper {level=4 source=hartman1960}
Bài báo của Hartman [@hartman1960] chứng minh định lý mà ngày nay mang tên ông cùng với tên Grobman. Trước hết bài báo chứng minh một bổ đề về các ánh xạ $\mathbf{x} \mapsto A\mathbf{x} + \mathbf{F}(\mathbf{x})$ của $\mathbb{R}^n$, với một ma trận $A$ không có trị riêng nào có môđun $1$ và một nhiễu $\mathbf{F}$ có hằng số Lipschitz nhỏ, rồi chuyển sang các phương trình vi phân.

1. Đọc bổ đề, và liệt kê các giả thiết của nó về $A$ và $\mathbf{F}$. Chứng tỏ rằng nếu $\mathbf{y}' = A\mathbf{y}$ là hyperbolic, thì $e^{A}$ không có trị riêng nào có môđun $1$.
2. Giải thích cách một phép cắt như trong @sec:lzn-stable-manifold biến ánh xạ thời gian $1$ của $\mathbf{x}' = A\mathbf{x} + \mathbf{r}(\mathbf{x})$ thành một ánh xạ mà bổ đề áp dụng được.
3. Cho $\varphi_t$ là một dòng trên $\mathbb{R}^n$, và cho $\mathbf{h}$ là một phép đồng phôi với $\mathbf{h} \circ \varphi_1 = e^{A} \circ \mathbf{h}$. Chứng tỏ rằng $\mathbf{H}(\mathbf{x}) = \int_0^1 e^{-sA} \mathbf{h}(\varphi_s(\mathbf{x})) \, ds$ thỏa mãn $\mathbf{H} \circ \varphi_t = e^{tA} \circ \mathbf{H}$ với mọi $t$. Nếu liên hợp có dạng $I + \mathbf{u}$ với một $\mathbf{u}$ liên tục bị chặn là duy nhất, hãy chứng tỏ rằng $\mathbf{H} = \mathbf{h}$.
4. Liên hợp của @eq:lzn-quadratic-saddle với tuyến tính hóa của nó là trơn, liên hợp của @exr:lzn-sinks-conjugate thì không. Có thể thay liên hợp sau bằng một liên hợp trơn không?
:::

::: exercise exr:lzn-kermack-paper {level=4 source=kermack1927}
Kermack và McKendrick [@kermack1927] viết $x$, $y$ và $z$ cho số người dễ nhiễm, đang nhiễm và đã loại ra, với tốc độ lây nhiễm $\kappa$ và tốc độ loại ra $l$.

1. Tìm các phương trình của họ cho $\frac{dx}{dt}$, $\frac{dy}{dt}$ và $\frac{dz}{dt}$ trong trường hợp các tốc độ không đổi, và liên hệ chúng với @eq:lzn-sir. Mật độ ngưỡng của họ là gì, theo ký hiệu $\rho$ của @ex:lzn-sir?
2. Họ chứng tỏ rằng nếu mật độ ban đầu vượt quá ngưỡng một lượng nhỏ $n$, thì dịch bệnh làm nó giảm xuống dưới ngưỡng khoảng cùng lượng đó. Hãy suy ra điều này từ phương trình cho $S_\infty$ trong @exr:lzn-sir-threshold, với $I_0 \to 0$ và $n = S_0 - \rho$ nhỏ.
3. Họ khớp số ca tử vong mỗi tuần trong trận dịch hạch ở Bombay năm 1905-06 bằng $\frac{dz}{dt} = 890 \operatorname{sech}^2(0.2 t - 3.4)$. Hãy tính tổng số ca tử vong được dự đoán kể từ $t = 0$.
:::
