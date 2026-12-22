---
title: Tính chuỗi Laurent
source: content/N5-complex-analysis/05-laurent/02-laur-examples.md
source_hash: "ffc08498"
translator: agent
reviewed_by: ""
---

Các tích phân @eq:laur-coefficients hiếm khi là cách tốt nhất để tìm một chuỗi Laurent. Theo @prop:laur-uniqueness mỗi chuỗi hội tụ tới $f$ trên hình vành khăn đều là chuỗi Laurent. Vậy ta có thể dựng nó từ các chuỗi hình học, từ chuỗi của hàm mũ, và từ tích và thương của các chuỗi đã biết.

## Một hàm trên ba hình vành khăn

::: example ex:laur-three-annuli (Ba chuỗi cho một hàm)
Phân thức đơn giản cho $f(z) = \frac{1}{z(z - 1)} = \frac{1}{z - 1} - \frac{1}{z}$. Hàm chỉnh hình trên $\mathbb{C} \setminus \{0, 1\}$.

1. Trên $0 < |z| < 1$ ta có $\frac{1}{z - 1} = -\sum_{n \ge 0} z^n$, nên
$$ f(z) = -\frac{1}{z} - 1 - z - z^2 - \cdots . $$
2. Trên $|z| > 1$ ta có $\frac{1}{z - 1} = \frac{1}{z} \cdot \frac{1}{1 - 1/z} = \sum_{n \ge 1} z^{-n}$. Số hạng $z^{-1}$ triệt tiêu, và
$$ f(z) = \frac{1}{z^2} + \frac{1}{z^3} + \frac{1}{z^4} + \cdots . $$
3. Trên $0 < |z - 1| < 1$ đặt $u = z - 1$. Khi đó $\frac{1}{z} = \frac{1}{1 + u} = \sum_{n \ge 0} (-1)^n u^n$, và
$$ f(z) = \frac{1}{z - 1} - 1 + (z - 1) - (z - 1)^2 + \cdots . $$
:::

Ba chuỗi này là các chuỗi Laurent của $f$ trên ba hình vành khăn của @fig:laur-opening. Chuỗi thứ nhất có một lũy thừa âm, chuỗi thứ hai chỉ có các lũy thừa âm, và chuỗi thứ ba lại có một lũy thừa âm. Các lũy thừa âm ghi lại những gì xảy ra tại các điểm bên trong đường tròn trong: điểm $0$ trong trường hợp thứ nhất, cả hai điểm $0$ và $1$ trong trường hợp thứ hai, và điểm $1$ trong trường hợp thứ ba.

## Chuỗi từ hàm mũ

::: example ex:laur-exp-inverse (Hàm $e^{1/z}$)
Đặt $w = 1/z$ trong chuỗi của hàm mũ. Với mọi $z \ne 0$,
$$ e^{1/z} = \sum_{n = 0}^{\infty} \frac{1}{n! \, z^n} = 1 + \frac{1}{z} + \frac{1}{2 z^2} + \frac{1}{6 z^3} + \cdots . $$
Đây là chuỗi Laurent trên hình vành khăn $A(0; 0, \infty)$. Nó có vô hạn lũy thừa âm. Do đó, như @sec:laur-essential cho thấy, $e^{1/z}$ hành xử rất kỳ lạ gần $0$.
:::

::: example ex:laur-product (Một tích các chuỗi)
Trên $0 < |z| < \infty$, chuỗi của $e^z$ chia cho $z^3$ cho
$$ \frac{e^z}{z^3} = \frac{1}{z^3} + \frac{1}{z^2} + \frac{1}{2z} + \frac16 + \frac{z}{24} + \cdots . $$
Hệ số $c_{-1} = 1/2$ cũng là $\frac{1}{2\pi i} \oint_{C(0, 1)} e^z z^{-3} \, dz$, theo @eq:laur-coefficients với $n = -1$. Vậy chuỗi tính được tích phân này mà không cần tham số hóa. Chương 6 xây dựng một phương pháp dựa trên ý tưởng này.
:::

## Các số Bernoulli

