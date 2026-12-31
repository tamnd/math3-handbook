---
title: Lấy mẫu, và một tiêu chuẩn phi tuyến
source: content/C24-control-theory/03-observability/08-obsv-sampling.md
source_hash: "e8358862"
translator: agent
reviewed_by: ""
---

Một trạm số không thấy toàn bộ đầu ra $y(t)$. Nó đọc các số $y(0), y(h), y(2h), \dots$ với một bước $h > 0$. Lấy bộ dao động $x_1' = x_2$, $x_2' = -x_1$ với $y = x_1$, nên $y(t) = x^0_1 \cos t + x^0_2 \sin t$. Với $h = \pi$, điểm xuất phát $(0, 1)$ cho $y(k\pi) = \sin k\pi = 0$ với mọi $k$, giống như điểm xuất phát $0$. Cặp này quan sát được, nhưng các mẫu của nó không đủ. @fig:obsv-sampling cho thấy hai đầu ra như vậy. Nửa sau của mục chuyển từ các mẫu sang các hệ phi tuyến và hỏi khi nào đầu ra trên một khoảng ngắn xác định điểm xuất phát.

::: figure fig:obsv-sampling {fig=c24-obsv-sampling width=0.75}
Các đầu ra $y = \cos t$ (đường cong mảnh) và $y = \cos t + 0.8 \sin t$ (đường cong đậm) của bộ dao động trên $[0, 4\pi]$. Cả hai đường cong đi qua cùng các chấm $(k\pi, (-1)^k)$, $k = 0, \dots, 4$, nên các mẫu với bước $h = \pi$ không phân biệt được hai điểm xuất phát $(1, 0)$ và $(1, 0.8)$.
:::

## Các mẫu của một hệ tuyến tính

Cho $u = 0$, nên $y(kh) = C e^{Akh} x^0 = C A_d^k x^0$ với $A_d = e^{Ah}$, ma trận của [[sampled-data-system|hệ lấy mẫu]]. Các mẫu với $k = 0, \dots, n - 1$ là các khối của $\mathcal{O}(C, A_d) x^0$, nên chúng xác định $x^0$ khi và chỉ khi $(C, A_d)$ quan sát được. Với một điều khiển đã biết, trước hết ta trừ đi đáp ứng của nó, như trong @eq:obsv-recover.

::: proposition prop:obsv-sampling (Lấy mẫu giữ tính quan sát được) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $A$ là một ma trận thực cỡ $n \times n$, cho $C$ là một ma trận thực cỡ $p \times n$ và cho $h > 0$. Giả sử rằng với các trị riêng phức $\lambda$ và $\mu$ của $A$, đẳng thức $e^{\lambda h} = e^{\mu h}$ chỉ đúng khi $\lambda = \mu$. Khi đó $N(C, e^{Ah}) = N(C, A)$. Đặc biệt, nếu $(C, A)$ quan sát được và $u = 0$, thì các mẫu $y(kh)$ với $k = 0, \dots, n - 1$ xác định điểm xuất phát.
:::

::: proof
Viết $E = e^{Ah}$, $N = N(C, A)$ và $N' = N(C, E)$. Theo @thm:obsv-kalman cho các cặp $(C, A)$ và $(C, E)$, $N$ và $N'$ là các không gian con lớn nhất của $\ker C$ bất biến dưới $A$ và dưới $E$.

$N \subseteq N'$. Với $z \in N$, mỗi tổng riêng của $E z = \sum_k h^k A^k z / k!$ nằm trong $N$. Một không gian con của $\mathbb{R}^n$ là tập đóng, nên $E z \in N$. Vậy $N$ bất biến dưới $E$ và nằm trong $\ker C$, do đó $N \subseteq N'$.

