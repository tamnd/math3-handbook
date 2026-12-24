---
title: "Không gian Sobolev trên đường tròn"
source: content/N8-fourier-analysis/03-l2-theory/04-ltwo-sobolev.md
source_hash: "c36d6562"
translator: agent
reviewed_by: ""
---

Theo @prop:fser-derivative, phép lấy đạo hàm nhân $\hat f(n)$ với $i n$. Nếu $f'$ thuộc $L^2(\mathbb{T})$, thì $\sum n^2 |\hat f(n)|^2 < \infty$ theo đẳng thức Parseval. Đếm số đạo hàm bằng tốc độ tăng của trọng mà các hệ số có thể mang, ta được một thang các không gian với chỉ số thực.

::: definition def:ltwo-sobolev (Không gian Sobolev trên đường tròn)
Cho $s \ge 0$. Ta gọi không gian $H^s(\mathbb{T})$ gồm các $f \in L^2(\mathbb{T})$ thỏa mãn điều kiện sau là **không gian Sobolev trên đường tròn**:
$$ \lVert f \rVert_{H^s}^2 = \sum_{n \in \mathbb{Z}} (1 + n^2)^s \, |\hat f(n)|^2 < \infty . $$
:::

::: lean def:ltwo-sobolev
:::

Vậy $H^0(\mathbb{T}) = L^2(\mathbb{T})$, và $H^s(\mathbb{T}) \subseteq H^t(\mathbb{T})$ với $t < s$. Theo @thm:ltwo-riesz-fischer, $H^s(\mathbb{T})$ là tập các $f$ sao cho $((1 + n^2)^{s/2} \hat f(n))$ thuộc $\ell^2(\mathbb{Z})$, và nó là một không gian Hilbert. Với $s$ nguyên, nó là không gian các hàm có $s$ đạo hàm trong $L^2$.

