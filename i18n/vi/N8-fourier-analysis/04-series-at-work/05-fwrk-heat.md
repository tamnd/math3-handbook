---
title: "Phương trình truyền nhiệt trên đường tròn"
source: content/N8-fourier-analysis/04-series-at-work/05-fwrk-heat.md
source_hash: "d04b7c3c"
translator: agent
reviewed_by: ""
---

N2 đã thiết lập [[heat-equation|phương trình truyền nhiệt]] $\kappa T_t = k \Delta T$ (@eq:sg-heat) cho nhiệt độ $T$ của một vật. Trong một vòng mảnh bán kính $1$, nhiệt độ chỉ phụ thuộc vào góc $\theta$ và thời gian $t$, và toán tử Laplace trở thành đạo hàm cấp hai theo $\theta$. Chọn đơn vị thời gian thích hợp, ta có $k/\kappa = 1$. Vậy nhiệt độ $u(\theta, t)$ thỏa mãn @eq:fser-heat, $u_t = u_{\theta\theta}$, và nó có chu kỳ $2\pi$ theo $\theta$. Đây là bài toán mà Fourier đã xuất phát [@fourier1822].

## Tách biến

Fourier tìm các nghiệm có dạng $u = a(t) b(\theta)$. Khi đó $a' b = a b''$, nên $a'/a = b''/b$ ở những nơi cả hai đều khác không. Vế trái chỉ phụ thuộc vào $t$ và vế phải chỉ phụ thuộc vào $\theta$, nên cả hai bằng một hằng số $-\lambda$. Một nghiệm của $b'' = -\lambda b$ có chu kỳ $2\pi$ chỉ tồn tại khi $\lambda = n^2$ với $n$ nguyên, và khi đó $b = e^{in\theta}$ và $e^{-in\theta}$ sinh ra không gian nghiệm. Khi đó $a = e^{-n^2 t}$. Đây là các trị riêng $n^2$ của $-\frac{d^2}{d\theta^2}$ từ Mục 4.2. Tổng của các nghiệm là một nghiệm, và các giá trị ban đầu $u(\theta, 0) = f(\theta)$ đòi hỏi các hệ số $\hat f(n)$. Điều này cho chuỗi @eq:fwrk-heat-series.

Định lý tiếp theo chứng minh rằng phỏng đoán này là một nghiệm, và là nghiệm duy nhất.

::: theorem thm:fwrk-heat (Phương trình truyền nhiệt trên đường tròn) {lean="none: Mathlib has no heat equation on the circle"}
Cho $f$ liên tục trên $\mathbb{T}$ với $\sum_n |\hat f(n)| < \infty$. Định nghĩa $u$ bởi @eq:fwrk-heat-series với $t > 0$, và đặt $u(\theta, 0) = f(\theta)$.

1. Hàm $u$ có đạo hàm riêng mọi cấp trên $\mathbb{T} \times (0, \infty)$, nhận được bằng cách lấy đạo hàm từng số hạng, và $u_t = u_{\theta\theta}$ ở đó.
2. $u(\cdot, t) \to f$ đều khi $t \to 0$, và $u$ liên tục trên $\mathbb{T} \times [0, \infty)$.
3. Nếu $f$ thực thì $\min f \le u \le \max f$.
4. Cho $v$ liên tục trên $\mathbb{T} \times [0, \infty)$ với $v(\cdot, 0) = f$, và giả sử $v_t$, $v_\theta$ và $v_{\theta\theta}$ liên tục trên $\mathbb{T} \times (0, \infty)$ với $v_t = v_{\theta\theta}$. Khi đó $v = u$.
:::

