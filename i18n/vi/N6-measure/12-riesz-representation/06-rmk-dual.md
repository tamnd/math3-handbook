---
title: "Đối ngẫu của $C_0(X)$ và hội tụ yếu"
source: content/N6-measure/12-riesz-representation/06-rmk-dual.md
source_hash: "d20c92eb"
translator: agent
reviewed_by: ""
---

Một hàm liên tục $f : X \to \mathbb{R}$ triệt tiêu tại vô cùng nếu tập $\{|f| \ge \varepsilon\}$ compact với mọi $\varepsilon > 0$. Các hàm này lập thành không gian $C_0(X)$, với chuẩn đều $\lVert f \rVert_X$. Trên $\mathbb{R}$, $e^{-x^2}$ thuộc $C_0(\mathbb{R})$ và không thuộc $C_c(\mathbb{R})$, còn hằng số $1$ không thuộc không gian nào trong hai không gian đó. Một giới hạn đều của các hàm trong $C_0(X)$ thuộc $C_0(X)$: nếu $\lVert f - g \rVert_X < \varepsilon/2$, thì $\{|f| \ge \varepsilon\}$ là một tập con đóng của tập compact $\{|g| \ge \varepsilon/2\}$.

$C_c(X)$ trù mật trong $C_0(X)$. Cho $f \in C_0(X)$ và $\varepsilon > 0$, và lấy $\varphi$ với $\{|f| \ge \varepsilon\} \prec \varphi$. Khi đó $\varphi f \in C_c(X)$, và $|f - \varphi f| = (1 - \varphi) |f| < \varepsilon$ tại mọi điểm.

Một phiếm hàm tuyến tính bị chặn trên $C_0(X)$ là một ánh xạ tuyến tính $\Lambda$ với $|\Lambda f| \le M \lVert f \rVert_X$ với một $M$ nào đó. Số $M$ nhỏ nhất như vậy là chuẩn $\lVert \Lambda \rVert$ của nó. Các tích phân theo các độ đo có dấu cho những ánh xạ như vậy. Với một độ đo có dấu $\nu$ trên $\mathcal{B}(X)$ (@def:radn-signed) có phân tích Jordan $\nu = \nu^+ - \nu^-$, đặt $\int f \, d\nu = \int f \, d\nu^+ - \int f \, d\nu^-$. Ta gọi $\nu$ là một độ đo Radon có dấu nếu biến phân toàn phần $|\nu| = \nu^+ + \nu^-$ của nó là một độ đo Radon.

::: theorem thm:rmk-dual (Đối ngẫu của $C_0(X)$)
Với một độ đo Radon có dấu $\nu$ trên $X$, ánh xạ $\Lambda_\nu f = \int f \, d\nu$ là một phiếm hàm tuyến tính bị chặn trên $C_0(X)$ với $\lVert \Lambda_\nu \rVert = |\nu|(X)$. Mọi phiếm hàm tuyến tính bị chặn trên $C_0(X)$ là $\Lambda_\nu$ với đúng một độ đo Radon có dấu $\nu$.
:::

Ta chứng minh định lý cho các phiếm hàm dương, tức là những phiếm hàm có $\Lambda f \ge 0$ với $f \ge 0$. Một phiếm hàm dương trên $C_0(X)$ thì bị chặn, và độ đo của nó là một độ đo Radon hữu hạn $\mu$ với $\lVert \Lambda \rVert = \mu(X)$.

::: proof
Cho $\Lambda$ dương trên $C_0(X)$. Giả sử các giá trị $\Lambda f$ với $f \ge 0$ và $\lVert f \rVert_X \le 1$ không bị chặn. Khi đó có các hàm $f_n$ như vậy với $\Lambda f_n \ge 4^n$. Chuỗi $g = \sum_n 2^{-n} f_n$ hội tụ đều, nên $g \in C_0(X)$, và $g \ge 2^{-n} f_n$ cho $\Lambda g \ge 2^n$ với mọi $n$, điều này sai. Vậy $\Lambda f \le M$ với các $f$ này, và $|\Lambda f| \le \Lambda f^+ + \Lambda f^- \le 2M \lVert f \rVert_X$ với mọi $f$.

Trên $C_c(X)$ phiếm hàm này dương, nên @thm:rmk-riesz cho một độ đo Radon $\mu$ với $\Lambda f = \int f \, d\mu$ với $f \in C_c(X)$. Khi đó $\mu(X) = \sup \{\Lambda f : f \prec X\} \le \lVert \Lambda \rVert$. Vậy $\mu$ hữu hạn, và $|\int f \, d\mu| \le \mu(X) \lVert f \rVert_X$ với $f \in C_0(X)$. Hai phiếm hàm bị chặn $\Lambda$ và $f \mapsto \int f \, d\mu$ bằng nhau trên tập trù mật $C_c(X)$, nên chúng bằng nhau trên $C_0(X)$, và $\lVert \Lambda \rVert \le \mu(X)$. Một độ đo thứ hai như vậy sẽ biểu diễn $\Lambda$ trên $C_c(X)$, nên nó bằng $\mu$ theo @thm:rmk-riesz.
:::

