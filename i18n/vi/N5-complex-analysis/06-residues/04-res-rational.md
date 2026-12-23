---
title: Hàm hữu tỉ trên đường thẳng
source: content/N5-complex-analysis/06-residues/04-res-rational.md
source_hash: "dc3073ca"
translator: agent
reviewed_by: ""
---

Một tích phân trên toàn bộ đường thẳng thực là giới hạn của các tích phân trên $[-R, R]$. Đoạn thẳng không đóng, nên ta khép nó lại bằng nửa trên của đường tròn $C(0, R)$,
$$ S_R(t) = R e^{it} , \qquad 0 \le t \le \pi . $$
Đường cong đóng $\Gamma_R = [-R, R] + S_R$ chạy một lần ngược chiều kim đồng hồ quanh nửa đĩa $\{|z| < R, \operatorname{Im} z > 0\}$, như trong @fig:res-opening. Chỉ số của nó bằng $1$ quanh mỗi điểm của nửa đĩa và bằng $0$ quanh mỗi điểm bên ngoài nửa đĩa đóng. Nếu tích phân trên $S_R$ dần tới $0$, các thặng dư trong nửa mặt phẳng trên cho ra tích phân trên đường thẳng.

## Ước lượng trên cung

::: proposition prop:res-arc-estimate (Tích phân trên một nửa đường tròn lớn)
Cho $f$ liên tục trên $S_R$ với mọi $R$ đủ lớn, và đặt $M(R) = \max_{S_R} |f|$. Nếu $R M(R) \to 0$ khi $R \to \infty$, thì $\int_{S_R} f(z) \, dz \to 0$.
:::

::: proof
Độ dài của $S_R$ là $\pi R$. Theo [[length-estimate|ước lượng theo độ dài]] (@thm:cint-estimate), $\big| \int_{S_R} f \, dz \big| \le \pi R M(R)$.
:::

::: lean prop:res-arc-estimate
:::

@fig:res-half-circle so sánh cận này với độ lớn thực sự của tích phân cho $f(z) = \frac{1}{1 + z^4}$. Trên $S_R$ với $R > 1$ ta có $|1 + z^4| \ge R^4 - 1$, nên $M(R) \le \frac{1}{R^4 - 1}$, và cận $\frac{\pi R}{R^4 - 1}$ giảm như $R^{-3}$.

::: figure fig:res-half-circle {fig=n5-res-half-circle width=0.6}
Với $f(z) = \frac{1}{1 + z^4}$, cận $\frac{\pi R}{R^4 - 1}$ của @prop:res-arc-estimate (đường cong trên) và môđun của $\int_{S_R} f \, dz$ (đường cong dưới), với $1.5 \le R \le 6$, trên thang lôgarit. Tại $R = 2$ cận là $0.419$ và tích phân có môđun $0.081$. Cả hai đều giảm như $R^{-3}$.
:::

## Hàm hữu tỉ

