---
title: "Bước nhảy gần ma trận đơn vị"
source: content/N24-integral-equations/08-riemann-hilbert/09-rhpr-small-norm.md
source_hash: "605c1930"
translator: agent
reviewed_by: ""
---

Với hầu hết các ma trận $G$, ta không thể tính các nhân tử ở dạng đóng. Nhưng nếu $G$ gần ma trận đơn vị, thì một chuỗi cho ta nghiệm, và $\Phi$ cũng gần ma trận đơn vị. Cách này dùng được cả khi $G$ không liên tục. Trong mục này, $\Gamma$ là đường tròn đơn vị và $G = I + \Delta$, trong đó $\Delta$ là một hàm đo được, bị chặn, nhận giá trị là các ma trận $N \times N$.

## Bối cảnh trong $L^2$

Với một ma trận $A$, gọi $|A|$ là chuẩn của nó như một toán tử trên $\mathbb{C}^N$ với chuẩn Euclid. Gọi $|A|_F = \big( \sum_{i,j} |A_{ij}|^2 \big)^{1/2}$ là chuẩn Frobenius. Nhân từng cột của $B$ với $A$, ta thấy rằng $|AB|_F \le |A| \, |B|_F$. Ta đặt
$$ \delta = \operatorname{ess\,sup}_{|t| = 1} |\Delta(t)| . $$ {#eq:rhpr-delta}

Gọi $\mathcal{H}$ là không gian Hilbert của các hàm ma trận $F$ trên đường tròn có
$$ \|F\|^2 = \frac{1}{2\pi} \int_0^{2\pi} |F(e^{i\theta})|_F^2 \, d\theta < \infty , \qquad F = \sum_{n \in \mathbb{Z}} F_n t^n , \qquad \|F\|^2 = \sum_{n \in \mathbb{Z}} |F_n|_F^2 . $$ {#eq:rhpr-l2}
Ở đây $F_n$ là ma trận của các hệ số Fourier của các phần tử, và đẳng thức cuối là đẳng thức Parseval cho các phần tử (@thm:ltwo-riesz-fischer). Gọi $\mathcal{H}_+$ là không gian con đóng gồm các hàm có $F_n = 0$ với $n < 0$, và $\mathcal{H}_-$ là không gian con đóng gồm các hàm có $F_n = 0$ với $n \ge 0$. Hai không gian con này trực giao với nhau, và mỗi $F \in \mathcal{H}$ là tổng của hai phần của nó
$$ P_+ F = \sum_{n \ge 0} F_n t^n \in \mathcal{H}_+ , \qquad P_- F = \sum_{n < 0} F_n t^n \in \mathcal{H}_- . $$
Theo @eq:plem-circle, đối với các hàm liên tục Hölder, đây là các toán tử $P_\pm = \frac12 (I \pm S)$ của Chương 6. Là các phép chiếu trực giao, chúng có chuẩn 1.

Một hàm thuộc $\mathcal{H}_+$ là giá trị biên của chuỗi lũy thừa $\sum_{n \ge 0} F_n z^n$, chuỗi này hội tụ khi $|z| < 1$. Một hàm thuộc $\mathcal{H}_-$ là giá trị biên của chuỗi $\sum_{n < 0} F_n z^n$ với $|z| > 1$. Theo đẳng thức Parseval, các hàm trên các đường tròn bán kính $r$ hội tụ đến $F$ trong $\mathcal{H}$ khi $r \to 1$.

::: definition def:rhpr-l2-solution (Nghiệm theo nghĩa L²) {lean="none: thư viện không có không gian Hardy của các hàm ma trận"}
Một *nghiệm theo nghĩa $L^2$* của bài toán $\Phi^+ = G\Phi^-$ với $\Phi(\infty) = I$ là một cặp hàm ma trận có
$$ \Phi^+ \in \mathcal{H}_+ , \qquad \Phi^- - I \in \mathcal{H}_- , \qquad \Phi^+(t) = G(t) \, \Phi^-(t) \quad \text{với hầu hết } t . $$ {#eq:rhpr-l2-problem}
Ta cũng viết $\Phi$ cho hàm ứng với hai chuỗi, xác định ở phía trong và ở phía ngoài đường tròn.
:::

Nếu $\Phi$ chỉnh hình ở phía trong và ở phía ngoài đường tròn, liên tục đến tận đường tròn từ cả hai phía, có giới hạn $I$ tại $\infty$, và thỏa mãn điều kiện bước nhảy, thì $\Phi$ là một nghiệm như vậy. Vậy mọi khẳng định về tính duy nhất dưới đây cũng đúng đối với các hàm này.

## Chuỗi Neumann

::: theorem thm:rhpr-small-norm (Bước nhảy gần ma trận đơn vị) {lean="none: thư viện có chuỗi Neumann nhưng không có phép chiếu Hardy của các hàm ma trận"}
Cho $\Delta$ đo được với $\delta < 1$ trong @eq:rhpr-delta, và $G = I + \Delta$.

1. Bài toán @eq:rhpr-l2-problem có đúng một nghiệm. Nghiệm này thỏa mãn
$$ \Phi^- = I - P_-(\Delta \Phi^-) , \qquad \Phi^+ = I + P_+(\Delta \Phi^-) . $$ {#eq:rhpr-small-equation}
2. $\Phi$ gần $I$:
$$ \|\Phi^+ - I\|^2 + \|\Phi^- - I\|^2 \le \frac{N \delta^2}{1 - \delta^2} . $$ {#eq:rhpr-small-bound}
3. Đặt $T F = -P_-(\Delta F)$. Khi đó $\Phi^- = \sum_{k=0}^\infty T^k I$, và
$$ \Big\| \Phi^- - \sum_{k=0}^n T^k I \Big\| \le \frac{\sqrt N \, \delta^{n+1}}{\sqrt{1 - \delta^2}} \qquad (n \ge 0) . $$ {#eq:rhpr-small-error}
4. Với mọi $z$ không nằm trên đường tròn, $|\Phi(z) - I|_F \le \frac{\sqrt N \, \delta}{\sqrt{1 - \delta^2}} \cdot \frac{1}{\sqrt{|1 - |z|^2|}}$.
:::

::: proof
*Phần 1.* Cho $\Phi$ là một nghiệm. Khi đó $\Phi^+ - \Phi^- = \Delta\Phi^-$, tức là
$$ (\Phi^+ - I) - (\Phi^- - I) = \Delta \Phi^- . $$ {#eq:rhpr-small-split}
Ngoặc thứ nhất thuộc $\mathcal{H}_+$ và ngoặc thứ hai thuộc $\mathcal{H}_-$. Ta áp dụng $P_-$ và $P_+$ và được @eq:rhpr-small-equation. Ngược lại, nếu $\Phi^- \in \mathcal{H}$ thỏa mãn phương trình thứ nhất của @eq:rhpr-small-equation, và $\Phi^+$ được định nghĩa bằng phương trình thứ hai, thì $\Phi^- - I \in \mathcal{H}_-$, $\Phi^+ \in \mathcal{H}_+$, và hiệu là $\Phi^+ - \Phi^- = \Delta\Phi^-$. Vậy ta phải giải $(I - T)\Phi^- = I$ trong $\mathcal{H}$, trong đó $I$ ở vế phải là hàm ma trận hằng. Ta có
$$ \|TF\| \le \|\Delta F\| \le \delta \|F\| , $$
vì $P_-$ có chuẩn 1. Vì $\delta < 1$, chuỗi Neumann (@prop:cmap-neumann) cho thấy rằng có đúng một nghiệm, $\Phi^- = \sum_k T^k I$.

*Phần 2.* Đặt $x = \|\Phi^- - I\|^2$ và $y = \|\Phi^+ - I\|^2$. Hai ngoặc trong @eq:rhpr-small-split trực giao với nhau, nên $x + y = \|\Delta\Phi^-\|^2 \le \delta^2 \|\Phi^-\|^2$. Hằng số $I$ có chuẩn $\sqrt N$ và trực giao với $\mathcal{H}_-$, nên
$$ \|\Phi^-\|^2 = N + x . $$ {#eq:rhpr-small-pythagoras}
Do đó $(1 - \delta^2) x + y \le N\delta^2$. Ta chia cho $1 - \delta^2 \le 1$ và được $x + y \le \frac{N\delta^2}{1 - \delta^2}$.

*Phần 3.* Phần dư của chuỗi sau $n + 1$ số hạng là $\sum_{k > n} T^k I = T^{n+1} \Phi^-$. Chuẩn của phần dư không quá $\delta^{n+1} \|\Phi^-\|$, và $\|\Phi^-\|^2 \le N + \frac{N\delta^2}{1 - \delta^2} = \frac{N}{1 - \delta^2}$.

*Phần 4.* Với $|z| < 1$, bất đẳng thức Cauchy-Schwarz cho $|\sum_{n \ge 0} F_n z^n|_F \le \|F\| \big( \sum_{n \ge 0} |z|^{2n} \big)^{1/2} = \|F\| \, (1 - |z|^2)^{-1/2}$. Với $|z| > 1$ và $F \in \mathcal{H}_-$, tổng là $\sum_{n \ge 1} |z|^{-2n} = \frac{1}{|z|^2 - 1}$. Bây giờ ta dùng phần 2.
:::

Thứ tự của các nhân tử là quan trọng: trong $T$, ma trận $\Delta$ đứng bên trái $\Phi^-$, như trong $\Phi^+ = G\Phi^-$. Cận 1 cho $\delta$ là cận tốt nhất có thể. Với $N = 1$ và $\Delta = \delta t$, nghiệm là $\Phi = 1 + \delta z$ ở phía trong và 1 ở phía ngoài nếu $\delta < 1$. Với $\delta > 1$, chỉ số của $1 + \delta t$ là 1, và có nhiều hơn một nghiệm với $\Phi(\infty) = 1$. Với $\delta = 1$, hệ số có một không điểm.

::: example ex:rhpr-small-matrix (Một chuỗi dừng lại)
Cho $N = 2$ và $\Delta(t) = \begin{pmatrix} 0 & \delta t \\ \frac\delta t & 0 \end{pmatrix}$ với $0 \le \delta < 1$. Ma trận này có chuẩn $\delta$. Bước thứ nhất là $TI = -P_- \Delta = \begin{pmatrix} 0 & 0 \\ -\frac\delta t & 0 \end{pmatrix}$. Tích $\Delta \cdot TI$ chỉ có một phần tử khác 0 là $\delta t \cdot \big( {-\frac\delta t} \big) = -\delta^2$, một hằng số, nên $T^2 I = 0$. Chuỗi dừng lại, và
$$ \Phi^- = \begin{pmatrix} 1 & 0 \\ -\frac\delta t & 1 \end{pmatrix} , \qquad \Phi^+ = (I + \Delta)\Phi^- = \begin{pmatrix} 1 - \delta^2 & \delta t \\ 0 & 1 \end{pmatrix} . $$ {#eq:rhpr-small-matrix}
Tổng các bình phương trong @eq:rhpr-small-bound là $\delta^2 + (\delta^4 + \delta^2)$, và cận là $\frac{2\delta^2}{1 - \delta^2}$. Khi $\delta \to 1$, định thức $1 - \delta^2$ của $\Phi^+$ tiến tới 0.
:::

::: algorithm alg:rhpr-neumann (Chuỗi Neumann trên đường tròn)
Đầu vào: hàm `delta` nhận giá trị là các ma trận vuông, số số hạng và số điểm $n$. Đầu ra: các hệ số Fourier của các tổng riêng của chuỗi cho $\Phi^-$. Mỗi số hạng cần một phép nhân tại mỗi điểm và một phép biến đổi Fourier nhanh cho mỗi phần tử.

```go file=examples/N24/rhp/rhp.go region=neumann
size := len(delta(1))
term, sum := constant(size, n), constant(size, n)
var out [][][][]complex128
for m := 0; ; m++ {
    out = append(out, coefficients(sum))
    if m == terms-1 {
        return out
    }
    next := zero(size, n)
    for j := 0; j < n; j++ {
        d := delta(Point(j, n))
        for i := range d {
            for k := range d {
                for l := range d {
                    next[i][k][j] += d[i][l] * term[l][k][j]
                }
            }
        }
    }
    for i := range next {
        for k := range next[i] {
            c := Fourier(next[i][k])
            for j := range c { // the term is -P_-(delta * the last term)
                next[i][k][j] = Minus(c, Point(j, n))
                sum[i][k][j] += next[i][k][j]
            }
        }
    }
    term = next
}
```
:::

Ta thử chương trình với một hàm, $G(t) = 1 + \delta \cos\theta$ với $t = e^{i\theta}$. Ở đây nghiệm đã biết. Với $r = \frac{1 - \sqrt{1 - \delta^2}}{\delta}$, ta có $G(t) = \frac{\delta}{2r} (1 + rt)\big(1 + \frac rt\big)$. Vậy $\Phi = \frac{\delta}{2r}(1 + rz)$ ở phía trong và $\Phi = \frac{1}{1 + r/z}$ ở phía ngoài. Bảng sau cho các sai số $\|\Phi^- - \sum_{k \le n} T^k 1\|$ mà chương trình tính được với 256 điểm, và cận @eq:rhpr-small-error với $n = 0$.

| $\delta$ | 1 số hạng | 2 số hạng | 3 số hạng | 4 số hạng | cận cho 1 số hạng |
| --- | --- | --- | --- | --- | --- |
| 0.1 | 0.05019 | 0.00252 | 0.00018 | 0.00001 | 0.10050 |
| 0.3 | 0.15538 | 0.02412 | 0.00520 | 0.00125 | 0.31449 |
| 0.6 | 0.35355 | 0.12247 | 0.05568 | 0.02753 | 0.75000 |

Các sai số nhỏ hơn các cận, vì các cận chỉ dùng giá trị lớn nhất của $|\Delta|$. Với $\delta$ nhỏ, sai số thứ nhất xấp xỉ $\frac\delta2$ (@fig:rhpr-small-norm).

::: figure fig:rhpr-small-norm {fig=n24-rhpr-small-norm width=0.72}
Sai số của các tổng gồm 1, 2 và 3 số hạng của chuỗi Neumann cho $G(t) = 1 + \delta \cos\theta$, theo $\delta$. Cả hai trục có thang lôgarit. Với $\delta$ nhỏ, ba đường cong gần như là các đường thẳng có hệ số góc 1, 2 và 3.
:::

Nếu $G$ liên tục Hölder và gần $I$, thì các chỉ số riêng của $G$ bằng 0 (@exr:rhpr-near-identity). Vậy các bước nhảy của các chỉ số riêng trong @ex:rhpr-partial-indices không xảy ra gần $I$.

Định lý này là bước cuối của một phương pháp cho các bài toán có một tham số lớn $n$. Người ta đổi ẩn hàm và dời các đường cong, cho đến khi mọi bước nhảy có dạng $I + O(\frac1n)$. Khi đó định lý nói rằng nghiệm là $I + O(\frac1n)$, và người ta đi ngược trở lại. Percy Deift và Xin Zhou đã tìm ra phương pháp này vào năm 1993 [@deiftzhou1993]. Phương pháp này cần định lý trên các đường cong khác đường tròn. Ở đó, $P_-$ cũng bị chặn, nhưng chuẩn của nó có thể lớn hơn 1. Vì vậy người ta đòi hỏi $\delta$ nhỏ hơn.

::: check chk:rhpr-small-norm
1. Vì sao ta dùng chuẩn $|A|$ cho $\Delta$, mà không dùng chuẩn Frobenius?
2. Giải $\Phi^+ = (1 + \frac\delta t) \Phi^-$ với $\Phi(\infty) = 1$ khi $|\delta| < 1$, và tính hai số hạng đầu của chuỗi Neumann.
3. Cho $\Delta(t)$ bằng 0 ở ngoài một cung có độ dài $\eta$, trên cung đó $|\Delta| \le \delta < 1$. Chỉ ra rằng $\|\Phi^+ - I\|$ nhỏ khi $\eta$ nhỏ.
:::