Hàm $g(z) = (e^z - 1)/z$ là tổng của chuỗi $\sum_{n \ge 0} z^n/(n + 1)!$ với $z \ne 0$. Ta gán cho nó giá trị $g(0) = 1$, giá trị của chuỗi tại $0$, nên $g$ là hàm nguyên. Các không điểm của nó là các không điểm của $e^z - 1$ khác $0$, tức là các điểm $2\pi i k$ với $k \ne 0$ (@thm:cps-exp-periodic). Vậy $1/g(z) = z/(e^z - 1)$ chỉnh hình trên đĩa $D(0, 2\pi)$, và @thm:cif-analytic cho chuỗi Taylor của nó ở đó. Các hệ số là các số Bernoulli $B_n$:
$$ \frac{z}{e^z - 1} = \sum_{n = 0}^{\infty} \frac{B_n}{n!} \, z^n \quad (|z| < 2\pi) . $$ {#eq:laur-bernoulli}

::: proposition prop:laur-bernoulli (Các số Bernoulli)
1. Chuỗi @eq:laur-bernoulli có bán kính hội tụ $2\pi$.
2. $B_0 = 1$, và $\sum_{k = 0}^{n} \binom{n + 1}{k} B_k = 0$ với mỗi $n \ge 1$.
3. $B_1 = -\frac12$, và $B_n = 0$ với mỗi $n \ge 3$ lẻ.
4. Với $0 < |z| < \pi$, với $\cot z = \cos z / \sin z$,
$$ \cot z = \sum_{k = 0}^{\infty} \frac{(-4)^k B_{2k}}{(2k)!} \, z^{2k - 1} = \frac{1}{z} - \frac{z}{3} - \frac{z^3}{45} - \cdots . $$ {#eq:laur-cot}
:::

::: proof
1. Bán kính ít nhất là $2\pi$. Nếu nó lớn hơn, tổng sẽ liên tục tại $2\pi i$, nên bị chặn gần điểm đó. Nhưng $|z/(e^z - 1)| \to \infty$ khi $z \to 2\pi i$.

2. Nhân @eq:laur-bernoulli với $g(z)$. Tích của hai chuỗi là $1$, theo tích Cauchy của N1 (@thm:cauchy-product). Hệ số của $z^n$ với $n \ge 1$ cho
$$ \sum_{k = 0}^{n} \frac{B_k}{k!} \cdot \frac{1}{(n + 1 - k)!} = 0 . $$
Nhân với $(n + 1)!$. Số hạng hằng cho $B_0 = 1$.

3. Phần 2 với $n = 1$ cho $B_0 + 2B_1 = 0$, nên $B_1 = -\frac12$. Khi đó
$$ \frac{z}{e^z - 1} + \frac{z}{2} = \frac{z}{2} \cdot \frac{e^z + 1}{e^z - 1} . $$
Thay $z$ bằng $-z$ và nhân cả tử và mẫu của phân thức với $-e^z$. Vế phải không đổi, nên nó là một hàm chẵn. Chuỗi của nó không có lũy thừa lẻ, và các hệ số của nó là các hệ số của @eq:laur-bernoulli trừ tại $n = 1$. Vậy $B_n = 0$ với $n \ge 3$ lẻ.

4. Đặt $z = 2iw$ trong hàm chẵn của phần 3. Vì $e^{2iw} + 1 = 2 e^{iw} \cos w$ và $e^{2iw} - 1 = 2i e^{iw} \sin w$ (@eq:cps-sin-cos-exp), nó trở thành $iw \cos w / (i \sin w) = w \cot w$. Chuỗi của nó là $\sum_k B_{2k} (2iw)^{2k}/(2k)!$, với $|2iw| < 2\pi$, tức là $|w| < \pi$. Chia cho $w$.
:::

::: lean prop:laur-bernoulli
:::

Phần 2 tính các số lần lượt từng số một. Với $n = 2$ nó cho $1 - \frac32 + 3B_2 = 0$, nên $B_2 = \frac16$. Với $n = 4$ nó cho $B_4 = -\frac{1}{30}$, và tiếp theo $B_6 = \frac{1}{42}$. Từ đó suy ra chuỗi Laurent @eq:laur-cot của $\cot z$ trên đĩa thủng $0 < |z| < \pi$. Trong lý thuyết số, cũng các số này cho các tổng $1^m + 2^m + \dots + N^m$, và Chương 12 dùng chúng để tìm các tổng $\sum 1/n^{2k}$.

## Hệ số từ các giá trị trên một đường tròn

Các tích phân @eq:laur-coefficients cũng có thể được tính bằng số. Đặt $\zeta = a + \rho e^{it}$, sao cho
$$ c_n = \frac{1}{2\pi \rho^n} \int_0^{2\pi} f(a + \rho e^{it}) \, e^{-int} \, dt . $$
Đây là công thức của Chương 4 cho các hệ số Taylor, giờ đây với mọi $n \in \mathbb{Z}$. Công thức hình thang với $N$ điểm và $\omega = e^{2\pi i/N}$ thay nó bằng một tổng hữu hạn.

::: algorithm alg:laur-coefficients (Hệ số Laurent từ các giá trị trên một đường tròn)
Đầu vào: một hàm $f$ chỉnh hình trên $A(a; r, R)$, một bán kính $\rho$ với $r < \rho < R$, số điểm $N$ và một cận $m$ với $2m < N$.

1. Với $k = 0, \dots, N - 1$, tính $v_k = f(a + \rho \omega^k)$.
2. Với $n = -m, \dots, m$, tính $\tilde c_n = \frac{1}{N \rho^n} \sum_k v_k \omega^{-kn}$.
3. Trả về $\tilde c_{-m}, \dots, \tilde c_m$.
:::

Hàm Go dưới đây làm các bước 1 và 2. Nó rút gọn số mũ $-jk$ theo môđulô $N$ trước khi tính lũy thừa của $\omega$.

```go file=examples/N5/laurent/laurent.go region=coefficients
vals := make([]complex128, n)
for k := 0; k < n; k++ {
    vals[k] = f(a + cmplx.Rect(rho, 2*math.Pi*float64(k)/float64(n)))
}
c := make([]complex128, 2*m+1)
for j := -m; j <= m; j++ {
    var s complex128
    for k := 0; k < n; k++ {
        e := ((-j*k)%n + n) % n // the exponent -jk reduced modulo N
        s += vals[k] * cmplx.Rect(1, 2*math.Pi*float64(e)/float64(n))
    }
    c[j+m] = s / complex(float64(n)*math.Pow(rho, float64(j)), 0)
}
```

Sai số có cùng dạng như trong Chương 4 (@prop:cif-trapezoid-error). Thay chuỗi Laurent vào tổng. Các lũy thừa $\omega^{kj}$ cộng lại thành $N$ khi $N$ chia hết $j$ và thành $0$ trong trường hợp còn lại. Vậy
$$ \tilde c_n = \sum_{l \in \mathbb{Z}} c_{n + lN} \, \rho^{lN} = c_n + c_{n + N} \rho^N + c_{n - N} \rho^{-N} + \cdots . $$ {#eq:laur-aliasing}
Chọn $\rho_1 < \rho < \rho_2$ trong hình vành khăn. Theo @eq:laur-estimate, $|c_{n + lN} \rho^{lN}| \le M(\rho_2) \rho_2^{-n} (\rho/\rho_2)^{lN}$ với $l \ge 1$, và một cận tương tự với $\rho_1/\rho$ đúng với $l \le -1$. Vậy sai số giảm theo cấp số nhân theo $N$, và đường tròn tốt nhất nằm gần giữa hình vành khăn, đo bằng tỉ số của các bán kính.

::: example ex:laur-coefficients-numeric (Một phép thử thuật toán)
Với $f(z) = 1/(z(z - 1))$ chương trình, với $N = 64$, cho trên đường tròn $|z| = 0.5$ các hệ số $\tilde c_{-1} = \tilde c_0 = \tilde c_1 = -1$ và $\tilde c_{-2} = 0$, với sai số dưới $10^{-15}$. Trên đường tròn $|z| = 2$ nó cho $\tilde c_{-2} = \tilde c_{-3} = 1$ và $\tilde c_{-1} = \tilde c_0 = 0$. Trên $|z - 1| = 0.5$ nó cho $\tilde c_{-1} = 1$, $\tilde c_0 = -1$ và $\tilde c_1 = 1$. Đây là các hệ số của @ex:laur-three-annuli. Các sai số chồng phổ của @eq:laur-aliasing vào cỡ $2^{-64}$, nên sai số làm tròn lớn hơn.
:::

::: check chk:laur-examples
1. Tìm chuỗi Laurent của $1/(z(z - 1))$ trên $|z - 1| > 1$.
2. Tìm ba số hạng đầu của chuỗi Laurent của $1/\sin^2 z$ trên $0 < |z| < \pi$, từ chuỗi của $\sin z$.
3. Tìm $\frac{1}{2\pi i} \oint_{C(0, 1)} z^2 e^{1/z} \, dz$ từ @ex:laur-exp-inverse.
:::
