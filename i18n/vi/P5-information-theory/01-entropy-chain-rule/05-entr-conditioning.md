---
title: "Việc lấy điều kiện không thể làm tăng entropy"
source: content/P5-information-theory/01-entropy-chain-rule/05-entr-conditioning.md
source_hash: "4e78aaa3"
translator: agent
reviewed_by: ""
---

Nhiều thông tin hơn không thể làm bạn kém chắc chắn hơn. Khi được hiểu là một định lý về trung bình, điều này đúng. Mục này chứng minh định lý đó, và chỉ ra một quan sát riêng lẻ có thể gây ra điều gì.

::: theorem thm:entr-conditioning (Việc lấy điều kiện không thể làm tăng entropy) {lean="none: đã dự kiến"}
Cho $X$, $Y$ và $Z$ nhận giá trị trong các bảng chữ cái hữu hạn.

1. Ta có $H(X \mid Y) \le H(X)$, và dấu bằng xảy ra khi và chỉ khi $X$ và $Y$ độc lập.
2. Ta có $H(X \mid Y, Z) \le H(X \mid Z)$. Dấu bằng xảy ra khi và chỉ khi với mỗi $z$ có $p(z) > 0$, các biến $X$ và $Y$ độc lập dưới phân phối có điều kiện khi biết $Z = z$, tức là $p(x, y \mid z) = p(x \mid z) \, p(y \mid z)$ với mọi $x$ và $y$.
:::

