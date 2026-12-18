---
title: Tích phân trên một tập và phép đổi biến
source: content/N6-measure/05-lebesgue-integral/06-lint-functional.md
source_hash: "c52f1124"
translator: agent
reviewed_by: ""
---

Mục này lấy tích phân trên một phần của không gian và chuyển một tích phân dọc theo một ánh xạ. Kết quả cuối cho thấy một hàm khả tích có tích phân nhỏ trên mọi tập có độ đo nhỏ.

## Tích phân trên một tập

::: definition def:lint-set-integral (Tích phân trên một tập)
Cho $A$ là một tập đo được. Với một hàm đo được $f \ge 0$, và với một hàm khả tích $f$,
$$ \int_A f \, d\mu = \int_X f \mathbf{1}_A \, d\mu . $$
:::

Với $f \ge 0$, ánh xạ $A \mapsto \int_A f \, d\mu$ cộng tính trên các tập rời nhau theo @thm:lint-additive, vì $f \mathbf{1}_{A \cup B} = f \mathbf{1}_A + f \mathbf{1}_B$. Chương 6 chứng minh rằng nó là một độ đo. Với $f$ đơn giản, đây là độ đo $\nu$ của @sec:lint-simple. Với $f$ trên $[a, b]$ ta viết $\int_a^b f(x) \, dx$, như trong @thm:lint-riemann.

## Độ đo ảnh

Độ đo ảnh $T_*\mu$ của @def:mfn-image chuyển khối lượng của $\mu$ dọc theo $T$. Để lấy tích phân của $g$ theo $T_*\mu$, ta có thể lấy tích phân của $g \circ T$ theo $\mu$.

::: proposition prop:lint-translation (Phép đổi biến)
1. Cho $T : X \to Y$ đo được và $g : Y \to [0, \infty]$ đo được. Khi đó $\int_Y g \, d(T_*\mu) = \int_X g \circ T \, d\mu$. Điều tương tự đúng với mọi $g$ khả tích theo $T_*\mu$, và khi đó $g \circ T$ khả tích theo $\mu$.
2. Với $f$ khả tích trên $\mathbb{R}^n$ và $y \in \mathbb{R}^n$, $\int f(x + y) \, dx = \int f(x) \, dx$.
3. Với $f$ khả tích trên $\mathbb{R}^n$ và $r \ne 0$, $\int f(rx) \, dx = |r|^{-n} \int f(x) \, dx$.
:::

::: proof
1. Với $g = \mathbf{1}_B$, cả hai vế đều bằng $\mu(T^{-1}(B)) = T_*\mu(B)$, vì $\mathbf{1}_B \circ T = \mathbf{1}_{T^{-1}(B)}$. Cả hai vế tuyến tính theo $g$ với $g \ge 0$ đơn giản (@prop:lint-well-defined), nên chúng bằng nhau với $g$ đơn giản. Với $g \ge 0$ đo được, lấy các hàm bậc thang $\varphi_n \uparrow g$ (@thm:mfn-simple-approx). Khi đó các $\varphi_n \circ T$ là hàm đơn giản và tăng tới $g \circ T$, và @thm:lint-simple-increasing cho cùng một giới hạn ở hai vế. Với một $g$ khả tích, áp dụng điều này cho $|g|$, $g^+$ và $g^-$, và để ý rằng $(g \circ T)^+ = g^+ \circ T$.
2. Cho $T(x) = x + y$. Khi đó $T_*m(E) = m(E - y) = m(E)$ theo @prop:omeas-dilation, nên $T_*m = m$. Phần 1 cho $\int f \circ T \, dm = \int f \, d(T_*m) = \int f \, dm$.
3. Cho $T(x) = rx$. Khi đó $T_*m(E) = m(r^{-1}E) = |r|^{-n} m(E)$, nên $T_*m = |r|^{-n} m$. Với một hằng số $c > 0$, $\int f \, d(cm) = c \int f \, dm$, trước hết cho các hàm chỉ thị, rồi cho các hàm đơn giản, rồi nhờ các hàm bậc thang. Phần 1 hoàn tất chứng minh.
:::