$N' \subseteq N$. Ta làm việc trong $\mathbb{C}^n$. Cho $\lambda_1, \dots, \lambda_s$ là các trị riêng phân biệt của $A$, và cho $G_j$ là tập các $v$ với $(A - \lambda_j)^n v = 0$. Theo @thm:jor-decomposition, $\mathbb{C}^n = G_1 \oplus \dots \oplus G_s$, và mỗi $G_j$ bất biến dưới $A$. Trên $G_j$ ta có $A = \lambda_j I + \nu_j$ với $\nu_j^n = 0$. Các ma trận $\lambda_j I$ và $\nu_j$ giao hoán, nên trên $G_j$
$$ E = \mu_j (I + M_j) , \qquad \mu_j = e^{\lambda_j h} , \qquad M_j = e^{h \nu_j} - I = \sum_{k=1}^{n-1} \frac{h^k \nu_j^k}{k!} . $$

*Bước 1: $\nu_j$ là một đa thức của $M_j$.* Ta chỉ ra bằng quy nạp lùi theo $k$ rằng mỗi $\nu_j^k$ là một đa thức của $M_j$ trên $G_j$. Với $k \ge n$, $\nu_j^k = 0$. Với $1 \le k < n$, khai triển $M_j^k$: nó bằng $h^k \nu_j^k$ cộng một tổ hợp của các $\nu_j^l$ với $l > k$. Theo giả thiết quy nạp, các lũy thừa này là đa thức của $M_j$, nên $\nu_j^k$ cũng vậy.

*Bước 2: các vectơ riêng suy rộng của $E$.* Trên $G_k$, ma trận $E - \mu_j I$ là $(\mu_k - \mu_j) I + \mu_k M_k$. Với $k \ne j$, giả thiết cho $\mu_k \ne \mu_j$, và một bội khác $0$ của $I$ cộng một ma trận lũy linh thì khả nghịch. Với $k = j$, nó là $\mu_j M_j$, một ma trận lũy linh. Viết $v = v_1 + \dots + v_s$ với $v_k \in G_k$. Khi đó $(E - \mu_j)^n v = 0$ khi và chỉ khi $v_k = 0$ với mọi $k \ne j$. Vậy $G_j$ là tập các $v$ với $(E - \mu_j)^n v = 0$, và các $\mu_j$ là các trị riêng của $E$.

*Bước 3.* Cho $V = N' + i N'$, một không gian con phức bất biến dưới $E$. Nếu $V \ne \{0\}$, @thm:jor-decomposition cho thu hẹp của $E$ lên $V$ và Bước 2 cho $V = (V \cap G_1) \oplus \dots \oplus (V \cap G_s)$. Mỗi $V \cap G_j$ bất biến dưới $M_j = \mu_j^{-1} E - I$, nên theo Bước 1 bất biến dưới $\nu_j$, nên bất biến dưới $A = \lambda_j I + \nu_j$. Do đó $AV \subseteq V$. Với $z \in N'$, vectơ thực $Az$ nằm trong $V \cap \mathbb{R}^n = N'$. Vậy $N'$ bất biến dưới $A$ và nằm trong $\ker C$, và $N' \subseteq N$.

Câu cuối. Các mẫu là các khối của $\mathcal{O}(C, E) x^0$, và $\ker \mathcal{O}(C, E) = N' = N = \{0\}$.
:::

Giả thiết cho phép $\lambda = \mu$, nên một trị riêng kép không gây hại gì. Với chiếc xe của @ex:obsv-car, $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ có trị riêng kép $0$, và $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$. Khi đó $E = \begin{bmatrix} 1 & h \\ 0 & 1 \end{bmatrix}$, và $\mathcal{O}(C, E)$ có các hàng $(1, 0)$ và $(1, h)$, với định thức $h \ne 0$. Vì $|e^{\lambda h}| = e^{h \operatorname{Re} \lambda}$, hai trị riêng chỉ có thể cho cùng một giá trị $e^{\lambda h}$ nếu chúng có cùng phần thực và các phần ảo của chúng khác nhau một bội của $2\pi / h$. Với một cặp phức $a \pm ib$ có $b > 0$, điều này xảy ra khi và chỉ khi $hb$ là một bội của $\pi$.

