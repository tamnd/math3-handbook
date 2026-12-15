---
title: Lời giải
source: content/P1-probability/08-conditional-expectation/solutions.md
source_hash: "f50e2770"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ce-discrete
1. Khi biết $X = 0$, hai lần tung cuối quyết định $Y$, nên $Y$ có các giá trị 0, 1, 2 với các xác suất $\frac14, \frac12, \frac14$. Khi biết $Y = 3$, các ô $(1, 3)$ và $(2, 3)$ của @fig:ce-table đều chứa $\frac{2}{16}$, nên $X$ là 1 hoặc 2 với xác suất $\frac12$ mỗi giá trị.
2. Sáu cặp $(1, 6), \ldots, (6, 1)$ có tổng 7 và có xác suất bằng nhau, nên $p_{X \mid S}(x \mid 7) = \frac16$ với $x = 1, \ldots, 6$, và $\mathbb{E}[X \mid S = 7] = 3.5$.
3. Không. Tổng theo $y$ bằng 1 với mỗi $x$, nhưng tổng theo $x$ thì không nhất thiết. Trong @fig:ce-table, $p_{Y \mid X}(0 \mid x)$ là $\frac14, 0, 0$ với $x = 0, 1, 2$, có tổng $\frac14$.
:::

::: answer chk:ce-densities
1. $f_X(x) = \int_0^x 2 \, dy = 2x$ với $0 < x < 1$. Vậy $f_{Y \mid X}(y \mid x) = \frac{2}{2x} = \frac1x$ với $0 < y < x$: khi biết $X = x$, biến $Y$ đều trên $(0, x)$, và $\mathbb{E}[Y \mid X = x] = \frac x2$.
2. $f_{X,Y}(x, y) = f_X(x) f_{Y \mid X}(y \mid x) = \frac1x$ với $0 < y < x < 1$. Khi đó $f_Y(y) = \int_y^1 \frac{dx}{x} = -\ln y$ với $0 < y < 1$.
3. $\mathbb{P}(K = 1) = \int_0^1 p \, dp = \frac12$ và $\mathbb{P}(K = 0) = \int_0^1 (1 - p) \, dp = \frac12$.
:::

::: answer chk:ce-tower
1. $\mathbb{E}[XY] = \mathbb{E}[\mathbb{E}[XY \mid X]] = \mathbb{E}[X \, \mathbb{E}[Y \mid X]] = \mathbb{E}[X(X + 1)]$. Ở đây $X$ có phân phối nhị thức với $n = 2$ và $p = \frac12$, nên $\mathbb{E}[X] = 1$ và $\mathbb{E}[X^2] = \frac12 + 1 = \frac32$. Vậy $\mathbb{E}[XY] = \frac52$.
2. Khi biết $N = n$, kỳ vọng của doanh thu là $20n$, nên $\mathbb{E}[\text{doanh thu}] = \mathbb{E}[20N] = 1000$ euro.
3. Theo tính tuyến tính và quy tắc tháp, $\mathbb{E}[Y - \mathbb{E}[Y \mid X]] = \mathbb{E}[Y] - \mathbb{E}[\mathbb{E}[Y \mid X]] = \mathbb{E}[Y] - \mathbb{E}[Y] = 0$.
:::

::: answer chk:ce-variance
1. Bình phương các độ lệch so với các trung bình theo loại đất 3, 6, 9 là 1, 0, 0, 1 và 4, 1, 1, 4 và 9, 1, 1, 9, nên các phương sai là $\frac12$, $\frac52$ và 5. Phần trong nhóm là $\frac13 (\frac12 + \frac52 + 5) = \frac83$. Phần giữa các nhóm là $\frac13 (9 + 0 + 9) = 6$. Mười hai bình phương độ lệch so với 6 có tổng 104, nên toàn phần là $\frac{104}{12} = \frac{26}{3} = \frac83 + 6$.
2. $\mathbb{E}[Y \mid X] = \frac X2$ và $\operatorname{Var}(Y \mid X) = \frac{X^2}{12}$. Vậy $\operatorname{Var}(Y) = \mathbb{E}[\frac{X^2}{12}] + \operatorname{Var}(\frac X2) = \frac{1}{36} + \frac{1}{48} = \frac{7}{144}$.
3. Với $X$ và $Y$ độc lập, $\mathbb{E}[Y \mid X] = \mathbb{E}[Y]$ là hằng số, nên phương sai của nó bằng 0. Đẳng thức chỉ xảy ra khi $\operatorname{Var}(Y) = 0$, tức là khi $Y$ là hằng số với xác suất 1.
:::

