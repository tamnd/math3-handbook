---
title: Điểm đồng luân
source: content/N10-dynamical-systems/03-stable-manifolds/06-stm-homoclinic.md
source_hash: "7e55c229"
translator: agent
reviewed_by: ""
---

Đa tạp ổn định và đa tạp không ổn định của một điểm yên ngựa là bất biến, và chúng có thể gặp nhau. Với một dòng trong mặt phẳng, chúng chỉ có thể gặp nhau dọc theo các quỹ đạo trọn vẹn, nên hoặc chúng trùng nhau dọc một vòng lặp, hoặc chúng không gặp nhau. Với một ánh xạ, chúng có thể cắt nhau tại một điểm duy nhất, và khi đó chúng phải cắt nhau tại vô hạn điểm. Poincaré phát hiện ra điều này năm 1889, khi sửa bài báo của ông về bài toán ba vật [@poincare1890]; hình mà nó buộc phải có là mớ rối đồng luân.

## Điểm đồng luân và điểm dị luân

::: definition def:stm-homoclinic-point (Điểm đồng luân và điểm dị luân)
Cho $p$ và $q$ là các điểm bất động hyperbolic của một vi phôi $f$. Một điểm $x \ne p$ của $W^u(p) \cap W^s(p)$ là một **điểm đồng luân** của $p$. Một điểm của $W^u(p) \cap W^s(q)$ với $p \ne q$ là một **điểm dị luân** từ $p$ tới $q$. Các từ này cũng được dùng cho các điểm tuần hoàn, với $f^k$ thay cho $f$, và cho các điểm cân bằng và các quỹ đạo tuần hoàn của dòng.
:::

Quỹ đạo của một điểm đồng luân dần tới $p$ theo cả hai chiều thời gian, và quỹ đạo của một điểm dị luân rời $p$ và đến $q$. Cả hai loại quỹ đạo đều bất biến, nên nếu $x$ là một điểm đồng luân thì mọi $f^k(x)$ cũng vậy.

::: definition def:stm-transverse (Giao hoành)
Hai đa tạp con $C^1$ $M$ và $N$ của $\mathbb{R}^n$ gặp nhau một cách hoành tại $x \in M \cap N$ nếu các không gian tiếp xúc của chúng sinh ra $\mathbb{R}^n$: $T_x M + T_x N = \mathbb{R}^n$. Một điểm đồng luân $x$ là *hoành* nếu $W^u(p)$ và $W^s(p)$ gặp nhau một cách hoành tại $x$. Một điểm như vậy là một **giao hoành** của hai đa tạp.
:::

Trong mặt phẳng, với hai đường cong, tính hoành có nghĩa là các tiếp tuyến tại $x$ khác nhau, nên các đường cong cắt nhau dưới một góc. Một giao hoành tồn tại qua các nhiễu nhỏ: theo định lý hàm ẩn, các đường cong gần $M$ và $N$ theo nghĩa $C^1$ vẫn gặp nhau gần $x$. Một điểm tiếp xúc có thể biến mất.

Với con lắc $\theta'' + \sin\theta = 0$, đường phân lưu từ điểm yên ngựa $(-\pi, 0)$ tới điểm yên ngựa $(\pi, 0)$, vốn là cùng một điểm của hình trụ, là một quỹ đạo đồng luân của dòng. Dọc theo nó $W^u$ và $W^s$ trùng nhau, nên các điểm của đường phân lưu là các điểm đồng luân của ánh xạ thời gian $2\pi$, nhưng chúng không hoành. Một lực tuần hoàn nhỏ có thể tách đường phân lưu, và khi đó hai đa tạp của ánh xạ Poincaré cắt nhau.

::: proposition prop:stm-homoclinic-accumulates (Các điểm đồng luân tích tụ)
Cho $x$ là một điểm đồng luân hoành của một điểm yên ngựa $p$ của một vi phôi $C^1$ $f$ của mặt phẳng. Khi đó mọi $f^k(x)$, $k \in \mathbb{Z}$, là một điểm đồng luân hoành, các điểm này đôi một khác nhau, và $f^k(x) \to p$ khi $k \to \infty$ và khi $k \to -\infty$. Nói riêng, mọi lân cận của $p$ chứa vô hạn điểm đồng luân hoành.
:::

