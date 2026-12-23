---
title: "Ngược thời gian"
source: content/N9-partial-differential-equations/08-energy-methods/07-pne-backward.md
source_hash: "df3065a0"
translator: agent
reviewed_by: ""
---

Bạn tìm thấy một vật có nhiệt độ $0$ ở mọi nơi. Bề mặt của nó luôn được giữ ở $0$. Một giờ trước, nó có thể đã ấm không? Quá khứ của một dòng nhiệt không phụ thuộc liên tục vào hiện tại (@ex:pht-backward). Sai số nhỏ bây giờ là sai số lớn ở thời điểm đó. Nhưng câu hỏi ở đây là về tính duy nhất, và với câu hỏi này, câu trả lời là tốt.

::: definition def:pne-backward (Tính duy nhất ngược thời gian)
Một bài toán tiến hóa có **tính duy nhất ngược thời gian** nếu hai nghiệm bất kỳ của nó trên $[0, T]$ trùng nhau tại thời điểm $T$ thì trùng nhau tại mọi thời điểm $0 \le t \le T$.
:::

::: lean def:pne-backward
:::

::: theorem thm:pne-backward (Tính duy nhất ngược thời gian cho nhiệt) {lean="none: needs the log-convexity of the L2 norm along the heat flow on a bounded domain with the Green identity, which Mathlib does not have"}
Cho $U$ bị chặn với biên trơn, cho $T > 0$, và cho $u_1$ và $u_2$ thuộc lớp $C^2$ trên $\bar U \times [0, T]$. Giả sử $\partial_t u_1 - \Delta u_1 = \partial_t u_2 - \Delta u_2$ trong $U \times [0, T]$ và $u_1 = u_2$ trên $\partial U \times [0, T]$. Nếu $u_1 = u_2$ tại $t = T$ thì $u_1 = u_2$ trên $\bar U \times [0, T]$.
:::

::: proof
Kế hoạch: với hiệu $w = u_1 - u_2$, đặt $y(t) = \int_U w(x, t)^2 \, dx$. Ta chứng minh rằng $\log y$ lồi ở những nơi $y > 0$. Một hàm lồi không thể giảm tới $-\infty$ trong một thời gian hữu hạn.