::: answer chk:ce-best-predictor
1. Dự đoán tốt nhất là $\mathbb{E}[Y \mid X] = X + 1$. Sai số bình phương trung bình của nó là $\mathbb{E}[\operatorname{Var}(Y \mid X)] = \frac12$, vì hai lần tung cuối có phương sai $\frac12$ bất kể $X$ là bao nhiêu.
2. $\mathbb{E}[Y \mid X = 2] = 0.5 \cdot 2 = 1$, với sai số bình phương trung bình $1 - 0.25 = 0.75$. Theo tính đối xứng, cũng có $\mathbb{E}[X \mid Y = 2] = 1$.
3. Dự đoán tuyến tính tốt nhất là dự đoán tốt nhất trong họ nhỏ hơn gồm các hàm $a + bX$. Trong hình tròn, $\operatorname{Cov}(X, Y) = 0$, nên dự đoán tuyến tính tốt nhất là hằng số $\mathbb{E}[Y] = \frac{4}{3\pi}$, với sai số $\operatorname{Var}(Y) \approx 0.0699$. Đường cong $\frac12 \sqrt{1 - x^2}$ có sai số $\frac{1}{16} = 0.0625$.
:::

::: answer chk:ce-general
1. Với $B = \{x\}$, tính chất 2 nói rằng $\mathbb{E}[Y \mathbf{1}_{\{X = x\}}] = g(x) \, p_X(x)$. Chia cho $p_X(x) > 0$: $g(x) = \mathbb{E}[Y \mathbf{1}_{\{X = x\}}] / \mathbb{P}(X = x) = \mathbb{E}[Y \mid X = x]$.
2. Ánh xạ $x \mapsto x^3$ có ánh xạ ngược liên tục $t \mapsto t^{1/3}$, nên $X$ và $X^3$ quyết định cùng những biến cố. Ánh xạ $x \mapsto x^2$ làm mất dấu. Với $X = \pm 1$ với các xác suất $\frac12$ và $Y = X$, ta có $\mathbb{E}[Y \mid X] = X$ nhưng $\mathbb{E}[Y \mid X^2] = 0$.
3. Dải có xác suất $\frac{1}{4\pi} \cdot 2\pi \int_{-\varepsilon}^{\varepsilon} \cos \varphi \, d\varphi = \sin \varepsilon$. Hai múi có xác suất $\frac{1}{4\pi} \cdot 4\varepsilon \int_{-\pi/2}^{\pi/2} \cos \varphi \, d\varphi = \frac{2\varepsilon}{\pi}$.
:::

::: answer chk:ce-random-sums
1. Số tiền thu được là $2N$, với kỳ vọng 60 euro và phương sai $4 \cdot 25 = 100$. Với 2 hoặc 3 euro, $\mu = 2.5$ và $\sigma^2 = 0.25$, nên @thm:wald-identity cho kỳ vọng $30 \cdot 2.5 = 75$ và phương sai $30 \cdot 0.25 + 6.25 \cdot 25 = 163.75$.
2. Cho $N$ là lần tung ra mặt ngửa đầu tiên, một thời điểm dừng với $\mathbb{E}[N] = 2$. Số lần mặt sấp là $S = X_1 + \cdots + X_N$, và đẳng thức Wald cho $\mathbb{E}[S] = 2 \cdot \frac12 = 1$.
3. Để biết lần tung thứ $n$ đến ngay trước lần mặt ngửa đầu tiên, ta phải thấy lần tung thứ $n + 1$. Biến cố $\{N = n\}$ không được quyết định bởi $X_1, \ldots, X_n$.
:::

## Bài tập

