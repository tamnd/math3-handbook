---
title: "Các thiết diện của một vật thể"
source: content/G26-convex-geometry/05-brunn-minkowski/03-brmk-sections.md
source_hash: "c1d4aeb6"
translator: agent
reviewed_by: ""
---

## Các thiết diện song song

Cho $K$ là một vật thể lồi trong $\mathbb{R}^n$, $n \ge 2$, và cho $u$ là một vectơ đơn vị. Ta cắt $K$ bằng các siêu phẳng $\langle x, u \rangle = s$. Chọn một cơ sở trực chuẩn $w_1, \dots, w_{n-1}, u$ của $\mathbb{R}^n$. Ánh xạ $(y, s) \mapsto \sum_i y_i w_i + s u$ là trực giao, nên nó giữ nguyên thể tích (@thm:cvar-linear). Qua ánh xạ này, ta có thể giả sử $u = e_n$ và viết các điểm của $\mathbb{R}^n$ dưới dạng $x = (y, s)$ với $y \in \mathbb{R}^{n-1}$. *Thiết diện* của $K$ tại độ cao $s$ là
$$ K(s) = \{ y \in \mathbb{R}^{n-1} : (y, s) \in K \} , \qquad v(s) = \operatorname{vol}_{n-1}(K(s)) . $$
Mỗi $K(s)$ là compact và lồi. Trên tập compact $K$, hàm liên tục $\langle x, u \rangle$ có một giá trị nhỏ nhất $a$ và một giá trị lớn nhất $b$ (@thm:extreme-value-rn). Đoạn thẳng nối hai điểm tại đó hàm đạt các giá trị này nằm trong $K$, vì $K$ lồi. Hàm này là hàm affine trên đoạn thẳng đó, nên trên đó nó nhận mọi giá trị trong $[a, b]$. Vậy $K(s)$ khác rỗng khi và chỉ khi $a \le s \le b$.

