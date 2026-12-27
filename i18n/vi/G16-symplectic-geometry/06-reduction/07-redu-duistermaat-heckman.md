---
title: "Dạng trên các không gian rút gọn ở gần nhau"
source: content/G16-symplectic-geometry/06-reduction/07-redu-duistermaat-heckman.md
source_hash: "4510c929"
translator: agent
reviewed_by: ""
---

Mức $c$ của một ánh xạ mômen là một sự lựa chọn. Điều gì xảy ra với không gian rút gọn khi $c$ di chuyển? Với $\mathbb{C}^n$, câu trả lời là @ex:redu-cpn. Đa tạp giữ nguyên, và dạng của nó được nhân với một thừa số tuyến tính theo $c$. Mục này cho thấy dạng thay đổi như thế nào với mọi tác động tự do của đường tròn.

## Một mô hình ở gần một mức

Cho đường tròn $S^1 = \mathbb{R}/\mathbb{Z}$ tác động lên $(M, \omega)$ với ánh xạ mômen $\mu$, và cho nó tác động tự do lên mức compact $Q = \mu^{-1}(c)$. Cho $\pi \colon Q \to B = Q/S^1$ là phép chiếu và $\omega_c$ là dạng rút gọn. Chọn một dạng liên thông $\alpha$ trên $Q$, nên $d\alpha = \pi^*\beta$ như trong @eq:redu-curvature. Ta viết $\xi$ cho trường của tác động.