*Bước 1: hai đạo hàm.* Ta có $w_t = \Delta w$ trong $U$ và $w = 0$ trên $\partial U$ với mọi $t$, nên cũng có $w_t = 0$ trên $\partial U$. Theo @eq:pne-heat-energy
$$ y' = 2 \int_U w \, \Delta w \, dx = -2 \int_U |\nabla w|^2 \, dx . $$ {#eq:pne-first-derivative}
Hàm $w$ thuộc lớp $C^2$ trên $\bar U \times [0, T]$, nên tích phân cuối có đạo hàm liên tục, và @eq:pne-by-ut cho
$$ y'' = 4 \int_U w_t \, \Delta w \, dx = 4 \int_U (\Delta w)^2 \, dx . $$ {#eq:pne-second-derivative}

*Bước 2: tính lồi.* Theo dạng thứ nhất của $y'$ và bất đẳng thức Cauchy-Schwarz,
$$ (y')^2 = 4 \Big( \int_U w \, \Delta w \, dx \Big)^2 \le 4 \int_U w^2 \, dx \int_U (\Delta w)^2 \, dx = y \, y'' . $$ {#eq:pne-log-convex}
Vậy trên mỗi khoảng mà $y > 0$, hàm $L = \log y$ có $L'' = \frac{y y'' - (y')^2}{y^2} \ge 0$.

*Bước 3: không điểm đầu tiên.* Giả sử $y(t_1) > 0$ với một $t_1 \in [0, T)$ nào đó. Tập các không điểm của $y$ trong $[t_1, T]$ là tập đóng, và nó chứa $T$. Gọi $t_2 > t_1$ là phần tử nhỏ nhất của nó. Trên $[t_1, t_2)$ ta có $y > 0$, nên $L$ lồi ở đó và nằm phía trên tiếp tuyến của nó tại $t_1$:
$$ \log y(t) \ge \log y(t_1) + \frac{y'(t_1)}{y(t_1)} (t - t_1) , \qquad t_1 \le t < t_2 . $$ {#eq:pne-tangent}
Khi $t \to t_2$, vế phải có giới hạn hữu hạn. Nhưng $y(t) \to y(t_2) = 0$, nên vế trái dần tới $-\infty$. Đây là một mâu thuẫn. Vậy $y = 0$ trên $[0, T]$, và $w = 0$.
:::

Chứng minh dùng $\partial_\nu w$ trên biên và $\nabla w_t$ trong $U$, và đó là lý do ta đòi hỏi lớp $C^2$ đến tận $\partial U$ và đến tận $t = 0$. Nếu lớp này chỉ được cho khi $t > 0$, cùng với tính liên tục tại $t = 0$, hãy áp dụng định lý trên $[\varepsilon, T]$.

Tiếp tuyến @eq:pne-tangent cho biết nhiều hơn tính duy nhất. Theo @eq:pne-first-derivative, hệ số góc của nó tại $t_1 = 0$ bằng $-2Q$, trong đó $Q = D(w) / \lVert w \rVert^2$ là thương Rayleigh của giá trị ban đầu. Vậy một dòng nhiệt không tắt nhanh hơn $e^{-Qt}$:
$$ e^{-Qt} \, \lVert w(\cdot, 0) \rVert \le \lVert w(\cdot, t) \rVert \le e^{-\lambda_1 t} \, \lVert w(\cdot, 0) \rVert . $$ {#eq:pne-two-sided}
Vì $L' = -2 D(w)/\lVert w \rVert^2$ tăng, thương Rayleigh giảm theo thời gian (@fig:pne-log-convex).

::: figure fig:pne-log-convex {fig=n9-pne-log-convex width=0.8}
Lôgarit của $\lVert u(\cdot, t) \rVert$ với ba nghiệm của phương trình truyền nhiệt trên $(0, 1)$ có giá trị $0$ tại hai đầu. Mỗi giá trị ban đầu có chuẩn $1$: $\sqrt2 \sin \pi x$, $\sqrt2 \sin 3\pi x$, và hỗn hợp $\sqrt2 \, (0.1 \sin \pi x + \sqrt{0.99} \sin 3\pi x)$. Hệ số góc của các đường thẳng là $-\pi^2$ và $-9\pi^2$.
:::

Tính lồi cũng đặt $L$ nằm dưới dây cung của nó từ $t = 0$ đến $t = T$, tức là
$$ \lVert w(\cdot, t) \rVert \le \lVert w(\cdot, 0) \rVert^{1 - t/T} \, \lVert w(\cdot, T) \rVert^{t/T} . $$ {#eq:pne-interpolation}
Giả sử ta biết một cận $\lVert w(\cdot, 0) \rVert \le M$ và đo hiện tại với sai số $\lVert w(\cdot, T) \rVert \le \delta$. Khi đó quá khứ tại thời điểm $t > 0$ được biết với sai số không quá $M^{1 - t/T} \delta^{t/T}$. Đại lượng này dần tới $0$ cùng với $\delta$, nhưng chậm khi $t$ nhỏ, và tại $t = 0$ nó không cho gì cả. Vậy bài toán ngược thời gian trở nên ổn định, theo một nghĩa yếu, ngay khi ta biết vật có thể đã nóng đến mức nào. Điều này không mâu thuẫn với @ex:pht-backward: một sóng ngắn, bây giờ nhỏ nhưng trước đây rất lớn, phá vỡ cận $M$.

::: check chk:pne-backward
1. Cho $w = e^{-\pi^2 t} \sin \pi x$ trên $(0, 1)$. Hãy tính $y$, $y'$ và $y''$, và kiểm tra @eq:pne-log-convex.
2. Chứng minh có còn đúng không nếu thay $u_1 = u_2$ trên $\partial U$ bằng $\partial_\nu u_1 = \partial_\nu u_2$?
3. Cho $M = 1$, $T = 1$ và $\delta = 10^{-6}$. Quá khứ tại $t = \frac12$ và tại $t = \frac{1}{10}$ được biết chính xác đến mức nào?
:::
