---
title: Định lý Lax-Milgram
source: content/N7-functional-analysis/02-hilbert-spaces/07-hilb-lax-milgram.md
source_hash: "7fa3ee47"
translator: agent
reviewed_by: ""
---

Bài toán biên
$$ -u'' + u = f \quad \text{trên } (0, 1) , \qquad u(0) = u(1) = 0 $$
có, với $f = 1$, nghiệm $u(x) = 1 - \cosh(x - \frac12) / \cosh \frac12$. Thật vậy, $u'' = -\cosh(x - \frac12)/\cosh \frac12$, nên $-u'' + u = 1$, và $u(0) = u(1) = 0$. Giá trị lớn nhất của nó là $u(\frac12) = 1 - 1/\cosh \frac12 \approx 0.11318$. Với một $f \in L^2[0, 1]$ tổng quát thì không có công thức như vậy. Mục này chứng minh rằng bài toán có đúng một nghiệm theo một nghĩa yếu, và tính nghiệm đó bằng phương pháp Galerkin.

## Dạng yếu

Giả sử $u$ có đạo hàm cấp hai liên tục và là nghiệm của bài toán. Nhân phương trình với $v \in H_0^1$ rồi lấy tích phân. Vì $v(0) = v(1) = 0$, phép tích phân từng phần biến $-\int u'' v$ thành $\int u' v'$, và
$$ \int_0^1 (u' v' + u v) = \int_0^1 f v \qquad \text{với mọi } v \in H_0^1 . $$
Dạng này của bài toán chỉ cần một đạo hàm của $u$, nằm trong $L^2$. Vế trái của nó là một dạng song tuyến tính theo $u$ và $v$, và vế phải là một phiếm hàm bị chặn của $v$.

::: definition def:hilb-coercive (Dạng song tuyến tính bị chặn và cưỡng bức)
Cho $H$ là một không gian Hilbert thực và $a : H \times H \to \mathbb{R}$ là một [[bilinear-form|dạng song tuyến tính]]. Dạng $a$ bị chặn nếu có một $C$ sao cho $|a(u, v)| \le C \lVert u \rVert \lVert v \rVert$ với mọi $u, v$. Một dạng bị chặn $a$ là một **dạng song tuyến tính cưỡng bức** nếu có một $\alpha > 0$ sao cho $a(u, u) \ge \alpha \lVert u \rVert^2$ với mọi $u \in H$.
:::

::: lean def:hilb-coercive
:::

Dạng này không nhất thiết đối xứng. Một tích trong là một dạng cưỡng bức đối xứng với $\alpha = C = 1$.

::: example ex:hilb-coercive-form (Một dạng cưỡng bức trên $H_0^1$)
Trên $H_0^1$, đặt $a(u, v) = \int_0^1 (u' v' + u v)$. Khi đó $a(u, u) = \lVert u \rVert^2 + \int u^2 \ge \lVert u \rVert^2$, nên $\alpha = 1$ thỏa mãn. Theo bất đẳng thức Cauchy-Schwarz trong $L^2$ và phần 2 của @prop:hilb-h01,
$$ \Big| \int_0^1 u v \Big| \le \Big( \int u^2 \Big)^{1/2} \Big( \int v^2 \Big)^{1/2} \le \frac16 \lVert u \rVert \lVert v \rVert , $$
nên $|a(u, v)| \le \frac76 \lVert u \rVert \lVert v \rVert$, và $C = \frac76$ thỏa mãn. Dạng $b(u, v) = a(u, v) + \int_0^1 u' v$ của phương trình $-u'' + u' + u = f$ không đối xứng. Nó cưỡng bức với cùng $\alpha$, vì $\int u' u = \frac12 (u(1)^2 - u(0)^2) = 0$.
:::

Một dạng có thể bị chặn mà không cưỡng bức. Đặt $a(u, v) = \int_0^1 (u' v' - \pi^2 u v)$, dạng của $-u'' - \pi^2 u = f$. Với $u = \sin \pi x$ ta có $a(u, u) = 0$, và $u$ là nghiệm của $-u'' - \pi^2 u = 0$ với $u(0) = u(1) = 0$, nên nghiệm không duy nhất. @exr:hilb-lax-milgram-second chứng minh rằng $\int (u' v' - c u v)$ cưỡng bức với mọi $c < \pi^2$.

::: definition def:hilb-weak-solution (Nghiệm yếu)
Cho $f \in L^2[0, 1]$. Một nghiệm yếu của $-u'' + u = f$ với $u(0) = u(1) = 0$ là một hàm $u \in H_0^1$ sao cho $a(u, v) = \int_0^1 f v$ với mọi $v \in H_0^1$, trong đó $a$ là dạng của @ex:hilb-coercive-form.
:::