Chẳng hạn, $\int_0^1 \sqrt{2x} \, dx = \frac12 \int_0^2 \sqrt{u} \, du$ theo phần 3 với $r = 2$ và $f = \sqrt{u} \, \mathbf{1}_{[0, 2]}(u)$. Cả hai vế đều bằng $\frac{\sqrt{2}\cdot 2}{3}$. Trong xác suất, phần 1 là quy tắc $\mathbb{E}[g(X)] = \int g \, d\mu_X$ cho một biến ngẫu nhiên $X$ có phân phối $\mu_X$.

## Tính liên tục tuyệt đối

Một hàm khả tích có thể lớn, nhưng chỉ trên một tập có độ đo nhỏ. @fig:lint-absolute-continuity cho thấy điều này với $f(x) = x^{-1/2}$ trên $(0, 1]$, một hàm không bị chặn. Tích phân của nó trên $(0, \delta)$ là
$$ \int_0^\delta x^{-1/2} \, dx = 2 \sqrt{\delta} , $$
và số này tiến tới $0$ cùng với $\delta$. Điều tương tự đúng với mọi hàm khả tích.

::: figure fig:lint-absolute-continuity {fig=n6-lint-absolute-continuity width=0.8}
Hàm $x^{-1/2}$, vẽ trên $(0, 0.2]$ và bị cắt ở độ cao $8$, với diện tích trên $(0, \delta)$ được tô màu cho $\delta = 0.04$ và $\delta = 0.01$. Hàm không bị chặn gần $0$, nhưng các diện tích là $0.4$ và $0.2$, và chúng tiến tới $0$ cùng với $\delta$.
:::

::: theorem thm:lint-absolute-continuity (Tính liên tục tuyệt đối của tích phân)
Cho $f$ khả tích. Với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho $\int_A |f| \, d\mu < \varepsilon$ với mọi tập đo được $A$ có $\mu(A) < \delta$.
:::

::: proof
Theo @def:lint-nonnegative có một hàm đơn giản $\varphi$ với $0 \le \varphi \le |f|$ và $\int \varphi \, d\mu > \int |f| \, d\mu - \varepsilon/2$. Khi đó $\int (|f| - \varphi) \, d\mu < \varepsilon/2$, vì $\int |f| = \int (|f| - \varphi) + \int \varphi$ theo @thm:lint-additive. Một hàm đơn giản nhận hữu hạn giá trị, nên $\varphi \le M$ với một $M > 0$ nào đó. Đặt $\delta = \varepsilon / (2M)$. Nếu $\mu(A) < \delta$ thì
$$ \int_A |f| \, d\mu = \int_A (|f| - \varphi) \, d\mu + \int_A \varphi \, d\mu < \frac{\varepsilon}{2} + M \mu(A) < \varepsilon . $$
:::

Tính chất này là **tính liên tục tuyệt đối của tích phân**. Chứng minh tách $|f|$ thành một phần bị chặn và một phần có tích phân nhỏ. Tính chất này cho một chứng minh nhanh rằng $F(x) = \int_a^x f(t) \, dt$ liên tục với $f$ khả tích, vì $|F(y) - F(x)| \le \int_x^y |f| \, dt$ và $m([x, y]) = y - x$.

::: check chk:lint-functional
1. Tính $\int_{\mathbb{R}} e^{-|x - 5|} \, dx$ từ $\int_{\mathbb{R}} e^{-|x|} \, dx = 2$.
2. Cho $T(x) = x^2$ trên $[0, 1]$ với độ đo Lebesgue. $\int_{[0, 1]} y \, d(T_*m)(y)$ bằng bao nhiêu?
3. Hãy cho $\delta$ trong @thm:lint-absolute-continuity với $f = x^{-1/2}$ trên $(0, 1]$ và $\varepsilon = 0.1$.
:::
