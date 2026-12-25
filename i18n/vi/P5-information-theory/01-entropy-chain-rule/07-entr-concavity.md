---
title: "Entropy là hàm lõm"
source: content/P5-information-theory/01-entropy-chain-rule/07-entr-concavity.md
source_hash: "f5de92b8"
translator: agent
reviewed_by: ""
---

Hai đồng xu nằm trong một cái hộp. Đồng thứ nhất ra mặt ngửa với xác suất 0.1, đồng thứ hai với xác suất 0.9. Hãy lấy một trong hai đồng mà không nhìn, rồi tung nó. Kết quả giống như một lần tung đồng xu cân đối: mặt ngửa có xác suất $\frac12 \cdot 0.1 + \frac12 \cdot 0.9 = \frac12$. Mỗi đồng xu có entropy 0.469, nhưng hỗn hợp có entropy 1. Việc trộn làm cho một phân phối kém chắc chắn hơn. Mục này chứng minh rằng điều đó luôn đúng, và chặn mức tăng.

Với hai phân phối $p$ và $q$ trên $\mathcal{X}$ và một số $\lambda \in [0, 1]$, hỗn hợp $\lambda p + (1 - \lambda) q$ là phân phối có các xác suất $\lambda p(x) + (1 - \lambda) q(x)$. Bạn nhận được một chữ cái có phân phối này trong hai bước: một đồng xu $J$ chọn giữa $p$ và $q$, rồi chữ cái được lấy ngẫu nhiên theo phân phối đã chọn.

::: theorem thm:entr-concave (Entropy là hàm lõm) {lean="none: đã dự kiến, từ tính lõm của hàm một biến tương ứng trong Mathlib"}
Cho $p$ và $q$ là các phân phối trên một bảng chữ cái hữu hạn, và cho $0 \le \lambda \le 1$. Khi đó
$$ H(\lambda p + (1 - \lambda) q) \ge \lambda H(p) + (1 - \lambda) H(q) , $$
và dấu bằng xảy ra khi và chỉ khi $\lambda = 0$, $\lambda = 1$ hoặc $p = q$.
:::

::: proof
Với $\lambda = 0$ và $\lambda = 1$, hai vế bằng nhau. Cho $0 < \lambda < 1$. Cho $J$ bằng 1 với xác suất $\lambda$ và bằng 2 với xác suất $1 - \lambda$. Khi biết $J = 1$, cho $X$ có phân phối $p$, và khi biết $J = 2$, cho $X$ có phân phối $q$. Khi đó $X$ có phân phối $\lambda p + (1 - \lambda) q$, và $H(X \mid J) = \lambda H(p) + (1 - \lambda) H(q)$. Vậy khẳng định là $H(X) \ge H(X \mid J)$, và đó là @thm:entr-conditioning. Dấu bằng xảy ra khi và chỉ khi $X$ và $J$ độc lập. Điều này có nghĩa là hai phân phối có điều kiện $p$ và $q$ bằng nhau.
:::

Cùng chứng minh đó cũng dùng được cho nhiều phân phối hơn. Nếu $J$ nhận các giá trị $1, \ldots, k$ với các xác suất $\lambda_1, \ldots, \lambda_k > 0$, thì $H(\lambda_1 p_1 + \cdots + \lambda_k p_k) \ge \lambda_1 H(p_1) + \cdots + \lambda_k H(p_k)$, và dấu bằng xảy ra khi và chỉ khi mọi phân phối $p_j$ bằng nhau.

Hỗn hợp có thể có thêm bao nhiêu entropy? Không vượt quá entropy của đồng xu dùng để chọn.

::: proposition prop:entr-mixing (Cận trên cho một hỗn hợp) {lean="none: đã dự kiến"}
Cho $p$ và $q$ là các phân phối trên một bảng chữ cái hữu hạn, và cho $0 \le \lambda \le 1$. Khi đó
$$ H(\lambda p + (1 - \lambda) q) \le \lambda H(p) + (1 - \lambda) H(q) + h(\lambda) , $$
và dấu bằng xảy ra khi và chỉ khi $\lambda = 0$, $\lambda = 1$ hoặc giá của $p$ và giá của $q$ rời nhau.
:::

::: proof
Với $\lambda = 0$ và $\lambda = 1$, hai vế bằng nhau, vì $h(0) = h(1) = 0$. Cho $0 < \lambda < 1$, và đặt $\mu = 1 - \lambda$ và $r = \lambda p + \mu q$. Khi đó $r(x) \ge \lambda p(x)$ và $r(x) \ge \mu q(x)$. Tách $H(r)$ thành hai tổng, một tổng trên giá của $p$ và một tổng trên giá của $q$:
$$ H(r) = \sum_x \lambda p(x) \log \frac1{r(x)} + \sum_x \mu q(x) \log \frac1{r(x)} \le \sum_x \lambda p(x) \log \frac1{\lambda p(x)} + \sum_x \mu q(x) \log \frac1{\mu q(x)} . $$
Vì $\log \frac1{\lambda p(x)} = \log \frac1\lambda + \log \frac1{p(x)}$, nên tổng thứ nhất ở vế phải là $\lambda \log \frac1\lambda + \lambda H(p)$. Tương tự, tổng thứ hai là $\mu \log \frac1\mu + \mu H(q)$. Cộng lại ta được $\lambda H(p) + \mu H(q) + h(\lambda)$. Dấu bằng xảy ra khi và chỉ khi $r(x) = \lambda p(x)$ trên giá của $p$ và $r(x) = \mu q(x)$ trên giá của $q$. Điều này nói rằng không có chữ cái nào thỏa mãn cả $p(x) > 0$ và $q(x) > 0$.
:::

