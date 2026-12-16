---
title: Phân phối khi bình phương
source: content/P2-statistics/02-sampling-laws/04-sdist-chi-squared.md
source_hash: "102d48a9"
translator: agent
reviewed_by: ""
---

P1 đã định nghĩa phân phối khi bình phương $\chi^2(k)$ là phân phối gamma $\operatorname{Gamma}(\frac{k}{2}, \frac12)$ (@def:cl-chi-squared). Mục này chứng minh rằng đó là phân phối của tổng $k$ bình phương của các biến chuẩn tắc. Nó còn chứng minh hơn thế: bình phương độ dài hình chiếu của một vectơ chuẩn tắc lên một không gian con $r$ chiều có phân phối $\chi^2(r)$.

## Tổng các bình phương

Cho $V \sim \chi^2(k)$. Mật độ của nó là
$$ f_k(x) = \frac{1}{2^{k/2} \, \Gamma(k/2)} \, x^{k/2 - 1} e^{-x/2} , \qquad x > 0 . $$ {#eq:sdist-chi-squared-density}

::: proposition prop:sdist-chi-squared-mgf (Hàm sinh mômen của phân phối khi bình phương)
Cho $V \sim \chi^2(k)$. Khi đó $M_V(t) = (1 - 2t)^{-k/2}$ với $t < \frac12$, và $\mathbb{E}[V] = k$, $\operatorname{Var}(V) = 2k$.
:::

::: proof
Với $t < \frac12$, đặt $c = \frac12 - t > 0$. Tích phân gamma $\int_0^\infty x^{a - 1} e^{-cx} \, dx = \Gamma(a) \, c^{-a}$ với $a = \frac{k}{2}$ cho
$$ M_V(t) = \frac{1}{2^{k/2} \, \Gamma(k/2)} \int_0^\infty x^{k/2 - 1} e^{-(1/2 - t)x} \, dx = \frac{(1/2 - t)^{-k/2}}{2^{k/2}} = (1 - 2t)^{-k/2} . $$
Các đạo hàm tại 0 là $M_V'(0) = k$ và $M_V''(0) = k(k + 2)$. Vậy $\mathbb{E}[V] = k$ và $\operatorname{Var}(V) = k(k + 2) - k^2 = 2k$. Điều này khớp với kỳ vọng $\frac{a}{\lambda}$ và phương sai $\frac{a}{\lambda^2}$ của phân phối gamma (@thm:gamma-mean-variance) với $a = \frac{k}{2}$ và $\lambda = \frac12$.
:::

::: proposition prop:sdist-chi-squared-additive (Tổng các biến khi bình phương)
1. Nếu $U \sim \chi^2(k)$ và $V \sim \chi^2(m)$ độc lập thì $U + V \sim \chi^2(k + m)$.
2. Nếu $Z_1, \ldots, Z_k$ độc lập và có phân phối chuẩn tắc thì $Z_1^2 + \cdots + Z_k^2 \sim \chi^2(k)$.
:::

::: proof
Với phần 1, hàm sinh mômen của tổng các biến độc lập là tích các hàm sinh mômen của chúng (@thm:mgf-sum-independent), nên $M_{U+V}(t) = (1 - 2t)^{-k/2}(1 - 2t)^{-m/2} = (1 - 2t)^{-(k+m)/2}$ với $t < \frac12$. Đây là hàm sinh mômen của $\chi^2(k + m)$, và định lý duy nhất (@thm:mgf-uniqueness) cho ra phân phối.

Với phần 2 khi $k = 1$, cho $Z$ có phân phối chuẩn tắc, với mật độ $\varphi$ và hàm phân phối $\Phi$. Với $x > 0$,
$$ \mathbb{P}(Z^2 \le x) = \mathbb{P}(-\sqrt x \le Z \le \sqrt x) = 2\Phi(\sqrt x) - 1 . $$
Đạo hàm là $2\varphi(\sqrt x) \cdot \frac{1}{2\sqrt x} = \frac{1}{\sqrt{2\pi}} x^{-1/2} e^{-x/2}$. Vì $\Gamma(\frac12) = \sqrt\pi$, đây là $f_1(x)$ của @eq:sdist-chi-squared-density, nên $Z^2 \sim \chi^2(1)$. Các bình phương $Z_1^2, \ldots, Z_k^2$ độc lập, vì chúng là hàm của các biến độc lập (@prop:jd-functions-independent), và phần 1 cùng phép quy nạp theo $k$ cho trường hợp tổng quát.
:::

Vậy $\chi^2(k)$ là phân phối của bình phương độ dài $\lVert \mathbf{Z} \rVert^2$ của một vectơ chuẩn tắc trong $\mathbb{R}^k$. Số $k$ là số bậc tự do: số bình phương độc lập trong tổng. @fig:sdist-chi-squared cho thấy các mật độ. Với $k = 1$, mật độ vô hạn tại 0; với $k = 2$, nó là mật độ mũ $\frac12 e^{-x/2}$; và với $k \ge 3$, nó tăng từ 0 lên một đỉnh tại $x = k - 2$.

::: figure fig:sdist-chi-squared {fig=p2-sdist-chi-squared width=1}
Các mật độ của $\chi^2(k)$ với $k = 1, 2, 3, 5, 10$. Mật độ của $\chi^2(1)$ tiến ra vô cùng tại 0 và mật độ của $\chi^2(2)$ là $\frac12 e^{-x/2}$. Với $k \ge 3$, đỉnh nằm tại $x = k - 2$, được đánh dấu bằng một chấm. Kỳ vọng là $k$ và độ lệch chuẩn là $\sqrt{2k}$, nên phân phối dịch sang phải và rộng ra khi $k$ tăng.
:::

::: example ex:sdist-darts (Cách tâm bao xa?)
Kenji ném phi tiêu vào một tấm bia. Điểm phi tiêu cắm vào là $(X, Y)$ với $X$ và $Y$ độc lập và có phân phối $\mathcal{N}(0, \sigma^2)$, trong đó $\sigma = 3$ cm. Bình phương khoảng cách đến tâm là $R^2 = X^2 + Y^2$, và $\frac{R^2}{\sigma^2} = (\frac{X}{\sigma})^2 + (\frac{Y}{\sigma})^2 \sim \chi^2(2)$. Đây là phân phối mũ có kỳ vọng 2, nên
$$ \mathbb{P}(R > r) = \mathbb{P}\Big(\chi^2(2) > \frac{r^2}{\sigma^2}\Big) = e^{-r^2 / (2\sigma^2)} . $$
Một phi tiêu cắm xa tâm hơn $2\sigma = 6$ cm với xác suất $e^{-2} \approx 0.135$. Đường tròn chứa 95 phần trăm số phi tiêu có bán kính $r$ thỏa $e^{-r^2/18} = 0.05$, nên $r = 3\sqrt{2 \ln 20} \approx 7.34$ cm. Một tọa độ nằm trong phạm vi $1.96\sigma = 5.88$ cm với xác suất 0.95; đường tròn phải lớn hơn thế.
:::

## Hình chiếu của vectơ chuẩn

::: theorem thm:sdist-projection-chi-squared (Bình phương độ dài của hình chiếu một vectơ chuẩn)
Cho $\mathbf{Z}$ là một vectơ chuẩn tắc trong $\mathbb{R}^n$, và cho $P$ là ma trận chiếu lên một không gian con $L$ có số chiều $r$, với $1 \le r < n$. Khi đó

1. $\lVert P\mathbf{Z} \rVert^2 = \mathbf{Z}^{\mathsf T}P\mathbf{Z} \sim \chi^2(r)$ và $\lVert (I - P)\mathbf{Z} \rVert^2 \sim \chi^2(n - r)$;
2. $P\mathbf{Z}$ và $(I - P)\mathbf{Z}$ độc lập, và bình phương độ dài của chúng cũng vậy;
3. $r = \operatorname{rank} P = \operatorname{tr} P$.
:::

::: proof
Lấy một cơ sở trực chuẩn $\mathbf{u}_1, \ldots, \mathbf{u}_r$ của $L$ và bổ sung nó thành một cơ sở trực chuẩn $\mathbf{u}_1, \ldots, \mathbf{u}_n$ của $\mathbb{R}^n$ (@cor:orth-basis-exists). Đặt $W_i = \mathbf{u}_i^{\mathsf T}\mathbf{Z}$. Theo @eq:sdist-coordinates, $W_1, \ldots, W_n$ độc lập và có phân phối chuẩn tắc. Phép chiếu giữ lại các tọa độ dọc theo $L$ và bỏ các tọa độ còn lại:
$$ P\mathbf{Z} = \sum_{i=1}^r W_i \mathbf{u}_i , \qquad (I - P)\mathbf{Z} = \sum_{i=r+1}^n W_i \mathbf{u}_i . $$
Các $\mathbf{u}_i$ trực chuẩn, nên $\lVert P\mathbf{Z} \rVert^2 = W_1^2 + \cdots + W_r^2$, có phân phối $\chi^2(r)$ theo @prop:sdist-chi-squared-additive. Tương tự, $\lVert (I - P)\mathbf{Z} \rVert^2 = W_{r+1}^2 + \cdots + W_n^2 \sim \chi^2(n - r)$. Vì $P$ đối xứng và $P^2 = P$, ta cũng có $\lVert P\mathbf{Z} \rVert^2 = \mathbf{Z}^{\mathsf T}P^{\mathsf T}P\mathbf{Z} = \mathbf{Z}^{\mathsf T}P\mathbf{Z}$. Điều này chứng minh phần 1.

Vectơ $P\mathbf{Z}$ là một hàm của $(W_1, \ldots, W_r)$ và $(I - P)\mathbf{Z}$ là một hàm của $(W_{r+1}, \ldots, W_n)$. Hai nhóm biến độc lập này không có phần tử chung, nên hai hàm độc lập (@prop:jd-functions-independent). Đây là phần 2.

Với phần 3, hạng của $P$ là số chiều $r$ của ảnh $L$ của nó (@def:rank). Trong cơ sở $\mathbf{u}_1, \ldots, \mathbf{u}_n$, $P$ là ma trận chéo với $r$ phần tử 1 và $n - r$ phần tử 0, và các ma trận đồng dạng có cùng vết (@prop:similar-trace). Vậy $\operatorname{tr} P = r$.
:::

Phần 3 cho một cách nhanh để đếm số bậc tự do: tính một vết. Nó cũng cho ngay kỳ vọng, vì $\mathbb{E}[\mathbf{Z}^{\mathsf T}P\mathbf{Z}] = \sum_{i,j} P_{ij} \, \mathbb{E}[Z_iZ_j] = \sum_i P_{ii} = \operatorname{tr} P$. Số bậc tự do là số chiều của không gian con, không phải số bình phương mà ta viết ra.

## Tính hàm phân phối

Ta viết $\chi^2_{k,\alpha}$ cho điểm trên của $\chi^2(k)$: số thỏa $\mathbb{P}(V > \chi^2_{k,\alpha}) = \alpha$. Tương tự, $z_\alpha$ là điểm trên của $\mathcal{N}(0, 1)$, với $1 - \Phi(z_\alpha) = \alpha$. Vì $\chi^2(1)$ là phân phối của $Z^2$, ta có $\chi^2_{1,\alpha} = z_{\alpha/2}^2$: chẳng hạn $\chi^2_{1,0.05} = 1.95996^2 = 3.84146$. Với $k = 2$, phân phối là mũ, và $\chi^2_{2,\alpha} = -2\ln\alpha$. Các $k$ khác cần đến hàm phân phối.

Phép thế $t = \frac{u}{2}$ trong tích phân của mật độ cho
$$ \mathbb{P}(V \le x) = \frac{1}{\Gamma(k/2)} \int_0^{x/2} t^{k/2 - 1} e^{-t} \, dt = P\Big(\frac{k}{2}, \frac{x}{2}\Big) , $$
trong đó $P$ là hàm gamma không đầy đủ chuẩn hóa
$$ P(a, x) = \frac{1}{\Gamma(a)} \int_0^x t^{a - 1} e^{-t} \, dt , \qquad Q(a, x) = 1 - P(a, x) , \qquad a > 0 , \ x \ge 0 . $$ {#eq:sdist-incomplete-gamma}
Một phép tích phân từng phần cho $\int_0^x t^{a-1}e^{-t} \, dt = \frac{x^a e^{-x}}{a} + \frac1a \int_0^x t^a e^{-t} \, dt$. Lặp lại phép này cho tích phân cuối, hết lần này đến lần khác, rồi chia cho $\Gamma(a)$:
$$ P(a, x) = \frac{x^a e^{-x}}{\Gamma(a + 1)} \sum_{n=0}^\infty \frac{x^n}{(a + 1)(a + 2) \cdots (a + n)} . $$ {#eq:sdist-gamma-series}
Tỉ số của hai số hạng liên tiếp là $\frac{x}{a + n}$, nên chuỗi hội tụ với mọi $x$. Với $x < a + 1$, từ 20 đến 40 số hạng cho đủ độ chính xác float64. Với $x$ lớn, $P$ gần 1 và $Q = 1 - P$ mất độ chính xác tương đối. Ở đó, liên phân số Legendre [@olver2026, §8.9] cho trực tiếp $Q$:
$$ Q(a, x) = \frac{x^a e^{-x}}{\Gamma(a)} \cdot \cfrac{1}{x + 1 - a - \cfrac{1 \cdot (1 - a)}{x + 3 - a - \cfrac{2 \cdot (2 - a)}{x + 5 - a - \cdots}}} . $$ {#eq:sdist-gamma-fraction}
Nó hội tụ nhanh khi $x > a + 1$. Ta tính nó từ trên xuống bằng phương pháp Lentz cải tiến [@press2007, §5.2]. Phương pháp giữ các tỉ số $C_n$ và $D_n$ của các tử số và mẫu số liên tiếp của các giản phân, nên không cần các số lớn, và nó dừng khi giản phân không còn thay đổi.

::: algorithm alg:sdist-incomplete-gamma (Hàm gamma không đầy đủ chuẩn hóa)
Đầu vào: $a > 0$ và $x \ge 0$. Đầu ra: $P(a, x)$ và $Q(a, x)$, mỗi giá trị có sai số tương đối nhỏ.

1. Nếu $x = 0$, trả về $P = 0$ và $Q = 1$. Tính thừa số đứng trước $w = \exp(a\ln x - x - \ln\Gamma(a))$.
2. Nếu $x < a + 1$: đặt $\tau = \frac1a$ và $s = \tau$.
3. | Với $n = 1, 2, \ldots$: đặt $\tau = \tau \cdot \frac{x}{a + n}$ và $s = s + \tau$. Dừng khi $|\tau| < \varepsilon |s|$.
4. | Trả về $P = sw$ và $Q = 1 - P$.
5. Ngược lại: đặt $b = x + 1 - a$, $C = 10^{300}$, $D = \frac1b$ và $h = D$.
6. | Với $n = 1, 2, \ldots$: đặt $a_n = -n(n - a)$, $b = b + 2$, $D = \frac{1}{a_nD + b}$, $C = b + \frac{a_n}{C}$ và $h = hCD$. Dừng khi $|CD - 1| < \varepsilon$.
7. | Trả về $Q = hw$ và $P = 1 - Q$.
:::

Ở bước 6, một mẫu số $a_nD + b$ hay một giá trị của $C$ bằng 0 được thay bằng $10^{-300}$; điều này giúp phương pháp chạy tiếp khi một giản phân không xác định. Dung sai là $\varepsilon = 10^{-15}$. Chuỗi viết bằng Go như sau; liên phân số được viết theo cùng cách, như các bước 5 đến 7:

```go file=examples/P2/dist/incgamma.go region=incgamma-series
term := 1 / a // the term n = 0, divided by a for Gamma(a + 1) = a Gamma(a)
sum := term
for n := 1; n < maxIter; n++ {
    term *= x / (a + float64(n))
    sum += term
    if math.Abs(term) < eps*math.Abs(sum) {
        break
    }
}
return sum * gammaFront(a, x)
```

Khi đó `ChiSquaredCDF(x, k)` trả về $P(\frac k2, \frac x2)$ và `ChiSquaredSF(x, k)` trả về $Q(\frac k2, \frac x2)$. Các phép thử của gói kiểm tra các dạng đóng $P(1, x) = 1 - e^{-x}$, $P(\frac12, x) = \operatorname{erf}(\sqrt x)$ và, với $k$ chẵn, tổng Poisson $Q(\frac k2, \frac x2) = \sum_{j < k/2} e^{-x/2} \frac{(x/2)^j}{j!}$, mỗi dạng với sai số tương đối không quá $10^{-12}$. @sec:sdist-f đảo ngược các hàm này để có các điểm trên.

::: check chk:sdist-chi-squared
1. Cho $Z_1, Z_2, Z_3$ độc lập và có phân phối chuẩn tắc. Hãy cho biết phân phối, kỳ vọng và phương sai của $Z_1^2 + Z_2^2 + Z_3^2$.
2. Cho $P$ là ma trận chiếu lên mặt phẳng $x_1 + x_2 + x_3 + x_4 = 0$ trong $\mathbb{R}^4$. Phân phối của $\mathbf{Z}^{\mathsf T}P\mathbf{Z}$ là gì, và $\operatorname{tr} P$ bằng bao nhiêu?
3. Tìm $\chi^2_{2,0.01}$ và kiểm tra rằng $\chi^2_{1,0.05}$ là bình phương của $z_{0.025} = 1.96$.
:::
