---
title: Khe phổ
source: content/P4-stochastic-processes/04-mixing-first-look/06-mixt-spectral.md
source_hash: "5ab2ef83"
translator: agent
reviewed_by: ""
---

Ghép cặp đòi hỏi một ý tưởng riêng cho từng xích. Với [[reversible-chain|các xích khả nghịch]] có một phương pháp chỉ cần các trị riêng của $P$. Trong mục này và trong định lý của mục sau, $P$ thỏa mãn điều kiện cân bằng chi tiết (@def:reversible-chain): $\pi(x) P(x, y) = \pi(y) P(y, x)$ với mọi $x, y \in S$.

## Một ma trận đối xứng

Đặt $N = |S|$. Với các hàm $f, g : S \to \mathbb{R}$, ta viết
$$ \langle f, g \rangle_\pi = \sum_{x \in S} \pi(x) f(x) g(x) , \qquad \pi(f) = \langle f, 1 \rangle_\pi = \sum_x \pi(x) f(x) . $$
Điều kiện cân bằng chi tiết nói rằng $\langle Pf, g \rangle_\pi = \langle f, Pg \rangle_\pi$. Trong ngôn ngữ ma trận, ma trận
$$ A(x, y) = \sqrt{\pi(x)} \, P(x, y) \, \frac{1}{\sqrt{\pi(y)}} $$ {#eq:mixt-symmetrized}
là đối xứng, vì $\sqrt{\pi(x)/\pi(y)} \, P(x, y) = \sqrt{\pi(y)/\pi(x)} \, P(y, x)$. Theo định lý phổ của A1 (@thm:spectral-real), $A$ có các trị riêng thực và một cơ sở trực chuẩn $\mathbf{q}_1, \ldots, \mathbf{q}_N$ gồm các vectơ riêng. Khi đó các hàm $f_j(x) = \mathbf{q}_j(x)/\sqrt{\pi(x)}$ thỏa mãn
$$ P f_j = \lambda_j f_j , \qquad \langle f_i, f_j \rangle_\pi = \mathbf{1}_{\{i = j\}} . $$ {#eq:mixt-eigenbasis}

::: lemma lem:mixt-eigenvalues-range (Các trị riêng nằm ở đâu) {lean="none: chứng minh cần định lý phổ cho tích trong có trọng số theo phân phối dừng, mà Lean chưa có"}
Cho $P$ tối giản và khả nghịch. Khi đó mọi trị riêng của nó đều thực và nằm trong $[-1, 1]$. Trị riêng 1 là đơn, với các hàm hằng là hàm riêng. Nếu $P$ không tuần hoàn thì $-1$ không phải là trị riêng. Nếu $P$ lười thì không có trị riêng nào âm.
:::

::: proof
Cho $Pf = \lambda f$ với $f \ne 0$, và cho $|f(x)|$ là giá trị lớn nhất của $|f|$. Khi đó $|\lambda| |f(x)| = |\sum_y P(x, y) f(y)| \le |f(x)|$, nên $|\lambda| \le 1$.

Nếu $\lambda = 1$ và $f(x)$ là giá trị lớn nhất của $f$ thì $f(x)$ là một trung bình của các giá trị không vượt quá $f(x)$. Vậy $f(y) = f(x)$ mỗi khi $P(x, y) > 0$, và do tính tối giản, $f$ là hằng.

Cho $P$ không tuần hoàn và $Pf = -f$. Theo @prop:markov-positive-power, có một số chẵn $m$ sao cho mọi phần tử của $P^m$ đều dương. Khi đó $P^m f = f$, và $P^m$ tối giản, nên theo bước trước, $f$ là hằng. Một hàm hằng $f$ có $Pf = f$, nên $f = 0$.

Nếu $P$ lười thì $2P - I$ là một ma trận chuyển với các trị riêng $2 \lambda_j - 1$, và nó thỏa mãn điều kiện cân bằng chi tiết. Vậy $2 \lambda_j - 1 \ge -1$.
:::

Ta đánh số các trị riêng là $1 = \lambda_1 > \lambda_2 \ge \cdots \ge \lambda_N \ge -1$.

::: definition def:mixt-spectral-gap (Khe phổ của một xích)
Cho $P$ tối giản và khả nghịch. **Khe phổ** của nó là $\gamma = 1 - \lambda_2$. Khe phổ tuyệt đối của nó là
$$ \gamma_* = 1 - \lambda_* , \qquad \lambda_* = \max \{ |\lambda_j| : 2 \le j \le N \} . $$
:::

::: lean def:mixt-spectral-gap
:::

Vậy $0 \le \gamma_* \le \gamma$. Với một xích lười, mọi trị riêng đều không âm, và $\gamma_* = \gamma$. Với một xích không lười, một trị riêng gần $-1$ có thể làm $\gamma_*$ nhỏ dù $\gamma$ lớn. Bước ngẫu nhiên luôn di chuyển trên một chu trình độ dài chẵn có trị riêng $-1$, và $\gamma_* = 0$. Sự trộn liên quan đến các lũy thừa của $P$, nên $\gamma_*$ là khe quan trọng đối với nó. Độ dẫn của mục sau liên quan đến $\gamma$.

::: definition def:mixt-relaxation-time (Thời gian hồi phục)
**Thời gian hồi phục** của một xích tối giản, không tuần hoàn và khả nghịch là $t_{\mathrm{rel}} = 1/\gamma_*$.
:::

::: lean def:mixt-relaxation-time
:::

Tên gọi đến từ sự suy giảm của một trung bình. Nếu $\pi(f) = 0$ thì @eq:mixt-eigenbasis cho $\langle P^t f, P^t f \rangle_\pi \le \lambda_*^{2t} \langle f, f \rangle_\pi$, và $\lambda_*^t \le e^{-t/t_{\mathrm{rel}}}$. Vậy sau $t_{\mathrm{rel}}$ bước, độ lệch của $P^t f$ khỏi trung bình của nó giảm đi ít nhất $e$ lần, theo chuẩn của $\langle \cdot , \cdot \rangle_\pi$. Thời gian trộn đòi hỏi nhiều hơn, vì nó cần phân phối từ một điểm xuất phát duy nhất.

## Các cận cho thời gian trộn

Khai triển hàm $y \mapsto \mathbf{1}_{\{y = z\}}/\pi(z)$ theo cơ sở $f_1, \ldots, f_N$. Các hệ số của nó là $f_j(z)$. Áp dụng $P^t$, rồi lấy giá trị tại $x$:
$$ \frac{P^t(x, z)}{\pi(z)} = \sum_{j = 1}^N \lambda_j^t f_j(x) f_j(z) = 1 + \sum_{j = 2}^N \lambda_j^t f_j(x) f_j(z) . $$ {#eq:mixt-expansion}
Ở đây $f_1 = 1$. Với $t = 0$ và $x = z$, ta được $\sum_j f_j(x)^2 = \frac{1}{\pi(x)}$.

::: theorem thm:mixt-spectral-bounds (Thời gian hồi phục và thời gian trộn) {lean="none: chứng minh cần khai triển theo các vectơ riêng cho tích trong có trọng số, mà Lean chưa có"}
Cho $P$ tối giản, không tuần hoàn và khả nghịch, đặt $\pi_{\min} = \min_x \pi(x)$, và cho $0 < \varepsilon < \frac12$. Khi đó
$$ (t_{\mathrm{rel}} - 1) \log \frac{1}{2 \varepsilon} \le t_{\mathrm{mix}}(\varepsilon) \le \Big\lceil t_{\mathrm{rel}} \log \frac{1}{\varepsilon \, \pi_{\min}} \Big\rceil . $$
:::

::: proof
*Cận trên.* Theo @eq:mixt-expansion và bất đẳng thức Cauchy-Schwarz,
$$ \Big| \frac{P^t(x, z)}{\pi(z)} - 1 \Big| \le \lambda_*^t \Big( \sum_j f_j(x)^2 \Big)^{1/2} \Big( \sum_j f_j(z)^2 \Big)^{1/2} = \frac{\lambda_*^t}{\sqrt{\pi(x) \pi(z)}} \le \frac{\lambda_*^t}{\pi_{\min}} . $$
Vậy $d(t) \le s(t) \le \lambda_*^t / \pi_{\min} \le e^{-t/t_{\mathrm{rel}}}/\pi_{\min}$, vì $\lambda_* = 1 - \gamma_* \le e^{-\gamma_*}$. Đại lượng này không vượt quá $\varepsilon$ khi $t \ge t_{\mathrm{rel}} \log \frac{1}{\varepsilon \pi_{\min}}$.

*Cận dưới.* Nếu $\lambda_* = 0$ thì $t_{\mathrm{rel}} = 1$ và cận bằng $0$. Trong trường hợp còn lại, cho $\lambda \ne 1$ là một trị riêng với $|\lambda| = \lambda_*$, cho $f$ là một hàm riêng, và cho $|f(x)|$ là giá trị lớn nhất của $|f|$. Vì $f$ trực giao với các hàm hằng nên $\pi(f) = 0$. Vậy
$$ \lambda_*^t |f(x)| = |P^t f(x) - \pi(f)| \le \sum_y |P^t(x, y) - \pi(y)| \, |f(y)| \le 2 d(t) \, |f(x)| . $$
Do đó $\lambda_*^t \le 2 d(t)$. Với $t = t_{\mathrm{mix}}(\varepsilon)$, điều này cho $t \log \frac{1}{\lambda_*} \ge \log \frac{1}{2 \varepsilon}$. Cuối cùng, $\log \frac{1}{\lambda_*} \le \frac{1}{\lambda_*} - 1 = \frac{\gamma_*}{1 - \gamma_*} = \frac{1}{t_{\mathrm{rel}} - 1}$.
:::

Hai cận khác nhau một thừa số $\log(1/\pi_{\min})$, sai khác hằng số. Với một phân phối đều trên $N$ trạng thái, thừa số này là $\log N$: nhỏ với chu trình, nhưng bằng $n \log 2$ với siêu lập phương. Cận dưới áp dụng cho từng hàm riêng một, còn cận trên tính đến tất cả chúng cùng lúc.

## Hai xích có trị riêng đã biết

Hai bước ngẫu nhiên của Mục 4.3 có các trị riêng dưới dạng tường minh (@fig:mixt-spectrum).

::: proposition prop:mixt-eigenvalues (Các trị riêng của chu trình và siêu lập phương) {lean="none: phổ của chu trình và của siêu lập phương cần các đặc trưng của nhóm, mà Lean chưa có"}

1. Bước đi lười trên $\mathbb{Z}_n$, $n \ge 3$, có các trị riêng $\frac12 (1 + \cos \frac{2 \pi k}{n})$ với $k = 0, \ldots, n - 1$. Vậy $\gamma = \gamma_* = \frac12 (1 - \cos \frac{2 \pi}{n})$, và
$$ \frac{n^2}{\pi^2} \le t_{\mathrm{rel}} \le \frac{n^2}{4} . $$
2. Bước đi lười trên $\{0, 1\}^n$ có các trị riêng $1 - \frac kn$ với bội $\binom nk$, với $k = 0, \ldots, n$. Vậy $\gamma = \gamma_* = \frac1n$ và $t_{\mathrm{rel}} = n$.
:::

::: proof
1. Hàm $e_k(x) = e^{2 \pi i k x/n}$ trên $\mathbb{Z}_n$ thỏa mãn
$$ P e_k(x) = \tfrac12 e_k(x) + \tfrac14 e_k(x + 1) + \tfrac14 e_k(x - 1) = \tfrac12 \big( 1 + \cos \tfrac{2 \pi k}{n} \big) e_k(x) . $$
Do một tổng cấp số nhân cho thấy $n$ hàm này trực giao, chúng độc lập tuyến tính. Vậy chúng cho tất cả $n$ trị riêng. Với $u = \frac{2 \pi}{n}$, ta có $\gamma = \frac12 (1 - \cos u) = \sin^2 \frac u2$. Với $0 \le \frac u2 \le \frac \pi2$, sin của $\frac u2$ nằm giữa $\frac2\pi \cdot \frac u2 = \frac 2n$ và $\frac u2 = \frac \pi n$. Vậy $\frac{4}{n^2} \le \gamma \le \frac{\pi^2}{n^2}$.

2. Với $A \subseteq \{1, \ldots, n\}$, đặt $\chi_A(x) = \prod_{i \in A} (-1)^{x_i}$. Chọn một tọa độ $i$ và đặt vào đó một bit cân đối. Nếu $i \notin A$ thì $\chi_A$ không thay đổi. Nếu $i \in A$ thì giá trị mới của nó là $+1$ hoặc $-1$, mỗi giá trị với xác suất $\frac12$, với trung bình $0$. Vậy $P \chi_A = (1 - \frac{|A|}{n}) \chi_A$. Với $A \ne B$, tích $\chi_A \chi_B$ là $\chi_C$, trong đó $C$ là tập khác rỗng gồm các phần tử thuộc đúng một trong hai tập, và tích này có trung bình $0$. Vậy $2^n$ hàm này trực giao, và chúng cho tất cả các trị riêng.
:::

::: figure fig:mixt-spectrum {fig=p4-mixt-spectrum width=1.0 panels=2}
Các trị riêng của hai bước đi lười, cùng với bội của chúng. Chu trình có các trị riêng gần 1, và khe $0.0245$ của nó khó nhìn thấy. Siêu lập phương có $2^8 = 256$ trạng thái, và khe của nó là $\frac18$.
:::

::: example ex:mixt-compare (Ba cận cho hai xích)
Lấy $\varepsilon = \frac14$ và các bước đi lười trên chu trình 20 trạng thái và trên $\{0, 1\}^{20}$. Với chu trình, $t_{\mathrm{rel}} \approx 40.86$ và $\pi_{\min} = \frac1{20}$. Với siêu lập phương, $t_{\mathrm{rel}} = 20$ và $\pi_{\min} = 2^{-20}$.

| | chu trình, $n = 20$ | siêu lập phương, $n = 20$ |
| --- | --- | --- |
| cận dưới theo $t_{\mathrm{rel}}$ | 28 | 14 |
| $t_{\mathrm{mix}}(\frac14)$ chính xác | 38 | 39 |
| cận trên theo $t_{\mathrm{rel}}$ | 180 | 305 |
| cận trên theo một phép ghép cặp | 400 | 88 |

Với chu trình, cận dưới gần với giá trị thật, vì có ít trị riêng gần 1. Với siêu lập phương, có $20$ trị riêng bằng $\lambda_2$, và phép ghép cặp thắng. Một cận dùng tất cả các trị riêng thay cho $\lambda_*$ cho 45 (@exr:mixt-l2).
:::

::: algorithm alg:mixt-gap (Khe phổ bằng phương pháp lũy thừa) {lean="none: chứng minh rằng phương pháp lũy thừa đúng cần khai triển theo các vectơ riêng, mà Lean chưa có"}
Hàm này áp dụng lặp đi lặp lại ma trận $\frac12 (I + A)$ lên một vectơ ngẫu nhiên, với $A$ của @eq:mixt-symmetrized, và loại bỏ phần dọc theo vectơ riêng $\sqrt \pi$ của trị riêng 1. Các trị riêng của $\frac12 (I + A)$ không âm, nên vectơ quay về phía vectơ riêng của $\lambda_2$ chứ không về phía vectơ riêng của $\lambda_N$. Ước lượng của $\lambda_2$ là một [[rayleigh-quotient|thương Rayleigh]] của $A$ trên phần bù của $\sqrt \pi$, nên nó không bao giờ lớn hơn $\lambda_2$.

```go file=examples/P4/mixing/mixing.go region=gap
// Gap estimates the spectral gap 1 - lambda_2 of an irreducible reversible chain P with the stationary law pi and
// lambda_2 > -1. It runs the power method on (I + A)/2, where A(x, y) = sqrt(pi(x)/pi(y)) P(x, y) is symmetric, and
// keeps the vector orthogonal to the eigenvector sqrt(pi) of the eigenvalue 1. The estimate is never below the gap,
// up to rounding. Only the chain that always jumps between two states has lambda_2 = -1.
func Gap(P Matrix, pi []float64, steps int, rng *rand.Rand) float64 {
    n := len(P)
    v, w := make([]float64, n), make([]float64, n)
    for x := range v {
        v[x] = rng.NormFloat64()
    }
    lambda := 0.0
    for range steps {
        dot, norm := 0.0, 0.0
        for x := range v {
            dot += v[x] * math.Sqrt(pi[x])
        }
        for x := range v {
            v[x] -= dot * math.Sqrt(pi[x])
            norm += v[x] * v[x]
        }
        lambda = 0
        for x := range v {
            w[x] = 0
            for y := range v {
                w[x] += math.Sqrt(pi[x]/pi[y]) * P[x][y] * v[y]
            }
            lambda += v[x] * w[x] / norm
        }
        for x := range v {
            v[x] = (v[x] + w[x]) / 2 / math.Sqrt(norm)
        }
    }
    return 1 - lambda
}
```
:::

Sai số giảm theo thừa số $\big( \frac{1 + \lambda_3}{1 + \lambda_2} \big)^2$ ở mỗi bước, với $\lambda_3$ là trị riêng khác tiếp theo. Một khe nhỏ cần nhiều bước, giống như chính xích đó.

::: check chk:mixt-spectral
1. Xích trên hai trạng thái với $P(0, 1) = a$ và $P(1, 0) = b$ có các trị riêng 1 và $1 - a - b$. Tìm $\gamma$ và $\gamma_*$ khi $a = b = 0.9$.
2. Các trị riêng của phiên bản lười của một xích khả nghịch là gì?
3. Một xích khả nghịch lười trên 1000 trạng thái với phân phối đều có $\gamma = 0.01$. Hãy chặn $t_{\mathrm{mix}}(\frac14)$ từ cả hai phía.
:::