::: solution exr:ce-table
1. Hàng $x = 0$ có tổng 0.4, nên $p_{Y \mid X}(\cdot \mid 0)$ gán $\frac14, \frac12, \frac14$ cho $y = 0, 1, 2$. Hàng $x = 1$ có tổng 0.6, nên $p_{Y \mid X}(\cdot \mid 1)$ gán $\frac13, \frac16, \frac12$.
2. $\mathbb{E}[Y \mid X = 0] = \frac12 + 2 \cdot \frac14 = 1$ và $\mathbb{E}[Y \mid X = 1] = \frac16 + 2 \cdot \frac12 = \frac76$. Vậy $\mathbb{E}[Y \mid X] = 1 + \frac X6$. Quy tắc tháp cho $0.4 \cdot 1 + 0.6 \cdot \frac76 = 1.1$, và tính trực tiếp, $\mathbb{E}[Y] = 0.3 + 2 \cdot 0.4 = 1.1$.
3. Cột $y = 2$ có tổng 0.4, nên $p_{X \mid Y}(0 \mid 2) = \frac14$ và $p_{X \mid Y}(1 \mid 2) = \frac34$.
4. Không: hai phân phối có điều kiện trong phần 1 khác nhau. Chẳng hạn, $\mathbb{P}(X = 0, Y = 0) = 0.1$, nhưng $\mathbb{P}(X = 0) \, \mathbb{P}(Y = 0) = 0.4 \cdot 0.3 = 0.12$.
:::

::: solution exr:ce-density
1. $f_X(x) = \int_0^1 (x + y) \, dy = x + \frac12$, nên $f_{Y \mid X}(y \mid x) = \frac{x + y}{x + 1/2}$ với $0 \le y \le 1$.
2. $\mathbb{E}[Y \mid X = x] = \frac{\int_0^1 y(x + y) \, dy}{x + 1/2} = \frac{x/2 + 1/3}{x + 1/2} = \frac{3x + 2}{6x + 3}$. Quy tắc tháp cho $\int_0^1 (\frac x2 + \frac13) \, dx = \frac14 + \frac13 = \frac{7}{12}$. Tính trực tiếp, $f_Y(y) = y + \frac12$ và $\mathbb{E}[Y] = \frac13 + \frac14 = \frac{7}{12}$.
3. $\mathbb{P}(Y > \frac12 \mid X = 0) = \int_{1/2}^1 2y \, dy = \frac34$ và $\mathbb{P}(Y > \frac12 \mid X = 1) = \frac23 \int_{1/2}^1 (1 + y) \, dy = \frac23 \cdot \frac78 = \frac{7}{12}$.
:::

::: solution exr:ce-dice
1. $X_2$ độc lập với $X_1$, nên $\mathbb{E}[S \mid X_1] = X_1 + \mathbb{E}[X_2] = X_1 + \frac72$, và $\operatorname{Var}(S \mid X_1) = \operatorname{Var}(X_2) = \frac{35}{12}$.
2. Các cặp $(3, 6), (4, 5), (5, 4), (6, 3)$ có tổng 9 và có xác suất bằng nhau. Vậy khi biết $S = 9$, $X_1$ đều trên $\{3, 4, 5, 6\}$.
3. Các cặp $(X_1, X_2)$ và $(X_2, X_1)$ có cùng phân phối đồng thời, và $S$ là cùng một hàm của cả hai. Vậy $X_1$ và $X_2$ có cùng phân phối có điều kiện khi biết $S = s$, và cùng kỳ vọng có điều kiện. Khi đó $2 \, \mathbb{E}[X_1 \mid S] = \mathbb{E}[X_1 + X_2 \mid S] = S$.
:::

