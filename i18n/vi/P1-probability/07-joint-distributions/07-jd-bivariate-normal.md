---
title: Phân phối chuẩn hai chiều
source: content/P1-probability/07-joint-distributions/07-jd-bivariate-normal.md
source_hash: "b6a77628"
translator: agent
reviewed_by: ""
---

Năm 1886, Francis Galton công bố một bảng chiều cao của 928 người con đã trưởng thành và của cha mẹ họ [@galton1886]. Ông vẽ các đường đi qua những ô của bảng có số đếm bằng nhau, và chúng là các elip có cùng tâm. Cha mẹ cao thì trung bình có con cao, nhưng không cao bằng chính họ. Phân phối đồng thời đứng sau những bảng như vậy là phân phối chuẩn hai chiều. Các phân phối biên của nó có phân phối chuẩn, và một hệ số tương quan xác định sự phụ thuộc của nó.

## Mật độ

Trước hết là một phép tính ngắn. Với $-1 < \rho < 1$, biến đổi thành bình phương đủ theo $y$ cho
$$ x^2 - 2\rho xy + y^2 = (1 - \rho^2) x^2 + (y - \rho x)^2 . $$ {#eq:jd-complete-square}

::: definition def:bivariate-normal (Phân phối chuẩn hai chiều)
Cho $-1 < \rho < 1$. Một vectơ ngẫu nhiên $(X, Y)$ có **phân phối chuẩn hai chiều** tiêu chuẩn với hệ số tương quan $\rho$ nếu nó có mật độ đồng thời
$$ f_\rho(x, y) = \frac{1}{2\pi\sqrt{1 - \rho^2}} \exp\Big( -\frac{x^2 - 2\rho xy + y^2}{2(1 - \rho^2)} \Big) . $$
Tổng quát hơn, với $\mu_1, \mu_2 \in \mathbb{R}$ và $\sigma_1, \sigma_2 > 0$, vectơ $(\mu_1 + \sigma_1 X, \ \mu_2 + \sigma_2 Y)$ có phân phối chuẩn hai chiều với các trung bình $\mu_1, \mu_2$, các độ lệch chuẩn $\sigma_1, \sigma_2$ và hệ số tương quan $\rho$.
:::

Với $\rho = 0$, mật độ là $\varphi(x) \varphi(y)$, với mật độ chuẩn tắc $\varphi(t) = e^{-t^2/2} / \sqrt{2\pi}$: đây là mũi phi tiêu của @fig:jd-joint-density-surface. Mệnh đề tiếp theo giải thích vì sao ta dùng chữ “hệ số tương quan”.

::: proposition prop:jd-bivariate-normal (Các tính chất của phân phối chuẩn hai chiều)
Cho $-1 < \rho < 1$ và $s = \sqrt{1 - \rho^2}$.

1. $f_\rho(x, y) = \varphi(x) \cdot \frac1s \varphi\big(\frac{y - \rho x}{s}\big)$, và $f_\rho$ là một mật độ đồng thời.
2. Nếu $(X, Y)$ có mật độ $f_\rho$ thì $X$ và $Y$ có phân phối chuẩn tắc, và $\operatorname{Cov}(X, Y) = \rho(X, Y) = \rho$.
3. Nếu $Z_1$ và $Z_2$ độc lập và có phân phối chuẩn tắc thì $(Z_1, \ \rho Z_1 + s Z_2)$ có mật độ $f_\rho$.
:::

::: proof
1. Chia @eq:jd-complete-square cho $2s^2 = 2(1 - \rho^2)$: số mũ của $f_\rho$ là $-\frac{x^2}{2} - \frac{(y - \rho x)^2}{2s^2}$. Hằng số $\frac{1}{2\pi s}$ bằng $\frac{1}{\sqrt{2\pi}} \cdot \frac{1}{s\sqrt{2\pi}}$. Điều này cho tích. Với $x$ cố định, phép thế $w = (y - \rho x)/s$ cho $\int \frac1s \varphi(\frac{y - \rho x}{s}) \, dy = \int \varphi(w) \, dw = 1$.

3. Đặt $Y' = \rho Z_1 + s Z_2$. Với $z$ cố định, $\mathbb{P}(\rho z + s Z_2 \le y) = \int_{-\infty}^{(y - \rho z)/s} \varphi(w) \, dw = \int_{-\infty}^{y} \frac1s \varphi(\frac{v - \rho z}{s}) \, dv$, với $w = (v - \rho z)/s$. Lấy tích phân theo các giá trị $z \le x$ của $Z_1$, biến độc lập với $Z_2$ và có mật độ $\varphi$:
$$ \mathbb{P}(Z_1 \le x, \ Y' \le y) = \int_{-\infty}^{x} \varphi(z) \int_{-\infty}^{y} \frac1s \varphi\Big(\frac{v - \rho z}{s}\Big) dv \, dz = \int_{-\infty}^{x} \int_{-\infty}^{y} f_\rho(z, v) \, dv \, dz , $$
theo phần 1. Vậy $f_\rho$ là một mật độ đồng thời của $(Z_1, Y')$, và nói riêng phần 1 được chứng minh xong.

2. Theo phần 1 và @prop:jd-marginal-density, $f_X(x) = \varphi(x) \int \frac1s \varphi(\frac{y - \rho x}{s}) \, dy = \varphi(x)$. Mật độ đối xứng theo $x$ và $y$, nên $f_Y = \varphi$ cũng vậy. Theo phần 3 và @thm:jd-joint-cdf-determines, $(X, Y)$ có phân phối của $(Z_1, \rho Z_1 + s Z_2)$, và hiệp phương sai chỉ phụ thuộc vào phân phối đồng thời. Vậy $\operatorname{Cov}(X, Y) = \rho \operatorname{Var}(Z_1) + s \operatorname{Cov}(Z_1, Z_2) = \rho$, theo @prop:jd-covariance-rules. Cả hai phương sai đều bằng 1, nên hệ số tương quan cũng bằng $\rho$.
:::

::: lean prop:jd-bivariate-normal
:::

Phần 3 là cách máy tính tạo các cặp chuẩn hai chiều: hai số chuẩn độc lập, rồi một bước tuyến tính. Theo phần 2 và các quy tắc của hiệp phương sai, phân phối tổng quát của @def:bivariate-normal có các phân phối biên $\mathcal{N}(\mu_1, \sigma_1^2)$ và $\mathcal{N}(\mu_2, \sigma_2^2)$, và hệ số tương quan $\rho$.

## Không tương quan nghĩa là độc lập

Với hầu hết các cặp, $\rho = 0$ không kéo theo tính độc lập (@fig:jd-zero-correlation-dependent). Với phân phối chuẩn hai chiều thì có.

::: theorem thm:jd-bivariate-normal-independence (Tính độc lập trong phân phối chuẩn hai chiều)
Cho $(X, Y)$ có một phân phối chuẩn hai chiều với hệ số tương quan $\rho$. Khi đó $X$ và $Y$ độc lập khi và chỉ khi $\rho = 0$.
:::

::: proof
Nếu $X$ và $Y$ độc lập thì chúng không tương quan theo @prop:jd-covariance-rules, nên $\rho = 0$. Ngược lại, với $\rho = 0$ mật độ tiêu chuẩn là $\varphi(x) \varphi(y)$, một tích, nên cặp tiêu chuẩn độc lập theo @thm:independence-product-density. Khi đó cặp tổng quát $(\mu_1 + \sigma_1 X, \mu_2 + \sigma_2 Y)$ độc lập theo @prop:jd-functions-independent.
:::

Phần 3 của mệnh đề cũng cho thấy mỗi tổ hợp tuyến tính $aX + bY$ của một cặp chuẩn hai chiều tiêu chuẩn có phân phối chuẩn. Thật vậy, $aX + bY$ có phân phối của $(a + b\rho) Z_1 + b s Z_2$, tổng của hai biến chuẩn độc lập, có phân phối chuẩn theo @ex:jd-normal-sum. Phương sai của nó là $(a + b\rho)^2 + b^2 s^2 = a^2 + 2ab\rho + b^2$, như @thm:variance-of-sum dự đoán.

::: example ex:jd-heights (Ví dụ mẫu: chiều cao của cha mẹ và con cái)
Mô hình hóa chiều cao $X$ của một người cha và chiều cao $Y$ của người con trai đã trưởng thành của ông, tính bằng centimét, như một cặp chuẩn hai chiều với các trung bình $\mu_1 = \mu_2 = 175$, các độ lệch chuẩn $\sigma_1 = \sigma_2 = 7$ và hệ số tương quan $\rho = 0.5$. Các con số chỉ để minh họa. Xác suất để người con cao hơn người cha là bao nhiêu? Hiệu $Y - X$ là một tổ hợp tuyến tính của cặp, nên nó có phân phối chuẩn. Trung bình của nó là 0, và phương sai của nó là
$$ \operatorname{Var}(Y - X) = 49 + 49 - 2 \cdot 0.5 \cdot 49 = 49 . $$
Vậy $Y - X \sim \mathcal{N}(0, 49)$, và $\mathbb{P}(Y > X) = \frac12$. Xác suất để người con cao hơn người cha quá 7 cm là $\mathbb{P}(Y - X > 7) = 1 - \Phi(1) \approx 0.16$. Với $\rho = 0.9$, phương sai sẽ là $9.8$, và xác suất này là $1 - \Phi(2.24) \approx 0.013$.
:::

## Các đường mức

Mật độ $f_\rho$ không đổi trên các đường cong $x^2 - 2\rho xy + y^2 = c$. Trong hệ tọa độ quay một góc $\pi/4$, $u = (x + y)/\sqrt2$ và $v = (y - x)/\sqrt2$, một phép tính ngắn cho
$$ x^2 - 2\rho xy + y^2 = (1 - \rho) u^2 + (1 + \rho) v^2 . $$
Vậy các đường mức là các elip có các trục nằm trên các đường chéo $y = x$ và $y = -x$, với các bán trục $\sqrt{c / (1 - \rho)}$ dọc theo $y = x$ và $\sqrt{c / (1 + \rho)}$ dọc theo $y = -x$. Với $\rho > 0$ các elip dài theo $y = x$, với $\rho < 0$ dài theo $y = -x$, và với $\rho = 0$ chúng là các đường tròn. Đây là các elip của Galton. @fig:jd-bivariate-normal-contours cho thấy ba trường hợp.

::: figure fig:jd-bivariate-normal-contours {fig=p1-bivariate-normal-contours width=1}
Các đường mức của mật độ chuẩn hai chiều tiêu chuẩn với $\rho = -0.6$, $\rho = 0$ và $\rho = 0.8$. Các đường cong bao các xác suất $0.25$, $0.5$, $0.75$ và $0.95$. Đường nét đứt là đường thẳng $y = \rho x$, đi qua các điểm mà tại đó các elip có tiếp tuyến thẳng đứng.
:::

Xác suất bên trong elip $x^2 - 2\rho xy + y^2 \le (1 - \rho^2) c$ là $1 - e^{-c/2}$, như nhau với mọi $\rho$. @exr:jd-ellipse-probability chứng minh điều này bằng tọa độ cực. Chẳng hạn, với xác suất $0.5$, ta có $c = 2 \log 2 \approx 1.39$.

Đường nét đứt là đường hồi quy của Galton. Trong thừa số $\frac1s \varphi(\frac{y - \rho x}{s})$ của phần 1 của @prop:jd-bivariate-normal, các giá trị của $Y$ ứng với một $x$ cho trước có tâm tại $\rho x$. Chương 8 chứng tỏ rằng $\rho x$ là dự đoán tốt nhất của $Y$ khi biết $X = x$. Với $0 < \rho < 1$, nó gần trung bình hơn $x$: đây là hiện tượng hồi quy về trung bình của Galton.

::: pitfall pit:jd-normal-marginals (Các phân phối biên chuẩn là chưa đủ)
Hai biến có phân phối chuẩn không nhất thiết tạo thành một cặp chuẩn hai chiều. Cho $X$ có phân phối chuẩn tắc, $S = \pm 1$, mỗi giá trị với xác suất $\frac12$, độc lập với $X$, và $Y = SX$. Khi đó $Y$ có phân phối chuẩn tắc, và $\operatorname{Cov}(X, Y) = \mathbb{E}[S] \, \mathbb{E}[X^2] = 0$. Nhưng $|Y| = |X|$, nên $X$ và $Y$ phụ thuộc nhau, và $X + Y$ bằng 0 với xác suất $\frac12$, nên nó không có phân phối chuẩn. @thm:jd-bivariate-normal-independence cần phân phối đồng thời là chuẩn hai chiều, chứ không phải hai phân phối biên.
:::

::: check chk:jd-bivariate-normal
1. Cho $(X, Y)$ có phân phối chuẩn hai chiều tiêu chuẩn với $\rho = 0.6$. Hãy tìm $\operatorname{Var}(X + Y)$ và $\mathbb{P}(X + Y > 2)$ bằng bảng của $\Phi$.
2. Với giá trị nào của $a$ thì $X$ và $Y - aX$ không tương quan? Khi đó chúng có độc lập không?
3. Với $\rho = -0.3$, các elip mức hướng theo chiều nào, và tỉ số các bán trục của chúng là bao nhiêu?
:::
