---
title: "Một vết nứt"
source: content/N24-integral-equations/07-singular-equations/07-siec-hypersingular.md
source_hash: "194f823e"
translator: agent
reviewed_by: ""
---

Một tấm đàn hồi lớn có một vết nứt mỏng trên khoảng $[-1, 1]$ của trục $x$. Áp suất $p$ ở bên trong vết nứt đẩy hai mặt của nó ra xa nhau. Vết nứt mở ra rộng bao nhiêu, và ứng suất trong vật liệu ở phía trước các đầu vết nứt lớn đến mức nào?

Gọi $\delta(x)$ là độ mở tại $x$. Độ mở bằng 0 tại các đầu vết nứt. Lý thuyết đàn hồi nói rằng độ mở gây ra một ứng suất pháp trên trục $x$, và ta thừa nhận công thức này:
$$ \sigma(x) = \frac{\kappa}{\pi} \operatorname{PV} \int_{-1}^1 \frac{\delta'(t)}{t - x} \, dt , $$ {#eq:siec-stress}
trong đó $\kappa > 0$ là một hằng số của vật liệu, và ứng suất kéo là dương. Trên các mặt của vết nứt, ứng suất là $-p$. Viết theo $\delta$, đây là một phương trình cho đạo hàm $\delta'$. Tích phân từng phần sẽ chuyển đạo hàm sang nhân. Phép này cho $\int \frac{\delta(t)}{(t - x)^2} \, dt$, và tích phân ấy phân kỳ, kể cả theo nghĩa giá trị chính. Nhưng phần phân kỳ có dạng đơn giản, và ta có thể bỏ nó đi.

## Phần hữu hạn

::: definition def:siec-finite-part (Tích phân phần hữu hạn) {lean="none: thư viện không có tích phân phần hữu hạn"}
Giả sử $\varphi$ khả tích trên $(-1, 1)$, và ở gần điểm $x \in (-1, 1)$, hàm này có đạo hàm thỏa mãn một điều kiện Hölder. **Tích phân phần hữu hạn** (finite part integral) là
$$ \operatorname{FP} \int_{-1}^1 \frac{\varphi(t)}{(t - x)^2} \, dt = \lim_{\varepsilon \to 0} \bigg( \int_{|t - x| > \varepsilon} \frac{\varphi(t)}{(t - x)^2} \, dt - \frac{2\varphi(x)}{\varepsilon} \bigg) , $$ {#eq:siec-finite-part}
trong đó tích phân lấy trên các $t \in (-1, 1)$ với $|t - x| > \varepsilon$.
:::

Giới hạn này tồn tại. Với $\varphi = 1$, tích phân trên $|t - x| > \varepsilon$ là $\frac2\varepsilon - \frac{1}{1 + x} - \frac{1}{1 - x}$, và ta bỏ đi $\frac2\varepsilon$. Với $\varphi(t) = t - x$, đó là một giá trị chính. Trong trường hợp tổng quát, $\varphi(t) = \varphi(x) + \varphi'(x)(t - x) + O(|t - x|^{1 + \alpha})$, và số hạng cuối để lại một hàm khả tích. Ý tưởng này có từ Jacques Hadamard, người đã dùng các tích phân như thế cho phương trình sóng [@hadamard1923]. Một **phương trình tích phân siêu kỳ dị** là một phương trình trong đó có một tích phân phần hữu hạn của hàm ẩn.

::: pitfall pit:siec-finite-part (Một hàm dương có tích phân âm)
Với $\varphi = 1$ và $x = 0$,
$$ \operatorname{FP} \int_{-1}^1 \frac{dt}{t^2} = -2 . $$ {#eq:siec-minus-two}
Hàm này dương, còn phần hữu hạn là âm. Ta đã bỏ đi một số hạng dương vô hạn. Vậy một tích phân phần hữu hạn không giữ các bất đẳng thức, và không thể ước lượng nó bằng tích phân của môđun. Công thức với nguyên hàm, $-\frac1t \big|_{-1}^1 = -2$, là sai đối với tích phân thông thường và đúng đối với phần hữu hạn.
:::

Gọi $\mathcal{D}$ là tập các hàm $\varphi$ liên tục trên $[-1, 1]$ với $\varphi(-1) = \varphi(1) = 0$, có đạo hàm liên tục Hölder địa phương trên $(-1, 1)$ và $\varphi' \in \mathcal{L}$. Hàm $\sqrt{1 - t^2}$ thuộc $\mathcal{D}$, vì đạo hàm $-\frac{t}{\sqrt{1 - t^2}}$ của nó thuộc $\mathcal{L}$.

::: proposition prop:siec-hypersingular (Toán tử phần hữu hạn) {lean="none: thư viện không có tích phân phần hữu hạn"}
1. Với $\varphi \in \mathcal{D}$ và $-1 < x < 1$,
$$ \operatorname{FP} \int_{-1}^1 \frac{\varphi(t)}{(t - x)^2} \, dt = \operatorname{PV} \int_{-1}^1 \frac{\varphi'(t)}{t - x} \, dt = \frac{d}{dx} \operatorname{PV} \int_{-1}^1 \frac{\varphi(t)}{t - x} \, dt . $$ {#eq:siec-finite-part-derivative}
2. Với $n \ge 0$ và $-1 < x < 1$,
$$ \frac1\pi \operatorname{FP} \int_{-1}^1 \frac{\sqrt{1 - t^2} \, U_n(t)}{(t - x)^2} \, dt = -(n + 1) \, U_n(x) . $$ {#eq:siec-hypersingular}
3. Giả sử $f$ thỏa mãn một điều kiện Hölder trên $[-1, 1]$, với khai triển $f = \sum_{n \ge 0} f_n U_n$ trong $\mathcal{L}$. Khi đó phương trình
$$ \frac1\pi \operatorname{FP} \int_{-1}^1 \frac{\varphi(t)}{(t - x)^2} \, dt = f(x) \qquad (-1 < x < 1) $$ {#eq:siec-hypersingular-equation}
có đúng một nghiệm trong $\mathcal{D}$, đó là
$$ \varphi(x) = -\sqrt{1 - x^2} \sum_{n=0}^\infty \frac{f_n}{n + 1} \, U_n(x) , $$ {#eq:siec-hypersingular-solution}
trong đó vế phải hội tụ đều.
:::

::: proof
*Phần 1.* Hàm $\varphi'$ khả tích, và $\varphi$ bằng 0 tại các đầu mút. Vậy ta có thể lấy tích phân từng phần trên hai phần của $|t - x| > \varepsilon$. Còn lại các số hạng biên tại $x \pm \varepsilon$:
$$ \int_{|t - x| > \varepsilon} \frac{\varphi(t)}{(t - x)^2} \, dt = \frac{\varphi(x + \varepsilon) + \varphi(x - \varepsilon)}{\varepsilon} + \int_{|t - x| > \varepsilon} \frac{\varphi'(t)}{t - x} \, dt . $$
Ta trừ đi $\frac{2\varphi(x)}{\varepsilon}$. Thương $\frac{\varphi(x + \varepsilon) + \varphi(x - \varepsilon) - 2\varphi(x)}{\varepsilon}$ tiến tới $\varphi'(x) - \varphi'(x) = 0$. Đây là đẳng thức thứ nhất.

Với đẳng thức thứ hai, ta dùng các đa thức Chebyshev. Với $t = \cos\theta$ và $n \ge 0$, ta có $\sqrt{1 - t^2} \, U_n(t) = \sin(n + 1)\theta$. Đạo hàm theo $t$ là
$$ \frac{d}{dt} \Big( \sqrt{1 - t^2} \, U_n(t) \Big) = -\frac{(n + 1) \cos(n + 1)\theta}{\sin\theta} = -(n + 1) \, \frac{T_{n+1}(t)}{\sqrt{1 - t^2}} . $$ {#eq:siec-root-derivative}
Đặt $g = \varphi'$. Vì $\int_{-1}^1 g \, dt = \varphi(1) - \varphi(-1) = 0$, khai triển của $g$ trong $\mathcal{L}$ là $g = \frac{1}{\sqrt{1 - t^2}} \sum_{n \ge 1} a_n T_n$. Gọi $g_N$ là các tổng riêng và $\varphi_N(x) = \int_{-1}^x g_N \, dt$. Theo @eq:siec-root-derivative, $\varphi_N = -\sqrt{1 - t^2} \sum_{n=1}^N \frac{a_n}{n} U_{n-1}$, và do đó $T\varphi_N = \sum_{n=1}^N \frac{a_n}{n} T_n$ theo @prop:siec-chebyshev. Từ $T_n' = nU_{n-1}$, ta được $(T\varphi_N)' = \sum_{n=1}^N a_n U_{n-1} = Tg_N$. Do đó
$$ (T\varphi_N)(x) - (T\varphi_N)(y) = \int_y^x (Tg_N)(v) \, dv . $$
Cho $N \to \infty$. Theo bất đẳng thức Cauchy-Schwarz,
$$ |\varphi - \varphi_N| \le \int_{-1}^1 |g - g_N| \, dt \le \sqrt\pi \, \lVert g - g_N \rVert_{\mathcal{L}} \to 0 . $$ {#eq:siec-partial-sums}
Vậy $T\varphi_N \to T\varphi$ và $Tg_N \to Tg$ trong $\mathcal{L}$, và công thức đúng với $\varphi$ và $g$ và với hầu hết mọi $x$ và $y$. Cả hai hàm đều liên tục Hölder địa phương, nên $T\varphi$ và $Tg$ là các giá trị chính và liên tục (@lem:siec-principal-value). Khi đó công thức đúng với mọi $x$ và $y$, và ta có thể lấy đạo hàm của nó.

*Phần 2.* Hàm @eq:siec-root-derivative thuộc $\mathcal{L}$. Vậy phần 1 và @prop:siec-chebyshev cho @eq:siec-hypersingular.

*Phần 3.* Theo phần 1, một hàm $\varphi \in \mathcal{D}$ là một nghiệm khi và chỉ khi $g = \varphi'$ thỏa mãn $Tg = f$. Ngoài ra, $\int_{-1}^1 g \, dt = \varphi(1) - \varphi(-1) = 0$. Theo @thm:siec-finite-hilbert, có đúng một $g \in \mathcal{L}$ có cả hai tính chất, đó là $g = \frac{1}{\sqrt{1 - t^2}} \sum_n f_n T_{n+1}$, và hàm này liên tục Hölder địa phương. Khi đó $\varphi(x) = \int_{-1}^x g \, dt$ thuộc $\mathcal{D}$, và là nghiệm duy nhất. Theo @eq:siec-root-derivative, các tổng riêng của @eq:siec-hypersingular-solution là các hàm $\varphi_N$ của phần 1, và chúng hội tụ đều theo @eq:siec-partial-sums.
:::

Khác với lôgarit, ở đây không có độ dài ngoại lệ, và khác với $T$, ở đây không có hằng số tự do. Điều kiện $\varphi(\pm 1) = 0$ đã loại bỏ hằng số ấy. Trên một khoảng khác, nhân $\frac{1}{(t - x)^2}$ chỉ được nhân thêm một hệ số.

## Ba toán tử

Ba nhân của các mục vừa qua gắn với nhau (@fig:siec-map). Phần này dùng Mục 7.6. Nếu đã bỏ qua mục ấy, bạn có thể chuyển sang phần tiếp theo, vì phần đó không dùng $L$. Viết $N\varphi$ cho vế trái của @eq:siec-hypersingular-equation. Với các hàm thuộc $\mathcal{D}$, ta có
$$ \frac{d}{dx} L = T , \qquad \frac{d}{dx} T = N , \qquad T = L \, \frac{d}{dx} , \qquad N = T \, \frac{d}{dx} . $$ {#eq:siec-three}
Đẳng thức thứ nhất là phần 2 của @prop:siec-log-chebyshev, còn đẳng thức thứ hai và thứ tư là phần 1 ở trên. Với đẳng thức thứ ba, ta lấy tích phân từng phần của $\frac{\varphi(t)}{t - x}$, với nguyên hàm $\log|t - x|$.

| Toán tử | Nhân | Biến | thành | Hạt nhân |
|---|---|---|---|---|
| $L$ | $-\frac1\pi \log \vert x - t \vert$ | $\frac{T_n}{\sqrt{1 - t^2}}$, $n \ge 1$ | $\frac1n T_n$ | $\{0\}$, nhưng với độ dài 4 là một đường thẳng |
| $T$ | $\frac{1}{\pi(t - x)}$ | $\frac{T_n}{\sqrt{1 - t^2}}$ | $U_{n-1}$ | một đường thẳng |
| $N$ | $\frac{1}{\pi(t - x)^2}$ | $\sqrt{1 - t^2} \, U_n$ | $-(n + 1)U_n$ | $\{0\}$ |

Toán tử $L$ làm cho các hàm trơn hơn một đạo hàm, $T$ giữ nguyên cấp, và $N$ làm mất một đạo hàm, như một toán tử vi phân cấp một. Vì thế phương trình với $L$ là phương trình loại một có toán tử compact. Với phương trình có $N$, điều kiện $\varphi(\pm 1) = 0$ thuộc về bài toán.

::: figure fig:siec-map {fig=n24-siec-map width=0.72}
Các toán tử $L$, $T$ và $N$. Đạo hàm $\frac{d}{dx}$ nối chúng với nhau ở phía các giá trị và ở phía các mật độ. Các hệ số cho thấy điều gì xảy ra với đa thức Chebyshev thứ $n$.
:::

## Độ mở và ứng suất

::: example ex:siec-crack (Áp suất không đổi)
Ứng suất trên các mặt là $-p$. Theo @eq:siec-stress và @eq:siec-finite-part-derivative, độ mở $\delta$ là nghiệm của $\kappa N\delta = -p$. Với $p$ không đổi, ta dùng $U_0 = 1$ và $N\sqrt{1 - x^2} = -1$:
$$ \delta(x) = \frac p\kappa \sqrt{1 - x^2} . $$ {#eq:siec-opening-shape}
Vết nứt mở ra thành một elip (@fig:siec-crack). Với $x > 1$, công thức @eq:siec-stress không có điểm kỳ dị. Theo @eq:plem-root, ở đó tích phân $\frac1\pi \int_{-1}^1 \frac{\sqrt{1 - t^2}}{t - x} \, dt$ là $\sqrt{x^2 - 1} - x$. Đạo hàm của nó là $\frac1\pi \int \frac{\sqrt{1 - t^2}}{(t - x)^2} \, dt$. Vậy
$$ \sigma(x) = p \, \Big( \frac{x}{\sqrt{x^2 - 1}} - 1 \Big) , \qquad \sigma(1 + d) = \frac{p}{\sqrt{2d}} + O(1) \quad (d \to 0+) . $$ {#eq:siec-stress-ahead}
:::

::: figure fig:siec-crack {fig=n24-siec-crack width=0.95}
Bên trái: hai mặt của vết nứt khi áp suất không đổi. Độ mở được vẽ lớn hơn nhiều so với thực tế. Bên phải: ứng suất $\frac{\sigma(x)}{p}$ trên trục ở phía trước đầu vết nứt, và số hạng đầu $\frac{1}{\sqrt{2(x - 1)}}$.
:::

Tại đầu vết nứt, ứng suất trong mô hình là vô hạn, dù áp suất nhỏ đến đâu. Vì thế không thể hỏi ứng suất lớn nhất có vượt quá độ bền của vật liệu hay không. Các kỹ sư dùng hệ số đứng trước $\frac{1}{\sqrt{2\pi d}}$, gọi là *hệ số cường độ ứng suất*. Ở đây hệ số này là $p\sqrt\pi$. Với một vết nứt từ $-h$ đến $h$, phép đổi tỉ lệ $\delta(x) = h \, \delta_1(\frac xh)$ cho ứng suất $\sigma_1(\frac xh)$, với $\delta_1$ và $\sigma_1$ lấy từ ví dụ. Ở gần đầu vết nứt, ứng suất này là $p\sqrt{\frac{h}{2d}}$. Dưới cùng một áp suất, một vết nứt dài nguy hiểm hơn một vết nứt ngắn.

Số hạng đầu chỉ là một xấp xỉ tốt ở rất gần đầu vết nứt:

| $x$ | 1.01 | 1.1 | 1.5 | 2 |
|---|---|---|---|---|
| $\sigma(x)/p$ | 6.1240 | 1.4004 | 0.3416 | 0.1547 |
| $1/\sqrt{2(x - 1)}$ | 7.0711 | 2.2361 | 1.0000 | 0.7071 |

::: algorithm alg:siec-crack (Một phương trình siêu kỳ dị bằng các đa thức Chebyshev)
Đầu vào: vế phải `f` và số hệ số `n`. Hàm `Sines` là hàm của @alg:siec-airfoil. Đầu ra: các hệ số $c_k$ của nghiệm $\varphi = \sqrt{1 - x^2} \sum_k c_k U_k$ của $N\varphi = f$. Đây là hàm `Crack` của gói `examples/N24/singular`.

```go file=examples/N24/singular/singular.go region=crack
c := Sines(f, n)
for k := range c {
    c[k] /= -float64(k + 1)
}
return c
```
:::

Với áp suất $p(x) = e^x$ và $\kappa = 1$, ta gọi chương trình với $f = -e^x$. Chương trình cho các độ mở 0.7480, 1.0865 và 1.2088 tại $x = -0.5$, 0 và 0.5. Vết nứt mở ra rộng hơn ở phía có áp suất lớn hơn. Với 1, 2, 4 và 6 hệ số, giá trị tại 0.5 là 0.866025, 1.202194, 1.209323 và 1.208795.

::: check chk:siec-hypersingular
1. Tính $N \big( x\sqrt{1 - x^2} \big)$.
2. Hàm $\varphi(t) = 1 - |t|$ có thuộc $\mathcal{D}$ không? Điều gì sai tại $x = 0$?
3. Áp suất trong vết nứt là $p(x) = p_0 + p_1 x$. Tìm $\delta$. Với những $p_1$ nào thì $\delta \ge 0$ ở mọi nơi, để hai mặt không chạm nhau?
:::