::: solution exr:ce-two-heads
1. Nếu lần tung đầu là mặt sấp, ta bắt đầu lại sau một lần tung: kỳ vọng là $1 + m$. Nếu hai lần tung đầu đều là mặt ngửa thì $T = 2$. Nếu chúng là mặt ngửa, mặt sấp, ta bắt đầu lại sau hai lần tung: kỳ vọng là $2 + m$. Các trường hợp này có xác suất $\frac12, \frac14, \frac14$. Vậy $m = \frac12 + \frac m2 + \frac12 + \frac12 + \frac m4$, nên $\frac m4 = \frac32$ và $m = 6$.
2. Các cặp lần tung $(1, 2), (3, 4), \ldots$ độc lập, và mỗi cặp là hai mặt ngửa với xác suất $\frac14$. Nếu $T > 2k$ thì không cặp nào trong $k$ cặp đầu là hai mặt ngửa, nên $\mathbb{P}(T > 2k) \le (\frac34)^k$. Theo @prop:tail-formula, $\mathbb{E}[T] = \sum_{n \ge 0} \mathbb{P}(T > n) \le 2 \sum_{k \ge 0} (\frac34)^k = 8$.
3. Chờ lần mặt ngửa đầu tiên (kỳ vọng 2), rồi chờ lần mặt sấp đầu tiên (thêm kỳ vọng 2): kỳ vọng là 4. Với mẫu mặt ngửa, mặt ngửa, một mặt sấp sau một mặt ngửa làm mất tiến độ; với mẫu mặt ngửa, mặt sấp, một mặt ngửa thứ hai vẫn giữ tiến độ.
4. Với $q = 1 - p$, cùng lập luận cho $m = q(1 + m) + 2p^2 + pq(2 + m)$. Khi đó $m(1 - q - pq) = q + 2p^2 + 2pq = 1 + p$, và $1 - q - pq = p^2$. Vậy $\mathbb{E}[T] = \frac{1 + p}{p^2}$, bằng 6 khi $p = \frac12$.
:::

::: solution exr:ce-normal-regression
1. Theo đơn vị chuẩn, $x = \frac{189 - 175}{7} = 2$, nên người con trai có chiều cao trung bình $175 + 0.5 \cdot 2 \cdot 7 = 182$ cm. Độ lệch chuẩn có điều kiện là $7 \sqrt{1 - 0.25} \approx 6.06$ cm.
2. $\mathbb{P}(Y > 189 \mid X = 189) = 1 - \Phi\big(\frac{7}{6.06}\big) \approx 1 - \Phi(1.15) \approx 0.125$.
3. Phân phối đối xứng theo $X$ và $Y$, nên người cha cũng có chiều cao trung bình 182 cm.
4. Hai đường hồi quy $y - 175 = 0.5(x - 175)$ và $x - 175 = 0.5(y - 175)$ là hai đường thẳng khác nhau, và cả hai đều kéo về phía trung bình, vì $|\rho| < 1$. Độ phân tán của các chiều cao vẫn giữ nguyên, vì các phân phối có điều kiện có độ phân tán riêng của chúng.
:::

::: solution exr:ce-binning-sim
1. Biến cố $\{a \le X < b\}$ có xác suất $\frac2\pi \int_a^b \sqrt{1 - x^2} \, dx$. Và $\mathbb{E}[Y \mathbf{1}_{\{a \le X < b\}}] = \frac2\pi \int_a^b \int_0^{\sqrt{1 - x^2}} y \, dy \, dx = \frac2\pi \int_a^b \frac{1 - x^2}{2} \, dx$. Chia cái thứ hai cho cái thứ nhất. Đây là `BinExact` trong gói.
2. Với hạt giống của các phép kiểm thử, sai số lớn nhất so với `BinExact` là khoảng 0.05 với $10^3$ điểm và khoảng 0.002 với $10^5$ điểm. Mỗi trung bình ngăn là một trung bình của các số hạng độc lập, nên độ lệch chuẩn của nó là $\sigma / \sqrt{\text{số điểm}}$ theo @thm:variance-of-sum. Số điểm gấp một trăm lần cho sai số nhỏ đi khoảng mười lần; hạt giống này hơi may mắn.
3. Một ngăn có khoảng một phần năm số điểm, nên sai số tăng khoảng $\sqrt 5$ lần, lên khoảng 0.01. Sai số lớn nhất so với `BinExact` rơi vào một ngăn ở giữa, nơi $Y$ phân tán nhiều nhất. So với đường cong tại tâm ngăn, các ngăn ở hai đầu là tệ nhất, vì đường cong dốc ở đó.
4. Chia ngăn theo `y`, với `j := int(y * float64(k))` khi $0 \le y < 1$, và cộng `math.Abs(x)` vào `sum[j]`. Khi biết $Y = y$, biến $X$ đều trên $(-\sqrt{1 - y^2}, \sqrt{1 - y^2})$, nên $|X|$ đều trên $(0, \sqrt{1 - y^2})$ và $\mathbb{E}[\,|X| \mid Y = y] = \frac12 \sqrt{1 - y^2}$. Đó là cùng một hàm như trước, vì nửa hình tròn của các điểm $(|X|, Y)$ không thay đổi khi ta đổi chỗ hai trục.
:::

