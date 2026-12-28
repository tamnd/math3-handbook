---
title: "Hội tụ nhanh đến đâu?"
source: content/N23-special-functions-asymptotics-approximation/13-jackson-and-bernstein/01-jkbn-opening.md
source_hash: "7673df75"
translator: agent
reviewed_by: ""
---

## Tốc độ của các đa thức Bernstein

N1 chứng minh định lý Weierstrass bằng các [[bernstein-polynomial|đa thức Bernstein]]. Với $f \in C[0, 1]$ và $n \ge 1$,
$$ B_n f(x) = \sum_{k=0}^n f \Big( \frac kn \Big) \, b_{n,k}(x) , \qquad b_{n,k}(x) = \binom nk x^k (1 - x)^{n-k} . $$
Khi đó $B_n f \to f$ đều (@thm:weierstrass-approximation). Muốn có một sai số cho trước thì $n$ phải lớn đến đâu? Như trong N1, ta thử với $f(x) = |x - \frac12|$, ở đây với $n$ chẵn (@fig:jkbn-bernstein).

::: figure fig:jkbn-bernstein {fig=n23-jkbn-bernstein width=0.72}
Hàm $f(x) = |x - \frac12|$ trên $[0, 1]$ và các đa thức Bernstein $B_n f$ của nó với $n = 4$ (chấm chấm), $16$ (nét đứt) và $64$ (nét liền). Tất cả đều chạm vào $f$ ở hai đầu, và sai số lớn nhất tại $\frac12$. Các giá trị của sai số tại điểm này là $0.1875$, $0.0982$ và $0.0497$.
:::

Sai số lớn nhất đạt tại $x = \frac12$, và tại đó sai số là $2^{-n-1} \binom{n}{n/2}$ (@exr:jkbn-convex).

| $n$ | $4$ | $16$ | $64$ | $256$ |
| --- | --- | --- | --- | --- |
| $\lVert B_n f - f \rVert$ | $0.1875$ | $0.0981903$ | $0.0496734$ | $0.0249096$ |

Để giảm sai số đi một nửa, ta phải lấy $n$ lớn gấp bốn lần. Vậy sai số có cỡ $n^{-1/2}$. Các đa thức tốt nhất làm được tốt hơn: đa thức tốt nhất bậc 16 có sai số $0.00873$ trên $[0, 1]$. Số này là một nửa của $E_{16}(|x|)$, vì $[0, 1]$ có độ dài bằng một nửa độ dài của $[-1, 1]$.

Hai định lý giải thích bảng này. Gọi $\omega(f, \delta)$ là [[modulus-of-continuity|môđun liên tục]] của $f$, tức là giá trị lớn nhất của $|f(x) - f(y)|$ với $|x - y| \le \delta$ (@def:mcont-modulus).