::: lean def:hilb-weak-solution
:::

Một nghiệm có đạo hàm cấp hai liên tục là một nghiệm yếu, theo phép tích phân từng phần ở trên. Ngược lại, giả sử một nghiệm yếu $u$ có đạo hàm cấp hai liên tục, và $f$ liên tục. Tích phân từng phần theo chiều ngược lại. Khi đó $g = -u'' + u - f$ liên tục và $\int g v = 0$ với mọi $v \in H_0^1$. Nếu $g(x_0) > 0$, một hàm lều nhỏ $v$ quanh $x_0$ cho $\int g v > 0$. Vậy $g = 0$, và $u$ là nghiệm của bài toán.

## Định lý

::: theorem thm:hilb-lax-milgram (Định lý Lax-Milgram)
Cho $H$ là một không gian Hilbert thực, $a$ là một dạng song tuyến tính cưỡng bức trên $H$ với các hằng số $C$ và $\alpha$, và $\ell$ là một phiếm hàm tuyến tính bị chặn trên $H$. Khi đó có đúng một $u \in H$ sao cho
$$ a(u, v) = \ell(v) \qquad \text{với mọi } v \in H , $$
và $\lVert u \rVert \le \lVert \ell \rVert / \alpha$.
:::

::: proof
Theo @thm:hilb-riesz-frechet, có một ánh xạ tuyến tính bị chặn $A$ với $a(u, v) = \langle A u, v \rangle$ và một vectơ $w$ với $\ell(v) = \langle w, v \rangle$, nên phương trình trở thành $A u = w$. Ở đây $\lVert A u \rVert^2 = a(u, A u) \le C \lVert u \rVert \lVert A u \rVert$, nên $\lVert A \rVert \le C$. Với $\rho > 0$ và $v \in H$,
$$ \lVert v - \rho A v \rVert^2 = \lVert v \rVert^2 - 2 \rho \, a(v, v) + \rho^2 \lVert A v \rVert^2 \le (1 - 2 \rho \alpha + \rho^2 C^2) \lVert v \rVert^2 . $$
Lấy $\rho = \alpha / C^2$ và $T u = u - \rho (A u - w)$. Với $v = u - u'$, điều này cho $\lVert T u - T u' \rVert^2 \le (1 - \alpha^2 / C^2) \lVert u - u' \rVert^2$. Vậy $T$ là một ánh xạ co có đúng một điểm bất động, theo @thm:cmap-banach, và các điểm bất động của $T$ chính là các nghiệm. @exr:hilb-lax-milgram-proof cho các chi tiết. Về cận, $\alpha \lVert u \rVert^2 \le a(u, u) = \ell(u) \le \lVert \ell \rVert \lVert u \rVert$.
:::

::: lean thm:hilb-lax-milgram
:::

Đây là **định lý Lax-Milgram** [@laxmilgram1954]. Với $a$ đối xứng, định lý Riesz-Fréchet cho tích trong $a$ cho ngay $u$. Định lý này cần cho các dạng không đối xứng, chẳng hạn dạng $b$ của @ex:hilb-coercive-form.

::: example ex:hilb-lax-milgram-one (Nghiệm với $f = 1$)
Lấy dạng $a$ của @ex:hilb-coercive-form trên $H_0^1$, và $\ell(v) = \int_0^1 f v$ với $f \in L^2[0, 1]$, phiếm hàm này bị chặn theo @prop:hilb-h01. Định lý cho đúng một nghiệm yếu $u$ với mỗi $f$.

Với $f = 1$, hàm $u = 1 - \cosh(x - \frac12)/\cosh \frac12$ ở phần mở đầu có đạo hàm cấp hai liên tục, nên nó là nghiệm yếu. Với $\alpha = 1$ và $C = \frac76$, hệ số co là $\sqrt{1 - 36/49} = \frac{\sqrt{13}}{7} \approx 0.515$. Chuẩn của $\ell$ là $\frac{1}{\sqrt{12}} \approx 0.2887$, theo @sec:hilb-riesz. Chuẩn của nghiệm là
$$ \lVert u \rVert = \Big( \int_0^1 \frac{\sinh^2 (x - \frac12)}{\cosh^2 \frac12} \, dx \Big)^{1/2} = \Big( \frac{\sinh 1 - 1}{2 \cosh^2 \frac12} \Big)^{1/2} \approx 0.2625 , $$
nhỏ hơn $\lVert \ell \rVert / \alpha \approx 0.2887$, đúng như định lý nói.
:::

