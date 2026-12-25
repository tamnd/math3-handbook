---
title: "Một bit là đủ"
source: content/C6-signal-processing/02-sampling/07-smpl-sigma-delta.md
source_hash: "84e58715"
translator: agent
reviewed_by: ""
---

Một bộ lượng tử hóa một bit chỉ biết hai giá trị, $1$ và $-1$. Thế mà vẫn có những bộ chuyển đổi tốt chỉ dùng một bit cho mỗi mẫu. Chúng lấy mẫu vượt mức với một thừa số lớn, và chúng nhớ các sai sót của mình.

## Mang sai số sang bước sau

Mỗi ngày bạn nợ một người bạn thêm $0.4$ đồng xu, mà bạn chỉ có những đồng xu nguyên. Nếu số nợ ít nhất bằng $0$, bạn trả một đồng, còn không thì bạn lấy lại một đồng. Không ngày nào trả đúng, nhưng số nợ không bao giờ lớn, nên trung bình qua nhiều ngày là $0.4$. Một [[sigma-delta-modulation|bộ chuyển đổi sigma-delta]] làm đúng như vậy với các mẫu của một tín hiệu.

::: definition def:smpl-sigma-delta (Bộ chuyển đổi sigma-delta)
Cho $x$ là một tín hiệu thực với $|x[n]| \le 1$. **Điều chế sigma-delta** tạo ra từ nó các bit $q[n] \in \{1, -1\}$ cùng một sai số dồn $u[n]$, gọi là trạng thái, theo quy tắc
$$ q[n] = \begin{cases} 1 & \text{nếu } u[n-1] + x[n] \ge 0 , \\ -1 & \text{nếu } u[n-1] + x[n] < 0 , \end{cases} \qquad u[n] = u[n-1] + x[n] - q[n] . $$ {#eq:smpl-sigma-delta}
:::

::: lean def:smpl-sigma-delta
:::

::: example ex:smpl-sigma-delta-constant (Hằng số 0.4)
Cho $x[n] = 0.4$ với mọi $n$, và trạng thái $u[0] = 0$. Mười bước đầu tiên là

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $q[n]$ | 1 | -1 | 1 | 1 | 1 | -1 | 1 | 1 | -1 | 1 |
| $u[n]$ | -0.6 | 0.8 | 0.2 | -0.4 | -1 | 0.4 | -0.2 | -0.8 | 0.6 | 0 |

Trung bình của các bit là $\frac{7 - 3}{10} = 0.4$, đúng bằng đầu vào. Trạng thái trở về $0$, nên từ đây trở đi mười bit này lặp lại.
:::

Trạng thái không hề ra khỏi $[-1, 1]$. Đây không phải là ngẫu nhiên.

::: lemma lem:smpl-sigma-delta-state (Trạng thái luôn nhỏ)
Cho $|x[n]| \le 1$ với mọi số nguyên $n$, và cho $|u[0]| \le 1$.

1. Quy tắc @eq:smpl-sigma-delta với $n = 1, 2, 3, \dots$ cho $|u[n]| \le 1$ với mọi $n \ge 0$.
2. Cũng có các bit $q[n]$ và các trạng thái $u[n]$ với mọi $n \le 0$, sao cho $|u[n]| \le 1$ và $u[n] = u[n-1] + x[n] - q[n]$.
:::

::: lean lem:smpl-sigma-delta-state
:::

Nếu $0 \le u[n-1] + x[n] \le 2$ thì ta trừ $1$, và nếu $-2 \le u[n-1] + x[n] < 0$ thì ta cộng $1$. Cả hai trường hợp đều cho kết quả trong $[-1, 1]$. Với phần 2, ta chạy quy tắc ngược theo thời gian. @exr:smpl-sigma-delta-state yêu cầu chứng minh.

## Lọc các bit

Cộng các hiệu $x[n] - q[n] = u[n] - u[n-1]$ trên một khối $L$ mẫu. Các trạng thái triệt tiêu từng cặp, và tổng có độ lớn không quá $2$. Vậy trung bình của các bit sai khác trung bình của tín hiệu không quá $\frac2L$. Một bộ lọc thông thấp là một phép lấy trung bình trơn và làm được đúng như vậy. Định lý tiếp theo dùng một nhân như trong @prop:smpl-fast-kernel.

::: theorem thm:smpl-sigma-delta (Sai số của các bit sau khi lọc) {lean="none: the error bound for the filtered bits needs the sampling formula with a smooth kernel and a summation by parts against the bounded state, which has no short proof from Mathlib"}
Cho $g_1$ là một hàm khả vi liên tục trên $\mathbb{R}$ sao cho $g_1$ và $g_1'$ khả tích, $\hat g_1(\xi) = 1$ khi $|\xi| \le \frac12$ và $\hat g_1(\xi) = 0$ khi $|\xi| \ge \frac32$. Cho $f$ thực, liên tục và có băng tần giới hạn trong $[-\frac W2, \frac W2]$, và cho $F = \lambda W$ với $\lambda \ge 2$. Cho các mẫu $x[n] = f(\frac nF)$ thỏa mãn $|x[n]| \le 1$, với các bit $q[n]$ và các trạng thái $u[n]$ cho mọi $n \in \mathbb{Z}$ như trong @lem:smpl-sigma-delta-state. Khi đó với mọi $t$ thực
$$ \Big| f(t) - \frac1\lambda \sum_n q[n]\, g_1\Big( Wt - \frac n\lambda \Big) \Big| \le \frac C\lambda \quad \text{với } C = \int_{-\infty}^{\infty} |g_1'(s)| \, ds . $$ {#eq:smpl-sigma-delta-error}
:::

::: proof
Cho $g(t) = W g_1(Wt)$. Khi đó $\hat g(\xi) = \hat g_1(\frac \xi W)$ bằng $1$ khi $|\xi| \le \frac W2$ và bằng $0$ khi $|\xi| \ge \frac{3W}{2}$. Vì $\lambda \ge 2$ nên $F - \frac W2 \ge \frac{3W}{2}$, vậy $g$ là một nhân dùng được cho @prop:smpl-fast-kernel. Viết $G_n = g_1(Wt - \frac n\lambda)$. Khi đó @eq:smpl-kernel-series nói rằng $f(t) = \frac1\lambda \sum_n x[n]\, G_n$.

Cho $I_n$ là khoảng giữa $Wt - \frac{n+1}{\lambda}$ và $Wt - \frac n\lambda$. So sánh $G_n$ với trung bình của $g_1$ trên $I_n$. Ta được $\sum_n |G_n| \le \lambda \int |g_1| + \int |g_1'| < \infty$, nên các chuỗi dưới đây hội tụ tuyệt đối. Theo @eq:smpl-sigma-delta, sai số là độ lớn của $\frac1\lambda \sum_n (u[n] - u[n-1])\, G_n$. Dời chỉ số trong tổng của $u[n-1]\, G_n$ đi một đơn vị. Khi đó sai số là độ lớn của $\frac1\lambda \sum_n u[n]\, (G_n - G_{n+1})$. Mà $|u[n]| \le 1$, và $|G_n - G_{n+1}|$ không quá tích phân của $|g_1'|$ trên $I_n$. Các khoảng này phủ đường thẳng đúng một lần, nên tổng các tích phân là $C$.
:::

Hằng số này chỉ phụ thuộc vào nhân chứ không phụ thuộc vào điều gì khác. Ta dùng nhân $g_1(s) = 2 \operatorname{sinc}(2s) \operatorname{sinc}(s)$, tức phần 2 của @prop:smpl-fast-kernel với $W = 1$ và $F = 2$. Cả $g_1$ và $g_1'$ giảm như $\frac{1}{s^2}$, nên chúng khả tích. Một phép tính tích phân bằng số cho $C = 5.298$.

::: algorithm alg:smpl-sigma-delta (Chuyển thành bit và ngược lại)
1. đầu vào: các mẫu $x[n]$ với $|x[n]| \le 1$, lấy ở $\lambda \ge 2$ lần tốc độ Nyquist, và một trạng thái $u$ với $|u| \le 1$.
2. Với từng $n$ theo thứ tự, tính $v = u + x[n]$, cho $q[n]$ là dấu của nó ($1$ khi $v = 0$), và thay $u$ bằng $v - q[n]$.
3. Để có tín hiệu tại thời điểm $t$, cộng các số $q[n]\, g_1(Wt - \frac n\lambda)$ rồi chia cho $\lambda$.
4. đầu ra: các bit, và các giá trị có sai số không quá $\frac C\lambda$ cộng với phần của tổng đã bỏ đi.
:::

```go file=examples/C6/sampling/sigmadelta.go region=sigmadelta
q = make([]float64, len(f))
u = make([]float64, len(f))
state := u0
for n, x := range f {
    v := state + x
    q[n] = 1
    if v < 0 {
        q[n] = -1
    }
    state = v - q[n]
    u[n] = state
}
return q, u
```

@fig:smpl-sigma-delta cho thấy phương pháp này trên hàm $f(t) = 0.8 \operatorname{sinc}(t) - 0.5 \operatorname{sinc}(t - 2)$, có băng tần giới hạn trong $[-\frac12, \frac12]$ và có $|f| < 0.82$. Chương trình của chúng tôi lấy mẫu nó trên $[-30, 30]$ ở tốc độ $\lambda$, xuất phát từ trạng thái $0$ tại $t = -30$, và đo sai số lớn nhất trên $[-4, 4]$:

| $\lambda$ | 8 | 16 | 32 | 64 | 128 |
| --- | --- | --- | --- | --- | --- |
| sai số lớn nhất | 0.2126 | 0.0832 | 0.0264 | 0.0081 | 0.0051 |
| cận $C/\lambda$ | 0.6623 | 0.3311 | 0.1656 | 0.0828 | 0.0414 |

Các sai số nằm dưới cận khá xa, vì các trạng thái hay đổi dấu và phần lớn sai số triệt tiêu nhau.

::: figure fig:smpl-sigma-delta {fig=c6-smpl-sigma-delta width=0.95}
(a) Hàm $f$ và các bit của các mẫu của nó tại $\lambda = 16$, vẽ bằng các chấm ở $1$ và $-1$. (b) Hàm đó (nét đứt) và các bit sau khi lọc (nét liền).
:::

## Bộ nhớ đem lại gì

Nhiễu trắng, như trong @thm:smpl-dither, trải đều năng lượng của nó trên mọi tần số đến $\frac F2$. Một bộ lọc giữ lại $\frac1\lambda$ số tần số đó, nên biên độ của nhiễu giảm như $\frac{1}{\sqrt\lambda}$. Bộ chuyển đổi sigma-delta đạt tới $\frac1\lambda$ với một bit. Phổ của sai số $u[n] - u[n-1]$ là phổ của $u$ nhân với $1 - e^{-i\omega}$, thừa số này nhỏ ở các tần số thấp, đúng nơi có tín hiệu. Một trạng thái thứ hai cho thừa số $(1 - e^{-i\omega})^2$ và một sai số cỡ $\lambda^{-2}$ (@exr:smpl-second-order).

::: pitfall pit:smpl-idle-tones
Sai số của một bộ chuyển đổi sigma-delta không ngẫu nhiên. Với hằng số $0.4$, các bit lặp lại sau $10$ bước, nên chúng chứa một âm tại $\frac{F}{10}$. Các hằng số khác cho những âm ở tần số thấp, mà bộ lọc không loại bỏ được.
:::

::: check chk:smpl-sigma-delta
1. Tính tám bit đầu tiên cho hằng số $\frac12$ với $u[0] = 0$. Trung bình của chúng là bao nhiêu?
2. Vì sao bổ đề không còn đúng nếu $x[n] = 1.1$ với mọi $n$?
:::
