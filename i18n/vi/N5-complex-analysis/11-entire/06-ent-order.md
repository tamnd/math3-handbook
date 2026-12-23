---
title: Cấp của một hàm nguyên
source: content/N5-complex-analysis/11-entire/06-ent-order.md
source_hash: "6ec974f9"
translator: agent
reviewed_by: ""
---

Theo @prop:cif-polynomial-growth, một hàm nguyên với $|f(z)| \le C |z|^d$ khi $|z|$ lớn là một đa thức. Mọi hàm nguyên khác tăng nhanh hơn mọi lũy thừa của $|z|$. Thang đo cho sự tăng trưởng này là $e^{|z|^{\lambda}}$, và số mũ $\lambda$ phù hợp là cấp. Trong suốt mục này, $M(r) = \max_{|z| = r} |f(z)|$.

## Cấp

::: definition def:ent-order (Cấp của một hàm nguyên)
Một hàm nguyên $f$ có **cấp hữu hạn** khi có một $\lambda \ge 0$ với
$$ M(r) \le e^{r^{\lambda}} \qquad \text{với mọi giá trị lớn của } r . $$
Cận dưới đúng $\rho$ của mọi $\lambda$ như vậy là **cấp của hàm nguyên** $f$. Nếu không có $\lambda$ nào, $f$ có cấp $\rho = \infty$.
:::

::: lean def:ent-order
:::

