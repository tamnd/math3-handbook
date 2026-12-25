---
title: Tính trung bình bằng công thức Itô
source: content/P6-stochastic-calculus/03-ito-formula/07-itof-moments.md
source_hash: "5f07977c"
translator: agent
reviewed_by: ""
---

Công thức Itô biến một câu hỏi về trung bình của $f(B_t)$ thành một phương trình theo $t$. Dùng @eq:itof-brownian, viết $f(B_t)$ thành $f(B_0)$ cộng với một tích phân ngẫu nhiên và một tích phân theo thời gian. Khi tích phân ngẫu nhiên có trung bình $0$, lấy trung bình ta còn lại
$$ \mathbb{E} f(B_t) = \mathbb{E} f(B_0) + \frac12 \int_0^t \mathbb{E} f''(B_s) \, ds , $$
một phương trình nối trung bình của $f$ với trung bình của $f''$. Với các lũy thừa, nó là một hệ thức truy hồi, và với các hàm mũ, nó là một phương trình vi phân. Cả hai đều không cần đến mật độ Gauss, ngoài việc các trung bình là hữu hạn. Phương pháp này cũng dùng được cho các quá trình có phân phối không biết được dưới dạng đóng, chẳng hạn các nghiệm của các phương trình vi phân ngẫu nhiên của Chương 5.

Tích phân ngẫu nhiên có trung bình $0$ khi hàm dưới dấu tích phân của nó thuộc $L^2$: theo @cor:itoi-isometry, nếu $\mathbb{E} \int_0^t H_s^2 \, ds < \infty$ thì $\int_0^t H \, dB$ là giá trị tại thời điểm $t$ của một martingale trong $\mathbb{H}^2$ bắt đầu từ $0$. Ở đây $B$ là một chuyển động Brown trong $\mathbb{R}$ xuất phát từ $0$ (@def:brown-brownian). Mọi lũy thừa $\lvert B_s \rvert^p$ và mọi hàm mũ $e^{c B_s}$ có trung bình hữu hạn, bị chặn khi $s$ thuộc $[0, t]$, vì $B_s$ có phân phối của $\sqrt{s} \, Z$ với $Z$ là một biến chuẩn tắc.

::: proposition prop:itof-moments (Tính các trung bình của chuyển động Brown bằng công thức Itô)
Cho $B$ là một chuyển động Brown trong $\mathbb{R}$ xuất phát từ $0$ và $t \ge 0$.

1. Với $k \ge 0$, $\mathbb{E} B_t^{2k} = (2k - 1)!! \, t^k$, trong đó $(2k - 1)!! = 1 \cdot 3 \cdots (2k - 1)$ và $(-1)!! = 1$, và $\mathbb{E} B_t^{2k + 1} = 0$. Nói riêng, $\mathbb{E} B_t^4 = 3t^2$ và $\mathbb{E} B_t^6 = 15 t^3$.
2. Với $\theta$ thực, $\mathbb{E} e^{\theta B_t} = e^{\theta^2 t / 2}$.
3. $\mathbb{E} \bigl( \int_0^t B_s \, dB_s \bigr)^2 = t^2 / 2$; với $t = 1$, giá trị này là $1/2$.
:::