Trên các tập Borel của $\mathbb{R}^n = \mathbb{R}^{n-1} \times \mathbb{R}$, độ đo Lebesgue là độ đo tích $\operatorname{vol}_{n-1} \otimes \operatorname{vol}_1$. Cả hai độ đo cho mỗi hộp thể tích của nó, và lập luận của @ex:fub-product-examples, phần 2, vẫn đúng với @prop:fub-borel-plane trong $\mathbb{R}^{j + k}$. Một tập compact là một tập Borel. Vậy @thm:fub-product-measure nói rằng $v$ đo được và
$$ \operatorname{vol}(K) = \int_a^b v(s) \, ds . $$ {#eq:brmk-cavalieri}

::: example ex:brmk-tetrahedron (Một tứ diện bị cắt song song với hai cạnh)
Cho $T = \operatorname{conv}\{(0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 1)\}$ và $u = e_3$. Cạnh từ $(0, 0, 0)$ đến $(1, 0, 0)$ nằm trong mặt phẳng $s = 0$, và cạnh từ $(0, 0, 1)$ đến $(0, 1, 1)$ nằm trong mặt phẳng $s = 1$. Thiết diện tại độ cao $s$ là bao lồi của các giao điểm của bốn cạnh còn lại với mặt phẳng, nên
$$ T(s) = [0, 1 - s] \times [0, s] , \qquad v(s) = s(1 - s) = 4s(1 - s) \, v(\tfrac12) . $$
Căn $r(s) = v(s)^{1/2}$ thỏa mãn $r^2 + (s - \frac12)^2 = \frac14$, nên đồ thị của nó là một nửa đường tròn, và $r$ là hàm lõm. Các thiết diện tại $s = \frac14$ và $s = \frac34$ là một hình chữ nhật rộng và một hình chữ nhật cao có diện tích $\frac{3}{16}$, và một nửa tổng của chúng là hình vuông $T(\frac12) = [0, \frac12]^2$, như trong @fig:brmk-sections.
:::

::: figure fig:brmk-sections {fig=g26-brmk-sections width=0.85}
(a) Tứ diện $T$ của @ex:brmk-tetrahedron cùng các thiết diện của nó tại các độ cao $\frac14$, $\frac12$ và $\frac34$. (b) Hai thiết diện ngoài, $[0, \frac34] \times [0, \frac14]$ và $[0, \frac14] \times [0, \frac34]$, và thiết diện giữa $[0, \frac12]^2$ với đường viền đứt nét. Thiết diện giữa bằng một nửa tổng của hai thiết diện ngoài.
:::

Định lý dưới đây là **định lý Brunn về thiết diện**. Nó biến bất đẳng thức của mục trước thành một phát biểu về một hàm một biến.

::: theorem thm:brmk-sections (Định lý Brunn về thiết diện) {lean="none: Mathlib không có bất đẳng thức Brunn-Minkowski"}
Cho $K \subseteq \mathbb{R}^n$, $n \ge 2$, là một vật thể lồi, cho $u$ là một vectơ đơn vị, và cho $v$ và $[a, b]$ như trên.

1. Hàm $r = v^{1/(n-1)}$ lõm trên $[a, b]$.
2. Hàm $v$ liên tục trên đoạn đóng $[a, b]$.
3. Nếu $K$ có điểm trong, thì $a < b$ và $v(s) > 0$ với $a < s < b$.
:::

::: proof
*Phần 1.* Cho $s, s' \in [a, b]$ và $0 \le t \le 1$. Nếu $y \in K(s)$ và $y' \in K(s')$, thì $(1 - t)(y, s) + t(y', s')$ nằm trong $K$, vì $K$ lồi. Vậy
$$ (1 - t) K(s) + t K(s') \subseteq K((1 - t)s + t s') . $$
Các tập $K(s)$ và $K(s')$ khác rỗng và compact. Dạng 2 của @cor:brmk-measurable trong $\mathbb{R}^{n-1}$ cho $r((1 - t)s + ts') \ge (1 - t) r(s) + t r(s')$, nên $r$ là hàm lõm (@def:convex-function).

*Phần 2.* Trước hết ta chứng minh $\limsup_j v(s_j) \le v(s)$ khi $s_j \to s$ trong $[a, b]$. Cho $\varepsilon > 0$, và gọi $B'$ là hình cầu đơn vị đóng của $\mathbb{R}^{n-1}$. Ta khẳng định rằng $K(s_j) \subseteq K(s) + \varepsilon B'$ với mọi $j$ đủ lớn. Nếu không, thì với vô hạn chỉ số $j$ có một điểm $y_j \in K(s_j)$ cách $K(s)$ một khoảng lớn hơn $\varepsilon$. Các điểm $(y_j, s_j)$ nằm trong tập compact $K$, nên một dãy con hội tụ tới một điểm $(y, s) \in K$. Khi đó $y \in K(s)$, trong khi khoảng cách từ $y$ đến $K(s)$ ít nhất là $\varepsilon$. Đây là một mâu thuẫn. Vậy $\limsup_j v(s_j) \le \operatorname{vol}_{n-1}(K(s) + \varepsilon B')$. Khi $\varepsilon \downarrow 0$, các tập compact $K(s) + \varepsilon B'$ giảm dần về tập đóng $K(s)$, và @thm:salg-continuity cho $\operatorname{vol}_{n-1}(K(s) + \varepsilon B') \to v(s)$.

Tiếp theo, cho $s' \in [a, b]$ nằm giữa $s$ và một đầu mút $e$ của $[a, b]$, tức là $s' = (1 - \lambda) s + \lambda e$ với $0 \le \lambda \le 1$. Theo phần 1, $r(s') \ge (1 - \lambda) r(s) + \lambda r(e) \ge (1 - \lambda) r(s)$. Khi $s' \to s$ thì $\lambda \to 0$, nên $\liminf r(s') \ge r(s)$ từ mỗi phía. Cùng với bước thứ nhất, ta được $r$ và $v = r^{n-1}$ liên tục trên $[a, b]$.

*Phần 3.* Cho $x_0 + \rho B \subseteq K$ với $\rho > 0$, và đặt $s_0 = \langle x_0, u \rangle$. Khi đó $a \le s_0 - \rho < s_0 + \rho \le b$, và $K(s_0)$ chứa một hình cầu bán kính $\rho$ trong $\mathbb{R}^{n-1}$, nên $r(s_0) > 0$. Với $a < s \le s_0$, viết $s = (1 - \lambda) a + \lambda s_0$ với $0 < \lambda \le 1$. Khi đó $r(s) \ge \lambda r(s_0) > 0$ theo phần 1, và cùng lập luận đó dùng được cho $s_0 \le s < b$.
:::

Vậy $v$ liên tục trên $[a, b]$ và bằng $0$ ở ngoài đoạn này. Tại một đầu mút của $[a, b]$, nó có thể nhảy từ $0$ lên một giá trị dương, như ở khối trụ $D \times [0, 1]$, có $v = \operatorname{vol}_{n-1}(D)$ trên toàn bộ $[0, 1]$. Bản thân hàm $v$ không nhất thiết lõm. Lấy một hình nón trong $\mathbb{R}^3$ có đỉnh ở độ cao $1$ và đáy là một hình tròn bán kính $1$ ở độ cao $0$. Hình nón này có $v(s) = \pi (1 - s)^2$, một hàm lồi.

::: corollary cor:brmk-symmetric-section (Thiết diện qua tâm là lớn nhất) {lean="none: Mathlib không có bất đẳng thức Brunn-Minkowski"}
Cho $K = -K$ là một vật thể lồi trong $\mathbb{R}^n$, $n \ge 2$, và cho $u$ là một vectơ đơn vị. Khi đó $v(s) \le v(0)$ với mọi $s$: trong các thiết diện vuông góc với $u$, thiết diện qua $0$ có thể tích lớn nhất.
:::

::: proof
Vì $K = -K$, thiết diện tại $-s$ là $-K(s)$, nên $v(-s) = v(s)$ và $[a, b] = [-b, b]$. Với $|s| \le b$, phần 1 của @thm:brmk-sections cho $r(0) \ge \frac12 r(s) + \frac12 r(-s) = r(s)$. Bên ngoài $[-b, b]$, hàm $v$ bằng $0$.
:::

Khối trụ $[-1, 1]^n$ cho thấy các thiết diện khác có thể lớn bằng thiết diện qua tâm. @exr:brmk-symmetric-section hỏi khi nào điều này xảy ra.

## Các nửa không gian qua trọng tâm

Cho $K$ có điểm trong. *Trọng tâm* của nó là điểm $c(K) = \frac{1}{\operatorname{vol}(K)} \int_K x \, dx$, trong đó tích phân được lấy theo từng tọa độ. Các tọa độ bị chặn trên $K$, nên các tích phân tồn tại. Ảnh tịnh tiến $K + z$ có trọng tâm $c(K) + z$. Trong các tọa độ ở trên, định lý Fubini (@thm:fub-fubini) cho
$$ \langle c(K), u \rangle = \frac{1}{\operatorname{vol}(K)} \int_a^b s \, v(s) \, ds . $$ {#eq:brmk-centroid-height}

::: example ex:brmk-triangle-pyramid (Một tam giác và một hình chóp)
Cho $T$ là một tam giác, và cho $u$ vuông góc với một cạnh và hướng về đỉnh đối diện. Các thiết diện là các dây cung song song với cạnh này, có độ dài $v(s) = \ell (1 - s/h)$ trên $[0, h]$. Theo @eq:brmk-centroid-height, trọng tâm ở độ cao $h/3$. Phần nằm trên nó là một tam giác đồng dạng với $T$ theo tỉ số $\frac23$, nên nó chiếm phần $\frac49$ của diện tích.

Hình chóp $P = \operatorname{conv}\{(\pm 1, \pm 1, 0), (0, 0, 1)\}$ có các thiết diện vuông với $v(s) = 4(1 - s)^2$ trên $[0, 1]$. Vậy $\operatorname{vol}(P) = \frac43$, và trọng tâm ở độ cao $\frac34 \int_0^1 4s(1 - s)^2 \, ds = \frac14$. Phần nằm trên nó có thể tích $\int_{1/4}^1 4(1 - s)^2 \, ds = \frac43 \cdot \frac{27}{64}$, tức là phần $\frac{27}{64}$ của thể tích.
:::

Hai phần $\frac49$ và $\frac{27}{64}$ bằng $(n/(n + 1))^n$ với $n = 2$ và $n = 3$. Theo **bất đẳng thức Grünbaum**, không nửa không gian nào qua trọng tâm chứa ít hơn. Các số $(n/(n + 1))^n$ bằng $\frac12$, $\frac49$, $\frac{27}{64}$, $0.4096$ với $n = 1, 2, 3, 4$, và chúng giảm về $1/e$. Vậy trong mọi số chiều, một nửa không gian qua trọng tâm chứa nhiều hơn $1/e$ thể tích. Grünbaum đã nêu nhận xét này [@grunbaum1960, Remark (iii)].

::: theorem thm:brmk-grunbaum (Bất đẳng thức Grünbaum) {lean="none: Mathlib không có bất đẳng thức Brunn-Minkowski"}
Cho $K \subseteq \mathbb{R}^n$, $n \ge 1$, là một vật thể lồi có điểm trong và có trọng tâm $c$. Mỗi nửa không gian đóng $H$ với $c \in H$ thỏa mãn
$$ \operatorname{vol}(K \cap H) \ge \Big( \frac{n}{n + 1} \Big)^n \operatorname{vol}(K) . $$
:::

Chứng minh so sánh $K$ với một hình nón, thông qua hàm $r$.

1. Đặt $c = 0$, và gọi $g$ là hàm tuyến tính với $g(0) = r(0)$ sao cho hình nón của nó có cùng thể tích với phần của $K$ ở trên độ cao $0$.
2. Tính lõm cho $r \le g$ ở dưới $0$, và cho biết $r - g$ đổi dấu một lần ở trên $0$.
3. Vậy hình nón, kéo dài xuống dưới $0$ cho đến khi có thể tích của $K$, có trọng tâm ở một độ cao $m \ge 0$.
4. Phần của hình nón ở trên $m$ chiếm $(n/(n + 1))^n$ thể tích, và phần này nằm trên $0$.

::: proof
Khi $n = 1$, vật thể là một đoạn, trọng tâm của nó là trung điểm, và mỗi nửa không gian qua trung điểm chứa một nửa độ dài. Cho $n \ge 2$. Viết $H = \{ \langle x, u \rangle \ge \beta \}$ với một vectơ đơn vị $u$ và $\beta \le \langle c, u \rangle$. Khi $\beta$ lớn hơn thì $K \cap H$ nhỏ hơn, nên ta có thể lấy $\beta = \langle c, u \rangle$. Sau một phép tịnh tiến, $c = 0$ và $\beta = 0$. Cho $v$, $[a, b]$ và $r = v^{1/(n-1)}$ như trong @thm:brmk-sections. Vậy $r$ lõm và liên tục trên $[a, b]$ và dương trên $(a, b)$. Theo @eq:brmk-centroid-height, $\int_a^b s v(s) \, ds = 0$, và do đó $a < 0 < b$.

Đặt $V = \operatorname{vol}(K)$, $V_+ = \int_0^b v$ và $V_- = \int_a^0 v$. Đặt $\rho = r(0) > 0$, $\gamma = n V_+ / \rho^{n-1} > 0$ và $g(s) = \rho(1 - s/\gamma)$. Khi đó
$$ \int_0^\gamma g(s)^{n-1} \, ds = \frac{\rho^{n-1} \gamma}{n} = V_+ . $$

*Dưới $0$.* Ta chứng minh $r \le g$ trên $[a, 0]$. Giả sử $r(s_1) > g(s_1)$ với một $s_1$ thỏa $a \le s_1 < 0$. Với $0 < s \le b$, viết $0 = (1 - \lambda) s_1 + \lambda s$ với $0 < \lambda < 1$. Tính lõm của $r$ và tính tuyến tính của $g$ cho
$$ (1 - \lambda) g(s_1) + \lambda g(s) = g(0) = r(0) \ge (1 - \lambda) r(s_1) + \lambda r(s) > (1 - \lambda) g(s_1) + \lambda r(s) . $$
Vậy $r < g$ trên $(0, b]$. Khi đó $g > 0$ trên $(0, b]$, nên $b < \gamma$. Cả hai hàm đều liên tục, nên $V_+ = \int_0^b r^{n-1} < \int_0^b g^{n-1} < V_+$, mâu thuẫn.

*Trên $0$.* Hàm $\varphi = r - g$ lõm trên $[0, b]$ và $\varphi(0) = 0$. Theo @lem:mvt-three-chords, áp dụng cho hàm lồi $-\varphi$, hệ số góc $\varphi(s)/s$ giảm trên $(0, b]$. Vậy tập các $s \in (0, b]$ với $\varphi(s) \ge 0$ là một khoảng $(0, s^*]$, hoặc là tập rỗng, khi đó ta đặt $s^* = 0$. Nếu $b > \gamma$, thì $\varphi(\gamma) = r(\gamma) \ge 0$ cho $r \ge g$ trên $[0, \gamma]$, và $r > 0$ trên $(\gamma, b)$. Khi đó $V_+ \ge \int_0^\gamma g^{n-1} + \int_\gamma^b r^{n-1} > V_+$. Vậy $b \le \gamma$.

Đặt $R = r$ trên $[a, b]$ và $R = 0$ ở các chỗ khác, và đặt $G = g$ trên $(-\infty, \gamma]$ và $G = 0$ trên $(\gamma, \infty)$. Trên $[0, \infty)$, hiệu $R^{n-1} - G^{n-1}$ không âm trên $[0, s^*]$ và không dương sau $s^*$, và tích phân của nó bằng $V_+ - V_+ = 0$. Vậy
$$ \int_0^\infty s \big( R^{n-1} - G^{n-1} \big) \, ds = \int_0^\infty (s - s^*) \big( R^{n-1} - G^{n-1} \big) \, ds \le 0 , $$
vì tại mỗi $s$ hai thừa số trái dấu nhau. Trên $(-\infty, 0]$, hàm $s \mapsto \int_s^0 g^{n-1}$ liên tục và giảm, nhận giá trị $0$ tại $s = 0$ và tiến tới $\infty$ tại $-\infty$. Chọn $a'$ sao cho $\int_{a'}^0 g^{n-1} = V_-$. Vì $r \le g$ trên $[a, 0]$, ta được $a' \ge a$. Đặt $G_- = g$ trên $[a', 0]$ và $G_- = 0$ ở dưới $a'$. Bây giờ $R^{n-1} - G_-^{n-1}$ không dương trên $[a', 0]$ và không âm ở dưới $a'$, và tích phân của nó bằng $0$. Tương tự,
$$ \int_{-\infty}^0 s \big( R^{n-1} - G_-^{n-1} \big) \, ds = \int_{-\infty}^0 (s - a') \big( R^{n-1} - G_-^{n-1} \big) \, ds \le 0 . $$

*Hình nón.* Cộng hai bất đẳng thức. Với $w = g^{n-1}$ trên $[a', \gamma]$, chúng cho
$$ 0 = \int_a^b s \, v(s) \, ds \le \int_{a'}^\gamma s \, w(s) \, ds = m V , \qquad \int_{a'}^\gamma w = V_- + V_+ = V , $$
đẳng thức này định nghĩa $m$, nên $m \ge 0$. Đặt $\eta = \gamma - a'$. Phép đổi biến $\tau = \gamma - s$ và đẳng thức $w = (\rho/\gamma)^{n-1} \tau^{n-1}$ cho
$$ \gamma - m = \frac{\int_0^\eta \tau^n \, d\tau}{\int_0^\eta \tau^{n-1} \, d\tau} = \frac{n \eta}{n + 1} , \qquad \frac1V \int_m^\gamma w(s) \, ds = \Big( \frac{\gamma - m}{\eta} \Big)^n = \Big( \frac{n}{n + 1} \Big)^n . $$
Vì $m \ge 0$, ta được $\operatorname{vol}(K \cap H) = V_+ = \int_0^\gamma w \ge \int_m^\gamma w = (n/(n + 1))^n V$.
:::

Hàm $w = g^{n-1}$ là hàm thiết diện của một hình nón có đáy là một hình cầu $(n - 1)$ chiều và có đỉnh ở độ cao $\gamma$. @fig:brmk-centroid minh họa trường hợp phẳng. Nếu $r$ tuyến tính và bằng $0$ tại $b$, thì $r = g$, $b = \gamma$ và $a = a'$. Khi đó mọi bất đẳng thức của chứng minh đều là đẳng thức. @exr:brmk-grunbaum-cones chứng minh rằng dấu bằng xảy ra chỉ với các hình nón như vậy. Định lý này là của Grünbaum [@grunbaum1960, Theorem 2 and its proof in Section 3]. Chứng minh của ông cũng so sánh $K$ với một hình nón, sau khi thay mỗi thiết diện bằng một hình cầu $(n - 1)$ chiều có cùng thể tích, và ông nhận xét rằng không thể làm tốt hơn cận này [@grunbaum1960, Remark (i)].

::: figure fig:brmk-centroid {fig=g26-brmk-centroid width=0.9}
(a) Một vật thể phẳng $K$ có trọng tâm tại $0$, cùng đường thẳng $s = 0$. (b) Tam giác có các dây cung độ dài $g(s)$: phần của nó ở trên $s = 0$ có cùng diện tích với phần của $K$ ở trên $s = 0$, và phần ở dưới cũng vậy. Trọng tâm của tam giác ở độ cao $m \ge 0$, và phần ở trên $m$ chiếm $\frac49$ diện tích của nó.
:::

Chương trình tìm phần nhỏ nhất trên $720$ hướng qua trọng tâm của một đa giác. Trên $200$ đa giác ngẫu nhiên, giá trị nhỏ nhất mà nó tìm được là $0.444444447$, lớn hơn $\frac49$ một chút.

```go file=examples/G26/brunn/brunn.go region=grunbaum
// GrunbaumRatio returns the least area fraction of P on one side of a line
// through the centroid, over m directions, and the direction where it
// occurs.
func GrunbaumRatio(P []Point, m int) (float64, Point) {
    c := Centroid(P)
    total := Area(P)
    best, arg := 1.0, Point{}
    for k := 0; k < m; k++ {
        t := 2 * math.Pi * float64(k) / float64(m)
        u := Point{math.Cos(t), math.Sin(t)}
        r := Area(Clip(P, u, c.Dot(u))) / total
        if r < best {
            best, arg = r, u
        }
    }
    return best, arg
}
```

::: check chk:brmk-sections

1. Tìm $v(s)$ cho hình cầu $B$ trong $\mathbb{R}^3$ và $u = e_3$, rồi kiểm tra rằng $v^{1/2}$ là hàm lõm.
2. Tìm phần nhỏ nhất của diện tích mà một đường thẳng qua trọng tâm cắt ra từ hình vuông $[0, 1]^2$.
3. Tại sao chứng minh của @thm:brmk-grunbaum cần $r(0) > 0$?
:::
