---
title: "Các khai triển"
source: content/N24-integral-equations/03-hilbert-schmidt-kernels/02-hske-expansion.md
source_hash: "2f843307"
translator: agent
reviewed_by: ""
---

Mục này viết các khai triển của N7 cho các nhân. Trong cả chương, $I$ và $J$ là các đoạn bị chặn, $y$ thuộc $I$ và $x$ thuộc $J$. Toán tử $K \colon L^2(I) \to L^2(J)$ có nhân $k \in L^2(J \times I)$. Tích trong $\langle f, g \rangle = \int \overline{f} g$ tuyến tính theo biến thứ hai, như trong N7. Vậy toán tử liên hợp $K^* \colon L^2(J) \to L^2(I)$ là $(K^* g)(y) = \int_J \overline{k(x, y)} \, g(x) \, dx$.

Theo @thm:cst-hilbert-schmidt-kernel, các toán tử như vậy chính là các toán tử Hilbert-Schmidt, và $\lVert K \rVert_{\mathrm{HS}} = \lVert k \rVert$. N7 phát biểu điều này cho $I = J = [0, 1]$. Từ đó ta được trường hợp tổng quát, vì $f \mapsto \sqrt{|I|} \, f(a + |I| t)$ là một ánh xạ unita từ $L^2(I)$ lên $L^2[0, 1]$ với $I = [a, a + |I|]$. Vậy $K$ compact và có các giá trị kỳ dị $s_1 \ge s_2 \ge \cdots > 0$. Có thể chỉ có hữu hạn giá trị kỳ dị, và $s_n \to 0$ nếu có vô hạn giá trị. Gọi $e_n \in L^2(I)$ là các hàm trực chuẩn với $K^* K e_n = s_n^2 e_n$, và đặt $\tilde e_n = K e_n / s_n \in L^2(J)$. Khai triển Schmidt (@thm:cst-schmidt) nói rằng
$$ K f = \sum_n s_n \, \langle e_n, f \rangle \, \tilde e_n , \qquad K e_n = s_n \tilde e_n , \qquad K^* \tilde e_n = s_n e_n . $$ {#eq:hske-schmidt-operator}

::: proposition prop:hske-kernel-expansion (Khai triển theo giá trị kỳ dị) {lean="none: thư viện không có toán tử tích phân với nhân trong L2 và không có khai triển Schmidt"}
Cho $k \in L^2(J \times I)$, và cho $s_n$, $e_n$ và $\tilde e_n$ như trên.

1. Trong $L^2(J \times I)$,
$$ k(x, y) = \sum_n s_n \, \tilde e_n(x) \, \overline{e_n(y)} , \qquad \lVert k \rVert^2 = \sum_n s_n^2 , \qquad \Big\lVert k - \sum_{n \le N} s_n \tilde e_n \overline{e_n} \Big\rVert^2 = \sum_{n > N} s_n^2 . $$ {#eq:hske-expansion}
2. Cho $k = \sum_n t_n \, a_n(x) \, \overline{b_n(y)}$ trong $L^2(J \times I)$, với các hàm trực chuẩn $a_n \in L^2(J)$, các hàm trực chuẩn $b_n \in L^2(I)$ và các số $t_1 \ge t_2 \ge \cdots > 0$. Khi đó $t_n = s_n$ với mọi $n$.
3. Nếu $k$ liên tục, thì có thể chọn mọi $e_n$ và mọi $\tilde e_n$ liên tục. Khi đó, với mỗi $f \in L^2(I)$, chuỗi $K f = \sum_n s_n \langle e_n, f \rangle \tilde e_n$ hội tụ tuyệt đối và đều trên $J$.
:::

::: proof
*Phần 1.* Các tích $w_n(x, y) = \tilde e_n(x) \overline{e_n(y)}$ trực chuẩn trong $L^2(J \times I)$, theo định lý Fubini. Theo @prop:cst-hs-compact, $\sum s_n^2 = \lVert K \rVert_{\mathrm{HS}}^2 = \lVert k \rVert^2 < \infty$. Vậy $h = \sum s_n w_n$ hội tụ trong $L^2(J \times I)$. Gọi $H$ là toán tử với nhân $h$. Toán tử với nhân $w_n$ là $f \mapsto \langle e_n, f \rangle \tilde e_n$, và $\lVert H - \sum_{n \le N} s_n \langle e_n, \cdot \rangle \tilde e_n \rVert \le \lVert h - \sum_{n \le N} s_n w_n \rVert \to 0$. Vậy $H f = \sum s_n \langle e_n, f \rangle \tilde e_n = K f$ với mỗi $f$. Hai nhân của cùng một toán tử bằng nhau hầu khắp nơi (@thm:cst-hilbert-schmidt-kernel), và do đó $k = h$. Hai công thức còn lại là đẳng thức Parseval cho các hàm trực chuẩn $w_n$.

*Phần 2.* Như trong phần 1, $K f = \sum t_n \langle b_n, f \rangle a_n$ và $K^* g = \sum t_n \langle a_n, g \rangle b_n$. Vậy $K^* K f = \sum t_n^2 \langle b_n, f \rangle b_n$. Do đó $K^* K b_n = t_n^2 b_n$, và $K^* K f = 0$ với mỗi $f$ trực giao với mọi $b_n$. Một toán tử tự liên hợp như vậy có các trị riêng khác 0 là $t_n^2$, đếm cả bội, và không có trị riêng khác 0 nào nữa.

*Phần 3.* Hàm $k$ liên tục đều. Theo bất đẳng thức Cauchy-Schwarz,
$$ |(K f)(x) - (K f)(x')| \le \Big( \int_I |k(x, y) - k(x', y)|^2 \, dy \Big)^{1/2} \lVert f \rVert , $$
nên $K f$ liên tục với mỗi $f \in L^2(I)$. Điều tương tự đúng với $K^*$. Vậy $\tilde e_n = K e_n / s_n$ và $e_n = K^* \tilde e_n / s_n$ hầu khắp nơi bằng các hàm liên tục, và ta lấy các hàm liên tục này. Với $x$ cố định, các số $s_n \overline{\tilde e_n(x)} = \int_I \overline{k(x, y) e_n(y)} \, dy$ là các tích trong của $e_n$ với hàm $y \mapsto \overline{k(x, y)}$. Bất đẳng thức Bessel cho $\sum_n s_n^2 |\tilde e_n(x)|^2 \le \int_I |k(x, y)|^2 \, dy \le C^2$ với một hằng số $C$ chung cho mọi $x$. Vậy
$$ \sum_{n > N} |s_n \langle e_n, f \rangle \tilde e_n(x)| \le C \Big( \sum_{n > N} |\langle e_n, f \rangle|^2 \Big)^{1/2} , $$
và vế phải tiến tới 0, đều theo $x$. Tổng của chuỗi là một hàm liên tục. Hàm này bằng $K f$ trong $L^2(J)$, nên cũng bằng $K f$ tại mỗi điểm.
:::

Chuỗi @eq:hske-expansion là **khai triển của một nhân theo giá trị kỳ dị**. Phần 2 rất có ích, vì nhờ đó ta đọc được các giá trị kỳ dị từ một chuỗi đã biết.

Nếu $I = J$ và $k$ là nhân Hermite, tức là $k(x, y) = \overline{k(y, x)}$, thì $K$ tự liên hợp. Định lý phổ (@thm:cst-spectral) cho các hàm riêng trực chuẩn $e_n$ với các trị riêng thực $\mu_n \ne 0$. Khi đó $s_n = |\mu_n|$, còn $\tilde e_n = e_n$ hoặc $-e_n$, theo dấu của $\mu_n$, và khai triển là
$$ k(x, y) = \sum_n \mu_n \, e_n(x) \, \overline{e_n(y)} . $$ {#eq:hske-hermitian}
Chuỗi này hội tụ trong $L^2$ của hình vuông. Với một nhân liên tục không có trị riêng âm, chuỗi còn hội tụ đều. Đó là định lý Mercer (@thm:cst-mercer).

::: example ex:hske-one-product (Nhân $k(x, y) = x$)
Cho $k(x, y) = x$ trên $[0, 1]^2$. Đây là một tích. Các hàm $e_1(y) = 1$ và $\tilde e_1(x) = \sqrt3 \, x$ có chuẩn 1, và
$$ x = \frac{1}{\sqrt3} \cdot \sqrt3 \, x \cdot 1 . $$
Vậy theo phần 2, giá trị kỳ dị duy nhất là $s_1 = \frac{1}{\sqrt3} = 0.577$. Toán tử là $(K f)(x) = x \int_0^1 f(y) \, dy$, và một hàm riêng ứng với một trị riêng $\mu \ne 0$ là một bội của $x$. Vì $K$ biến hàm $x$ thành $\frac12 x$, trị riêng khác 0 duy nhất là $\frac12$. Với một nhân không phải là nhân Hermite, hai dãy này có thể khác nhau.
:::

::: example ex:hske-min-expansion (Hai nhân với các hàm sin và cosin)
Nhân $\min(x, y)$ có khai triển của @prop:cst-min-kernel, với $\omega_n = (n - \frac12) \pi$:
$$ \min(x, y) = \sum_{n=1}^\infty \frac{1}{\omega_n^2} \cdot \sqrt2 \sin(\omega_n x) \cdot \sqrt2 \sin(\omega_n y) . $$
@fig:hske-modes vẽ bốn hàm riêng đầu tiên. Tại $x = y = 1$, mọi giá trị của hàm sin là $\pm 1$, và ta được $\sum_{n \ge 1} \frac{1}{(2n - 1)^2} = \frac{\pi^2}{8}$.

Toán tử lấy tích phân, $(V f)(x) = \int_0^x f(y) \, dy$ trên $L^2[0, 1]$, có nhân $v(x, y) = 1$ với $y < x$ và $v(x, y) = 0$ với $y > x$. Theo @prop:cst-volterra-norm, $e_n = \sqrt2 \cos(\omega_n y)$ và $s_n = \frac{1}{\omega_n}$. Khi đó $\tilde e_n = V e_n / s_n = \sqrt2 \sin(\omega_n x)$, và
$$ v(x, y) = \sum_{n=1}^\infty \frac{2}{\omega_n} \sin(\omega_n x) \cos(\omega_n y) \quad \text{trong } L^2([0, 1]^2) . $$
Các giá trị kỳ dị là $0.6366$, $0.2122$, $0.1273$, $0.0909$ và cứ thế tiếp tục. Nhưng $V$ hoàn toàn không có trị riêng (@ex:sptr-volterra-no-eigenvalue).
:::

::: figure fig:hske-modes {fig=n24-hske-modes width=0.72}
Bốn hàm riêng đầu tiên $\sqrt2 \sin((n - \frac12) \pi x)$ của nhân $\min(x, y)$. Hàm riêng thứ $n$ có $n - 1$ không điểm nằm giữa 0 và 1.
:::

## Cách tính

::: algorithm alg:hske-singular (Giá trị kỳ dị của một nhân)
**Đầu vào:** một nhân liên tục $k$, một công thức cầu phương trên $J$ với các nút $x_i$ và các trọng số $w_i > 0$, và một công thức cầu phương trên $I$ với các nút $y_j$ và các trọng số $w'_j > 0$. Số các nút $x_i$ không nhỏ hơn số các nút $y_j$.

**Đầu ra:** các giá trị kỳ dị xấp xỉ $s_n$, và các giá trị $\tilde e_n(x_i)$ và $e_n(y_j)$.

1. Lập ma trận $A$ với các phần tử $a_{ij} = \sqrt{w_i} \, k(x_i, y_j) \sqrt{w'_j}$.
2. Tìm các giá trị kỳ dị $s_n$ của $A$, với các vectơ trực chuẩn $\mathbf{u}_n$ và $\mathbf{v}_n$ sao cho $A \mathbf{v}_n = s_n \mathbf{u}_n$.
3. Đặt $\tilde e_n(x_i) = (\mathbf{u}_n)_i / \sqrt{w_i}$ và $e_n(y_j) = (\mathbf{v}_n)_j / \sqrt{w'_j}$.
:::

Nhờ các căn bậc hai, các tổng có đúng trọng số: $\sum_j w'_j |e_n(y_j)|^2 = \sum_j |(\mathbf{v}_n)_j|^2 = 1$ là công thức cầu phương cho $\int_I |e_n|^2 = 1$. Trong gói `examples/N24/schmidt`, bước 2 được thực hiện bằng các phép quay trên từng cặp cột.

```go file=examples/N24/schmidt/schmidt.go region=singular
a := make([][]float64, len(in.X)) // a[j] is column j
for j, y := range in.X {
    a[j] = make([]float64, len(out.X))
    for i, x := range out.X {
        a[j][i] = math.Sqrt(out.W[i]) * k(x, y) * math.Sqrt(in.W[j])
    }
}
left, s, right := SVD(a)
for n := range s {
    for i := range left[n] {
        left[n][i] /= math.Sqrt(out.W[i])
    }
    for j := range right[n] {
        right[n][j] /= math.Sqrt(in.W[j])
    }
}
```

Với công thức trung điểm có $n$ ô bằng nhau theo mỗi chiều, $A$ không chỉ là một xấp xỉ. Gọi $k_\square$ là nhân mà trên mỗi ô của hình vuông có giá trị bằng giá trị của $k$ tại tâm của ô ấy. Khi đó các giá trị kỳ dị của $A$ đúng bằng các giá trị kỳ dị của toán tử với nhân $k_\square$, theo phần 2 của @prop:hske-kernel-expansion với các hàm bậc thang $a_n$ và $b_n$. Trong @sec:hske-schmidt, ta sẽ thấy rằng sai số của mỗi giá trị kỳ dị không vượt quá $\lVert k - k_\square \rVert$, và số này tiến tới 0 với $k$ liên tục. Với $\min(x, y)$ và 10, 20, 40 và 80 ô, sai số của $s_1$ là $8.3 \cdot 10^{-4}$, $2.1 \cdot 10^{-4}$, $5.2 \cdot 10^{-5}$ và $1.3 \cdot 10^{-5}$. Với nhân Gauss, chúng tôi đã dùng một công thức Gauss có 30 nút. Các giá trị kỳ dị tính được mà nhỏ hơn $10^{-15} s_1$ chỉ là sai số làm tròn.

## Phương trình loại hai

Với một nhân Hermite, các hàm riêng cho nghiệm của $u - \lambda K u = g$. N7 có kết quả này cho các nhân liên tục (@thm:cst-hilbert-schmidt-solution), và chứng minh cho $k \in L^2(I \times I)$ rất ngắn. Nếu $u$ là một nghiệm, thì tích trong với $e_n$ cho $(1 - \lambda \mu_n) \langle e_n, u \rangle = \langle e_n, g \rangle$. Nếu $\lambda \mu_n \ne 1$ với mọi $n$, ta biết $\langle e_n, u \rangle$, và $u = g + \lambda K u$ trở thành
$$ u = g + \lambda \sum_n \frac{\mu_n}{1 - \lambda \mu_n} \, \langle e_n, g \rangle \, e_n . $$ {#eq:hske-second-kind}
Vì $\mu_n \to 0$, các số $\frac{1}{1 - \lambda \mu_n}$ bị chặn. Vậy chuỗi hội tụ trong $L^2(I)$, và một phép tính các hệ số cho thấy $u$ là một nghiệm. Toán tử $g \mapsto u - g$ bằng $\lambda$ lần toán tử tích phân có nhân $\sum_n \frac{\mu_n}{1 - \lambda \mu_n} e_n(x) \overline{e_n(y)}$. Nếu $\lambda \mu_m = 1$ với một $m$ nào đó, thì muốn có nghiệm, $g$ phải trực giao với mọi $e_m$ có $\lambda \mu_m = 1$, và khi đó nghiệm không duy nhất.

::: example ex:hske-resonance (Một tải trọng ở gần cộng hưởng)
Cho $k = \min(x, y)$ và $g = 1$. Một nghiệm của $u - \lambda K u = 1$ thỏa mãn $-u'' = \lambda u$ với $u(0) = 1$ và $u'(1) = 0$. Vậy với $\lambda > 0$,
$$ u(x) = \frac{\cos(\sqrt\lambda \, (1 - x))}{\cos \sqrt\lambda} , \qquad u(1) = \frac{1}{\cos \sqrt\lambda} . $$
Công thức này cho $u(1) = 1.8508$ với $\lambda = 1$, rồi $6.4126$ với $\lambda = 2$ và $46.293$ với $\lambda = 2.4$. Nghiệm tăng không bị chặn khi $\lambda \to \frac{1}{\mu_1} = \frac{\pi^2}{4} = 2.4674$. Tại giá trị này, $\langle e_1, 1 \rangle = \int_0^1 \sqrt2 \sin(\frac\pi2 y) \, dy = \frac{2 \sqrt2}{\pi} \ne 0$, và phương trình không có nghiệm.
:::

## Một sợi dây trên các lò xo

Các trị riêng của một phương trình vi phân cũng là các trị riêng của một toán tử tích phân. Nhờ đó ta được các cận cho chúng mà không cần công thức cho nghiệm.

::: proposition prop:hske-potential (Trị riêng khi có một hàm thế) {lean="none: thư viện không có trị riêng của bài toán biên"}
Cho $q \colon [0, 1] \to \mathbb{R}$ liên tục. Các số $\lambda$ sao cho
$$ -u'' + q u = \lambda u , \qquad u(0) = u(1) = 0 , $$ {#eq:hske-potential}
có một nghiệm $u \in C^2[0, 1]$ với $u \ne 0$ tạo thành một dãy $\lambda_1 < \lambda_2 < \cdots$ với $\lambda_n \to \infty$. Với mỗi $n$, các nghiệm tạo thành một không gian có số chiều 1, và
$$ n^2 \pi^2 + \min q \le \lambda_n \le n^2 \pi^2 + \max q . $$ {#eq:hske-potential-bounds}
Nói riêng, $|\lambda_n - n^2 \pi^2| \le \max |q|$.
:::

::: proof
Ta làm cho toán tử $-u'' + qu$ trở thành dương bằng cách tịnh tiến $q$, lấy nghịch đảo của toán tử này, so sánh nghịch đảo ấy với các nghịch đảo ứng với hai hàm thế hằng, và dùng nguyên lý min-max.

*Bước 1: tịnh tiến.* Đặt $p = q - \min q$ và $c = \max q - \min q$, vậy $0 \le p \le c$. Khi đó $\lambda$ ứng với $q$ khi và chỉ khi $\lambda - \min q$ ứng với $p$. Vậy ta phải chứng minh rằng các trị riêng ứng với $p$ là một dãy với $n^2 \pi^2 \le \lambda_n \le n^2 \pi^2 + c$.

*Bước 2: nghịch đảo.* Gọi $G$ là toán tử trên $L^2[0, 1]$ với nhân $\min(x, y) - xy$, và gọi $D$ là tập mọi $u \in C^1[0, 1]$ sao cho $u(0) = u(1) = 0$ và $u'$ liên tục tuyệt đối với $u'' \in L^2[0, 1]$. Với $f \in L^2[0, 1]$ và $u = G f$,
$$ u(x) = (1 - x) \int_0^x y f(y) \, dy + x \int_x^1 (1 - y) f(y) \, dy , \qquad u'(x) = - \int_0^x y f(y) \, dy + \int_x^1 (1 - y) f(y) \, dy , $$
nên $u \in D$ và $-u'' = f$. Nếu $u, \tilde u \in D$ có cùng đạo hàm cấp hai, thì $u - \tilde u$ là một hàm affine có giá trị 0 ở cả hai đầu, nên hàm này bằng 0. Vậy $G$ là một song ánh từ $L^2[0, 1]$ lên $D$, và nghịch đảo của nó là $u \mapsto -u''$.

Với $u \in L^2[0, 1]$ và $f \in L^2[0, 1]$, phương trình $u + G(pu) = G f$ có nghĩa là $u = G(f - pu)$. Vậy phương trình này đúng khi và chỉ khi $u \in D$ và $-u'' + pu = f$. Toán tử $u \mapsto G(pu)$ compact. Nếu $u + G(pu) = 0$, thì $-u'' + pu = 0$, và lấy tích phân từng phần $\bar u (-u'' + p u)$ ta được $\int_0^1 (|u'|^2 + p |u|^2) = 0$. Vậy $u' = 0$ và $u = 0$. Theo định lý luân phiên Fredholm (@thm:fred-alternative), $I + Gp$ có một nghịch đảo bị chặn, và $A_p = (I + G p)^{-1} G$ compact. Đây là một song ánh từ $L^2[0, 1]$ lên $D$, và $u = A_p f$ là hàm $u \in D$ duy nhất với $-u'' + pu = f$.

*Bước 3: các trị riêng.* Với $u, v \in D$, đặt
$$ Q_p(u, v) = \int_0^1 (\bar u' v' + p \bar u v) \, dx = \int_0^1 \overline{(-u'' + pu)} \, v \, dx = \int_0^1 \bar u \, (-v'' + pv) \, dx . $$
Với $u = A_p f$ và $v = A_p g$, đẳng thức này nói rằng $\langle f, A_p g \rangle = Q_p(u, v) = \langle A_p f, g \rangle$. Vậy $A_p$ tự liên hợp, và $\langle f, A_p f \rangle = Q_p(u, u) > 0$ với $f \ne 0$. Theo @thm:cst-spectral, toán tử này có các trị riêng $\nu_1 \ge \nu_2 \ge \cdots > 0$, có vô hạn trị riêng vì $A_p$ là đơn ánh, và $\nu_n \to 0$. Phương trình $A_p u = \nu u$ có nghĩa là $u \in D$ và $-u'' + pu = \frac1\nu u$, và khi đó $u'' = (p - \frac1\nu) u$ liên tục. Theo bước 2, giá trị $\lambda = 0$ không xuất hiện. Vậy các số $\lambda$ ứng với $p$ là các số $\frac{1}{\nu_n}$.

Cho $u$ và $\tilde u$ là hai nghiệm khác 0 ứng với cùng một $\lambda$. Một tổ hợp $w = \alpha u + \beta \tilde u$ nào đó, với $\alpha$ và $\beta$ không đồng thời bằng 0, có $w(0) = w'(0) = 0$. Khi đó $w(x) = \int_0^x (x - t) (p(t) - \lambda) w(t) \, dt$, và $w = 0$ theo tính duy nhất của nghiệm đối với phương trình Volterra (@thm:cmap-volterra, cho phần thực và phần ảo). Vậy mỗi không gian riêng có số chiều 1, và mọi $\nu_n$ đều khác nhau.

*Bước 4: so sánh.* Cho $f \in L^2[0, 1]$, $u = A_p f$ và $v \in D$. Vì $Q_p(u, v) = \langle f, v \rangle$ và $Q_p(u, u) = \langle f, A_p f \rangle$,
$$ 0 \le Q_p(v - u, v - u) = Q_p(v, v) - 2 \operatorname{Re} \langle f, v \rangle + \langle f, A_p f \rangle . $$
Vậy $\langle f, A_p f \rangle$ là giá trị lớn nhất của $2 \operatorname{Re} \langle f, v \rangle - Q_p(v, v)$ với $v \in D$, và giá trị này đạt được tại $v = u$. Tập $D$ không phụ thuộc vào $p$. Nếu ta thay $p$ bằng hằng số 0, thì $Q_p(v, v)$ giảm hoặc giữ nguyên, còn nếu ta thay $p$ bằng $c$, thì $Q_p(v, v)$ tăng hoặc giữ nguyên. Do đó
$$ \langle f, A_c f \rangle \le \langle f, A_p f \rangle \le \langle f, A_0 f \rangle \qquad \text{với mọi } f \in L^2[0, 1] . $$
Theo nguyên lý min-max (@thm:cst-min-max), $\nu_n(A_c) \le \nu_n(A_p) \le \nu_n(A_0)$. Với hàm thế hằng $c$, các nghiệm của $-u'' + cu = \lambda u$ với $u(0) = u(1) = 0$ là các bội của $\sin n\pi x$, với $\lambda = n^2 \pi^2 + c$. Vậy $\frac{1}{n^2 \pi^2 + c} \le \nu_n(A_p) \le \frac{1}{n^2 \pi^2}$, và đây là khẳng định cho $\lambda_n = \frac{1}{\nu_n}$.
:::

::: example ex:hske-potential (Hàm thế $q(x) = 10x$)
Các cận nói rằng $\lambda_n - n^2 \pi^2$ nằm giữa 0 và 10. Các giá trị tính được như sau.

| $n$ | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $\lambda_n$ | 14.7601 | 44.5109 | 93.8459 | 162.9256 | 251.7480 |
| $\lambda_n - n^2 \pi^2$ | 4.8905 | 5.0325 | 5.0195 | 5.0119 | 5.0079 |

Chương trình viết $u = \sum_{m \le 60} c_m \sqrt2 \sin m \pi x$ và tìm các trị riêng của ma trận của $-u'' + 10 x u$ trong cơ sở này. Các độ dịch chuyển đều gần 5, giá trị trung bình của $q$. Mệnh đề chỉ cho biết cỡ của chúng.
:::

::: check chk:hske-expansion
1. Cho $k(x, y) = 1$ trên $[0, 1]^2$. Khai triển theo giá trị kỳ dị của nhân này là gì?
2. Một nhân Hermite có trị riêng $-2$ với hàm riêng $e$ có chuẩn 1. Các $s$, $e_n$ và $\tilde e_n$ tương ứng là gì?
3. Cho $q = c$ là hằng số. Những cận nào trong @eq:hske-potential-bounds trở thành đẳng thức?
:::
