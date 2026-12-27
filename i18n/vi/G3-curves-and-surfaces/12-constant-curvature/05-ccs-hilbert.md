---
title: "Định lý Hilbert"
source: content/G3-curves-and-surfaces/12-constant-curvature/05-ccs-hilbert.md
source_hash: "a6f1021e"
translator: agent
reviewed_by: ""
---

Các mặt có $K = -1$ của @sec:ccs-revolution đều có cạnh. Hilbert chứng minh vào năm 1901 rằng điều này luôn xảy ra [@hilbert1901]: mặt phẳng hyperbolic, vốn không có cạnh, không phải là một mặt trong không gian. Đây là **định lý Hilbert**. Mục này định nghĩa các mặt đầy đủ. Nó chứng tỏ rằng các đường tiệm cận của một mặt có $K = -1$ tạo thành một lưới các hình thoi mà góc của chúng là nghiệm của phương trình sine-Gordon. Sau đó nó chứng minh định lý từ một cận trên cho diện tích của các hình thoi. Hai sự kiện về mặt đầy đủ được phát biểu mà không chứng minh.

## Mặt đầy đủ

::: definition def:ccs-complete (Mặt đầy đủ)
Một mặt chính quy liên thông $S$, hoặc một mặt trừu tượng liên thông, là một **mặt đầy đủ** khi mỗi đường trắc địa tốc độ đơn vị $\gamma \colon (a, b) \to S$ là thu hẹp của một đường trắc địa xác định trên toàn $\mathbb{R}$.
:::

::: lean def:ccs-complete
:::

Mặt phẳng, mặt cầu và mặt trụ là đầy đủ, và mặt phẳng hyperbolic cũng vậy, theo @thm:ccs-hyperbolic-geodesics. Mặt phẳng bỏ đi gốc tọa độ không đầy đủ: đường trắc địa $t \mapsto (t, 0)$, $t < 0$, không thể kéo dài qua $t = 0$. Mặt giả cầu không đầy đủ, vì một kinh tuyến chạm tới cạnh sau một độ dài hữu hạn. [Khoảng cách nội tại]{.idx} $d(p, q)$ giữa hai điểm của một mặt liên thông là cận dưới đúng của độ dài các đường cong chính quy từng khúc trên $S$ từ $p$ tới $q$. Nó biến $S$ thành một không gian mêtric.

::: theorem thm:ccs-hopf-rinow (Hopf và Rinow)
Với một mặt chính quy hoặc trừu tượng liên thông $S$ các điều sau là tương đương.

1. $S$ là đầy đủ.
2. $S$ với khoảng cách nội tại là một không gian mêtric đầy đủ.
3. Với một điểm $p$ nào đó, $\exp_p$ được xác định trên toàn $T_pS$.
4. Mỗi tập đóng và bị chặn của $(S, d)$ là compact.

Khi chúng đúng, hai điểm bất kỳ $p$ và $q$ của $S$ được nối bởi một đường trắc địa có độ dài $d(p, q)$.
:::

Ta không chứng minh định lý [@docarmo2016, Section 5-3]. Nó cho một lớp ví dụ rộng. Một mặt chính quy $S$ là một tập con đóng của $\mathbb{R}^3$ thì đầy đủ. Thật vậy, $\lVert p - q \rVert \le d(p, q)$, nên một dãy Cauchy theo $d$ là một dãy Cauchy trong $\mathbb{R}^3$. Nó hội tụ tới một điểm của $S$, vì $S$ đóng, và gần điểm này $d$ và khoảng cách của $\mathbb{R}^3$ cho cùng các dãy hội tụ. Vậy mỗi mặt compact, mỗi đồ thị trên toàn mặt phẳng và mỗi tập mức của một giá trị chính quy là đầy đủ.