::: theorem thm:jkbn-popoviciu (Popoviciu) {lean="none: Mathlib có sự hội tụ đều dưới tên bernsteinApproximation_uniform và không có tốc độ nào; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $f \in C[0, 1]$ và $n \ge 1$. Khi đó $|B_n f(x) - f(x)| \le \frac32 \, \omega \big( f, n^{-1/2} \big)$ với mọi $x \in [0, 1]$.
:::

::: proof
Đặt $\delta = n^{-1/2}$ và cho $x, y \in [0, 1]$. Ta chia đoạn nằm giữa $x$ và $y$ thành $m$ phần bằng nhau, trong đó $m$ là số nguyên nhỏ nhất với $m \ge 1$ và $m \delta \ge |y - x|$. Khi đó $m \le 1 + \sqrt n \, |y - x|$, và $f$ thay đổi nhiều nhất là $\omega(f, \delta)$ trên mỗi phần. Vậy $|f(y) - f(x)| \le (1 + \sqrt n \, |y - x|) \, \omega(f, \delta)$. Ta lấy $y = \frac kn$, nhân với $b_{n,k}(x) \ge 0$ rồi cộng lại. Vì $\sum_k b_{n,k}(x) = 1$ nên
$$ |B_n f(x) - f(x)| \le \Big( 1 + \sqrt n \sum_{k=0}^n \Big| \frac kn - x \Big| \, b_{n,k}(x) \Big) \, \omega(f, \delta) . $$
Theo bất đẳng thức Cauchy-Schwarz và @lem:fs-bernstein-moments, tổng này không vượt quá
$$ \Big( \sum_{k=0}^n \Big( \frac kn - x \Big)^2 b_{n,k}(x) \Big)^{1/2} = \Big( \frac{x (1 - x)}{n} \Big)^{1/2} \le \frac{1}{2 \sqrt n} . $$
:::

Đối với $|x - \frac12|$, định lý cho cận $\frac32 n^{-1/2}$, còn sai số thật là khoảng $0.4 \, n^{-1/2}$. Một hàm trơn hơn cho kết quả tốt hơn, nhưng chỉ đến một mức nào đó.

::: theorem thm:jkbn-voronovskaya (Voronovskaya) {lean="none: Mathlib không có công thức tiệm cận nào cho các đa thức Bernstein; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $f$ là một hàm bị chặn trên $[0, 1]$, và giả sử $f''(x)$ tồn tại tại một điểm $x \in [0, 1]$. Khi đó
$$ \lim_{n \to \infty} n \big( B_n f(x) - f(x) \big) = \frac{x (1 - x)}{2} f''(x) . $$
:::

::: proof
Đặt $X = x(1 - x)$. Nếu $x$ bằng 0 hoặc 1, thì $B_n f(x) = f(x)$, và cả hai vế bằng 0. Xét $0 < x < 1$.

*Các mômen.* Đặt $\mu_m = \sum_k (k - nx)^m \, b_{n,k}(x)$. Theo @lem:fs-bernstein-moments ta có $\mu_0 = 1$, $\mu_1 = 0$ và $\mu_2 = nX$. Vì $X \, b_{n,k}'(x) = (k - nx) \, b_{n,k}(x)$, lấy đạo hàm của tổng ta được $\mu_{m+1} = X (\mu_m' + n m \, \mu_{m-1})$. Vậy
$$ \mu_3 = nX (1 - 2x) , \qquad \mu_4 = 3 n^2 X^2 + nX (1 - 6X) \le n^2 , $$
vì $X \le \frac14$.

*Công thức Taylor.* Vì $f''(x)$ tồn tại, @thm:taylor-peano cho
$$ f(y) = f(x) + f'(x) (y - x) + \tfrac12 f''(x) (y - x)^2 + r(y) (y - x)^2 , \qquad r(y) \to 0 \ \text{ khi } y \to x . $$
Ta đặt $r(x) = 0$. Hàm $r$ nhỏ ở gần $x$. Ở xa $x$, hàm này bị chặn vì $f$ bị chặn. Vậy $|r| \le R$ trên $[0, 1]$ với một $R$ nào đó. Ta đặt $y = \frac kn$, nhân với $b_{n,k}(x)$ rồi cộng lại:
$$ n \big( B_n f(x) - f(x) \big) = \frac X2 f''(x) + n \sum_{k=0}^n r \Big( \frac kn \Big) \Big( \frac kn - x \Big)^2 b_{n,k}(x) . $$

*Tổng cuối cùng.* Cho $\varepsilon > 0$, và chọn $\delta > 0$ sao cho $|r(y)| \le \varepsilon$ khi $|y - x| \le \delta$. Các số hạng với $|\frac kn - x| \le \delta$ đóng góp nhiều nhất là $\varepsilon n \cdot \frac{\mu_2}{n^2} \le \varepsilon$. Trong các số hạng khác, $(\frac kn - x)^2 \le \delta^{-2} (\frac kn - x)^4$. Vậy chúng đóng góp nhiều nhất là $n R \, \delta^{-2} \, \frac{\mu_4}{n^4} \le \frac{R}{n \delta^2}$, và số này tiến tới 0.
:::

::: example ex:jkbn-voronovskaya (Hàm mũ tại $\frac12$)
Với $f(x) = e^x$ ta có $B_n f(x) = (1 - x + x e^{1/n})^n$ theo định lý nhị thức. Các số $n (B_n f(\frac12) - e^{1/2})$ là $0.207297$ với $n = 10$ và $0.206218$ với $n = 100$. Giới hạn là $\frac18 \sqrt e = 0.206090$.
:::

Vậy sai số của $B_n f$ có cỡ $\frac1n$ ngay cả đối với một đa thức như $x^2$. Không độ trơn nào cho kết quả tốt hơn.

## Những câu hỏi của ta

Các đa thức Bernstein là một phương pháp. Bây giờ ta hỏi nói chung có thể đạt được những gì, và ta dùng các số $E_n(f)$ của xấp xỉ tốt nhất.

1. *Các định lý thuận.* Nếu $f$ có một độ trơn nào đó, thì $E_n(f)$ phải tiến tới 0 nhanh đến đâu?
2. *Các định lý ngược.* Nếu $E_n(f)$ tiến tới 0 với một tốc độ nào đó, thì $f$ phải trơn đến đâu?

Đối với các hàm có chu kỳ $2\pi$ và các đa thức lượng giác, hai câu trả lời khớp với nhau hoàn toàn. Các định lý thuận mang tên Jackson [@jackson1912], và các định lý ngược mang tên Bernstein. Ta bắt đầu với những cách đo độ trơn thích hợp.

::: check chk:jkbn-opening
1. Sai số của $B_n f$ đối với $|x - \frac12|$ là $0.0249$ khi $n = 256$. Với $n$ vào khoảng bao nhiêu thì sai số là $0.001$?
2. Định lý Voronovskaya có thừa số $x(1 - x)$. Điều này nói gì về sai số ở gần hai đầu?
:::