::: example ex:obsv-sampled-oscillator (Bộ dao động với ba độ dài bước)
Với bộ dao động của phần mở đầu, $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ có các trị riêng $\pm i$, và $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$. Ở đây
$$ E = \begin{bmatrix} \cos h & \sin h \\ -\sin h & \cos h \end{bmatrix} , \qquad \mathcal{O}(C, E) = \begin{bmatrix} 1 & 0 \\ \cos h & \sin h \end{bmatrix} , $$
với định thức $\sin h$. Với $h = 3$, định thức là $\sin 3 \approx 0.1411$, và $x^0_1 = y(0)$, $x^0_2 = (y(3) - y(0) \cos 3) / \sin 3$. Với $h = 3.3$, nó là $\sin 3.3 \approx -0.1577$, nên hai mẫu xác định điểm xuất phát, mặc dù giữa chúng có hơn nửa chu kỳ. Với $h = \pi$, định thức bằng $0$, và $(0, 1)$ là một điểm xuất phát mà các mẫu không thấy được. Điều này phù hợp với mệnh đề: $e^{i\pi} = e^{-i\pi}$. Gần $h = \pi$, thừa số $1 / |\sin h|$ làm cho việc khôi phục nhạy với các sai số trong các mẫu.
:::

## Một tiêu chuẩn phi tuyến