::: proof
Các tập $W^s(p)$ và $W^u(p)$ là bất biến, nên $f^k(x)$ nằm trong cả hai. Gần $f^k(x)$, ánh xạ $f^k$ biến hai đường cong qua $x$ thành hai đường cong qua $f^k(x)$, và biến các tiếp tuyến của chúng bởi ma trận khả nghịch $Df^k(x)$, ma trận này biến hai đường thẳng khác nhau thành hai đường thẳng khác nhau. Vậy $f^k(x)$ là hoành. Nếu $f^j(x) = f^k(x)$ với $j < k$ thì $x$ tuần hoàn, và quỹ đạo của nó là một tập hữu hạn có các điểm dần tới $p$, nên $x = p$, điều không thể xảy ra với một điểm đồng luân. Hai giới hạn đúng vì $x \in W^s(p)$ và $x \in W^u(p)$.
:::

Mệnh đề có một hệ quả về hình dạng của các đa tạp. Cho $J$ là một cung ngắn của $W^u(p)$ qua $x$. Các ảnh $f^k(J)$ là các cung của $W^u(p)$ qua các điểm $f^k(x)$, các điểm này tiến tới $p$ dọc theo $W^s_{\mathrm{loc}}(p)$. Mỗi $f^k(J)$ cắt $W^s_{\mathrm{loc}}(p)$ dưới một góc, và bị kéo giãn theo hướng không ổn định. *Bổ đề lambda* làm điều này chính xác: các cung $f^k(J)$ chứa các cung hội tụ theo nghĩa $C^1$ tới đa tạp không ổn định địa phương [@palis1982]. Vậy $W^u(p)$ quay lại tích tụ trên chính nó. Giữa hai lần cắt liên tiếp, nó đi những chuyến ngày càng dài, gấp tới gấp lui qua $W^s(p)$, và $W^s(p)$ cũng làm như vậy qua $W^u(p)$. Hình ảnh của hai đường cong cùng nhau là **mớ rối đồng luân** (@fig:stm-homoclinic, @fig:stm-tangle). Chương 9 chỉ ra rằng gần một điểm đồng luân hoành, một lũy thừa nào đó của $f$ có một móng ngựa, và do đó có các quỹ đạo hành xử ngẫu nhiên như những lần tung đồng xu.

::: figure fig:stm-homoclinic {fig=n10-stm-homoclinic width=1.0}
Ánh xạ Poincaré của con lắc bị cưỡng bức $\theta'' + \sin\theta = 0.2 \cos t$, từ $t = 0$ tới $t = 2\pi$, gần đường phân lưu trên. Điểm yên ngựa nằm tại $\theta_s \approx 3.04$, gần vị trí ngược $\theta = \pi$, và xuất hiện lại tại $\theta_s - 2\pi$, cùng một điểm của hình trụ. Một nhánh của đa tạp không ổn định của nó (màu nhấn) rời nó ở bên trái và một nhánh của đa tạp ổn định của nó (màu xám) đến nó ở bên phải. Chúng cắt nhau một cách hoành tại hai điểm đồng luân, $x$ (vòng tròn rỗng) và một điểm thứ hai (chấm nhỏ). Các nhân tử của điểm yên ngựa xấp xỉ $531$ và $1/531$, nên $f(x)$ và $f^{-1}(x)$ đã nằm trong phạm vi $0.06$ quanh điểm yên ngựa. Các điểm $f^k(x)$ về sau chạy vào nó dọc theo đa tạp ổn định, và các điểm trước đó dọc theo đa tạp không ổn định.
:::

## Phương pháp Melnikov

Việc các đa tạp có cắt nhau hay không có thể được quyết định ở cấp một theo độ lớn của nhiễu. Cho
$$ x' = f(x) + \varepsilon \, g(x, t) $$ {#eq:stm-forced}
là một hệ trong mặt phẳng, với $f$ là Hamilton, $f = (\partial_y H, -\partial_x H)$, và $g$ có chu kỳ $T$ theo $t$. Giả sử với $\varepsilon = 0$ hệ có một điểm yên ngựa hyperbolic $p_0$ và một quỹ đạo đồng luân $q_0(t)$ dần tới $p_0$ khi $t \to \pm\infty$. Với $\varepsilon$ nhỏ, ánh xạ thời gian $T$ $P_\varepsilon$ từ $t = 0$ tới $t = T$ có một điểm yên ngựa $p_\varepsilon$ gần $p_0$, theo định lý hàm ẩn. Viết $a \wedge b = a_1 b_2 - a_2 b_1$.