::: proof
*Phần 1.* Cho $p(y) > 0$. Lấy phân phối $p(\cdot \mid y)$ của $X$ khi biết $Y = y$ và phân phối $q = p_X$ trong bất đẳng thức Gibbs (@lem:entr-gibbs):
$$ H(X \mid Y = y) \le \sum_x p(x \mid y) \log \frac1{p(x)} . $$ {#eq:entr-column}
Vế phải hữu hạn: nếu $p(x \mid y) > 0$, thì $p(x) \ge p(x, y) > 0$. Nhân với $p(y)$ và lấy tổng theo $y$. Ở vế trái ta được $H(X \mid Y)$. Ở vế phải chữ cái $x$ nhận trọng số $\sum_y p(y) p(x \mid y) = p(x)$, và tổng là $H(X)$.

Mọi số đều hữu hạn, nên $H(X \mid Y) = H(X)$ khi và chỉ khi @eq:entr-column là đẳng thức với mỗi $y$ có $p(y) > 0$. Theo bổ đề, điều này có nghĩa là $p(x \mid y) = p(x)$ với mọi $x$ và mọi $y$ như vậy, tức là $p(x, y) = p(x) p(y)$. Với $p(y) = 0$, cả hai vế của đẳng thức cuối cùng đều bằng 0. Vậy dấu bằng xảy ra có nghĩa là hai biến độc lập.

*Phần 2.* Cố định $z$ có $p(z) > 0$, và dùng phần 1 cho cặp $(X, Y)$ dưới phân phối có điều kiện khi biết $Z = z$. Ta được
$$ \sum_y p(y \mid z) \, H(X \mid Y = y, Z = z) \le H(X \mid Z = z) , $$
trong đó tổng lấy theo các $y$ có $p(y \mid z) > 0$. Nhân với $p(z)$ và lấy tổng theo $z$. Vì $p(z) p(y \mid z) = p(y, z)$, nên vế trái trở thành $H(X \mid Y, Z)$. Dấu bằng xảy ra khi và chỉ khi bất đẳng thức trên là đẳng thức với mỗi $z$ như vậy.
:::

Trong bảng của @ex:entr-table, cả ba cột đều có entropy nhỏ hơn $H(X) = 1$. Không phải lúc nào cũng như vậy.

::: pitfall pit:entr-one-value (Một quan sát có thể làm tăng entropy)
Một cỗ máy có lỗi trung bình một ngày trong mười ngày. Một đèn cảnh báo sáng mỗi khi có lỗi, và sáng thêm một ngày nữa trong mười ngày mà không có lý do. Đặt $X = 1$ khi có lỗi, và $Y = 1$ khi đèn sáng:

| | đèn tắt | đèn sáng | tổng |
| --- | --- | --- | --- |
| không có lỗi | 0.8 | 0.1 | 0.9 |
| có lỗi | 0 | 0.1 | 0.1 |

Trước khi bạn nhìn đèn, $H(X) = h(0.1) = 0.469$. Nếu đèn sáng, thì lỗi có xác suất $\frac12$, và $H(X \mid Y = 1) = 1$. Nếu đèn tắt, thì không có lỗi, và $H(X \mid Y = 0) = 0$. Trung bình là $H(X \mid Y) = 0.2 \cdot 1 + 0.8 \cdot 0 = 0.2$, nhỏ hơn 0.469. Định lý nói về trung bình, chứ không nói về một giá trị riêng lẻ của $Y$.
:::

## Tổng của các entropy

::: corollary cor:entr-subadditivity (Tính cộng tính dưới) {lean="none: đã dự kiến"}
Cho $X_1, \ldots, X_n$ nhận giá trị trong các bảng chữ cái hữu hạn. Khi đó
$$ H(X_1, \ldots, X_n) \le H(X_1) + \cdots + H(X_n) , $$
và dấu bằng xảy ra khi và chỉ khi $X_1, \ldots, X_n$ độc lập.
:::

::: proof
Theo quy tắc dây chuyền (@thm:entr-chain-rule) và phần 1 của @thm:entr-conditioning,
$$ H(X^n) = \sum_{i=1}^n H(X_i \mid X^{i-1}) \le \sum_{i=1}^n H(X_i) . $$
Mọi số đều hữu hạn, nên dấu bằng xảy ra khi và chỉ khi $X_i$ độc lập với từ $X^{i-1}$ với mỗi $i \ge 2$. Trong trường hợp này $p(x^i) = p(x^{i-1}) p(x_i)$ với mỗi từ và mỗi $i$, và do đó $p(x^n) = p(x_1) \cdots p(x_n)$. Ngược lại, nếu công thức tích này đúng, hãy lấy tổng của nó theo $x_{i+1}, \ldots, x_n$. Ta được $p(x^i) = p(x_1) \cdots p(x_i)$ với mỗi $i$, nên $X_i$ độc lập với $X^{i-1}$.
:::

Tính độc lập của từng cặp là chưa đủ để có dấu bằng. Cho $X$ và $Y$ là hai lần tung độc lập của đồng xu cân đối với các giá trị 0 và 1, và đặt $Z = 1$ nếu $X \ne Y$, còn $Z = 0$ nếu $X = Y$. Hai biến bất kỳ trong ba biến đều độc lập, nên mỗi cặp có entropy 2. Nhưng $Z$ là một hàm của $(X, Y)$, nên ta cũng có $H(X, Y, Z) = 2$, trong khi tổng của ba entropy là 3.

Dạng có điều kiện cũng đúng. Theo phần 3 của quy tắc dây chuyền và phần 2 của @thm:entr-conditioning, ta có $H(X, Y \mid Z) \le H(X \mid Z) + H(Y \mid Z)$. Dấu bằng xảy ra khi và chỉ khi $X$ và $Y$ độc lập dưới phân phối có điều kiện khi biết $Z = z$, với mỗi $z$ có $p(z) > 0$.

## Hàm của một biến

Một hàm có thể quên, nhưng không thể tạo thêm thông tin.

::: proposition prop:entr-functions (Entropy của một hàm) {lean="none: đã dự kiến"}
Cho $X$ nhận giá trị trong một bảng chữ cái hữu hạn, và cho $f$ là một hàm trên bảng chữ cái này. Khi đó $H(f(X)) \le H(X)$, và dấu bằng xảy ra khi và chỉ khi $f$ là đơn ánh trên giá của $X$. Chính xác hơn,
$$ H(X) = H(f(X)) + H(X \mid f(X)) . $$
:::

::: proof
Khi biết $X = x$, giá trị của $f(X)$ là chắc chắn, nên $H(f(X) \mid X) = 0$. Quy tắc dây chuyền theo hai thứ tự cho
$$ H(X) = H(X) + H(f(X) \mid X) = H(X, f(X)) = H(f(X)) + H(X \mid f(X)) . $$
Số hạng cuối ít nhất là 0. Theo @thm:entr-bounds, số hạng này bằng 0 khi và chỉ khi với mỗi $z$ có $\mathbb{P}(f(X) = z) > 0$, phân phối có điều kiện của $X$ khi biết $f(X) = z$ tập trung tại một chữ cái. Điều này có nghĩa là $f$ nhận giá trị $z$ tại đúng một chữ cái của giá. Vậy $f$ là đơn ánh trên giá.
:::

Nếu bạn chỉ biết một hàm của $Y$, thì bạn không biết nhiều hơn về $X$ so với khi biết chính $Y$. Cặp $(Y, f(Y))$ mang cùng thông tin như $Y$, nên phần 2 của @thm:entr-conditioning cho
$$ H(X \mid Y) = H(X \mid Y, f(Y)) \le H(X \mid f(Y)) . $$ {#eq:entr-less-known}

::: check chk:entr-conditioning
1. Cho $X$ là một lần tung đồng xu cân đối và $Y = X$. Tính cả hai vế trong phần 1 của @thm:entr-conditioning.
2. Số $H(X \mid Y = y)$ có thể lớn hơn $H(X)$ với mỗi $y$ có $p(y) > 0$ không?
3. Với những phân phối nào của $X$ trên $\{-1, 0, 1\}$ thì $H(X^2) = H(X)$?
4. Entropy của cặp gồm hai lần tung đồng xu cân đối là 1.5 bit. Hai lần tung có độc lập không?
:::
