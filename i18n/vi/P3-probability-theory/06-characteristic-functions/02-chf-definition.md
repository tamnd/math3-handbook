---
title: Hàm đặc trưng
source: content/P3-probability-theory/06-characteristic-functions/02-chf-definition.md
source_hash: "e54e9d85"
translator: agent
reviewed_by: ""
---

Một đồng xu cho $1$ với xác suất $0.3$ và cho $0$ trong trường hợp còn lại có $\mathbb{E}[e^{itX}] = 0.7 + 0.3 e^{it}$. Khi $t$ chạy trên $[0, 2\pi]$, điểm này chạy đúng một vòng quanh đường tròn bán kính $0.3$ có tâm $0.7$. Nó chạm đường tròn đơn vị tại $t = 0$ và $t = 2\pi$, và môđun của nó nhỏ nhất, bằng $0.4$, tại $t = \pi$. Một mẫu cho cùng hình ảnh đó: với hạt giống $10$ và $10^5$ lần tung, trung bình của $e^{itx_j}$ sai khác với $0.7 + 0.3 e^{it}$ không quá $0.0006$ trên $t \in [-5, 5]$.

## Định nghĩa và các tính chất đầu tiên

::: definition def:chf-characteristic (Hàm đặc trưng)
**Hàm đặc trưng** của một biến ngẫu nhiên $X$ có phân phối $\mu$ là hàm $\varphi_X : \mathbb{R} \to \mathbb{C}$,
$$ \varphi_X(t) = \mathbb{E}\big[e^{itX}\big] = \mathbb{E}[\cos tX] + i \, \mathbb{E}[\sin tX] = \int_{\mathbb{R}} e^{itx} \, d\mu(x) . $$
Ta cũng viết $\varphi_\mu$ cho hàm này, vì nó chỉ phụ thuộc vào phân phối.
:::

::: lean def:chf-characteristic
:::

::: proposition prop:chf-basic (Các tính chất cơ bản)
Cho $\varphi$ là hàm đặc trưng của $X$. Khi đó:

1. $\varphi(0) = 1$ và $\lvert \varphi(t) \rvert \le 1$ với mỗi $t$;
2. $\varphi(-t) = \overline{\varphi(t)}$, và đây là hàm đặc trưng của $-X$ tại $t$;
3. $\varphi$ liên tục đều trên $\mathbb{R}$;
4. $\varphi_{aX + b}(t) = e^{itb} \varphi_X(at)$ với $a$ và $b$ thực.
:::

::: proof
1. $e^{i0X} = 1$, và $\lvert \varphi(t) \rvert \le \mathbb{E}\lvert e^{itX} \rvert = 1$ theo @lem:chf-modulus.
2. $\overline{e^{itX}} = e^{-itX} = e^{it(-X)}$ theo @lem:chf-complex-exp, và kỳ vọng giao hoán với phép liên hợp.
3. Với $t$ và $h$ thực,
$$ \lvert \varphi(t + h) - \varphi(t) \rvert = \big\lvert \mathbb{E}\big[e^{itX} (e^{ihX} - 1)\big] \big\rvert \le \mathbb{E}\lvert e^{ihX} - 1 \rvert . $$
Vế phải không phụ thuộc vào $t$. Khi $h \to 0$, $e^{ihX} - 1 \to 0$ tại mỗi điểm, với $\lvert e^{ihX} - 1 \rvert \le 2$. Theo định lý hội tụ bị chặn (@cor:mct-bounded), áp dụng cho $\lvert e^{ihX} - 1 \rvert$ dọc theo một dãy bất kỳ $h_n \to 0$, vế phải tiến tới $0$.
4. $e^{it(aX + b)} = e^{itb} e^{i(at)X}$, và $e^{itb}$ là một hằng số.
:::

::: lean prop:chf-basic
:::

Phần 4 nói rằng một phép tịnh tiến nhân $\varphi$ với một thừa số có môđun $1$, và một phép co giãn kéo giãn biến $t$. Phần 2 cho thấy $\varphi$ là thực khi $X$ và $-X$ có cùng phân phối.

## Một bảng

::: proposition prop:chf-table (Hàm đặc trưng của các phân phối thường gặp)
Hàm đặc trưng của bảy phân phối là:

| phân phối | $\varphi(t)$ |
| --- | --- |
| Bernoulli($p$): $\mathbb{P}(X = 1) = p = 1 - \mathbb{P}(X = 0)$ | $1 - p + p e^{it}$ |
| nhị thức($n$, $p$) | $(1 - p + p e^{it})^n$ |
| Poisson($\lambda$) | $\exp\big(\lambda (e^{it} - 1)\big)$ |
| đều trên $[-1, 1]$ | $\sin t / t$, với giá trị $1$ tại $t = 0$ |
| mũ với cường độ $\lambda$ | $\lambda / (\lambda - it)$ |
| chuẩn tắc | $e^{-t^2/2}$ |
| Cauchy chuẩn tắc | $e^{-\lvert t \rvert}$ |
:::

