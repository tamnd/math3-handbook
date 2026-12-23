---
title: "Định lý Hartman-Grobman"
source: content/N4-ordinary-differential-equations/09-linearization/04-lzn-hartman-grobman.md
source_hash: "8c6790c4"
translator: agent
reviewed_by: ""
---

@thm:lzn-attracting bao quát các điểm cân bằng có mọi trị riêng với phần thực âm. Định lý Hartman-Grobman bao quát mọi điểm cân bằng không có trị riêng trên trục ảo. Gần một điểm cân bằng như vậy, dòng phi tuyến là một biến dạng liên tục của dòng tuyến tính. Phép biến dạng biến quỹ đạo thành quỹ đạo và giữ nguyên chiều của thời gian, nhưng nó không nhất thiết trơn.

## Điểm cân bằng hyperbolic

::: definition def:lzn-hyperbolic (Điểm cân bằng hyperbolic)
Một điểm cân bằng $\mathbf{p}$ của @eq:lzn-system là một **điểm cân bằng hyperbolic** nếu không có trị riêng nào của $D\mathbf{f}(\mathbf{p})$ có phần thực bằng $0$.
:::

::: lean def:lzn-hyperbolic
:::

Vậy trong mặt phẳng, các điểm yên ngựa, các điểm nút và các điểm tiêu là hyperbolic, còn các tâm và các điểm cân bằng có một trị riêng bằng không thì không. Cho $A = D\mathbf{f}(\mathbf{p})$ là hyperbolic. *Không gian con ổn định* $E^s$ là tổng các không gian riêng suy rộng (@def:jor-generalized-eigenspace) của các trị riêng có phần thực âm, và *không gian con không ổn định* $E^u$ là tổng các không gian riêng suy rộng của các trị riêng có phần thực dương. Với một cặp trị riêng phức, ta lấy phần thực và phần ảo của các vectơ riêng suy rộng, nên cả hai đều là các không gian con thực. Theo @thm:jor-decomposition chúng bất biến dưới $A$, và
$$ \mathbb{R}^n = E^s \oplus E^u . $$
Trên $E^s$ mọi trị riêng của $A$ có phần thực âm, nên $e^{tA}\mathbf{y} \to \mathbf{0}$ khi $t \to \infty$ với $\mathbf{y} \in E^s$. Trên $E^u$ mọi trị riêng có phần thực dương, và $e^{tA}\mathbf{y} \to \mathbf{0}$ khi $t \to -\infty$. Mọi nghiệm khác của $\mathbf{y}' = A\mathbf{y}$ không bị chặn theo cả hai chiều thời gian. Tại một điểm yên ngựa trong mặt phẳng, $E^s$ và $E^u$ là hai đường thẳng vectơ riêng.

## Liên hợp tôpô

Khái niệm đúng của “trông giống” so sánh hai dòng gần hai điểm cân bằng, sai khác một phép đổi tọa độ liên tục.

