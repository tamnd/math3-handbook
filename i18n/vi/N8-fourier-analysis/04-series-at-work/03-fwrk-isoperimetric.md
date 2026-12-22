---
title: "Bất đẳng thức đẳng chu"
source: content/N8-fourier-analysis/04-series-at-work/03-fwrk-isoperimetric.md
source_hash: "034ba519"
translator: agent
reviewed_by: ""
---

Viết điểm $(x, y)$ của mặt phẳng thành $z = x + iy$. Khi đó một đường cong đóng được chạy một lần trong thời gian $2\pi$ là một hàm $z(\theta)$ có chu kỳ $2\pi$. Độ dài và diện tích của nó là các tổng theo các hệ số Fourier của nó.

## Độ dài và diện tích từ các hệ số

Cho $z = x + iy$ thuộc lớp $C^1$ trên $\mathbb{R}$ với chu kỳ $2\pi$, và đặt $c_n = \hat z(n)$. Đường cong không nhất thiết đơn. Ta gọi
$$ \mathcal{A}(z) = \frac12 \int_{-\pi}^{\pi} \big( x(\theta) y'(\theta) - y(\theta) x'(\theta) \big) \, d\theta $$ {#eq:fwrk-signed-area}
là diện tích có hướng của nó. Với một đường cong đóng đơn được chạy ngược chiều kim đồng hồ, định lý Green ở dạng @prop:area-line-integral nói rằng $\mathcal{A}(z)$ là diện tích của miền nằm bên trong đường cong.

::: proposition prop:fwrk-area (Độ dài và diện tích qua các hệ số) {lean="none: Mathlib has no area of a closed curve"}
Cho $z$ thuộc lớp $C^1$ trên $\mathbb{R}$ với chu kỳ $2\pi$, và đặt $c_n = \hat z(n)$. Khi đó
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} |z'(\theta)|^2 \, d\theta = \sum_{n \in \mathbb{Z}} n^2 |c_n|^2 , \qquad \mathcal{A}(z) = \pi \sum_{n \in \mathbb{Z}} n |c_n|^2 . $$ {#eq:fwrk-area}
:::

::: proof
Theo @prop:fser-derivative, $\widehat{z'}(n) = in c_n$, và đẳng thức Parseval cho $z'$ cho công thức thứ nhất. Với công thức thứ hai, $\overline{z} z' = (x - iy)(x' + iy') = (x x' + y y') + i (x y' - y x')$, nên $x y' - y x' = \operatorname{Im}(\overline{z} z')$. Dạng phân cực của đẳng thức Parseval, phần 4 của @thm:hilb-parseval, cho
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} \overline{z(\theta)} \, z'(\theta) \, d\theta = \langle z, z' \rangle = \sum_{n} \overline{c_n} \, (in c_n) = i \sum_n n |c_n|^2 . $$
Chuỗi hội tụ tuyệt đối, vì $|n| \, |c_n|^2 \le n^2 |c_n|^2$. Lấy phần ảo và nhân với $\frac12 \cdot 2\pi = \pi$.
:::

Các số hạng ứng với $n$ và $-n$ có một hình ảnh trực quan. Cặp $c_n e^{in\theta} + c_{-n} e^{-in\theta}$ chạy $|n|$ vòng quanh một elip với các bán trục $|c_n| + |c_{-n}|$ và $\big| |c_n| - |c_{-n}| \big|$, và diện tích có hướng của nó là $n \pi (|c_n|^2 - |c_{-n}|^2)$. Vậy @eq:fwrk-area nói rằng $\mathcal{A}(z)$ là tổng các diện tích có hướng của các elip này. @fig:fwrk-curve cho thấy một đường cong và các elip đầu tiên của nó. Với chính elip $z = a \cos\theta + i b \sin\theta$, ta có $c_{\pm 1} = \frac{a \pm b}{2}$ và các hệ số khác bằng không, nên $\mathcal{A}(z) = \pi \big( \frac{(a + b)^2}{4} - \frac{(a - b)^2}{4} \big) = \pi a b$.

::: figure fig:fwrk-curve {fig=n8-fwrk-curve panels=2 width=1.0}
(a)~Đường cong đóng $z = e^{i\theta} + 0.3 e^{-i\theta} + 0.15 i e^{2i\theta} + 0.05 e^{-2i\theta} + 0.03 e^{3i\theta} + 0.08 e^{-3i\theta}$ (nét liền), tổng riêng $S_1 z$ của nó, một elip (nét đứt), và $S_2 z$ (nét chấm). Đường cong có $L = 6.80456$ và $A = 2.93268$, nên $4\pi A/L^2 = 0.79593$. (b)~Các elip của các cặp $n = \pm 2$ và $n = \pm 3$, phóng to năm lần, với các diện tích có hướng $0.12566$ và $-0.05184$. Cộng chúng với diện tích $2.85885$ của $S_1 z$, ta được $A$.
:::

## Bất đẳng thức

Độ dài của một đường cong thuộc lớp $C^1$ là $L = \int |z'|$. Khi tốc độ $|z'|$ là hằng số, công thức thứ nhất của @eq:fwrk-area cho chính $L$, và đây là chỗ độ dài cung xuất hiện.

::: theorem thm:fwrk-isoperimetric (Bất đẳng thức đẳng chu) {lean="none: Mathlib has no area enclosed by a simple closed curve and no isoperimetric inequality"}
Cho $C$ là một đường cong đóng đơn, được tham số hóa bởi một ánh xạ tuần hoàn thuộc lớp $C^1$ trên $\mathbb{R}$ có vận tốc khác không. Gọi $L$ là độ dài của nó và $A$ là diện tích của miền nằm bên trong nó. Khi đó
$$ 4\pi A \le L^2 , $$
với dấu bằng đúng khi $C$ là một đường tròn.
:::

