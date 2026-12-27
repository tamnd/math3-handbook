---
title: "Định lý số nguyên tố"
source: content/N23-special-functions-asymptotics-approximation/04-tauberian-theorems/07-taub-prime.md
source_hash: "6ddbd17d"
translator: agent
reviewed_by: ""
---

## Tổng Chebyshev và giai thừa

Với $n \ge 1$, đặt $\Lambda(n) = \ln p$ nếu $n = p^j$ với một số nguyên tố $p$ và $j \ge 1$, và $\Lambda(n) = 0$ trong các trường hợp khác. Với $x > 0$, đặt $\psi(x) = \sum_{n \le x} \Lambda(n)$, và gọi $\pi(x)$ là số các số nguyên tố không vượt quá $x$. Cả hai hàm bằng 0 với $x < 2$. Nếu $m$ là tích của các lũy thừa nguyên tố $p^a$ thì các ước $d$ của $m$ với $\Lambda(d) \ne 0$ là $p, p^2, \dots, p^a$ với mỗi $p$. Vậy $\ln m = \sum_{d \mid m} \Lambda(d)$. Ta cộng theo $m \le x$ và viết $m = nd$:
$$ T(x) = \ln \lfloor x \rfloor ! = \sum_{nd \le x} \Lambda(d) = \sum_{n \le x} \psi \Big( \frac xn \Big) , \qquad x \ge 1 . $$ {#eq:taub-factorial-identity}
Mặt khác, $T(x) = \sum_{m \le x} \ln m$ gần bằng một tích phân. Với $N = \lfloor x \rfloor$, tổng này nằm giữa $\int_1^N \ln y \, dy$ và $\int_1^N \ln y \, dy + \ln N$. Vì $\int_1^x \ln y \, dy = x \ln x - x + 1$, ta được
$$ |T(x) - (x \ln x - x + 1)| \le \ln x , \qquad x \ge 1 . $$ {#eq:taub-factorial-size}
Hai công thức này chứng minh @eq:taub-factorial-mean. Ứng dụng đầu tiên của @eq:taub-factorial-identity là một cận của $\psi$.

::: lemma lem:taub-chebyshev (Cận Chebyshev) {lean="none: Mathlib có bổ đề này; mối liên hệ sẽ có cùng với tệp Lean của tập này"}
Với mọi $x > 0$ ta có $\psi(x) \le 3x$.
:::

::: proof
Cho $x \ge 2$. Trong $T(x) - 2 T(\frac x2)$, mỗi số hạng $\psi(\frac{x}{2n})$ của tổng thứ hai được trừ đi hai lần, nên
$$ T(x) - 2 T \Big( \frac x2 \Big) = \psi(x) - \psi \Big( \frac x2 \Big) + \psi \Big( \frac x3 \Big) - \cdots \ge \psi(x) - \psi \Big( \frac x2 \Big) . $$
Ở đây ta đã dùng việc $\psi$ không giảm: các số hạng sau số hạng thứ hai có thể ghép thành từng cặp có tổng $\ge 0$. Nếu $\lfloor x \rfloor = 2m$ thì vế trái là $\ln \binom{2m}{m} \le 2m \ln 2$. Nếu $\lfloor x \rfloor = 2m + 1$ thì vế trái là lôgarit của $\frac{(2m + 1)!}{m! \, m!} = (m + 1) \binom{2m+1}{m} \le (m + 1) 4^m$, vì hệ số nhị thức này xuất hiện hai lần trong tổng $2^{2m+1}$. Trong cả hai trường hợp,
$$ \psi(x) - \psi \Big( \frac x2 \Big) \le x \ln 2 + \ln x . $$
Ta áp dụng cận này cho $x, \frac x2, \frac x4, \dots$ chừng nào số đó còn ít nhất bằng 2. Có nhiều nhất $\frac{\ln x}{\ln 2}$ số như vậy, và $\psi$ bằng 0 tại số tiếp theo. Vậy $\psi(x) \le 2x \ln 2 + \frac{(\ln x)^2}{\ln 2}$. Hàm $\frac{(\ln x)^2}{x}$ đạt giá trị lớn nhất $\frac{4}{e^2}$ tại $x = e^2$. Từ đó $\psi(x) \le (1.387 + 0.782) \, x < 3x$.
:::

Hằng số 3 còn xa giá trị thật, nhưng với ta thì hằng số nào cũng đủ. Theo một chương trình, giá trị lớn nhất của $\psi(n)/n$ với $n \le 10^6$ là $1.0388$, đạt tại $n = 113$.

## Một tích chập có giới hạn đã biết

Để dùng định lý Wiener, ta cần một hàm làm nhân, chứ không phải một tổng. Vì vậy ta lấy trung bình của $T$ thêm một lần nữa, với trọng $\frac{dt}{t}$. Đây là ý tưởng của Ingham [@ingham1945]. Đặt
$$ h(u) = \begin{cases} e^{-u} \psi(e^u) & (u \ge 0) , \\ 0 & (u < 0) , \end{cases} \qquad k(v) = \begin{cases} e^{-v} \lfloor e^v \rfloor & (v \ge 0) , \\ 0 & (v < 0) . \end{cases} $$ {#eq:taub-prime-functions}
Cả hai hàm bị chặn, và cả hai bằng 0 trên nửa trục âm. Vậy $(h * k)(u) = \int_0^u h(u - v) k(v) \, dv$ là một tích phân hữu hạn với $u \ge 0$, và bằng 0 với $u < 0$.

::: lemma lem:taub-ingham (Trung bình của ψ) {lean="none: Mathlib có cận Chebyshev, và không có tích chập nào thuộc loại này"}
Với $u \ge 0$ ta có
$$ | (h * k)(u) - (u - 2) | \le e^{-u} \Big( 2 + u + \frac{u^2}{2} \Big) . $$
:::

::: proof
Đặt $x = e^u$. Trong $\int_1^x T(t) \frac{dt}{t}$, ta dùng @eq:taub-factorial-identity và đổi thứ tự của tổng hữu hạn và tích phân. Số hạng ứng với $n$ bằng 0 khi $t < n$. Với $t = ny$,
$$ \int_1^x T(t) \, \frac{dt}{t} = \sum_{n \le x} \int_n^x \psi \Big( \frac tn \Big) \, \frac{dt}{t} = \sum_{n \le x} \int_1^{x/n} \psi(y) \, \frac{dy}{y} = \int_1^x \Big\lfloor \frac xy \Big\rfloor \psi(y) \, \frac{dy}{y} . $$
Trong tích phân cuối, ta đặt $y = x e^{-v}$. Tích phân này trở thành $\int_0^u \lfloor e^v \rfloor \, \psi(e^{u - v}) \, dv = e^u (h * k)(u)$. Do đó
$$ (h * k)(u) = \frac1x \int_1^x T(t) \, \frac{dt}{t} . $$
Theo @eq:taub-factorial-size, $\frac{T(t)}{t}$ khác $\ln t - 1 + \frac1t$ một lượng không vượt quá $\frac{\ln t}{t}$. Tích phân của $\ln t - 1 + \frac1t$ trên $[1, x]$ là $x \ln x - 2x + 2 + \ln x$, và tích phân của $\frac{\ln t}{t}$ là $\frac12 (\ln x)^2$. Chia cho $x = e^u$, ta được khẳng định.
:::

Hàm $k$ không khả tích, vì $k(v) \to 1$. Điều đó phù hợp với sự tăng của $h * k$. Ta khử sự tăng này bằng một tổ hợp các bản tịnh tiến. Đặt
$$ K(v) = 2 k(v) - k(v - 1) - k(v - \sqrt2) . $$ {#eq:taub-prime-kernel}
Khi đó $(h * K)(u) = 2 (h * k)(u) - (h * k)(u - 1) - (h * k)(u - \sqrt2)$, và @lem:taub-ingham cho
$$ (h * K)(u) \to 2 (u - 2) - (u - 3) - (u - \sqrt2 - 2) = 1 + \sqrt2 \qquad (u \to \infty) . $$ {#eq:taub-prime-limit}
Hàm $K$ bị chặn, và bằng 0 với $v < 0$. Với $v \ge \sqrt2$, ta viết $e^{-v} \lfloor e^v \rfloor = 1 - e^{-v} (e^v - \lfloor e^v \rfloor)$. Các hằng số triệt tiêu nhau, và
$$ |K(v)| \le (e + e^{\sqrt2}) \, e^{-v} < 7 e^{-v} \qquad (v \ge \sqrt2) . $$ {#eq:taub-kernel-decay}
Vậy $K \in L^1(\mathbb{R})$. @fig:taub-kernel cho thấy đồ thị của $K$.

::: figure fig:taub-kernel {fig=n23-taub-kernel width=0.85}
Nhân $K$ trên $[0, 6]$. Với $n = 1, 2, 3, \dots$, nhân này nhảy lên $\frac2n$ tại $v = \ln n$, và nhảy xuống $\frac1n$ tại $v = 1 + \ln n$ và tại $v = \sqrt2 + \ln n$. Các đường cong nét đứt là $\pm (e + e^{\sqrt2}) e^{-v}$ với $v \ge \sqrt2$.
:::

## Biến đổi của nhân

::: lemma lem:taub-kernel-transform (Biến đổi của K) {lean="none: Mathlib không có biến đổi của nhân này, nhưng có định lý nói rằng hàm zeta khác 0 khi phần thực ít nhất bằng 1"}
Cho $\xi \in \mathbb{R}$ và $z = 2\pi i \xi$. Khi đó $\hat K(0) = 1 + \sqrt2$, và với $\xi \ne 0$,
$$ \hat K(\xi) = \big( 2 - e^{-z} - e^{-\sqrt2 \, z} \big) \, \frac{\zeta(1 + z)}{1 + z} . $$ {#eq:taub-kernel-transform}
Hơn nữa, $\hat K(\xi) \ne 0$ với mọi $\xi \in \mathbb{R}$.
:::

::: proof
*Công thức với $\operatorname{Re} z > 0$.* Với $t = e^v$ và $\lfloor t \rfloor = \sum_{n \le t} 1$ ta có
$$ \int_0^\infty k(v) e^{-zv} \, dv = \int_1^\infty \lfloor t \rfloor \, t^{-2-z} \, dt = \sum_{n=1}^{\infty} \int_n^\infty t^{-2-z} \, dt = \frac{1}{1 + z} \sum_{n=1}^{\infty} \frac{1}{n^{1+z}} = \frac{\zeta(1 + z)}{1 + z} . $$
Theo @thm:fub-fubini, ta được phép đổi thứ tự, vì cùng phép tính ấy với $\operatorname{Re} z$ thay cho $z$ cho một số hữu hạn. Hàm tịnh tiến $k(v - a)$ với $a > 0$ cho thừa số $e^{-az}$. Vậy $\int_0^\infty K(v) e^{-zv} \, dv$ là vế phải của @eq:taub-kernel-transform với mỗi $z$ thỏa mãn $\operatorname{Re} z > 0$.

*Giới hạn.* Đặt $z = \sigma + 2\pi i \xi$ và cho $\sigma \to 0+$. Ở vế trái, $|K(v) e^{-zv}| \le |K(v)|$, nên định lý hội tụ bị trội (@thm:mct-dominated) cho $\hat K(\xi)$. Ở vế phải, trước hết xét $\xi \ne 0$. Khi đó $\zeta$ liên tục tại $1 + 2\pi i \xi$ theo @thm:gz-zeta-continuation, và ta được công thức. Với $\xi = 0$, cũng định lý ấy nói rằng $z \, \zeta(1 + z) \to 1$ khi $z \to 0$. Hơn nữa, $\frac1z (2 - e^{-z} - e^{-\sqrt2 z}) \to 1 + \sqrt2$. Vậy $\hat K(0) = 1 + \sqrt2$.

*Không có không điểm.* Cho $\xi \ne 0$. Theo @thm:gz-no-zeros-line, $\zeta(1 + 2\pi i \xi) \ne 0$. Giả sử $e^{-iy} + e^{-i \sqrt2 y} = 2$ với $y = 2\pi \xi$. Hai số có giá trị tuyệt đối 1 chỉ có tổng bằng 2 nếu cả hai bằng 1. Vậy $y = 2\pi m$ và $\sqrt2 \, y = 2\pi n$ với các số nguyên $m, n$, và $m \ne 0$. Khi đó $\sqrt2 = \frac nm$, và đẳng thức này sai.
:::

Bây giờ ta thấy vì sao $K$ có hai độ dời khác nhau. Với $2k(v) - 2k(v - 1)$, thừa số sẽ là $2 (1 - e^{-z})$, và thừa số này bằng 0 tại mỗi số nguyên $\xi$. Một độ dời thứ hai không phải là bội hữu tỉ của độ dời thứ nhất loại bỏ mọi không điểm này, trừ không điểm tại $\xi = 0$, nơi cực điểm của $\zeta$ triệt tiêu nó. Nhưng ở gần một điểm mà cả hai số $e^{-z}$ và $e^{-\sqrt2 z}$ đều gần 1, thừa số nhỏ.

::: example ex:taub-factor (Thừa số này nhỏ đến mức nào?)
Đặt $q(y) = |2 - e^{-iy} - e^{-i \sqrt2 \, y}|$ với $1 \le y \le 200$. Một chương trình tính $q$ trên một lưới có bước $0.1$. Giá trị nhỏ nhất trên lưới là $0.0181$ tại $y = 106.7$. Đây không phải là giá trị nhỏ nhất của $q$. Hàm này có những cực tiểu hẹp, và các điểm lưới có thể bỏ lỡ một cực tiểu. Vì vậy chương trình đi đến từng cực tiểu địa phương trên lưới và tìm lại giữa hai điểm lưới kề bên.

| Cực tiểu tại $y$ | giá trị $q(y)$ | $\frac{y}{2\pi}$ | $\frac{\sqrt2 \, y}{2\pi}$ |
| --- | --- | --- | --- |
| $182.1806$ | $0.00101$ | $28.995$ | $41.005$ |
| $75.4749$ | $0.00587$ | $12.012$ | $16.988$ |
| $106.7057$ | $0.01173$ | $16.983$ | $24.017$ |

Giá trị nhỏ nhất là $0.00101$ ở gần $y = 182.18$. Điểm lưới gần nhất, $182.2$, cho $0.0467$. Hai cột cuối cho biết vì sao các giá trị này nhỏ: $\frac{41}{29}$, $\frac{17}{12}$ và $\frac{24}{17}$ là các xấp xỉ hữu tỉ tốt của $\sqrt2$.

Trong @eq:taub-kernel-transform, biến là $\xi = \frac{y}{2\pi}$. Trên $|\xi| \le 20$, tức là $|y| \le 125.7$, giá trị nhỏ nhất của $|\hat K|$ là $5.0 \cdot 10^{-5}$ tại $\xi = \pm 12.0122$ (@fig:taub-factor). Giá trị này ứng với hàng thứ hai. Hàng thứ nhất ứng với $\xi = 28.995$, ở ngoài đoạn này.
:::

::: figure fig:taub-factor {fig=n23-taub-factor width=0.85}
Giá trị tuyệt đối $|\hat K(\xi)|$ với $|\xi| \le 20$, trên thang lôgarit. Giá trị này bằng $1 + \sqrt2$ tại $\xi = 0$, và không bao giờ bằng 0. Các điểm sâu nhất ở $\xi = \pm 12.012$, với giá trị $5.0 \cdot 10^{-5}$.
:::

Đây là chương trình tìm các cực tiểu. Bước phải đủ nhỏ để mỗi đoạn gồm hai bước có nhiều nhất một cực tiểu.

```go file=examples/N23/tauber/kernel.go region=minima
n := int(math.Round((b - a) / step))
at := func(i int) float64 { return a + float64(i)*step }
for i := 1; i < n; i++ {
    if f(at(i)) > f(at(i-1)) || f(at(i)) > f(at(i+1)) {
        continue
    }
    lo, hi := at(i-1), at(i+1)
    for hi-lo > 1e-9 {
        p, q := lo+(hi-lo)/3, hi-(hi-lo)/3
        if f(p) < f(q) {
            hi = q
        } else {
            lo = p
        }
    }
    points = append(points, (lo+hi)/2)
}
```

## Định lý

::: theorem thm:taub-prime-number (Định lý số nguyên tố) {lean="none: Mathlib có định lý này; mối liên hệ sẽ có cùng với tệp Lean của tập này"}
Khi $x \to \infty$,
$$ \frac{\psi(x)}{x} \to 1 \qquad \text{và} \qquad \frac{\pi(x) \ln x}{x} \to 1 . $$
:::

::: proof
Kế hoạch gồm bốn dòng.

- Hàm $h(u) = e^{-u} \psi(e^u)$ bị chặn, và giảm chậm vì $\psi$ không giảm.
- Trung bình $h * K$ tiến tới $1 + \sqrt2 = \hat K(0)$, nhờ độ lớn của $\ln \lfloor x \rfloor !$.
- Biến đổi $\hat K$ không có không điểm, nhờ $\zeta(1 + it) \ne 0$. Vậy định lý Pitt cho $h(u) \to 1$.
- Phần lớn các số nguyên tố không vượt quá $x$ có lôgarit gần $\ln x$, và từ đó ta được $\pi(x)$.

*Bước 1. Hàm $h$.* Hàm này đo được, và $0 \le h \le 3$ theo @lem:taub-chebyshev. Với $0 \le x \le y$,
$$ h(y) - h(x) \ge \big( e^{-y} - e^{-x} \big) \psi(e^x) = - \big( 1 - e^{-(y - x)} \big) h(x) \ge -3 (y - x) . $$
Vậy $h$ giảm chậm, với $\delta = \frac\varepsilon3$ và $X = 0$.

*Bước 2. Giới hạn của $\psi(x)/x$.* Theo @eq:taub-prime-limit, $(K * h)(u) \to 1 + \sqrt2$. Theo @lem:taub-kernel-transform, số này là $\hat K(0)$, và $\hat K$ không có không điểm nào trên $\mathbb{R}$. Áp dụng @thm:taub-pitt với $c = 1$, ta được $h(u) \to 1$, và $h(\ln x) = \psi(x)/x$ với $x \ge 1$.

*Bước 3. Từ $\psi$ đến $\pi$.* Một số nguyên tố $p \le x$ đóng góp $\ln p$ vào $\psi(x)$ với mỗi lũy thừa $p^j \le x$. Với mỗi $p$, tổng các đóng góp này không vượt quá $\ln x$. Vậy $\psi(x) \le \pi(x) \ln x$, và giới hạn dưới của $\pi(x) \ln x/x$ ít nhất bằng 1. Để có chiều còn lại, cho $0 < \alpha < 1$ và $x > 1$. Khi đó
$$ \psi(x) \ge \sum_{x^\alpha < p \le x} \ln p \ge \alpha \ln x \, \big( \pi(x) - x^\alpha \big) , \qquad \text{nên} \qquad \frac{\pi(x) \ln x}{x} \le \frac{\psi(x)}{\alpha x} + \frac{\ln x}{x^{1 - \alpha}} . $$ {#eq:taub-pi-from-psi}
Giới hạn trên của vế trái không vượt quá $\frac1\alpha$ với mỗi $\alpha < 1$, nên không vượt quá 1.
:::

N5 phát biểu định lý này mà không chứng minh (@thm:gz-prime-number). T3 chứng minh định lý bằng tích phân chu tuyến của Newman, và mục Liên kết của chương này so sánh hai chứng minh. Cả hai dùng cùng những thông tin về $\zeta$: hàm này chỉnh hình ở gần đường thẳng $\operatorname{Re} s = 1$, trừ cực điểm đơn tại 1, và không có không điểm nào trên đường thẳng này. Trong chứng minh của ta, sự kiện thứ nhất có mặt trong công thức của $\hat K$, còn sự kiện thứ hai nói rằng ta được phép chia cho $\hat K$. Ta không cần cận nào cho độ lớn của $\zeta$. Bước đi từ trung bình đến $\psi$ là @thm:taub-wiener, và chương này có chứng minh đầy đủ của định lý đó.

::: example ex:taub-prime-table (Các con số)
Một cái sàng tính $\pi(n)$ và $\psi(n)$ với mọi $n \le 10^6$.

| $x$ | $\pi(x)$ | $\pi(x) \ln x/x$ | $\psi(x)/x$ |
| --- | --- | --- | --- |
| $10^2$ | $25$ | $1.151$ | $0.9405$ |
| $10^3$ | $168$ | $1.161$ | $0.9967$ |
| $10^4$ | $1229$ | $1.132$ | $1.0013$ |
| $10^5$ | $9592$ | $1.104$ | $1.0005$ |
| $10^6$ | $78498$ | $1.084$ | $0.9996$ |

Cột cuối gần 1. Cột thứ ba thì không, dù cột này có cùng giới hạn. Nguyên nhân nằm ở bước 3 của chứng minh: các số nguyên tố ở gần $x^\alpha$ được đếm với trọng $\ln p$ trong $\psi$, và với trọng $\ln x$ trong $\pi(x) \ln x$. Hiệu của hai cột gần bằng $\frac{1}{\ln x}$ khi $x$ lớn. Với $x = 10^6$, số này là $0.072$, và hiệu là $0.085$.

```go file=examples/N23/tauber/primes.go region=counts
lambda := make([]float64, N+1)
composite := make([]bool, N+1)
pi, psi = make([]int, N+1), make([]float64, N+1)
for n := 2; n <= N; n++ {
    pi[n] = pi[n-1]
    if !composite[n] {
        pi[n]++
        for m := n * n; m <= N; m += n {
            composite[m] = true
        }
        for q := n; q <= N; q *= n {
            lambda[q] = math.Log(float64(n))
        }
    }
    psi[n] = psi[n-1] + lambda[n]
}
```

Cũng gói chương trình ấy kiểm tra @eq:taub-kernel-transform bằng cách tính tích phân số của $K(v) e^{-2\pi i v \xi}$ trên $0 \le v \le \ln 10^8$. Theo @eq:taub-kernel-decay, phần còn lại của tích phân không vượt quá $6.9 \cdot 10^{-8}$. Với $\xi = 0$, chương trình cho $2.4142136$.
:::

::: check chk:taub-prime
1. Cho $a, b > 0$ và $K_{a,b}(v) = 2k(v) - k(v - a) - k(v - b)$. Từ @lem:taub-ingham, không dùng định lý số nguyên tố, giới hạn của $h * K_{a,b}$ bằng bao nhiêu?
2. Với những $a, b > 0$ nào thì biến đổi của $K_{a,b}$ không có không điểm?
3. Từ định lý, suy ra rằng $\pi(2x) - \pi(x) \sim \frac{x}{\ln x}$ khi $x \to \infty$.
:::
