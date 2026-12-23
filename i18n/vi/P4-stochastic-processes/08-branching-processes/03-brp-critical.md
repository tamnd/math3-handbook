---
title: Một dòng tới hạn tuyệt chủng nhanh đến mức nào
source: content/P4-stochastic-processes/08-branching-processes/03-brp-critical.md
source_hash: "e3b021b4"
translator: agent
reviewed_by: ""
---

Một dòng tới hạn tuyệt chủng hầu chắc chắn, nhưng kích thước trung bình của nó luôn bằng 1. Vậy số ít dòng còn sống tại thời điểm $n$ phải lớn. Mục này tìm xem chúng ít đến đâu và lớn đến đâu.

::: example ex:brp-geometric (Số con có phân phối hình học)
Cho $p_k = 2^{-k-1}$ với $k \ge 0$: đếm số lần ra mặt ngửa trước lần ra mặt sấp đầu tiên của một đồng xu cân đối. Khi đó $f(s) = \frac{1}{2 - s}$, $m = 1$ và $\sigma^2 = 2$. Quy nạp cho các phép lặp
$$ f_n(s) = \frac{n - (n - 1) s}{n + 1 - n s} , \qquad \mathbb{P}(Z_n > 0) = 1 - f_n(0) = \frac{1}{n + 1} . $$
Vì $\mathbb{E}[Z_n] = 1$ nên kích thước trung bình của một dòng còn sống tại thời điểm $n$ là $n + 1$.
:::

Ví dụ trở nên đơn giản khi ta nhìn vào $1/(1 - f_n(0)) = n + 1$. Đại lượng này tăng thêm 1 sau mỗi bước. Với một phân phối tới hạn tổng quát, $1/(1 - f_n(s))$ tăng thêm khoảng $\sigma^2/2$ sau mỗi bước.

::: lemma lem:brp-iterates (Các phép lặp của một phân phối tới hạn) {lean="none: chứng minh cần một ước lượng Taylor của các phép lặp của hàm sinh gần 1, một ước lượng dài mà Lean chưa có"}
Cho $m = 1$ và $0 < \sigma^2 < \infty$. Khi đó, đều theo $s \in [0, 1)$,
$$ \frac1n \Big( \frac{1}{1 - f_n(s)} - \frac{1}{1 - s} \Big) \to \frac{\sigma^2}{2} \qquad (n \to \infty) . $$
:::

::: proof
*Một bước.* Với $s < 1$ đặt
$$ g(s) = \frac{1}{1 - f(s)} - \frac{1}{1 - s} = \frac{f(s) - s}{(1 - s)(1 - f(s))} . $$
Khi $s \uparrow 1$, theo định lý hội tụ đơn điệu, $f'(s) \uparrow \mathbb{E}[\xi] = 1$ và $f''(s) \uparrow \mathbb{E}[\xi(\xi - 1)] = \sigma^2$. Đặt $f(s) = s + \frac{\sigma^2}{2} (1 - s)^2$ với $s > 1$. Khi đó $f$ có đạo hàm cấp hai liên tục trên $(0, \infty)$. Định lý Taylor tại điểm 1 (@thm:taylor-lagrange) cho, với $0 < s < 1$, $f(s) = s + \frac12 f''(\theta) (1 - s)^2$ với $s < \theta < 1$. Khi đó
$$ g(s) = \tfrac12 f''(\theta) \, \frac{1 - s}{1 - f(s)} \to \tfrac12 \sigma^2 \qquad (s \uparrow 1) , $$
vì $\frac{1 - f(s)}{1 - s} \to f'(1) = 1$. Hàm $g$ liên tục trên $[0, 1)$ và có giới hạn hữu hạn tại 1, nên nó bị chặn.

*Nhiều bước.* Tổng của $g(f_j(s)) = \frac{1}{1 - f_{j+1}(s)} - \frac{1}{1 - f_j(s)}$ theo $j = 0, \ldots, n - 1$ thu gọn lại:
$$ \frac{1}{1 - f_n(s)} - \frac{1}{1 - s} = \sum_{j=0}^{n-1} g(f_j(s)) . $$
Cho $\varepsilon > 0$. Vì $f_j(s) \ge f_j(0) \to q = 1$ nên có một $J$ với $\lvert g(f_j(s)) - \frac{\sigma^2}{2} \rvert < \varepsilon$ với mọi $j \ge J$ và mọi $s \in [0, 1)$. Vậy trung bình của $n$ số hạng khác $\frac{\sigma^2}{2}$ không quá $\varepsilon + \frac{J}{n} \sup \lvert g - \frac{\sigma^2}{2} \rvert$, và lượng này nhỏ hơn $2 \varepsilon$ với mọi $n$ đủ lớn và mọi $s$.
:::

Với $s = 0$, bổ đề là một định lý của Kolmogorov.

::: theorem thm:brp-kolmogorov-critical (Sự sống sót của một dòng tới hạn) {lean="none: chứng minh dựa vào ước lượng cho các phép lặp của một phân phối tới hạn, mà Lean chưa có"}
Cho $m = 1$ và $0 < \sigma^2 < \infty$. Khi đó
$$ n \, \mathbb{P}(Z_n > 0) \to \frac{2}{\sigma^2} , \qquad \text{và do đó} \qquad \frac1n \, \mathbb{E}[Z_n \mid Z_n > 0] \to \frac{\sigma^2}{2} . $$
:::