::: solution exr:ce-lean-tower
Định lý trong Mathlib là

```lean
theorem MeasureTheory.integral_condExp (hm : m ≤ m₀) [hμm : SigmaFinite (μ.trim hm)] :
    ∫ x, (μ[f | m]) x ∂μ = ∫ x, f x ∂μ
```

Một độ đo xác suất là hữu hạn, nên thu hẹp của nó lên `m` hữu hạn và do đó σ-hữu hạn; Lean tự tìm ra instance này. Chứng minh chỉ có một dòng:

```lean
  exact integral_condExp hm
```

Định lý không cần `Y` khả tích: khi `Y` không khả tích, cả hai vế đều bằng 0 theo các quy ước của Mathlib.
:::

::: solution exr:ce-prediction
1. Viết $\mu_X, \mu_Y$ cho các kỳ vọng. Với $b$ cố định, $a$ tốt nhất là kỳ vọng của $Y - bX$ theo @exr:exp-best-constant, nên $a = \mu_Y - b \mu_X$. Khi đó sai số là $\mathbb{E}[((Y - \mu_Y) - b(X - \mu_X))^2] = \operatorname{Var}(Y) - 2b \operatorname{Cov}(X, Y) + b^2 \operatorname{Var}(X)$. Tam thức bậc hai theo $b$ này nhỏ nhất tại $b = \operatorname{Cov}(X, Y) / \operatorname{Var}(X)$, với giá trị $\operatorname{Var}(Y) - \operatorname{Cov}(X, Y)^2 / \operatorname{Var}(X) = \operatorname{Var}(Y)(1 - \rho^2)$.
2. Quy tắc tháp cho $\mu_Y = \alpha + \beta \mu_X$. Với @prop:ce-take-out, $\mathbb{E}[XY] = \mathbb{E}[X(\alpha + \beta X)] = \alpha \mu_X + \beta \mathbb{E}[X^2]$. Trừ $\mu_X \mu_Y = \alpha \mu_X + \beta \mu_X^2$: $\operatorname{Cov}(X, Y) = \beta \operatorname{Var}(X)$. Vậy $\beta = b$ và $\alpha = a$.
3. $\mathbb{E}[Y \mid X] = X + 1$ tuyến tính, nên theo phần 2, dự đoán tuyến tính tốt nhất là $1 + X$. Kiểm tra: $\operatorname{Cov}(X, Y) = \operatorname{Var}(X) = \frac12$, nên $b = 1$ và $a = 2 - 1 = 1$.
:::

::: solution exr:ce-poisson-split
1. $\mathbb{P}(K = k, L = l) = \mathbb{P}(N = k + l) \binom{k + l}{k} p^k q^l = e^{-\lambda} \frac{\lambda^{k + l}}{(k + l)!} \cdot \frac{(k + l)!}{k! \, l!} p^k q^l$. Viết $e^{-\lambda} = e^{-p\lambda} e^{-q\lambda}$ để được công thức. Nó là tích của một hàm của $k$ và một hàm của $l$, nên $K$ và $L$ độc lập và có phân phối Poisson với các kỳ vọng $p\lambda$ và $q\lambda$.
2. Khi biết $N = n$, $K$ có phân phối nhị thức với $n$ và $p$, nên $\mathbb{E}[K \mid N] = pN$. Và $N = K + L$ với $L$ độc lập với $K$, nên $\mathbb{E}[N \mid K] = K + q\lambda$.
:::