Một $\Lambda$ tổng quát tách thành $\Lambda = \Lambda^+ - \Lambda^-$ với các $\Lambda^\pm$ dương [@folland1999, Lemma 7.16]. Đặt $\Lambda^+ f = \sup \{\Lambda g : 0 \le g \le f\}$ với $f \ge 0$, đặt $\Lambda^+ f = \Lambda^+ f^+ - \Lambda^+ f^-$ trong trường hợp tổng quát, và đặt $\Lambda^- = \Lambda^+ - \Lambda$. Các độ đo $\mu^\pm$ của $\Lambda^\pm$ cho $\nu = \mu^+ - \mu^-$. Thật ra $\nu \mapsto \Lambda_\nu$ là một phép đẳng cự lên các phiếm hàm tuyến tính bị chặn trên $C_0(X)$, nên $\nu$ là duy nhất [@folland1999, Theorem 7.17].

## Hội tụ yếu

Định lý đồng nhất các độ đo Radon hữu hạn với các phiếm hàm dương. Vậy ta có thể gọi các độ đo là gần nhau khi các tích phân của các hàm liên tục theo chúng gần nhau.

::: definition def:rmk-weak-convergence (Hội tụ yếu)
Cho $\mu$ và $\mu_1, \mu_2, \dots$ là các độ đo Radon hữu hạn trên $X$. Dãy $\mu_n$ **hội tụ yếu** tới $\mu$ nếu $\int f \, d\mu_n \to \int f \, d\mu$ với mọi hàm liên tục bị chặn $f : X \to \mathbb{R}$.
:::

Nếu ta chỉ thử với $f \in C_c(X)$, sự hội tụ được gọi là hội tụ mờ. Hội tụ mờ cho phép khối lượng thoát ra vô cùng: $\delta_n$ trên $\mathbb{R}$ dần tới $0$ theo nghĩa mờ, nhưng không theo nghĩa yếu (@exr:rmk-dirac-limit). Các tổng Riemann là các tích phân theo các độ đo có hữu hạn nguyên tử.

::: proposition prop:rmk-riemann-sums (Các tổng Riemann như các độ đo)
Cho $\mu_n = \frac1n (\delta_{1/n} + \delta_{2/n} + \dots + \delta_{n/n})$ trên $[0, 1]$. Nếu $|f(x) - f(y)| \le L |x - y|$ trên $[0, 1]$, thì
$$ \Big| \int f \, d\mu_n - \int_0^1 f \, dx \Big| \le \frac{L}{2n} . $$
Các độ đo $\mu_n$ hội tụ yếu tới độ đo Lebesgue trên $[0, 1]$.
:::

::: proof
Hiệu bằng $\sum_{k=1}^{n} \int_{(k-1)/n}^{k/n} (f(k/n) - f(x)) \, dx$. Mỗi số hạng có giá trị tuyệt đối không quá $\int_{(k-1)/n}^{k/n} L (k/n - x) \, dx = L/(2n^2)$, và có $n$ số hạng. Bây giờ cho $f$ liên tục và $\varepsilon > 0$. Nó liên tục đều, nên hàm $g$ bằng $f$ tại các điểm $j/N$ và tuyến tính giữa chúng có $\lVert f - g \rVert_X < \varepsilon$ với một $N$ lớn. Hàm này là Lipschitz với một hằng số $L$ nào đó, nên hiệu đối với $f$ nhỏ hơn $2 \varepsilon + L/(2n)$.
:::

::: algorithm alg:rmk-weak (Tích phân theo độ đo của một tổng Riemann)
1. cho một hàm $f$ trên $[0, 1]$ và $n \ge 1$
2. đặt $s = 0$
3. với $k = 1, \dots, n$
4. | cộng $f(k/n)$ vào $s$
5. trả về $s/n$
:::

```go file=examples/N6/riesz/riesz.go region=weak
s := 0.0
for k := 1; k <= n; k++ {
    s += f(float64(k) / float64(n))
}
return s / float64(n)
```

@fig:rmk-weak cho thấy các độ đo và các sai số. Với $f(x) = x^2$, ta có $L = 2$ và sai số là $\frac1{2n} + \frac1{6n^2}$, khoảng một nửa cận. Với $f(x) = \sin \pi x$ nó gần $\pi/(6n^2)$, vì $f(0) = f(1)$ làm cho tổng bằng công thức hình thang.

::: figure fig:rmk-weak {fig=n6-rmk-weak width=0.95}
Bên trái: các độ đo $\mu_4$, $\mu_8$ và $\mu_{16}$ của @prop:rmk-riemann-sums, vẽ thành các vạch đứng tại các điểm $k/n$. Bên phải: các sai số $|\int f \, d\mu_n - \int_0^1 f \, dx|$ với $n = 4, 8, \dots, 1024$ trên các trục lôgarit, với $x^2$ và $\sin \pi x$, cùng các đường chấm $\frac1{2n}$ và $\pi/(6n^2)$.
:::

Hội tụ yếu không cho hội tụ trên mọi tập Borel. Mỗi $\mu_n$ tập trung trên các điểm hữu tỉ, nên $\mu_n(\mathbb{Q} \cap [0, 1]) = 1$ với mọi $n$, trong khi giới hạn cho tập này độ đo $0$.

::: check chk:rmk-dual
1. Hàm $f(x) = 1/(1 + x^2)$ có thuộc $C_0(\mathbb{R})$ không? Còn $\sin x$ thì sao?
2. Cho $\Lambda f = 2 f(0)$ trên $C_0(\mathbb{R})$. Tìm độ đo của nó và $\lVert \Lambda \rVert$.
3. Tìm giới hạn yếu của $\frac12 (\delta_{-1/n} + \delta_{1/n})$ trên $\mathbb{R}$.
:::
