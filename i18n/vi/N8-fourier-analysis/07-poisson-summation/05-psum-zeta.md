---
title: "Hàm zeta và các tổng Gauss"
source: content/N8-fourier-analysis/07-poisson-summation/05-psum-zeta.md
source_hash: "a85280c2"
translator: agent
reviewed_by: ""
---

Hai kết quả suy ra từ quy luật của hàm theta. Một kết quả dùng nó trên nửa trục dương, và kết quả kia dùng nó gần các điểm của trục ảo.

## Đọc lại phương trình hàm

N5 đã chứng minh phương trình hàm $\Lambda(s) = \Lambda(1 - s)$ của hàm zeta (@thm:gz-functional-equation), trong đó $\Lambda(s) = \pi^{-s/2} \Gamma(\frac s2) \zeta(s)$. Ta không lặp lại chứng minh, mà xem công thức tổng Poisson đi vào ở chỗ nào. Với $\operatorname{Re} s > 1$, @eq:gz-riemann-integral là $\Lambda(s) = \int_0^\infty \frac{\vartheta(t) - 1}{2} \, t^{s/2 - 1} \, dt$. Khi $t \to \infty$ hàm dưới dấu tích phân giảm theo cấp số mũ với mọi $s$. Khi $t \to 0$ nó có cỡ $t^{-1/2 + \operatorname{Re} s/2 - 1}$, chỉ khả tích với $\operatorname{Re} s > 1$. Quy luật $\vartheta(t) = t^{-1/2} \vartheta(\frac1t)$ chuyển phần trên $(0, 1)$ sang $(1, \infty)$. Kết quả là @eq:gz-lambda, đối xứng dưới $s \mapsto 1 - s$.

Hai cực điểm của $\Lambda$ đến từ các số hạng có chỉ số $0$ trong công thức Poisson. Số hạng $n = 0$ là số $1$ bị trừ khỏi $\vartheta$, và nó cho $-\frac1s$. Số hạng $k = 0$ là $t^{-1/2} = \hat f(0)$, và nó cho $\frac{1}{s - 1}$. Vậy cực điểm của $\zeta$ tại $1$ đến từ tích phân của hàm Gauss. @exr:psum-zeta-general chứng minh phương trình hàm từ một hàm Schwartz chẵn bất kỳ.

## Một tổng của Gauss