::: proof
Phân phối Bernoulli cho $(1 - p) e^{0} + p e^{it}$. Phân phối nhị thức là phân phối của tổng $n$ biến Bernoulli độc lập, nên @prop:chf-sum dưới đây cho lũy thừa bậc $n$. Với phân phối Poisson, theo @eq:chf-exp-series và @lem:chf-complex-exp,
$$ \varphi(t) = \sum_{k=0}^{\infty} e^{-\lambda} \frac{\lambda^k}{k!} e^{itk} = e^{-\lambda} \sum_{k=0}^{\infty} \frac{(\lambda e^{it})^k}{k!} = e^{-\lambda} e^{\lambda e^{it}} = e^{\lambda(e^{it} - 1)} . $$
Với phân phối đều và $t \ne 0$, quy tắc đạo hàm của @lem:chf-complex-exp cho
$$ \varphi(t) = \frac12 \int_{-1}^{1} e^{itx} \, dx = \frac{e^{it} - e^{-it}}{2it} = \frac{\sin t}{t} . $$
Với phân phối mũ, đặt $z = it - \lambda$. Khi đó $\lvert e^{zx} \rvert = e^{-\lambda x} \to 0$ khi $x \to \infty$, và
$$ \varphi(t) = \int_0^\infty \lambda e^{-\lambda x} e^{itx} \, dx = \lambda \Big[ \frac{e^{zx}}{z} \Big]_0^\infty = \frac{-\lambda}{z} = \frac{\lambda}{\lambda - it} . $$

