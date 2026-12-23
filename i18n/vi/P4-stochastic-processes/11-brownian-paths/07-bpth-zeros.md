---
title: Tập không điểm
source: content/P4-stochastic-processes/11-brownian-paths/07-bpth-zeros.md
source_hash: "c16b50fa"
translator: agent
reviewed_by: ""
---

::: definition def:bpth-zero-set (Tập không điểm)
**Tập không điểm của chuyển động Brown** là tập ngẫu nhiên $\mathcal{Z} = \{t \ge 0 : B_t = 0\}$.
:::

::: lean def:bpth-zero-set
:::

Theo @cor:bpth-zeros-near-zero, hầu chắc chắn điểm $0 \in \mathcal{Z}$ là giới hạn của các không điểm khác. Vậy không thể liệt kê các không điểm theo thứ tự tăng dần.

::: proposition prop:bpth-zero-set (Tập không điểm đóng, không bị chặn và có độ đo không)
Hầu chắc chắn $\mathcal{Z}$ là tập đóng và không bị chặn, và độ đo Lebesgue của nó bằng $0$.
:::

::: proof
Quỹ đạo liên tục, nên $\mathcal{Z}$ đóng. Theo @thm:bpth-lil, hầu chắc chắn $B$ nhận cả giá trị dương lẫn giá trị âm tại những thời điểm lớn tùy ý. Giữa hai thời điểm như vậy có một không điểm, nên $\mathcal{Z}$ không bị chặn.

Về độ đo, đặt $B^n_t = B_{\lfloor nt \rfloor / n}$. Ánh xạ $(t, \omega) \mapsto B^n_t(\omega)$ là hằng theo $t$ trên mỗi khoảng $[\frac kn, \frac{k+1}{n})$, nên nó đo được trên $[0, \infty) \times \Omega$. Mỗi quỹ đạo đều liên tục, nên $B^n_t(\omega) \to B_t(\omega)$ với mọi $t$ và $\omega$, và do đó $(t, \omega) \mapsto B_t(\omega)$ đo được. Vậy tập $\{(t, \omega) : B_t(\omega) = 0\}$ đo được. Theo định lý Tonelli (@thm:fub-tonelli), độ đo Lebesgue $\lambda(\mathcal{Z})$ là một biến ngẫu nhiên, và
$$ \mathbb{E}[\lambda(\mathcal{Z})] = \int_0^\infty \mathbb{P}(B_t = 0) \, dt = 0 , $$
vì $B_t \sim N(0, t)$ không có nguyên tử khi $t > 0$. Một biến không nhỏ hơn $0$ và có trung bình $0$ thì bằng $0$ hầu chắc chắn.
:::

::: lean prop:bpth-zero-set
:::

Vậy $\mathcal{Z}$ lớn theo một nghĩa và nhỏ theo một nghĩa khác. Hầu chắc chắn nó không chứa khoảng nào có độ dài dương, và mỗi thời điểm cố định $t > 0$ hầu chắc chắn nằm ngoài nó. Chương 12 dùng tính Markov mạnh để chứng minh rằng hầu chắc chắn không có không điểm nào cô lập. Điều này không suy ra từ @cor:bpth-zeros-near-zero, vì hệ quả đó nói về thời điểm cố định $0$, còn các không điểm khác là những thời điểm ngẫu nhiên.

Một chương trình chỉ thấy các không điểm qua những lần đổi dấu giữa hai thời điểm lưới.

::: algorithm alg:bpth-zeros (Các lần đổi dấu trên các lưới nhị phân)
```go file=examples/P4/bmpaths/bmpaths.go region=zeros
// SignChanges takes a path at the times k/2^n and returns, for each
// j = 0, ..., n, the number of intervals [k h, (k+1) h] with h = 2^-j and
// k >= 1 whose two end values have different signs.
func SignChanges(b []float64) []int {
    var out []int
    for w := len(b) - 1; w >= 1; w /= 2 {
        count := 0
        for k := w; k+w < len(b); k += w {
            if (b[k] > 0) != (b[k+w] > 0) {
                count++
            }
        }
        out = append(out, count)
    }
    return out
}
```
:::

