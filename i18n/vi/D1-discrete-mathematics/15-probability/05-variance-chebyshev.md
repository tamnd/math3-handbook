---
title: Phương sai và bất đẳng thức Chebyshev
source: content/D1-discrete-mathematics/15-probability/05-variance-chebyshev.md
source_hash: "65635faf"
translator: agent
reviewed_by: ""
---

Kỳ vọng cho biết tâm của một biến ngẫu nhiên. Nó không cho biết các giá trị trải rộng bao xa quanh tâm. Một con xúc xắc cân đối và một đồng xu trả 1 hoặc 6 với cơ hội ngang nhau đều có trung bình $7/2$, nhưng cái thứ hai trải rộng hơn. Phương sai đo độ trải rộng này, và bất đẳng thức Chebyshev biến nó thành một cận cho các xác suất.

## Phương sai

::: definition def:variance-finite (Phương sai)
Cho $X$ là một biến ngẫu nhiên trên một không gian hữu hạn, với $\mu = \mathbb{E}[X]$. **Phương sai** của $X$ là
$$ \operatorname{Var}(X) = \mathbb{E}\bigl[(X - \mu)^2\bigr] = \sum_{\omega \in \Omega} p(\omega) \bigl(X(\omega) - \mu\bigr)^2 . $$
Căn bậc hai của nó là độ lệch chuẩn của $X$.
:::

::: lean def:variance-finite
:::

Phương sai là một tổng các số hạng không âm, nên $\operatorname{Var}(X) \ge 0$. Nó bằng 0 đúng khi $X$ bằng $\mu$ tại mọi kết cục có trọng số dương. Độ lệch chuẩn có cùng đơn vị với $X$; phương sai thì dễ tính hơn.

::: proposition prop:dp-variance-rules (Các quy tắc cho phương sai)
Cho $X$ và $Y$ là các biến ngẫu nhiên trên một không gian hữu hạn, và cho $a$ và $b$ là các số thực.

1. $\operatorname{Var}(X) = \mathbb{E}[X^2] - \mathbb{E}[X]^2$.
2. $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$.
3. Nếu $X$ và $Y$ độc lập, thì $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$.
:::

::: proof
Phần 1: khai triển bình phương, $(X - \mu)^2 = X^2 - 2\mu X + \mu^2$, và dùng tính tuyến tính: $\mathbb{E}[X^2] - 2\mu \cdot \mu + \mu^2 = \mathbb{E}[X^2] - \mu^2$. Phần 2: $aX + b$ có trung bình $a\mu + b$, nên $(aX + b) - (a\mu + b) = a(X - \mu)$, và bình phương của nó là $a^2 (X - \mu)^2$.

Phần 3: đặt $\nu = \mathbb{E}[Y]$. Khi đó $X + Y$ trừ đi trung bình của nó là $(X - \mu) + (Y - \nu)$, và
$$ \operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2 \, \mathbb{E}\bigl[(X - \mu)(Y - \nu)\bigr] . $$
Các biến ngẫu nhiên $X - \mu$ và $Y - \nu$ độc lập, vì mỗi biến cố $\{X - \mu = s\}$ là một biến cố $\{X = s + \mu\}$. Theo @prop:dp-product-mean, kỳ vọng cuối cùng là $\mathbb{E}[X - \mu] \, \mathbb{E}[Y - \nu] = 0 \cdot 0$.
:::

::: lean prop:dp-variance-rules
:::

Chứng minh của phần 3 chỉ dùng việc $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$ với mỗi cặp. Vậy phương sai của một tổng các biến ngẫu nhiên độc lập từng đôi là tổng các phương sai của chúng.

::: example ex:dp-variance-trials (Phương sai của số lần thành công)
Một biến chỉ thị $\chi_A$ với $\mathbb{P}(A) = q$ thỏa mãn $\chi_A^2 = \chi_A$, nên $\operatorname{Var}(\chi_A) = q - q^2 = q(1 - q)$. Số lần thành công trong $n$ phép thử độc lập với xác suất thành công $q$ là một tổng của $n$ biến chỉ thị độc lập. Vậy nó có trung bình $nq$ và phương sai $nq(1 - q)$. Với một con xúc xắc cân đối, $\mathbb{E}[X^2] = 91/6$ và phương sai là $91/6 - 49/4 = 35/12$.
:::

## Markov và Chebyshev