::: solution exr:ce-general-check
1. Cho $B$ là một tập Borel. Biến cố $\{W \in B\}$ là hợp của $\{U \le \frac12\}$, nếu $\frac12 \in B$, và của $\{U > \frac12, U \in B\}$. Trên biến cố thứ hai, $g(W) = W = U$, nên hai vế của tính chất 2 khớp nhau ở đó. Trên biến cố thứ nhất, $\mathbb{E}[U \mathbf{1}_{\{U \le 1/2\}}] = \int_0^{1/2} u \, du = \frac18$ và $\mathbb{E}[g(W) \mathbf{1}_{\{U \le 1/2\}}] = \frac14 \cdot \frac12 = \frac18$.
2. Có. $\mathbb{P}(W = 0.7) = \mathbb{P}(U = 0.7) = 0$, nên $\tilde g(W) = g(W)$ với xác suất 1, và các kỳ vọng trong tính chất 2 không thay đổi.
3. Không. Tập $B = \{\frac12\}$ cho $\frac18 = g(\frac12) \cdot \frac12$, nên $g(\frac12) = \frac14$ là bắt buộc, vì $\mathbb{P}(W = \frac12) = \frac12 > 0$.
:::

::: solution exr:ce-variance-zero
1. Đặt $g(x) = \mathbb{E}[Y \mid X = x]$. Trong trường hợp rời rạc, $\mathbb{E}[\operatorname{Var}(Y \mid X)] = \sum_x p_X(x) \sum_y (y - g(x))^2 p_{Y \mid X}(y \mid x) = \sum_{x, y} (y - g(x))^2 p_{X,Y}(x, y) = \mathbb{E}[(Y - g(X))^2]$. Với mật độ, thay các tổng bằng tích phân. Đây là quy tắc tháp cho $h(X, Y) = (Y - g(X))^2$.
2. Theo @thm:total-variance, đẳng thức xảy ra đúng khi $\mathbb{E}[\operatorname{Var}(Y \mid X)] = 0$, tức là khi $\mathbb{E}[(Y - \mathbb{E}[Y \mid X])^2] = 0$ theo phần 1. Một biến không âm có kỳ vọng 0 chỉ khi nó bằng 0 với xác suất 1, theo @thm:markov-inequality.
:::

::: hint exr:ce-slice-limit
Viết $\mathbb{P}(Y \le y, \, x \le X \le x + h) = \int_x^{x + h} F(s) \, ds$ và $\mathbb{P}(x \le X \le x + h) = \int_x^{x + h} f_X(s) \, ds$. Chia cả hai cho $h$. Theo tính liên tục tại $x$, hai thương dần tới $F(x)$ và $f_X(x) > 0$, và $\frac{F(x)}{f_X(x)} = \int_{-\infty}^{y} \frac{f(x, t)}{f_X(x)} \, dt$.
:::

::: hint exr:ce-random-sum-variance
1. Với phân phối Poisson, $\mathbb{E}[N] = \operatorname{Var}(N) = \lambda$, nên @thm:wald-identity cho $\lambda \sigma^2 + \mu^2 \lambda = \lambda \, \mathbb{E}[X_1^2]$.
2. $\{N = n\}$ là biến cố $X_1 = \cdots = X_{n-1} = 0$ và $X_n = 1$. Tổng của $N$ hàm chỉ thị đầu tiên đếm số lần mặt ngửa cho đến lần mặt ngửa đầu tiên, nên $S = 1$ và $\operatorname{Var}(S) = 0$. Với $\mu = \frac12$, $\sigma^2 = \frac14$, $\mathbb{E}[N] = 2$ và $\operatorname{Var}(N) = 2$, công thức cho $\frac12 + \frac12 = 1$.
3. Chứng minh dùng điều kiện là, khi biết $N = n$, các số hạng giữ nguyên phân phối của chúng. Ở đây, khi biết $N = n$, $n$ số hạng đầu tiên đã cố định.
:::