::: lemma lem:redu-normal-form (Dạng chuẩn ở gần một mức tự do) {lean="none: Mathlib has no symplectic manifolds and no moment maps"}
Cho $Q$ khác rỗng. Có một $\varepsilon > 0$ và một vi phôi đẳng biến $\varphi$ từ $Q \times (-\varepsilon, \varepsilon)$ đến một lân cận mở của $Q$ với $\varphi(x, 0) = x$ và
$$ \mu(\varphi(x, s)) = c + s , \qquad \varphi^*\omega = \pi^*\omega_c - d(s\alpha) . $$ {#eq:redu-normal-form}
Ở đây đường tròn không di chuyển $s$.
:::

::: proof
Cho $\sigma = \pi^*\omega_c - d(s\alpha) = \pi^*\omega_c - ds \wedge \alpha - s\,\pi^*\beta$. Với $s = 0$ nó không suy biến, vì $T_xQ$ là tổng của $\ker\alpha$ và đường thẳng của $\xi$. Vậy nó là symplectic với $\lvert s\rvert$ nhỏ. Ngoài ra $\sigma(\xi, \cdot) = ds$.

Chọn một mêtric bất biến trên $M$. Với $x \in Q$, cho $Y(x) \in T_xM$ là vectơ mà với nó $\omega(Y, \cdot)$ là $-\alpha$ trên $T_xQ$ và là $0$ trên đường pháp tuyến của $Q$. Trường $Y$ bất biến, và $\omega(\xi, Y) = \alpha(\xi) = 1$. Vì $\omega(\xi, \cdot) = d\mu$ bằng $0$ trên $T_xQ$, vectơ $Y$ không tiếp xúc với $Q$. Vậy $\psi(x, s) = \exp_x(sY(x))$ là một vi phôi ở gần $Q \times \{0\}$ (@thm:darb-tubular), và nó đẳng biến. Đạo hàm của nó tại $(x, 0)$ đưa $\partial_s$ đến $Y$, nên $\psi^*\omega = \sigma$ tại các điểm của $Q \times \{0\}$.

Theo @cor:darb-equivariant, có một vi phôi đẳng biến $\varphi_0$ ở gần $Q \times \{0\}$ giữ cố định tập này và thỏa mãn $\varphi_0^*\psi^*\omega = \sigma$. Cho $\varphi = \psi \circ \varphi_0$. Khi đó $\mu \circ \varphi$ và $c + s$ đều là các ánh xạ mômen đối với $\sigma$, và chúng trùng nhau với $s = 0$. Vậy chúng bằng nhau.
:::

Tại mức $c + s$, dạng rút gọn của mô hình là $\omega_c - s\beta$ trên cùng đa tạp $B$. Vậy các dạng rút gọn di chuyển dọc theo một đường thẳng, và $\beta$ là hướng.

## Định lý của Duistermaat và Heckman

Bổ đề nói về $s$ nhỏ. Các lớp của các dạng là tuyến tính theo mức trên mọi khoảng mà trên đó tác động là tự do và $\mu$ là riêng. Một ánh xạ $\mu \colon U \to I$ là *riêng* nếu nghịch ảnh của mỗi tập compact là compact.

::: theorem thm:redu-duistermaat-heckman (Duistermaat-Heckman) {lean="none: Mathlib has no moment maps and no de Rham cohomology"}
Cho $\dim M = 2m + 2$, và cho $I$ là một khoảng mở sao cho $U = \mu^{-1}(I)$ khác rỗng, $\mu \colon U \to I$ là riêng và đường tròn tác động tự do lên $U$. Cho $c \in I$, và cho $M_t = \mu^{-1}(t)/S^1$ với dạng rút gọn $\omega_t$. Có các vi phôi $f_t \colon B = M_c \to M_t$ phụ thuộc trơn vào $t \in I$, với $f_c = \mathrm{id}$ và
$$ [f_t^*\omega_t] = [\omega_c] - (t - c)[\beta] \quad \text{trong } H^2(B) . $$ {#eq:redu-linear-class}
Thể tích $v(t) = \int_{M_t} \omega_t^m/m!$ là một đa thức theo $t$ có bậc không quá $m$.
:::

::: proof
*Các vi phôi.* Đường tròn tác động tự do, nên $d\mu \ne 0$ trên $U$. Với một mêtric bất biến, cho $Y = \nabla\mu/\lvert\nabla\mu\rvert^2$. Đây là một trường bất biến trên $U$ với $d\mu(Y) = 1$. Vậy $\mu$ tăng với tốc độ $1$ dọc theo dòng của nó. Một đường cong của dòng ở lại trong một tập compact $\mu^{-1}([a, b])$ chừng nào $\mu$ còn ở trong $[a, b] \subset I$. Theo @prop:vff-escape, nó tồn tại cho đến khi $\mu$ đạt đến các đầu mút của $I$. Vậy dòng cho một vi phôi đẳng biến $F \colon Q \times I \to U$ với $\mu(F(x, t)) = t$ và $F(x, c) = x$. Nói riêng, mọi mức đều khác rỗng. Cho $f_t$ là ánh xạ giữa các thương mà $F(\cdot, t)$ cảm sinh.

*Các lớp.* Cho $\Omega = F^*\omega$. Khi đó $\Omega(\xi, \cdot) = dt$. Dạng đóng
$$ \Omega + d\bigl( (t - c)\,\alpha \bigr) = \Omega + dt \wedge \alpha + (t - c)\,\pi^*\beta $$ {#eq:redu-corrected-form}
bất biến, và khi đặt $\xi$ vào nó ta được $dt - dt = 0$. Vậy nó là cơ sở, và theo @lem:redu-basic-forms nó là dạng kéo lùi của một dạng đóng $\kappa$ trên $B \times I$. Cho $\kappa_t$ là hạn chế của $\kappa$ lên $B \times \{t\}$. Trên $Q \times \{t\}$, phương trình nói rằng $f_t^*\omega_t = \kappa_t - (t - c)\beta$. Các phép bao hàm $B \to B \times \{t\} \subset B \times I$ đồng luân trơn với nhau. Theo @thm:drc-homotopy-invariance, lớp của $\kappa_t$ không phụ thuộc vào $t$. Với $t = c$ nó là $[\omega_c]$.

*Thể tích.* Các dạng $f_t^*\omega_t^m$ không có không điểm và phụ thuộc liên tục vào $t$, nên tất cả chúng cho cùng một hướng của $B$. Theo @prop:stk-exact-zero, một tích phân trên $B$ chỉ phụ thuộc vào các lớp, nên
$$ v(t) = \frac{1}{m!}\int_B \bigl( \omega_c - (t - c)\beta \bigr)^m . $$ {#eq:redu-volume-polynomial}
:::

Hàm $v$ cũng cho các thể tích trong $M$. Theo @eq:redu-corrected-form, dạng $\Omega^{m+1}/(m+1)!$, sai khác dấu, là $dt \wedge \alpha \wedge (\kappa - (t-c)\beta)^m/m!$. Tích phân của $\alpha$ trên mỗi quỹ đạo là $1$. Vậy
$$ \operatorname{vol}\bigl( \mu^{-1}(J) \bigr) = \int_J v(t)\,dt $$ {#eq:redu-pushforward}
với mỗi khoảng $J \subset I$. Với $m = 0$, số $v$ là số các quỹ đạo trong một mức, và ta trở lại định lý của Archimedes @eq:momt-zone. Đây là nội dung của **định lý Duistermaat-Heckman**: thể tích mà $\mu$ mang đến đường thẳng có một mật độ là một đa thức trên mỗi khoảng $I$ như vậy.

::: example ex:redu-projective-levels (Các mặt cầu lớn dần)
Trên $\mathbb{C}P^2$, cho đường tròn tác động bởi $t \cdot [z_0 : z_1 : z_2] = [z_0 : e^{-2\pi it}z_1 : e^{-2\pi it}z_2]$. Với $\lvert z\rvert = 1$, ánh xạ mômen là $\mu = \pi(\lvert z_1\rvert^2 + \lvert z_2\rvert^2)$, với ảnh $[0, \pi]$. Giá trị $0$ thuộc về điểm bất động $[1 : 0 : 0]$ và giá trị $\pi$ thuộc về một đường thẳng gồm các điểm bất động. Giữa chúng tác động là tự do, và $M_t$ là $\mathbb{C}P^1$ với diện tích $t$ (@exr:redu-scaled-fs). Diện tích tuyến tính theo $t$, và $\int_0^\pi t\,dt = \frac{\pi^2}{2}$ là thể tích của $\mathbb{C}P^2$ (@fig:redu-levels).
:::

::: figure fig:redu-levels {fig=g16-redu-levels width=0.95}
Các mức của tác động của đường tròn lên $\mathbb{C}P^2$. (a) Không gian rút gọn tại mức $t$ là một mặt cầu có diện tích $t$. (b) Mật độ $v(t) = t$. Diện tích được tô là thể tích của $\{\mu \le t\}$.
:::

Chương trình kiểm tra mật độ bằng cách lấy mẫu. Nếu các tọa độ của $z \in \mathbb{C}^3$ là các số chuẩn độc lập, thì các bình phương $\lvert z_j\rvert^2$ độc lập và có phân phối mũ. Điểm $[z]$ được phân bố đều trên $\mathbb{C}P^2$.

```go file=examples/G16/reduction/reduction.go region=levels
// LevelVolumes cuts the image [0, pi] of mu into k equal parts. It returns
// the volume over each part, divided by its length, from n random points.
func LevelVolumes(rng *rand.Rand, n, k int) []float64 {
    v := make([]float64, k)
    weight := math.Pi * float64(k) / (2 * float64(n))
    for range n {
        a, b, c := rng.ExpFloat64(), rng.ExpFloat64(), rng.ExpFloat64()
        mu := (b + c) / (a + b + c) // the moment map, divided by pi
        v[min(k-1, int(mu*float64(k)))] += weight
    }
    return v
}
```

Với $200000$ điểm và $4$ phần, bốn giá trị lệch không quá $0.03$ so với các giá trị $\frac{\pi}{8}, \frac{3\pi}{8}, \frac{5\pi}{8}, \frac{7\pi}{8}$ ở giữa các phần.

## Các tích phân đến từ các điểm bất động

Trên mặt cầu đơn vị $\sigma = d\theta \wedge dh$ trong ký hiệu của @ex:momt-sphere. Vậy với $t \ne 0$
$$ \int_{S^2} e^{th}\,\sigma = 2\pi \int_{-1}^1 e^{th}\,dh = \frac{2\pi}{t}\bigl( e^t - e^{-t} \bigr) . $$ {#eq:redu-sphere-integral}
Vế phải chỉ nhìn thấy hai cực, tức là các điểm bất động của phép quay. Đây là một sự kiện tổng quát, mà ta phát biểu không chứng minh. Cho đường tròn tác động lên một đa tạp đóng $M$ có số chiều $2n$ với ánh xạ mômen $H$ và với các điểm bất động cô lập $p$. Ở gần $p$ có các tọa độ Darboux với $H = H(p) + \pi\sum_j k_j\lvert z_j\rvert^2$ và các số nguyên khác không $k_j = k_j(p)$. Khi đó với $t \ne 0$
$$ \int_M e^{tH}\,\frac{\omega^n}{n!} = \sum_p \frac{e^{tH(p)}}{\prod_j\bigl( -t\,k_j(p) \bigr)} . $$ {#eq:redu-exact-integral}
Đây là công thức được phát biểu của Duistermaat và Heckman [@duistermaatheckman1982]. Với $H = 2\pi h$ trên mặt cầu, số nguyên đó là $-1$ tại cực bắc và là $1$ tại cực nam. Công thức cho $(e^{2\pi t} - e^{-2\pi t})/t$, tức là @eq:redu-sphere-integral với $2\pi t$ thay cho $t$.

::: check chk:redu-duistermaat-heckman
1. Với đường tròn chéo trên $\mathbb{C}^3$, thể tích của không gian rút gọn phụ thuộc vào mức như thế nào?
2. Cho $M_t$ có số chiều $2$, và cho các diện tích của nó tại các mức $1$ và $2$ là $5$ và $3$. Diện tích tại mức $\frac32$ là bao nhiêu nếu đường tròn tác động tự do giữa chúng và $\mu$ là riêng ở đó?
3. Trong @ex:redu-projective-levels, $\int_B \beta$ là gì?
:::