::: proof
Phần 1. Cố định $t_0 > 0$ và các số nguyên $j, l \ge 0$. Lấy đạo hàm số hạng $\hat f(n) e^{-n^2 t} e^{in\theta}$ $j$ lần theo $t$ và $l$ lần theo $\theta$, ta được $\hat f(n) (-n^2)^j (in)^l e^{-n^2 t} e^{in\theta}$. Theo @eq:fser-coefficient-bound, giá trị tuyệt đối của nó không vượt quá $\lVert f \rVert_1 |n|^{2j + l} e^{-n^2 t_0}$ với $t \ge t_0$, và các cận này có tổng hữu hạn. Theo tiêu chuẩn M (@thm:weierstrass-m-test), mọi chuỗi đạo hàm đều hội tụ đều trên $\mathbb{T} \times [t_0, \infty)$. Áp dụng @thm:uniform-limit-derivative lần lượt cho từng biến, $u$ có các đạo hàm riêng này, cho bởi các chuỗi đạo hàm, và chúng liên tục. Mỗi số hạng là nghiệm của phương trình, vì cả hai vế đều cho thừa số $-n^2$, nên $u$ cũng vậy.

Phần 2. Theo @thm:fser-absolute-convergence, $f(\theta) = \sum_n \hat f(n) e^{in\theta}$ với mọi $\theta$. Vậy
$$ |u(\theta, t) - f(\theta)| \le \sum_n |\hat f(n)| \big( 1 - e^{-n^2 t} \big) . $$
Cho $\varepsilon > 0$, và chọn $K$ sao cho $\sum_{|n| > K} |\hat f(n)| < \varepsilon$. Các số hạng với $|n| \le K$ có tổng không vượt quá $(1 - e^{-K^2 t}) \sum_n |\hat f(n)|$, và đại lượng này nhỏ hơn $\varepsilon$ khi $t$ nhỏ. Vậy $|u(\cdot, t) - f| < 2\varepsilon$ khi $t$ nhỏ. Tính liên tục tại một điểm $(\theta_0, 0)$ suy ra từ $|u(\theta, t) - f(\theta_0)| \le \sup |u(\cdot, t) - f| + |f(\theta) - f(\theta_0)|$, và phần 1 cho tính liên tục khi $t > 0$.

Phần 3. Vì $f$ thực nên $\hat f(-n) = \overline{\hat f(n)}$, do đó $u$ thực. Đặt $M = \max f$, và cho $\varepsilon, T > 0$. Hàm $v = u - \varepsilon t$ liên tục trên tập compact $\mathbb{T} \times [0, T]$, nên nó đạt giá trị lớn nhất tại một điểm $(\theta_1, t_1)$ nào đó. Giả sử $t_1 > 0$. Xem như hàm của $\theta$, $v(\cdot, t_1)$ đạt cực đại tại $\theta_1$, nên $v_{\theta\theta}(\theta_1, t_1) \le 0$. Xem như hàm của $t$ trên $(0, T]$, $v(\theta_1, \cdot)$ đạt cực đại tại $t_1$, nên các tỉ sai phân bên trái của nó đều lớn hơn hoặc bằng $0$, và $v_t(\theta_1, t_1) \ge 0$. Khi đó tại điểm này $0 \le v_t - v_{\theta\theta} = u_t - u_{\theta\theta} - \varepsilon = -\varepsilon$, mâu thuẫn. Vậy $t_1 = 0$, và $u - \varepsilon t \le M$ trên $\mathbb{T} \times [0, T]$. Cho $\varepsilon \to 0$, ta được $u \le M$, và cùng lập luận cho $-f$ cho $u \ge \min f$.

Phần 4. Cố định $n$ và đặt $a(t) = \frac{1}{2\pi} \int_{-\pi}^{\pi} v(\theta, t) e^{-in\theta} \, d\theta$. Với $t$ thuộc một khoảng mở bị chặn $J$ có bao đóng nằm trong $(0, \infty)$, $v_t$ bị chặn trên $\mathbb{T} \times J$ nhờ tính liên tục. Vậy @thm:mct-parameter-derivative cho phép ta lấy đạo hàm dưới dấu tích phân. Khi đó @prop:fser-derivative, dùng hai lần cho hàm $v(\cdot, t)$ thuộc lớp $C^2$, cho
$$ a'(t) = \frac{1}{2\pi} \int_{-\pi}^{\pi} v_{\theta\theta}(\theta, t) e^{-in\theta} \, d\theta = -n^2 a(t) . $$
Vậy $e^{n^2 t} a(t)$ là hằng số trên $(0, \infty)$, và $a(t) = e^{-n^2 (t - \tau)} a(\tau)$ với $0 < \tau \le t$. Hàm $v$ liên tục đều trên $\mathbb{T} \times [0, 1]$, nên $a(\tau) \to \hat f(n)$ khi $\tau \to 0$. Do đó $a(t) = e^{-n^2 t} \hat f(n)$, chính là hệ số của $u(\cdot, t)$ theo phần 1. Theo @thm:fser-uniqueness, $v(\cdot, t) = u(\cdot, t)$.
:::