Cho $N \ge 1$ là một số nguyên. Tổng Gauss bậc hai là
$$ G(N) = \sum_{n=0}^{N-1} e^{2\pi i n^2/N} . $$ {#eq:psum-gauss-def}
Các số hạng của nó, gồm $N$ số, nằm trên đường tròn đơn vị. Với $N = 5$ các bình phương modulo $5$ là $0, 1, 4, 4, 1$, nên $G(5) = 1 + 2 e^{2\pi i/5} + 2 e^{-2\pi i/5} = 1 + 4 \cos 72^\circ = \sqrt5 = 2.2360680$.

Tập T1 về lý thuyết số định nghĩa, với một số nguyên tố lẻ $p$, tổng Gauss với ký hiệu Legendre, $\sum_a \big( \frac ap \big) e^{2\pi i a/p}$. Đó là cùng một số: $1 + \big( \frac ap \big)$ là số các $n$ modulo $p$ với $n^2 \equiv a$, và $\sum_a e^{2\pi i a/p} = 0$. T1 chứng tỏ bằng đại số rằng bình phương của nó là $p$ hoặc $-p$. Vậy $G(p)$ là một trong hai số, $\pm\sqrt p$ hoặc $\pm i\sqrt p$. Dấu khó tìm hơn, và Gauss cần bốn năm để tìm ra nó. Công thức tổng Poisson chứng minh rằng dấu luôn là dấu dương, như trong @fig:psum-gauss-sum.

::: figure fig:psum-gauss-sum {fig=n8-psum-gauss-sum width=0.95}
Các tổng riêng của $G(p)$, nối bằng các bước đơn vị từ $0$. (a) $p = 5$: đường đi kết thúc tại $\sqrt5 = 2.2361$ trên trục thực. (b) $p = 13$: đường đi kết thúc tại $\sqrt{13} = 3.6056$. Các bước ứng với $n$ và $p - n$ bằng nhau, nên nửa sau của đường đi lặp lại nửa đầu theo thứ tự ngược.
:::

::: proposition prop:psum-gauss-sum (Giá trị của tổng Gauss) {lean="none: Mathlib has the square of a Gauss sum but not the sign of the quadratic Gauss sum"}
Với mọi số nguyên $N \ge 1$,
$$ G(N) = \frac{(1 + i)(1 + i^{-N})}{2} \, \sqrt N . $$ {#eq:psum-gauss-sum}
Nói riêng, với một số nguyên tố lẻ $p$, $G(p) = \sqrt p$ nếu $p \equiv 1 \pmod 4$ và $G(p) = i\sqrt p$ nếu $p \equiv 3 \pmod 4$.
:::

::: proof
Kế hoạch là đặt $z = \varepsilon - \frac{2i}{N}$ trong $\vartheta(z) = z^{-1/2} \vartheta(\frac1z)$ và so sánh hai vế khi $\varepsilon \to 0$ từ phía trên. Ước lượng sau đây dùng cho cả hai vế. Cho $q \ge 1$ và $b$ là các số nguyên và $\operatorname{Re} w > 0$. Đặt $x = \frac bq$ và $z = q^2 w$ trong @eq:psum-theta-shift:
$$ \sum_{n \equiv b \; (q)} e^{-\pi w n^2} = \frac{1}{q\sqrt w} \, (1 + E), \qquad |E| \le 2 \sum_{k=1}^{\infty} e^{-\pi k^2 \rho/q^2}, \quad \rho = \operatorname{Re} \frac1w . $$ {#eq:psum-gauss-class}
Tổng lấy trên mọi $n \in \mathbb{Z}$ trong một lớp modulo $q$. Nếu $q$ cố định và $\rho \to \infty$, thì $E \to 0$.

Vế trái. Vì $n^2$ modulo $N$ chỉ phụ thuộc vào $n$ modulo $N$, ta xếp các số hạng của $\vartheta(\varepsilon - \frac{2i}{N}) = \sum_n e^{-\pi\varepsilon n^2} e^{2\pi i n^2/N}$ theo lớp $b$ của $n$, và dùng @eq:psum-gauss-class với $q = N$ và $w = \varepsilon$:
$$ \sqrt\varepsilon \; \vartheta\Big( \varepsilon - \frac{2i}{N} \Big) = \sum_{b=0}^{N-1} e^{2\pi i b^2/N} \, \sqrt\varepsilon \sum_{n \equiv b \; (N)} e^{-\pi\varepsilon n^2} \to \frac{G(N)}{N} . $$

Vế phải. Vì $z = -\frac{2i}{N} \big( 1 + \frac{iN\varepsilon}{2} \big)$, ta có
$$ \frac1z = \frac{iN}{2} \cdot \frac{1}{1 + iN\varepsilon/2} = \frac{iN}{2} + w, \qquad w = \frac{N^2\varepsilon/4}{1 + iN\varepsilon/2} . $$
Ở đây $\frac1w = \frac{4}{N^2\varepsilon} + \frac{2i}{N}$, nên $\operatorname{Re} w > 0$ và $\rho = \frac{4}{N^2\varepsilon} \to \infty$. Trong $\vartheta(\frac1z) = \sum_n e^{-\pi i N n^2/2} e^{-\pi w n^2}$ thừa số thứ nhất chỉ phụ thuộc vào tính chẵn lẻ của $n$. Với $n$ chẵn nó là $1$. Với $n$ lẻ ta có $n^2 \equiv 1 \pmod 8$, và nó là $e^{-\pi i N/2} = i^{-N}$. Vậy @eq:psum-gauss-class với $q = 2$ và $b = 0, 1$ cho
$$ \vartheta\Big( \frac1z \Big) = \frac{1}{2\sqrt w} \big( (1 + E_0) + i^{-N} (1 + E_1) \big), \qquad E_0, E_1 \to 0 . $$
Vì $w/\varepsilon \to \frac{N^2}{4}$, $\sqrt\varepsilon \; \vartheta(\frac1z) \to \frac{1 + i^{-N}}{N}$. Cuối cùng $\frac1z \to \frac{iN}{2}$, và căn có phần thực dương của giới hạn này là $\sqrt{N/2} \; e^{\pi i/4} = \frac{1 + i}{2} \sqrt N$. Vậy
$$ \sqrt\varepsilon \; z^{-1/2} \, \vartheta\Big( \frac1z \Big) \to \frac{(1 + i)\sqrt N}{2} \cdot \frac{1 + i^{-N}}{N} . $$
Hai giới hạn bằng nhau, và nhân với $N$ cho @eq:psum-gauss-sum. Với $p \equiv 1 \pmod 4$ thừa số là $\frac{(1 + i)(1 - i)}{2} = 1$, và với $p \equiv 3 \pmod 4$ nó là $\frac{(1 + i)^2}{2} = i$.
:::

Công thức cũng bao gồm các $N$ chẵn. Với $N = 4m$ thừa số là $1 + i$, và với $N = 4m + 2$ nó là $0$.

::: algorithm alg:psum-gauss-sum (Các tổng riêng của tổng Gauss)
1. đầu vào: một số nguyên $N \ge 1$.
2. đặt $s = 0$. Với $n = 0, 1, \dots, N - 1$ tính $r = n^2 \bmod N$ trong các số nguyên, cộng $\cos\frac{2\pi r}{N} + i \sin\frac{2\pi r}{N}$ vào $s$, và lưu $s$.
3. trả về: danh sách các tổng riêng. Tổng cuối cùng là $G(N)$.
:::

```go file=examples/N8/poisson/poisson.go region=gauss
path := make([]complex128, N)
var s complex128
for n := range N {
    r := n * n % N
    sin, cos := math.Sincos(2 * math.Pi * float64(r) / float64(N))
    s += complex(cos, sin)
    path[n] = s
}
return path
```

Phép rút gọn modulo $N$ giữ góc trong $[0, 2\pi)$. Chương trình cho $G(5) = 2.2360680$, $G(7) = 2.6457513 \, i$ và $G(13) = 3.6055513$, và nó phù hợp với @eq:psum-gauss-sum với mọi $N \le 200$ trong phạm vi $10^{-11}$.

::: check chk:psum-zeta
1. Tìm $G(8)$ từ @eq:psum-gauss-sum, và kiểm tra nó từ định nghĩa.
2. Trong tích phân cho $\Lambda(s)$, lũy thừa nào của $t$ sẽ thay cho $t^{-1/2}$ gần $0$ nếu tổng lấy trên $\mathbb{Z}^2$, với $\vartheta(t)^2$ thay cho $\vartheta(t)$?
3. Chứng tỏ rằng $|G(N)|^2$ là $N$, $2N$, $N$ hoặc $0$ khi $N$ là $1$, $0$, $3$ hoặc $2$ modulo $4$.
:::