Sự kiện thứ hai liên quan tới ánh xạ mũ khi $K \le 0$. Trên mặt cầu, $\exp_p$ biến đường tròn bán kính $\pi$ trong $T_pS$ thành điểm đối cực của $p$, nên nó không phải là một vi phôi địa phương ở đó. Khi $K \le 0$ các đường trắc địa xuất phát từ $p$ không bao giờ hội tụ lại theo cách này.

::: theorem thm:ccs-hadamard (Ánh xạ mũ khi $K \le 0$)
Cho $S$ là một mặt đầy đủ có $K \le 0$, và cho $p \in S$. Khi đó $\exp_p \colon T_pS \to S$ là một vi phôi địa phương tại mỗi điểm của $T_pS$.
:::

Ta cũng không chứng minh điều này [@docarmo2016, Section 5-6]. Chứng minh cho thấy $\sqrt{G}$ trong tọa độ cực không bao giờ triệt tiêu với $\rho > 0$, theo @eq:ccs-jacobi và $K \le 0$. Hadamard chứng minh nhiều hơn: $\exp_p$ là một ánh xạ phủ, và là một vi phôi khi $S$ đơn liên.

## Lưới tiệm cận

Tại một điểm có $K < 0$ có hai phương tiệm cận (@def:gmap-asymptotic), và theo @lem:ccs-special-charts có một bản đồ mà các đường tọa độ là các đường tiệm cận. Trên một mặt có $K = -1$ bản đồ này có một tính chất mà một tấm vải dệt cũng có.

::: definition def:ccs-chebyshev-net (Lưới Chebyshev)
Các đường tọa độ của một bản đồ $\mathbf{x}$ tạo thành một **lưới Chebyshev** khi $E_v = 0$ và $G_u = 0$.
:::

::: lean def:ccs-chebyshev-net
:::

