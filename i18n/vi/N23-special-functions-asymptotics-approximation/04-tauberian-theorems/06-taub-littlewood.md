---
title: "Trở lại định lý Littlewood"
source: content/N23-special-functions-asymptotics-approximation/04-tauberian-theorems/06-taub-littlewood.md
source_hash: "90741b72"
translator: agent
reviewed_by: ""
---

## Nhân của các trung bình Abel

Trong @sec:taub-opening, ta đã viết các trung bình Abel của một chuỗi thành một tích chập. Bây giờ ta có thể xử lý chúng bằng định lý Pitt. Ta chỉ cần xét một biến đổi Fourier.

::: proposition prop:taub-abel-kernel (Nhân của phương pháp Abel) {lean="none: Mathlib có tích phân gamma, và không có định lý Tauber nào dùng nhân này"}
Đặt $k(v) = e^{-v} \exp(-e^{-v})$ với $v \in \mathbb{R}$. Khi đó $k > 0$, $\int_{\mathbb{R}} k \, dv = 1$, và
$$ \hat k(\xi) = \Gamma(1 + 2\pi i \xi) \ne 0 \qquad (\xi \in \mathbb{R}) . $$
:::

::: proof
Ta thế $y = e^{-v}$. Khi đó $dy = -y \, dv$ và $e^{-2\pi i v \xi} = y^{2\pi i \xi}$, nên
$$ \int_{\mathbb{R}} k(v) \, e^{-2\pi i v \xi} \, dv = \int_0^\infty e^{-y} \, y^{2\pi i \xi} \, dy = \Gamma(1 + 2\pi i \xi) . $$
Tích phân hội tụ tuyệt đối, vì $|y^{2\pi i \xi}| = 1$. Với $\xi = 0$, tích phân bằng 1. Hàm gamma không có không điểm (@cor:gz-gamma-no-zeros).
:::

Theo @eq:gmfn-one-line, giá trị tuyệt đối là
$$ |\hat k(\xi)| = \sqrt{\frac{2\pi^2 \xi}{\sinh 2 \pi^2 \xi}} \qquad (\xi \ne 0) . $$ {#eq:taub-abel-kernel-size}
Giá trị này không bao giờ bằng 0, nhưng giảm rất nhanh: các giá trị tại $\xi = \frac14, \frac12, 1$ lần lượt là $0.266$, $0.0320$ và $0.000325$. @fig:taub-abel-kernel cho thấy cả hai hàm.

::: figure fig:taub-abel-kernel {fig=n23-taub-abel-kernel width=0.95}
Bên trái: nhân $k(v) = e^{-v} \exp(-e^{-v})$ với giá trị lớn nhất $\frac1e$ tại $v = 0$. Bên phải: giá trị tuyệt đối của biến đổi của nhân này, $|\Gamma(1 + 2\pi i \xi)|$, với $|\xi| \le 1$.
:::

## Một chứng minh thứ hai

::: proof (Một chứng minh thứ hai của @cor:taub-littlewood)
Bằng cách xét phần thực và phần ảo, ta chỉ cần chứng minh cho các $a_n$ thực với $n |a_n| \le C$, trong đó $C > 0$. Cho $f(x) = \sum a_n x^n \to s$ khi $x \to 1-$, đặt $s(t) = \sum_{0 \le n \le t} a_n$ với $t > 0$, và $h(u) = s(e^u)$ với $u \in \mathbb{R}$. Với $u < 0$, đây là hằng số $a_0$. Ta kiểm tra các giả thiết của @thm:taub-pitt.

- *Trung bình có giới hạn.* Theo @eq:taub-abel-convolution, $(k * h)(\ln t) = f(e^{-1/t})$. Biểu thức này tiến tới $s = s \, \hat k(0)$ khi $t \to \infty$.
- *Hàm $h$ bị chặn.* Hàm $f$ liên tục trên $[0, 1)$ và có giới hạn tại 1, nên $|f| \le M$ với một số $M$ nào đó. Theo @eq:taub-bounded-sums, $|s_N| \le M + 2C$ với mọi $N \ge 1$, và $|s_0| = |f(0)| \le M$.
- *Hàm $h$ giảm chậm.* Ta đã chứng minh tính chất này sau @eq:taub-slowly-sums, từ $n a_n \ge -C$.
- *Biến đổi $\hat k$ không có không điểm.* Đây là @prop:taub-abel-kernel.

Vậy $h(u) \to s$ khi $u \to \infty$, tức là $s_n \to s$.
:::

Chứng minh chỉ dùng cận hai phía $n |a_n| \le C$ ở một chỗ duy nhất, để có tính bị chặn của $h$. Nếu ta chỉ biết $n a_n \ge -C$ thì @eq:taub-bounded-sums không áp dụng được, và phải có một lập luận khác để chỉ ra rằng $h$ bị chặn. Trong @exr:taub-lambert có một lập luận như vậy cho một phương pháp khác. Chứng minh của @thm:taub-hardy-littlewood không cần bước này.

## Các phương pháp khả tổng khác

Ta được thêm gì, khi đã biết định lý rồi? Chứng minh của Karamata phụ thuộc vào các lũy thừa $x^n$. Chứng minh mới dùng được cho mỗi nhân $k \in L^1(\mathbb{R})$ mà biến đổi không có không điểm. Như trước, ta cần $s(t)$ bị chặn và $h$ giảm chậm. Sau đây là ba phương pháp gán cho một chuỗi giá trị $s$ nếu một trung bình của $s(t)$ tiến tới $s$.

| Phương pháp | trung bình tại $t$ | nhân $k(v)$ | $\hat k(\xi)$ |
| --- | --- | --- | --- |
| trung bình cộng | $\frac1t \int_0^t s(y) \, dy$ | $e^{-v}$ với $v \ge 0$, và 0 với $v < 0$ | $\frac{1}{1 + 2\pi i \xi}$ |
| Abel | $\frac1t \int_0^\infty s(y) e^{-y/t} \, dy$ | $e^{-v} \exp(-e^{-v})$ | $\Gamma(1 + 2\pi i \xi)$ |
| Lambert | @exr:taub-lambert | xem bài tập đó | $2\pi i \xi \, \Gamma(1 + 2\pi i \xi) \, \zeta(1 + 2\pi i \xi)$ với $\xi \ne 0$, và 1 với $\xi = 0$ |

Hàng cuối gây bất ngờ: hàm zeta xuất hiện, trên chính đường thẳng mà hàm này không có không điểm. Vì vậy định lý cho [[lambert-summability|phương pháp Lambert]] mạnh ngang với định lý số nguyên tố (@exr:taub-mobius-sum). Các phương pháp tổng quát dùng một nhân là chủ đề của @sec:smby-kernel.

::: check chk:taub-littlewood
1. Kiểm tra hàng đầu tiên của bảng: viết $\frac1t \int_0^t s(y) \, dy$ dưới dạng $(k * h)(\ln t)$ và tính $\hat k$.
2. Hàm $h$ bị chặn và giảm chậm, và $\int_{\mathbb{R}} e^{-v} \exp(-e^{-v}) h(x - v) \, dv \to 2$ khi $x \to \infty$. Ta suy ra được gì?
3. Theo @prop:taub-abel-kernel, biến đổi tại $\xi = 1$ có giá trị tuyệt đối khoảng $0.0003$. Kết quả này có nghĩa gì đối với các trung bình Abel của hàm $h(u) = \cos 2 \pi u$?
:::