Với $f$ khác hằng, $M(r) \to \infty$ theo [[liouville-theorem|định lý Liouville]], và cấp là
$$ \rho = \limsup_{r \to \infty} \frac{\log \log M(r)}{\log r} . $$ {#eq:ent-order-limsup}
Thật vậy, $M(r) \le e^{r^{\lambda}}$ nói rằng $\log \log M(r) \le \lambda \log r$. Vậy cấp là độ dốc của $\log \log M(r)$ theo $\log r$ khi $r$ lớn, như @fig:ent-order cho thấy.

::: proposition prop:ent-order-examples (Cấp của một số hàm nguyên) {lean="none: needs a separate growth estimate for each of the functions; the proof is long"}
1. Một đa thức có cấp $0$.
2. Với mỗi số nguyên $k \ge 1$, hàm $e^{z^k}$ có cấp $k$. Các hàm $\sin z$ và $\cos z$ có cấp $1$.
3. Hàm $\cos \sqrt{z} = \sum_{n \ge 0} \frac{(-1)^n z^n}{(2n)!}$ là hàm nguyên và có cấp $\frac{1}{2}$.
4. Hàm $e^{e^z}$ có cấp $\infty$.
:::

::: proof
1. Nếu $|p(z)| \le C r^d$ trên $|z| = r$, thì $\log \log M(r) \le \log(\log C + d \log r)$, và biểu thức này chia cho $\log r$ dần tới $0$.

2. Trên $|z| = r$, $|e^{z^k}| = e^{\operatorname{Re} z^k} \le e^{r^k}$, với đẳng thức tại $z = r$. Vậy $M(r) = e^{r^k}$ và $\rho = k$. Với hàm sin, $|\sin z| \le \frac{1}{2}(|e^{iz}| + |e^{-iz}|) \le e^{r}$ trên $|z| = r$. Tại $z = ir$, $|\sin z| = \sinh r \ge e^{r}/4$ với $r \ge 1$. Giá trị này lớn hơn $e^{r^{\lambda}}$ với $\lambda < 1$ và $r$ lớn, nên $\rho = 1$. Hàm côsin cũng vậy.

3. Chuỗi có bán kính $\infty$, nên hàm là hàm nguyên. Trên $|z| = r$ nó không vượt quá $\sum r^n/(2n)! = \cosh \sqrt{r} \le e^{\sqrt{r}}$. Tại $z = -r$ mọi số hạng đều dương, và giá trị là $\cosh \sqrt{r} \ge e^{\sqrt{r}}/2$. Vậy $\rho = \frac{1}{2}$, như trong phần 2.

4. Tại $z = r$ giá trị là $e^{e^{r}}$, lớn hơn $e^{r^{\lambda}}$ với mỗi $\lambda$ và $r$ lớn.
:::

::: figure fig:ent-order {fig=n5-ent-order width=0.52}
Các giá trị $\log \log M(r)$ theo $\log r$ với $e^z$, $\sin z$ và $\cos \sqrt{z}$, với $e \le r \le e^5$. Hai hàm đầu có độ dốc $1$ và hàm thứ ba có độ dốc $\frac{1}{2}$. Tại $r = 100$ ba giá trị là $4.605$, $4.598$ và $2.231$.
:::

Có những hàm nguyên với mỗi cấp $\rho \in [0, \infty]$. Một hàm siêu việt có thể có cấp $0$: tích $\prod_{n \ge 1} (1 - z/2^n)$ là một ví dụ (@exr:ent-zeros-order). Cấp không thay đổi khi cộng hay nhân với các hàm có cấp nhỏ hơn (@exr:ent-order-sum-product).

## Không điểm và sự tăng trưởng

Công thức Jensen chặn các không điểm của một hàm có cấp hữu hạn.

::: definition def:ent-exponent-convergence (Số mũ hội tụ)
Cho $a_1, a_2, \dots$ là các số phức khác không với $|a_n| \to \infty$. **Số mũ hội tụ** $\lambda$ của dãy là cận dưới đúng của các số $s > 0$ với $\sum_n |a_n|^{-s} < \infty$. Nó bằng $\infty$ khi không có $s$ nào như vậy, và bằng $0$ khi dãy hữu hạn.
:::

::: lean def:ent-exponent-convergence
:::

Số mũ hội tụ của các không điểm của $\sin z$, các điểm $k\pi$ với $k \ne 0$, là $1$. Các không điểm $((k + \frac{1}{2})\pi)^2$ của $\cos \sqrt{z}$ có số mũ $\frac{1}{2}$, vì $\sum k^{-2s}$ hội tụ đúng khi $s > \frac{1}{2}$. Các số $\log n$ có số mũ $\infty$.

::: proposition prop:ent-zero-count (Không điểm của hàm có cấp hữu hạn) {lean="none: needs a count of the zeros by the formula of Jensen and a sum by parts; the proof is long"}
Cho $f$ là hàm nguyên có cấp hữu hạn $\rho$ với $f(0) \ne 0$, và cho $a_1, a_2, \dots$ là các không điểm của nó, lặp lại theo cấp của chúng. Cho $\varepsilon > 0$. Khi đó:

1. $n(r) \le r^{\rho + \varepsilon}$ với mọi $r$ lớn;
2. $\sum_n |a_n|^{-s} < \infty$ với mỗi $s > \rho$.

Vậy số mũ hội tụ của các không điểm không vượt quá $\rho$.
:::

::: proof
1. Lấy $\lambda = \rho + \frac{\varepsilon}{2}$, sao cho $M(2r) \le e^{(2r)^{\lambda}}$ với $r$ lớn. Hàm $n$ tăng, nên $\int_r^{2r} \frac{n(t)}{t} \, dt \ge n(r) \log 2$. Theo @eq:ent-jensen-counting với bán kính $2r$,
$$ n(r) \log 2 \le \int_0^{2r} \frac{n(t)}{t} \, dt \le \log M(2r) - \log |f(0)| \le (2r)^{\lambda} - \log |f(0)| . $$
Với $r$ lớn, vế phải nhỏ hơn $r^{\rho + \varepsilon} \log 2$.

2. Lấy $\varepsilon$ với $\rho + \varepsilon < s$. Số các không điểm với $2^j \le |a_n| < 2^{j+1}$ không vượt quá $n(2^{j+1}) \le 2^{(j + 1)(\rho + \varepsilon)}$ với $j$ lớn, và mỗi không điểm có $|a_n|^{-s} \le 2^{-js}$. Vậy phần của chúng trong tổng không vượt quá $2^{\rho + \varepsilon} \, 2^{-j(s - \rho - \varepsilon)}$, các số hạng của một chuỗi hình học hội tụ. Hữu hạn không điểm trong $D(0, 1)$ chỉ thêm một lượng hữu hạn.
:::

@fig:ent-counting cho thấy hàm đếm của $\sin z$. Nó tăng như $\frac{2r}{\pi}$, lũy thừa bậc nhất của $r$, như cấp $1$ cho phép.

::: figure fig:ent-counting {fig=n5-ent-counting width=0.52}
Hàm đếm $n(r)$ của các không điểm $k\pi$ của $\sin z$, một hàm bậc thang với các bước nhảy $2$ tại $\pi, 2\pi, 3\pi, \dots$, và đường thẳng $\frac{2r}{\pi}$, với $0 \le r \le 20$. Tại $r = 20$, $n(20) = 13$ và $\frac{40}{\pi} = 12.73$.
:::

Cận $\lambda \le \rho$ có thể là ngặt: $e^{z}$ có cấp $1$ và không có không điểm, nên $\lambda = 0$. Mục tiếp theo chứng tỏ rằng $\lambda < \rho$ chỉ có thể xảy ra khi $\rho$ là một số nguyên.

::: check chk:ent-order
1. Tìm cấp của $z^3 e^{2z}$, $e^{z^2} + z$ và $\sin(z^2)$.
2. Tìm số mũ hội tụ của các dãy $n^2$, $n^{1/3}$ và $2^n$.
3. Một hàm nguyên $f$ với $f(0) = 1$ có $M(r) \le e^{r^2}$ với mọi $r$. Chứng tỏ rằng $f$ có nhiều nhất $4r^2/\log 2$ không điểm trong $D(0, r)$.
:::
