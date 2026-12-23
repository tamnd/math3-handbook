---
title: "Một ống có thể dày đến mức nào?"
source: content/G9-differential-topology/05-tubular-neighbourhoods/09-tubn-computing.md
source_hash: "d35cc8cd"
translator: agent
reviewed_by: ""
---

@thm:tubn-tubular cho một ống, và không nói ống đó dày bao nhiêu. Với một đa tạp con compact của $\mathbb{R}^n$ có một độ dày lớn nhất. Đó là một số mà ta tính được, và một chương trình có thể chặn số đó từ một tập hữu hạn các điểm.

## Tầm với

Cho $S \subset \mathbb{R}^n$ là một đa tạp con compact không có biên, khác rỗng. Gọi $d(y)$ là khoảng cách từ $y$ đến $S$, và gọi $U_r$ là tập các điểm $y$ với $d(y) < r$. Mỗi $y$ có một điểm gần nhất $z \in S$, vì $S$ compact. Khi đó $y - z$ trực giao với $T_zS$, vì $z$ là một điểm tới hạn của khoảng cách đến $y$ trên $S$. Một điểm $y$ có thể có nhiều điểm gần nhất: mọi điểm của một đường tròn đều là điểm gần nhất của tâm đường tròn đó.

**Tầm với của đa tạp con** $S$ (reach) là cận trên đúng $\tau$ của các số $r > 0$ sao cho mỗi điểm của $U_r$ chỉ có một điểm gần nhất trong $S$. Với một tập gồm một điểm, $\tau = \infty$. Đặt
$$ E(z, v) = z + v , \qquad N_r = \{ (z, v) : z \in S, \ v \perp T_zS, \ |v| < r \} . $$ {#eq:tubn-normal-discs}

Với hai điểm khác nhau $x$ và $y$ của $S$, gọi $d(y - x, T_xS)$ là độ dài của phần của $y - x$ trực giao với $T_xS$. Đặt
$$ \varrho(x, y) = \frac{|y - x|^2}{2 \, d(y - x, T_xS)} , $$ {#eq:tubn-federer}
và $\varrho(x, y) = \infty$ nếu mẫu số bằng $0$. Số này có ý nghĩa trong mặt phẳng chứa $x$, $y$ và phần pháp của $y - x$. Nó là bán kính của đường tròn đi qua $y$ và tiếp xúc với $T_xS$ tại $x$.

::: theorem thm:tubn-reach (Tầm với) {lean="none: Mathlib không có tầm với của một tập"}
Cho $S \subset \mathbb{R}^n$ compact, khác rỗng và không có biên, với tầm với $\tau$.

1. $\tau > 0$.
2. Ánh xạ $E \colon N_\tau \to U_\tau$ là một vi phôi.
3. Không có $r > \tau$ nào mà $E$ là đơn ánh trên $N_r$. Vậy $\tau$ là bán kính không đổi lớn nhất của một ống tạo bởi các đĩa pháp.
4. $\tau$ là cận dưới đúng của $\varrho(x, y)$ lấy theo mọi cặp điểm khác nhau của $S$. Đây là một công thức của Federer [@federer1959].
:::

::: proof
*Phần 1.* Theo @thm:vbd-tubular, $E$ là đơn ánh trên $N_\varepsilon$ với một $\varepsilon > 0$ nào đó. Nếu $z$ và $z'$ là các điểm gần nhất của $y$ và $d(y) < \varepsilon$ thì $E(z, y - z) = E(z', y - z')$, nên $z = z'$. Do đó $\tau \geq \varepsilon$.

*Phần 2.* Với $w \in U_\tau$, gọi $\pi(w)$ là điểm gần nhất. Ánh xạ $\pi$ liên tục: nếu $w_j \to w$ thì mỗi điểm giới hạn của dãy $\pi(w_j)$ trong tập compact $S$ là một điểm gần nhất của $w$, nên điểm đó là $\pi(w)$. Ánh xạ $G(w) = (\pi(w), w - \pi(w))$ từ $U_\tau$ đến $N_\tau$ liên tục, với $E \circ G = \mathrm{id}$. Vậy nó là đơn ánh, và vì cả hai phía là các đa tạp có số chiều $n$, nó là ánh xạ mở (@thm:exc-invariance-domain).

$G$ là toàn ánh. Lấy $z \in S$, và cho $u$ là một vectơ đơn vị trực giao với $T_zS$. Gọi $T$ là tập các $t \in [0, \tau)$ với $(z, tu) \in G(U_\tau)$. Tập này chứa $0$, và nó mở. Nó cũng đóng trong $[0, \tau)$. Để thấy điều này, cho $t_j \to t$ với $t_j \in T$. Khi đó $|z + t_ju - s| \geq t_j$ với mọi $s \in S$, nên $|z + tu - s| \geq t$. Do đó $z$ là một điểm gần nhất của $z + tu$, và là điểm duy nhất vì $t < \tau$. Vậy $T = [0, \tau)$. Như thế $G$ là song ánh, và $E$ là ánh xạ ngược của nó.

Vi phân của $E$ khả nghịch. Cho $a \mapsto x(a)$ là một tham số hóa địa phương của $S$ với $x(\mathbf{0}) = z$, và cho $(z, v) \in N_\tau$. Hàm $a \mapsto |z + v - x(a)|^2$ có một cực tiểu tại $\mathbf{0}$, nên ma trận các đạo hàm cấp hai của nó tại đó là nửa xác định dương:
$$ g_{ij} - \langle x_{ij}, v \rangle \geq 0 , \qquad g_{ij} = \langle x_i, x_j \rangle . $$ {#eq:tubn-focal}
Ở đây các chỉ số là các đạo hàm riêng tại $\mathbf{0}$. Điều này đúng với mọi vectơ pháp tuyến có độ dài nhỏ hơn $\tau$, nên cũng đúng với $\lambda v$ với một $\lambda > 1$ nào đó. Ma trận ứng với $v$ bằng $(1 - \frac1\lambda) \, g$ cộng với $\frac1\lambda$ lần ma trận ứng với $\lambda v$, nên nó xác định dương. Cho $n_1(a), n_2(a), \dots$ là một cơ sở của không gian pháp tại $x(a)$ phụ thuộc trơn vào $a$, và dùng các tọa độ $(a, c)$ với $E = x(a) + \sum c_k n_k(a)$. Các đạo hàm theo các hướng $c_k$ sinh ra không gian pháp. Tích vô hướng của đạo hàm theo hướng $a_i$ với $x_j$ là
$$ g_{ij} + \sum_k c_k \langle \partial_i n_k, x_j \rangle = g_{ij} - \langle v, x_{ij} \rangle , $$ {#eq:tubn-focal-differential}
vì $\langle n_k, x_j \rangle = 0$ với mọi $a$. Ma trận này khả nghịch, nên $dE$ khả nghịch tại $(z, v)$. Do đó $E$ là một vi phôi.

*Phần 3.* Nếu $r > \tau$ thì có một điểm $w \in U_r$ với hai điểm gần nhất $z$ và $z'$. Khi đó $E(z, w - z) = E(z', w - z')$.

*Phần 4.* Cho $x \neq y$ và $\varrho = \varrho(x, y) < \infty$. Gọi $u$ là vectơ đơn vị theo hướng của phần pháp của $y - x$, và đặt $a = \langle y - x, u \rangle = d(y - x, T_xS)$. Với $t > 0$,
$$ |x + tu - y|^2 = t^2 - 2ta + |y - x|^2 , $$ {#eq:tubn-ball}
và số này nhỏ hơn $t^2$ khi và chỉ khi $t > \varrho$. Vậy với $t > \varrho$, điểm $x$ không phải là điểm gần nhất của $x + tu$. Nếu $\varrho < \tau$, hãy lấy $t$ ở giữa hai số này: điều này mâu thuẫn với phần 2, theo đó $x = \pi(x + tu)$. Vậy $\tau \leq \varrho(x, y)$ với mọi cặp.

Bây giờ cho $r > \tau$. Có một điểm $w$ với $d(w) < r$ và có hai điểm gần nhất $x$ và $y$. Đặt $v = w - x$. Đây là một vectơ pháp tuyến của $S$ tại $x$, và $|v| = |w - y| = d(w) > 0$. Vậy $|y - x|^2 = 2 \langle y - x, v \rangle \leq 2 \, d(w) \, d(y - x, T_xS)$, và $\varrho(x, y) \leq d(w) < r$. Do đó cận dưới đúng không vượt quá $\tau$.
:::

## Độ cong và chỗ thắt

Có hai điều giới hạn một ống: $S$ có thể cong quá nhiều tại một điểm, hoặc hai phần của $S$ có thể đến gần nhau. @fig:tubn-reach cho thấy cả hai trên một elip.

::: figure fig:tubn-reach {fig=g9-tubn-reach width=0.95}
Elip với các bán trục $2$ và $1$. (a) Các đoạn pháp tuyến có độ dài $1/2$. Chúng không gặp nhau, và chỉ có hai đoạn trên trục dài chạm đến giới hạn. (b) Các pháp tuyến dài hơn của các điểm ở gần đầu của trục dài: các pháp tuyến kề nhau gặp nhau ở khoảng cách khoảng $1/2$. (c) Trục ngắn là một chỗ thắt, và các pháp tuyến ở hai đầu của nó gặp nhau ở khoảng cách $1$.
:::

Giả sử $\dim S \geq 1$. Với một vectơ đơn vị $e \in T_zS$, hãy lấy một đường cong $\gamma$ trong $S$ với $\gamma(0) = z$ và $\gamma'(0) = e$, và gọi $k_z(e)$ là phần của $\gamma''(0)$ trực giao với $T_zS$. Trong một tham số hóa địa phương với $e = \sum e_i x_i$, đó là phần pháp của $\sum e_ie_j x_{ij}$, nên nó không phụ thuộc vào $\gamma$. Gọi $\kappa$ là giá trị lớn nhất của $|k_z(e)|$ lấy theo mọi $z$ và $e$. Với một đường cong, đó là độ cong lớn nhất. Một *chỗ thắt* là một đoạn thẳng nối hai điểm khác nhau của $S$ và trực giao với $S$ ở cả hai đầu. Hai điểm có khoảng cách lớn nhất cho một chỗ thắt. Gọi $\beta$ là cận dưới đúng của độ dài các chỗ thắt.

::: proposition prop:tubn-bottleneck (Tầm với, độ cong và chỗ thắt) {lean="none: Mathlib không có tầm với của một tập"}
Cho $S \subset \mathbb{R}^n$ compact không có biên, với $\dim S \geq 1$. Khi đó $\kappa > 0$, $\beta > 0$, và
$$ \tau = \min \Bigl( \frac{1}{\kappa}, \ \frac{\beta}{2} \Bigr) . $$ {#eq:tubn-reach-formula}
:::

::: proof
*Độ cong không bằng không.* Cho $z$ là một điểm của $S$ có $|z|$ lớn nhất. Điểm này khác $\mathbf{0}$, vì $S$ có nhiều hơn một điểm. Với một đường cong $\gamma$ như trên, hàm $|\gamma(s)|^2$ có một cực đại tại $s = 0$. Vậy đạo hàm cấp một $2\langle e, z \rangle$ của nó bằng $0$ với mọi $e$, và vectơ $z$ là vectơ pháp tuyến của $S$ tại điểm $z$. Đạo hàm cấp hai cho $2 + 2\langle k_z(e), z \rangle \leq 0$. Do đó $|k_z(e)| \geq 1/|z|$, và $\kappa > 0$.

*Tầm với không lớn hơn.* Với một chỗ thắt có các đầu $x$ và $y$, vectơ $y - x$ là vectơ pháp tuyến tại $x$, nên $\varrho(x, y) = |y - x|/2$, và $\tau \leq \beta/2$. Cho $\gamma$ là một đường cong trong $S$ như trên. Khi đó $|\gamma(s) - z|^2 = s^2 + O(s^3)$, và khoảng cách từ $\gamma(s) - z$ đến $T_zS$ là $\frac12 s^2 |k_z(e)| + O(s^3)$. Vậy $\varrho(z, \gamma(s))$ tiến tới $1/|k_z(e)|$ khi $s \to 0$, và $\tau \leq 1/\kappa$. Nói riêng, $\beta > 0$.

*Một dãy cực tiểu hóa.* Cho $(x_j, y_j)$ là các cặp với $\varrho(x_j, y_j) \to \tau$. Do tính compact, ta có thể giả sử $x_j \to x$ và $y_j \to y$.

*Trường hợp $x = y$.* Ở gần $x$, hãy viết $S$ thành một đồ thị trên mỗi không gian tiếp xúc $T_{x'}S$ của nó: các điểm là $x' + w + \phi_{x'}(w)$ với $w \in T_{x'}S$. Công thức Taylor cho $|\phi_{x'}(w)| \leq \frac12 \kappa |w|^2 + c|w|^3$, với cùng một hằng số $c$ cho mọi $x'$ ở gần $x$. Vậy
$$ \varrho(x_j, y_j) \geq \frac{|w_j|^2}{\kappa |w_j|^2 + 2c|w_j|^3} . $$ {#eq:tubn-near-diagonal}
Do đó $\tau \geq 1/\kappa$.

*Trường hợp $x \neq y$.* Khi đó $\varrho(x, y) = \tau$, vì $\varrho$ liên tục ở nơi mẫu số của nó khác $0$, và các mẫu số không tiến gần đến $0$. Lấy $u$ như trong @eq:tubn-ball, và đặt $w = x + \tau u$. Theo công thức đó, $|w - y| = \tau = |w - x|$, và theo phần 2 của @thm:tubn-reach cùng với tính liên tục, $d(w) = \tau$. Vậy $x$ và $y$ là các điểm gần nhất của $w$, và $w - x$ cùng với $w - y$ là các vectơ pháp tuyến của $S$.

Nếu $\tau \geq 1/\kappa$ thì chứng minh xong. Nếu không, ma trận @eq:tubn-focal xác định dương với mọi vectơ pháp tuyến có độ dài $\tau$, vì $|\langle k_z(e), v \rangle| \leq \kappa\tau < 1$ với các vectơ đơn vị $e$. Vậy $E$ là một vi phôi địa phương tại $(x, w - x)$ và tại $(y, w - y)$. Có các ánh xạ trơn $x(w')$ và $y(w')$ vào $S$ với $w'$ ở gần $w$, sao cho $w' - x(w')$ là vectơ pháp tuyến của $S$ tại $x(w')$, và điều tương tự đúng với $y$. Tại $w$, các độ dài $d_x$ và $d_y$ của các vectơ pháp tuyến này có các gradient
$$ g_x = \frac{w - x}{\tau} , \qquad g_y = \frac{w - y}{\tau} , $$ {#eq:tubn-two-gradients}
vì các đạo hàm của $x(w')$ và $y(w')$ trực giao với các vectơ pháp tuyến. Giả sử $g_x + g_y \neq \mathbf{0}$. Theo hướng $-(g_x + g_y)$, cả hai hàm có đạo hàm $-(1 + \langle g_x, g_y \rangle) < 0$. Vậy có một điểm $w'$ ở gần $w$ với $d_x(w') < \tau$ và $d_y(w') < \tau$. Điểm này có hai nghịch ảnh $(x(w'), w' - x(w'))$ và $(y(w'), w' - y(w'))$ trong $N_\tau$, và điều này mâu thuẫn với phần 2 của @thm:tubn-reach. Do đó $g_x = -g_y$. Điểm $w$ là trung điểm của $x$ và $y$, đoạn thẳng nối $x$ với $y$ là một chỗ thắt, và độ dài của nó là $2\tau$. Vậy $\tau \geq \beta/2$.
:::

::: example ex:tubn-ellipse (Elip)
Cho $S$ là elip $x(\theta) = (2 \cos \theta, \sin \theta)$. Độ cong của nó là
$$ \kappa(\theta) = \frac{2}{(4 \sin^2 \theta + \cos^2 \theta)^{3/2}} . $$ {#eq:tubn-ellipse-curvature}
Độ cong lớn nhất tại các đầu $(\pm 2, 0)$ của trục dài, với giá trị $2$. Tại hai đầu của một chỗ thắt, các tiếp tuyến song song, nên hai đầu là hai điểm đối nhau $P$ và $-P$, và pháp tuyến tại $P$ đi qua tâm. Điều này chỉ xảy ra trên các trục. Các chỗ thắt có độ dài $4$ và $2$, nên $\beta/2 = 1$. Do đó $\tau = \min(\frac12, 1) = \frac12$. Yếu tố quyết định là chỗ cong, không phải trục ngắn.
:::

::: example ex:tubn-torus-reach (Mặt xuyến)
Cho $S$ là mặt xuyến gồm các điểm cách một đường tròn bán kính $2$ một khoảng bằng $1$. Tại góc $\varphi$ của đường tròn nhỏ, hai độ cong chính là $1$ và $\cos \varphi / (2 + \cos \varphi)$, sai khác dấu. Vậy $\kappa = 1$. Pháp tuyến tại một điểm $x$ đi qua tâm của đường tròn nhỏ chứa $x$, và nằm trong mặt phẳng chứa $x$ và trục của mặt xuyến. Vậy cả hai đầu của một chỗ thắt nằm trong cùng một mặt phẳng chứa trục. Trong mặt phẳng này, $S$ gồm hai đường tròn bán kính $1$ có khoảng cách giữa hai tâm bằng $4$. Các đoạn thẳng trực giao ở cả hai đầu là các đường kính của hai đường tròn, có độ dài $2$, và các đoạn trên đường thẳng nối hai tâm, có các độ dài $2$, $4$ và $6$. Vậy $\beta = 2$. Do đó $\tau = \min(1, 1) = 1$. Trên mặt xuyến này, độ cong, phần thân mỏng và lỗ hẹp cho cùng một giới hạn.
:::

## Một cận từ một mẫu

Giả sử ta biết hữu hạn điểm của $S$ và các không gian tiếp xúc tại đó. Theo phần 4 của @thm:tubn-reach, mỗi cặp điểm cho một cận trên của tầm với.

::: algorithm alg:tubn-reach (Cận trên của tầm với)
Đầu vào: các điểm $x_1, \dots, x_m$ của $S$ với các cơ sở trực chuẩn của các không gian tiếp xúc $T_{x_i}S$.

1. Với mỗi cặp có thứ tự $(i, j)$ với $i \neq j$, tính $w = x_j - x_i$ và phần pháp $w^\perp$, tức là $w$ trừ đi hình chiếu của nó lên $T_{x_i}S$.
2. Đặt $\varrho_{ij} = |w|^2 / (2|w^\perp|)$, hoặc $\infty$ nếu $w^\perp = \mathbf{0}$.

Đầu ra: số $\varrho_{ij}$ nhỏ nhất, và một cặp mà tại đó số này đạt được.
:::

Khối lượng tính toán tỉ lệ với $m^2$. Kết quả không bao giờ nhỏ hơn $\tau$, sai khác các sai số làm tròn. Nếu các mẫu trở nên trù mật trong $S$ thì các kết quả hội tụ đến $\tau$: với $\varepsilon > 0$ có một cặp với $\varrho(x, y) < \tau + \varepsilon$, và các điểm mẫu ở gần $x$ và $y$ cho gần như cùng một giá trị. Không có mẫu hữu hạn nào cho một cận dưới, vì $S$ có thể có một chỗ cong gắt giữa hai điểm mẫu. Các không gian tiếp xúc phải chính xác. Nếu chúng được ước lượng từ các điểm thì kết quả có thể nhỏ hơn $\tau$.

```go file=examples/G9/tubes/reach.go region=reach
// Sample is a point of a submanifold with an orthonormal basis of the
// tangent space at this point.
type Sample struct {
    Point   Vec
    Tangent []Vec
}

// Federer returns |y - x|^2 / (2 d), where d is the distance from y - x to
// the tangent space at the point x of p.
func Federer(p Sample, y Vec) float64 {
    w := y.Sub(p.Point)
    normal := w
    for _, e := range p.Tangent {
        normal = normal.Add(-w.Dot(e), e)
    }
    return w.Dot(w) / (2 * normal.Norm())
}

// Reach returns the smallest quotient over all ordered pairs, and the pair.
func Reach(s []Sample) (tau float64, i, j int) {
    tau = math.Inf(1)
    for k, p := range s {
        for l, q := range s {
            if k == l {
                continue
            }
            if r := Federer(p, q.Point); r < tau {
                tau, i, j = r, k, l
            }
        }
    }
    return tau, i, j
}
```

Với $2000$ điểm trên elip của @ex:tubn-ellipse ứng với các bước $\theta$ bằng nhau, chương trình tìm được $0.5000037$, tại các điểm $0$ và $1$. Ta có thể kiểm tra số này bằng tay. Điểm $(2, 0)$ và điểm $x(\theta)$ cho
$$ \varrho = \frac{4(1 - \cos \theta)^2 + \sin^2 \theta}{4(1 - \cos \theta)} = \frac12 + \frac34 (1 - \cos \theta) , $$ {#eq:tubn-ellipse-pair}
và với bước đầu tiên $\theta = \pi/1000$, giá trị này là $0.5000037$. Với $1800$ điểm trên mặt xuyến, kết quả là $1$ sai khác các sai số làm tròn, vì mẫu chứa các điểm đối nhau của các đường tròn nhỏ.

## Một phép đẳng luân của không gian bao quanh bằng số

Chứng minh của @thm:tubn-isotopy-extension cũng là một phương pháp. Hãy lấy một đường tròn trong mặt phẳng với tâm $c(t)$ và bán kính $\rho(t)$. Phép đẳng luân là $F_t(u) = c(t) + \rho(t)u$ với $|u| = 1$. Vận tốc của nó tại điểm $y = F_t(u)$ là $c'(t) + \rho'(t)u$, và công thức này mở rộng được ra mặt phẳng:
$$ V_t(y) = \eta\Bigl( \frac{|y - c(t)|}{\rho(t)} \Bigr) \Bigl( c'(t) + \frac{\rho'(t)}{\rho(t)} \, (y - c(t)) \Bigr) . $$ {#eq:tubn-circle-field}
Ở đây $\eta$ là một hàm trơn bằng $1$ ở gần $1$ và bằng $0$ ở ngoài $[\frac12, \frac32]$.

::: algorithm alg:tubn-flow (Phép đẳng luân của không gian bao quanh bằng tích phân số)
Đầu vào: một phép đẳng luân $F_t$ của $S$ trong $\mathbb{R}^n$, một trường $V_t$ có giá compact mở rộng vận tốc của nó, một điểm $y$, số bước $N$.

1. Đặt $y_0 = y$ và $\Delta = 1/N$.
2. Với $j = 0, \dots, N - 1$, tính $y_{j+1}$ từ $y_j$ bằng một bước có độ dài $\Delta$ của phương pháp Runge-Kutta cho $y' = V_t(y)$ tại thời điểm $t = j\Delta$.

Đầu ra: $y_N$, một xấp xỉ của $\Phi_1(y)$. Cùng các bước đó với $-\Delta$ và thời gian đi từ $1$ đến $0$ cho một xấp xỉ của $\Phi_1^{-1}(y)$.
:::

```go file=examples/G9/tubes/flow.go region=flow
// Field is the velocity of the moving circle, extended to the plane. The
// extension is the scaling around the centre near the circle, and it is zero
// at the distances from the centre outside [r/2, 3r/2].
func (m Moving) Field(y Vec, t float64) Vec {
    c, dc := m.Centre(t)
    r, dr := m.Radius(t)
    w := y.Sub(c)
    cut := 1 - step(4*math.Abs(w.Norm()/r-1)-1)
    return Vec{}.Add(cut, dc.Add(dr/r, w))
}

// Flow moves the point y from the time a to the time b with n steps of the
// method of Runge and Kutta. Its inverse is the flow from b to a.
func (m Moving) Flow(y Vec, a, b float64, n int) Vec {
    h := (b - a) / float64(n)
    for i := 0; i < n; i++ {
        t := a + float64(i)*h
        k1 := m.Field(y, t)
        k2 := m.Field(y.Add(h/2, k1), t+h/2)
        k3 := m.Field(y.Add(h/2, k2), t+h/2)
        k4 := m.Field(y.Add(h, k3), t+h)
        y = y.Add(h/6, k1).Add(h/3, k2).Add(h/3, k3).Add(h/6, k4)
    }
    return y
}
```

Cho $c(t) = (3t, t)$ và $\rho(t) = 1 - t/2$. Đường tròn đơn vị quanh gốc tọa độ di chuyển đến đường tròn bán kính $\frac12$ quanh $(3, 1)$. Giá của $V_t$ nằm trong đĩa bán kính $\frac32 \rho(t)$ quanh $c(t)$, nên các điểm của giá có chuẩn không vượt quá $\sqrt{10} \, t + \frac32 - \frac34 t$. Cận này lớn nhất khi $t = 1$, với giá trị $\sqrt{10} + \frac34 < 4$. Vậy mọi trường đều có giá nằm trong đĩa bán kính $4$ quanh gốc tọa độ. Chương trình di chuyển $100$ điểm của đường tròn với $100$ bước. Sai số lớn nhất ở cuối là $2.5 \cdot 10^{-14}$. Nó cũng di chuyển một lưới của hình vuông $[-5, 5]^2$ với khoảng cách $0.1$. Có $5188$ điểm lưới nằm ngoài đĩa này, và chúng hoàn toàn không di chuyển. Ánh xạ ngược thời gian đưa mọi điểm lưới trở lại, với $200$ bước và sai số không vượt quá $2.4 \cdot 10^{-7}$. Vậy chương trình cho thấy điều mà định lý nói: một vi phôi của cả mặt phẳng đưa đường tròn thứ nhất đến đường tròn thứ hai, và ở xa không có gì xảy ra.

::: check chk:tubn-computing
1. Tầm với của mặt cầu bán kính $r$ trong $\mathbb{R}^n$ là bao nhiêu? Hãy tính $\varrho(x, y)$ với mọi cặp.
2. Tầm với của hợp của hai đường tròn bán kính $1$ trong một mặt phẳng, với khoảng cách $3$ giữa hai tâm, là bao nhiêu?
3. Một chương trình nhận $10$ điểm của một đường cong với các tiếp tuyến chính xác và in ra $0.7$. Bạn biết gì về tầm với?
4. Trong @prop:tubn-bottleneck, số nào trong hai số xác định tầm với của elip có các bán trục $a > b$?
:::