::: proof
Theo @lem:brp-iterates với $s = 0$, ta có $\frac{1}{n \, \mathbb{P}(Z_n > 0)} = \frac{1}{n (1 - f_n(0))} \to \frac{\sigma^2}{2}$. Với giới hạn thứ hai, $1 = \mathbb{E}[Z_n] = \mathbb{E}[Z_n \mid Z_n > 0] \, \mathbb{P}(Z_n > 0)$.
:::

Chứng minh chỉ dùng điều kiện $m = 1$ cùng một phương sai hữu hạn, và không cần mômen bậc ba. @fig:brp-critical cho thấy hai phân phối. Với $p_0 = p_2 = \frac12$, có $\sigma^2 = 1$, tích $n \, \mathbb{P}(Z_n > 0)$ bằng $1.879$ tại $n = 100$ và $1.983$ tại $n = 1000$, trên đường tiến tới 2.

::: figure fig:brp-critical {fig=p4-brp-critical width=1.0 panels=2}
(a) Tích $n \, \mathbb{P}(Z_n > 0)$ với hai phân phối tới hạn. Nó tiến tới $2/\sigma^2$, bằng 1 với phân phối hình học và bằng 2 với phân phối $p_0 = p_2 = \frac12$. (b) Phân phối $p_0 = p_2 = \frac12$ trong 20 000 dòng mô phỏng: các giá trị $Z_{100}/50$ của những dòng còn sống tại $n = 100$, cùng hàm mật độ $e^{-x}$. Sáu giá trị giữa 5 và 7 nằm ngoài hình.
:::

Trong ô (b), $407$ trong số 20 000 dòng mô phỏng còn sống tại $n = 100$. Xác suất đúng $0.01879$ dự đoán $376$, với độ lệch chuẩn $19$. Kích thước trung bình của chúng là $58.7$, và trung bình đúng là $1/0.01879 = 53.2$. Vậy toàn bộ quần thể tại $n = 100$ là con cháu của chỉ khoảng hai phần trăm số cá thể gốc.

Bổ đề đúng với mọi $s$, không chỉ với $s = 0$, nên nó cho nhiều hơn trung bình. Nó cho phân phối giới hạn của kích thước.

::: proposition prop:brp-yaglom (Định luật Yaglom) {lean="none: chứng minh dựa vào ước lượng cho các phép lặp của một phân phối tới hạn, mà Lean chưa có"}
Cho $m = 1$ và $0 < \sigma^2 < \infty$. Khi đó với mỗi $x \ge 0$
$$ \mathbb{P}\Big( \frac{Z_n}{n} > x \;\Big|\; Z_n > 0 \Big) \to e^{-2x/\sigma^2} : $$
khi biết dòng sống sót đến thời điểm $n$, kích thước co giãn $Z_n/n$ có giới hạn là phân phối mũ với trung bình $\frac{\sigma^2}{2}$.
:::

::: proof
Đặt $a = \frac{\sigma^2}{2}$, lấy $u > 0$, và đặt $s_n = e^{-u/n}$. Khi đó $n (1 - s_n) \to u$, và bổ đề, với tính đều của nó theo $s$, cho $\frac{1}{n (1 - f_n(s_n))} \to \frac1u + a$. Vậy
$$ \mathbb{E}\big[ e^{-u Z_n/n} \,\big|\, Z_n > 0 \big] = \frac{f_n(s_n) - f_n(0)}{1 - f_n(0)} = 1 - \frac{1 - f_n(s_n)}{1 - f_n(0)} \to 1 - \frac{a}{1/u + a} = \frac{1}{1 + a u} . $$
Đây là $\mathbb{E}[e^{-uY}]$ với một biến mũ $Y$ có trung bình $a$.

Còn phải đi từ các trung bình này đến các xác suất. Cho $Y_n$ có phân phối của $Z_n/n$ khi biết $Z_n > 0$. Ta biết $\mathbb{E}[h(e^{-Y_n})] \to \mathbb{E}[h(e^{-Y})]$ với $h(y) = y^k$, $k = 0, 1, 2, \ldots$, nên điều này đúng với mọi đa thức $h$. Mỗi hàm liên tục $h$ trên $[0, 1]$ là giới hạn đều của các đa thức (@thm:sw-weierstrass), nên sự hội tụ cũng đúng với nó. Với $x > 0$ và $0 < \delta < x$, lấy một hàm liên tục $h$ có giá trị trong $[0, 1]$, bằng 1 trên $[0, e^{-x}]$ và bằng $0$ trên $[e^{-(x - \delta)}, 1]$. Khi đó
$$ \limsup_n \mathbb{P}(Y_n > x) \le \lim_n \mathbb{E}[h(e^{-Y_n})] = \mathbb{E}[h(e^{-Y})] \le \mathbb{P}(Y \ge x - \delta) . $$
Tương tự, $\liminf_n \mathbb{P}(Y_n > x) \ge \mathbb{P}(Y > x + \delta)$. Cho $\delta \to 0$: phân phối của $Y$ không có nguyên tử. Với $x = 0$, cả hai vế đều bằng 1.
:::

Nếu phương sai vô hạn thì các dòng tuyệt chủng nhanh hơn: $n \, \mathbb{P}(Z_n > 0) \to 0$ (@exr:brp-infinite-variance).

::: check chk:brp-critical
1. Một phân phối tới hạn có $\sigma^2 = 0.5$. Khả năng để một dòng còn sống sau 200 thế hệ là khoảng bao nhiêu, và khi đó trung bình nó lớn đến đâu?
2. Với phân phối hình học, phân phối đúng của $Z_n$ khi biết $Z_n > 0$ là gì?
3. Dòng là tới hạn và bắt đầu với $n$ cá thể thay vì một. Giới hạn của xác suất để nó còn sống tại thời điểm $n$ là gì?
:::
