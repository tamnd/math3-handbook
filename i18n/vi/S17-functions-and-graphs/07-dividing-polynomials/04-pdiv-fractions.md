---
title: "Một đa thức cộng với một phân thức thực sự"
source: content/S17-functions-and-graphs/07-dividing-polynomials/04-pdiv-fractions.md
source_hash: "7a68589f"
translator: agent
reviewed_by: ""
---

Phân số $\frac{17}{5}$ lớn hơn 1. Vì $17 = 5 \cdot 3 + 2$, ta có thể viết nó thành một số tự nhiên cộng với một phân số nhỏ hơn 1:
$$ \frac{17}{5} = \frac{5 \cdot 3 + 2}{5} = 3 + \frac{2}{5}. $$
Một phân thức của các đa thức, như $\frac{x^2 + 1}{x - 1}$, có thể được viết theo cùng cách. Phép chia $x^2 + 1$ cho $x - 1$ cho $x^2 + 1 = (x - 1)(x + 1) + 2$, và vì vậy, với $x \ne 1$,
$$ \frac{x^2 + 1}{x - 1} = x + 1 + \frac{2}{x - 1}. $$
@fig:pdiv-mixed đặt hai phép chia cạnh nhau.

::: figure fig:pdiv-mixed {fig=s17-pdiv-mixed width=1}
(a) 17 ô vuông đơn vị: ba hàng 5 ô và thêm hai ô nữa, nên $17 = 5 \cdot 3 + 2$. (b) Cùng hình đó cho $x^2 + 1$, vẽ với $x = 4$: một hình chữ nhật có các cạnh $x - 1$ và $x + 1$, diện tích $x^2 - 1$, và thêm hai ô vuông đơn vị nữa.
:::

## Phân thức thực sự của các đa thức

Một thương $\frac{p}{d}$ của hai đa thức, với $d \ne 0$, là một *phân thức đại số*. Giá trị của nó tại $x$ tồn tại với mỗi số $x$ mà $d(x) \ne 0$. Với các số, một phân số là phân số thực sự khi tử số nhỏ hơn mẫu số. Với các đa thức, ta so sánh các bậc.

::: definition def:pdiv-proper (Phân thức thực sự)
Một **phân thức thực sự** là một phân thức đại số $\frac{r}{d}$ sao cho $r = 0$ hoặc bậc của $r$ nhỏ hơn bậc của $d$.
:::

Vậy $\frac{2}{x - 1}$, $\frac{x}{x^2 + 1}$ và $\frac{5x - 1}{x^2 + x + 1}$ là các phân thức thực sự. Phân thức $\frac{x^2 + 1}{x - 1}$ không phải là phân thức thực sự, vì $2 > 1$. Phân thức $\frac{2x + 3}{x + 1}$ cũng không phải: tử và mẫu có cùng bậc 1.

::: proposition prop:pdiv-fraction (Một đa thức cộng với một phân thức thực sự)
Cho $p$ và $d$ là các đa thức với $d \ne 0$, và cho $q$ và $r$ là thương và dư của $p$ chia cho $d$. Khi đó với mọi số $x$ mà $d(x) \ne 0$,
$$ \frac{p(x)}{d(x)} = q(x) + \frac{r(x)}{d(x)}, $$
và $\frac{r}{d}$ là một phân thức thực sự.
:::

::: proof
Theo @thm:pdiv-division, $p = d\,q + r$, nên $p(x) = d(x)\,q(x) + r(x)$ với mọi số $x$. Nếu $d(x) \ne 0$, ta chia cả hai vế cho $d(x)$ và được $\frac{p(x)}{d(x)} = q(x) + \frac{r(x)}{d(x)}$. Phân thức $\frac{r}{d}$ là phân thức thực sự, vì $r = 0$ hoặc bậc của $r$ nhỏ hơn bậc của $d$.
:::

::: example ex:pdiv-fraction-examples
(a) $2x + 3 = 2(x + 1) + 1$, nên $\dfrac{2x + 3}{x + 1} = 2 + \dfrac{1}{x + 1}$ với $x \ne -1$.

