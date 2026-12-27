---
title: "Phương pháp Moser"
source: content/G16-symplectic-geometry/02-darboux-moser/04-darb-moser.md
source_hash: "7554fa9f"
translator: agent
reviewed_by: ""
---

Cho $\omega_0$ và $\omega_1$ là hai dạng symplectic trên cùng một đa tạp. Ta tìm một vi phôi $\psi$ với $\psi^*\omega_1 = \omega_0$. Đây là một phương trình khó cho một ánh xạ. Ý tưởng của Moser là nối hai dạng bằng một đường $\omega_t$, và tìm một đường các ánh xạ $\varphi_t$ với $\varphi_t^*\omega_t = \omega_0$ với mọi $t$. Đạo hàm theo $t$ biến điều này thành một phương trình tuyến tính cho một trường vectơ. Trong mục này, $\omega_0$ là dạng tại thời điểm $0$ trên một đa tạp bất kỳ. Trên $\mathbb{R}^{2n}$ nó sẽ là dạng chuẩn.

## Các trường phụ thuộc vào thời gian

Cho $J$ là một khoảng mở chứa $[0, 1]$, và cho $X_t$, $t \in J$, là một họ trường vectơ trên $M$ trơn theo $(t, x)$. Ta muốn có các ánh xạ với
$$ \frac{d}{dt} \varphi_t(x) = X_t(\varphi_t(x)) , \quad \varphi_0(x) = x . $$ {#eq:darb-flow}
Trường $\partial_t + X_t$ trên $J \times M$ không phụ thuộc vào thời gian, và dòng của nó đưa $(0, x)$ đến $(t, \varphi_t(x))$. Vậy @thm:vff-fundamental-flows cho bốn sự kiện.

1. Tập các $(t, x)$ mà $\varphi_t(x)$ được xác định là mở trong $J \times M$, và $\varphi$ trơn trên tập đó.
2. Nếu $\varphi_t$ được xác định trên một tập mở $U$ với mọi $t \in [0, 1]$, thì mỗi $\varphi_t$ là một vi phôi từ $U$ lên một tập mở. Ánh xạ ngược là dòng từ thời điểm $t$ trở về thời điểm $0$.
3. Nếu $M$ compact, thì $\varphi_t$ được xác định trên $M$ với mọi $t \in J$. Nếu không, một đường cong cực đại sẽ kết thúc tại một thời điểm $b \in J$, và nó sẽ ở trong một tập compact $[0, b] \times M$ hoặc $[b, 0] \times M$. Điều này mâu thuẫn với @prop:vff-escape. Vậy các ánh xạ $\varphi_t$, $0 \le t \le 1$, là một phép đẳng luân của $M$.
4. Nếu $K$ compact và $X_t = 0$ trên $K$ với mọi $t \in J$, thì $\varphi_t$ được xác định trên một lân cận của $K$ với mọi $t \in [0, 1]$. Thật vậy, các đường cong bắt đầu trên $K$ là hằng. Vậy tập mở của sự kiện 1 chứa tập compact $[0, 1] \times K$, và khi đó nó chứa $[0, 1] \times U$ với một tập mở $U \supseteq K$.

::: lemma lem:darb-time-derivative (Kéo lùi dọc theo một dòng) {lean="none: Mathlib has no Lie derivative of differential forms on manifolds"}
Cho $U \subseteq M$ là mở, và cho $\varphi_t \colon U \to M$ trơn theo $(t, x)$ với $\frac{d}{dt}\varphi_t = X_t \circ \varphi_t$. Cho $\omega_t$ là một họ $k$-dạng trên $M$ trơn theo $(t, x)$, và cho $\omega_t'$ là đạo hàm của nó theo $t$. Khi đó
$$ \frac{d}{dt} \varphi_t^*\omega_t = \varphi_t^*\bigl( \omega_t' + L_{X_t}\omega_t \bigr) . $$ {#eq:darb-time-derivative}
:::

::: proof
Theo quy tắc dây chuyền cho một hàm của hai thời gian, đạo hàm của $\varphi_t^*\omega_t$ là $\varphi_t^*\omega_t'$ cộng với đạo hàm của $\varphi_s^*\omega_t$ theo $s$ tại $s = t$. Vậy ta có thể lấy một dạng $\omega$ không phụ thuộc vào $t$. Ta so sánh hai toán tử trên các dạng:
$$ P(\omega) = \frac{d}{dt} \varphi_t^*\omega , \quad R(\omega) = \varphi_t^*(L_{X_t}\omega) . $$
Với một hàm $f$, cả hai cho $df(X_t)$ tại điểm $\varphi_t(x)$. Cả hai giao hoán với $d$: với $P$ vì các đạo hàm riêng giao hoán, với $R$ theo @thm:dfm-cartan. Cả hai thỏa mãn cùng một quy tắc tích $P(\omega \wedge \eta) = P(\omega) \wedge \varphi_t^*\eta + \varphi_t^*\omega \wedge P(\eta)$. Ở đây tích ngoài là song tuyến tính và các phép kéo lùi tôn trọng nó, nên chứng minh của @prop:tlie-product-rule áp dụng được. Ở gần điểm $\varphi_t(x)$, mỗi dạng là một tổng các tích $f\,dg_1 \wedge \dots \wedge dg_k$ trong một bản đồ. Vậy $P = R$.
:::

Nếu trường không phụ thuộc vào $t$, đây là @lem:tlie-flow-derivative cho các dạng.

## Phương trình

::: lemma lem:darb-moser-equation (Phương trình Moser) {lean="none: Mathlib has no Lie derivative of differential forms on manifolds"}
Cho $\omega_t$ là một họ trơn các $k$-dạng đóng trên $M$ với $\omega_t' = d\sigma_t$, trong đó $\sigma_t$ là một họ trơn các $(k-1)$-dạng. Cho $X_t$ là một họ trơn các trường với
$$ i_{X_t}\omega_t = -\sigma_t . $$ {#eq:darb-moser}
Cho $U \subseteq M$ là một tập mở mà trên đó dòng $\varphi_t$ của $X_t$ được xác định với $0 \le t \le 1$. Khi đó $\varphi_t^*\omega_t = \omega_0$ trên $U$ với mọi $t$ như vậy. Nếu mọi $\omega_t$ là symplectic, hoặc nếu mọi $\omega_t$ là dạng thể tích, thì có đúng một họ $X_t$ thỏa mãn @eq:darb-moser.
:::

::: proof
Theo công thức Cartan và $d\omega_t = 0$, ta có $L_{X_t}\omega_t = d(i_{X_t}\omega_t) = -d\sigma_t = -\omega_t'$. Vậy đạo hàm trong @eq:darb-time-derivative bằng $0$, và tại $t = 0$ dạng này là $\omega_0$. Với câu cuối, ánh xạ tuyến tính $v \mapsto i_v\omega_t$ đi từ $T_xM$ đến các $(k-1)$-dạng tại $x$. Với một dạng symplectic, nó là một đẳng cấu. Với một dạng thể tích, nó đơn ánh, và cả hai không gian có số chiều của $M$. Trong một bản đồ, ma trận nghịch đảo trơn theo $(t, x)$.
:::

Đó là **phương pháp Moser**: chọn một đường các dạng, tìm một nguyên hàm $\sigma_t$ của đạo hàm của nó, giải một phương trình tuyến tính tại mỗi điểm, và lấy dòng. Hai bước là toàn cục: nguyên hàm, và sự tồn tại của dòng cho đến thời điểm $1$.

::: example ex:darb-torus (Một đường trên xuyến)
Trên $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ cho
$$ \omega_t = f_t\,dx \wedge dy , \quad f_t(x) = 1 + \tfrac12 t\cos 2\pi x , \quad 0 \le t \le 1 . $$
Mỗi $\omega_t$ có diện tích $1$, và $f_t \ge \frac12$. Đạo hàm là $\frac12\cos 2\pi x\,dx \wedge dy = d\sigma$ với $\sigma = \frac{1}{4\pi}\sin 2\pi x\,dy$. Với $X = X^1\partial_x + X^2\partial_y$ ta có $i_X\omega_t = f_t(X^1dy - X^2dx)$. Vậy @eq:darb-moser cho
$$ X_t = -\frac{\sin 2\pi x}{4\pi f_t(x)}\,\partial_x . $$
Ở đây có thể tìm dòng bằng tay. Cho $\xi_t(x) = x + \frac{t}{4\pi}\sin 2\pi x$. Khi đó $\xi_t' = f_t$, nên ánh xạ $g_t(x, y) = (\xi_t(x), y)$ thỏa mãn $g_t^*(dx \wedge dy) = \omega_t$. Dọc theo một nghiệm của $x' = X_t^1(x)$, giá trị của $\xi_t(x)$ là hằng, vì đạo hàm của nó theo $t$ là $\frac{1}{4\pi}\sin 2\pi x + f_t(x)\,x' = 0$. Vậy $\xi_t(\varphi_t(x)) = x$ trong tọa độ thứ nhất, và $\varphi_t = g_t^{-1}$.

Vậy ánh xạ $\psi = \varphi_1$ với $\psi^*\omega_1 = \omega_0$ là nghịch đảo của một ánh xạ tường minh. Để tìm $\psi(X, y) = (x, y)$, ta phải giải $x + \frac{1}{4\pi}\sin 2\pi x = X$. Với $E = 2\pi x + \pi$ và $\ell = 2\pi X + \pi$, đây là $E - \frac12\sin E = \ell$, phương trình Kepler với tâm sai $\frac12$. Với $X = \frac14$ nghiệm là $x = 0.17835$.
:::

Trong @fig:darb-moser-flow, trường chỉ về phía đường thẳng $x = 0$, nơi cần gom diện tích lại.

::: figure fig:darb-moser-flow {fig=g16-darb-moser-flow width=0.95}
Xuyến của @ex:darb-torus vẽ như một hình vuông với $x$ hướng sang phải. Dải thứ nhất và dải thứ tư được tô nền. (a) Trường $X_1$ và lưới chuẩn tại thời điểm $0$. Tám dải của lưới có bề rộng bằng nhau. Trong dải đầu và dải cuối, trường ngắn, và các mũi tên của nó được bỏ đi. (b) Ảnh của lưới qua $\psi$ tại thời điểm $1$. Mỗi dải có diện tích $\frac18$ đối với $\omega_1$. Các dải hẹp ở gần $x = 0$, nơi mật độ $f_1$ là $\frac32$, và rộng ở gần $x = \frac12$, nơi nó là $\frac12$.
:::

## Tính ổn định trên một đa tạp đóng

::: theorem thm:darb-moser-stability (Định lý ổn định Moser) {lean="none: Mathlib has no symplectic manifolds and no de Rham cohomology"}
Cho $M$ là một đa tạp đóng, và cho $\omega_t$, $0 \le t \le 1$, là một họ dạng symplectic trên $M$ trơn theo $(t, x)$. Giả sử lớp $[\omega_t] \in H^2(M)$ không phụ thuộc vào $t$. Khi đó có một phép đẳng luân $\psi_t$ của $M$ với $\psi_1^*\omega_1 = \omega_0$.
:::

Ta muốn dùng bổ đề ngay. Giả thiết nói rằng mỗi $\omega_t'$ có một nguyên hàm, nhưng không nói rằng có thể chọn các nguyên hàm một cách trơn theo $t$. Kế hoạch sau tránh việc chọn này.

1. Nếu một dạng đóng ở gần $\omega_s$, thì đoạn thẳng từ $\omega_s$ đến nó gồm các dạng symplectic.
2. Tính compact cho một cỡ của chữ “gần” dùng được với mọi $s$, nên hữu hạn đoạn thẳng dẫn từ $\omega_0$ đến $\omega_1$.
3. Trên một đoạn thẳng, đạo hàm là hằng theo $t$, nên một nguyên hàm là đủ, và bổ đề áp dụng được.
4. Các ánh xạ của các đoạn thẳng được hợp lại, và các phép đẳng luân của chúng được nối lại.

::: proof
*Bước 1 và 2.* Chọn một mêtric Riemann trên $M$ (@thm:tlie-metric-exists). Với một $2$-dạng $\eta$, cho $\|\eta\|$ là giá trị lớn nhất của $|i_v\eta|$ trên mọi vectơ đơn vị $v$ của $M$. Số $|i_v\omega_s|$ dương và liên tục trên tập compact gồm mọi $s \in [0, 1]$ và mọi vectơ đơn vị. Cho $c > 0$ là giá trị nhỏ nhất của nó. Nếu $\|\eta\| < c$, thì $|i_v(\omega_s + \eta)| \ge c - \|\eta\| > 0$ với mọi $s$ và mọi vectơ đơn vị $v$, nên $\omega_s + \eta$ không suy biến. Họ này liên tục đều theo $t$, nên có một $N$ với $\|\omega_s - \omega_{s'}\| < c$ khi $|s - s'| \le \frac1N$.

*Bước 3.* Cho $t_j = j/N$. Vì các lớp trùng nhau, có các $1$-dạng $\beta_j$ với $\omega_{t_{j+1}} - \omega_{t_j} = d\beta_j$ với $j = 0, \dots, N - 1$. Đường $\omega_{t_j} + t\,d\beta_j$ gồm các dạng symplectic với $t$ trong một khoảng mở chứa $[0, 1]$, theo bất đẳng thức chặt. Theo @lem:darb-moser-equation với $\sigma_t = \beta_j$, và theo sự kiện 3 về các dòng, có một phép đẳng luân $\varphi^j_t$ của $M$ với $(\varphi^j_1)^*\omega_{t_{j+1}} = \omega_{t_j}$.

*Bước 4.* Cho $\psi_1 = \varphi^{N-1}_1 \circ \dots \circ \varphi^0_1$. Khi đó $\psi_1^*\omega_1 = (\varphi^0_1)^* \cdots (\varphi^{N-1}_1)^*\omega_1 = \omega_0$. Với phép đẳng luân, cho $h$ là hàm bậc thang trơn của @lem:pou-step. Với $t_j \le t \le t_{j+1}$ đặt
$$ \psi_t = \varphi^j_{h(Nt - j)} \circ \varphi^{j-1}_1 \circ \dots \circ \varphi^0_1 . $$
Vì $h$ là hằng trên $(-\infty, 0]$ và trên $[1, \infty)$, mọi đạo hàm theo $t$ bằng không từ cả hai phía tại mỗi $t_j$. Vậy $\psi_t$ trơn theo $(t, x)$ trên $[0, 1] \times M$.
:::

Như @fig:darb-segments cho thấy, chứng minh rời khỏi đường $\omega_t$. Vậy phép đẳng luân thỏa mãn $\psi_t^*\omega_t = \omega_0$ tại các thời điểm $t = t_j$, và không thỏa mãn tại các thời điểm ở giữa. Cũng có một phiên bản với phương trình này tại mọi thời điểm. Nó cần các nguyên hàm phụ thuộc trơn vào $t$, và lý thuyết các dạng điều hòa cho các nguyên hàm đó (được phát biểu ở đây, xem [@mcduffsalamon2017, Chapter 3]).

::: figure fig:darb-segments {fig=g16-darb-segments width=0.85}
Các dạng đóng của một lớp, vẽ như một mặt phẳng. Tập tô nền gồm các dạng symplectic. Đường cong là đường $\omega_t$. Các đĩa quanh các điểm của nó nằm trong tập tô nền, và chuỗi các đoạn thẳng từ $\omega_{t_j}$ đến $\omega_{t_{j+1}}$ nằm trong các đĩa.
:::

Giả thiết về lớp là cần thiết. Nếu $\psi_t$ là một phép đẳng luân, thì $\psi_1$ và ánh xạ đồng nhất là đồng luân, nên $[\psi_1^*\omega_1] = [\omega_1]$ theo @thm:drc-homotopy-invariance. Vậy $\psi_1^*\omega_1 = \omega_0$ cho $[\omega_1] = [\omega_0]$. Tính compact cũng cần thiết, vì nếu không có nó thì một dòng có thể rời khỏi đa tạp trước thời điểm $1$. @exr:darb-infinite-area cho hai dạng trên $\mathbb{R}^2$ có cùng lớp $0$, được nối bằng một đường và không liên hệ với nhau bởi bất kỳ vi phôi nào.

::: check chk:darb-moser
1. Giải @eq:darb-moser với $\omega_t = (1 + t)\,dx \wedge dy$ trên $\mathbb{R}^2$ với $\sigma = \frac12(x\,dy - y\,dx)$, và tìm $\varphi_1$.
2. Trên $T^2$, họ $(1 + t)\,dx \wedge dy$ không có phép đẳng luân nào như trong @thm:darb-moser-stability. Giả thiết nào không thỏa mãn?
3. Trong @ex:darb-torus, $\psi$ không dời điểm nào của các đường thẳng $x = 0$ và $x = \frac12$. Vì sao?
:::
