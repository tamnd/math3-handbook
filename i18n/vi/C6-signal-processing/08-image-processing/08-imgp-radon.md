---
title: "Bức ảnh từ các bóng của nó"
source: content/C6-signal-processing/08-image-processing/08-imgp-radon.md
source_hash: "e4b5206a"
translator: agent
reviewed_by: ""
---

Một tia X yếu đi khi đi qua một vật thể. Lôgarit của tỉ số giữa cường độ trước và sau của nó là tích phân của mật độ dọc theo tia. Một máy quét đo số này cho mọi đường thẳng trong một mặt phẳng. Ta có tính được mật độ tại mỗi điểm không?

::: definition def:imgp-radon (Biến đổi Radon)
Với một góc $\varphi$, cho $\theta = (\cos\varphi, \sin\varphi)$ và $\theta^\perp = (-\sin\varphi, \cos\varphi)$. **Biến đổi Radon** của $f \in L^1(\mathbb{R}^2)$ là
$$ Rf(\varphi, s) = \int_{-\infty}^{\infty} f(s\theta + t\theta^\perp) \, dt . $$ {#eq:imgp-radon}
Với $\varphi$ cố định, hàm $Rf(\varphi, \cdot)$ là *hình chiếu* của $f$ ở góc $\varphi$.
:::

::: lean def:imgp-radon
:::

Đường thẳng này gồm các điểm $x$ có $\langle x, \theta \rangle = s$. Theo @thm:fub-fubini, trong tọa độ $(s, t)$, tích phân tồn tại với mỗi $\varphi$ và hầu khắp $s$, và hình chiếu thuộc $L^1(\mathbb{R})$. Các góc $\varphi$ và $\varphi + \pi$ cho cùng các đường thẳng, nên $0 \le \varphi < \pi$ là đủ.

::: example ex:imgp-discs (Một hình tròn và hai hình tròn)
Cho $f$ bằng $1$ trên hình tròn bán kính $1$ tâm $0$, và bằng $0$ ở ngoài. Đường thẳng ở khoảng cách $|s| < 1$ cắt hình tròn theo một dây cung có độ dài $2\sqrt{1 - s^2}$. Vậy mọi hình chiếu là $2\sqrt{1 - s^2}$ khi $|s| \le 1$ và $0$ ở ngoài.

Nếu tâm dời đến $a$, hình chiếu dời đi $\langle a, \theta \rangle$. Với hai hình tròn bán kính $1$ có tâm $(2, 0)$ và $(-2, 0)$, hình chiếu ở góc $0$ gồm hai nửa đường elip quanh $s = 2$ và $s = -2$. Ở góc $90^\circ$ hai bóng chồng khít lên nhau, và hình chiếu là $4\sqrt{1 - s^2}$. Các bóng không chồng lên nhau chừng nào $4 |\cos\varphi| \ge 2$, tức là đến $60^\circ$ so với trục nối hai tâm.
:::

## Hình chiếu và biến đổi Fourier

::: theorem thm:imgp-fourier-slice (Định lý lát cắt Fourier) {lean="none: the Fourier slice theorem needs a rotation of the plane as a change of variables and Fubini for the Fourier transform of the projection, which has no short proof from Mathlib"}
Cho $f \in L^1(\mathbb{R}^2)$. Với mọi góc $\varphi$ và mọi $\sigma \in \mathbb{R}$, biến đổi Fourier của hình chiếu là
$$ \int_{-\infty}^{\infty} Rf(\varphi, s) \, e^{-2\pi i s \sigma} \, ds = \hat f(\sigma \theta) . $$ {#eq:imgp-fourier-slice}
:::

::: proof
Ánh xạ $(s, t) \mapsto x = s\theta + t\theta^\perp$ là một phép quay, nên nó bảo toàn diện tích, và $\langle x, \theta \rangle = s$. Theo @thm:fub-fubini
$$ \hat f(\sigma\theta) = \int_{\mathbb{R}^2} f(x) \, e^{-2\pi i \sigma \langle x, \theta \rangle} \, dx = \int_{-\infty}^{\infty} \Big( \int_{-\infty}^{\infty} f(s\theta + t\theta^\perp) \, dt \Big) e^{-2\pi i s \sigma} \, ds . $$
:::

Vậy các hình chiếu xác định $\hat f$, và cùng với nó là $f$ hầu khắp nơi (@cor:ftr-injective). Với một hàm $w$ trên $\mathbb{R}$, ta viết
$$ (B_w f)(x) = \int_0^\pi \int_{-\infty}^{\infty} |\sigma| \, w(\sigma) \, \hat f(\sigma\theta) \, e^{2\pi i \sigma \langle x, \theta \rangle} \, d\sigma \, d\varphi . $$ {#eq:imgp-back-projection}
Theo định lý lát cắt, $B_w f$ chỉ phụ thuộc vào $Rf$. Tích phân bên trong lọc hình chiếu ở góc $\varphi$ bằng bộ lọc có đáp ứng $|\sigma| \, w(\sigma)$, và lấy kết quả tại $s = \langle x, \theta \rangle$. Tích phân bên ngoài cộng các giá trị trên mọi đường thẳng qua $x$. Toàn bộ quá trình này là **chiếu ngược có lọc**.

::: theorem thm:imgp-filtered-back-projection (Chiếu ngược có lọc) {lean="none: the filtered back-projection formula needs the Fourier slice theorem and Fourier inversion in polar coordinates, which Mathlib does not give in this form"}
Cho $f \in L^1(\mathbb{R}^2)$.

1. Cho $w \colon \mathbb{R} \to \mathbb{C}$ đo được và chẵn, với $\int |\sigma| \, |w(\sigma)| \, d\sigma < \infty$. Khi đó tích phân kép @eq:imgp-back-projection hội tụ tuyệt đối với mọi $x$, và $B_w f = W * f$ với hàm liên tục bị chặn
$$ W(x) = \int_{\mathbb{R}^2} w(|\xi|) \, e^{2\pi i x \cdot \xi} \, d\xi . $$ {#eq:imgp-point-spread}
2. Nếu $f$ liên tục và $\hat f \in L^1(\mathbb{R}^2)$, thì với $w = 1$, tích phân kép hội tụ tuyệt đối với mọi $x$, và $B_1 f(x) = f(x)$.
:::

::: proof
Với một hàm Borel $G$ không âm hoặc khả tích trên $\mathbb{R}^2$, @thm:cvar-polar và việc chia đường tròn thành hai nửa cho
$$ \int_{\mathbb{R}^2} G(\xi) \, d\xi = \int_0^\pi \int_{-\infty}^{\infty} G(\sigma\theta) \, |\sigma| \, d\sigma \, d\varphi . $$ {#eq:imgp-polar}

Phần 1. Ta có thể thay đổi $w$ trên một tập có độ đo $0$ và xem nó là một hàm Borel. Theo @eq:imgp-polar với $G = |w(|\xi|)|$, hàm $w(|\xi|)$ khả tích trên $\mathbb{R}^2$. Vậy $W$ tồn tại và bị chặn, và nó liên tục theo @thm:mct-dominated. Vì $|\hat f| \le \lVert f \rVert_1$, hàm $G(\xi) = w(|\xi|) \, \hat f(\xi) \, e^{2\pi i x \cdot \xi}$ cũng khả tích. Bây giờ @eq:imgp-polar và định nghĩa của $\hat f$ cho
$$ (B_w f)(x) = \int_{\mathbb{R}^2} w(|\xi|) \Big( \int_{\mathbb{R}^2} f(y) \, e^{-2\pi i y \cdot \xi} \, dy \Big) e^{2\pi i x \cdot \xi} \, d\xi = \int_{\mathbb{R}^2} f(y) \, W(x - y) \, dy . $$
Ta được phép đổi thứ tự các tích phân, vì $|w(|\xi|)| \, |f(y)|$ khả tích trên $\mathbb{R}^2 \times \mathbb{R}^2$.

Phần 2. Theo @eq:imgp-polar với $G(\xi) = \hat f(\xi) e^{2\pi i x \cdot \xi}$, tích phân kép hội tụ tuyệt đối và bằng $\int \hat f(\xi) e^{2\pi i x \cdot \xi} d\xi$. Đây là $f(x)$ theo phần 2 của @thm:ftr-inversion.
:::

Trong phần 2, tích phân bên trong tồn tại với hầu khắp $\varphi$. Phần 1 không cần gì về $f$ ngoài $L^1$, nên nó áp dụng được cho các hình tròn và các bức ảnh khác có cạnh. Cái giá là một độ nhòe nhỏ.

## Chương trình

Giả sử ta có $M$ góc $\varphi_k = \frac{\pi k}{M}$ và các giá trị tại $s = l d$. Các mẫu cách nhau $d$ mang các tần số đến $\frac{1}{2d}$, nên ta lấy $w = 1$ khi $|\sigma| \le \frac{1}{2d}$ và $w = 0$ ngoài khoảng đó. Bộ lọc $|\sigma|$ trên dải tần số này có nhân $K$ với
$$ K(0) = \frac{1}{4d^2} , \qquad K(ld) = 0 \text{ với số chẵn } l \ne 0 , \qquad K(ld) = -\frac{1}{\pi^2 l^2 d^2} \text{ với số lẻ } l $$ {#eq:imgp-ramp-kernel}
(@exr:imgp-ramp-kernel).

::: algorithm alg:imgp-back-projection (Chiếu ngược có lọc)
Đầu vào: `p[k][l+r]`, hình chiếu ở góc $\varphi_k$ và vị trí $ld$ với $|l| \le r$. `Kernel(l, d)` là $d \, K(ld)$, nên tổng theo `j` xấp xỉ tích phân của tích chập. Các hình chiếu phải bằng $0$ khi $|s| > rd$. Chương trình trả về một hàm xấp xỉ $f$ khi $|x| \le rd$. Ở xa hơn, nó bỏ sót một số đường thẳng qua $x$, và các giá trị của nó là sai.

```go file=examples/C6/imaging/radon.go region=backprojection
q := New(angles, 2*r+1, func(k, l int) float64 { // filter each projection
    s := 0.0
    for j := range p[k] {
        s += Kernel(l-j, d) * p[k][j]
    }
    return s
})
return func(x, y float64) float64 {
    s := 0.0
    for k := range q { // add the value on the line through (x, y) with the angle phi
        phi := math.Pi * float64(k) / float64(angles)
        at := (x*math.Cos(phi)+y*math.Sin(phi))/d + float64(r)
        l := int(math.Floor(at))
        if l >= 0 && l < 2*r {
            s += q[k][l] + (at-float64(l))*(q[k][l+1]-q[k][l])
        }
    }
    return s * math.Pi / float64(angles)
}
```
:::

Với hình tròn của @ex:imgp-discs, $180$ góc và $d = \frac1{64}$, chương trình cho $0.9997$ tại tâm. @fig:imgp-back-projection cho thấy nó trên một bức ảnh gồm bảy hình elip.

::: figure fig:imgp-back-projection {fig=c6-imgp-back-projection width=0.95}
Từ trái sang phải: bức ảnh, các hình chiếu của nó với $\varphi$ từ trên xuống dưới và $s$ từ trái sang phải, và các kết quả từ $8$, $32$ và $180$ góc.
:::

Ít góc thì để lại các vệt. Trên $64 \times 64$ điểm ảnh, căn của sai số bình phương trung bình là $0.393$ với $8$ góc, $0.112$ với $32$ góc và $0.063$ với $180$ góc. Bốn góc của hình vuông nằm ngoài hình tròn $|x| \le 1$ và chiếm $30$ phần trăm của bình phương sai số cuối cùng này.

Thừa số $|\sigma|$ khuếch đại các tần số cao, và do đó khuếch đại nhiễu. Cho các mẫu của các hình chiếu có nhiễu độc lập với độ lệch chuẩn $\sigma_0$. Tại tâm thì không cần nội suy. Vì $\sum_l d^2 K(ld)^2 = \frac{1}{12 d^2}$ khi lấy tổng trên mọi số nguyên $l$, nhiễu trong kết quả ở đó vào khoảng
$$ \frac{\pi}{M} \sqrt{ \frac{M \sigma_0^2}{12 d^2} } = \frac{\pi \sigma_0}{d \sqrt{12 M}} . $$ {#eq:imgp-scan-noise}
Với $\sigma_0 = 0.01$, $M = 180$ và $d = \frac1{64}$, số này là $0.043$. Khoảng cách $d$ giảm một nửa thì nhiễu tăng gấp đôi.

::: check chk:imgp-radon
1. $\int Rf(\varphi, s) \, ds$ là gì, và nó phụ thuộc vào $\varphi$ thế nào?
2. Một quả cầu nhỏ và đặc nằm tại điểm $(1, 1)$. Bóng của nó ở đâu với các góc $0^\circ$, $45^\circ$ và $135^\circ$?
3. Phần nào của @fig:imgp-back-projection sẽ thay đổi nếu bỏ bộ lọc $|\sigma|$?
:::
