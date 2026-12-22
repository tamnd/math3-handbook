---
title: "Các góc và các miền lồi"
source: content/N11-elliptic-equations/04-l2-regularity/07-edq-corners.md
source_hash: "020c8ab7"
translator: agent
reviewed_by: ""
---

## Hàm tại một góc

@thm:edq-boundary cần một biên thuộc lớp $C^2$. Một đa giác có các góc. Với $0 < \omega \le 2\pi$ cho
$$ S_\omega = \{ (r \cos \theta, r \sin \theta) : 0 < r < 1, \ 0 < \theta < \omega \} $$
là *hình quạt* có góc $\omega$, và đặt
$$ s(r, \theta) = r^\alpha \sin(\alpha \theta) , \qquad \alpha = \frac{\pi}{\omega} . $$ {#eq:edq-corner}

::: proposition prop:edq-corner (Hàm góc)
1. Hàm $s$ điều hòa trong $S_\omega$, liên tục trên bao đóng, và bằng $0$ trên hai cạnh $\theta = 0$ và $\theta = \omega$. Với mọi $\omega$ ta có $\int_{S_\omega} |\nabla s|^2 \, dx = \frac\pi2$.
2. Với $0 < \varepsilon < 1$ và $\omega \ne \pi$
$$ \int_{S_\omega \cap \{ r > \varepsilon \}} |D^2 s|^2 \, dx = \omega \alpha^2 (1 - \alpha) \big( \varepsilon^{-2(1 - \alpha)} - 1 \big) . $$ {#eq:edq-corner-second}
Vậy $s \in H^2(S_\omega)$ khi và chỉ khi $\omega \le \pi$.
3. Cho $\eta$ là một hàm trơn của $r$ với $\eta = 1$ khi $r \le \frac13$ và $\eta = 0$ khi $r \ge \frac23$. Khi đó $u = \eta s$ thuộc $H_0^1(S_\omega)$. Nó là nghiệm yếu của $-\Delta u = f$ với một hàm $f$ có các đạo hàm mọi cấp bị chặn và bằng $0$ ở gần góc. Với $\omega > \pi$, hàm $u$ này không thuộc $H^2(S_\omega)$.
:::

::: proof
*Phần 1.* Với $z = x_1 + i x_2 = r e^{i\theta}$, hàm $s$ là phần ảo của hàm chỉnh hình $F(z) = z^\alpha$. Vậy nó điều hòa. Nó bằng $0$ khi $\theta = \omega$ vì $\alpha \omega = \pi$. Theo các phương trình Cauchy-Riemann, $|\nabla s| = |F'| = \alpha r^{\alpha - 1}$. Vậy năng lượng là $\omega \int_0^1 \alpha^2 r^{2\alpha - 2} \, r \, dr = \frac{\omega \alpha}{2} = \frac\pi2$.

*Phần 2.* Các đạo hàm cấp hai $\partial_{11} s$, $\partial_{12} s$ và $\partial_{22} s$ là $\operatorname{Im} F''$, $\operatorname{Re} F''$ và $-\operatorname{Im} F''$. Vậy
$$ |D^2 s|^2 = 2 |F''|^2 = 2 \alpha^2 (1 - \alpha)^2 r^{2\alpha - 4} . $$
Lấy tích phân trên $\varepsilon < r < 1$, ta được @eq:edq-corner-second. Khi $\varepsilon \to 0$, lượng này bị chặn nếu $\alpha > 1$ và tiến tới $\infty$ nếu $\alpha < 1$. Với $\omega = \pi$ ta có $s = x_2$.

*Phần 3.* Hàm $u$ thuộc $H^1(S_\omega)$, liên tục trên bao đóng và bằng $0$ trên biên. Vậy $u \in H_0^1(S_\omega)$ theo @prop:esb-zero-boundary. Vì $\Delta s = 0$, ta được
$$ f = -\Delta(\eta s) = -\big( \eta'' + \tfrac1r \eta' \big) s - 2 \eta' \, \partial_r s , $$
và hàm này bằng $0$ khi $r < \frac13$. Ở gần góc $u = s$.
:::

Hàm $s$ được gọi là một **kỳ dị tại góc** (@fig:edq-corner). Mệnh đề cho một phản ví dụ trong mỗi đa giác có một góc $\omega > \pi$: đặt $u = \eta s$ tại góc này, co giãn sao cho vừa, và $u = 0$ trong phần còn lại. Vế phải trơn hết mức có thể, còn nghiệm không thuộc $H^2$. Không giả thiết nào về $f$ giúp được, trừ các điều kiện loại $s$ ra khỏi nghiệm.

::: figure fig:edq-corner {fig=n11-edq-corner width=0.95}
Hàm góc. (a) Các đường mức của $s = r^{2/3} \sin \frac{2\theta}{3}$ tại một góc bằng $\frac{3\pi}{2}$. Chúng dồn lại ở đỉnh góc. (b) Độ lớn của gradient, $\alpha r^{\alpha - 1}$, với bốn góc. Khi $\omega > \pi$ nó không bị chặn, khi $\omega < \pi$ nó bằng $0$ tại đỉnh góc.
:::

::: example ex:edq-l-shape (Miền hình chữ L và khe)
Tại góc trong của một miền hình chữ L, $\omega = \frac{3\pi}{2}$, nên $\alpha = \frac23$ và $|\nabla s| = \frac23 r^{-1/3}$. Trong một vật thể đàn hồi, một gradient như vậy là một ứng suất, và vì thế góc trong của một chi tiết máy được bo tròn.

Góc xấu nhất là $\omega = 2\pi$. Khi đó $U$ là một đĩa bỏ đi một bán kính, và $s = r^{1/2} \sin \frac\theta2$ có gradient với độ lớn $\frac12 r^{-1/2}$. Đây là quy luật của ứng suất tại đầu một vết nứt. Đĩa có khe không phải là một miền Lipschitz, nhưng nghiệm yếu cũng tồn tại ở đó, vì @thm:ewk-existence chỉ đòi hỏi một tập mở bị chặn.
:::

Người ta có thể đo số mũ này mà không cần công thức của nghiệm. Trong vành $2^{-(j+1)} < r < 2^{-j}$, năng lượng của $s$ tỉ lệ với $2^{-2\alpha j}$, và tích phân của $|D^2 s|^2$ tỉ lệ với $2^{2(1 - \alpha)j}$. Vậy thương của hai vành cho $\alpha$.

::: algorithm alg:edq-sector (Các vành quanh một góc)
Đầu vào: một hàm $u$ trên hình quạt $S_\omega$, góc $\omega$, và số vành cần dùng. Đầu ra: các tích phân của $|\nabla u|^2$ và $|D^2 u|^2$ trên các vành $2^{-(j+1)} < r < 2^{-j}$. Dùng các tỉ sai phân trung tâm với một bước tỉ lệ với $r$, và quy tắc điểm giữa theo $r$ và $\theta$.
:::

```go file=examples/N11/regularity/regularity.go region=sector
// Rings returns the integrals of |grad u|^2 and |D^2 u|^2 over the parts
// 2^-(j+1) < r < 2^-j, 0 < theta < omega of a sector, for j < n. It uses only
// values of u: central difference quotients with a step of r/1000.
func Rings(u func(x, y float64) float64, omega float64, n int) (first, second []float64) {
    const m = 40 // steps in r and in theta, with the midpoint rule
    for j := 0; j < n; j++ {
        outer := math.Pow(2, -float64(j))
        dr, dt := outer/2/m, omega/m
        a, b := 0.0, 0.0
        for i := 0; i < m; i++ {
            for k := 0; k < m; k++ {
                r, t := outer/2+(float64(i)+0.5)*dr, (float64(k)+0.5)*dt
                x, y, h := r*math.Cos(t), r*math.Sin(t), r/1000
                e, w, o := u(x+h, y), u(x-h, y), u(x, y)
                no, so := u(x, y+h), u(x, y-h)
                ux, uy := (e-w)/(2*h), (no-so)/(2*h)
                uxx, uyy := (e-2*o+w)/(h*h), (no-2*o+so)/(h*h)
                uxy := (u(x+h, y+h) - u(x+h, y-h) - u(x-h, y+h) + u(x-h, y-h)) / (4 * h * h)
                a += (ux*ux + uy*uy) * r * dr * dt
                b += (uxx*uxx + 2*uxy*uxy + uyy*uyy) * r * dr * dt
            }
        }
        first, second = append(first, a), append(second, b)
    }
    return first, second
}
```

Với $\omega = \frac{3\pi}{2}$ chương trình cho:

| $j$ | $0$ | $1$ | $2$ | $3$ | thương |
| --- | --- | --- | --- | --- | --- |
| năng lượng trong vành | $0.9474$ | $0.3760$ | $0.1492$ | $0.0592$ | $0.397 = 2^{-4/3}$ |
| $\int \lvert D^2 s \rvert^2 \, dx$ trong vành | $0.4101$ | $0.6509$ | $1.0333$ | $1.6402$ | $1.587 = 2^{2/3}$ |

Mặt khác, cũng có một kết quả tích cực. Trong một đa giác, nghiệm với $f \in L^2(U)$ là một hàm trong $H^2(U)$ cộng với một tổ hợp $\sum_j c_j \eta_j s_j$ có một số hạng cho mỗi góc với $\omega_j > \pi$. Chứng minh có trong [@grisvard1985, Chương 4], và @exr:edq-polygon yêu cầu bước đầu tiên của chứng minh đó.

## Các miền lồi

Trong một đa giác lồi, mọi số mũ $\alpha$ đều lớn hơn $1$ (@fig:edq-convex). Chỉ cần tính lồi là đủ, với mọi hình dạng và mọi số chiều.

::: figure fig:edq-convex {fig=n11-edq-convex width=0.62}
Số mũ $\alpha = \frac\pi\omega$ của hàm góc theo góc $\omega$. Phía trên đường thẳng $\alpha = 1$, hàm này thuộc $H^2$. Đó là trường hợp của các góc nhỏ hơn $\pi$, tức là các góc của đa giác lồi. Các điểm đánh dấu hình vuông, góc trong của miền hình chữ L và khe.
:::

Cho $\partial U$ thuộc lớp $C^2$ và $x \in \partial U$. Chọn các tọa độ với $x = 0$ sao cho ở gần $0$, tập $U$ nằm phía trên đồ thị của $\psi$, với $\psi(0) = 0$ và $\nabla \psi(0) = 0$. Đặt $H(x) = \Delta \psi(0)$. Đây là tổng các độ cong của biên tại $x$. Với một hình cầu bán kính $R$, tổng này là $\frac{n-1}{R}$. Nếu $U$ lồi, thì $\psi$ lồi, và $H \ge 0$.

::: lemma lem:edq-curvature (Đồng nhất thức có độ cong)
Cho $U$ bị chặn với biên thuộc lớp $C^2$, và cho $v$ thuộc lớp $C^3$ trên $\bar U$ với $v = 0$ trên $\partial U$. Khi đó
$$ \int_U (\Delta v)^2 \, dx = \int_U |D^2 v|^2 \, dx + \int_{\partial U} H \, (\partial_\nu v)^2 \, dS . $$ {#eq:edq-curvature}
:::

::: proof
*Ở bên trong.* Đặt $X = \Delta v \, \nabla v - (D^2 v) \nabla v$. Trong $\operatorname{div} X$, các số hạng có đạo hàm cấp ba triệt tiêu nhau:
$$ \operatorname{div} X = \sum_{i,j} \big( \partial_i v \, \partial_{ijj} v + \partial_{ii} v \, \partial_{jj} v - \partial_j v \, \partial_{iij} v - \partial_{ij} v \, \partial_{ij} v \big) = (\Delta v)^2 - |D^2 v|^2 . $$
Theo @cor:esb-green, tích phân trên $U$ là $\int_{\partial U} X \cdot \nu \, dS$.

*Trên biên.* Vì $v = 0$ trên $\partial U$, ta có $\nabla v = (\partial_\nu v) \, \nu$ ở đó. Vậy $X \cdot \nu = \partial_\nu v \, ( \Delta v - (D^2 v) \nu \cdot \nu )$. Lấy các tọa độ trong định nghĩa của $H$. Khi đó $\nu = -e_n$, và biểu thức trong ngoặc là $\sum_{i < n} \partial_{ii} v(0)$. Lấy đạo hàm $v(y', \psi(y')) = 0$ hai lần theo hướng $i$ tại $y' = 0$. Vì $\nabla \psi(0) = 0$, điều này cho $\partial_{ii} v + \partial_n v \, \partial_{ii} \psi = 0$. Với $\partial_n v = -\partial_\nu v$, biểu thức trong ngoặc là $\partial_\nu v \, \Delta \psi(0) = H \, \partial_\nu v$.
:::

Với một miền lồi, tích phân cuối trong @eq:edq-curvature không âm, nên $\lVert D^2 v \rVert \le \lVert \Delta v \rVert$. Hằng số là $1$, và nó không phụ thuộc vào miền. Điều này cho phép ta đi từ các miền lồi trơn tới mọi miền lồi.

::: theorem thm:edq-convex (Tính chính quy trong các miền lồi)
Cho $U \subset \mathbb{R}^n$ bị chặn, mở và lồi, và cho $f \in L^2(U)$. Nghiệm yếu $u \in H_0^1(U)$ của $-\Delta u = f$ thuộc $H^2(U)$, và
$$ \lVert D^2 u \rVert \le \lVert f \rVert . $$ {#eq:edq-convex}
:::

::: proof
*Các miền lồi trơn bên trong $U$.* Ta có thể giả sử $0 \in U$. Cho $p$ là phiếm hàm Minkowski của $U$ (@def:hahn-gauge). Theo @prop:hahn-gauge nó lồi và Lipschitz, và $U = \{ p < 1 \}$. Lấy một nhân làm trơn chẵn và đặt $p_\varepsilon = p * \rho_\varepsilon$ và $U_\varepsilon = \{ p_\varepsilon < 1 \}$.

- Hàm $p_\varepsilon$ trơn và lồi, vì nó là trung bình của các bản tịnh tiến của $p$. Vậy $U_\varepsilon$ mở và lồi.
- Vì $\rho_\varepsilon$ chẵn và $p$ lồi, $p_\varepsilon(x) = \int \frac12 ( p(x + y) + p(x - y) ) \, \rho_\varepsilon(y) \, dy \ge p(x)$. Vậy $U_\varepsilon \subset U$.
- Ta có sự hội tụ đều $p_\varepsilon \to p$. Trên một tập compact $K \subset U$, giá trị lớn nhất của $p$ nhỏ hơn $1$. Vậy $K \subset U_\varepsilon$ với $\varepsilon$ nhỏ.
- Cho $\varepsilon$ nhỏ đến mức $p_\varepsilon(0) < 1$. Nếu $p_\varepsilon(x) = 1$, thì $p_\varepsilon(0) \ge p_\varepsilon(x) - \nabla p_\varepsilon(x) \cdot x$ theo tính lồi, nên $\nabla p_\varepsilon(x) \ne 0$. Theo định lý hàm ẩn, $\partial U_\varepsilon$ thuộc lớp $C^\infty$.

*Các nghiệm ở đó.* Chọn $f_j \in C_c^\infty(U)$ với $f_j \to f$ trong $L^2(U)$, và $\varepsilon_j \to 0$. Ký hiệu $U_{\varepsilon_j}$ là $U_j$, và cho $u_j \in H_0^1(U_j)$ là nghiệm yếu của $-\Delta u_j = f_j$ trong $U_j$. Theo @cor:edq-smooth nó trơn tới biên, và @lem:edq-curvature với $H \ge 0$ cho $\lVert D^2 u_j \rVert_{L^2(U_j)} \le \lVert f_j \rVert$.

*Giới hạn.* Thác triển $u_j$ bằng $0$. Khi đó $u_j \in H_0^1(U)$, và @eq:ewk-estimate-zero trong $U_j$ chặn các chuẩn bằng một hằng số không phụ thuộc vào $j$. Theo @thm:wtop-reflexive-ball, một dãy con hội tụ yếu trong $H_0^1(U)$ tới một hàm $\bar u$. Với $\varphi \in C_c^\infty(U)$ và $j$ lớn, giá của $\varphi$ nằm trong $U_j$. Vậy $\int \nabla u_j \cdot \nabla \varphi \, dx = \int f_j \varphi \, dx$, và khi lấy giới hạn, $\bar u$ là một nghiệm yếu của $-\Delta \bar u = f$. Nghiệm là duy nhất, nên $\bar u = u$.

Cho $V \Subset U$. Với $j$ lớn ta có $V \subset U_j$, và các đạo hàm cấp hai của $u_j$ bị chặn trong $L^2(V)$. Một dãy con của chúng hội tụ yếu trong $L^2(V)$, và theo định nghĩa của đạo hàm yếu, giới hạn của dãy này là $D^2 u$. Chuẩn là nửa liên tục dưới yếu (@cor:wtop-lower-semicontinuous). Vậy $\lVert D^2 u \rVert_{L^2(V)} \le \liminf_j \lVert f_j \rVert = \lVert f \rVert$. Điều này đúng với mỗi $V \Subset U$.
:::

Định lý này bao gồm hình vuông của @ex:edq-square, mọi đa giác lồi, và một hình nón trong không gian có đáy là một đĩa. Cận @eq:edq-convex sai với các miền trơn tổng quát khi hằng số là $1$: ở nơi biên uốn vào trong, $H < 0$. Nếu một miền trơn tiến gần tới một đa giác có một góc $\omega > \pi$, thì hằng số trong @thm:edq-boundary tăng không bị chặn.

::: pitfall pit:edq-convex-only-two (Không quá hai đạo hàm)
Tính lồi cho $H^2$ và không cho gì hơn. Trong một hình quạt với $\frac\pi2 < \omega < \pi$, số mũ thỏa mãn $1 < \alpha < 2$. Các đạo hàm cấp hai của $s$ tăng như $r^{\alpha - 2}$, nên $s$ không thuộc lớp $C^2$ tới đỉnh góc, và nó không thuộc $H^3$. Một hàm $f$ trơn không thay đổi điều này.
:::

::: check chk:edq-corners
1. Một lục giác đều có một lỗ hình vuông nhỏ. Số mũ $\alpha$ nhỏ nhất trong các góc của nó là bao nhiêu?
2. Số mũ tại một góc là $\alpha$. Với $p$ nào thì $|\nabla s|^p$ khả tích, và với $p$ nào thì $|D^2 s|^p$ khả tích?
3. Hãy kiểm tra @eq:edq-curvature với $v = 1 - |x|^2$ trong hình cầu đơn vị của $\mathbb{R}^n$.
4. Với $s$ trong $S_\omega$ và $\omega > \pi$, Laplacian của nó bằng $0$. Vì sao điều này không mâu thuẫn với @eq:edq-identity?
:::
