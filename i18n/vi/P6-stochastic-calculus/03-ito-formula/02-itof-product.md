---
title: Quy tắc tích
source: content/P6-stochastic-calculus/03-ito-formula/02-itof-product.md
source_hash: "2435c0f0"
translator: agent
reviewed_by: ""
---

Với hai dãy số $x_k$ và $y_k$, độ thay đổi của tích qua một bước là
$$ x_{k+1} y_{k+1} - x_k y_k = x_k \, \Delta_k y + y_k \, \Delta_k x + \Delta_k x \, \Delta_k y , $$
với $\Delta_k x = x_{k+1} - x_k$. @fig:itof-product vẽ ba số hạng này như các phần của một hình chữ nhật. Với các quỹ đạo có biến phân hữu hạn, tổng các số hạng góc $\Delta_k x \, \Delta_k y$ dần tới $0$, và khi lấy tổng theo $k$, đẳng thức trên trở thành tích phân từng phần (@thm:bv-parts). Với các semimartingale, tổng các số hạng góc dần tới biến phân bậc hai chéo.

::: figure fig:itof-product {fig=p6-itof-product width=0.6}
Độ thay đổi của $xy$ qua một bước. Hình chữ nhật có các cạnh $x_k$ và $y_k$ lớn lên thành hình chữ nhật có các cạnh $x_{k+1}$ và $y_{k+1}$. Phần diện tích thêm vào gồm dải $x_k \, \Delta_k y$, dải $y_k \, \Delta_k x$ và góc $\Delta_k x \, \Delta_k y$.
:::

::: theorem thm:itof-product (Quy tắc tích Itô)
Cho $X$ và $Y$ là các semimartingale liên tục. Khi đó, hầu chắc chắn, với mọi $t \ge 0$,
$$ X_t Y_t = X_0 Y_0 + \int_0^t X_s \, dY_s + \int_0^t Y_s \, dX_s + \langle X, Y \rangle_t . $$ {#eq:itof-product}
:::

::: proof
Cố định $t$ và lấy các phân hoạch $0 = t_0 < \dots < t_n = t$ của $[0, t]$ có đường kính dần tới $0$. Lấy tổng các đẳng thức ở trên với $x_k = X_{t_k}$ và $y_k = Y_{t_k}$:
$$ X_t Y_t - X_0 Y_0 = \sum_k X_{t_k} (Y_{t_{k+1}} - Y_{t_k}) + \sum_k Y_{t_k} (X_{t_{k+1}} - X_{t_k}) + \sum_k (X_{t_{k+1}} - X_{t_k})(Y_{t_{k+1}} - Y_{t_k}) . $$
$X$ và $Y$ liên tục và thích nghi, nên theo @prop:itoi-riemann hai tổng đầu dần tới $\int_0^t X \, dY$ và $\int_0^t Y \, dX$ theo xác suất. Tổng cuối dần tới $\langle X, Y \rangle_t$ theo xác suất, nhờ @thm:qvs-semimartingale-bracket. Giới hạn theo xác suất là duy nhất sai khác một tập có độ đo không, nên @eq:itof-product đúng hầu chắc chắn với $t$ này. Vậy hầu chắc chắn nó đúng đồng thời với mọi $t$ hữu tỉ, và cả hai vế liên tục theo $t$, nên nó đúng với mọi $t$.
:::

Đây là **quy tắc tích Itô**. Nó thường được viết bằng vi phân, $d(XY) = X \, dY + Y \, dX + d\langle X, Y \rangle$, trong đó $d\langle X, Y \rangle = dX \, dY$ là tích của hai số gia. Nếu một trong hai quá trình có biến phân hữu hạn thì $\langle X, Y \rangle = 0$, và quy tắc này trở thành quy tắc của phép tính vi tích phân thông thường. Với $Y = X$, nó là @eq:itoi-square. Ngược lại, @eq:itof-product suy ra từ @eq:itoi-square bằng đồng nhất thức phân cực: áp dụng @eq:itoi-square cho $X + Y$ và cho $X - Y$, trừ hai đẳng thức cho nhau, rồi chia cho $4$; với các móc, dùng @eq:qvs-polarization.

Quy tắc tích cũng cho phân tích của $XY$. Nếu $X = X_0 + M + A$ và $Y = Y_0 + N + C$ thì phần martingale của $XY$ là $\int X \, dN + \int Y \, dM$, và phần có biến phân hữu hạn của nó là $\int X \, dC + \int Y \, dA + \langle M, N \rangle$. Vậy tích của hai martingale địa phương liên tục là một martingale địa phương đúng khi biến phân bậc hai chéo của chúng triệt tiêu.

::: example ex:itof-correlated (Hai chuyển động Brown tương quan)
Cho $B^1$ và $B^2$ là các chuyển động Brown độc lập đối với bộ lọc, cho $-1 \le \rho \le 1$, và đặt $W = \rho B^1 + \sqrt{1 - \rho^2} \, B^2$, một chuyển động Brown với $\langle B^1, W \rangle_t = \rho t$ (@ex:qvs-correlated). Theo @thm:itof-product,
$$ B^1_t W_t = \int_0^t B^1_s \, dW_s + \int_0^t W_s \, dB^1_s + \rho t . $$
Cả hai hàm dưới dấu tích phân đều thuộc $L^2$ của các quá trình lấy tích phân theo trên $[0, t]$, vì $\mathbb{E} \int_0^t (B^1_s)^2 \, ds = t^2/2$, nên hai tích phân là các martingale trên $[0, t]$ với trung bình $0$ (@thm:itoi-integral), và $\mathbb{E} [B^1_t W_t] = \rho t$. Đây là hiệp phương sai của hai tọa độ, tìm được mà không cần phân phối đồng thời của chúng. Với $\rho = 0$, tích $B^1 B^2$ là một martingale.
:::

Thời gian $t$ là một quá trình có biến phân hữu hạn, nên quy tắc cho $t B_t = \int_0^t s \, dB_s + \int_0^t B_s \, ds$, như với một hàm trơn; @exr:itof-tb yêu cầu viết ra các chi tiết. Quy tắc cho hai chuyển động Brown độc lập là nội dung của @exr:itof-independent.

::: check chk:itof-product
1. Viết $d(B_t^2 \, e^{t})$ bằng quy tắc tích, dùng $d(B_t^2) = 2 B_t \, dB_t + dt$.
2. Với một martingale địa phương liên tục $M$ và một quá trình $A$ có biến phân hữu hạn, $\langle M, A \rangle$ là gì, và quy tắc tích nói gì về $MA$?
:::