## Phương pháp Galerkin

Định lý không cho công thức của $u$. Phương pháp Galerkin thay $H$ bởi một không gian con $V$ hữu hạn chiều và giải cùng phương trình đó trên không gian con này.

::: proposition prop:hilb-galerkin (Phương pháp Galerkin)
Cho $H$, $a$ và $\ell$ như trong @thm:hilb-lax-milgram, với nghiệm $u$, và cho $V \subseteq H$ là một không gian con hữu hạn chiều.

1. Có đúng một $u_V \in V$ sao cho $a(u_V, v) = \ell(v)$ với mọi $v \in V$.
2. $a(u - u_V, v) = 0$ với mọi $v \in V$.
3. $\lVert u - u_V \rVert \le \frac{C}{\alpha} \, \operatorname{dist}(u, V)$.
:::

::: proof
1. $V$ đóng, nên nó là một không gian Hilbert, và thu hẹp của $a$ và $\ell$ lên $V$ thỏa mãn các giả thiết của định lý.
2. Trừ $a(u_V, v) = \ell(v)$ khỏi $a(u, v) = \ell(v)$ với $v \in V$.
3. Cho $v \in V$. Khi đó $u_V - v \in V$, và phần 2 cho $a(u - u_V, u_V - v) = 0$. Vậy
$$ \alpha \lVert u - u_V \rVert^2 \le a(u - u_V, u - u_V) = a(u - u_V, u - v) \le C \lVert u - u_V \rVert \lVert u - v \rVert . $$
Chia cho $\alpha \lVert u - u_V \rVert$, rồi lấy cận dưới đúng theo $v \in V$.
:::

::: lean prop:hilb-galerkin
:::

Phần 3 là bổ đề Céa. Với $a$ đối xứng, phần 2 nói rằng $u_V$ là phép chiếu trực giao của $u$ lên $V$ đối với tích trong $a$.

Trên $H_0^1$, ta lấy các hàm lều. Đặt $h = 1/(n + 1)$ và $x_i = i h$. Hàm lều $\varphi_i$ bằng $1$ tại $x_i$, bằng $0$ tại các nút khác và bên ngoài $(x_{i-1}, x_{i+1})$, và tuyến tính giữa các nút. Cho $V_n$ là bao tuyến tính của $\varphi_1, \dots, \varphi_n$, tức là các đường gấp khúc có các đỉnh gấp tại các nút. Viết $u_n = \sum_j c_j \varphi_j$. Khi đó phần 1 là hệ tuyến tính $\sum_j a(\varphi_j, \varphi_i) c_j = \ell(\varphi_i)$. Với dạng của @ex:hilb-coercive-form,
$$ a(\varphi_i, \varphi_i) = \frac2h + \frac{2h}{3} , \qquad a(\varphi_i, \varphi_{i \pm 1}) = -\frac1h + \frac{h}{6} , $$
và $a(\varphi_i, \varphi_j) = 0$ khi $|i - j| \ge 2$. Vậy ma trận là ma trận ba đường chéo. Giá trị $u_n(x_i)$ bằng $c_i$.

::: example ex:hilb-galerkin-one (Một hàm lều và bốn hàm lều)
Lấy $f = 1$ và $n = 1$, nên $h = \frac12$ và $\varphi_1$ là hàm lều có đỉnh $1$ tại $\frac12$. Khi đó $a(\varphi_1, \varphi_1) = 4 + \frac13 = \frac{13}{3}$ và $\ell(\varphi_1) = \int_0^1 \varphi_1 = \frac12$, nên $c_1 = \frac{3}{26} \approx 0.11538$. Giá trị đúng là $u(\frac12) \approx 0.11318$.

Với $n = 4$ hàm lều, $h = \frac15$, và hệ cho các giá trị tại nút $0.073197$, $0.109073$, $0.109073$, $0.073197$. Các giá trị đúng $u(\frac15) \approx 0.072974$ và $u(\frac25) \approx 0.108743$ sai khác với chúng chưa tới $4 \cdot 10^{-4}$. @fig:hilb-galerkin vẽ $u$, $u_1$ và $u_4$.
:::

::: figure fig:hilb-galerkin {fig=n7-hilb-galerkin width=0.95}
Trái: nghiệm $u$ của $-u'' + u = 1$, $u(0) = u(1) = 0$ (màu đen), cùng các nghiệm Galerkin $u_1$ (một hàm lều) và $u_4$ (bốn hàm lều) của nó, là các đường gấp khúc. Phải: sai số $\lVert u - u_n \rVert$ theo chuẩn của $H_0^1$ theo bước lưới $h = 1/(n + 1)$, với $n = 1, 2, 4, 9, 19$. Các điểm nằm gần đường thẳng $0.267 \, h$.
:::