Với phân phối chuẩn tắc có mật độ $\phi(x) = e^{-x^2/2}/\sqrt{2\pi}$, phần ảo $\int \sin(tx) \phi(x) \, dx$ bằng $0$, vì hàm dưới dấu tích phân là hàm lẻ. Vậy $\varphi(t) = \int \cos(tx) \phi(x) \, dx$. Đạo hàm của $\cos(tx) \phi(x)$ theo $t$ là $-x \sin(tx) \phi(x)$, có độ lớn không quá $\lvert x \rvert \phi(x)$, một hàm khả tích. Theo @thm:mct-parameter-derivative,
$$ \varphi'(t) = -\int x \sin(tx) \, \phi(x) \, dx = \int \sin(tx) \, \phi'(x) \, dx = -t \int \cos(tx) \, \phi(x) \, dx = -t \varphi(t) . $$
Bước thứ hai dùng $\phi'(x) = -x \phi(x)$, và bước thứ ba lấy tích phân từng phần trên $[-R, R]$ rồi cho $R \to \infty$: các số hạng biên $\pm \sin(tR) \phi(R)$ tiến tới $0$. Vậy $\big(\varphi(t) e^{t^2/2}\big)' = (\varphi'(t) + t \varphi(t)) e^{t^2/2} = 0$, và $\varphi(t) e^{t^2/2} = \varphi(0) = 1$.

Trường hợp Cauchy cần đến công thức nghịch đảo, và @ex:chf-laplace-cauchy chứng minh nó.
:::

::: lean prop:chf-table
:::

Cùng với @prop:chf-basic, bảng này cho thêm nhiều phân phối. Phân phối chuẩn $N(m, s^2)$ là phân phối của $m + sZ$, nên hàm đặc trưng của nó là $e^{itm - s^2 t^2/2}$. Phân phối đều trên $[a, b]$ có hàm đặc trưng $(e^{itb} - e^{ita}) / (it(b - a))$.

@fig:chf-table cho thấy hai sự kiện đúng trong trường hợp tổng quát. Thứ nhất, mật độ càng trơn thì $\varphi$ giảm càng nhanh: mật độ đều có các bước nhảy và $\sin t / t$ giảm như $1/t$, trong khi mật độ chuẩn là trơn và $e^{-t^2/2}$ giảm nhanh. Thứ hai, một phân phối tập trung trên các số nguyên có $e^{2\pi i k} = 1$ với mỗi số nguyên $k$, nên $\varphi(t + 2\pi) = \varphi(t)$. Hàm đặc trưng của nó không bao giờ tiến tới $0$, và các đường cong Bernoulli và Poisson trở lại môđun $1$ tại $t = 2\pi$.

::: figure fig:chf-table {fig=p3-chf-table width=1.0 panels=2}
Hàm đặc trưng của sáu phân phối. (a) Ba phân phối đối xứng, có hàm đặc trưng là thực: phân phối đều trên $[-1, 1]$, phân phối chuẩn tắc và phân phối Cauchy chuẩn tắc. (b) Môđun $\lvert \varphi(t) \rvert$ với phân phối Bernoulli có $p = 0.3$, phân phối Poisson có $\lambda = 2$ và phân phối mũ với kỳ vọng $1$.
:::

## Tổng của các biến độc lập

Ứng dụng chính của hàm đặc trưng đến từ sự kiện tiếp theo, giống như với hàm sinh mômen trong @thm:mgf-sum-independent.

::: proposition prop:chf-sum (Tổng nhân các hàm đặc trưng)
Nếu $X$ và $Y$ độc lập, thì $\varphi_{X+Y} = \varphi_X \varphi_Y$. Với $X_1, \ldots, X_n$ độc lập, hàm đặc trưng của $X_1 + \cdots + X_n$ là tích của các $\varphi_{X_k}$.
:::

::: proof
Trước hết, cho $Z = g(X)$ và $W = h(Y)$ là các biến ngẫu nhiên phức bị chặn, với các hàm Borel $g$ và $h$. Viết $Z = U + iV$ và $W = U' + iV'$. Khi đó $ZW = UU' - VV' + i(UV' + VU')$. Mỗi tích ghép một hàm bị chặn của $X$ với một hàm bị chặn của $Y$, nên theo @prop:indep-mean-product, kỳ vọng của nó là tích các kỳ vọng. Gom các số hạng lại cho $\mathbb{E}[ZW] = \mathbb{E}[Z] \, \mathbb{E}[W]$. Áp dụng điều này với $Z = e^{itX}$ và $W = e^{itY}$, vì $e^{it(X+Y)} = e^{itX} e^{itY}$ theo @lem:chf-complex-exp. Với $n$ biến, dùng quy nạp: $X_1 + \cdots + X_{n-1}$ độc lập với $X_n$ theo @thm:indep-grouping.
:::

::: lean prop:chf-sum
:::

Như vậy tổng của các biến Poisson độc lập với kỳ vọng $\lambda$ và $\kappa$ có hàm đặc trưng $e^{(\lambda + \kappa)(e^{it} - 1)}$. Khi ta đã biết rằng $\varphi$ xác định phân phối (@thm:chf-uniqueness), điều này chứng minh rằng tổng có phân phối Poisson với kỳ vọng $\lambda + \kappa$.

## Kiểm tra bảng bằng mô phỏng

::: algorithm alg:chf-empirical (Hàm đặc trưng thực nghiệm) {lean="none: được các phép thử Go kiểm tra"}
Cho một mẫu $x_1, \ldots, x_n$ và một số thực $t$, trả về trung bình của các điểm $e^{itx_j}$, tính bằng trung bình của $\cos tx_j$ cộng với $i$ nhân trung bình của $\sin tx_j$.

```go file=examples/P3/charfn/charfn.go region=empirical
var c, s float64
for _, x := range xs {
    c += math.Cos(t * x)
    s += math.Sin(t * x)
}
n := float64(len(xs))
return complex(c/n, s/n)
```
:::

Theo luật mạnh số lớn, áp dụng cho phần thực và phần ảo, hàm đặc trưng thực nghiệm hội tụ hầu chắc chắn tới $\varphi(t)$ với mỗi $t$. Sai số của nó có độ lệch chuẩn không quá $1/\sqrt{n}$, vì $\operatorname{Var}(\cos tX) + \operatorname{Var}(\sin tX) \le \mathbb{E}\lvert e^{itX} \rvert^2 = 1$.

::: example ex:chf-table-check (Bảng so với các mẫu)
Với mỗi phân phối của @prop:chf-table, chương trình Go rút $10^5$ giá trị, với các hạt giống từ $10$ đến $16$, và tìm khoảng cách lớn nhất giữa hàm đặc trưng thực nghiệm và hàm đặc trưng chính xác trên $501$ điểm của $[-5, 5]$. Bảng cũng liệt kê $\varphi(1)$.

| phân phối | khoảng cách lớn nhất | $\varphi(1)$ |
| --- | --- | --- |
| Bernoulli($0.3$) | $0.0006$ | $0.8621 + 0.2524i$ |
| nhị thức($10$, $0.3$) | $0.0044$ | $-0.3275 + 0.0988i$ |
| Poisson($2$) | $0.0035$ | $-0.0446 + 0.3963i$ |
| đều trên $[-1, 1]$ | $0.0041$ | $0.8415$ |
| mũ, kỳ vọng $1$ | $0.0043$ | $0.5 + 0.5i$ |
| chuẩn tắc | $0.0034$ | $0.6065$ |
| Cauchy chuẩn tắc | $0.0063$ | $0.3679$ |

Các khoảng cách khác bằng từ một đến hai lần $1/\sqrt{10^5} = 0.0032$. Khoảng cách của Bernoulli là nhỏ nhất, vì hàm đặc trưng thực nghiệm của nó là $1 - \hat p + \hat p e^{it}$, chỉ với một số ngẫu nhiên $\hat p$, tỉ lệ các số một.
:::

::: check chk:chf-definition
1. Cho $X$ có phân phối Poisson với kỳ vọng $2$. Tìm hàm đặc trưng của $X + 1$ và của $3X$.
2. $\cos t$ có phải là một hàm đặc trưng không? Còn $\cos^2 t$ thì sao? Tìm các phân phối.
3. Cho $X$ có phân phối chuẩn tắc. Tìm hàm đặc trưng của $2X - 1$ và giá trị của nó tại $t = \pi$.
:::