::: definition def:lzn-conjugate (Liên hợp tôpô)
Cho $\varphi_t$ là dòng của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ và $\psi_t$ là dòng của $\mathbf{y}' = \mathbf{g}(\mathbf{y})$, với các điểm cân bằng $\mathbf{p}$ và $\mathbf{q}$. Một **liên hợp tôpô** gần $\mathbf{p}$ và $\mathbf{q}$ là một phép đồng phôi $\mathbf{h} \colon U \to V$ giữa các lân cận mở $U$ của $\mathbf{p}$ và $V$ của $\mathbf{q}$, với $\mathbf{h}(\mathbf{p}) = \mathbf{q}$, sao cho
$$ \mathbf{h}(\varphi_t(\mathbf{x})) = \psi_t(\mathbf{h}(\mathbf{x})) $$ {#eq:lzn-conjugacy}
với mọi $\mathbf{x} \in U$ và $t$ với $\varphi_s(\mathbf{x}) \in U$ với mọi $s$ nằm giữa $0$ và $t$. Khi đó hai điểm cân bằng là **liên hợp tôpô**.
:::

::: lean def:lzn-conjugate
:::

Điều kiện này nói rằng $\mathbf{h}$ biến mỗi đoạn của một quỹ đạo nằm trong $U$ thành một đoạn của một quỹ đạo nằm trong $V$, với cùng các thời gian. Vậy $\mathbf{h}$ biến điểm cân bằng thành điểm cân bằng và quỹ đạo tuần hoàn thành quỹ đạo tuần hoàn, và biến một nghiệm trong $U$ dần tới $\mathbf{p}$ thành một nghiệm dần tới $\mathbf{q}$. Trong số chiều một, có thể viết ra liên hợp một cách tường minh.

::: proposition prop:lzn-one-dimension (Các điểm cân bằng trên một đường thẳng)
Cho $f$ thuộc lớp $C^1$ trên một khoảng mở, với $f(p) = 0$ và $a = f'(p) \ne 0$. Khi đó $p$, như một điểm cân bằng của $x' = f(x)$, liên hợp tôpô với $0$, như một điểm cân bằng của $y' = a y$.
:::

::: proof
Cho $a < 0$; trường hợp $a > 0$ suy ra bằng cách đảo ngược thời gian trong cả hai phương trình. Chọn $\delta > 0$ sao cho $f < 0$ trên $(p, p + \delta]$ và $f > 0$ trên $[p - \delta, p)$, và $|f(s)| \le 2|a| \, |s - p|$ trên $[p - \delta, p + \delta]$. Điều này làm được vì $f(s) = a(s - p) + o(s - p)$. Với $x \in (p, p + \delta]$ đặt
$$ T(x) = \int_{p + \delta}^{x} \frac{ds}{f(s)} . $$
Hàm dưới dấu tích phân âm, và $x < p + \delta$, nên $T(x) \ge 0$. $T$ liên tục và giảm ngặt, $T(p + \delta) = 0$, và $T(x) \ge \frac{1}{2|a|} \ln \frac{\delta}{x - p} \to \infty$ khi $x \to p$. Theo @thm:foe-phase-line, một nghiệm xuất phát trong $(p, p + \delta]$ nằm lại trong khoảng này và giảm. Dọc theo nó $\frac{d}{dt} T(x(t)) = x'(t)/f(x(t)) = 1$, nên
$$ T(\varphi_t(x)) = T(x) + t $$
chừng nào nghiệm còn nằm trong $(p, p + \delta]$: $T$ là thời gian cần để đi từ $p + \delta$ tới $x$. Đặt $h(x) = \delta e^{a T(x)}$ trên $(p, p + \delta]$. Nó biến khoảng này một cách liên tục và tăng lên $(0, \delta]$, và
$$ h(\varphi_t(x)) = \delta e^{a T(x) + a t} = e^{a t} h(x) . $$
Trên $[p - \delta, p)$ định nghĩa $h(x) = -\delta e^{a T_-(x)}$ với $T_-(x) = \int_{p - \delta}^x ds / f(s)$ theo cùng cách, và đặt $h(p) = 0$. Khi đó $h$ là một song ánh tăng từ $[p - \delta, p + \delta]$ lên $[-\delta, \delta]$, liên tục tại $p$ vì $T(x) \to \infty$, nên là một phép đồng phôi. Thu hẹp lên khoảng mở $U = (p - \delta, p + \delta)$, nó thỏa mãn @eq:lzn-conjugacy với $\psi_t(y) = e^{at} y$.
:::

## Định lý

::: theorem thm:lzn-hartman-grobman (Định lý Hartman-Grobman)
Cho $\mathbf{f}$ thuộc lớp $C^1$ trên tập mở $W \subseteq \mathbb{R}^n$, và cho $\mathbf{p}$ là một điểm cân bằng hyperbolic của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ với $A = D\mathbf{f}(\mathbf{p})$. Khi đó $\mathbf{p}$, như một điểm cân bằng của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, liên hợp tôpô với $\mathbf{0}$, như một điểm cân bằng của tuyến tính hóa $\mathbf{y}' = A\mathbf{y}$.
:::

Ta không trình bày chứng minh, chứng minh có trong [@teschl2012, Section 9.3], theo [@hartman1960] và [@grobman1959]. Kế hoạch của nó như sau. Viết $\mathbf{f}(\mathbf{p} + \mathbf{y}) = A\mathbf{y} + \mathbf{r}(\mathbf{y})$ và thay $\mathbf{r}$ ở ngoài một quả cầu nhỏ bằng một hàm Lipschitz toàn cục với một hằng số nhỏ. Hệ mới trùng với hệ cũ ở gần $\mathbf{p}$ và có một dòng toàn cục. Ánh xạ thời gian $1$ của nó là $e^{A} + \mathbf{F}$ với một $\mathbf{F}$ bị chặn có hằng số Lipschitz nhỏ, và $e^A$ không có trị riêng nào có môđun $1$. Ta tìm $\mathbf{h} = I + \mathbf{u}$ với một $\mathbf{u}$ liên tục bị chặn và $\mathbf{h} \circ (e^A + \mathbf{F}) = e^A \circ \mathbf{h}$. Tách $\mathbf{u}$ thành các phần của nó trong $E^s$ và $E^u$ biến điều này thành một phương trình điểm bất động, mà nguyên lý ánh xạ co @thm:cmap-banach giải được trong không gian các hàm liên tục bị chặn, như trong chứng minh của @prop:lzn-planar-saddle. Một bước lấy trung bình nữa làm cho $\mathbf{h}$ liên hợp toàn bộ các dòng chứ không chỉ các ánh xạ thời gian $1$. @exr:lzn-hartman-paper đi qua bài báo này.

## Liên hợp giữ lại những gì

Một liên hợp biến một nghiệm dần tới $\mathbf{p}$ thành một nghiệm dần tới $\mathbf{0}$, và một nghiệm rời một lân cận thành một nghiệm rời đi. Vậy gần một điểm cân bằng hyperbolic, tuyến tính hóa quyết định:

1. mọi nghiệm ở gần đều dần tới $\mathbf{p}$ (mọi phần thực âm), mọi nghiệm đều rời đi (mọi phần thực dương), hay một số dần tới $\mathbf{p}$ và một số rời đi (cả hai dấu), và
2. số chiều của các tập điểm mà nghiệm của chúng dần tới $\mathbf{p}$ khi $t \to \infty$ hoặc khi $t \to -\infty$. Đây là ảnh của $E^s$ và $E^u$ qua một phép đồng phôi, nên chúng là các đa tạp tôpô có số chiều $\dim E^s$ và $\dim E^u$.

Liên hợp quên đi mọi thứ mà một phép đồng phôi có thể uốn cong. Một điểm nút ổn định và một điểm tiêu ổn định là liên hợp tôpô: ánh xạ $\mathbf{y} \mapsto R(\theta(|\mathbf{y}|))\mathbf{y}$, quay mỗi đường tròn một góc phụ thuộc vào bán kính, có thể tháo các đường xoắn ốc, và @exr:lzn-sinks-conjugate thực hiện điều này. Tốc độ tiến tới cũng bị mất. Trong số chiều một, $x' = -x$ và $x' = -2x$ liên hợp qua $h(x) = x |x|$, vì $h(e^{-t} x) = e^{-2t} h(x)$. Nghịch đảo của $h$ không khả vi tại $0$, và không liên hợp nào có thể khả vi với nghịch đảo khả vi, vì đạo hàm của nó tại $0$ sẽ đưa tốc độ $-1$ thành tốc độ $-2$. Hai hệ trơn có thể chỉ liên hợp qua các phép đồng phôi không phải là vi phôi, nên nói chung không thể cải thiện định lý thành một liên hợp trơn.

## Một ví dụ

Hệ
$$ x' = -x , \qquad y' = y + x^2 $$ {#eq:lzn-quadratic-saddle}
có duy nhất điểm cân bằng $\mathbf{0}$, với $A = \operatorname{diag}(-1, 1)$, một điểm yên ngựa. Hệ này giải được: $x = x_0 e^{-t}$, và phương trình tuyến tính $y' = y + x_0^2 e^{-2t}$ cho
$$ y(t) = \Big( y_0 + \frac{x_0^2}{3} \Big) e^{t} - \frac{x_0^2}{3} e^{-2t} . $$
Nghiệm dần tới $\mathbf{0}$ khi $t \to \infty$ đúng khi $y_0 = -x_0^2/3$, tức là trên parabol $y = -x^2/3$. Nó dần tới $\mathbf{0}$ khi $t \to -\infty$ đúng khi $x_0 = 0$, trên trục $y$. Ánh xạ
$$ \mathbf{h}(x, y) = \Big( x , \; y + \frac{x^2}{3} \Big) $$
là một phép đồng phôi của mặt phẳng, thực ra trơn với nghịch đảo trơn, và với $u = x$, $v = y + x^2/3$,
$$ u' = -x = -u , \qquad v' = y + x^2 - \frac{2x^2}{3} = v . $$
Vậy $\mathbf{h}$ đưa dòng của @eq:lzn-quadratic-saddle thành dòng của tuyến tính hóa, trên toàn mặt phẳng. Nó nắn thẳng parabol thành trục $u$. @fig:lzn-conjugacy cho thấy chân dung pha tuyến tính và ảnh của nó qua $\mathbf{h}^{-1}$.

::: figure fig:lzn-conjugacy {fig=n4-lzn-conjugacy width=0.8}
Trái: điểm yên ngựa tuyến tính $u' = -u$, $v' = v$ với một lưới và một số quỹ đạo. Phải: ảnh của cùng lưới và các quỹ đạo đó qua $\mathbf{h}^{-1}(u, v) = (u, v - u^2/3)$, chúng là các quỹ đạo của @eq:lzn-quadratic-saddle. Trục $u$ trở thành parabol $y = -x^2/3$ (màu nhấn), tập các điểm mà nghiệm của chúng dần tới điểm yên ngựa.
:::

::: check chk:lzn-hartman-grobman
1. Những điểm cân bằng nào của con lắc tắt dần @eq:lzn-pendulum với $c = 0$ là hyperbolic?
2. Gốc tọa độ của $x' = -x$ có liên hợp với gốc tọa độ của $x' = -x^3$ không? Gốc tọa độ của $x' = -x$ có liên hợp với gốc tọa độ của $x' = x$ không?
3. Tìm $E^s$ và $E^u$ với $A = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$.
:::