::: proposition prop:ltwo-sobolev-derivatives (Không gian Sobolev cấp nguyên) {lean="none: Mathlib has no Sobolev spaces on the circle and no characterization by absolutely continuous derivatives"}
Cho $k \ge 1$ là một số nguyên và $f \in L^2(\mathbb{T})$. Khi đó $f \in H^k(\mathbb{T})$ khi và chỉ khi $f$ bằng hầu khắp nơi một hàm $g \in C^{k-1}(\mathbb{T})$ sao cho $g^{(k-1)}$ liên tục tuyệt đối trên $[-\pi, \pi]$ và $g^{(k)} \in L^2(\mathbb{T})$. Khi đó
$$ \lVert f \rVert_{H^k}^2 = \sum_{j=0}^{k} \binom{k}{j} \lVert g^{(j)} \rVert_2^2 . $$ {#eq:ltwo-sobolev-norm}
:::

::: proof
Trước hết, cho $G$ liên tục tuyệt đối trên $[-\pi, \pi]$ với $G(-\pi) = G(\pi)$. Khi đó $G' \in L^1$ và $G(\theta) = G(-\pi) + \int_{-\pi}^{\theta} G'$ (@thm:ldiff-ftc, áp dụng cho phần thực và phần ảo), và $\widehat{G'}(0) = 0$. Với $n \ne 0$, định lý Fubini (@thm:fub-fubini) cho
$$ \hat G(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} G'(t) \int_{t}^{\pi} e^{-i n \theta} \, d\theta \, dt = \frac{1}{2\pi} \int_{-\pi}^{\pi} G'(t) \, \frac{e^{-i n t} - (-1)^n}{i n} \, dt = \frac{\widehat{G'}(n)}{i n} . $$
Vậy $\widehat{G'}(n) = i n \hat G(n)$ với mọi $n$, như trong @prop:fser-derivative.

Nếu $g$ như trong phát biểu, ta áp dụng điều này cho $g^{(k-1)}, \dots, g$. Ta được $\widehat{g^{(j)}}(n) = (i n)^j \hat f(n)$ với $j \le k$. Khai triển $(1 + n^2)^k = \sum_j \binom{k}{j} n^{2j}$ và áp dụng @eq:ltwo-parseval cho mỗi $g^{(j)}$. Ta được @eq:ltwo-sobolev-norm, và do đó $f \in H^k(\mathbb{T})$.

Ngược lại, cho $f \in H^1(\mathbb{T})$. Khi đó $\sum n^2 |\hat f(n)|^2 < \infty$, nên theo @thm:ltwo-riesz-fischer có $h \in L^2(\mathbb{T})$ với $\hat h(n) = i n \hat f(n)$, và $\hat h(0) = 0$. Đặt $G(\theta) = \int_{-\pi}^{\theta} h$. Theo @thm:ldiff-ftc, cũng áp dụng cho phần thực và phần ảo, hàm này liên tục tuyệt đối với $G' = h$ hầu khắp nơi, và $G(\pi) = 2\pi \hat h(0) = 0 = G(-\pi)$. Theo bước đầu, $\hat G(n) = \hat f(n)$ với $n \ne 0$. Vậy $g = G + \hat f(0) - \hat G(0)$ có các hệ số của $f$, và $g = f$ hầu khắp nơi theo phần 3 của @thm:ltwo-parseval-fejer. Với $k \ge 2$, $h$ thuộc $H^{k-1}(\mathbb{T})$, nên theo quy nạp theo $k$, nó bằng hầu khắp nơi một hàm $\tilde h \in C^{k-2}(\mathbb{T})$ với $\tilde h^{(k-2)}$ liên tục tuyệt đối và $\tilde h^{(k-1)} \in L^2(\mathbb{T})$. Thay $h$ bởi $\tilde h$ không làm thay đổi $G$, và bây giờ $G' = \tilde h$ tại mọi điểm theo @thm:ftc-first, vì $\tilde h$ liên tục. Vậy $g \in C^{k-1}(\mathbb{T})$ với $g' = \tilde h$, và $g$ có độ trơn như trong phát biểu.
:::

Với cấp lớn hơn $\frac12$, các hàm của $H^s(\mathbb{T})$ là liên tục.

::: theorem thm:ltwo-sobolev-embedding (Phép nhúng Sobolev trên đường tròn) {lean="none: Mathlib has no Sobolev spaces on the circle"}
Cho $s > \frac12$ và $f \in H^s(\mathbb{T})$. Khi đó
$$ \sum_{n \in \mathbb{Z}} |\hat f(n)| \le C_s \lVert f \rVert_{H^s} , \qquad C_s^2 = \sum_{n \in \mathbb{Z}} \frac{1}{(1 + n^2)^s} < \infty . $$
Vậy $S_N f$ hội tụ tuyệt đối và đều tới một hàm liên tục $g$, với $g = f$ hầu khắp nơi và $|g(\theta)| \le C_s \lVert f \rVert_{H^s}$ với mọi $\theta$.
:::

::: proof
Viết $|\hat f(n)| = (1 + n^2)^{s/2} |\hat f(n)| \cdot (1 + n^2)^{-s/2}$ và áp dụng bất đẳng thức Cauchy-Schwarz cho dãy. Hằng số hữu hạn vì $(1 + n^2)^{-s} \le |n|^{-2s}$ với $n \ne 0$ và $2s > 1$. Phần còn lại là @thm:fser-absolute-convergence, và $|g(\theta)| \le \sum |\hat f(n)|$.
:::

Với $s = 1$, hằng số là $C_1^2 = \sum_n \frac{1}{1 + n^2}$. Chương 7 tính tổng này.

Mỗi ngưỡng có thể đọc được từ tốc độ giảm của các hệ số. Sóng vuông có $|\hat f(n)| = \frac{2}{\pi |n|}$ với $n$ lẻ, nên các số hạng $(1 + n^2)^s |\hat f(n)|^2$ có cỡ $n^{2s - 2}$. Chuỗi hội tụ đúng khi $2s - 2 < -1$, nên sóng vuông thuộc $H^s(\mathbb{T})$ đúng khi $s < \frac12$. Tại $s = \frac12$ các số hạng có dáng điệu như $\frac{4}{\pi^2 n}$, một chuỗi phân kỳ. Vì có bước nhảy, sóng vuông không thể thuộc bất kỳ $H^s$ nào với $s > \frac12$, theo @thm:ltwo-sobolev-embedding.

Sóng tam giác có $|\hat f(n)| = \frac{2}{\pi n^2}$ với $n$ lẻ, với các số hạng có cỡ $n^{2s - 4}$. Nó thuộc $H^s(\mathbb{T})$ đúng khi $s < \frac32$. Nó thuộc $H^1(\mathbb{T})$ vì đạo hàm của nó, sóng vuông, nằm trong $L^2$, và nó không thuộc $H^2(\mathbb{T})$ vì đạo hàm đó có bước nhảy. Nhân Poisson $P_{1/2}$ có $\hat P_{1/2}(n) = 2^{-|n|}$ (phần 1 của @prop:fejr-poisson-good), nên nó thuộc mọi $H^s(\mathbb{T})$. @fig:ltwo-sobolev cho thấy ba hàm này.

::: figure fig:ltwo-sobolev {fig=n8-ltwo-sobolev width=0.95}
(a) Sóng vuông, sóng tam giác và nhân Poisson $P_{1/2}$ trên $[-\pi, \pi]$. (b) Các hệ số $|\hat f(n)|$ của chúng với $n = 1, \dots, 41$, trên thang lôgarit. Các hệ số góc $-1$ và $-2$ cho các ngưỡng $s < \frac12$ và $s < \frac32$. Các hệ số $2^{-n}$ của $P_{1/2}$ giảm nhanh hơn mọi lũy thừa, và $P_{1/2}$ thuộc mọi $H^s(\mathbb{T})$.
:::

Chuẩn có thể tính từ các hệ số, cắt tại $|n| \le N$.

::: algorithm alg:ltwo-sobolev (Chuẩn Sobolev từ các hệ số)
1. đầu vào: các hệ số $c_n$ với $|n| \le N$, một cấp $s \ge 0$
2. trả về $\big( \sum_{|n| \le N} (1 + n^2)^s |c_n|^2 \big)^{1/2}$
:::

```go file=examples/N8/parseval/parseval.go region=sobolev
sum := 0.0
for n := -N; n <= N; n++ {
    a := cmplx.Abs(c(n))
    sum += math.Pow(1+float64(n*n), s) * a * a
}
return math.Sqrt(sum)
```

Với sóng vuông và $s = 0.4$, chuẩn bị cắt tăng thêm $0.037$ từ $N = 10^4$ tới $N = 10^5$. Nó hội tụ, nhưng chậm, vì các số hạng giảm như $n^{-1.2}$.

::: check chk:ltwo-sobolev
1. Tính $\lVert e_n \rVert_{H^s}$. Vì sao không có cận $\lVert f \rVert_{H^1} \le C \lVert f \rVert_2$?
2. Có thể áp dụng @thm:ltwo-sobolev-embedding cho sóng tam giác với những $s$ nào?
3. Dùng @eq:ltwo-sobolev-norm để tính $\lVert \cos \theta \rVert_{H^2}$, và kiểm tra lại bằng @def:ltwo-sobolev.
:::