::: theorem thm:stm-melnikov (Định lý Melnikov)
**Hàm Melnikov**
$$ M(t_0) = \int_{-\infty}^{\infty} f\big( q_0(t) \big) \wedge g\big( q_0(t), t + t_0 \big) \, dt $$ {#eq:stm-melnikov}
có chu kỳ $T$. Nếu $M$ có một không điểm đơn, tức là $M(t_0) = 0 \ne M'(t_0)$, thì với mọi $\varepsilon \ne 0$ nhỏ, đa tạp ổn định và đa tạp không ổn định của $p_\varepsilon$ đối với $P_\varepsilon$ cắt nhau một cách hoành gần vòng lặp $q_0$. Nếu $M$ không có không điểm nào, chúng không gặp nhau gần vòng lặp.
:::

Ta không chứng minh định lý này; xem [@guckenheimer1983, Section 4.5] và bài báo của Melnikov [@melnikov1963]. Ý tưởng là khoảng cách giữa hai đa tạp gần $q_0(-t_0)$, đo dọc theo pháp tuyến $f^\perp$, bằng $\varepsilon M(t_0) / \lVert f(q_0(0)) \rVert + O(\varepsilon^2)$. Vì $f \wedge g = \nabla H \cdot g$, hàm dưới dấu tích phân là tốc độ mà lực làm thay đổi năng lượng $H$, và tích phân là tổng thay đổi năng lượng dọc theo vòng lặp chưa bị nhiễu. Một không điểm đơn của $M$ là một điểm tại đó khoảng cách đổi dấu, nên các đường cong cắt nhau.

::: example ex:stm-duffing (Phương trình Duffing bị cưỡng bức)
Phương trình $x'' = x - x^3 + \varepsilon(\gamma \cos\omega t - \delta x')$ là @eq:stm-forced với $f(x, y) = (y, \, x - x^3)$, $H = \frac12 y^2 - \frac12 x^2 + \frac14 x^4$ và $g = (0, \gamma\cos\omega t - \delta y)$. Điểm yên ngựa là $0$, và $q_0(t) = (\sqrt2 \operatorname{sech} t, \, -\sqrt2 \operatorname{sech} t \tanh t)$ là một quỹ đạo đồng luân. Ở đây $f \wedge g = y(\gamma\cos\omega t - \delta y)$, nên với $y_0(t) = -\sqrt2 \operatorname{sech} t \tanh t$
$$ M(t_0) = \gamma \int y_0(t) \cos\omega(t + t_0) \, dt - \delta \int y_0(t)^2 \, dt . $$
Tích phân thứ hai bằng $2 \int \operatorname{sech}^2 t \tanh^2 t \, dt = \frac43$. Trong tích phân thứ nhất, $y_0$ là hàm lẻ, nên chỉ số hạng $-\sin\omega t \sin\omega t_0$ của cosin còn lại, và $\int \operatorname{sech} t \tanh t \sin\omega t \, dt = \pi\omega \operatorname{sech}(\pi\omega/2)$ theo thặng dư. Vậy
$$ M(t_0) = -\frac43 \delta + \sqrt2 \, \pi \gamma \omega \operatorname{sech}\frac{\pi\omega}{2} \, \sin\omega t_0 . $$ {#eq:stm-duffing-melnikov}
Nó có không điểm đơn khi và chỉ khi
$$ \frac{\gamma}{\delta} > \frac{4 \cosh(\pi\omega/2)}{3\sqrt2 \, \pi\omega} , $$ {#eq:stm-duffing-threshold}
với $\omega = 1$ điều này là $\gamma/\delta > 0.7530$. Trên ngưỡng này, dao động tử Duffing có cản và bị cưỡng bức có một mớ rối đồng luân (@fig:stm-melnikov).
:::

::: figure fig:stm-melnikov {fig=n10-stm-melnikov width=0.75}
Hàm Melnikov @eq:stm-duffing-melnikov của phương trình Duffing bị cưỡng bức với $\omega = 1$ và $\delta = 0.25$, trên một chu kỳ. Với $\gamma = 0.3$ (màu nhấn), trên ngưỡng $\gamma = 0.188$, nó có hai không điểm đơn (các chấm). Với $\gamma = 0.15$ (màu đen), dưới ngưỡng, nó không có không điểm nào. Các vòng tròn rỗng là các giá trị được tính bởi @alg:stm-melnikov.
:::

Tích phân cũng có thể được tính bằng số dọc theo quỹ đạo đồng luân, và đó là cách duy nhất khi $q_0$ không có công thức.

::: algorithm alg:stm-melnikov (Tích phân Melnikov)
1. đầu vào: trường $f$, lực $g$, quỹ đạo đồng luân $q_0$, một pha $t_0$, một thời điểm cắt $T_c$ và một số $n$ các khoảng Simpson ở mỗi phía
2. đặt $w(t) = f(q_0(t)) \wedge g(q_0(t), t + t_0)$ và $h = T_c / n$
3. trả về tổng Simpson $\frac h3 \big( w(-T_c) + 4 w(-T_c + h) + 2 w(-T_c + 2h) + \cdots + w(T_c) \big)$; các không điểm của $M$ được tìm bằng phương pháp chia đôi giữa các lần đổi dấu trên một lưới các pha
:::

```go file=examples/N10/manifold/manifold.go region=melnikov
wedge := func(t float64) float64 {
    z := q(t)
    a, b := f(z), g(z, t+t0)
    return a[0]*b[1] - a[1]*b[0]
}
h := T / float64(n)
s := wedge(-T) + wedge(T)
for i := 1; i < 2*n; i++ {
    w := 2.0
    if i%2 == 1 {
        w = 4
    }
    s += w * wedge(-T+float64(i)*h)
}
return s * h / 3
```

Hàm dưới dấu tích phân giảm như $e^{-|t|}$ dọc theo vòng lặp, vì $q_0(t)$ dần tới điểm yên ngựa với tốc độ bằng các giá trị riêng của nó, nên $T_c = 40$ làm sai số cắt cụt không đáng kể. Với $n = 4000$, gói khớp với @eq:stm-duffing-melnikov tới $10^{-10}$ và tìm được các không điểm $t_0 = \arcsin s$ và $\pi - \arcsin s$, với $s = 0.6275$ khi $\gamma = 0.3$. Với con lắc bị cưỡng bức của @fig:stm-homoclinic, @exr:stm-pendulum-melnikov chỉ ra rằng $M$ có không điểm đơn với mọi lực khác không, nên đường phân lưu của nó luôn tách ra thành một mớ rối (@fig:stm-tangle).

::: figure fig:stm-tangle {fig=n10-stm-tangle width=1.0}
Mớ rối đồng luân của con lắc bị cưỡng bức của @fig:stm-homoclinic, trên một vòng $\theta_s - 2\pi \le \theta \le \theta_s$ của hình trụ. Các mảnh dài hơn của đa tạp không ổn định (màu nhấn) và đa tạp ổn định (màu xám) của điểm yên ngựa (các chấm), cho cả hai đường phân lưu. Mỗi đường phân lưu cho thấy hơn $40$ giao điểm. Mỗi giao điểm là một điểm đồng luân, và các thùy giữa các giao điểm liên tiếp bị kéo giãn và gấp lại khi chúng tiến tới điểm yên ngựa.
:::

::: check chk:stm-homoclinic
1. Vì sao đa tạp ổn định và đa tạp không ổn định của một điểm yên ngựa của một dòng phẳng không thể cắt nhau một cách hoành?
2. Chứng minh rằng $\int \operatorname{sech}^2 t \tanh^2 t \, dt = \frac23$ trên $\mathbb{R}$, bằng phép đổi biến $u = \tanh t$.
3. Với $\omega = 2$, @eq:stm-duffing-threshold đòi hỏi tỉ số $\gamma/\delta$ nào?
:::