Cho $X \subseteq \mathbb{R}^n$ là tập mở, và cho $f \colon X \to \mathbb{R}^n$ và $g \colon X \to \mathbb{R}^p$ thuộc lớp $C^\infty$. Ta nghiên cứu $x' = f(x)$ với đầu ra $y = g(x)$, và không có điều khiển. Ta viết $g$ cho ánh xạ đầu ra, vì $h$ là bước của các mẫu. Với một hàm $\varphi \colon X \to \mathbb{R}$ thuộc lớp $C^\infty$, đặt
$$ L_f \varphi = D\varphi \cdot f , $$ {#eq:obsv-lie-derivative}
và $L_f^0 \varphi = \varphi$, $L_f^{k+1} \varphi = L_f (L_f^k \varphi)$. Trong trường hợp tuyến tính $f(x) = Ax$ và $g(x) = Cx$, các hàng của các đạo hàm $D(L_f^k g)$ là các hàng của $CA^k$.

::: theorem thm:obsv-nonlinear (Một tiêu chuẩn hạng cho các hệ phi tuyến) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $x^0 \in X$. Giả sử rằng trong số các đạo hàm $D(L_f^k g_j)(x^0)$ với $k \ge 0$ và $j = 1, \dots, p$ có $n$ đạo hàm độc lập tuyến tính. Khi đó $x^0$ có một lân cận mở $X_0 \subseteq X$ với tính chất sau: cho $a, b \in X_0$, cho $\varepsilon > 0$, và cho $x_a$, $x_b$ là các nghiệm trên $[0, \varepsilon]$ với $x_a(0) = a$ và $x_b(0) = b$. Nếu $g(x_a(t)) = g(x_b(t))$ với mọi $t \in [0, \varepsilon]$, thì $a = b$. Tập $X_0$ không phụ thuộc vào $\varepsilon$.
:::

::: proof
*Các đạo hàm của đầu ra.* Cho $x$ là một nghiệm trên $[0, \varepsilon]$ và cho $\varphi$ thuộc lớp $C^\infty$ trên $X$. Theo quy tắc dây chuyền, $t \mapsto \varphi(x(t))$ có đạo hàm $D\varphi(x(t)) \, x'(t) = (L_f \varphi)(x(t))$, là đạo hàm một phía tại $t = 0$. Đạo hàm này lại liên tục. Bằng quy nạp, đầu ra $y_j = g_j(x)$ có các đạo hàm $y_j^{(k)}(t) = (L_f^k g_j)(x(t))$ với mọi $k$, nên các đạo hàm phải tại $0$ là $y_j^{(k)}(0) = (L_f^k g_j)(a)$ khi $x(0) = a$.

*Ánh xạ.* Chọn $n$ cặp $(k_i, j_i)$ sao cho các đạo hàm $D(L_f^{k_i} g_{j_i})(x^0)$ độc lập tuyến tính, và cho $\Phi \colon X \to \mathbb{R}^n$ có các thành phần $L_f^{k_i} g_{j_i}$. Khi đó $\Phi$ thuộc lớp $C^\infty$, và $D\Phi(x^0)$ khả nghịch. Theo @thm:inverse-function, có một tập mở $X_0$ với $x^0 \in X_0 \subseteq X$ trên đó $\Phi$ là đơn ánh.

*Kết luận.* Cho các đầu ra trùng nhau trên $[0, \varepsilon]$. Hiệu của chúng bằng $0$ trên $[0, \varepsilon]$, nên mọi đạo hàm phải của nó tại $0$ bằng $0$. Theo bước đầu tiên, $\Phi(a) = \Phi(b)$. Vì $\Phi$ là đơn ánh trên $X_0$, ta có $a = b$. Tập $X_0$ chỉ phụ thuộc vào $\Phi$, nên nó không phụ thuộc vào $\varepsilon$.
:::

Trong trường hợp tuyến tính, giả thiết nói rằng $\mathcal{O}(C, A)$ có hạng $n$, và khi đó kết luận đúng với $X_0 = \mathbb{R}^n$ theo @thm:obsv-kalman. Tiêu chuẩn này là điều kiện đủ và không phải điều kiện cần: với $x' = 0$ và $y = x^3$, mọi đạo hàm triệt tiêu tại $0$, nhưng các điểm xuất phát khác nhau vẫn cho các đầu ra khác nhau (@exr:obsv-cube).

::: example ex:obsv-pendulum (Con lắc được quan sát qua góc của nó)
Con lắc $\theta'' = -\sin \theta$ có trạng thái $x = (\theta, \theta')$, với $f(x) = (x_2, -\sin x_1)$ và đầu ra $g(x) = x_1$. Khi đó $L_f g = x_2$. Các đạo hàm $Dg = (1, 0)$ và $D(L_f g) = (0, 1)$ độc lập tuyến tính tại mọi điểm, nên mọi điểm xuất phát có một lân cận $X_0$ như trong định lý. Ở đây $\Phi(x) = x$, nên $X_0 = \mathbb{R}^2$ dùng được: góc và đạo hàm của nó tại $t = 0$ chính là trạng thái.
:::

::: example ex:obsv-pendulum-cosine (Một đầu ra đối xứng)
Lấy cùng con lắc đó với đầu ra $g(x) = \cos x_1$, và $x^0 = 0$. Ở đây $f(-x) = -f(x)$, nên nếu $x(t)$ là một nghiệm thì $-x(t)$ cũng vậy. Đầu ra $\cos$ là hàm chẵn, nên các điểm xuất phát $a$ và $-a$ cho cùng một đầu ra với mọi $t$. Mỗi lân cận của $0$ chứa một cặp như vậy với $a \ne -a$, nên không có $X_0$ nào tồn tại. Giả thiết không thỏa mãn, đúng như phải vậy: $g$ chẵn, $f$ lẻ, nên mỗi $L_f^k g$ chẵn, và đạo hàm của một hàm chẵn tại $0$ bằng $0$.
:::

::: check chk:obsv-sampling
1. Lấy mẫu bộ dao động với $h = \pi / 2$. Các giá trị $y(0)$ và $y(\pi/2)$ có xác định điểm xuất phát không? Cho biết $x^0$.
2. Với những $h > 0$ nào thì cặp $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$, $A = \begin{bmatrix} 0 & 1 \\ -4 & 0 \end{bmatrix}$ quan sát được sau khi lấy mẫu?
3. Tiêu chuẩn của @thm:obsv-nonlinear có thỏa mãn tại $x^0 = 0$ với $x' = -x$ và $y = x + x^2$ không?
:::
