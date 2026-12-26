---
title: Các tích và công thức phản xạ
source: content/N5-complex-analysis/12-gamma-zeta/05-gz-gamma-product.md
source_hash: "0c49346e"
translator: agent
reviewed_by: ""
---

Tích phân Euler là một cách mô tả $\Gamma$. Mục này đưa ra một cách thứ hai, như giới hạn của các hàm hữu tỉ, đúng trên toàn miền xác định. Từ đó suy ra các đồng nhất thức chính của $\Gamma$.

## Giới hạn Gauss và tích Weierstrass

::: theorem thm:gz-gamma-product (Giới hạn Gauss và tích Weierstrass) {lean="none: thư viện này có giới hạn của Gauss, nhưng chưa có tích Weierstrass"}
Với mọi $z \in \mathbb{C} \setminus \{0, -1, -2, \dots\}$,
$$ \Gamma(z) = \lim_{n \to \infty} \frac{n! \, n^z}{z (z + 1) \cdots (z + n)} . $$ {#eq:gz-gauss}
Hàm $\frac{1}{\Gamma}$ thác triển thành một hàm nguyên, và với hằng số Euler $\gamma$,
$$ \frac{1}{\Gamma(z)} = z e^{\gamma z} \prod_{k = 1}^{\infty} \Big( 1 + \frac{z}{k} \Big) e^{-z/k} , $$ {#eq:gz-weierstrass}
trong đó các tích riêng hội tụ đều địa phương trên $\mathbb{C}$.
:::

::: proof
Cho $G_n(z)$ là phân thức trong @eq:gz-gauss. Trước hết cho $\operatorname{Re} z = x > 0$. Phép đổi biến $t = nu$ và $n$ lần tích phân từng phần cho
$$ \int_0^n t^{z - 1} \Big( 1 - \frac{t}{n} \Big)^n \, dt = n^z \int_0^1 u^{z - 1} (1 - u)^n \, du = G_n(z) . $$
Với $0 \le t \le n$, $0 \le e^{-t} - (1 - \frac{t}{n})^n \le \frac{t^2}{n} e^{-t}$. Vậy $|\Gamma(z) - G_n(z)|$ không vượt quá $\frac{\Gamma(x + 2)}{n} + \int_n^\infty t^{x - 1} e^{-t} \, dt$, và biểu thức này dần tới $0$. Điều này chứng minh @eq:gz-gauss với $\operatorname{Re} z > 0$.

Bây giờ viết $n^{-z} = e^{-z \ln n}$ và $H_n = \sum_{k \le n} \frac1k$. Khi đó
$$ \frac{1}{G_n(z)} = z \, e^{z (H_n - \ln n)} \prod_{k = 1}^{n} \Big( 1 + \frac{z}{k} \Big) e^{-z/k} . $$
Cố định $R > 0$. Với $k \ge 2R$ và $|z| \le R$, thừa số $(1 + \frac{z}{k}) e^{-z/k}$ bằng $e^{h_k(z)}$ với lôgarit chính $h_k(z) = \operatorname{Log}(1 + \frac zk) - \frac zk$, và $|h_k(z)| \le \frac{|z|^2}{k^2}$. Theo tiêu chuẩn M (@prop:nsp-m-test), tổng các $h_k$ hội tụ đều trên $|z| \le R$, nên tích các thừa số với $k \ge 2R$ hội tụ đều. Hữu hạn thừa số còn lại là các đa thức nhân với các hàm mũ. Với $H_n - \ln n \to \gamma$ (@cor:euler-constant), $\frac{1}{G_n}$ hội tụ đều địa phương trên $\mathbb{C}$ tới vế phải $E(z)$ của @eq:gz-weierstrass. Theo @thm:cif-weierstrass, $E$ là hàm nguyên. Trên $\operatorname{Re} z > 0$ ta có $E \Gamma = 1$, nên $E \Gamma = 1$ trên toàn miền xác định của $\Gamma$ theo định lý đồng nhất. Điều này cho @eq:gz-weierstrass, và @eq:gz-gauss suy ra với mọi $z$.
:::

::: corollary cor:gz-gamma-no-zeros (Hàm gamma không có không điểm)
$\Gamma(z) \ne 0$ với mọi $z \in \mathbb{C} \setminus \{0, -1, -2, \dots\}$. Vậy $\frac{1}{\Gamma}$ là một [[entire-function|hàm nguyên]] có các không điểm là các không điểm đơn $0, -1, -2, \dots$.
:::

::: proof
$E \Gamma = 1$ trên miền xác định của $\Gamma$, nên $\Gamma$ không có không điểm ở đó. Các không điểm của $E$ là các không điểm $-k$ của các thừa số, và mỗi không điểm là đơn.
:::

::: lean cor:gz-gamma-no-zeros
:::

## Công thức phản xạ

::: theorem thm:gz-reflection (Công thức phản xạ)
Với mọi $z \in \mathbb{C} \setminus \mathbb{Z}$,
$$ \Gamma(z) \, \Gamma(1 - z) = \frac{\pi}{\sin \pi z} . $$ {#eq:gz-reflection}
:::

::: proof
Cả hai vế chỉnh hình trên miền $\mathbb{C} \setminus \mathbb{Z}$, nên theo định lý đồng nhất chỉ cần chứng minh @eq:gz-reflection với $0 < z = a < 1$. Theo định lý Fubini và phép đổi biến $s = tx$ trong tích phân bên trong,
$$ \Gamma(a) \Gamma(1 - a) = \int_0^\infty \int_0^\infty t^{-a} s^{a - 1} e^{-s - t} \, ds \, dt = \int_0^\infty x^{a - 1} \int_0^\infty e^{-t(1 + x)} \, dt \, dx = \int_0^\infty \frac{x^{a - 1}}{1 + x} \, dx . $$
Tích phân cuối bằng $\frac{\pi}{\sin \pi a}$, theo chu tuyến lỗ khóa của @prop:res-keyhole.
:::

::: lean thm:gz-reflection
:::

@fig:gz-reflection so sánh hai vế trên đường thẳng thực. Với $z = \frac12$ công thức lại cho $\Gamma(\frac12)^2 = \pi$. Với công thức phản xạ, $\Gamma$ trên $\operatorname{Re} z < \frac12$ được biết từ các giá trị của nó trên $\operatorname{Re} z > \frac12$. Chương trình dưới đây dùng điều này.

::: figure fig:gz-reflection {fig=n5-gz-reflection width=0.5}
Hàm $\frac{\pi}{\sin \pi x}$ trên $-1.5 < x < 2.5$ (màu nhấn), cắt tại $|y| = 8$, và các tích $\Gamma(x) \Gamma(1 - x)$ tại các điểm $x = \frac{k}{10}$ không nguyên (các chấm). Các chấm nằm trên đường cong. Tại $x = \frac12$ cả hai bằng $\pi$.
:::

Trong Mathlib, @eq:gz-reflection là `Complex.Gamma_mul_Gamma_one_sub`, và @exr:gz-lean dùng nó.

## Công thức nhân đôi

::: theorem thm:gz-duplication (Công thức nhân đôi Legendre)
Với mọi $z$ mà $2z \notin \{0, -1, -2, \dots\}$,
$$ \Gamma(z) \, \Gamma\big( z + \tfrac12 \big) = 2^{1 - 2z} \sqrt\pi \, \Gamma(2z) . $$
:::

::: proof
Áp dụng @eq:gz-gauss cho $z$ và cho $z + \frac12$ với chỉ số $n$, và cho $2z$ với chỉ số $2n + 1$. Các mẫu số liên hệ với nhau bởi
$$ \prod_{k = 0}^{n} (z + k) \prod_{k = 0}^{n} \big( z + \tfrac12 + k \big) = 2^{-2n - 2} \prod_{k = 0}^{2n + 1} (2z + k) . $$
Vậy các mẫu số triệt tiêu trong thương, và
$$ \frac{\Gamma(z) \Gamma(z + \frac12)}{\Gamma(2z)} = \lim_{n \to \infty} \frac{(n!)^2 \, 2^{2n + 2} \, n^{1/2}}{(2n + 1)!} \Big( \frac{n}{2n + 1} \Big)^{2z} = 2^{-2z} C , $$
trong đó $C$ là giới hạn của phân thức thứ nhất, không phụ thuộc vào $z$. Tại $z = \frac12$ vế trái là $\Gamma(\frac12) = \sqrt\pi$, nên $C = 2\sqrt\pi$.
:::

::: lean thm:gz-duplication
:::

## Hàm beta

::: definition def:gz-beta (Hàm beta)
Với $\operatorname{Re} a > 0$ và $\operatorname{Re} b > 0$, **hàm beta** là
$$ B(a, b) = \int_0^1 t^{a - 1} (1 - t)^{b - 1} \, dt . $$
:::

::: lean def:gz-beta
:::

::: proposition prop:gz-beta-gamma (Beta và gamma)
Với $\operatorname{Re} a > 0$ và $\operatorname{Re} b > 0$,
$$ B(a, b) = \frac{\Gamma(a) \, \Gamma(b)}{\Gamma(a + b)} . $$
:::

::: proof
Viết $\Gamma(a) \Gamma(b)$ thành một tích phân kép trên $(0, \infty)^2$ và đổi biến $s = uv$, $t = u(1 - v)$, với $u > 0$, $0 < v < 1$ và Jacobian $u$. Tích phân tách thành $\int_0^\infty u^{a + b - 1} e^{-u} \, du = \Gamma(a + b)$ nhân với $B(a, b)$. @exr:gz-beta yêu cầu các chi tiết.
:::

::: lean prop:gz-beta-gamma
:::

Với $a = b = \frac12$ mệnh đề cho $\int_0^1 \frac{dt}{\sqrt{t(1 - t)}} = \Gamma(\frac12)^2 = \pi$.

## Công thức Stirling và việc tính hàm gamma

Công thức Stirling của N1 (@thm:stirling) mở rộng cho các đối số phức. Với mỗi $\delta > 0$, đều theo $|\arg z| \le \pi - \delta$,
$$ \operatorname{Log} \Gamma(z) = \Big( z - \frac12 \Big) \operatorname{Log} z - z + \frac12 \ln(2\pi) + O\Big( \frac{1}{|z|} \Big) , $$
trong đó $\operatorname{Log} \Gamma$ là lôgarit của $\Gamma$ trên $\mathbb{C} \setminus (-\infty, 0]$ nhận giá trị thực trên nửa trục dương. Ta phát biểu điều này mà không chứng minh. Nó cho thấy $|\Gamma(x + iy)|$ giảm như $\sqrt{2\pi} \, |y|^{x - 1/2} e^{-\pi |y|/2}$ khi $|y| \to \infty$.

Lanczos tìm ra một chuỗi tính $\Gamma$ tới độ chính xác đầy đủ của số dấu phẩy động trên toàn nửa mặt phẳng $\operatorname{Re} z \ge \frac12$ [@lanczos1964]. Với $g = 7$ và chín số $p_0, \dots, p_8$, nó là
$$ \Gamma(z + 1) \approx \sqrt{2\pi} \, (z + g + \tfrac12)^{z + 1/2} e^{-(z + g + 1/2)} \Big( p_0 + \sum_{k = 1}^{8} \frac{p_k}{z + k} \Big) . $$

::: algorithm alg:gz-lanczos (Hàm gamma bằng Lanczos và phản xạ)
1. cho $z$, không phải là một số nguyên $n \le 0$
2. nếu $\operatorname{Re} z < \frac12$
3. | trả về $\pi / (\sin(\pi z) \, \Gamma(1 - z))$, với bước 5 cho $\Gamma(1 - z)$
4. đặt $w = z - 1$, $x = p_0 + \sum_{k = 1}^{8} p_k / (w + k)$ và $t = w + g + \frac12$
5. trả về $\sqrt{2\pi} \, t^{w + 1/2} e^{-t} x$
:::

Các bước 4 và 5 là chuỗi đó.

```go file=examples/N5/zeta/zeta.go region=lanczos
z -= 1
x := complex(lanczos[0], 0)
for i := 1; i < len(lanczos); i++ {
    x += complex(lanczos[i], 0) / (z + complex(float64(i), 0))
}
t := z + complex(lanczosG+0.5, 0)
return complex(math.Sqrt(2*math.Pi), 0) * cmplx.Pow(t, z+0.5) * cmplx.Exp(-t) * x
```

Các phép thử của gói kiểm tra $\Gamma(n) = (n - 1)!$ với $n \le 15$ và $\Gamma(\frac12) = \sqrt\pi$ tới sai số tương đối $10^{-13}$, công thức phản xạ tại một số điểm, $\Gamma(z + 1) = z \Gamma(z)$ ngoài trục thực, và đồng nhất thức $|\Gamma(\frac12 + it)|^2 = \frac{\pi}{\cosh \pi t}$ của @exr:gz-gamma-critical.

::: check chk:gz-gamma-product
1. Dùng @eq:gz-gauss tại $z = 1$ để kiểm tra rằng giới hạn là $\Gamma(1) = 1$.
2. Dùng công thức phản xạ để tính $\Gamma(\frac14) \Gamma(\frac34)$.
3. Dùng @prop:gz-beta-gamma để tính $\int_0^1 t^2 (1 - t)^3 \, dt$.
:::