::: hint exr:ce-wald-proof
1. $\{N \ge i\}$ là phần bù của $\{N \le i - 1\}$, vốn được quyết định bởi $X_1, \ldots, X_{i-1}$. Các biến này độc lập với $X_i$.
2. Theo phần 1, $\mathbb{E}[X_i \mathbf{1}_{\{N \ge i\}}] = \mu \, \mathbb{P}(N \ge i)$. Cộng theo $i \le m$ và dùng @prop:tail-formula: $\sum_{i \ge 1} \mathbb{P}(N \ge i) = \mathbb{E}[N]$.
3. $\min(N, m)$ là một thời điểm dừng bị chặn, nên $\mathbb{E}[X_1 + \cdots + X_{\min(N, m)}] = \mu \, \mathbb{E}[\min(N, m)]$. Cả hai vế tăng theo $m$. Ở vế phải, giới hạn là $\mu \, \mathbb{E}[N]$ theo công thức đuôi. Ở vế trái, các tổng tăng đến $S$, và các kỳ vọng hội tụ đến $\mathbb{E}[S]$ theo định lý hội tụ đơn điệu, mà N6 chứng minh.
:::

::: hint exr:ce-mean-independence
1. Đây là @prop:independent-conditioning.
2. $\mathbb{E}[XY] = \mathbb{E}[X \, \mathbb{E}[Y \mid X]] = \mathbb{E}[X] \, \mathbb{E}[Y]$ theo @prop:ce-take-out.
3. $\operatorname{Cov}(X, X^2) = \mathbb{E}[X^3] - 0 = 0$, nhưng $\mathbb{E}[Y \mid X] = X^2$ không phải hằng số. Khi biết $Y = 1$, $X = \pm 1$ với các xác suất $\frac12$, và khi biết $Y = 0$, $X = 0$. Vậy $\mathbb{E}[X \mid Y] = 0 = \mathbb{E}[X]$, và $X$ độc lập trung bình với $Y$.
4. Trong ví dụ đó, $\mathbb{E}[Y \mid X] = 0 = \mathbb{E}[Y]$, nhưng $\mathbb{P}(X = 0, Y = 0) = \frac13 \ne \frac13 \cdot \frac13$.
:::

::: hint exr:ce-conditional-jensen
1. Với mỗi $x$ có $p_X(x) > 0$, áp dụng @thm:jensen cho một biến có phân phối $p_{Y \mid X}(\cdot \mid x)$. Kỳ vọng của nó là $g(x) = \mathbb{E}[Y \mid X = x]$, nên $\varphi(g(x)) \le \mathbb{E}[\varphi(Y) \mid X = x]$.
2. Lấy $\varphi(t) = t^2$ và $\varphi(t) = |t|$, và lấy kỳ vọng bằng quy tắc tháp.
3. $\mathbb{E}[Y \mid X]$ là chân đường vuông góc hạ từ $Y$ trong @fig:ce-projection, nên độ dài $\sqrt{\mathbb{E}[\mathbb{E}[Y \mid X]^2]}$ của nó không vượt quá độ dài của $Y$.
:::

::: hint exr:ce-borel-kolmogorov
1. Một hình chữ nhật nhỏ các góc có diện tích $\cos \varphi \, d\lambda \, d\varphi$, và mặt cầu có diện tích $4\pi$.
2. Khi biết $|\Phi| < \varepsilon$, biến $\Lambda$ có mật độ $\frac{1}{\sin \varepsilon} \int_{-\varepsilon}^{\varepsilon} \frac{\cos \varphi}{4\pi} \, d\varphi = \frac{1}{2\pi}$. Nó đều với mọi $\varepsilon$.
3. Khi biết $|\Lambda| < \varepsilon$, biến $\Phi$ có mật độ $\frac12 \cos \varphi$ với mọi $\varepsilon$, với trọng số lớn hơn gần xích đạo.
4. Sau khi xoay, các múi trở thành hai hình trăng khuyết quanh xích đạo mới, mỏng ở các cực cũ. Chúng co lại về cùng đường tròn như dải, với bề rộng khác nhau dọc theo nó.
5. Một thiết bị đo vĩ độ cho dải và phân phối đều; một thiết bị đo kinh độ cho các múi và mật độ $\frac12 \cos \varphi$.
:::
