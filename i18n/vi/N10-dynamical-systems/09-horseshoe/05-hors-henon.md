---
title: Ánh xạ Hénon
source: content/N10-dynamical-systems/09-horseshoe/05-hors-henon.md
source_hash: "ccade7d3"
translator: agent
reviewed_by: ""
---

Móng ngựa của Mục 9.1 được dựng bằng tay. Mục này tìm một móng ngựa trong một ánh xạ cho bởi một công thức bậc hai duy nhất, ánh xạ của Hénon từ @ex:hgr-henon, và chứng minh rằng nó còn tồn tại sau các thay đổi nhỏ của ánh xạ. Chứng minh là một ánh xạ co trên các dãy, và nó cho một thuật toán tìm mọi điểm tuần hoàn.

## Ánh xạ

::: definition def:hors-henon-map (Ánh xạ Hénon)
Với $a$ thực và $b \ne 0$, **ánh xạ Hénon** là
$$ H(x, y) = (1 - a x^2 + y, \ b x) , \qquad H^{-1}(x, y) = \Big( \frac{y}{b}, \ x - 1 + \frac{a y^2}{b^2} \Big) . $$ {#eq:hors-henon}
:::

Công thức cho $H^{-1}$ được kiểm tra bằng cách lấy hợp (@exr:hors-henon-inverse), nên $H$ là một vi phôi của mặt phẳng. Đạo hàm của nó có định thức $-b$ tại mọi điểm, nên $H$ nhân diện tích với $\lvert b \rvert$ và đảo hướng khi $b > 0$.

Với $a > 0$ phép đổi biến $L(x, y) = (ax, ay/b)$ cho $L \circ H = F \circ L$, với
$$ F(u, w) = (a - u^2 + b w, \ u) , \qquad F^{-1}(u, w) = \Big( w, \ \frac{u - a + w^2}{b} \Big) . $$ {#eq:hors-henon-f}
Thật vậy cả hai vế gửi $(x, y)$ tới $(a - a^2 x^2 + ay, \ ax)$. Vậy $H$ và $F$ liên hợp, và ta làm việc với $F$. Một quỹ đạo $F^k(z) = (u_k, u_{k-1})$ chính là một dãy hai phía với
$$ u_{k+1} = a - u_k^2 + b u_{k-1} \qquad (k \in \mathbb{Z}) . $$ {#eq:hors-henon-recurrence}

## Móng ngựa

Đặt $\beta = 1 + \lvert b \rvert$, cho $R > 0$ là nghiệm của $R^2 = a + \beta R$, tức $R = (\beta + \sqrt{\beta^2 + 4a})/2$, và đặt $Q = [-R, R]^2$. Nếu cả một quỹ đạo nằm trong $Q$, thì theo @eq:hors-henon-recurrence
$$ u_k^2 = a - u_{k+1} + b u_{k-1} \ge a - \beta R = m^2 , \qquad m = \sqrt{a - \beta R} , $$ {#eq:hors-floor}
khi $a > \beta R$. Vậy không quỹ đạo nào trong $Q$ đi tới gần đường thẳng $u = 0$, và dấu của $u_k$ là một mã. @fig:hors-henon-square cho thấy hình ảnh đứng sau điều này với $a = 5$ và $b = 0.3$, khi đó $R = 2.97863$ và $m = 1.06197$. Ở đó $F(Q)$ là một dải bị uốn cắt $Q$ theo hai dải nằm ngang, và $F^{-1}(Q)$ cắt nó theo hai dải thẳng đứng, như trong @fig:hors-opening.

::: figure fig:hors-henon-square {fig=n10-hors-henon-square panels=2 width=1.0}
Ánh xạ $F$ của @eq:hors-henon-f với $a = 5$ và $b = 0.3$, trên hình vuông $Q = [-R, R]^2$ với $R = 2.97863$. (a) $Q$, nét đứt, và ảnh $F(Q)$ của nó, một dải bị uốn như một parabol. (b) Các dải nằm ngang $F(Q) \cap Q$ và các dải thẳng đứng $F^{-1}(Q) \cap Q$, và $256$ điểm $z$ với $F^8(z) = z$, nằm trong bốn chỗ giao nhau.
:::

::: theorem thm:hors-henon (Một móng ngựa trong ánh xạ Hénon)
Cho $b \ne 0$ và
$$ a > \tfrac14 (5 + 2\sqrt5)\, \beta^2 . $$ {#eq:hors-threshold}
Cho $\Lambda_F$ là tập các điểm $z$ với $F^k(z) \in Q$ với mọi $k \in \mathbb{Z}$. Với $z \in \Lambda_F$ đặt $h(z)_k = 0$ nếu tọa độ thứ nhất $u_k$ của $F^k(z)$ âm và $h(z)_k = 1$ nếu nó dương. Khi đó $h$ là một phép đồng phôi từ $\Lambda_F$ lên $\Sigma_2^{\mathbb{Z}}$ với $h \circ F = \sigma \circ h$, và $\Lambda_F$ là một tập hyperbolic của $F$.
:::

::: proof
Trước hết, @eq:hors-threshold là điều kiện $m > \beta/2$. Số $a - \beta R$ tăng theo $a$, vì $dR/da = 1/(2R - \beta)$ và $R > \beta$. Tại $a = \frac14 (5 + 2\sqrt5) \beta^2$ ta được $\beta^2 + 4a = (1 + \sqrt5)^2 \beta^2$, nên $R = \frac12 (2 + \sqrt5) \beta$ và $a - \beta R = \frac14 \beta^2$. Vậy $m^2 > \frac14 \beta^2$ đúng khi @eq:hors-threshold đúng. Đặt $\theta = \beta / (2m) < 1$.

Cố định $s \in \Sigma_2^{\mathbb{Z}}$, đặt $\epsilon_k = -1$ nếu $s_k = 0$ và $\epsilon_k = 1$ nếu $s_k = 1$, và cho $X_s$ là tập các dãy thực $u$ với $\epsilon_k u_k \in [m, R]$ với mọi $k$, với khoảng cách $\lVert u - u' \rVert = \sup_k \lvert u_k - u'_k \rvert$. Nó đầy đủ. Định nghĩa
$$ T_s(u)_k = \epsilon_k \sqrt{a - u_{k+1} + b u_{k-1}} . $$ {#eq:hors-contraction}
Với $u \in X_s$ số dưới dấu căn nằm giữa $a - \beta R = m^2$ và $a + \beta R = R^2$, nên $T_s$ biến $X_s$ vào chính nó. Từ $\lvert \sqrt{A} - \sqrt{B} \rvert = \lvert A - B \rvert / (\sqrt{A} + \sqrt{B}) \le \lvert A - B \rvert / (2m)$ ta được $\lVert T_s(u) - T_s(u') \rVert \le \theta \lVert u - u' \rVert$. Theo @thm:cmap-banach, $T_s$ có đúng một điểm bất động trong $X_s$.

Một điểm bất động của $T_s$ trong $X_s$ thỏa @eq:hors-henon-recurrence, nên nó là một quỹ đạo trong $Q$ với các dấu $s$. Ngược lại, một quỹ đạo trong $Q$ với các dấu $s$ nằm trong $X_s$ theo @eq:hors-floor, và nó là một điểm bất động của $T_s$. Vậy $h$ là một song ánh. Mã của $F(z)$ là mã của $z$ bị dịch, nên $h \circ F = \sigma \circ h$. Mỗi $u_k$ là một hàm liên tục của $z$ không triệt tiêu trên $\Lambda_F$, nên mỗi $h(z)_k$ là hằng số địa phương, và $h$ liên tục. Tập $\Lambda_F = \bigcap_k F^{-k}(Q)$ đóng và bị chặn, nên compact, và $h$ là một phép đồng phôi.

Với tính hyperbolic, dùng @prop:hors-cones. Các đạo hàm là
$$ DF(u, w) = \begin{pmatrix} -2u & b \\ 1 & 0 \end{pmatrix} , \qquad DF^{-1}(u, w) = \begin{pmatrix} 0 & 1 \\ 1/b & 2w/b \end{pmatrix} . $$
Tại một điểm của $\Lambda_F$ cả $\lvert u \rvert$ và $\lvert w \rvert$ đều ít nhất là $m$. Nếu $\lvert v_2 \rvert \le \lvert v_1 \rvert$, thì $DF\,v$ có tọa độ thứ nhất với môđun ít nhất là $(2m - \lvert b \rvert) \lvert v_1 \rvert$ và tọa độ thứ hai là $v_1$. Nếu $\lvert v_1 \rvert \le \lvert v_2 \rvert$, thì $DF^{-1} v$ có tọa độ thứ nhất là $v_2$ và tọa độ thứ hai với môđun ít nhất là $(2m - 1) \lvert v_2 \rvert / \lvert b \rvert$. Cả hai thừa số đều lớn hơn $1$ vì $2m > \beta$. Vậy (U) và (S) đúng với $\mu = \min(2m - \lvert b \rvert, (2m - 1)/\lvert b \rvert) > 1$.
:::

Định lý và ngưỡng của nó là của Devaney và Nitecki [@devaney1979]. Với $a = 5$ và $b = 0.3$ ngưỡng @eq:hors-threshold là $4.00198$, và $\theta = 0.61207$, $2m - \lvert b \rvert = 1.82395$ và $(2m - 1)/\lvert b \rvert = 3.74648$. @fig:hors-cones cho thấy nón $C^u$ và ảnh của nó tại điểm bất động $p_1 = (1.91329, 1.91329)$.

::: figure fig:hors-cones {fig=n10-hors-cones panels=2 width=1.0}
Phép thử bằng nón cho $F$ tại $a = 5$, $b = 0.3$. (a) Hình vuông $Q$, các dải $m \le \lvert u \rvert \le R$ chứa $\Lambda_F$, $256$ điểm với $F^8(z) = z$, và các điểm bất động $p_0$ và $p_1$. (b) Nón $C^u = \{ \lvert v_2 \rvert \le \lvert v_1 \rvert \}$ và ảnh của nó qua $DF(p_1)$, một nón hẹp quanh đường thẳng không ổn định $E^u$.
:::

## Tính toán móng ngựa

Chứng minh là một thuật toán. Một mã tuần hoàn cho một dãy tuần hoàn, và $T_s$ tác động lên $n$ số $u_0, \ldots, u_{n-1}$ với các chỉ số đọc theo môđun $n$. Ánh xạ co hội tụ với tốc độ $\theta$, và sau đó vài bước của phương pháp Newton đạt độ chính xác đầy đủ.

::: algorithm alg:hors-periodic (Điểm tuần hoàn có một mã cho trước)
1. Kiểm tra @eq:hors-threshold, và đặt $u_k = \epsilon_k R$ với $k = 0, \ldots, n - 1$.
2. Lặp lại sáu mươi lần: thay $u$ bằng $T_s(u)$ của @eq:hors-contraction, với các chỉ số theo môđun $n$.
3. Thực hiện ba bước của phương pháp Newton cho $G(u)_k = u_{k+1} - a + u_k^2 - b u_{k-1}$, có ma trận Jacobi với $2 u_k$ trên đường chéo, $1$ tại vị trí $(k, k + 1)$ và $-b$ tại $(k, k - 1)$.
4. Trả về quỹ đạo, có các điểm là $(u_k, u_{k-1})$, và giá trị lớn nhất của $\lvert G(u)_k \rvert$.

```go file=examples/N10/horseshoe/horseshoe.go region=periodic
u := make([]float64, n)
sign := func(k int) float64 {
    if w[k] == 0 {
        return -1
    }
    return 1
}
for k := range u {
    u[k] = sign(k) * Radius(a, b)
}
// the contraction T(u)_k = s_k sqrt(a - u_{k+1} + b u_{k-1})
for it := 0; it < 60; it++ {
    v := make([]float64, n)
    for k := range v {
        v[k] = sign(k) * math.Sqrt(a-u[(k+1)%n]+b*u[(k+n-1)%n])
    }
    u = v
}
// Newton's method on G(u)_k = u_{k+1} - a + u_k^2 - b u_{k-1}
for it := 0; it < 3; it++ {
    du := newton(a, b, u)
    for k := range u {
        u[k] -= du[k]
    }
}
```
:::

Với $a = 5$ và $b = 0.3$, các mã $0$ và $1$ cho các điểm bất động với $u = -2.61329$ và $u = 1.91329$, các nghiệm của $u^2 + (1 - b) u - a = 0$. Mã $01$ cho quỹ đạo có chu kỳ $2$ với $u_0 = -1.80232$ và $u_1 = 2.50232$, và $001$ cho $(-2.65265, -1.22687, 2.69900)$. Mọi phần dư đều nhỏ hơn $10^{-15}$. Chạy qua tất cả $2^n$ mã, chương trình tìm được $2^n$ điểm phân biệt với $F^n(z) = z$ với mỗi $n \le 12$, như @prop:symb-two-sided dự đoán.

Thuật toán thứ hai tìm chính $\Lambda_F$, sai khác một dung sai, bằng cách cắt $Q$ thành các hộp và theo dõi mỗi hộp tới và lùi.

::: algorithm alg:hors-henon (Các hộp còn sống sót)
1. Bắt đầu với hộp $Q$.
2. Biến một hộp tới và lùi $n$ lần bằng số học khoảng, dùng @eq:hors-henon-f với mỗi phép toán được thay bằng giá trị của nó trên các khoảng. Nếu một ảnh nào đó không cắt $Q$, bỏ hộp đi.
3. Ghi lại các dấu của các tọa độ thứ nhất của các ảnh làm mã $s_{-n} \ldots s_{n-1}$, với một dấu đánh dấu ở chỗ một khoảng chứa $0$.
4. Nếu hộp lớn hơn dung sai, cắt nó làm đôi theo cạnh dài hơn và trở lại bước 2 với mỗi nửa. Làm như vậy cả khi mã của hộp có một dấu đánh dấu và hộp lớn hơn một phần sáu mươi tư của dung sai. Nếu không, xuất nó ra.

```go file=examples/N10/horseshoe/horseshoe.go region=boxes
var visit func(B Box)
visit = func(B Box) {
    c := make([]int, 2*n)
    for _, back := range []bool{false, true} {
        C := B
        for k := 0; k <= n; k++ {
            if k > 0 {
                C = image(a, b, C, back)
            }
            if !meets(C, r) {
                return
            }
            i := n + k
            if back {
                i = n - k
            }
            if i >= 0 && i < 2*n {
                c[i] = signOf(C.U)
            }
        }
    }
    side := math.Max(B.U.Hi-B.U.Lo, B.W.Hi-B.W.Lo)
    if side <= tol && (decided(c) || side <= tol/64) {
        out, codes = append(out, B), append(codes, c)
        return
    }
    if B.U.Hi-B.U.Lo >= B.W.Hi-B.W.Lo {
        mid := (B.U.Lo + B.U.Hi) / 2
        visit(Box{Interval{B.U.Lo, mid}, B.W})
        visit(Box{Interval{mid, B.U.Hi}, B.W})
    } else {
        mid := (B.W.Lo + B.W.Hi) / 2
        visit(Box{B.U, Interval{B.W.Lo, mid}})
        visit(Box{B.U, Interval{mid, B.W.Hi}})
    }
}
visit(Box{Interval{-r, r}, Interval{-r, r}})
```
:::

Với $a = 5$, $b = 0.3$ và dung sai $0.01$, chương trình giữ $74847$ hộp với $n = 1$, mang $4$ mã có độ dài $2$. Nó giữ $6433$ hộp với $n = 2$ với đủ $16$ mã, và $1755$ hộp với $n = 3$ với đủ $64$ mã. Không hộp nào bị bỏ lại chưa quyết định. Chương trình làm tròn tới giá trị gần nhất, nên đây là một phép kiểm tra số, không phải một chứng minh; làm tròn ra ngoài sẽ biến nó thành một chứng minh.

## Sự tồn tại tiếp

::: theorem thm:hors-persistence (Móng ngựa còn tồn tại)
Cho $a$ thỏa @eq:hors-threshold và cho $\varphi \colon \mathbb{R}^2 \to \mathbb{R}$ là $C^1$ với $\lvert \varphi \rvert \le \varepsilon$ và $\lvert \partial_u \varphi \rvert + \lvert \partial_w \varphi \rvert \le \varepsilon$ ở mọi nơi. Đặt $G(u, w) = (a - u^2 + b w + \varphi(u, w), \ u)$. Nếu $\varepsilon$ đủ nhỏ, có một tập compact $\Lambda_G$ mà trên đó $G$ liên hợp với phép dịch hai phía, qua các dấu của các tọa độ thứ nhất. Vậy $G$ trên $\Lambda_G$ liên hợp với $F$ trên $\Lambda_F$.
:::

::: proof
Đặt $R'^2 = a + \beta R' + \varepsilon$ và $m'^2 = a - \beta R' - \varepsilon$. Với $\varepsilon$ nhỏ ta vẫn có $\varepsilon < \lvert b \rvert$ và $\theta' = (\beta + \varepsilon)/(2m') < 1$, vì cả hai đúng tại $\varepsilon = 0$. Ánh xạ $G$ là đơn ánh: $G(u, w)$ cho $u$, và sau đó cho $b w + \varphi(u, w)$, là hàm đơn điệu ngặt theo $w$ vì $\lvert \partial_w \varphi \rvert < \lvert b \rvert$. Đặt $Q' = [-R', R']^2$ và cho $\Lambda_G$ là tập các điểm có quỹ đạo ở lại trong $Q'$. Lặp lại chứng minh của @thm:hors-henon với
$$ T_s(u)_k = \epsilon_k \sqrt{a - u_{k+1} + b u_{k-1} + \varphi(u_k, u_{k-1})} . $$
Số dưới dấu căn nằm trong $[m'^2, R'^2]$, và cận trên các đạo hàm của $\varphi$ thêm vào sự thay đổi của nó nhiều nhất là $\varepsilon \lVert u - u' \rVert$, nên $T_s$ là một ánh xạ co với hằng số $\theta'$.
:::

Chứng minh cũng cho biết các điểm mới ở đâu. Nếu $u$ và $u'$ là các điểm bất động của hai ánh xạ $T_s$, thì $\lVert u - u' \rVert \le \lVert T'_s(u) - T_s(u) \rVert / (1 - \theta')$, là số nhỏ cùng với $\varepsilon$, nên phép liên hợp dời mỗi điểm một lượng nhỏ.

## Tập hút tại $a = 1.4$

Hénon chọn $a = 1.4$ và $b = 0.3$, thấp hơn rất nhiều so với ngưỡng @eq:hors-threshold, là $4.0020$ với $b = 0.3$ [@henon1976]. Ông muốn có một mô hình đơn giản của ánh xạ Poincaré của hệ Lorenz (@eq:dep-lorenz). @fig:hors-henon-attractor cho thấy điều ông tìm được. Ông cho một tứ giác $Q$ mà $H$ biến vào chính nó, nên $H^n(Q)$ là một dãy lồng nhau các tập compact. Vì $H$ nhân diện tích với $0.3$, tập $A = \bigcap_n H^n(Q)$ có diện tích $0$, và mọi quỹ đạo bắt đầu trong $Q$ đều tiến tới $A$. Khi phóng to, $A$ trông giống một tập Cantor các đường cong, dấu vết của sự gập đã thấy trong móng ngựa.

::: figure fig:hors-henon-attractor {fig=n10-hors-henon-attractor panels=2 width=1.0}
Ánh xạ Hénon tại $a = 1.4$ và $b = 0.3$. (a) Tứ giác $Q$ của Hénon, nét đứt, ảnh $H(Q)$ của nó, tô bóng, và tập hút, vẽ từ $300000$ điểm của một quỹ đạo, đậm hơn ở nơi quỹ đạo đến thường hơn. (b) Hộp $[0.60, 0.66] \times [0.17, 0.195]$ phóng to, từ bốn triệu điểm: các đường cong đi thành các nhóm một, hai và ba, và điểm bất động yên ngựa $p = (0.6314, 0.1894)$ của @ex:hgr-henon nằm trên một trong số chúng.
:::

Các hình vẽ không chứng minh rằng $A$ là hỗn loạn. Chưa có chứng minh nào cho thấy các quỹ đạo tại các giá trị này không dừng lại trên một quỹ đạo tuần hoàn có chu kỳ dài, quá dài để máy tính có thể thấy. Chương 10 trở lại với tập hút này bằng các số mũ Lyapunov.

::: check chk:hors-henon
1. Kiểm tra $L \circ H = F \circ L$ tại điểm $(x, y) = (1, 1)$ với $a = 2$ và $b = \frac12$.
2. Với $b = 0.3$, tính $\beta$, ngưỡng @eq:hors-threshold, và $R$ và $m$ tại $a = 6$.
3. Tại sao chứng minh của @thm:hors-henon không đúng với $a = 4$ và $b = 0.3$?
:::