(b) Trong @ex:pdiv-long-examples[(b)] ta đã tìm được $2x^3 - 3x^2 + 4 = \left(x^2 + 1\right)(2x - 3) + 7 - 2x$. Vậy
$$ \frac{2x^3 - 3x^2 + 4}{x^2 + 1} = 2x - 3 + \frac{7 - 2x}{x^2 + 1}. $$

(c) $4x^2 - 1 = (2x + 1)(2x - 1)$, nên dư là 0, và $\dfrac{4x^2 - 1}{2x + 1} = 2x - 1$ với $x \ne -\frac{1}{2}$. Tại $x = -\frac{1}{2}$ vế trái không có giá trị, nhưng vế phải có giá trị $-2$.
:::

## Các giá trị nguyên

Dạng “đa thức cộng với phân thức thực sự” trả lời các câu hỏi về số nguyên. Với những số nguyên $n$ nào thì $\frac{n^2 + 1}{n - 1}$ là một số nguyên?

::: example ex:pdiv-integer-values
Với $n \ne 1$,
$$ \frac{n^2 + 1}{n - 1} = n + 1 + \frac{2}{n - 1}. $$
Với một số nguyên $n$, số $n + 1$ là một số nguyên. Vậy $\frac{n^2 + 1}{n - 1}$ là một số nguyên khi và chỉ khi $\frac{2}{n - 1}$ là một số nguyên, tức là khi $n - 1$ là ước của 2. Các ước của 2 là $1, -1, 2, -2$, nên $n - 1 \in \{1, -1, 2, -2\}$ và $n \in \{2, 0, 3, -1\}$.
:::

## Các giá trị lớn của x

Với $x$ lớn, phần thực sự $\frac{2}{x - 1}$ của $\frac{x^2 + 1}{x - 1}$ là nhỏ: tại $x = 101$ nó bằng $0.02$, và tại $x = 1001$ nó bằng $0.002$. Vậy với $x$ lớn, giá trị của phân thức gần với $x + 1$, và đồ thị của nó tiến sát tới đường thẳng $y = x + 1$ (@fig:pdiv-fraction-graphs). Mệnh đề tiếp theo nói rằng điều này xảy ra với mọi phân thức thực sự. Bạn có thể để dành chứng minh của nó cho lần đọc thứ hai.

::: figure fig:pdiv-fraction-graphs {fig=s17-pdiv-fraction-graphs width=1}
(a) Đồ thị của $y = \frac{2x + 3}{x + 1}$ và đường thẳng nét đứt $y = 2$. (b) Đồ thị của $y = \frac{x^2 + 1}{x - 1}$ và đường thẳng nét đứt $y = x + 1$. Khoảng cách giữa một đường cong và đường nét đứt của nó là phần thực sự, $\frac{1}{x + 1}$ hoặc $\frac{2}{x - 1}$. Các đường chấm chấm đánh dấu các số $-1$ và $1$, tại đó các phân thức không có giá trị.
:::

::: proposition prop:pdiv-proper-small (Một phân thức thực sự trở nên nhỏ)
Cho $\frac{r}{d}$ là một phân thức thực sự. Khi đó có các số dương $C$ và $M$ sao cho $d(x) \ne 0$ và
$$ \left|\frac{r(x)}{d(x)}\right| \le \frac{C}{|x|} $$
với mọi số $x$ mà $|x| \ge M$.
:::

::: proof
Trước hết ta tìm một số $M$ sao cho $d(x) \ne 0$ với $|x| \ge M$. Nếu $r = 0$, phân thức bằng 0 tại các $x$ này, và mọi $C$ đều thỏa mãn. Sau đó ta xét trường hợp $r \ne 0$. Ta dùng sự kiện $|u + v| \le |u| + |v|$ với mọi số $u$ và $v$: nếu $u$ và $v$ cùng dấu, hai vế bằng nhau, còn nếu không, tổng $u + v$ có giá trị tuyệt đối nhỏ hơn.

