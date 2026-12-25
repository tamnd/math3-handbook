---
title: Chỉ số của một đường cong
source: content/N5-complex-analysis/03-cauchy-theorem/06-cint-index.md
source_hash: "b3fedf39"
translator: agent
reviewed_by: ""
---

Tích phân của $1/(z - a)$ dọc một đường cong đóng bằng $2\pi i$ nhân một số nguyên. Số nguyên này đếm số lần đường cong quay quanh $a$, và nó là [[winding-number|số vòng quấn]] của N2, Chương 12. Trong giải tích phức nó được gọi là chỉ số.

## Định nghĩa

::: definition def:cint-index (Chỉ số của một đường cong đóng)
Cho $\gamma$ là một đường cong đóng trơn từng khúc, và cho $a \in \mathbb{C} \setminus \gamma^*$. **Chỉ số của đường cong đóng** $\gamma$ đối với $a$ là
$$ n(\gamma, a) = \frac{1}{2\pi i} \oint_\gamma \frac{dz}{z - a} . $$ {#eq:cint-index}
:::

::: lean def:cint-index
:::

Theo @prop:cint-circle-powers, $n(C(a, r), a) = 1$. Đường cong $a + r e^{ikt}$ trên $[0, 2\pi]$, với một số nguyên $k$, có chỉ số $k$ đối với $a$. Đường cong ngược có chỉ số đối, và chỉ số của một đường cong đóng nối bằng tổng các chỉ số, theo @prop:cint-reparametrization.

Viết $z - a = X + iY$ dọc đường cong. Khi đó $\frac{dz}{z - a} = \frac{X \, dX + Y \, dY}{X^2 + Y^2} + i \, \frac{X \, dY - Y \, dX}{X^2 + Y^2}$. Phần thực là gradient của $\log |z - a|$, nên tích phân của nó dọc một đường cong đóng bằng $0$ theo @thm:gradient-theorem. Phần ảo là trường góc của N2 với tâm $a$ (@def:angle-field). Do đó
$$ n(\gamma, a) = w(\gamma, a) , $$ {#eq:cint-index-winding}
trong đó $w$ là số vòng quấn của @def:winding-number, và chỉ số là một số nguyên theo @thm:winding-integer. Chứng minh dưới đây không cần N2.

## Ba tính chất

::: theorem thm:cint-index-integer (Các tính chất của chỉ số) {lean="none: Mathlib has no winding number of a closed curve in the plane"}
Cho $\gamma$ là một đường cong đóng trơn từng khúc.

1. Với mỗi $a \notin \gamma^*$, chỉ số $n(\gamma, a)$ là một số nguyên.
2. Hàm $a \mapsto n(\gamma, a)$ là hằng trên mỗi thành phần của tập mở $\mathbb{C} \setminus \gamma^*$.
3. Nó bằng $0$ trên thành phần không bị chặn của $\mathbb{C} \setminus \gamma^*$.
:::

::: proof
Phần 1. Cho $\gamma \colon [\alpha, \beta] \to \mathbb{C}$, và đặt
$$ h(t) = \int_\alpha^t \frac{\gamma'(s)}{\gamma(s) - a} \, ds , \qquad \varphi(t) = e^{-h(t)} \big( \gamma(t) - a \big) . $$
Hàm $h$ liên tục, và $h' = \gamma'/(\gamma - a)$ trên mỗi khúc trơn. Ở đó
$$ \varphi'(t) = e^{-h(t)} \big( -h'(t) (\gamma(t) - a) + \gamma'(t) \big) = 0 . $$
Vậy $\varphi$ là hằng trên mỗi khúc, và, vì liên tục, nó là hằng trên $[\alpha, \beta]$. Khi đó $e^{-h(\beta)} (\gamma(\beta) - a) = \gamma(\alpha) - a$. Vì $\gamma(\beta) = \gamma(\alpha) \ne a$, ta được $e^{h(\beta)} = 1$. Theo @thm:cps-exp-periodic, $h(\beta) \in 2\pi i \mathbb{Z}$, và $h(\beta) = 2\pi i \, n(\gamma, a)$.

Phần 2. Tập $V = \mathbb{C} \setminus \gamma^*$ mở, vì $\gamma^*$ compact. Cho $a \in V$ và cho $\delta$ là khoảng cách từ $a$ tới $\gamma^*$, một số dương. Với $|b - a| < \delta/2$ và $z \in \gamma^*$ ta có $|z - b| > \delta/2$, và
$$ \Big| \frac{1}{z - b} - \frac{1}{z - a} \Big| = \frac{|b - a|}{|z - b| \, |z - a|} \le \frac{2 |b - a|}{\delta^2} . $$
Theo ước lượng theo độ dài, $|n(\gamma, b) - n(\gamma, a)| \le \frac{L(\gamma)}{2\pi} \cdot \frac{2|b - a|}{\delta^2}$. Vậy chỉ số là một hàm liên tục trên $V$ nhận giá trị nguyên. Một thành phần $E$ của $V$ liên thông (@thm:mcon-components). Nếu chỉ số nhận hai giá trị trên $E$, nó sẽ nhận một giá trị nằm giữa chúng mà không phải số nguyên (@cor:mcon-ivt). Vậy nó là hằng trên $E$.

Phần 3. Cho $\gamma^* \subseteq D(0, R)$. Tập $\{ |a| > R \}$ liên thông và nằm trong $V$, nên nó nằm trong một thành phần, là thành phần không bị chặn. Mọi thành phần khác nằm trong $D(0, R)$. Với $|a| > R$ ta có $|z - a| \ge |a| - R$ trên $\gamma^*$, và
$$ |n(\gamma, a)| \le \frac{L(\gamma)}{2\pi (|a| - R)} \to 0 \qquad (|a| \to \infty) . $$
Một số nguyên là hằng trên thành phần và dần tới $0$ thì bằng $0$.
:::

Sai khác hằng số $\log(\gamma(\alpha) - a)$, hàm $h$ trong chứng minh là một lôgarit của $\gamma(t) - a$ thay đổi liên tục dọc đường cong. Phần ảo của nó là một lựa chọn liên tục của góc, và tổng biến thiên của nó bằng $2\pi$ nhân chỉ số. @fig:cint-index vẽ một đường cong và chỉ số trên các thành phần của phần bù của nó.

::: figure fig:cint-index {fig=n5-cint-index width=0.5}
Đường cong $\gamma(t) = e^{2it} + 0.8 \, e^{it}$, $0 \le t \le 2\pi$, quay hai lần quanh $0$. Phần bù của nó có ba thành phần. Chỉ số bằng $2$ trên vòng nhỏ bên trong chứa $0$, bằng $1$ trên vùng giữa hai vòng, và bằng $0$ trên thành phần không bị chặn. Màu tô càng đậm khi chỉ số càng lớn.
:::

::: example ex:cint-index-circle (Chỉ số của một đường tròn)
Với đường tròn $C(c, r)$, đĩa mở $D(c, r)$ là một tập con liên thông của phần bù, và nó chứa $c$. Vậy $n(C(c, r), a) = n(C(c, r), c) = 1$ với $|a - c| < r$. Tập $|a - c| > r$ là thành phần không bị chặn, nơi chỉ số bằng $0$. Do đó $\oint_{C(c, r)} \frac{dz}{z - a} = 2\pi i$ với mỗi $a$ bên trong đường tròn, không chỉ với tâm của nó.
:::

Với một đường cong đóng đơn, định lý đường cong Jordan (@thm:jordan-curve) nói rằng phần bù có đúng hai thành phần. Khi đó chỉ số bằng $0$ ở bên ngoài và bằng $1$ hoặc $-1$ ở bên trong, một sự kiện mà tập sách này không cần. Với các đường cong trong các ví dụ của ta, chỉ số có thể đọc ra từ hình vẽ. Vẽ một tia từ $a$ cắt đường cong tại hữu hạn điểm, không bao giờ dọc theo một tiếp tuyến. Đếm các giao điểm mà tại đó đường cong đi từ phải sang trái, nhìn từ $a$, là $+1$, và các giao điểm khác là $-1$. Tổng là chỉ số.

## Chỉ số của một đường gấp khúc

Với một đường gấp khúc đóng $[v_0, v_1, \dots, v_{m-1}, v_0]$ không đi qua $a$, chỉ số có thể được tính mà không cần tích phân. Dọc đoạn thẳng $[v_j, v_{j+1}]$ góc của $z - a$ thay đổi ít hơn $\pi$ về giá trị tuyệt đối. Vậy độ thay đổi là acgumen chính
$$ \theta_j = \operatorname{Arg} \frac{v_{j+1} - a}{v_j - a} \in (-\pi, \pi) . $$
Chỉ số là $\frac{1}{2\pi} \sum_j \theta_j$, một số nguyên.

::: algorithm alg:cint-index (Chỉ số của một đường gấp khúc bằng các góc quay)
1. cho các đỉnh $v_0, \dots, v_{m-1}$ của một đường gấp khúc đóng và một điểm $a$
2. đặt $s = 0$
3. với mỗi $j = 0, 1, \dots, m - 1$, với $v_m = v_0$
4. | nếu $a$ nằm trên $[v_j, v_{j+1}]$, dừng và báo lỗi
5. | cộng $\operatorname{Arg} \big( (v_{j+1} - a)/(v_j - a) \big)$ vào $s$
6. trả về số nguyên gần $s / 2\pi$ nhất
:::

Vòng lặp lấy acgumen chính bằng `cmplx.Phase`.

```go file=examples/N5/contour/contour.go region=index
total := 0.0
for j := 0; j < n; j++ {
    p, q := v[j]-a, v[(j+1)%n]-a
    if onSegment(p, q) {
        return 0, ErrOnCurve
    }
    total += cmplx.Phase(q / p)
}
return int(math.Round(total / (2 * math.Pi))), nil
```

Phép làm tròn ở cuối loại bỏ các sai số làm tròn của tổng. Một đường cong có thể được thay bằng một đường gấp khúc đi qua nhiều điểm của nó. Nếu đường gấp khúc ở gần đường cong, với khoảng cách nhỏ hơn khoảng cách từ $a$ tới đường cong, thì hai đường có cùng chỉ số, theo @exr:cint-close-curves. Với đường cong của @fig:cint-index, một đường gấp khúc có $400$ đỉnh cho các chỉ số $2$, $1$ và $0$ tại các điểm $0$, $1.2$ và $3$.

::: check chk:cint-index
1. Tìm $n(\gamma, 0)$ với $\gamma(t) = 2e^{-3it}$, $0 \le t \le 2\pi$.
2. Cho $\gamma = C(0, 1)$. Tính $\oint_\gamma \frac{dz}{z - \frac12}$ và $\oint_\gamma \frac{dz}{z - 2}$ mà không cần tham số hóa.
3. Với đường gấp khúc hình vuông $[1, i, -1, -i, 1]$ và $a = 0$, liệt kê bốn góc $\theta_j$ của @alg:cint-index.
:::