@fig:entr-concave cho thấy cả hai cận với hai phân phối trên ba chữ cái. Entropy của hỗn hợp bắt đầu và kết thúc trên dây cung. Ở giữa, đường cong nằm phía trên dây cung một khoảng không vượt quá $h(\lambda)$.

::: figure fig:entr-concave {fig=p5-entr-concave width=0.9}
Entropy của $\lambda p + (1 - \lambda) q$ với $p = (0.8, 0.2, 0)$ và $q = (0, 0.1, 0.9)$, nằm giữa hai cận của nó. Với $\lambda = \frac12$ ba giá trị là 0.595, 1.458 và 1.595. Cận trên không đạt được tại đây, vì cả hai phân phối đều cho chữ cái thứ hai một xác suất dương.
:::

## Làm cho hai xác suất gần bằng nhau hơn

Hãy lấy một ít xác suất của một chữ cái có xác suất lớn và chuyển cho một chữ cái có xác suất nhỏ hơn. Khi đó entropy tăng. Để chứng minh, ta xét hàm $\varphi(t) = t \log(1/t)$ với $\varphi(0) = 0$, mỗi lần một chữ cái.

::: proposition prop:entr-transfer (Phép chuyển khối lượng) {lean="none: đã dự kiến, từ tính lõm của hàm một biến tương ứng trong Mathlib"}
1. Với $s, t \in [0, 1]$ và $0 \le \lambda \le 1$, ta có $\varphi(\lambda s + (1 - \lambda) t) \ge \lambda \varphi(s) + (1 - \lambda) \varphi(t)$. Với $0 < \lambda < 1$, dấu bằng chỉ xảy ra khi $s = t$.
2. Cho $p$ là một phân phối trên một bảng chữ cái hữu hạn, và cho $a$ và $b$ là hai chữ cái với $p(a) < p(b)$. Cho $0 < \delta < p(b) - p(a)$. Chuyển khối lượng $\delta$ từ $b$ sang $a$. Khi đó entropy trở nên lớn hơn.
:::

::: proof
*Phần 1.* Đặt $m = \lambda s + (1 - \lambda) t$. Nếu $m = 0$, thì $\lambda s = 0$ và $(1 - \lambda) t = 0$, và cả hai vế đều bằng 0. Với $0 < \lambda < 1$, trường hợp này có $s = t = 0$. Cho $m > 0$. Khi đó
$$ \varphi(s) \le s \log \frac1m + (\log e)(m - s) , $$
và dấu bằng chỉ xảy ra khi $s = m$. Với $s > 0$, đây là bất đẳng thức $\ln u \le u - 1$ tại $u = m/s$, nhân với $s \log e$. Với $s = 0$, bất đẳng thức trở thành $0 \le (\log e) \, m$, và dấu bằng không xảy ra. Với $t$ cũng vậy. Nhân hai bất đẳng thức lần lượt với $\lambda$ và $1 - \lambda$ rồi cộng lại. Các số hạng cuối triệt tiêu nhau, và vế phải là $m \log \frac1m = \varphi(m)$. Nếu $0 < \lambda < 1$ và dấu bằng xảy ra, thì $s = m = t$.

*Phần 2.* Đặt $s = p(a)$, $t = p(b)$, và viết $\delta = (1 - \lambda)(t - s)$ với $0 < \lambda < 1$. Các xác suất mới là $s + \delta = \lambda s + (1 - \lambda) t$ và $t - \delta = (1 - \lambda) s + \lambda t$. Theo phần 1, dùng hai lần,
$$ \varphi(s + \delta) + \varphi(t - \delta) > \varphi(s) + \varphi(t) . $$
Các chữ cái khác giữ nguyên xác suất, nên entropy tăng.
:::

Với phân phối $(0.7, 0.2, 0.1)$, entropy là 1.157. Chuyển 0.1 từ chữ cái đầu tiên sang chữ cái cuối cùng: phân phối $(0.6, 0.2, 0.2)$ có entropy 1.371.

Một phép chuyển khối lượng là một trường hợp đơn giản của việc đổi tên ngẫu nhiên. Cho $M$ là một ma trận vuông có các phần tử $M(x, y) \ge 0$, trong đó mọi hàng và mọi cột đều có tổng bằng 1. Một ma trận như vậy được gọi là ma trận ngẫu nhiên kép. Lấy ngẫu nhiên $x$ theo $p$, rồi thay $x$ bằng $y$ với xác suất $M(x, y)$. Phân phối mới là $(pM)(y) = \sum_x p(x) M(x, y)$. Với một phép chuyển khối lượng, $M$ đổi chỗ $a$ và $b$ với xác suất $1 - \lambda$ và không làm gì trong trường hợp còn lại. Trong @exr:entr-doubly-stochastic bạn sẽ chứng minh $H(pM) \ge H(p)$ với mỗi ma trận ngẫu nhiên kép $M$. Điều kiện về các cột là quan trọng. Nếu mỗi chữ cái được thay bằng một chữ cái cố định $y_0$, thì các hàng có tổng bằng 1, nhưng phân phối mới có entropy 0.

::: check chk:entr-concavity
1. Trộn hai phân phối tập trung tại hai chữ cái khác nhau với $\lambda = \frac14$. Hai cận là bao nhiêu, và entropy của hỗn hợp nằm ở đâu?
2. Dùng tính lõm để chỉ ra một lần nữa rằng $h(p) \le 1$. Hãy trộn các phân phối $(p, 1 - p)$ và $(1 - p, p)$.
3. Trong phần 2 của @prop:entr-transfer, điều gì xảy ra với $\delta = p(b) - p(a)$?
:::
