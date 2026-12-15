---
title: Lấy mẫu loại bỏ
source: content/P1-probability/13-simulation/04-sim-rejection.md
source_hash: "c7d99d02"
translator: agent
reviewed_by: ""
---

Phép biến đổi ngược cần hàm phân vị, và nhiều phân phối không có hàm phân vị ở dạng dùng được. Mật độ của phân phối $\operatorname{Beta}(2, 4)$ là đa thức $20 x (1 - x)^3$, nhưng hàm phân phối của nó là một đa thức bậc 5, và hàm ngược của nó không có công thức. Lấy mẫu loại bỏ chỉ cần mật độ, và một phân phối đơn giản hơn nằm phía trên nó. Ý tưởng này đã cũ: John von Neumann mô tả nó năm 1951, trong cùng bài báo với bộ sinh bình phương giữa của ông [@vonneumann1951].

## Bộ lấy mẫu

Cho $f$ là mật độ mà ta muốn, mật độ mục tiêu, và $g$ là một mật độ mà ta lấy mẫu được, mật độ đề xuất. Giả sử có một hằng số $M$ với
$$ f(x) \le M g(x) \quad \text{với mọi } x . $$ {#eq:sim-envelope}
Hàm $M g$ là hàm bao. Vì cả $f$ và $g$ đều có tích phân bằng 1, $M \ge 1$, với $M = 1$ chỉ khi $f = g$.

::: definition def:rejection-sampler (Bộ lấy mẫu loại bỏ)
Cho $f$, $g$ và $M$ thỏa mãn @eq:sim-envelope. **Bộ lấy mẫu loại bỏ** cho $f$ với đề xuất $g$ lặp lại các bước sau: rút $Y$ với mật độ $g$ và $V$ đều trên $[0, 1]$, độc lập với $Y$ và với mọi lần rút trước đó. Nếu $V M g(Y) \le f(Y)$, bộ lấy mẫu chấp nhận và trả về $X = Y$. Nếu không, nó loại bỏ và bắt đầu lại. Chi phí $N$ của nó là số vòng cho đến lần chấp nhận đầu tiên.
:::

Hình ảnh đằng sau phương pháp là diện tích dưới một đồ thị. Điểm $(Y, V M g(Y))$ có phân phối đều dưới đồ thị của $M g$: tọa độ thứ nhất của nó có mật độ $g$, và khi biết tọa độ thứ nhất, chiều cao của nó có phân phối đều tới $M g(Y)$. Phép kiểm tra giữ lại các điểm dưới đồ thị của $f$. Các điểm này có phân phối đều dưới $f$, và tọa độ thứ nhất của một điểm đều dưới đồ thị của $f$ có mật độ $f$. @fig:rejection cho thấy các điểm.

::: figure fig:rejection {fig=p1-rejection width=1}
Lấy mẫu loại bỏ cho $\operatorname{Beta}(2, 4)$, với $f(x) = 20 x (1 - x)^3$, từ mật độ đều $g = 1$ trên $[0, 1]$ với $M = 2.109375$, giá trị lớn nhất của $f$. (a) 600 đề xuất $(Y, V M)$. 279 điểm dưới $f$ được chấp nhận (tô đặc), các điểm khác bị loại bỏ (rỗng). Số lần chấp nhận kỳ vọng là $600 / M \approx 284$. (b) Tổ chức đồ của các giá trị được chấp nhận trong $10^4$ đề xuất, so với $f$.
:::

## Tính đúng đắn và chi phí

::: theorem thm:rejection-correct (Lấy mẫu loại bỏ là đúng)
Cho $f$, $g$ và $M$ thỏa mãn @eq:sim-envelope, và chạy bộ lấy mẫu loại bỏ. Khi đó:

1. Mỗi vòng chấp nhận với xác suất $\frac1M$, và $N$ có phân phối hình học với tham số $\frac1M$. Vậy $\mathbb{E}[N] = M$.
2. Đầu ra $X$ có mật độ $f$.
3. $X$ và $N$ độc lập.
:::

::: proof
Xét một vòng với các lần rút $Y$ và $V$. Cho $a(y) = f(y) / (M g(y))$ tại nơi $g(y) > 0$, và $a(y) = 0$ tại nơi $g(y) = 0$. Theo @eq:sim-envelope, $0 \le a(y) \le 1$, và $f(y) = 0$ tại nơi $g(y) = 0$. Vòng chấp nhận khi $V \le a(Y)$. Theo @thm:independence-product-density, cặp $(Y, V)$ có mật độ đồng thời $g(y)$ với $y \in \mathbb{R}$ và $0 \le v \le 1$. Vậy với mỗi $x$,
$$ \mathbb{P}(Y \le x, \ V \le a(Y)) = \int_{-\infty}^{x} \int_0^{a(y)} g(y) \, dv \, dy = \int_{-\infty}^{x} g(y) a(y) \, dy = \frac1M \int_{-\infty}^{x} f(y) \, dy = \frac{F(x)}{M} , $$ {#eq:sim-accept-joint}
trong đó $F$ là hàm phân phối của $f$. Khi $x \to \infty$, xác suất chấp nhận trong một vòng là $\frac1M$.

Các vòng dùng các lần rút độc lập, nên chúng là các phép thử độc lập, mỗi phép thử thành công với xác suất $\frac1M$. Chi phí $N$ là số thứ tự của lần thành công đầu tiên, một biến ngẫu nhiên hình học với tham số $\frac1M$ (@def:geometric), có trung bình $M$ (@prop:dl-geometric-mean-variance). Đây là phần 1.

Với phần 2 và 3, biến cố $\{N = k, X \le x\}$ nói rằng các vòng $1$ đến $k - 1$ loại bỏ và vòng $k$ chấp nhận với $Y_k \le x$. Theo tính độc lập và @eq:sim-accept-joint,
$$ \mathbb{P}(N = k, \ X \le x) = \Big( 1 - \frac1M \Big)^{k-1} \frac{F(x)}{M} = \mathbb{P}(N = k) \, F(x) . $$
Lấy tổng theo $k \ge 1$: $\mathbb{P}(X \le x) = F(x)$, đó là phần 2. Khi đó đẳng thức cuối cùng trở thành $\mathbb{P}(N = k, X \le x) = \mathbb{P}(N = k) \mathbb{P}(X \le x)$, và đây là tính độc lập của $N$ và $X$ (@thm:jd-independence-criterion).
:::

Phần 3 có một ứng dụng. Thời gian mà một bộ lấy mẫu loại bỏ tiêu tốn không nói gì về giá trị mà nó trả về, nên một vòng chậm không làm chệch mẫu.

::: algorithm alg:rejection (Lấy mẫu loại bỏ)
Đầu vào: mật độ mục tiêu $f$, một mật độ đề xuất $g$ cùng một bộ lấy mẫu của nó, và $M$ với $f \le M g$. Đầu ra: một mẫu của $f$, và số vòng.

1. Với $k = 1, 2, \dots$:
2. | Rút $Y$ từ $g$ và $V$ đều trên $[0, 1)$.
3. | Nếu $V M g(Y) \le f(Y)$, trả về $Y$ và $k$.
:::

Hàm Go `Reject` nhận hai mật độ, bộ lấy mẫu của $g$ và $M$.

```go file=examples/P1/sampling/sampling.go region=reject
for tries := 1; ; tries++ {
    y := draw(rng)
    if rng.Float64()*M*g(y) <= f(y) {
        return y, tries
    }
}
```

Phép kiểm tra được viết là $V M g(Y) \le f(Y)$, không có phép chia. Vậy nó vẫn dùng được tại nơi $g(Y)$ nhỏ hoặc bằng 0.

## Hàm bao tốt nhất

Theo phần 1, chi phí trung bình là $M$ vòng. Vậy hằng số tốt nhất là hằng số nhỏ nhất, $M = \sup_x f(x)/g(x)$, và một đề xuất tốt có hình dạng gần với hình dạng của $f$.

::: example ex:sim-beta-rejection (Một ví dụ mẫu: phân phối Beta(2, 4))
Lấy $f(x) = 20 x (1 - x)^3$ trên $[0, 1]$ và $g = 1$ trên $[0, 1]$. Khi đó $f'(x) = 20 (1 - x)^2 (1 - 4x)$, bằng không tại $x = \frac14$, và giá trị lớn nhất là
$$ M = f\big(\tfrac14\big) = 20 \cdot \frac14 \cdot \frac{27}{64} = \frac{135}{64} = 2.109375 . $$
Mỗi vòng chấp nhận với xác suất $\frac{64}{135} \approx 0.474$, và một mẫu cần trung bình $2.11$ vòng, với hai số đều trong mỗi vòng. Phép thử của `examples/P1/sampling` rút $10^5$ mẫu. Trung bình của chúng là $0.3335$ và phương sai là $0.03182$, so với các giá trị đúng $\frac13$ và $\frac{2}{63} \approx 0.03175$ của @prop:cl-beta-moments. Trung bình mỗi mẫu dùng $2.1121$ vòng.
:::

::: example ex:sim-normal-rejection (Một ví dụ mẫu: các mẫu chuẩn từ các mẫu mũ)
Mật độ nửa chuẩn $f(x) = \sqrt{2/\pi} \, e^{-x^2/2}$ trên $x \ge 0$ là phân phối của $|Z|$ với $Z$ chuẩn tắc. Lấy đề xuất $g(x) = e^{-x}$ trên $x \ge 0$, mà phép biến đổi ngược lấy mẫu được. Tỉ số
$$ \frac{f(x)}{g(x)} = \sqrt{\frac2\pi} \, e^{x - x^2/2} = \sqrt{\frac2\pi} \, e^{\frac12} \, e^{-(x - 1)^2/2} $$
lớn nhất tại $x = 1$, nên $M = \sqrt{2e/\pi} \approx 1.3155$. Phép kiểm tra là $V \le e^{-(Y - 1)^2/2}$. Sau đó một dấu ngẫu nhiên, $+$ hoặc $-$ với xác suất $\frac12$ mỗi dấu, biến $|Z|$ thành $Z$. Tỉ lệ chấp nhận là $1/M \approx 0.760$. Phép thử của gói tìm được $0.7590$ trong $10^5$ mẫu, và các mẫu vượt qua phép kiểm định của @sec:sim-testing so với $\Phi$.
:::

Phép loại bỏ cũng dùng được khi $f$ chỉ được biết sai khác một hằng số. Cho $\tilde f = c f$ với một $c > 0$ chưa biết, và cho $\tilde f \le \tilde M g$. Phép kiểm tra $V \tilde M g(Y) \le \tilde f(Y)$ là phép kiểm tra của @def:rejection-sampler với $M = \tilde M / c$, nên bộ lấy mẫu là đúng. Chỉ có chi phí $\tilde M / c$ là chưa biết, và một lần chạy sẽ đo được nó. Thống kê Bayes luôn gặp những mật độ như vậy: mật độ của một tham số khi biết dữ liệu là một hàm đã biết chia cho một tích phân khó tính. @sec:sim-metropolis xử lý chúng bằng xích Markov.

## Điểm đều và cái giá của số chiều

Để rút một điểm đều trong một miền $A$ nằm trong một hộp $B$, hãy rút các điểm đều trong $B$ cho đến khi có một điểm nằm trong $A$. Đây là phép loại bỏ với $f$ và $g$ là các mật độ đều của $A$ và $B$, và $M = \operatorname{vol}(B) / \operatorname{vol}(A)$. Với đĩa đơn vị trong hình vuông $[-1, 1]^2$, tỉ lệ chấp nhận là $\frac{\pi}{4} \approx 0.785$.

Trong số chiều cao, cùng ý tưởng đó thất bại. Quả cầu đơn vị của $\mathbb{R}^d$ có thể tích $\pi^{d/2} / \Gamma(\frac d2 + 1)$ và hình lập phương $[-1, 1]^d$ có thể tích $2^d$. Với $d = 10$, tỉ lệ chấp nhận là $\frac{\pi^5 / 120}{1024} \approx 0.0025$, và với $d = 20$ nó khoảng $2.5 \cdot 10^{-8}$. Trong số chiều cao, phần lớn thể tích của một hình lập phương nằm ở các góc của nó, xa quả cầu. Một đề xuất tốt phải bám sát mục tiêu, và trong số chiều cao điều này khó. Thuật toán Metropolis của @sec:sim-metropolis là lối thoát thông thường.

::: pitfall pit:sim-wrong-envelope (Một hàm bao quá thấp)
Nếu $f(x) > M g(x)$ tại một số điểm, bộ lấy mẫu vẫn chạy và vẫn trả về các số, nhưng phân phối của chúng sai. Tại những điểm như vậy, xác suất chấp nhận bị chặn ở 1, và đầu ra có mật độ tỉ lệ với $\min(f, M g)$. Không có thông báo lỗi nào cảnh báo điều đó. Hãy kiểm tra @eq:sim-envelope bằng một chứng minh, hoặc ít nhất bằng việc tính $\sup f / g$ trên một lưới mịn, và kiểm định đầu ra như trong @sec:sim-testing.
:::

::: check chk:sim-rejection
1. Một bộ lấy mẫu loại bỏ chấp nhận trung bình 4 trong 10 đề xuất. $M$ bằng bao nhiêu, và xác suất để một mẫu cần nhiều hơn 3 vòng là bao nhiêu?
2. Tìm $M$ tốt nhất cho $f(x) = 6x(1 - x)$ trên $[0, 1]$ với đề xuất đều.
3. Vì sao bộ lấy mẫu không thể dùng $V \le f(Y)$ với $V$ đều trên $[0, 1]$ khi $f$ nhận các giá trị lớn hơn 1?
:::
