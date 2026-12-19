---
title: Định lý Lindeberg-Feller
source: content/P3-probability-theory/07-lindeberg-feller/03-lind-theorem.md
source_hash: "55af79eb"
translator: agent
reviewed_by: ""
---

Sau đây là định lý chính của chương, **định lý Lindeberg-Feller**. Phần 1 là của Lindeberg [@lindeberg1922], và phần 2 là của Feller [@feller1936]. Dưới điều kiện Feller rằng mỗi tỉ phần phương sai dần về $0$, định lý nói rằng điều kiện Lindeberg chính xác là điều mà định lý giới hạn trung tâm cần.

::: theorem thm:lind-lindeberg-feller (Định lý Lindeberg-Feller)
Cho $(X_{n,k})$ là một mảng tam giác với các tổng theo hàng $S_n$, và cho $Z$ là chuẩn tắc.

1. Nếu mảng thỏa mãn điều kiện Lindeberg, thì $S_n \Rightarrow Z$.
2. Nếu $\max_k \sigma_{n,k}^2 \to 0$ và $S_n \Rightarrow Z$, thì mảng thỏa mãn điều kiện Lindeberg.
:::

::: proof
Cho $\varphi_{n,k}$ là hàm đặc trưng của $X_{n,k}$. Theo @prop:chf-sum, $S_n$ có hàm đặc trưng $\prod_k \varphi_{n,k}$. Cố định $t \in \mathbb{R}$.