Các sai số trong hình giảm tỉ lệ với $h$. Bổ đề Céa giải thích vì sao chúng dần về $0$. Cho $I_n u \in V_n$ là đường gấp khúc với $I_n u(x_i) = u(x_i)$. Trên ô $(x_i, x_{i+1})$, hệ số góc của nó là $(u(x_{i+1}) - u(x_i)) / h$, chính là giá trị trung bình của $u'$ trên ô. Vậy $(I_n u)' = E_h u'$, trong đó $E_h g$ lấy giá trị trung bình của $g$ trên mỗi ô. Theo bất đẳng thức Cauchy-Schwarz, bình phương của giá trị trung bình của $g$ trên một ô không vượt quá giá trị trung bình của $|g|^2$, nên $\lVert E_h g \rVert_2 \le \lVert g \rVert_2$. Với $g$ liên tục, gọi $\omega_g(h)$ là giá trị lớn nhất của $|g(s) - g(t)|$ với $|s - t| \le h$. Khi đó $|g - E_h g| \le \omega_g(h)$ tại mỗi điểm, nên $\lVert g - E_h g \rVert_2 \le \omega_g(h)$. Do đó
$$ \lVert u' - E_h u' \rVert_2 \le \lVert u' - g \rVert_2 + \lVert g - E_h g \rVert_2 + \lVert E_h (g - u') \rVert_2 \le 2 \lVert u' - g \rVert_2 + \omega_g(h) . $$
Theo @thm:lsp-dense, có thể làm cho $\lVert u' - g \rVert_2$ nhỏ, và khi đó $\omega_g(h) \to 0$ khi $h \to 0$, vì $g$ liên tục đều. Vậy $\operatorname{dist}(u, V_n) \le \lVert u - I_n u \rVert = \lVert u' - E_h u' \rVert_2 \to 0$, và $u_n \to u$ trong $H_0^1$ theo bổ đề Céa. Theo phần 2 của @prop:hilb-h01, sự hội tụ này cũng là hội tụ đều.

::: algorithm alg:hilb-galerkin (Galerkin với các hàm lều)
1. cho $n$ và $f$; đặt $h = 1/(n + 1)$, $d = 2/h + 2h/3$ và $e = -1/h + h/6$
2. với $i = 1, \dots, n$, đặt $b_i = h f(i h)$
3. đặt $e_1' = e / d$ và $c_1 = b_1 / d$
4. với $i = 2, \dots, n$
5. | đặt $m = d - e \, e_{i-1}'$
6. | đặt $e_i' = e / m$ và $c_i = (b_i - e \, c_{i-1}) / m$
7. với $i = n - 1, \dots, 1$, đặt $c_i = c_i - e_i' c_{i+1}$
8. trả về $c_1, \dots, c_n$, các giá trị của $u_n$ tại các nút
:::

Bước 2 thay $\ell(\varphi_i) = \int f \varphi_i$ bởi $h f(x_i)$, vì $\int \varphi_i = h$. Các bước 3 đến 7 là phép khử Gauss cho một ma trận ba đường chéo, tốn $O(n)$ phép tính.

```go file=examples/N7/hilbert/hilbert.go region=galerkin
d, e := 2/h+2*h/3, -1/h+h/6 // the diagonal and the entries next to it
cp := make([]float64, n)    // the new upper entries
c := make([]float64, n)     // first the new right side, then the solution
for i := 0; i < n; i++ {
    b := h * f(float64(i+1)*h)
    if i == 0 {
        cp[i], c[i] = e/d, b/d
        continue
    }
    m := d - e*cp[i-1]
    cp[i], c[i] = e/m, (b-e*c[i-1])/m
}
for i := n - 2; i >= 0; i-- {
    c[i] -= cp[i] * c[i+1]
}
return c
```

::: check chk:hilb-lax-milgram
1. $a(u, v) = \int_0^1 (u' v' + 2 u' v + u v)$ có cưỡng bức trên $H_0^1$ không? Nó có đối xứng không?
2. Viết dạng yếu của $-u'' = 1$, $u(0) = u(1) = 0$. Những $\alpha$ và $C$ nào thỏa mãn, và nghiệm yếu là gì?
3. Giải $-u'' = 1$ bằng phương pháp Galerkin với một hàm lều. So sánh $c_1$ với giá trị đúng $u(\frac12)$.
:::