::: proposition prop:res-rational (Tích phân của hàm hữu tỉ) {lean="none: rests on thm:res-residue-theorem"}
Cho $P$ và $Q$ là các đa thức với $\deg Q \ge \deg P + 2$, và giả sử $Q$ không có không điểm thực. Khi đó
$$ \int_{-\infty}^{\infty} \frac{P(x)}{Q(x)} \, dx = 2\pi i \sum_{\operatorname{Im} a > 0} \operatorname{Res}\Big( \frac{P}{Q}, a \Big) , $$ {#eq:res-rational}
trong đó tổng chạy trên các không điểm của $Q$ trong nửa mặt phẳng trên.
:::

::: proof
Với $|x|$ lớn, hàm dưới dấu tích phân bị chặn bởi $K/x^2$, nên [[improper-integral|tích phân suy rộng]] hội tụ tuyệt đối (@prop:improper-comparison), và nó là giới hạn của $\int_{-R}^{R}$. Lấy $R$ lớn hơn môđun của mọi không điểm của $Q$. Theo @eq:res-inside,
$$ \int_{-R}^{R} \frac{P(x)}{Q(x)} \, dx + \int_{S_R} \frac{P(z)}{Q(z)} \, dz = 2\pi i \sum_{\operatorname{Im} a > 0} \operatorname{Res}\Big( \frac{P}{Q}, a \Big) . $$
Trên $S_R$, $|P/Q| \le K/R^2$ với $R$ lớn, nên $R M(R) \to 0$, và tích phân thứ hai dần tới $0$ theo @prop:res-arc-estimate. Cho $R \to \infty$.
:::

::: example ex:res-quartic-integral (Tích phân của $1/(1 + x^4)$)
Các không điểm của $1 + z^4$ trong nửa mặt phẳng trên là $a_0 = e^{i\pi/4}$ và $a_1 = e^{3i\pi/4}$, với các thặng dư $-\frac{a_0}{4}$ và $-\frac{a_1}{4}$ (@ex:res-quartic). Ở đây $a_0 + a_1 = i\sqrt2$, và do đó
$$ \int_{-\infty}^{\infty} \frac{dx}{1 + x^4} = 2\pi i \Big( -\frac{i\sqrt2}{4} \Big) = \frac{\pi}{\sqrt2} \approx 2.2214 . $$
Hàm dưới dấu tích phân chẵn, nên $\int_0^\infty \frac{dx}{1 + x^4} = \frac{\pi}{2\sqrt2}$. Trong N1, tích phân này cần một phép phân tích thành phân thức đơn giản với hai nhân tử bậc hai.
:::

::: example ex:res-two-quadratics (Hai nhân tử bậc hai)
Đặt $f(z) = \frac{1}{(z^2 + 1)(z^2 + 4)}$. Các cực điểm trong nửa mặt phẳng trên là $i$ và $2i$, và cả hai đều đơn. Theo @eq:res-simple-pole,
$$ \operatorname{Res}(f, i) = \frac{1}{2i \cdot 3} = \frac{1}{6i} , \qquad \operatorname{Res}(f, 2i) = \frac{1}{(-3) \cdot 4i} = -\frac{1}{12i} . $$
Tổng là $\frac{1}{12i}$, và @eq:res-rational cho $\int_{-\infty}^{\infty} \frac{dx}{(x^2 + 1)(x^2 + 4)} = \frac{2\pi i}{12i} = \frac{\pi}{6}$. Để kiểm tra, $\frac{1}{(x^2 + 1)(x^2 + 4)} = \frac13 \big( \frac{1}{x^2 + 1} - \frac{1}{x^2 + 4} \big)$, và hai tích phân là $\pi$ và $\frac{\pi}{2}$, nên giá trị là $\frac13 \cdot \frac{\pi}{2} = \frac{\pi}{6}$.
:::

Đáp số là số thực, như nó phải thế. Các cực điểm của một hàm hữu tỉ thực đi thành từng cặp liên hợp, và các thặng dư tại $a$ và $\bar a$ là liên hợp của nhau. Vậy nửa mặt phẳng dưới cũng cho cùng giá trị, với đường cong được khép ở phía dưới và chạy theo chiều kim đồng hồ.

## Giá trị chính

::: definition def:res-principal-value (Giá trị chính Cauchy)
1. Cho $f$ liên tục trên $\mathbb{R}$. Giá trị chính của nó trên $\mathbb{R}$ là
$$ \operatorname{PV} \int_{-\infty}^{\infty} f(x) \, dx = \lim_{R \to \infty} \int_{-R}^{R} f(x) \, dx , $$
nếu giới hạn tồn tại.
2. Cho $f$ liên tục trên $[a, b]$ trừ tại một điểm $c \in (a, b)$. Giá trị chính của nó trên $[a, b]$ là
$$ \operatorname{PV} \int_a^b f(x) \, dx = \lim_{\varepsilon \to 0^+} \Big( \int_a^{c - \varepsilon} f(x) \, dx + \int_{c + \varepsilon}^{b} f(x) \, dx \Big) , $$
nếu giới hạn tồn tại.
:::

::: lean def:res-principal-value
:::

Cả hai đều là một **giá trị chính Cauchy**. Một tích phân suy rộng theo nghĩa của N1 (@def:improper-integral) cho hai đầu di chuyển độc lập. Nếu nó hội tụ, giá trị chính tồn tại và có cùng giá trị. Điều ngược lại sai. Hàm $\frac{x}{1 + x^2}$ lẻ, nên $\int_{-R}^{R} = 0$ và giá trị chính bằng $0$, nhưng $\int_0^R \frac{x \, dx}{1 + x^2} = \frac12 \ln(1 + R^2) \to \infty$. Tương tự, $\operatorname{PV} \int_{-1}^{1} \frac{dx}{x} = 0$, trong khi $\int_0^1 \frac{dx}{x}$ phân kỳ.

Các tích phân chu tuyến trên $\Gamma_R$ dùng các khoảng đối xứng $[-R, R]$, nên chúng tính các giá trị chính. Khi hàm dưới dấu tích phân chỉ giảm như $\frac1x$, nửa đường tròn không còn cho $0$ nữa.

::: example ex:res-pv-arc (Một cung không triệt tiêu)
Đặt $f(z) = \frac{z}{1 + z^2}$. Thặng dư của nó tại $i$ là $\frac{i}{2i} = \frac12$, nên $\int_{-R}^{R} f \, dx + \int_{S_R} f \, dz = \pi i$ với $R > 1$. Trên $S_R$ ta viết $f(z) = \frac1z - \frac{1}{z(1 + z^2)}$. Số hạng thứ nhất cho $\int_0^\pi i \, dt = \pi i$, và số hạng thứ hai cho nhiều nhất là $\frac{\pi R}{R(R^2 - 1)} \to 0$. Vậy $\operatorname{PV} \int_{-\infty}^{\infty} \frac{x \, dx}{1 + x^2} = \pi i - \pi i = 0$, như trên.
:::

## Kiểm tra một giá trị

Một giá trị tính bằng thặng dư có thể được kiểm tra bằng phép cầu phương trực tiếp, và bản thân một thặng dư có thể được tính bằng số. Theo @eq:res-residue-integral, thặng dư là một tích phân trên một đường tròn nhỏ, mà công thức hình thang của @alg:cint-trapezoid tính với sai số giảm theo cấp số nhân theo số điểm. Bán kính $\rho$ phải nhỏ hơn khoảng cách từ cực điểm tới các điểm bất thường khác.

::: algorithm alg:res-numeric (Tích phân thực bằng thặng dư và bằng cầu phương)
1. cho $f$, các cực điểm $a_1, \dots, a_k$ của nó trong nửa mặt phẳng trên, một bán kính $\rho$ và một số điểm $N$
2. với $j = 1, \dots, k$
3. | đặt $r_j = \frac{1}{N} \sum_{m=0}^{N-1} f(a_j + w_m) \, w_m$ với $w_m = \rho e^{2\pi i m/N}$
4. đặt $I_{\mathrm{res}} = 2\pi i \, (r_1 + \dots + r_k)$
5. cho $L$ và một số bước $n$, đặt $I_{\mathrm{quad}}$ là tổng Simpson cho $\int_{-L}^{L} f$
6. trả về $I_{\mathrm{res}}$ và $I_{\mathrm{quad}}$
:::

Bước 3 là thặng dư tính bằng công thức hình thang.

```go file=examples/N5/residues/residues.go region=residue
var s complex128
for k := 0; k < n; k++ {
    w := cmplx.Rect(rho, 2*math.Pi*float64(k)/float64(n))
    s += f(a+w) * w
}
return s / complex(float64(n), 0)
```

Với $\frac{1}{1 + z^4}$, $\rho = \frac12$ và $N = 32$, hai thặng dư đúng tới hơn $10^{-9}$, và $I_{\mathrm{res}}$ khớp với $\frac{\pi}{\sqrt2}$. Tổng Simpson trên $[-100, 100]$ bỏ sót hai phần đuôi, cộng lại khoảng $\frac{2}{3L^3} \approx 6.7 \cdot 10^{-7}$. Các phép thử của gói kiểm tra cả hai số, và @exr:res-quadrature-compute yêu cầu những lần chạy như vậy.

::: check chk:res-rational
1. Tính $\int_{-\infty}^{\infty} \frac{dx}{x^2 + 4}$ bằng @prop:res-rational.
2. Tại sao @prop:res-rational không áp dụng được cho $\frac{x^2}{1 + x^2}$?
3. Tính $\operatorname{PV} \int_{-2}^{1} \frac{dx}{x}$.
:::