Phần 1. Theo @prop:chf-taylor-bound với $n = 2$, $\lvert e^{iy} - 1 - iy + y^2/2 \rvert \le \min(\lvert y \rvert^3/6, y^2)$. Đặt $y = tX_{n,k}$ rồi lấy kỳ vọng. Vì $\mathbb{E} X_{n,k} = 0$,
$$ \Big\lvert \varphi_{n,k}(t) - \Big(1 - \frac{t^2 \sigma_{n,k}^2}{2}\Big) \Big\rvert \le \mathbb{E} \min\Big( \frac{\lvert t \rvert^3 \lvert X_{n,k} \rvert^3}{6}, \ t^2 X_{n,k}^2 \Big) . $$
Cố định $\varepsilon > 0$. Dùng cận thứ nhất trên biến cố $\lvert X_{n,k} \rvert \le \varepsilon$, nơi $\lvert X_{n,k} \rvert^3 \le \varepsilon X_{n,k}^2$, và cận thứ hai trên phần bù của nó. Tổng theo $k$ không vượt quá
$$ \frac{\lvert t \rvert^3 \varepsilon}{6} \sum_k \sigma_{n,k}^2 + t^2 L_n(\varepsilon) = \frac{\lvert t \rvert^3 \varepsilon}{6} + t^2 L_n(\varepsilon) . $$ {#eq:lind-sum-bound}
Theo phần 2 của @prop:lind-lyapunov-implies, $m_n = \max_k \sigma_{n,k}^2 \to 0$. Đặt $x_k = t^2 \sigma_{n,k}^2 / 2$. Với $n$ lớn, mọi $x_k$ đều nằm trong $[0, 1]$, nên các số $1 - x_k$ và $\varphi_{n,k}(t)$ nằm trong đĩa đơn vị. Theo @lem:chf-power-gap và @eq:lind-sum-bound,
$$ \Big\lvert \prod_k \varphi_{n,k}(t) - \prod_k (1 - x_k) \Big\rvert \le \frac{\lvert t \rvert^3 \varepsilon}{6} + t^2 L_n(\varepsilon) . $$
Tiếp theo, ta so sánh $1 - x_k$ với $e^{-x_k}$. Với $x \ge 0$, $0 \le e^{-x} - 1 + x \le x^2/2$. Lại theo @lem:chf-power-gap,
$$ \Big\lvert \prod_k (1 - x_k) - \prod_k e^{-x_k} \Big\rvert \le \sum_k \frac{x_k^2}{2} \le \frac{\max_k x_k}{2} \sum_k x_k = \frac{t^2 m_n}{4} \cdot \frac{t^2}{2} \to 0 . $$
Tích cuối cùng là $e^{-\sum_k x_k} = e^{-t^2/2}$. Gộp lại, $\limsup_n \lvert \varphi_{S_n}(t) - e^{-t^2/2} \rvert \le \lvert t \rvert^3 \varepsilon / 6$ với mọi $\varepsilon > 0$, nên $\varphi_{S_n}(t) \to e^{-t^2/2}$. Theo @thm:chf-levy-continuity, $S_n \Rightarrow Z$.

Phần 2. Đặt $z_k = \varphi_{n,k}(t) - 1$. Theo @prop:chf-taylor-bound với $n = 1$ và $\mathbb{E} X_{n,k} = 0$, ta có $\lvert z_k \rvert \le t^2 \sigma_{n,k}^2 / 2$. Vậy $\max_k \lvert z_k \rvert \le t^2 m_n / 2 \to 0$, và $\sum_k \lvert z_k \rvert \le t^2/2$. Các số $e^{z_k}$ nằm trong đĩa đơn vị, vì $\operatorname{Re} z_k \le 0$. Với $\lvert z \rvert \le 1$, $\lvert e^z - 1 - z \rvert \le \lvert z \rvert^2 \sum_{j \ge 2} 1/j! \le \lvert z \rvert^2$. Theo @lem:chf-power-gap, với $n$ lớn,
$$ \Big\lvert \prod_k \varphi_{n,k}(t) - e^{\sum_k z_k} \Big\rvert \le \sum_k \lvert z_k \rvert^2 \le \max_k \lvert z_k \rvert \cdot \frac{t^2}{2} \to 0 . $$
Vì $S_n \Rightarrow Z$ và $\cos$, $\sin$ là các hàm liên tục bị chặn, $\prod_k \varphi_{n,k}(t) \to e^{-t^2/2}$. Vậy $e^{\sum_k z_k} \to e^{-t^2/2}$, và lấy môđun ta được $\sum_k \operatorname{Re} z_k \to -t^2/2$, tức là
$$ \sum_k \mathbb{E}\big[ 1 - \cos(t X_{n,k}) \big] \to \frac{t^2}{2} . $$
Bây giờ cố định $\varepsilon > 0$ và tách mỗi kỳ vọng theo biến cố $\lvert X_{n,k} \rvert \le \varepsilon$. Trên biến cố này, $1 - \cos y \le y^2/2$ cho cận $(t^2/2) \mathbb{E}[X_{n,k}^2 \mathbf{1}\{\lvert X_{n,k} \rvert \le \varepsilon\}]$, và tổng theo $k$ của các cận này là $(t^2/2)(1 - L_n(\varepsilon))$. Trên phần bù, $1 - \cos y \le 2$, và theo bất đẳng thức Chebyshev, tổng theo $k$ không vượt quá $2 \sum_k \sigma_{n,k}^2 / \varepsilon^2 = 2/\varepsilon^2$. Vậy
$$ \frac{t^2}{2} - o(1) \le \frac{t^2}{2} \big(1 - L_n(\varepsilon)\big) + \frac{2}{\varepsilon^2} , \qquad \text{nên} \qquad \limsup_n L_n(\varepsilon) \le \frac{4}{t^2 \varepsilon^2} . $$
Điều này đúng với mọi $t$, nên $L_n(\varepsilon) \to 0$.
:::

Phần 2 cần điều kiện Feller. Không có nó, một số hạng lớn có thể có phân phối chuẩn chính xác, và khi đó tổng có phân phối chuẩn vì một lý do chẳng liên quan gì tới điều kiện Lindeberg. @sec:lind-examples đưa ra một mảng như vậy. Chứng minh của phần 1 chỉ dùng cận @eq:lind-sum-bound và các tích. Với điều kiện Lyapunov cho $\delta = 1$, cùng các bước đó cho cận tường minh $\lvert \varphi_{S_n}(t) - e^{-t^2/2} \rvert \le (\lvert t \rvert^3/6) \sum_k \mathbb{E} \lvert X_{n,k} \rvert^3 + t^4 m_n / 8$ khi $t^2 m_n \le 4$. Điều kiện này làm cho mỗi thừa số $1 - t^2 \sigma_{n,k}^2/2$ có giá trị tuyệt đối không vượt quá $1$.

## Chứng minh bằng phép thay của Lindeberg

Lindeberg không dùng hàm đặc trưng. Ông thay các số hạng bằng các biến chuẩn có cùng phương sai, mỗi lần một số hạng, và chặn độ thay đổi ở mỗi bước. Một ví dụ cụ thể cho thấy các bước này.

::: example ex:lind-replacement-steps (Hai mươi dấu, thay từng dấu một)
Cho $X_1, \ldots, X_{20}$ là các dấu cân đối nhân với $1/\sqrt{20}$, và cho $Z_1, \ldots, Z_{20}$ là các biến $N(0, 1/20)$ độc lập. Đặt $H_j = Z_1 + \cdots + Z_j + X_{j+1} + \cdots + X_{20}$, nên $H_0 = S_{20}$, và $H_{20}$ là chuẩn tắc. Với $f(x) = \cos(tx)$, tính độc lập cho
$$ \mathbb{E} f(H_j) = e^{-t^2 j/40} \cos\Big(\frac{t}{\sqrt{20}}\Big)^{20 - j} . $$
Với $t = 2$, giá trị này tăng từ $0.12613$ tại $j = 0$ lên $e^{-2} = 0.13534$ tại $j = 20$, và mỗi bước thay đổi nó nhiều nhất $0.00048$. @fig:lind-replacement vẽ các bước với $t = 1, 2, 3$.
:::

::: figure fig:lind-replacement {fig=p3-lind-replacement width=1.0 panels=3}
Kỳ vọng $\mathbb{E} \cos(t H_j)$ của @ex:lind-replacement-steps, theo số $j$ số hạng đã được thay bằng biến chuẩn, với (a) $t = 1$, (b) $t = 2$ và (c) $t = 3$ (các chấm). Mỗi đường đi bằng các bước nhỏ từ giá trị ứng với tổng các dấu ($j = 0$) tới giá trị chuẩn $e^{-t^2/2}$ ($j = 20$, các đường nét đứt).
:::

::: theorem thm:lind-replacement (Cận thay thế của Lindeberg)
Cho $X_1, \ldots, X_m$ độc lập với các kỳ vọng $0$, các phương sai $\sigma_k^2$ và $\sum_k \sigma_k^2 = 1$, và cho $S = X_1 + \cdots + X_m$. Cho $f : \mathbb{R} \to \mathbb{R}$ bị chặn với ba đạo hàm liên tục bị chặn, và cho $Z$ là chuẩn tắc. Với mỗi $\varepsilon > 0$,
$$ \lvert \mathbb{E} f(S) - \mathbb{E} f(Z) \rvert \le \lVert f''' \rVert \Big( \frac{\varepsilon}{6} + 0.27 \max_k \sigma_k \Big) + \lVert f'' \rVert \sum_k \mathbb{E}\big[ X_k^2 \, \mathbf{1}\{\lvert X_k \rvert > \varepsilon\} \big] , $$
trong đó $\lVert g \rVert = \sup_x \lvert g(x) \rvert$.
:::

::: proof
Lấy các $Z_k \sim N(0, \sigma_k^2)$ độc lập, độc lập với các $X_k$, trên một không gian tích. Theo @prop:chf-sum, $Z_1 + \cdots + Z_m$ có hàm đặc trưng $\prod_k e^{-\sigma_k^2 t^2/2} = e^{-t^2/2}$, nên nó có phân phối của $Z$. Đặt
$$ U_j = Z_1 + \cdots + Z_{j-1} + X_{j+1} + \cdots + X_m . $$
Khi đó $U_1 + X_1 = S$, $U_j + Z_j = U_{j+1} + X_{j+1}$, và $U_m + Z_m = Z_1 + \cdots + Z_m$. Tổng là một tổng lồng nhau:
$$ \mathbb{E} f(S) - \mathbb{E} f(Z) = \sum_{j=1}^{m} \big( \mathbb{E} f(U_j + X_j) - \mathbb{E} f(U_j + Z_j) \big) . $$
Theo định lý Taylor, $f(u + x) = f(u) + f'(u) x + f''(u) x^2/2 + R(u, x)$, trong đó
$$ \lvert R(u, x) \rvert \le \min\Big( \lVert f'' \rVert x^2, \ \frac{\lVert f''' \rVert \lvert x \rvert^3}{6} \Big) . $$
Cận thứ nhất đến từ dạng $R = (f''(\xi) - f''(u)) x^2/2$ của phần dư, và cận thứ hai từ dạng chứa $f'''$. Biến $U_j$ độc lập với $X_j$ và với $Z_j$, và $X_j$ và $Z_j$ có cùng kỳ vọng $0$ và cùng phương sai. Theo @thm:expectation-product-independent, các số hạng chứa $f'(U_j)$ và $f''(U_j)$ triệt tiêu nhau trong hiệu, và
$$ \lvert \mathbb{E} f(U_j + X_j) - \mathbb{E} f(U_j + Z_j) \rvert \le \mathbb{E} \lvert R(U_j, X_j) \rvert + \mathbb{E} \lvert R(U_j, Z_j) \rvert . $$
Với $X_j$, dùng cận chứa $f'''$ trên biến cố $\lvert X_j \rvert \le \varepsilon$, nơi $\lvert X_j \rvert^3 \le \varepsilon X_j^2$, và cận chứa $f''$ trên phần bù của nó:
$$ \mathbb{E} \lvert R(U_j, X_j) \rvert \le \frac{\lVert f''' \rVert \varepsilon \sigma_j^2}{6} + \lVert f'' \rVert \mathbb{E}\big[ X_j^2 \, \mathbf{1}\{\lvert X_j \rvert > \varepsilon\} \big] . $$
Với $Z_j$, dùng cận chứa $f'''$ và $\mathbb{E} \lvert Z_j \rvert^3 = \sigma_j^3 \cdot 4/\sqrt{2\pi}$:
$$ \mathbb{E} \lvert R(U_j, Z_j) \rvert \le \frac{\lVert f''' \rVert}{6} \cdot \frac{4}{\sqrt{2\pi}} \, \sigma_j^3 \le 0.27 \lVert f''' \rVert \sigma_j^2 \max_k \sigma_k . $$
Cộng theo $j$ và dùng $\sum_j \sigma_j^2 = 1$.
:::

Trong @ex:lind-replacement-steps với $t = 2$, cận cho một bước là $\lVert f''' \rVert (\mathbb{E} \lvert X_j \rvert^3 + \mathbb{E} \lvert Z_j \rvert^3)/6 = 8 \cdot (1 + 1.596) \cdot 20^{-3/2} / 6 = 0.0387$. Các bước thực tế nhỏ hơn $80$ lần. Lý do là một dấu cân đối và một biến chuẩn còn có cùng mômen bậc ba $0$, nên độ thay đổi ở mỗi bước là bậc bốn.

::: corollary cor:lind-replacement-clt (Chứng minh phần 1 bằng phép thay)
Nếu một mảng tam giác thỏa mãn điều kiện Lindeberg, thì $\mathbb{P}(S_n \le x) \to \Phi(x)$ với mọi $x$, nên $S_n \Rightarrow Z$.
:::

::: proof
Đặt $g(u) = 1$ với $u \le 0$, $g(u) = 0$ với $u \ge 1$, và $g(u) = 1 - 140 \int_0^u v^3 (1 - v)^3 \, dv$ với $0 \le u \le 1$. Hằng số này làm cho $g(1) = 0$, và $g'$, $g''$ và $g'''$ triệt tiêu tại $0$ và $1$, nên $g$ có ba đạo hàm liên tục bị chặn. Cố định $x$ và $\delta > 0$, và đặt $f(y) = g((y - x)/\delta)$. Khi đó $\mathbf{1}\{y \le x\} \le f(y) \le \mathbf{1}\{y \le x + \delta\}$, $\lVert f'' \rVert = \lVert g'' \rVert / \delta^2$ và $\lVert f''' \rVert = \lVert g''' \rVert / \delta^3$. Theo @thm:lind-replacement,
$$ \mathbb{P}(S_n \le x) \le \mathbb{E} f(S_n) \le \Phi(x + \delta) + \frac{\lVert g''' \rVert}{\delta^3} \Big( \frac{\varepsilon}{6} + 0.27 \sqrt{m_n} \Big) + \frac{\lVert g'' \rVert}{\delta^2} L_n(\varepsilon) . $$
Ở đây $m_n \to 0$ theo @prop:lind-lyapunov-implies và $L_n(\varepsilon) \to 0$. Vì $\varepsilon$ tùy ý, $\limsup_n \mathbb{P}(S_n \le x) \le \Phi(x + \delta)$. Hàm $y \mapsto g((y - x + \delta)/\delta)$ nằm giữa $\mathbf{1}\{y \le x - \delta\}$ và $\mathbf{1}\{y \le x\}$, và cùng các bước đó cho $\liminf_n \mathbb{P}(S_n \le x) \ge \Phi(x - \delta)$. Cho $\delta \to 0$, và dùng @prop:wconv-cdf.
:::

Chứng minh bằng phép thay còn có một công dụng thứ hai. Nó chặn trực tiếp $\mathbb{E} f(S)$ với mỗi $f$ có ba đạo hàm bị chặn, và với vài thay đổi nhỏ, nó áp dụng được cho các hàm trơn của nhiều biến độc lập, chứ không chỉ cho tổng của chúng.

::: check chk:lind-theorem
1. Trong phần 1 của chứng minh @thm:lind-lindeberg-feller, điều kiện Lindeberg được dùng ở đâu, và điều kiện Feller ở đâu?
2. Trong @thm:lind-replacement, cho $S = Z$ là một số hạng chuẩn tắc duy nhất. Cận nói gì, và giá trị thật của vế trái là bao nhiêu?
3. Giải thích vì sao hàm $g$ của @cor:lind-replacement-clt cần lũy thừa $3$ trong $v^3 (1 - v)^3$, và vì sao lũy thừa $1$ không dùng được.
:::