Phần 3 là nguyên lý cực đại: nhiệt độ không bao giờ vượt quá điểm nóng nhất ban đầu. Mục 4.6 mở rộng định lý cho mọi $f$ liên tục, và @exr:fwrk-energy đo sự suy giảm trong $L^2$.

## Sóng vuông

Sóng vuông $w$ của Chương 2 có các hệ số $\frac{2}{\pi i n}$ với $n$ lẻ và $0$ với $n$ chẵn. Tổng các giá trị tuyệt đối của chúng là vô hạn, nên @thm:fwrk-heat không áp dụng được như đã phát biểu. Tuy vậy phần 1 vẫn áp dụng được, vì chứng minh của nó chỉ dùng một cận cho các hệ số. Vậy nhiệt độ xuất phát từ $w$ là trơn với mọi $t > 0$:
$$ u(\theta, t) = \frac{4}{\pi} \sum_{k \text{ lẻ}, \, k > 0} \frac{e^{-k^2 t}}{k} \sin k\theta . $$ {#eq:fwrk-heat-square}
@fig:fwrk-heat vẽ nó. Các bước nhảy biến mất ngay lập tức, đồ thị dẹt dần, và khi $t$ lớn chỉ còn lại sóng đầu tiên $\frac{4}{\pi} e^{-t} \sin\theta$.

::: figure fig:fwrk-heat {fig=n8-fwrk-heat panels=1 width=0.8}
Nhiệt độ @eq:fwrk-heat-square xuất phát từ sóng vuông $w$ (nét mảnh), tại $t = 0.01$, $0.1$ và $1$. Tại $\theta = \frac{\pi}{2}$ các giá trị là $1.00000$, $0.99911$ và $0.46835$. Mọi đường cong đều nằm giữa $-1$ và $1$.
:::

## Chương trình

Chương trình thay chuỗi bằng một tổng hữu hạn trên các giá trị lấy mẫu. Cho $M$ chẵn và $\theta_j = 2\pi j/M$. Biến đổi Fourier rời rạc của các mẫu $f(\theta_j)$ xấp xỉ $\hat f(n)$ với $|n| < M/2$, và các thừa số $e^{-n^2 t}$ làm cho các số hạng bị bỏ qua trở nên rất nhỏ.

::: algorithm alg:fwrk-heat (Phương trình truyền nhiệt bằng biến đổi Fourier rời rạc)
1. đầu vào: các mẫu $f_j = f(\theta_j)$ với $j = 0, \dots, M - 1$, với $M$ chẵn, và một thời điểm $t > 0$
2. với $-M/2 < n \le M/2$: $c_n \leftarrow \frac1M \sum_{j} f_j e^{-in\theta_j}$
3. với $j = 0, \dots, M - 1$: $u_j \leftarrow \sum_{-M/2 < n \le M/2} e^{-n^2 t} c_n e^{in\theta_j}$
4. trả về $u_0, \dots, u_{M-1}$
:::

```go file=examples/N8/heat/heat.go region=heat
c := dft(f)
for k := range c {
    n := k
    if k > m/2 {
        n = k - m
    }
    c[k] *= complex(math.Exp(-float64(n*n)*t), 0)
}
u := idft(c)
```

Sóng vuông được lấy mẫu với giá trị $0$ tại các bước nhảy. Với $M = 1024$, các phép kiểm thử của gói tìm được các giá trị của @fig:fwrk-heat tại $\theta = \frac{\pi}{2}$ với sai số không quá $10^{-5}$.

::: check chk:fwrk-heat
1. Giải phương trình truyền nhiệt trên đường tròn với $f(\theta) = 2 + \sin\theta$. Giới hạn khi $t \to \infty$ là gì?
2. Trong phần 3 của chứng minh, vì sao ta dùng hàm $u - \varepsilon t$ thay cho $u$?
:::
