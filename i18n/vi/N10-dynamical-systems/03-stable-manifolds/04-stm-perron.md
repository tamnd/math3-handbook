---
title: Phương pháp của Perron
source: content/N10-dynamical-systems/03-stable-manifolds/04-stm-perron.md
source_hash: "d426dc31"
translator: agent
reviewed_by: ""
---

Phương pháp của Hadamard di chuyển cả đồ thị. Phương pháp của Perron di chuyển từng quỹ đạo [@perron1929]. Một điểm nằm trên đa tạp ổn định khi quỹ đạo tiến của nó bị chặn, và các quỹ đạo bị chặn là nghiệm của một phương trình trong đó phần không ổn định được cộng dồn từ tương lai. N4 đã dùng ý tưởng này cho một điểm yên ngựa của một dòng phẳng (@prop:lzn-planar-saddle). Ở đây nó cho đa tạp ổn định của một ánh xạ trong mọi số chiều, và sau đó hoàn tất chứng minh định lý đa tạp ổn định cho dòng.

## Quỹ đạo như điểm bất động

Cho $f = A + F$ thỏa @eq:stm-small. Một dãy $(x_k)_{k \ge 0}$ là một quỹ đạo khi $x_{k+1} = A x_k + F(x_k)$ với mọi $k$. Trong phần ổn định, đây là một hệ thức truy hồi chạy về phía trước, và cộng dồn các bước của nó cho $x_{k,s} = A_s^k x_{0,s} + \sum_{i < k} A_s^{k-1-i} F_s(x_i)$. Trong phần không ổn định, ta giải ra $x_{k,u} = A_u^{-1}(x_{k+1,u} - F_u(x_k))$ và chạy hệ thức truy hồi ngược lại từ tương lai. Sau $m$ bước,
$$ x_{k,u} = A_u^{-m} x_{k+m,u} - \sum_{j=0}^{m-1} A_u^{-(j+1)} F_u(x_{k+j}) . $$
Nếu quỹ đạo bị chặn, số hạng thứ nhất dần tới $0$ khi $m \to \infty$, vì $\lVert A_u^{-m} \rVert \le \lambda^m$. Vậy một quỹ đạo bị chặn với $x_{0,s} = \xi$ thỏa
$$ x_k = A_s^k \xi + \sum_{i=0}^{k-1} A_s^{k-1-i} F_s(x_i) - \sum_{j \ge 0} A_u^{-(j+1)} F_u(x_{k+j}) \qquad (k \ge 0) , $$ {#eq:stm-sum}
hai số hạng đầu nằm trong $E^s$ và số hạng cuối nằm trong $E^u$. Ngược lại, một nghiệm bị chặn của @eq:stm-sum là một quỹ đạo, như ta kiểm tra được bằng cách tính $x_{k+1} - A x_k$.

::: proposition prop:stm-perron (Phương trình tổng của Perron)
Giả thiết @eq:stm-small, và với $\xi \in E^s$ cho $T_\xi$ biến một dãy bị chặn $(x_k)$ thành vế phải của @eq:stm-sum. Khi đó $T_\xi$ là một ánh xạ co của không gian $\ell^\infty$ các dãy bị chặn trong $\mathbb{R}^n$, với hằng số $\delta / (1 - \lambda) < \frac12$. Điểm bất động $x(\xi)$ của nó là quỹ đạo bị chặn duy nhất có phần ổn định $\xi$ tại $k = 0$, và tập các điểm có quỹ đạo tiến bị chặn là đồ thị của
$$ \psi(\xi) = -\sum_{j \ge 0} A_u^{-(j+1)} F_u\big( x(\xi)_j \big) , $$ {#eq:stm-perron-psi}
một ánh xạ từ $E^s$ vào $E^u$ với $\psi(0) = 0$ và hằng số Lipschitz $1$. Với mọi $\theta$ thỏa $\lambda + \delta < \theta < 1$, có một $C$ với $\lVert x(\xi)_k \rVert \le C \theta^k \lVert \xi \rVert$.
:::

::: proof
Với các dãy bị chặn $x$ và $y$, các phần ổn định của $T_\xi x - T_\xi y$ có chuẩn không quá $\sum_{i < k} \lambda^{k-1-i} \delta \lVert x - y \rVert_\infty \le \frac{\delta}{1 - \lambda} \lVert x - y \rVert_\infty$, và các phần không ổn định không quá $\sum_{j \ge 0} \lambda^{j+1} \delta \lVert x - y \rVert_\infty \le \frac{\lambda\delta}{1 - \lambda} \lVert x - y \rVert_\infty$. Với chuẩn cực đại, điều này cho hằng số $\delta / (1 - \lambda)$, nhỏ hơn $\frac12$ theo @eq:stm-small. Theo @thm:cmap-banach, $T_\xi$ có đúng một điểm bất động, mà theo thảo luận ở trên là quỹ đạo bị chặn duy nhất có phần ổn định $\xi$. Điểm xuất phát của nó là $\xi + \psi(\xi)$.

Các toán tử $T_\xi$ và $T_\eta$ sai khác nhau số hạng $A_s^k(\xi - \eta)$, có chuẩn không quá $\lVert \xi - \eta \rVert$, nên $\lVert x(\xi) - x(\eta) \rVert_\infty \le \lVert \xi - \eta \rVert + \frac12 \lVert x(\xi) - x(\eta) \rVert_\infty$, và $\lVert x(\xi) - x(\eta) \rVert_\infty \le 2 \lVert \xi - \eta \rVert$. Khi đó @eq:stm-perron-psi cho $\lVert \psi(\xi) - \psi(\eta) \rVert \le \frac{\lambda\delta}{1 - \lambda} \cdot 2 \lVert \xi - \eta \rVert \le \lVert \xi - \eta \rVert$. Vì $T_0$ giữ cố định dãy không, $\psi(0) = 0$.

Với tốc độ giảm, dùng chuẩn $\lVert x \rVert_\theta = \sup_k \theta^{-k} \lVert x_k \rVert$. Cùng các tổng đó, với các trọng số, chặn hằng số của $T_\xi$ đối với chuẩn này bởi $\delta / (\theta - \lambda) < 1$, và $\theta^{-k} \lVert A_s^k \xi \rVert \le \lVert \xi \rVert$. Vậy $T_\xi$ có một điểm bất động với $\lVert x \rVert_\theta < \infty$, đó là $x(\xi)$, và $\lVert x(\xi) \rVert_\theta \le \lVert \xi \rVert / \big( 1 - \delta / (\theta - \lambda) \big)$.
:::

Với ánh xạ của @prop:stm-parabola, $F = (0, -\frac74 x^2)$ không có phần ổn định, nên $x_k = \xi / 2^k$ và tổng cho toàn bộ quỹ đạo cùng một lúc:
$$ y_k = \sum_{j \ge 0} 2^{-(j+1)} \cdot \frac74 \cdot \frac{\xi^2}{4^{k+j}} = \frac{7 \xi^2}{8 \cdot 4^k} \sum_{j \ge 0} 8^{-j} = \frac{\xi^2}{4^k} = x_k^2 . $$
Khi $F_u$ cũng phụ thuộc vào tọa độ không ổn định, điểm bất động phải được tìm bằng phép lặp. @fig:stm-perron cho thấy các lần lặp đầu tiên $T_\xi^m(0)$ với một ánh xạ như vậy.

::: figure fig:stm-perron {fig=n10-stm-perron panels=2 width=1.0}
Phương pháp của Perron cho $f(x, y) = (x/2, \, 2y - x^2 + y^2)$. (a) Đa tạp ổn định của $0$, được tính từ @eq:stm-perron-psi (màu nhấn), và quỹ đạo của $x(\xi)$ với $\xi = 0.8$. (b) Các phần không ổn định đã nhân tỉ lệ $4^k y_k$ của các dãy $T_\xi^m(0)$ với $m = 1, 2, 3, 4$ (nhạt đến đậm) và của điểm bất động (màu nhấn), với $k = 0, \dots, 7$. Chúng dần tới $\frac47 \xi^2$, nên $y_k$ giảm như $4^{-k}$, và chúng hội tụ khi $m$ tăng.
:::

## Dòng

::: theorem thm:stm-stable-manifold-flows (Định lý đa tạp ổn định cho dòng)
@thm:lzn-stable-manifold đúng. Cho $p$ là một điểm cân bằng hyperbolic của $x' = f(x)$ với $f$ thuộc lớp $C^k$, $k \ge 1$. Tập ổn định địa phương trong một quả cầu nhỏ quanh $p$ là đồ thị của một ánh xạ $C^k$ $\psi$ từ một lân cận của $0$ trong $E^s$ vào $E^u$, với $\psi(0) = 0$ và $D\psi(0) = 0$. Các nghiệm trên nó dần tới $p$ với tốc độ mũ.
:::

::: proof
Dời $p$ về $0$ và viết $z' = Bz + G(z)$. Theo @lem:lzn-adapted, áp dụng cho các thu hẹp của $B$ và $-B$ lên $E^s$ và $E^u$, có các chuẩn trên $E^s$ và $E^u$ và một $\alpha > 0$ với $\lVert e^{tB} v \rVert \le e^{-\alpha t} \lVert v \rVert$ với $v \in E^s$ và $\lVert e^{-tB} v \rVert \le e^{-\alpha t} \lVert v \rVert$ với $v \in E^u$, với mọi $t \ge 0$. Cắt $G$ như trong @prop:hgr-cutoff, sao cho nó có hằng số Lipschitz $\delta \le \alpha / 4$ trên toàn bộ $\mathbb{R}^n$.

*Sự tồn tại.* Phương pháp biến thiên hằng số biến các nghiệm bị chặn có phần ổn định $\xi$ tại $t = 0$ thành các điểm bất động của
$$ T_\xi(z)(t) = e^{tB} \xi + \int_0^t e^{(t - \tau) B} G_s(z(\tau)) \, d\tau - \int_t^\infty e^{(t - \tau) B} G_u(z(\tau)) \, d\tau $$ {#eq:stm-perron-flow}
trên các ánh xạ liên tục bị chặn từ $[0, \infty)$ vào $\mathbb{R}^n$, dạng tích phân tương tự của @eq:stm-sum. Chứng minh của @prop:lzn-planar-saddle vẫn đúng với $\alpha$ thay cho cả hai tốc độ và các chuẩn ở trên thay cho giá trị tuyệt đối. $T_\xi$ là một ánh xạ co với hằng số $\delta / \alpha \le \frac14$, điểm bất động $z_\xi$ của nó là nghiệm bị chặn duy nhất, các nghiệm bị chặn xuất phát trên đồ thị của $\psi(\xi) = -\int_0^\infty e^{-\tau B} G_u(z_\xi(\tau)) \, d\tau$, và $\lVert z_\xi(t) \rVert \le 2 e^{-\alpha t / 2} \lVert \xi \rVert$.

*Tính trơn.* Ánh xạ thời gian một $\varphi_1$ của hệ đã cắt là một vi phôi $C^k$ theo @thm:dep-differentiable, với điểm bất động hyperbolic $0$ và $D\varphi_1(0) = e^B$ (@prop:hgr-time-one), có không gian con ổn định và không ổn định là $E^s$ và $E^u$. Theo @thm:stm-smooth, tập ổn định địa phương của nó trong một quả cầu nhỏ $B_r$ là đồ thị của một ánh xạ $C^k$ trên $E^s$, tiếp xúc với $E^s$. Một điểm của tập đó có quỹ đạo bị chặn dưới $\varphi_1$, và theo bất đẳng thức Grönwall (@thm:dep-gronwall), nghiệm của nó bị chặn trên mỗi khoảng $[m, m + 1]$ bởi một bội cố định của giá trị của nó tại $m$. Vậy nghiệm bị chặn và điểm đó nằm trên đồ thị của $\psi$. Ngược lại, một điểm $\xi + \psi(\xi)$ với $\lVert \xi \rVert < r/2$ có $\lVert z_\xi(t) \rVert < r$ với mọi $t \ge 0$, nên nó nằm trong tập ổn định địa phương của $\varphi_1$. Cả hai tập đều là đồ thị trên $E^s$, nên gần $0$, ánh xạ $\psi$ trùng với một ánh xạ $C^k$ tiếp xúc với $E^s$.
:::

Chứng minh cho dòng đã dùng định lý cho ánh xạ, qua ánh xạ thời gian một, để có tính trơn. Ta cũng có thể có nó trực tiếp từ @eq:stm-perron-flow, vì điểm bất động của một ánh xạ co phụ thuộc trơn vào một tham số thì phụ thuộc trơn vào tham số đó. Con đường đó cần tính khả vi của $z \mapsto G \circ z$ trên một không gian hàm, đó là chủ đề của @prop:bder-superposition của N3.

::: check chk:stm-perron
1. Dẫn ra phần không ổn định của @eq:stm-sum với $m = 2$ từ $x_{k+1} = A x_k + F(x_k)$.
2. Với $f(x, y) = (x/2, \, 2y + x^2)$, giải @eq:stm-sum và tìm tập ổn định.
3. Vì sao phương pháp thất bại với một quỹ đạo không bị chặn? Bước nào của phép dẫn bị hỏng?
:::