::: proof
Cho $\gamma : [0, L] \to \mathbb{C}$ là tham số hóa theo độ dài cung, chạy ngược chiều kim đồng hồ. Nó thuộc lớp $C^1$ với $|\gamma'| = 1$, vì vận tốc của tham số hóa đã cho không triệt tiêu. Vì ánh xạ đã cho tuần hoàn và thuộc lớp $C^1$, $\gamma$ thác triển lên $\mathbb{R}$ với chu kỳ $L$ và vẫn thuộc lớp $C^1$. Đặt $z(\theta) = \gamma(L\theta/2\pi)$. Khi đó $z$ có chu kỳ $2\pi$ và tốc độ hằng $|z'(\theta)| = L/2\pi$. Theo @prop:area-line-integral, $A = \mathcal{A}(z)$. Vậy theo @eq:fwrk-area,
$$ \frac{L^2}{4\pi^2} = \sum_n n^2 |c_n|^2 , \qquad A = \pi \sum_n n |c_n|^2 , $$
và do đó
$$ L^2 - 4\pi A = 4\pi^2 \sum_{n \in \mathbb{Z}} (n^2 - n) |c_n|^2 . $$ {#eq:fwrk-deficit}
Với mọi số nguyên $n$, $n^2 - n = n(n - 1) \ge 0$, vì $n$ và $n - 1$ không bao giờ trái dấu. Vậy $4\pi A \le L^2$. Dấu bằng xảy ra đúng khi $c_n = 0$ với mọi $n$ có $n(n - 1) \ne 0$, tức là với mọi $n \ne 0, 1$. Khi đó $z$ và $c_0 + c_1 e^{i\theta}$ là các hàm liên tục có cùng các hệ số, và chúng bằng nhau theo @thm:fser-uniqueness. Vậy $C$ là đường tròn tâm $c_0$ bán kính $|c_1|$. Ngược lại, một đường tròn bán kính $r$ có $L^2 = 4\pi^2 r^2 = 4\pi A$.
:::

Đây là chứng minh năm 1902 của Hurwitz [@hurwitz1902]. Bất đẳng thức Wirtinger cho bất đẳng thức này, không kèm trường hợp dấu bằng, chỉ trong một dòng. Tịnh tiến đường cong sao cho $c_0 = 0$. Khi đó $A = \frac12 \operatorname{Im} \int \overline{z} z' \le \frac12 \int |z| \, |z'|$, và bất đẳng thức Cauchy-Schwarz cùng @thm:fwrk-wirtinger cho
$$ A \le \pi \lVert z \rVert_2 \lVert z' \rVert_2 \le \pi \lVert z' \rVert_2^2 = \pi \frac{L^2}{4\pi^2} = \frac{L^2}{4\pi} . $$

Độ hụt $L^2 - 4\pi A$ trong @eq:fwrk-deficit kiểm soát mức độ $C$ cách xa một đường tròn, và @exr:fwrk-stability biến điều này thành một cận cho khoảng cách. Với một đường cong đóng tự cắt, @eq:fwrk-deficit vẫn cho $4\pi \mathcal{A}(z) \le L^2$ với diện tích có hướng. Chương 2 của G3 chứng minh bất đẳng thức đẳng chu cho các đường cong thuộc lớp $C^1$ từng khúc bằng đường tròn so sánh của Schmidt, và bất đẳng thức đúng với mọi đường cong đóng có độ dài hữu hạn [@hurwitz1902].

Elip với các bán trục $2$ và $1$ cho thấy độ lớn của độ hụt. Độ dài của nó là một tích phân elliptic, $L = 9.68845$, và diện tích của nó là $2\pi$, nên $4\pi A/L^2 = 0.84117$ (@exr:fwrk-ellipse).

::: algorithm alg:fwrk-area (Độ dài và diện tích từ các hệ số)
1. đầu vào: các hệ số $c_n$ của một đường cong đóng với $|n| \le N$, và một số điểm mẫu $M > 2N$
2. $A \leftarrow \pi \sum_{|n| \le N} n |c_n|^2$
3. với $j = 0, \dots, M - 1$: $\theta_j \leftarrow 2\pi j/M$ và $v_j \leftarrow \big| \sum_{|n| \le N} in c_n e^{in\theta_j} \big|$
4. $L \leftarrow \frac{2\pi}{M} \sum_j v_j$
5. trả về $L$, $A$ và tỉ số $4\pi A/L^2$
:::

Bước 4 là công thức hình thang cho $\int |z'|$, hội tụ nhanh vì $|z'|$ trơn và tuần hoàn khi $z'$ không triệt tiêu.

```go file=examples/N8/heat/heat.go region=area
area = 0.0
for n, cn := range c {
    area += float64(n) * real(cn*cmplx.Conj(cn))
}
area *= math.Pi
length = 0.0
for j := 0; j < m; j++ {
    theta := 2 * math.Pi * float64(j) / float64(m)
    var v complex128
    for n, cn := range c {
        v += complex(0, float64(n)) * cn * cmplx.Exp(complex(0, float64(n)*theta))
    }
    length += cmplx.Abs(v)
}
length *= 2 * math.Pi / float64(m)
```

::: check chk:fwrk-isoperimetric
1. Dùng @eq:fwrk-area để tìm diện tích có hướng của $z(\theta) = e^{-i\theta}$. Dấu của nó cho biết điều gì?
2. Với $0 < \varepsilon < 1$, đường cong $z = e^{i\theta} + \varepsilon e^{-i\theta}$ là một elip. Tìm các bán trục của nó, và diện tích của nó từ @eq:fwrk-area.
3. Chứng minh dùng việc $n$ là số nguyên ở chỗ nào?
:::
