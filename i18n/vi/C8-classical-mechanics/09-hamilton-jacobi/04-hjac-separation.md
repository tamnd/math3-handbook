---
title: "Tách biến"
source: content/C8-classical-mechanics/09-hamilton-jacobi/04-hjac-separation.md
source_hash: "f2c708c4"
translator: agent
reviewed_by: ""
---

Với một bậc tự do, một tích phân giải phương trình Hamilton-Jacobi. Với nhiều bậc hơn thì không có phương pháp tổng quát. Nhưng với một số hệ, trong các tọa độ được chọn khéo, phương trình tách thành $n$ bài toán một biến [@landau1976, §48].

## Ý tưởng

Ta tìm một nghiệm $S(q, P) = S_1(q^1, P) + \dots + S_n(q^n, P)$. Đây là phương pháp **tách biến cộng tính**. Mỗi $S_j$ phụ thuộc vào một trong các vị trí, nhưng nó có thể phụ thuộc vào mọi tham số $P$. Khi đó $p_j = \partial S/\partial q^j$ là một hàm $w_j(q^j, P)$ của vị trí riêng của nó và của các tham số.

::: proposition prop:hjac-separation (Tách biến)
Cho $I_1, \dots, I_n$ là các khoảng mở và $V \subseteq \mathbb{R}^n$ là mở. Cho $w_j(q^j, P)$ trơn trên $I_j \times V$ và $K$ trơn trên $V$, với
$$ H\bigl( q, w_1(q^1, P), \dots, w_n(q^n, P) \bigr) = K(P) , \qquad \det\Bigl( \frac{\partial w_i}{\partial P_j} \Bigr) \ne 0 $$ {#eq:hjac-separated}
với mọi $q \in I_1 \times \dots \times I_n$ và $P \in V$. Chọn $c_j \in I_j$. Khi đó
$$ S(q, P) = \sum_{j = 1}^n\int_{c_j}^{q^j}w_j(s, P)\,ds $$ {#eq:hjac-quadratures}
là một tích phân đầy đủ của phương trình dừng. Các hàm $w_j$ như vậy tồn tại, một cách địa phương, trong hai trường hợp.

1. $H$ là một chuỗi lồng nhau: $H = H_1$ với $H_j = H_j(q^j, p_j, H_{j + 1})$ khi $j < n$ và $H_n = H_n(q^n, p_n)$, và mọi đạo hàm riêng $\partial H_j/\partial p_j$ đều khác $0$ tại điểm đang xét. Các tham số là các giá trị $P_j$ của $H_j$, và $K = P_1$.
2. $n = 2$ và $H = (A_1 + A_2)/(B_1 + B_2)$ với các hàm $A_j(q^j, p_j)$ và $B_j(q^j)$, trong đó $B_1 + B_2 \ne 0$ và $\partial A_j/\partial p_j \ne 0$ tại điểm đang xét. Các tham số là $E$ và một hằng số $\beta$, còn $w_1$, $w_2$ là nghiệm của
$$ A_1(q^1, w_1) - E\,B_1(q^1) = \beta , \qquad A_2(q^2, w_2) - E\,B_2(q^2) = -\beta . $$ {#eq:hjac-quotient}
:::

::: proof
Theo định lý cơ bản của giải tích $\partial S/\partial q^j = w_j$, và $S$ là trơn. Vậy @eq:hjac-separated cho @eq:hjac-kp, và ma trận các đạo hàm hỗn hợp của $S$ là $(\partial w_i/\partial P_j)$.

*Trường hợp 1.* Theo @thm:implicit-function phương trình $H_n(q^n, w_n) = P_n$ có một nghiệm trơn $w_n(q^n, P_n)$. Theo cách đó $H_j(q^j, w_j, P_{j + 1}) = P_j$ cho $w_j(q^j, P_j, P_{j + 1})$. Với $p_i = w_i$ cho mọi $i$ ta được $H_j = P_j$ với mọi $j$, và $H = P_1$. Ma trận $(\partial w_i/\partial P_j)$ là tam giác, với các phần tử trên đường chéo $1/(\partial H_j/\partial p_j) \ne 0$.

*Trường hợp 2.* Các hàm $w_j$ tồn tại theo cùng định lý đó. Tổng của các phương trình @eq:hjac-quotient là $A_1 + A_2 = E(B_1 + B_2)$, nên $H = E$. Với $a_j = \partial A_j/\partial p_j$ các hàng của ma trận là $(B_1/a_1, 1/a_1)$ và $(B_2/a_2, -1/a_2)$. Định thức của nó là $-(B_1 + B_2)/(a_1a_2) \ne 0$.
:::

::: lean prop:hjac-separation
:::

Một tọa độ $q^j$ không xuất hiện trong $H$ tách ra ngay: $w_j = P_j$ là hằng số. Mệnh đề này cho các điều kiện đủ, không phải một phép thử. Hạt tự do trong $\mathbb{R}^n$ và một tổng các dao động tử tách biến được trong tọa độ Descartes.

## Trường xuyên tâm

::: example ex:hjac-central (Một trường xuyên tâm trong tọa độ cực)
Trong mặt phẳng của chuyển động, một khối lượng $m$ trong thế năng $U(r)$ có
$$ H = \frac1{2m}\Bigl( p_r^2 + \frac{p_\theta^2}{r^2} \Bigr) + U(r) , \qquad p_r = mr' , \quad p_\theta = mr^2\theta' . $$
Đây là một chuỗi lồng nhau với $H_2 = p_\theta$. Vậy $w_\theta = M$ là mômen động lượng, và
$$ w_r = \pm\sqrt{2m(E - U(r)) - \frac{M^2}{r^2}} , \qquad S = M\theta + \int w_r\,dr . $$ {#eq:hjac-central}
Dưới dấu căn là $2m(E - U_{\mathrm{eff}}(r))$ với thế năng hiệu dụng (@def:nwtn-effective-potential). Khi $r$ tăng, $w_r > 0$, và @eq:hjac-jacobi-stationary với $P = (E, M)$ và $K = E$ cho
$$ \int\frac{m\,dr}{w_r} = t + \text{const} , \qquad \theta - \int\frac{M\,dr}{r^2w_r} = \text{const} . $$ {#eq:hjac-central-motion}
:::

@fig:hjac-separation cho thấy hai động lượng của quỹ đạo xuyên suốt trong @ex:nwtn-running-elements, với $m = 1$, $U = -1/r$, $E = -0.28$ và $M = 1.2$.

::: figure fig:hjac-separation {fig=c8-hjac-separation width=0.95}
Các động lượng đã tách của quỹ đạo xuyên suốt. (a) Đường cong $p_r^2 = 2(E + 1/r) - M^2/r^2$ giữa các điểm quay lại $r = 1$ và $r = 18/7$. (b) Động lượng $p_\theta = 1.2$ không phụ thuộc $\theta$.
:::

## Các điểm quay lại

Ta muốn bắt đầu tích phân của $w_r$ tại một điểm quay lại. Điểm này phụ thuộc vào các tham số, và ở đó $w_r = 0$. Bổ đề sau nói rằng điều này không gây trở ngại.

::: lemma lem:hjac-turning (Bắt đầu tại một điểm quay lại)
Cho $g(r, P)$ là trơn và cho $\rho(P)$ là trơn với $g(\rho(P), P) = 0$ và $\partial g/\partial r > 0$ tại $r = \rho(P)$. Cho $g > 0$ với $\rho(P) < r < R$. Khi đó $F(r, P) = \int_{\rho(P)}^r\sqrt{g(s, P)}\,ds$ là trơn với $\rho(P) < r < R$, và
$$ \frac{\partial F}{\partial P_j} = \int_{\rho(P)}^r\frac{\partial g/\partial P_j}{2\sqrt g}\,ds . $$ {#eq:hjac-turning}
:::

::: lean lem:hjac-turning
:::

Bạn chứng minh điều này trong @exr:hjac-turning. Tại một điểm quay lại trên, điều tương tự đúng, với các dấu được đổi. Gần $r = \rho$ hàm $F$ có dáng điệu như $(r - \rho)^{3/2}$. Chuyển động quay lại ở đó và đi tiếp với $-w_r$.

## Chuyển động bằng phép cầu phương

Một máy tính có thể tính các tích phân @eq:hjac-central-motion với $U$ bất kỳ. Tại hai đầu $1/w_r$ là vô hạn. Phép thế
$$ r = \frac{r_{\min} + r_{\max}}2 - \frac{r_{\max} - r_{\min}}2\cos s , \qquad 0 \le s \le \pi , $$ {#eq:hjac-substitution}
loại bỏ điều này, vì $dr/ds$ cũng triệt tiêu tại hai đầu, với cùng tốc độ như $w_r$.

::: algorithm alg:hjac-quadrature (Thời gian và góc dọc theo một quỹ đạo xuyên tâm)
1. đầu vào: $m > 0$, $U$, $E$, $M > 0$, các điểm quay lại $r_{\min} < r_{\max}$ với $U_{\mathrm{eff}} = E$ và $U_{\mathrm{eff}}' \ne 0$ tại cả hai điểm và $U_{\mathrm{eff}} < E$ ở giữa chúng, một điểm cuối $0 < s_1 \le \pi$, và một số bước $N$
2. đặt $t = 0$ và $\theta = 0$
3. chia $[0, s_1]$ thành $N$ phần bằng nhau, và lấy ba điểm Gauss $s$ của mỗi phần với các trọng số $w$ của chúng
4. với mỗi điểm này: tính $r$ theo @eq:hjac-substitution, $\dfrac{dr}{ds} = \dfrac{r_{\max} - r_{\min}}2\sin s$ và $w_r = \sqrt{2m(E - U(r)) - M^2/r^2}$
5. cộng $w\,\dfrac{m}{w_r}\dfrac{dr}{ds}$ vào $t$, và cộng $w\,\dfrac{M}{r^2w_r}\dfrac{dr}{ds}$ vào $\theta$
6. trả về $t$ và $\theta$, thời gian và góc từ $r_{\min}$ đến $r(s_1)$
:::

```go file=examples/C8/hamjac/hamjac.go region=quadrature

// Quadrature returns the time and the angle along a central orbit from the
// turning point rmin to the point r(s1), for the mass m, the potential energy
// u, the energy e and the angular momentum mm. It uses n equal steps with
// three Gauss points each.
func Quadrature(m float64, u func(float64) float64, e, mm, rmin, rmax, s1 float64, n int) (t, theta float64) {
    node := [3]float64{-math.Sqrt(0.6), 0, math.Sqrt(0.6)}
    weight := [3]float64{5.0 / 9, 8.0 / 9, 5.0 / 9}
    mid, half := (rmin+rmax)/2, (rmax-rmin)/2
    step := s1 / float64(n)
    for k := 0; k < n; k++ {
        for i, x := range node {
            s := step * (float64(k) + (1+x)/2)
            w := step / 2 * weight[i]
            r := mid - half*math.Cos(s)
            dr := half * math.Sin(s)
            wr := math.Sqrt(2*m*(e-u(r)) - mm*mm/(r*r))
            t += w * m / wr * dr
            theta += w * mm / (r * r * wr) * dr
        }
    }
    return t, theta
}

```

Không điểm Gauss nào là đầu mút của phần chứa nó. Vậy $w_r > 0$ tại mọi điểm mà ta dùng. Một quỹ đạo tròn có $r_{\min} = r_{\max}$ và không được chấp nhận. Với $s_1 = \pi$ các kết quả là một nửa chu kỳ của khoảng cách đến tâm và một nửa góc trong một chu kỳ như vậy.

::: example ex:hjac-quadrature (Hai quỹ đạo)
Với quỹ đạo xuyên suốt, $s_1 = \pi$ và $N = 20$ cho $2t = 14.993321$, chu kỳ của @ex:nwtn-running-elements, và $2\theta = 2\pi$ với sai khác đến $10^{-12}$. Với quỹ đạo của @fig:nwtn-rosette có $U = -1/r - 0.05/r^2$, $E = -0.33$ và $M = 1.2$, các điểm quay lại là $1$ và $67/33$. Các kết quả là $2t = 11.718283$ và $2\theta = 6.513414$. Góc lớn hơn $2\pi$ một lượng $0.230229$, và đó là góc quay của điểm gần nhất trong mỗi chu kỳ của khoảng cách đến tâm.
:::

::: check chk:hjac-separation
1. Viết các tham số và các hàm $w_j$ cho hai dao động tử, $H = \frac12(p_1^2 + p_2^2) + \frac12(\nu_1^2(q^1)^2 + \nu_2^2(q^2)^2)$.
2. Một điểm trong mặt phẳng có $H = \frac12(p_x^2 + p_y^2) + by$. Tách biến và tìm một tích phân đầy đủ.
3. Trong trường hợp 1 của @prop:hjac-separation, tại sao $\partial H_j/\partial p_j$ phải khác $0$? Điều gì xảy ra với trường xuyên tâm tại một điểm quay lại?
:::