Giả sử $d$ có bậc $n$ và hệ số cao nhất $b$, nên $d(x) = bx^n + e(x)$, trong đó $e$ bằng 0 hoặc có bậc không quá $n - 1$. Gọi $B$ là tổng các giá trị tuyệt đối $|c|$ của các hệ số $c$ của $e$. Với $|x| \ge 1$, mỗi hạng tử $cx^i$ của $e$ có $i \le n - 1$, nên $\left|cx^i\right| = |c|\,|x|^i \le |c|\,|x|^{n-1}$. Cộng lại, $|e(x)| \le B\,|x|^{n-1}$.

Vì $bx^n = d(x) - e(x)$, ta có $|b|\,|x|^n \le |d(x)| + |e(x)|$, nên
$$ |d(x)| \ge |b|\,|x|^n - B\,|x|^{n-1} = |x|^{n-1}\left(|b|\,|x| - B\right). $$
Bây giờ gọi $M$ là số lớn hơn trong hai số 1 và $\frac{2B}{|b|}$, và cho $|x| \ge M$. Khi đó $B \le \frac{1}{2}|b|\,|x|$, nên $|b|\,|x| - B \ge \frac{1}{2}|b|\,|x|$, và
$$ |d(x)| \ge \tfrac{1}{2}|b|\,|x|^n > 0. $$
Nói riêng, $d(x) \ne 0$.

Bây giờ cho $r \ne 0$. Bậc của $r$ không quá $n - 1$, vì $\frac{r}{d}$ là phân thức thực sự. Gọi $R$ là tổng các giá trị tuyệt đối của các hệ số của $r$. Như với $e$, với $|x| \ge 1$ ta được $|r(x)| \le R\,|x|^{n-1}$. Vậy với $|x| \ge M$,
$$ \left|\frac{r(x)}{d(x)}\right| \le \frac{R\,|x|^{n-1}}{\frac{1}{2}|b|\,|x|^n} = \frac{2R}{|b|} \cdot \frac{1}{|x|}. $$
Vậy các số $C = \frac{2R}{|b|}$ và $M$ thỏa mãn.
:::

Hãy đặt @prop:pdiv-fraction và @prop:pdiv-proper-small cạnh nhau. Với $|x|$ lớn, khoảng cách giữa $\frac{p(x)}{d(x)}$ và thương $q(x)$ không quá $\frac{C}{|x|}$, và khoảng cách này nhỏ tùy ý khi $|x|$ lớn. Nếu $q$ có bậc 1, đồ thị của $\frac{p}{d}$ tiến sát tới một đường thẳng xiên, như trong @fig:pdiv-fraction-graphs[(b)]. Chương 11 gọi một đường thẳng như vậy là một tiệm cận xiên, và tìm nó bằng phép chia theo cột.

::: pitfall pit:pdiv-cancel
Đừng giản ước các hạng tử trong một phân thức đại số. Phân thức $\frac{x^2 + 4}{x + 2}$ không bằng $x + 2$, và cũng không bằng $\frac{x^2}{x} + \frac{4}{2}$. Chỉ có một nhân tử chung của toàn bộ tử và toàn bộ mẫu mới được giản ước. Phép chia theo cột cho $x^2 + 4 = (x + 2)(x - 2) + 8$, nên $\frac{x^2 + 4}{x + 2} = x - 2 + \frac{8}{x + 2}$.
:::

::: check chk:pdiv-fractions
1. Phân thức nào trong các phân thức sau là phân thức thực sự: $\frac{3}{x + 1}$, $\frac{x + 1}{x + 3}$, $\frac{x^2}{x^3 - 1}$, $\frac{5}{1}$?
2. Viết $\frac{3x + 7}{x + 2}$ thành một đa thức cộng với một phân thức thực sự.
3. Viết $\frac{x^3 + x}{x^2 + 1}$ thành một đa thức cộng với một phân thức thực sự.
4. Với những số nguyên $n$ nào thì $\frac{2n + 3}{n + 1}$ là một số nguyên?
:::
