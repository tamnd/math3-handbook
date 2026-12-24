---
title: "Trở lại bài toán Kepler"
source: content/C8-classical-mechanics/09-hamilton-jacobi/05-hjac-kepler.md
source_hash: "b580c4a0"
translator: agent
reviewed_by: ""
---

Chương 1 đã giải bài toán Kepler bằng vectơ Runge-Lenz (@thm:nwtn-runge-lenz). Bây giờ ta giải nó trong không gian bằng cách tách biến, và ta được các tọa độ chính tắc mà trong đó năm trong sáu biến không đổi [@goldsteinpoolesafko2002, Chapter 10].

## Tọa độ cầu

Cho $U = -k/r$ với $k > 0$, và dùng tọa độ cầu $(r, \vartheta, \varphi)$, với góc $\vartheta$ tính từ trục $x_3$. Hàm Hamilton là một chuỗi lồng nhau (@prop:hjac-separation):
$$ H = \frac1{2m}\Bigl( p_r^2 + \frac{H_2}{r^2} \Bigr) - \frac kr , \qquad H_2 = p_\vartheta^2 + \frac{H_3^2}{\sin^2\vartheta} , \qquad H_3 = p_\varphi . $$ {#eq:hjac-spherical}
Ở đây $H_3$ là thành phần $M_3$ của mômen động lượng $\mathbf{M}$, và $H_2 = \lvert\mathbf{M}\rvert^2$. Khẳng định thứ hai đúng vì $\lvert\mathbf{p}\rvert^2 = p_r^2 + \lvert\mathbf{M}\rvert^2/r^2$ theo @prop:cross-orthogonal. Ta lấy $E$, $M = \lvert\mathbf{M}\rvert$ và $M_3$ làm các tham số. Giả sử
$$ \lvert M_3 \rvert < M , \qquad -\frac{mk^2}{2M^2} < E < 0 . $$ {#eq:hjac-kepler-domain}
Vậy quỹ đạo là một elip với $0 < e < 1$, và mặt phẳng của nó không phải là mặt phẳng $x_3 = 0$. Điểm mà chuyển động đi lên qua mặt phẳng $x_3 = 0$ là điểm nút lên. Cho $\iota$ là góc nghiêng, với $\cos\iota = M_3/M$ và $0 < \iota < \pi$.

Tại điểm nút lên $\vartheta$ giảm, nên $p_\vartheta < 0$ ở đó. Cho $r_{\min}$ là điểm quay lại dưới, và cho
$$ S = M_3\varphi + \int_\vartheta^{\pi/2}\sqrt{M^2 - \frac{M_3^2}{\sin^2s}}\,ds + \int_{r_{\min}}^r\sqrt{2mE + \frac{2mk}s - \frac{M^2}{s^2}}\,ds . $$ {#eq:hjac-kepler-s}

::: proposition prop:hjac-kepler (Tích phân đầy đủ của bài toán Kepler) {lean="none: các tích phân từ các điểm quay đã có trong Lean, nhưng các góc của quỹ đạo trong không gian chưa được tính ở đó"}
Trên tập mà @eq:hjac-kepler-domain đúng, $p_r > 0$ và $p_\vartheta < 0$, hàm $S$ là một tích phân đầy đủ với các tham số $(E, M, M_3)$. Cho $u$ là dị thường tâm sai, và cho $f$ là góc tại tâm từ điểm gần nhất đến vật. Cho $\psi$ là góc từ điểm nút lên đến vật, và $h$ là góc từ trục $x_1$ đến điểm nút. Khi đó
$$ \frac{\partial S}{\partial E} = \frac T{2\pi}(u - e\sin u) , \qquad \frac{\partial S}{\partial M} = \psi - f , \qquad \frac{\partial S}{\partial M_3} = h . $$ {#eq:hjac-kepler-derivatives}
:::

::: proof
Theo @prop:hjac-separation $S$ là một tích phân đầy đủ, và theo @lem:hjac-turning ta có thể lấy đạo hàm dưới các dấu tích phân.

*Bán kính.* Viết $r = a(1 - e\cos u)$ với $0 < u < \pi$. Căn cuối cùng trong @eq:hjac-kepler-s là $w_r = \sqrt{mk/a}\;ae\sin u/r$, vì bình phương của nó có các không điểm $a(1 \pm e)$. Với tích phân thứ hai, đặt $v = 1/r$ và dùng $2mE + 2mkv - M^2v^2 = \frac{m^2k^2}{M^2}\bigl( e^2 - (\frac{M^2v}{mk} - 1)^2 \bigr)$. Các tích phân từ $r_{\min}$ đến $r$ là
$$ \int\frac{m\,dr}{w_r} = \sqrt{\frac{ma^3}k}\,(u - e\sin u) , \qquad \int\frac{M\,dr}{r^2w_r} = \arccos\Bigl( \frac1e\Bigl( \frac{M^2}{mkr} - 1 \Bigr) \Bigr) . $$ {#eq:hjac-true-anomaly}
Căn này là $T/(2\pi)$ theo @prop:nwtn-third-law, và tích phân thứ hai là $f$ theo phương trình của đường cônic (@thm:nwtn-kepler-orbit).

*Các góc.* Theo @exr:hjac-central tích phân theo $\vartheta$ có đạo hàm $\psi$ theo $M$ và $-(\varphi - h)$ theo $M_3$. Vậy $\partial S/\partial M = \psi - f$ và $\partial S/\partial M_3 = h$.
:::

Bây giờ @thm:hjac-jacobi cho mọi điều về chuyển động. Hàm thứ hai và hàm thứ ba không đổi: hướng đến điểm gần nhất và điểm nút không di chuyển. Hàm thứ nhất là $t + \text{const}$, tức là phương trình Kepler @prop:nwtn-kepler-equation. @fig:hjac-kepler so sánh điều này với một nghiệm số của phương trình Newton.

::: figure fig:hjac-kepler {fig=c8-hjac-kepler width=0.75}
Quỹ đạo xuyên suốt. Đường cong là một nghiệm Runge-Kutta của phương trình Newton. Các chấm đến từ các tích phân @eq:hjac-central-motion, với các bước đều của $s$ trong @eq:hjac-substitution. Cả hai có $e = 0.44$. Với $U = -1/r$ biến $s$ là dị thường tâm sai $u$.
:::

## Các biến Delaunay

Đạo hàm theo $E$ tăng $T$ trong mỗi chu kỳ. Một tham số tốt hơn $E$ biến nó thành một góc, tăng $2\pi$.

::: definition def:hjac-delaunay (Các biến Delaunay) {lean="none: định nghĩa cần các góc của quỹ đạo trong không gian từ tích phân đầy đủ của bài toán Kepler, mà tích phân này chưa có trong Lean"}
Cho $\mathcal{D}$ là tập các trạng thái $(\mathbf{x}, \mathbf{p})$ của bài toán Kepler với $0 < e < 1$ và $\lvert M_3 \rvert < M$. Với một trạng thái trong $\mathcal{D}$, **các biến Delaunay** là ba động lượng
$$ \Lambda = \sqrt{mka} , \qquad M = \lvert\mathbf{M}\rvert , \qquad M_3 , $$ {#eq:hjac-delaunay}
và ba góc theo môđun $2\pi$. Dị thường trung bình là $\ell = 2\pi(t - t_0)/T$, trong đó $t_0$ là một thời điểm ở điểm gần nhất. Góc $g$ đi trong mặt phẳng của quỹ đạo từ điểm nút lên đến điểm gần nhất, và $h$ đi từ trục $x_1$ đến điểm nút lên.
:::

Trong thiên văn học các động lượng được viết là $L$, $G$ và $H$. Ở đây $L$ là Lagrangian và $H$ là hàm Hamilton, nên ta dùng các chữ khác.

::: proposition prop:hjac-delaunay (Ánh xạ Delaunay là chính tắc) {lean="none: mệnh đề cần tích phân đầy đủ của bài toán Kepler, mà tích phân này chưa có trong Lean"}
Ánh xạ $(\mathbf{x}, \mathbf{p}) \mapsto (\ell, g, h, \Lambda, M, M_3)$ là một vi phôi chính tắc từ $\mathcal{D}$ lên $(\mathbb{R}/2\pi\mathbb{Z})^3 \times \{0 < M < \Lambda, \lvert M_3 \rvert < M\}$, với dạng $d\ell \wedge d\Lambda + dg \wedge dM + dh \wedge dM_3$. Trong các biến này
$$ H = -\frac{mk^2}{2\Lambda^2} , \qquad \ell' = \frac{mk^2}{\Lambda^3} = \frac{2\pi}T , $$ {#eq:hjac-delaunay-h}
và năm biến còn lại không đổi.
:::

::: proof
Từ $E = -k/(2a)$ ta được $H$. Đạo hàm $mk^2/\Lambda^3 = \sqrt{k/(ma^3)}$ của nó là $2\pi/T$.

*Nơi $p_r > 0$ và $p_\vartheta < 0$.* Thay $E = -mk^2/(2\Lambda^2)$ vào $S$. Kết quả là một hàm sinh với các động lượng mới $\Lambda$, $M$, $M_3$. Theo @eq:hjac-kepler-derivatives và quy tắc dây chuyền, các đạo hàm của nó theo chúng là $u - e\sin u = \ell$, $\psi - f = g$ và $h$. Vậy ánh xạ này, gọi là $\Delta$, là chính tắc ở đó theo @prop:hjac-generating.

*Mọi nơi.* Ánh xạ $\Delta$ là trơn trên $\mathcal{D}$. Thật vậy $e\cos u = 1 - r/a$, $e\sin u = \mathbf{x} \cdot \mathbf{p}/\Lambda$ và $e > 0$ làm cho $u$ và $\ell$ trơn. Các góc $g$ và $h$ là góc giữa các vectơ trơn và khác $0$. Cho $\sigma$ là hiệu của dạng được kéo lùi và $\omega$. Dòng của $H$ giữ nguyên $\omega$. Ánh xạ $\Delta$ mang dòng này tới $\ell \mapsto \ell + 2\pi s/T(\Lambda)$, dòng của @eq:hjac-delaunay-h, và dòng đó giữ nguyên dạng mới. Vậy dòng của $H$ giữ nguyên $\sigma$. Nếu $g \ne \pi/2$, thì ở đâu đó trên quỹ đạo $0 < f < \pi$ và $\cos(f + g) > 0$, tức là $p_r > 0$ và $p_\vartheta < 0$. Ở đó $\sigma = 0$, và do đó $\sigma = 0$ dọc theo toàn bộ quỹ đạo. Một phép quay nhỏ của trạng thái quanh $\mathbf{M}$ làm thay đổi $g$, nên các trạng thái với $g = \pi/2$ không có điểm trong. Và $\sigma$ liên tục. Vậy $\sigma = 0$ trên $\mathcal{D}$.

Một ánh xạ chính tắc là một vi phôi địa phương. Sáu giá trị này xác định elip, vị trí của nó trong không gian và vị trí của vật trên nó, và mọi giá trị trong tập đã cho đều xuất hiện. Vậy $\Delta$ là một song ánh, và do đó là một vi phôi.
:::

::: pitfall pit:hjac-delaunay (Nơi các biến này không dùng được)
Với một quỹ đạo tròn không có điểm gần nhất, và $\ell$ và $g$ không xác định. Nếu quỹ đạo nằm trong mặt phẳng $x_3 = 0$, thì không có điểm nút, và $g$ và $h$ không xác định. Với chuyển động trong mặt phẳng này có $\mathbf{M} = M\mathbf{e}_3$, $0 < M < \Lambda$, hãy dùng các cặp $(\ell, \Lambda)$ và $(\varpi, M)$, trong đó $\varpi$ là góc từ trục $x_1$ đến điểm gần nhất. Chứng minh trên dùng được cho chúng với $S = M\theta + \int w_r\,dr$.
:::

::: algorithm alg:hjac-delaunay (Các biến Delaunay từ một vị trí và một động lượng)
1. đầu vào: $m > 0$, $k > 0$, một trạng thái $(\mathbf{x}, \mathbf{p})$ với $\mathbf{x} \ne \mathbf{0}$
2. tính $E = \lvert\mathbf{p}\rvert^2/(2m) - k/\lvert\mathbf{x}\rvert$, $\mathbf{M} = \mathbf{x} \times \mathbf{p}$ và $\mathbf{A} = \frac1m\mathbf{p} \times \mathbf{M} - k\,\mathbf{x}/\lvert\mathbf{x}\rvert$
3. dừng nếu $E \ge 0$, $\mathbf{M} = \mathbf{0}$, $\mathbf{A} = \mathbf{0}$ hoặc $M_1 = M_2 = 0$: trạng thái không thuộc $\mathcal{D}$
4. đặt $a = -k/(2E)$, $\Lambda = \sqrt{mka}$ và $M = \lvert\mathbf{M}\rvert$
5. cho $u$ là góc của vectơ $(1 - \lvert\mathbf{x}\rvert/a, \; \mathbf{x} \cdot \mathbf{p}/\Lambda)$ và $e$ là độ dài của nó, và đặt $\ell = u - e\sin u$
6. với $\mathbf{n} = (-M_2, M_1, 0)$, cho $h$ là góc của $(-M_2, M_1)$, và cho $g$ là góc của $\bigl( \mathbf{n} \cdot \mathbf{A}, \; (\mathbf{M} \times \mathbf{n}) \cdot \mathbf{A}/M \bigr)$
7. trả về $(\ell, g, h, \Lambda, M, M_3)$ với các góc trong $[0, 2\pi)$
:::

```go file=examples/C8/hamjac/hamjac.go region=delaunay

// Variables returns the Delaunay variables of the state (x, p) of a mass m in
// the potential energy -k/r. It fails if the orbit is not an ellipse with
// 0 < e < 1, or if its plane is the plane x3 = 0.
func Variables(m, k float64, x, p kepler.Vec) (Delaunay, error) {
    r := x.Norm()
    e := p.Dot(p)/(2*m) - k/r
    am := x.Cross(p)
    a := p.Cross(am).Scale(1 / m).Add(x.Scale(-k / r))
    if e >= 0 || am.Norm() == 0 || a.Norm() == 0 || (am[0] == 0 && am[1] == 0) {
        return Delaunay{}, ErrState
    }
    axis := -k / (2 * e)
    lambda := math.Sqrt(m * k * axis)
    ec, es := 1-r/axis, x.Dot(p)/lambda // e cos u and e sin u
    node := kepler.Vec{-am[1], am[0], 0}
    return Delaunay{
        L:      angle(math.Atan2(es, ec) - es),
        G:      angle(math.Atan2(am.Cross(node).Dot(a)/am.Norm(), node.Dot(a))),
        H:      angle(math.Atan2(am[0], -am[1])),
        Lambda: lambda, M: am.Norm(), M3: am[2],
    }, nil
}

// angle moves an angle to the interval [0, 2 pi).
func angle(x float64) float64 {
    x = math.Mod(x, 2*math.Pi)
    if x < 0 {
        x += 2 * math.Pi
    }
    if x >= 2*math.Pi {
        x = 0
    }
    return x
}

```

Gần các trường hợp bị loại trừ, các vectơ trong bước 5 và bước 6 ngắn, và các góc có sai số lớn.

::: example ex:hjac-running-delaunay (Quỹ đạo xuyên suốt)
Cho $m = k = 1$ và $a = 25/14$. Khi đó $\Lambda = \sqrt{25/14} = 1.336306$, $H = -1/(2\Lambda^2) = -0.28$ và $\ell' = \Lambda^{-3} = 0.419066$, bằng $2\pi/14.993321$. Quỹ đạo nằm trong mặt phẳng $x_3 = 0$, nên theo @pit:hjac-delaunay các biến của nó là $\ell$, $\varpi = 0$, $\Lambda$ và $M = 1.2$. Hãy nghiêng nó $30$ độ quanh trục $x_1$: $\mathbf{p}(0) = (0, 1.2\cos\frac\pi6, 0.6)$. Bây giờ cả sáu biến đều tồn tại. Lúc đầu $\ell = g = h = 0$, và $M_3 = 1.2\cos\frac\pi6 = 1.039230$.
:::

@fig:hjac-delaunay so sánh hai góc dọc theo quỹ đạo này.

::: figure fig:hjac-delaunay {fig=c8-hjac-delaunay width=0.8}
Hai chu kỳ của quỹ đạo xuyên suốt dọc theo một nghiệm Runge-Kutta. Dị thường trung bình $\ell$ (màu nhấn), từ bước 5 của @alg:hjac-delaunay, tăng dọc theo một đường thẳng có hệ số góc $0.419066$. Góc $f$ tại tâm (nét đứt) tăng nhanh gần điểm gần nhất và chậm khi ở xa điểm đó. Cả hai tăng $2\pi$ trong mỗi chu kỳ.
:::

Các biến này có ích nhất khi $H$ hơi khác với bài toán Kepler, chẳng hạn với mặt trăng. Khi đó tất cả chúng, trừ $\ell$, thay đổi chậm. @def:kam-averaging-principle mô tả những thay đổi chậm như vậy, và @prop:kam-homological cho biết có thể khử những số hạng nào của một nhiễu nhỏ đến bậc nhất.

::: check chk:hjac-kepler
1. Tìm $\Lambda$ và $\ell'$ với $m = k = 1$ và một quỹ đạo tròn bán kính $r_0$. Những biến Delaunay nào tồn tại với một quỹ đạo tròn?
2. Biểu diễn $e$ theo $\Lambda$ và $M$.
3. Các quỹ đạo với $M_3 = 0$ và $M > 0$ có hình dạng gì? Những quỹ đạo nào trong số đó thuộc $\mathcal{D}$?
:::
