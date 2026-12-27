---
title: "Tính toán trên một lưới theo ln x"
source: content/N23-special-functions-asymptotics-approximation/11-mellin-and-hankel/09-melh-computing.md
source_hash: "f19cddbf"
translator: agent
reviewed_by: ""
---

## Quy tắc hình thang theo $\ln x$

Với $x = e^u$, biến đổi Mellin là $f^*(s) = \int_{-\infty}^\infty F(u) \, du$ với $F(u) = f(e^u) \, e^{su}$. Trong dải cơ bản, $F$ giảm theo hàm mũ ở cả hai đầu. Vì vậy ta lấy quy tắc hình thang trên cả đường thẳng, với một bước $h > 0$:
$$ S_h(s) = h \sum_{j=-\infty}^\infty f(e^{jh}) \, e^{jhs} . $$ {#eq:melh-trapezoid}
Các nút $e^{jh}$ cách đều nhau trên một thang lôgarit, và có nhiều nút ở gần 0. Một thừa số kỳ dị $x^{s-1}$ không gây hại gì.

*Sai số.* Cho $s = \sigma + it$, cho $f$ chỉnh hình trong hình quạt $|{\operatorname{Arg} z}| < \alpha$ với $\alpha \le \pi$, và giả sử
$$ M = \sup_{|\theta| < \alpha} e^{-t\theta} \int_0^\infty |f(x e^{i\theta})| \, x^{\sigma - 1} \, dx < \infty . $$ {#eq:melh-sector-bound}
Khi đó $F$ chỉnh hình với $|\operatorname{Im} z| < \alpha$, và $\int |F(u + i\theta)| \, du \le M$. Nếu ngoài ra $F(u + i\theta) \to 0$ khi $|u| \to \infty$, đều trên mỗi dải nhỏ hơn, thì @thm:eums-trapezoid-line cho
$$ |S_h(s) - f^*(s)| \le \frac{2M}{e^{2\pi\alpha/h} - 1} . $$ {#eq:melh-trapezoid-error}
Vậy khi giảm bước đi một nửa, thừa số mũ được bình phương, và số chữ số đúng tăng gấp đôi. Nếu @thm:psum-poisson áp dụng được cho $u \mapsto h F(hu)$, ta còn có một dạng chính xác:
$$ S_h(s) = \sum_{m=-\infty}^\infty f^* \Big( s + \frac{2\pi i m}{h} \Big) . $$ {#eq:melh-aliasing}
Sai số là tổng của các số hạng có $m \ne 0$. Các số hạng này nhỏ nếu $f^*$ nhỏ ở những điểm xa trên đường thẳng, về phía trên và về phía dưới.

::: example ex:melh-grid (Giá trị $\Gamma(\frac12)$)
Cho $f(x) = e^{-x}$ và $s = \frac12$. Trong hình quạt với $\alpha < \frac\pi2$ ta có $\int_0^\infty e^{-x \cos\theta} x^{-1/2} \, dx = \sqrt{\pi / \cos\theta}$. Vậy $M = \sqrt{\pi/\cos\alpha}$, và ta có thể lấy giá trị $\alpha$ cho cận tốt nhất. Các sai số $S_h - \sqrt\pi$ là các số $2 \operatorname{Re} \sum_{m \ge 1} \Gamma(\frac12 + \frac{2\pi i m}{h})$.

| $h$ | sai số | cận @eq:melh-trapezoid-error |
| --- | --- | --- |
| 1 | $1.37 \cdot 10^{-4}$ | $1.1 \cdot 10^{-3}$ |
| $\frac12$ | $1.24 \cdot 10^{-8}$ | $7.9 \cdot 10^{-8}$ |
| $\frac14$ | $2.9 \cdot 10^{-17}$ | $3.0 \cdot 10^{-16}$ |

Tổng phải được cắt cụt. Ở đầu bên phải, $e^{-e^u}$ nhỏ hơn $10^{-23}$ với $u \ge 4$. Ở đầu bên trái, $F$ chỉ giảm như $e^{u/2}$, và phần ở bên dưới $u = -U$ khoảng $2 e^{-U/2}$. Với $U = 64$, phần này là $2.5 \cdot 10^{-14}$, và với $h = \frac12$ ta cần 137 nút trên $[-64, 4]$. Một đầu trái giảm chậm tốn nhiều nút hơn là độ chính xác ở phần giữa. Ta có thể cải thiện đầu trái nhờ @thm:melh-direct: trừ đi các số hạng đầu của $f$ tại 0, vì đã biết tích phân của các số hạng này trên $(0, e^{-U})$.
:::

@fig:melh-grid (a) cho thấy hàm $F$ của ví dụ này cùng với các nút. Phần (b) so sánh quy tắc này với một quy tắc theo $x$. Ở quy tắc theo $x$, thừa số kỳ dị $x^{-1/2}$ hạn chế cấp chính xác, và sai số chỉ giảm như căn bậc hai của bước.

::: figure fig:melh-grid {fig=n23-melh-grid width=1}
Biến đổi của $e^{-x}$ tại $s = \frac12$. (a) Hàm $F(u) = e^{u/2} e^{-e^u}$ với $-8 \le u \le 3$ và các nút với $h = \frac12$. (b) Môđun của sai số theo số nút. Các chấm: quy tắc hình thang theo $u = \ln x$ trên $[-64, 4]$. Các ô vuông: quy tắc điểm giữa theo $x$ cho $e^{-x} x^{-1/2}$ trên $[0, 50]$.
:::

*Nhiều giá trị cùng một lúc.* Với $s = c + \frac{2\pi i k}{Nh}$ và $N$ nút $u_j = u_0 + jh$, tổng là
$$ h \, e^{2\pi i k u_0/(Nh)} \sum_{j=0}^{N-1} f(e^{u_j}) \, e^{c u_j} \, e^{2\pi i jk/N} . $$
Các số ứng với $-\frac N2 \le k < \frac N2$ lập thành một [[discrete-fourier-transform|biến đổi Fourier rời rạc]]. Biến đổi Fourier nhanh tính các số này với một bội của $N \log_2 N$ phép toán thay cho $N^2$ phép toán. Biến đổi ngược trên đường thẳng $\operatorname{Re} s = c$ là một tổng cùng loại.

## Biến đổi Hankel như một tương quan

Đặt $x = e^u$ và $y = e^w$. Khi đó
$$ \mathcal{H}_\nu f(e^w) = \int_{-\infty}^\infty f(e^u) \, e^{2u} \, J_\nu(e^{u + w}) \, du . $$ {#eq:melh-correlation}
Nhân chỉ phụ thuộc $u + w$. Với $u_j = u_0 + jh$ và $w_k = w_0 + kh$, trong đó $0 \le j, k < N$, quy tắc hình thang cho
$$ \mathcal{H}_\nu f(e^{w_k}) \approx \sum_{j=0}^{N-1} a_j \, b_{j+k} , \qquad a_j = h \, f(e^{u_j}) \, e^{2u_j} , \quad b_m = J_\nu(e^{u_0 + w_0 + mh}) . $$ {#eq:melh-discrete-hankel}
Ta chỉ cần $2N - 1$ giá trị của $J_\nu$ chứ không phải $N^2$ giá trị. Nếu ta đặt $a_j$ vào vị trí $-j$ của một mảng vòng, thì tổng trở thành một tích chập vòng, và ba biến đổi Fourier tính được tích chập này. Mảng phải có ít nhất $2N - 1$ vị trí, các chỗ trống được điền bằng số 0, để không chỉ số nào quay vòng lại và gặp một giá trị sai.

```go file=examples/N23/mellin/grid.go region=hankel
size := 1
for size < 2*n {
    size *= 2
}
a, b := make([]complex128, size), make([]complex128, size)
for j, v := range f {
    a[(size-j)%size] = complex(h*v*math.Exp(2*(u0+float64(j)*h)), 0)
}
for m := 0; m < 2*n-1; m++ {
    b[m] = complex(J(math.Exp(u0+w0+float64(m)*h)), 0)
}
fft(a, 1)
fft(b, 1)
for i := range a {
    a[i] *= b[i]
}
fft(a, -1)
g := make([]float64, n)
for k := range g {
    g[k] = real(a[k]) / float64(size)
}
return g
```

::: example ex:melh-hankel-check (Kiểm tra bằng các hàm riêng)
Theo @thm:melh-hankel-plancherel, $\phi_0(x) = e^{-x^2/2}$ và $\phi_1(x) = e^{-x^2/2}(1 - x^2)$ thỏa mãn $\mathcal{H}_0 \phi_0 = \phi_0$ và $\mathcal{H}_0 \phi_1 = -\phi_1$. Ta lấy $N$ nút với $u$ và $w$ từ $-11.5$ đến $2.3$, nên $x$ và $y$ đi từ $1.0 \cdot 10^{-5}$ đến $10.0$. Bảng sau ghi sai số lớn nhất về môđun tại $N$ điểm $y$.

| $N$ | $h$ | sai số cho $\phi_0$ | sai số cho $\phi_1$ |
| --- | --- | --- | --- |
| 32 | 0.445 | $7.5 \cdot 10^{-2}$ | $2.0 \cdot 10^{-1}$ |
| 64 | 0.219 | $5.2 \cdot 10^{-3}$ | $1.9 \cdot 10^{-2}$ |
| 128 | 0.109 | $2.4 \cdot 10^{-6}$ | $3.1 \cdot 10^{-5}$ |
| 256 | 0.0541 | $4.9 \cdot 10^{-11}$ | $4.9 \cdot 10^{-11}$ |

Sai số cuối cùng là phần của tích phân ở bên dưới $x_0 = e^{-11.5}$, phần này gần bằng $\frac{x_0^2}{2} = 5.1 \cdot 10^{-11}$. Ở đó thêm nút không giúp được gì, mà phải dời đầu bên trái. Các sai số lớn ứng với $y$ lớn. Trong hình quạt $|{\operatorname{Arg} z}| < \alpha$, thừa số $J_0(yz)$ tăng như $e^{y |z| \sin\alpha}$, nên $M$ phụ thuộc mạnh vào $y$, và $h$ phải đủ nhỏ đối với $y$ lớn nhất.

Với $f(x) = e^{-x^2}$, hàm có $\mathcal{H}_0 f(y) = \frac12 e^{-y^2/4}$, ta đã áp dụng chương trình hai lần trên cùng một lưới với $N = 256$. Kết quả trùng với $f$, sai khác không quá $2.6 \cdot 10^{-9}$.
:::

::: pitfall pit:melh-cutoff (Một phép cắt cụt làm thay đổi kết quả)
Cho $f(x) = x^{-1/2}$. Tích phân $\mathcal{H}_0 f(1) = \int_0^\infty \sqrt x \, J_0(x) \, dx$ không hội tụ, vì $J_0(x)$ chỉ giảm như $\sqrt{\frac{2}{\pi x}}$. Một chương trình phải dừng tại một $R$ nào đó và in ra một số:

| $R$ | 50 | 51 | 52 | 53 |
| --- | --- | --- | --- | --- |
| $\int_0^R \sqrt x \, J_0(x) \, dx$ | $-0.215$ | $0.435$ | $1.125$ | $1.220$ |

Giá trị này lên xuống với biên độ $\sqrt{2/\pi} = 0.798$ với mọi $R$, dù $R$ lớn đến đâu. Lưới theo $\ln x$ che giấu sự lên xuống ấy, vì chỗ cắt cụt của lưới ở rất xa, và bước của lưới ở đó lớn hơn một chu kỳ của $J_0$. Khi có thừa số $e^{-\delta x}$, tích phân hội tụ. Với $\delta = 0.1$, $0.01$ và $0.001$, tích phân là $0.5244$, $0.4832$ và $0.4785$. Giới hạn khi $\delta \to 0+$ là $\frac{\sqrt2 \, \Gamma(3/4)}{\Gamma(1/4)} = 0.4780$, như lời giải của @exr:melh-bessel cho thấy. Trước khi tính, ta phải nói rõ muốn nói đến số nào trong các số này.
:::

::: check chk:melh-computing
1. Đối với $f(x) = \frac{1}{1 + x}$ tại $s = \frac12$, sai số @eq:melh-aliasing phụ thuộc $h$ như thế nào? Nêu số hạng đầu tiên.
2. Vì sao có thể dùng công thức @eq:melh-discrete-hankel với $w_0 \ne u_0$, và việc ấy làm thay đổi gì về khối lượng tính toán?
3. Một chương trình tính $\mathcal{H}_0$ của hàm chỉ thị của $[0, 1]$ trên một lưới theo $\ln x$. Có thể áp dụng @eq:melh-trapezoid-error không?
:::