Độ dài của đường tọa độ từ $\mathbf{x}(u_1, v)$ tới $\mathbf{x}(u_2, v)$ là $\int_{u_1}^{u_2} \sqrt{E}\,du$, và trong một lưới Chebyshev nó không phụ thuộc vào $v$. Vậy các cạnh đối của mỗi tứ giác tọa độ có cùng độ dài, như trong một tấm lưới đánh cá hay một tấm vải có các sợi không co giãn. Các tham số mới $\bar u = \int \sqrt{E}\,du$ và $\bar v = \int \sqrt{G}\,dv$ đo độ dài cung trên các đường tọa độ. Theo các tham số đó
$$ E = G = 1 , \qquad F = \cos\theta , \qquad EG - F^2 = \sin^2\theta , $$ {#eq:ccs-chebyshev-metric}
trong đó $0 < \theta < \pi$ là góc giữa các đường tọa độ. Tấm vải trên một mặt cong giữ nguyên độ dài các sợi của nó và thay đổi các góc giữa chúng. Chebyshev nghiên cứu các lưới như vậy vào năm 1878 cho việc cắt may quần áo [@chebyshev1878].

::: theorem thm:ccs-chebyshev (Các đường tiệm cận tạo thành một lưới Chebyshev)
Cho $S$ có $K = -1$. Khi đó gần mỗi điểm của $S$ có một bản đồ với các hệ số @eq:ccs-chebyshev-metric, mà các đường tọa độ là các đường tiệm cận, với $e = g = 0$ và $f = \sin\theta$ đối với một trong hai pháp tuyến đơn vị.
:::

::: proof
Lấy một bản đồ với $e = g = 0$ như trong @lem:ccs-special-charts, và đặt $D = EG - F^2$. Khi đó $-1 = K = -f^2/D$, nên $f^2 = D$. Dấu của $f$ không đổi trên một bản đồ liên thông, và ta chọn pháp tuyến với $f = \sqrt{D}$.

Trước hết, $(\log\sqrt{D})_u = \Gamma^1_{11} + \Gamma^2_{12}$ và $(\log\sqrt{D})_v = \Gamma^1_{12} + \Gamma^2_{22}$. Đặt $\mathbf{n} = \mathbf{x}_u \times \mathbf{x}_v$, nên $\lVert \mathbf{n} \rVert^2 = D$. Trong $\mathbf{n}_u = \mathbf{x}_{uu} \times \mathbf{x}_v + \mathbf{x}_u \times \mathbf{x}_{uv}$, viết $\mathbf{x}_{uu} = \Gamma^1_{11}\mathbf{x}_u + \Gamma^2_{11}\mathbf{x}_v + e\mathbf{N}$ và $\mathbf{x}_{uv} = \Gamma^1_{12}\mathbf{x}_u + \Gamma^2_{12}\mathbf{x}_v + f\mathbf{N}$. Các số hạng chứa $\mathbf{N}$ tiếp xúc với $S$, nên chúng trực giao với $\mathbf{n}$, và $\mathbf{n}_u \cdot \mathbf{n} = (\Gamma^1_{11} + \Gamma^2_{12})D$. Vậy $D_u = 2(\Gamma^1_{11} + \Gamma^2_{12})D$, và đạo hàm theo $v$ cũng tương tự.

Các phương trình Codazzi-Mainardi (@thm:egr-codazzi) là
$$ e_v - f_u = e\Gamma^1_{12} + f(\Gamma^2_{12} - \Gamma^1_{11}) - g\Gamma^2_{11} , \qquad f_v - g_u = e\Gamma^1_{22} + f(\Gamma^2_{22} - \Gamma^1_{12}) - g\Gamma^2_{12} . $$
Với $e = g = 0$ và $f = \sqrt{D} > 0$ chúng trở thành
$$ -\frac{f_u}{f} = \Gamma^2_{12} - \Gamma^1_{11} , \qquad \frac{f_v}{f} = \Gamma^2_{22} - \Gamma^1_{12} . $$
Theo bước đầu tiên, $f_u/f = \Gamma^1_{11} + \Gamma^2_{12}$ và $f_v/f = \Gamma^1_{12} + \Gamma^2_{22}$. Cộng cặp thứ nhất và trừ cặp thứ hai. Điều này cho $\Gamma^2_{12} = 0$ và $\Gamma^1_{12} = 0$. Vậy $\mathbf{x}_{uv} = f\mathbf{N}$ vuông góc với $S$, và $E_v = 2\mathbf{x}_u \cdot \mathbf{x}_{uv} = 0$ và $G_u = 2\mathbf{x}_v \cdot \mathbf{x}_{uv} = 0$. Các tham số mới $\bar u$ và $\bar v$ cho @eq:ccs-chebyshev-metric. Chúng nhân $\mathbf{x}_u$ và $\mathbf{x}_v$ với các hệ số dương, nên các đường tọa độ vẫn là đường tiệm cận, $e = g = 0$, và $f^2 = D = \sin^2\theta$ với $f > 0$.
:::

## Phương trình sine-Gordon

::: theorem thm:ccs-sine-gordon (Phương trình sine-Gordon)
Trong một bản đồ với các hệ số @eq:ccs-chebyshev-metric,
$$ K = -\frac{\theta_{uv}}{\sin\theta} . $$
Vậy góc $\theta$ của bản đồ của @thm:ccs-chebyshev là nghiệm của **phương trình sine-Gordon**
$$ \theta_{uv} = \sin\theta . $$ {#eq:ccs-sine-gordon}
:::

::: proof
Ta dùng công thức Brioschi (@thm:egr-brioschi). Vì $E$ và $G$ là hằng, mọi đạo hàm của chúng triệt tiêu. Đặt $c = \cos\theta$ và $s = \sin\theta$. Khi đó $F_u = -s\,\theta_u$, $F_v = -s\,\theta_v$ và $F_{uv} = -c\,\theta_u\theta_v - s\,\theta_{uv}$. Định thức thứ hai của công thức có hàng đầu $(0, E_v/2, G_u/2) = (0, 0, 0)$, nên nó bằng $0$. Định thức thứ nhất là
$$ \begin{vmatrix} F_{uv} & 0 & F_u \\ F_v & 1 & c \\ 0 & c & 1 \end{vmatrix} = F_{uv}(1 - c^2) + F_u\,c\,F_v = -s^3\theta_{uv} - c\,s^2\theta_u\theta_v + c\,s^2\theta_u\theta_v = -s^3\theta_{uv} . $$
Chia cho $(EG - F^2)^2 = s^4$.
:::

::: lean thm:ccs-sine-gordon
:::

Theo các biến $x = u + v$ và $t = u - v$ phương trình trở thành $\theta_{xx} - \theta_{tt} = \sin\theta$. Với $\theta$ thay cho $\sin\theta$ nó sẽ là phương trình Klein-Gordon của vật lý, và cái tên là một cách chơi chữ dựa trên điều này. Phương trình mô tả, chẳng hạn, một dãy con lắc trên một sợi dây bị xoắn.

Điều ngược lại cũng đúng. Cho $\theta$ là nghiệm của @eq:ccs-sine-gordon với $0 < \theta < \pi$ trên một tập mở đơn liên. Lấy @eq:ccs-chebyshev-metric với $e = g = 0$ và $f = \sin\theta$. Phương trình Gauss đúng, vì cả hai vế bằng $-1$, và các phương trình Codazzi-Mainardi đúng theo phép tính trong chứng minh của @thm:ccs-chebyshev, đọc theo chiều ngược lại. Khi đó định lý Bonnet (@thm:egr-bonnet) cho một mặt có các hệ số này, và độ cong của nó là $-1$. Vậy các mặt có $K = -1$ và các nghiệm của phương trình sine-Gordon với $0 < \theta < \pi$ tương ứng với nhau, sai khác các phép dời hình.

::: example ex:ccs-kink (Nghiệm kink và mặt giả cầu)
Đặt $w = u + v$ và $\theta = 4\arctan e^w$. Với $t = \tan(\theta/4) = e^w$, các công thức góc chia đôi cho $\sin(\theta/2) = 2t/(1 + t^2) = \operatorname{sech} w$ và $\cos(\theta/2) = (1 - t^2)/(1 + t^2) = -\tanh w$. Vậy
$$ \sin\theta = 2\sin\frac{\theta}{2}\cos\frac{\theta}{2} = -2\operatorname{sech} w\tanh w = \frac{d}{dw}\big( 2\operatorname{sech} w \big) = \frac{d^2\theta}{dw^2} = \theta_{uv} . $$
Vậy $\theta$ là nghiệm của @eq:ccs-sine-gordon, và $0 < \theta < \pi$ trên nửa mặt phẳng $w < 0$. Trên đường thẳng $w = 0$ nó đạt tới $\pi$. Mặt của nghiệm này là mặt giả cầu, và đường thẳng $w = 0$ đi tới cạnh của nó (@exr:ccs-pseudosphere-net).
:::

@fig:ccs-chebyshev cho thấy các đường tiệm cận của mặt giả cầu.

::: figure fig:ccs-chebyshev {fig=g3-ccs-chebyshev width=1.0}
Trái: hai họ đường tiệm cận trên mặt giả cầu, với một tứ giác của lưới được tô bóng. Phải: cùng lưới đó trong hình nửa mặt phẳng của @ex:ccs-pseudosphere-map, nơi các đường cong là $u = c \pm \operatorname{arcosh} v$. Các cạnh đối của mỗi tứ giác có cùng độ dài.
:::

## Diện tích của một tứ giác

::: proposition prop:ccs-net-area (Các tứ giác của lưới) {lean="none: Lean chỉ chứng minh rằng phần tử diện tích là sin của góc và rằng bốn góc cho một tổng nhỏ hơn 2 pi, chứ không chứng minh công thức diện tích của tứ giác"}
Cho $\mathbf{x}$ là một bản đồ như trong @thm:ccs-chebyshev, và cho $R = [u_1, u_2] \times [v_1, v_2]$ nằm trong miền xác định của nó. Khi đó diện tích của $\mathbf{x}(R)$ là
$$ A = \theta(u_2, v_2) - \theta(u_1, v_2) - \theta(u_2, v_1) + \theta(u_1, v_1) , $$
và $A < 2\pi$.
:::

::: proof
Phần tử diện tích là $\sqrt{EG - F^2} = \sin\theta = \theta_{uv}$, theo @eq:ccs-sine-gordon. Vậy
$$ A = \int_{v_1}^{v_2} \int_{u_1}^{u_2} \theta_{uv}\,du\,dv = \int_{v_1}^{v_2} \big( \theta_v(u_2, v) - \theta_v(u_1, v) \big)\,dv , $$
chính là tổng đã cho. Mỗi giá trị của $\theta$ nằm trong $(0, \pi)$, nên $\theta(u_2, v_2) + \theta(u_1, v_1) < 2\pi$ và $\theta(u_1, v_2) + \theta(u_2, v_1) > 0$. Vậy $A < 2\pi$.
:::

Cận này không phụ thuộc vào kích thước của $R$. Một hình vuông lớn của lưới có diện tích nhỏ hơn $2\pi$, trong khi một đĩa bán kính $r$ trong mặt phẳng hyperbolic có diện tích $2\pi(\cosh r - 1)$, theo @eq:ccs-polar-metric. @fig:ccs-net-area so sánh hai diện tích này. Chứng minh của Hilbert biến điều này thành một mâu thuẫn.

::: figure fig:ccs-net-area {fig=g3-ccs-net-area width=0.8}
Diện tích của hình vuông $[-L, 0]^2$ của lưới của nghiệm kink, $\pi - 8\arctan e^{-L} + 4\arctan e^{-2L}$, luôn nhỏ hơn $\pi$ và nhỏ hơn cận $2\pi$ của @prop:ccs-net-area. Diện tích $2\pi(\cosh r - 1)$ của một đĩa hyperbolic bán kính $r$ vượt quá $2\pi$ tại $r = \operatorname{arcosh} 2 \approx 1.32$.
:::

## Định lý

Chứng minh cần thêm một sự kiện, mà ta phát biểu. Nó nói rằng các đường tiệm cận của một mặt phẳng đầy đủ có $K = -1$ trong không gian tạo thành một bản đồ toàn cục.

::: lemma lem:ccs-global-net (Lưới tiệm cận toàn cục)
Cho $S'$ là mặt phẳng $\mathbb{R}^2$ với một mêtric đầy đủ có độ cong $-1$, và cho $\boldsymbol{\psi} \colon S' \to \mathbb{R}^3$ là trơn và là một phép đẳng cự địa phương lên ảnh của nó gần mỗi điểm. Khi đó có một vi phôi $\mathbf{x} \colon \mathbb{R}^2 \to S'$ sao cho $\boldsymbol{\psi} \circ \mathbf{x}$ có các hệ số @eq:ccs-chebyshev-metric và $e = g = 0$.
:::

Ý tưởng của chứng minh là xuất phát từ một điểm, chạy dọc theo một đường tiệm cận một độ dài $u$, rồi dọc theo đường tiệm cận kia một độ dài $v$. Tính chất Chebyshev và tính đầy đủ làm cho đây là một vi phôi địa phương được xác định tốt của $\mathbb{R}^2$, và một lập luận về phủ cho thấy nó là một đối một [@docarmo2016, Section 5-11].

::: theorem thm:ccs-hilbert (Hilbert)
Không có mặt chính quy đầy đủ nào trong $\mathbb{R}^3$ có độ cong hằng $K = -1$.
:::

::: proof
Giả sử $S$ là một mặt như vậy, và cho $p \in S$.

*Bước 1.* Theo @thm:ccs-hadamard, $\exp_p \colon T_pS \to S$ là một vi phôi địa phương. Cho mặt phẳng $T_pS$ dạng cơ bản thứ nhất $\langle \mathbf{a}, \mathbf{b} \rangle_q = \langle d(\exp_p)_q\mathbf{a}, d(\exp_p)_q\mathbf{b} \rangle$, và gọi mặt trừu tượng này là $S'$. Khi đó $\exp_p$ là một phép đẳng cự địa phương từ $S'$ vào $S$, nên $S'$ có $K = -1$ theo Theorema Egregium. Các đường thẳng $t \mapsto t\mathbf{w}$ qua $\mathbf{0}$ được biến thành các đường trắc địa của $S$, nên chúng là các đường trắc địa của $S'$, xác định với mọi $t$. Theo @thm:ccs-hopf-rinow, phần 3, $S'$ là đầy đủ.

*Bước 2.* Ánh xạ mũ của $S'$ tại $\mathbf{0}$ là ánh xạ đồng nhất của mặt phẳng, nên tọa độ cực trên $T_pS$ là tọa độ cực trắc địa của $S'$ với mọi $\rho > 0$. Theo @eq:ccs-polar-metric, $\sqrt{G} = \sinh\rho$, và đĩa $\rho < r$ có diện tích
$$ \int_0^{2\pi} \int_0^r \sinh\rho\,d\rho\,d\theta = 2\pi(\cosh r - 1) . $$
Diện tích này lớn hơn $2\pi$ khi $r > \operatorname{arcosh} 2$.

*Bước 3.* Ánh xạ $\boldsymbol{\psi} = \exp_p \colon S' \to S \subseteq \mathbb{R}^3$ thỏa mãn các giả thiết của @lem:ccs-global-net. Vậy có một vi phôi $\mathbf{x} \colon \mathbb{R}^2 \to S'$ mà góc $\theta$ của nó thỏa mãn @eq:ccs-sine-gordon với $0 < \theta < \pi$ trên toàn $\mathbb{R}^2$.

*Bước 4.* Cho $r > \operatorname{arcosh} 2$. Đĩa đóng $\rho \le r$ là compact, nên nghịch ảnh của nó qua $\mathbf{x}$ là compact và nằm trong một hình vuông $R = [-n, n]^2$. Khi đó diện tích của $\mathbf{x}(R)$ lớn hơn $2\pi$, trái với @prop:ccs-net-area.
:::

Chứng minh chỉ dùng $S$ thông qua ánh xạ $\boldsymbol{\psi}$ của Bước 3. Vậy không có ánh xạ nào từ toàn bộ mặt phẳng hyperbolic vào $\mathbb{R}^3$ bảo toàn dạng cơ bản thứ nhất, nếu ánh xạ đủ trơn để có độ cong. Mỗi mặt có $K = -1$ trong không gian là không đầy đủ, và mặt giả cầu cùng các mặt của @fig:ccs-sine-gordon cho thấy nó hỏng ở đâu. Góc của lưới đạt tới $0$ hoặc $\pi$ trên một đường cong, và ở đó mặt có một cạnh.

## Dựng mặt bằng máy tính

Theo chiều ngược lại của @thm:ccs-sine-gordon, một nghiệm của @eq:ccs-sine-gordon cho một mặt có $K = -1$. Phương trình xác định $\theta$ trên một hình chữ nhật từ các giá trị của nó trên hai cạnh, $\theta(u, v_0)$ và $\theta(u_0, v)$, đây là một bài toán Goursat. Một lưới với bước $h$ khép mỗi ô từ ba trong bốn góc của nó.

::: algorithm alg:ccs-goursat (Phương trình sine-Gordon trên một lưới)
Đầu vào: các giá trị $a_i = \theta(u_0 + ih, v_0)$ và $b_j = \theta(u_0, v_0 + jh)$ với $0 \le i, j \le n$, với $a_0 = b_0$.

1. Đặt $\theta_{i0} = a_i$ và $\theta_{0j} = b_j$.
2. Với $i$ và $j$ từ $0$ tới $n - 1$, tìm $\theta_{i+1, j+1}$ từ $\theta_{i+1, j+1} = \theta_{i+1, j} + \theta_{i, j+1} - \theta_{ij} + h^2\sin m$, trong đó $m$ là trung bình của bốn góc. Giải phương trình này bằng ba bước lặp điểm bất động.
3. Trả về lưới $\theta_{ij}$.
:::

::: lean alg:ccs-goursat
:::

Vế trái trừ vế phải, chia cho $h^2$, là một tỉ sai phân của $\theta_{uv} - \sin\theta$ tại tâm của ô, nên sai số của lược đồ có cấp $h^2$.

```go file=examples/G3/sinegordon/sinegordon.go region=goursat
// Goursat solves theta_uv = sin theta on the grid of (n+1) x (n+1) points (u0 + i h, v0 + j h), from the
// values a[i] = theta(u0 + i h, v0) and b[j] = theta(u0, v0 + j h), with a[0] = b[0]. Each cell is closed by
// t = theta(i+1, j) + theta(i, j+1) - theta(i, j) + h^2 sin m, where m is the mean of the four corners of the
// cell; three fixed-point steps solve this for the new corner t. The error is of order h^2.
func Goursat(a, b []float64, h float64) [][]float64 {
    n := len(a) - 1
    th := make([][]float64, n+1)
    for i := range th {
        th[i] = make([]float64, n+1)
        th[i][0] = a[i]
    }
    for j := 0; j <= n; j++ {
        th[0][j] = b[j]
    }
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            base := th[i+1][j] + th[i][j+1] - th[i][j]
            t := base
            for k := 0; k < 3; k++ {
                m := (th[i][j] + th[i+1][j] + th[i][j+1] + t) / 4
                t = base + h*h*math.Sin(m)
            }
            th[i+1][j+1] = t
        }
    }
    return th
}
```

Mặt được dựng từ hệ khung $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$ dọc theo lưới. Với @eq:ccs-chebyshev-metric, $e = g = 0$ và $f = \sin\theta$, các ký hiệu Christoffel là $\Gamma^1_{11} = \theta_u\cot\theta$, $\Gamma^2_{11} = -\theta_u/\sin\theta$, $\Gamma^1_{22} = -\theta_v/\sin\theta$, $\Gamma^2_{22} = \theta_v\cot\theta$, và $\Gamma^1_{12} = \Gamma^2_{12} = 0$. Các phương trình Gauss và Weingarten trở thành
$$ \mathbf{x}_{uu} = \theta_u\Big( \cot\theta\,\mathbf{x}_u - \frac{\mathbf{x}_v}{\sin\theta} \Big) , \quad \mathbf{x}_{uv} = \sin\theta\,\mathbf{N} , \quad \mathbf{N}_u = \cot\theta\,\mathbf{x}_u - \frac{\mathbf{x}_v}{\sin\theta} , $$ {#eq:ccs-frame}
và tương tự khi đổi chỗ $u$ với $v$ và $\mathbf{x}_u$ với $\mathbf{x}_v$.

::: algorithm alg:ccs-surface (Mặt của một nghiệm của phương trình sine-Gordon)
Đầu vào: một lưới $\theta_{ij}$ với bước $h$ và $0 < \theta_{ij} < \pi$.

1. Tại góc, xuất phát từ $\mathbf{x} = \mathbf{0}$, $\mathbf{x}_u = \mathbf{e}_1$, $\mathbf{x}_v = (\cos\theta_{00}, \sin\theta_{00}, 0)$ và $\mathbf{N} = \mathbf{e}_3$.
2. Lấy tích phân hệ khung dọc theo hàng đầu tiên theo @eq:ccs-frame bằng phương pháp điểm giữa, với $\theta$ và $\theta_u$ tại điểm giữa của mỗi bước lấy từ lưới.
3. Từ mỗi điểm của hàng đầu tiên, lấy tích phân hệ khung lên theo cột theo $v$ theo cùng cách.
4. Trả về các điểm $\mathbf{x}_{ij}$.
:::

::: lean alg:ccs-surface
:::

```go file=examples/G3/sinegordon/sinegordon.go region=surface
// Surface builds the points x(u0 + i h, v0 + j h) of a surface whose coordinate curves are asymptotic curves
// parametrized by arc length at the angle th[i][j], with 0 < th < pi. It starts from the frame x = 0,
// x_u = e1, x_v = (cos t, sin t, 0), N = e3 at the corner, integrates the frame along the first row in u and
// then up each column in v, by the midpoint method with the angle and its derivative at the middle of each
// step taken from the grid.
func Surface(th [][]float64, h float64) [][]Vec {
    n := len(th) - 1
    t0 := th[0][0]
    start := frame{Vec{}, Vec{1, 0, 0}, Vec{math.Cos(t0), math.Sin(t0), 0}, Vec{0, 0, 1}}
    x := make([][]Vec, n+1)
    row := make([]frame, n+1)
    row[0] = start
    for i := 0; i < n; i++ {
        tm, tu := (th[i][0]+th[i+1][0])/2, (th[i+1][0]-th[i][0])/h
        half := row[i].add(alongU(row[i], th[i][0], tu), h/2)
        row[i+1] = row[i].add(alongU(half, tm, tu), h)
    }
    for i := 0; i <= n; i++ {
        x[i] = make([]Vec, n+1)
        f := row[i]
        x[i][0] = f.X
        for j := 0; j < n; j++ {
            tm, tv := (th[i][j]+th[i][j+1])/2, (th[i][j+1]-th[i][j])/h
            half := f.add(alongV(f, th[i][j], tv), h/2)
            f = f.add(alongV(half, tm, tv), h)
            x[i][j+1] = f.X
        }
    }
    return x
}
```

Các phép kiểm thử của gói chạy hai thuật toán trên hình vuông $[-2.2, -0.2]^2$ với $n = 200$, xuất phát từ các giá trị của nghiệm kink. Sai số lớn nhất của $\theta$ so với nghiệm kink là $3.7 \cdot 10^{-5}$. Trên mặt đã tính, các sai phân trung tâm cho $\lvert K + 1 \rvert \le 3.9 \cdot 10^{-4}$, $\lvert E - 1 \rvert$ và $\lvert G - 1 \rvert$ nhiều nhất bằng $1.4 \cdot 10^{-4}$, và $\lvert F - \cos\theta \rvert \le 1.2 \cdot 10^{-4}$. Các dây cung giữa các điểm kề nhau dọc theo mỗi đường $u + v = \text{const}$ khớp nhau tới $2 \cdot 10^{-7}$, nên các đường này là các đường tròn quanh một trục, như trên mặt giả cầu. @fig:ccs-sine-gordon cho thấy nghiệm, mặt, và mặt Kuen, mặt này đến từ một nghiệm có hai kink.

::: figure fig:ccs-sine-gordon {fig=g3-ccs-sine-gordon width=1.0}
Trái: nghiệm kink $\theta = 4\arctan e^{u + v}$ dọc theo đường thẳng $v = 0$. Giữa: mặt mà @alg:ccs-surface dựng từ nó trên $[-2.2, -0.2]^2$, một mảnh của mặt giả cầu, với lưới tiệm cận của nó. Phải: mặt Kuen, một mặt có $K = -1$ đến từ một nghiệm có hai kink.
:::

::: check chk:ccs-hilbert
1. Điều kiện nào của @thm:ccs-hopf-rinow không đúng với mặt phẳng bỏ đi gốc tọa độ?
2. Vì sao góc $\theta$ của một bản đồ như trong @thm:ccs-chebyshev không thể là hằng?
3. Trong Bước 4 của chứng minh của @thm:ccs-hilbert, vì sao nghịch ảnh của đĩa nằm trong một hình vuông $[-n, n]^2$ nào đó?
:::