::: lean alg:bpth-zeros
:::

::: example ex:bpth-sign-changes (Có bao nhiêu khoảng đổi dấu?)
Cho $0 < s < t$. Cặp $(B_s / \sqrt s, B_t / \sqrt t)$ là Gauss với các phương sai bằng $1$ và hiệp phương sai $\sqrt{s/t}$. Vậy nó có phân phối của $(X, X \cos \alpha + Y \sin \alpha)$ với $X, Y \sim N(0, 1)$ độc lập, trong đó $\alpha \in (0, \frac\pi2)$ và $\cos \alpha = \sqrt{s/t}$. Hướng của $(X, Y)$ có phân phối đều, và hai biến trái dấu nhau khi hướng nằm trong hai hình quạt có góc $\alpha$. Vậy
$$ \mathbb{P}(B_s B_t < 0) = \frac{\alpha}{\pi} = \frac1\pi \arctan \sqrt{\frac{t - s}{s}} . $$
Với $s = kh$ và $t = (k + 1)h$, xác suất này bằng $\frac1\pi \arctan \frac{1}{\sqrt k}$, với mọi $h$. Trên lưới gồm $n$ bước trong $[0, 1]$, kỳ vọng của số khoảng có đổi dấu, không kể khoảng đầu tiên, là
$$ \frac1\pi \sum_{k=1}^{n-1} \arctan \frac{1}{\sqrt k} \sim \frac{2}{\pi} \sqrt n . $$
Với $n = 2^{12}$, tổng bằng $40.06$, và $\frac2\pi \sqrt n = 40.74$. Phép thử Go tìm được trung bình $40.30$ trên $4000$ quỹ đạo. Quỹ đạo từ hạt giống Go $4$ có $3$, $12$, $50$, $138$ và $596$ lần đổi dấu với $n = 2^4, 2^8, 2^{12}, 2^{16}$ và $2^{20}$. Tỉ lệ các khoảng có đổi dấu giảm từ $0.19$ xuống $0.0006$.
:::

Số đếm tăng như $\sqrt n$, còn độ dài các khoảng là $\frac1n$. Vậy trung bình các khoảng có đổi dấu có tổng độ dài khoảng $\frac2\pi n^{-1/2}$, đại lượng này dần về $0$. @fig:bpth-zeros cho thấy các khoảng đó với một quỹ đạo. Chúng xuất hiện theo nhóm với những khoảng trống dài ở giữa, vì gần một không điểm còn có thêm nhiều không điểm khác.

::: figure fig:bpth-zeros {fig=p4-bpth-zeros width=1.0}
Một quỹ đạo mô phỏng với $2^{20}$ bước trên $[0, 1]$, từ hạt giống numpy $4$, và bên dưới là các khoảng có đổi dấu trên các lưới với bước lưới $2^{-4}$, $2^{-8}$, $2^{-12}$ và $2^{-16}$. Có lần lượt $4$, $18$, $84$ và $334$ khoảng như vậy. Ở hai hàng dưới cùng, các vạch đánh dấu rộng hơn các khoảng, và các vạch gần nhau bị gộp lại. Một lưới mịn hơn cho thấy nhiều nhóm hơn, và nhiều chi tiết hơn trong mỗi nhóm.
:::

::: check chk:bpth-zeros
1. Hầu chắc chắn, tập $\{t \ge 0 : B_t = 1\}$ có đóng, không bị chặn và có độ đo Lebesgue $0$ không?
2. Tính $\mathbb{P}(B_1 B_2 < 0)$ và $\mathbb{P}(B_1 B_4 < 0)$.
3. Một khoảng của lưới có thể chứa một không điểm mà không có lần đổi dấu không? Điều này có ý nghĩa gì đối với các số đếm?
:::