Một biến ngẫu nhiên có các giá trị không bao giờ âm thì không thể thường xuyên lớn hơn nhiều so với trung bình của nó: các giá trị lớn sẽ kéo trung bình lên.

::: proposition prop:dp-markov (Bất đẳng thức Markov)
Cho $X$ là một biến ngẫu nhiên với $X(\omega) \ge 0$ với mọi $\omega$, và cho $a > 0$. Khi đó
$$ \mathbb{P}(X \ge a) \le \frac{\mathbb{E}[X]}{a} . $$
:::

::: proof
Đặt $A = \{X \ge a\}$. Tại mỗi kết cục, $X \ge a \chi_A$: trên $A$, vế phải là $a \le X$, và ngoài $A$, nó là $0 \le X$. Mỗi số hạng của tổng cho $\mathbb{E}[X]$ ít nhất bằng số hạng tương ứng cho $a \chi_A$, nên $\mathbb{E}[X] \ge a \, \mathbb{E}[\chi_A] = a \, \mathbb{P}(A)$.
:::

::: lean prop:dp-markov
:::

::: theorem thm:chebyshev-finite (Bất đẳng thức Chebyshev)
Cho $X$ là một biến ngẫu nhiên trên một không gian hữu hạn với trung bình $\mu$, và cho $t > 0$. Khi đó
$$ \mathbb{P}\bigl(\lvert X - \mu \rvert \ge t\bigr) \le \frac{\operatorname{Var}(X)}{t^2} . $$
:::

::: proof
Các biến cố $\{\lvert X - \mu \rvert \ge t\}$ và $\{(X - \mu)^2 \ge t^2\}$ là một. Áp dụng @prop:dp-markov cho biến ngẫu nhiên $(X - \mu)^2 \ge 0$ với $a = t^2$; trung bình của nó là $\operatorname{Var}(X)$.
:::

::: lean thm:chebyshev-finite
:::

Bất đẳng thức Chebyshev nói rằng một biến ngẫu nhiên hiếm khi nằm cách trung bình của nó nhiều độ lệch chuẩn: với $t = k \sqrt{\operatorname{Var}(X)}$, cận là $1/k^2$. Cận này thường còn xa giá trị thật, nhưng nó đúng với mọi biến ngẫu nhiên, và nó chỉ cần phương sai.

## Một mô phỏng tốt đến đâu?

Gọi $\hat p$ là ước lượng của @alg:simulate-finite: trung bình của $T$ biến chỉ thị độc lập có trung bình $p = \mathbb{P}(A)$. Theo @prop:dp-variance-rules, $T \hat p$ có phương sai $T p (1 - p)$, nên $\hat p$ có phương sai $p(1 - p)/T \le 1/(4T)$, vì $p(1 - p) \le 1/4$. Bất đẳng thức Chebyshev cho
$$ \mathbb{P}\bigl(\lvert \hat p - p \rvert \ge \varepsilon\bigr) \le \frac{1}{4 T \varepsilon^2} . $$ {#eq:dp-simulation-error}
Với $T = 100\,000$ lần chạy và $\varepsilon = 0.01$, cận là $0.025$: ước lượng lệch khỏi $p$ từ $0.01$ trở lên trong nhiều nhất một trên bốn mươi lần chạy toàn bộ mô phỏng. Để giảm $\varepsilon$ đi một nửa, bạn cần số lần chạy gấp bốn. Sai số của một mô phỏng giảm như $1/\sqrt{T}$, tức là chậm.

Cùng lập luận đó cho thấy tỉ lệ mặt ngửa trong $n$ lần tung một đồng xu cân đối tiến tới $1/2$: xác suất để tỉ lệ nằm ngoài $(1/2 - \varepsilon, 1/2 + \varepsilon)$ không quá $1/(4n\varepsilon^2)$, và số này tiến tới 0. Đây là luật yếu số lớn cho đồng xu; P1 chứng minh nó cho mọi biến ngẫu nhiên có phương sai.

::: check chk:dp-variance
1. Tìm phương sai của số lần ra mặt ngửa trong 100 lần tung một đồng xu cân đối.
2. Một biến ngẫu nhiên $X \ge 0$ có trung bình 2. Bất đẳng thức Markov nói gì về $\mathbb{P}(X \ge 10)$?
3. @eq:dp-simulation-error cần bao nhiêu lần chạy với $\varepsilon = 0.005$ và cận $0.05$?
:::
