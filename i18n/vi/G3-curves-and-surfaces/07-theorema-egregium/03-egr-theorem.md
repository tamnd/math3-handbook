---
title: Theorema Egregium
source: content/G3-curves-and-surfaces/07-theorema-egregium/03-egr-theorem.md
source_hash: "d6c82e37"
translator: agent
reviewed_by: ""
---

Phương trình Gauss của @sec:egr-compatibility cho độ cong Gauss qua các ký hiệu Christoffel, và các ký hiệu này đến từ dạng cơ bản thứ nhất. Mục này phát biểu kết quả, chứng minh nó lần thứ hai bằng một công thức mà Brioschi đã công bố, và đặc biệt hóa công thức cho tọa độ trực giao và cho tọa độ đẳng nhiệt.

## Định lý

::: theorem thm:egr-theorema-egregium (Theorema Egregium)
Độ cong Gauss của một mặt chính quy chỉ phụ thuộc vào dạng cơ bản thứ nhất của nó. Trong một bản đồ, $K$ là một hàm của $E$, $F$, $G$ và của các đạo hàm cấp một và cấp hai của chúng. Nếu $\boldsymbol{\varphi} \colon V \to \bar S$ là một phép đẳng cự địa phương của một tập mở $V \subseteq S$, thì
$$ \bar K(\boldsymbol{\varphi}(\mathbf{p})) = K(\mathbf{p}) \quad\text{với mọi } \mathbf{p} \in V . $$ {#eq:egr-keeps-k}
:::

::: proof
Theo @eq:egr-gauss, $K = -\frac1E\big( (\Gamma^2_{12})_u - (\Gamma^2_{11})_v + \Gamma^1_{12}\Gamma^2_{11} + \Gamma^2_{12}\Gamma^2_{12} - \Gamma^1_{11}\Gamma^2_{12} - \Gamma^2_{11}\Gamma^2_{22} \big)$. Theo @prop:egr-christoffel-formulas, các ký hiệu là hàm của $E$, $F$, $G$ và các đạo hàm cấp một của chúng, nên $K$ là một hàm của $E$, $F$, $G$ và các đạo hàm của chúng tới cấp hai. Bây giờ cho $\mathbf{p} \in V$. Như ta đã thấy sau @def:ffm-local-isometry, $\boldsymbol{\varphi}$ là một vi phôi từ một lân cận mở $V_0 \subseteq V$ của $\mathbf{p}$ lên một tập mở của $\bar S$. Lấy một bản đồ $\mathbf{x} \colon U \to V_0$ tại $\mathbf{p}$. Khi đó $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$ là một bản đồ của $\bar S$, và theo @thm:ffm-isometry-criterion nó có cùng $E$, $F$, $G$ với $\mathbf{x}$. Vậy công thức cho cùng một giá trị tại $\mathbf{x}^{-1}(\mathbf{p})$ với cả hai bản đồ, và $\bar K(\boldsymbol{\varphi}(\mathbf{p})) = K(\mathbf{p})$.
:::

Đây là **Theorema Egregium**. Vậy $K$ là một tính chất của mặt theo cách những cư dân của nó nhìn thấy. Họ có thể đo độ dài của các đường cong trên mặt, và từ đó đo $E$, $F$, $G$ trong một bản đồ bất kỳ, rồi đến $K$. Các độ cong chính không phải là những tính chất như thế: mặt phẳng và mặt trụ đẳng cự địa phương (@sec:ffm-isometries), nhưng mặt phẳng có $k_1 = k_2 = 0$ còn mặt trụ có $k_2 = -1/r$. Chỉ tích của chúng là cố định. @fig:egr-helicoid-catenoid cho thấy họ mặt của @prop:ffm-helicoid-catenoid. Mọi mặt của họ đều đẳng cự địa phương với nhau, và $K$ có cùng giá trị tại các điểm tương ứng.

::: figure fig:egr-helicoid-catenoid {fig=g3-egr-helicoid-catenoid width=1.0}
Các mặt $\mathbf{x}_t$ của @eq:ffm-family với $t = 0$ (mặt dây xích), $t = \pi/4$ và $t = \pi/2$ (mặt đinh ốc), trên $0 \le u \le 2\pi$ và $-1.2 \le v \le 1.2$. Màu cho thấy $K = -1/\cosh^4 v$, như nhau trên cả ba. Các độ cong chính $\pm 1/\cosh^2 v$ cũng như nhau, nhưng các phương của chúng quay khi $t$ tăng.
:::

## Công thức Brioschi

Chứng minh qua phương trình Gauss cần các ký hiệu Christoffel. Brioschi viết $K$ bằng $E$, $F$, $G$ trong một công thức duy nhất, và chứng minh công thức của ông là một chứng minh thứ hai của định lý.

::: theorem thm:egr-brioschi (Công thức Brioschi)
Trong một bản đồ với $D = EG - F^2$,
$$ K = \frac{1}{D^2} \left( \begin{vmatrix} -\frac12 E_{vv} + F_{uv} - \frac12 G_{uu} & \frac12 E_u & F_u - \frac12 E_v \\ F_v - \frac12 G_u & E & F \\ \frac12 G_v & F & G \end{vmatrix} - \begin{vmatrix} 0 & \frac12 E_v & \frac12 G_u \\ \frac12 E_v & E & F \\ \frac12 G_u & F & G \end{vmatrix} \right) . $$ {#eq:egr-brioschi}
:::

::: proof
Viết $[\mathbf{a}, \mathbf{b}, \mathbf{c}]$ cho định thức với các hàng $\mathbf{a}$, $\mathbf{b}$, $\mathbf{c}$, tức là $\langle \mathbf{a}, \mathbf{b} \times \mathbf{c} \rangle$. Pháp tuyến bản đồ là $\mathbf{N} = \mathbf{x}_u \times \mathbf{x}_v / \sqrt{D}$, vì $\lvert \mathbf{x}_u \times \mathbf{x}_v \rvert^2 = EG - F^2$. Vậy @eq:gmap-efg cho $e = [\mathbf{x}_{uu}, \mathbf{x}_u, \mathbf{x}_v]/\sqrt{D}$, và tương tự cho $f$ và $g$. Theo @eq:gcv-formulas,
$$ K = \frac{eg - f^2}{D} = \frac{[\mathbf{x}_{uu}, \mathbf{x}_u, \mathbf{x}_v]\,[\mathbf{x}_{vv}, \mathbf{x}_u, \mathbf{x}_v] - [\mathbf{x}_{uv}, \mathbf{x}_u, \mathbf{x}_v]^2}{D^2} . $$
Với hai ma trận $P$ và $Q$, $\det P \det Q = \det(PQ^{\mathsf T})$, và $PQ^{\mathsf T}$ là ma trận các tích vô hướng của các hàng của $P$ với các hàng của $Q$. Cùng với @eq:egr-second-products và bốn tích đứng trước nó, điều này cho
$$ \begin{gathered} [\mathbf{x}_{uu}, \mathbf{x}_u, \mathbf{x}_v]\,[\mathbf{x}_{vv}, \mathbf{x}_u, \mathbf{x}_v] = \begin{vmatrix} \langle \mathbf{x}_{uu}, \mathbf{x}_{vv} \rangle & \frac12 E_u & F_u - \frac12 E_v \\ F_v - \frac12 G_u & E & F \\ \frac12 G_v & F & G \end{vmatrix} , \\[6pt] [\mathbf{x}_{uv}, \mathbf{x}_u, \mathbf{x}_v]^2 = \begin{vmatrix} \lvert \mathbf{x}_{uv} \rvert^2 & \frac12 E_v & \frac12 G_u \\ \frac12 E_v & E & F \\ \frac12 G_u & F & G \end{vmatrix} . \end{gathered} $$
Hai định thức tuyến tính theo phần tử ở góc trên bên trái, và trong cả hai, phần bù đại số của phần tử này là $EG - F^2$. Vậy hiệu của chúng không đổi khi ta trừ $\lvert \mathbf{x}_{uv} \rvert^2$ khỏi cả hai phần tử góc trên bên trái. Phần tử thứ nhất trở thành $\langle \mathbf{x}_{uu}, \mathbf{x}_{vv} \rangle - \lvert \mathbf{x}_{uv} \rvert^2$, và phần tử thứ hai trở thành $0$. Còn phải chứng minh rằng
$$ \langle \mathbf{x}_{uu}, \mathbf{x}_{vv} \rangle - \lvert \mathbf{x}_{uv} \rvert^2 = -\tfrac12 E_{vv} + F_{uv} - \tfrac12 G_{uu} . $$
Đạo hàm theo $v$ của $\langle \mathbf{x}_{uu}, \mathbf{x}_v \rangle = F_u - \frac12 E_v$ là $\langle \mathbf{x}_{uuv}, \mathbf{x}_v \rangle + \langle \mathbf{x}_{uu}, \mathbf{x}_{vv} \rangle = F_{uv} - \frac12 E_{vv}$. Đạo hàm theo $u$ của $\langle \mathbf{x}_{uv}, \mathbf{x}_v \rangle = \frac12 G_u$ là $\langle \mathbf{x}_{uvu}, \mathbf{x}_v \rangle + \lvert \mathbf{x}_{uv} \rvert^2 = \frac12 G_{uu}$. Vì $\mathbf{x}_{uuv} = \mathbf{x}_{uvu}$ theo @thm:schwarz, hiệu của hai phương trình chính là điều cần chứng minh.
:::

Kết quả là **công thức Brioschi**. Nó dài, nhưng nó không cần gì ngoài $E$, $F$, $G$, các đạo hàm cấp một và cấp hai của chúng và các quy tắc cho một [[determinant|định thức]] $3 \times 3$. Trong tọa độ trực giao nó trở nên ngắn hơn nhiều.

::: theorem thm:egr-orthogonal (K trong tọa độ trực giao)
Nếu $F = 0$, thì
$$ K = -\frac{1}{2\sqrt{EG}} \left[ \left( \frac{E_v}{\sqrt{EG}} \right)_v + \left( \frac{G_u}{\sqrt{EG}} \right)_u \right] . $$ {#eq:egr-orthogonal}
:::

::: proof
Với $F = 0$, khai triển hai định thức của @eq:egr-brioschi theo hàng thứ nhất của chúng cho
$$ \det{}_1 - \det{}_2 = -\tfrac12 (E_{vv} + G_{uu})\,EG + \tfrac14 \big( E_uG_uG + E_vG_vE + E_v^2G + G_u^2E \big) . $$
Ta chia cho $D^2 = E^2G^2$:
$$ K = -\frac{1}{2EG} \left[ E_{vv} + G_{uu} - \frac{E_v^2}{2E} - \frac{E_vG_v}{2G} - \frac{E_uG_u}{2E} - \frac{G_u^2}{2G} \right] . $$
Mặt khác, đặt $W = \sqrt{EG}$. Khi đó $W_v/W = \frac12(E_v/E + G_v/G)$, nên $(E_v/W)_v = \frac1W\big(E_{vv} - \frac{E_v^2}{2E} - \frac{E_vG_v}{2G}\big)$. Tương tự $(G_u/W)_u = \frac1W\big(G_{uu} - \frac{E_uG_u}{2E} - \frac{G_u^2}{2G}\big)$. Tổng của chúng nhân với $-1/(2W)$ là biểu thức trong ngoặc ở trên nhân với $-1/(2EG)$.
:::

::: lean thm:egr-orthogonal
:::

::: theorem thm:egr-isothermal (K trong tọa độ đẳng nhiệt)
Nếu $E = G = \lambda$ và $F = 0$, thì
$$ K = -\frac{\Delta (\log\lambda)}{2\lambda} , \qquad \Delta = \frac{\partial^2}{\partial u^2} + \frac{\partial^2}{\partial v^2} . $$ {#eq:egr-isothermal}
:::

::: proof
Ở đây $\sqrt{EG} = \lambda$, $E_v/\lambda = (\log\lambda)_v$ và $G_u/\lambda = (\log\lambda)_u$. Vậy @eq:egr-orthogonal là $K = -\frac{1}{2\lambda}\big( (\log\lambda)_{vv} + (\log\lambda)_{uu} \big)$.
:::

::: lean thm:egr-isothermal
:::

Theo @thm:ffm-isothermal-existence mỗi điểm có một bản đồ với tọa độ đẳng nhiệt, nên công thức [[laplacian|toán tử Laplace]] áp dụng được trên mọi mặt. Đặc biệt, một bản đồ đẳng nhiệt có $K = 0$ đúng tại những nơi $\log\lambda$ thỏa mãn $\Delta(\log\lambda) = 0$, nên các mêtric dẹt trong số chúng đến từ các [[harmonic-function|hàm điều hòa]].

::: example ex:egr-sphere-stereo (Mặt cầu trong tọa độ chiếu nổi)
Bản đồ chiếu nổi có $E = G = \lambda = 4/(1 + r^2)^2$ với $r^2 = u^2 + v^2$, và $F = 0$. Vậy $\log\lambda = \log 4 - 2\log(1 + r^2)$. Với một hàm $h$ chỉ của $r$, $\Delta h = \frac1r (r h')'$, và
$$ \Delta \log(1 + r^2) = \frac1r \left( \frac{2r^2}{1 + r^2} \right)' = \frac1r \cdot \frac{4r}{(1 + r^2)^2} = \frac{4}{(1 + r^2)^2} . $$
Vậy $\Delta(\log\lambda) = -8/(1 + r^2)^2$, và @eq:egr-isothermal cho $K = \frac{8}{(1 + r^2)^2} \cdot \frac{(1 + r^2)^2}{8} = 1$.
:::

## Tính độ cong bằng máy tính

Công thức Brioschi cho một thuật toán chỉ cần mêtric. Nó cần các đạo hàm cấp hai $E_{vv}$, $F_{uv}$ và $G_{uu}$, và chúng đến từ các sai phân cấp hai.

::: algorithm alg:egr-brioschi (Độ cong Gauss từ một mêtric)
Đầu vào: các hàm $E$, $F$, $G$ trên $U$, một điểm $(u, v)$ và một bước $h$.

1. Tính $E$, $F$, $G$ tại chín điểm $(u + ih, v + jh)$ với $i, j \in \{ -1, 0, 1 \}$.
2. Tính các đạo hàm cấp một bằng sai phân trung tâm, và $E_{vv}$, $G_{uu}$ và $F_{uv}$ bằng các sai phân cấp hai $(a_{+} - 2a_0 + a_{-})/h^2$ và $(a_{++} - a_{+-} - a_{-+} + a_{--})/(4h^2)$.
3. Trả về giá trị của @eq:egr-brioschi.
:::

::: lean alg:egr-brioschi
:::

```go file=examples/G3/surface/intrinsic.go region=brioschi
// BrioschiK returns the Gauss curvature at (u, v) from E, F, G and their first and second derivatives, by
// Brioschi's formula. The derivatives are central differences with the step h, so the error is of order h^2
// plus the rounding error of the second differences, of order eps/h^2.
func BrioschiK(m Metric, u, v, h float64) float64 {
    s := sample(m, u, v, h)
    E, F, G := s[1][1][0], s[1][1][1], s[1][1][2]
    Eu, Fu, Gu := s.du(0, h), s.du(1, h), s.du(2, h)
    Ev, Fv, Gv := s.dv(0, h), s.dv(1, h), s.dv(2, h)
    Evv := (s[1][2][0] - 2*E + s[1][0][0]) / (h * h)
    Guu := (s[2][1][2] - 2*G + s[0][1][2]) / (h * h)
    Fuv := (s[2][2][1] - s[2][0][1] - s[0][2][1] + s[0][0][1]) / (4 * h * h)
    a := det3([3][3]float64{
        {-Evv/2 + Fuv - Guu/2, Eu / 2, Fu - Ev/2},
        {Fv - Gu/2, E, F},
        {Gv / 2, F, G},
    })
    b := det3([3][3]float64{
        {0, Ev / 2, Gu / 2},
        {Ev / 2, E, F},
        {Gu / 2, F, G},
    })
    d := E*G - F*F
    return (a - b) / (d * d)
}

func det3(m [3][3]float64) float64 {
    return m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) -
        m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) +
        m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])
}
```

Việc chọn $h$ là quan trọng. Các sai phân cấp hai có sai số cấp $h^2$ từ chuỗi Taylor. Chúng cũng chia một sai số làm tròn cấp $\varepsilon \approx 10^{-16}$ cho $h^2$. Bảng cho sai số của `BrioschiK` với mêtric mặt xuyến $E = (2 + 0.8\cos v)^2$, $F = 0$, $G = 0.64$ tại $(0.3, 2.0)$.

| $h$ | $10^{-1}$ | $10^{-2}$ | $10^{-3}$ | $10^{-4}$ | $10^{-5}$ | $10^{-6}$ |
|---|---|---|---|---|---|---|
| sai số | $7.0 \cdot 10^{-4}$ | $7.0 \cdot 10^{-6}$ | $7.0 \cdot 10^{-8}$ | $6.9 \cdot 10^{-9}$ | $8.2 \cdot 10^{-7}$ | $2.1 \cdot 10^{-4}$ |

Sai số giảm $100$ lần với mỗi lần $h$ giảm $10$ lần cho tới $h = 10^{-3}$, và nó tăng như $\varepsilon/h^2$ khi dưới $10^{-4}$. Bước tốt nhất ở gần $\varepsilon^{1/4} \approx 10^{-4}$. Các phép kiểm thử của gói tính $K$ theo cách này cho nửa mặt phẳng với $E = G = 1/v^2$, mặt phẳng tọa độ cực, mặt cầu và một mặt yên ngựa. Chúng cũng lấy mêtric cảm sinh của mặt cầu, một mặt xuyến, mặt dây xích, mặt đinh ốc và một ellipsoid, rồi so sánh với @alg:gcv-curvatures. Tất cả khớp nhau tới $10^{-4}$.

::: check chk:egr-theorem
1. Dùng @eq:egr-orthogonal để tìm $K$ với $E = 1$, $F = 0$, $G = r^2$.
2. Một bản đồ có $E = G = e^{2\mu(u, v)}$ và $F = 0$. Viết $K$ bằng $\mu$. Với $\mu$ nào thì $K = 0$?
:::