::: proof
1. Đặt $m_n(t) = \mathbb{E} B_t^n$. Với $n \ge 2$, vì $B_0 = 0$ nên @eq:itof-powers cho
$$ B_t^n = n \int_0^t B_s^{n - 1} \, dB_s + \frac{n(n - 1)}{2} \int_0^t B_s^{n - 2} \, ds . $$
Hàm dưới dấu tích phân của tích phân thứ nhất thỏa mãn $\mathbb{E} \int_0^t B_s^{2n - 2} \, ds = \int_0^t m_{2n - 2}(s) \, ds < \infty$ theo định lý Fubini (@thm:fub-fubini), nên tích phân thứ nhất có trung bình $0$. Dùng định lý Fubini lần nữa để đưa trung bình vào trong tích phân thứ hai, ta được
$$ m_n(t) = \frac{n(n - 1)}{2} \int_0^t m_{n - 2}(s) \, ds \qquad (n \ge 2), $$ {#eq:itof-moment-recursion}
với $m_0 = 1$ và $m_1 = 0$. Các trung bình bậc lẻ bằng $0$, theo quy nạp từ $m_1 = 0$. Với các trung bình bậc chẵn, nếu $m_{2k - 2}(s) = (2k - 3)!! \, s^{k - 1}$ thì
$$ m_{2k}(t) = \frac{2k (2k - 1)}{2} (2k - 3)!! \int_0^t s^{k - 1} \, ds = k (2k - 1) (2k - 3)!! \, \frac{t^k}{k} = (2k - 1)!! \, t^k . $$
2. Đặt $u(t) = \mathbb{E} e^{\theta B_t}$. Áp dụng công thức Itô với $f(x) = e^{\theta x}$, ta được
$$ e^{\theta B_t} = 1 + \theta \int_0^t e^{\theta B_s} \, dB_s + \frac{\theta^2}{2} \int_0^t e^{\theta B_s} \, ds . $$
Trung bình của $e^{2 \theta B_s}$ hữu hạn và bị chặn trên $[0, t]$, nên tích phân ngẫu nhiên có trung bình $0$, và $u(t) = 1 + \frac{\theta^2}{2} \int_0^t u(s) \, ds$. Hàm $u$ hữu hạn và đo được, nên vế phải liên tục theo $t$; vậy $u$ liên tục, vế phải thuộc $C^1$, và $u' = \theta^2 u / 2$ với $u(0) = 1$. Nghiệm duy nhất là $u(t) = e^{\theta^2 t / 2}$.
3. Theo @eq:itoi-bdb, $\int_0^t B \, dB = (B_t^2 - t)/2$. Phần 1 cho
$$ \mathbb{E} \Bigl( \frac{B_t^2 - t}{2} \Bigr)^2 = \frac{\mathbb{E} B_t^4 - 2t \, \mathbb{E} B_t^2 + t^2}{4} = \frac{3t^2 - 2t^2 + t^2}{4} = \frac{t^2}{2} . $$
:::

Phần 3 phù hợp với phép đẳng cự Itô, vốn cho $\int_0^t \mathbb{E} B_s^2 \, ds = t^2/2$ một cách trực tiếp (@eq:itoi-bdb-square với $t = 1$). Hai cách tính này độc lập với nhau: một cách dùng phép đẳng cự cho tích phân, cách kia dùng dạng đóng $(B_t^2 - t)/2$ và mômen bậc bốn. Phần 2 tại $\theta = 1$ cũng cho thấy lần nữa rằng $\mathcal{E}(B)_t = e^{B_t - t/2}$ có trung bình $1$, điểm khởi đầu của @prop:itof-exp-bm.

Hệ thức truy hồi @eq:itof-moment-recursion là nội dung của phương pháp, và nên để ý những gì nó không dùng. Nó không hề nhắc đến mật độ Gauss, mà chỉ cần $\mathbb{E} B_s^{2n - 2}$ hữu hạn. Mỗi bước giảm $n$ tốn một lần lấy tích phân theo thời gian, và $m_0 = 1$ kết thúc quá trình đi xuống. Với một quá trình $X$ có $dX = \sigma(X) \, dB + b(X) \, dt$, các bước đó cho một phương trình của $\mathbb{E} X_t^n$ chứa các trung bình của $X^{n - 1} b(X)$ và $X^{n - 2} \sigma(X)^2$. Khi $b$ và $\sigma^2$ là các đa thức có bậc không quá $1$ và $2$, các phương trình này khép kín theo từng bậc.

::: example ex:itof-sample-moments (Mômen bậc bốn và bậc sáu bằng mô phỏng)
Hàm `Moments` rút $200000$ biến chuẩn tắc $Z$, có phân phối của $B_1$, từ bộ sinh của chương với hạt giống $7$, và lấy trung bình của $Z^4$, $Z^6$ và $e^Z$. Kết quả, cùng với sai số chuẩn của mỗi trung bình:

| Đại lượng | Giá trị chính xác | Trung bình mẫu | Sai số chuẩn |
|---|---|---|---|
| $\mathbb{E} B_1^4$ | $3$ | $3.0153$ | $0.0221$ |
| $\mathbb{E} B_1^6$ | $15$ | $15.1841$ | $0.2254$ |
| $\mathbb{E} e^{B_1}$ | $e^{1/2} = 1.6487$ | $1.6456$ | $0.0049$ |

Cả ba trung bình mẫu cách các giá trị của @prop:itof-moments không quá một sai số chuẩn. Các sai số chuẩn không bằng nhau vì các phương sai không bằng nhau: phương sai của $Z^6$ là $\mathbb{E} Z^{12} - 15^2 = 10395 - 225 = 10170$, theo phần 1 với $k = 6$, và $\sqrt{10170 / 200000} = 0.2255$. Với $Z^4$, cách tính đó cho $\sqrt{(105 - 9)/200000} = 0.0219$, và với $e^Z$, phần 2 cho $\sqrt{(e^2 - e)/200000} = 0.0048$. Ước lượng các mômen bậc cao rất tốn kém, và phần 1 cho biết trước tốn kém đến mức nào.
:::

@fig:itof-moments cho thấy cùng phép so sánh đó theo thời gian: trung bình mẫu của $B_t^4$ trên nhiều quỹ đạo bám theo $3t^2$, và trung bình mẫu của $e^{B_t}$ bám theo $e^{t/2}$.

::: figure fig:itof-moments {fig=p6-itof-moments width=0.95}
(a) Trung bình mẫu của $B_t^4$ trên $4000$ quỹ đạo trên $[0, 2]$ (nét liền) so với $3t^2$ (nét đứt). (b) Trung bình mẫu của $e^{B_t}$ trên cùng các quỹ đạo đó (nét liền) so với $e^{t/2}$ (nét đứt).
:::

::: algorithm alg:itof-moments (Các mômen mẫu của một biến chuẩn tắc)
Với mỗi đại lượng trong ba đại lượng, hàm `Moments` giữ tổng và tổng bình phương của các lần rút; trung bình và sai số chuẩn của nó được tính từ hai tổng này khi kết thúc.

```go file=examples/P6/itoformula/itoformula.go region=moments
for i := 0; i < draws; i += 2 {
    z, w := s.Normals()
    for _, x := range []float64{z, w} {
        x2 := x * x
        v := [3]float64{x2 * x2, x2 * x2 * x2, math.Exp(x)}
        for j := range v {
            sum[j] += v[j]
            sum2[j] += v[j] * v[j]
        }
    }
}
```
:::

::: check chk:itof-moments
1. Vì sao tích phân ngẫu nhiên $\int_0^t B_s^{n - 1} \, dB_s$ có trung bình $0$?
2. @eq:itof-moment-recursion cho $\mathbb{E} B_t^8$ bằng bao nhiêu?
:::
