---
title: Các bất đẳng thức Markov và Chebyshev
source: content/P1-probability/04-expectation/06-exp-inequalities.md
source_hash: "db721c0f"
translator: agent
reviewed_by: ""
---

Ở một thị trấn, thu nhập trung bình hằng tháng là 2000 euro. Tỉ lệ người có thu nhập từ 20000 euro trở lên có thể lớn đến đâu? Nếu hơn một phần mười số người có thu nhập như vậy, thì riêng thu nhập của họ đã đẩy mức trung bình lên trên $\frac{1}{10} \cdot 20000 = 2000$ euro, vì không ai có thu nhập dưới 0. Vậy nhiều nhất một phần mười số người có thu nhập cao như thế. Ta chỉ biết giá trị trung bình, vậy mà ta có được một cận cho một xác suất. Mục này biến lập luận đó thành hai bất đẳng thức.

## Bất đẳng thức Markov

::: theorem thm:markov-inequality (Bất đẳng thức Markov)
Cho $X \ge 0$ là một biến ngẫu nhiên, và cho $a > 0$. Khi đó
$$ \mathbb{P}(X \ge a) \le \frac{\mathbb{E}[X]}{a} . $$
:::

::: proof
Đặt $A = \{X \ge a\}$. Tại mỗi kết cục, $a \mathbf{1}_A \le X$: trên $A$ vế trái là $a \le X$, còn ngoài $A$ nó là $0 \le X$. Theo tính đơn điệu và tính tuyến tính (@thm:linearity-expectation), $a \, \mathbb{P}(A) = \mathbb{E}[a \mathbf{1}_A] \le \mathbb{E}[X]$. Chia cho $a$. Nếu $\mathbb{E}[X] = \infty$, khẳng định vẫn đúng.
:::

::: lean thm:markov-inequality
:::

Với một mật độ $f$, chứng minh đọc như sau. Trong $\mathbb{E}[X] = \int_0^\infty x f(x) \, dx$, phần tích phân trên $[0, a)$ không âm. Phần trên $[a, \infty)$ ít nhất bằng $a \int_a^\infty f(x) \, dx = a \, \mathbb{P}(X \ge a)$. @fig:exp-markov-bound so sánh cận này với đuôi thật.

::: figure fig:exp-markov-bound {fig=p1-markov-bound width=1}
Bất đẳng thức Markov cho phân phối mũ có kỳ vọng 1. (a) Mật độ, với đuôi $\mathbb{P}(X \ge a)$ được tô cho $a = 2$. (b) Đuôi chính xác $\mathbb{P}(X \ge a) = e^{-a}$ (màu) và cận $\frac{1}{a}$ (xám). Cận nằm trên đuôi với mọi $a > 0$, và nó vô dụng khi $a \le 1$.
:::

Cận này là cận tốt nhất chỉ dùng kỳ vọng. Cho $X$ bằng $a$ với xác suất $p$ và bằng 0 trong trường hợp còn lại. Khi đó $\mathbb{E}[X] = ap$, và $\mathbb{P}(X \ge a) = p = \mathbb{E}[X]/a$: dấu bằng xảy ra. Bất đẳng thức cần điều kiện $X \ge 0$. Một biến nhận cả hai dấu và có kỳ vọng 0, chẳng hạn $\pm 1$ với xác suất bằng nhau, có $\mathbb{P}(X \ge 1) = \frac12$, trong khi $\mathbb{E}[X]/1 = 0$.

## Bất đẳng thức Chebyshev

Áp dụng bất đẳng thức Markov cho $(X - \mu)^2$, ta chặn xác suất của một độ lệch lớn khỏi kỳ vọng bằng phương sai.

::: theorem thm:chebyshev-inequality (Bất đẳng thức Chebyshev)
Cho $X$ là một biến ngẫu nhiên với $\mathbb{E}[X^2] < \infty$, có kỳ vọng $\mu$ và độ lệch chuẩn $\sigma$. Với mọi $t > 0$,
$$ \mathbb{P}(|X - \mu| \ge t) \le \frac{\operatorname{Var}(X)}{t^2} . $$
Với $t = k\sigma$, trong đó $k > 0$ và $\sigma > 0$, bất đẳng thức trở thành $\mathbb{P}(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}$.
:::

::: proof
Hai biến cố $\{|X - \mu| \ge t\}$ và $\{(X - \mu)^2 \ge t^2\}$ bằng nhau. Áp dụng @thm:markov-inequality cho biến $(X - \mu)^2 \ge 0$ và số $t^2$:
$$ \mathbb{P}\big((X - \mu)^2 \ge t^2\big) \le \frac{\mathbb{E}[(X - \mu)^2]}{t^2} = \frac{\operatorname{Var}(X)}{t^2} . $$
:::

::: lean thm:chebyshev-inequality
:::

Vậy một biến nằm cách kỳ vọng của nó không quá 2 độ lệch chuẩn với xác suất ít nhất $\frac34$, và không quá 3 độ lệch chuẩn với xác suất ít nhất $\frac89$. Các cận này đúng với mọi phân phối có phương sai. Với một phân phối cụ thể, các xác suất thật thường lớn hơn nhiều, như @fig:exp-chebyshev-bound cho thấy.

::: figure fig:exp-chebyshev-bound {fig=p1-chebyshev-bound width=1}
Bất đẳng thức Chebyshev cho phân phối chuẩn tắc. (a) Hai đuôi bên ngoài $\pm k\sigma$, được tô cho $k = 1.5$. (b) Xác suất $\mathbb{P}(|X - \mu| \ge k\sigma)$ với phân phối chuẩn (màu), với phân phối đều (nét đứt), và cận $\frac{1}{k^2}$ (xám). Cận nằm trên cả hai đường, và cách xa chúng.
:::

Không thể làm tốt hơn cận $\frac{1}{k^2}$ cho mọi phân phối cùng một lúc. Với $k \ge 1$, cho $X$ bằng $-k$ và bằng $k$, mỗi giá trị với xác suất $\frac{1}{2k^2}$, và bằng 0 trong trường hợp còn lại. Khi đó $\mu = 0$, $\operatorname{Var}(X) = k^2 \cdot \frac{1}{k^2} = 1$, và $\mathbb{P}(|X| \ge k) = \frac{1}{k^2}$.

## Ứng dụng

::: example ex:exp-chebyshev-worked (Ví dụ mẫu: một thời gian chờ)
Một thời gian chờ $X$ có phân phối mũ với kỳ vọng 10 phút. Hãy chặn $\mathbb{P}(X \ge 30)$ bằng mỗi bất đẳng thức, và so sánh với giá trị thật.

Markov: $\mathbb{P}(X \ge 30) \le \frac{10}{30} = \frac13$. Chebyshev: phương sai bằng $10^2 = 100$ (@ex:exp-variance-examples), và $X \ge 30$ kéo theo $|X - 10| \ge 20$, nên $\mathbb{P}(X \ge 30) \le \frac{100}{400} = \frac14$. Giá trị thật là $e^{-3} \approx 0.050$. Cả hai cận đều đúng và đều yếu. Chúng chỉ dùng một hoặc hai con số của phân phối, và chúng đúng với mọi phân phối có các con số đó.
:::

Kết quả tiếp theo dùng bất đẳng thức Chebyshev để chứng minh một điều mà ta đã dùng một cách không chính thức: một biến không có độ phân tán là một hằng số.

::: proposition prop:exp-variance-zero (Phương sai bằng 0)
Cho $\mathbb{E}[X^2] < \infty$. Khi đó $\operatorname{Var}(X) = 0$ khi và chỉ khi $\mathbb{P}(X = \mu) = 1$, trong đó $\mu = \mathbb{E}[X]$.
:::

::: proof
Nếu $\mathbb{P}(X = \mu) = 1$, thì $(X - \mu)^2$ bằng 0 với xác suất 1, và kỳ vọng của nó bằng 0. Ngược lại, giả sử $\operatorname{Var}(X) = 0$. Theo @thm:chebyshev-inequality, $\mathbb{P}(|X - \mu| \ge \frac1n) \le 0$ với mọi $n \ge 1$. Các biến cố $\{|X - \mu| \ge \frac1n\}$ tăng theo $n$, và hợp của chúng là $\{X \ne \mu\}$. Theo tính liên tục của xác suất (@thm:continuity-of-probability), $\mathbb{P}(X \ne \mu) = \lim_n 0 = 0$.
:::

::: lean prop:exp-variance-zero
:::

Ở Chương 10, bất đẳng thức Chebyshev áp dụng cho trung bình của $n$ phép thử độc lập sẽ chứng minh luật yếu số lớn. Trung bình của các phép thử gần với kỳ vọng với xác suất gần 1.

::: pitfall pit:exp-bounds-above-one (Một cận lớn hơn 1 không cho biết gì)
Với $k \le 1$, cận $\frac{1}{k^2}$ lớn hơn hoặc bằng 1, nên nó không cho biết gì. Tương tự, cận Markov không cho biết gì khi $a \le \mathbb{E}[X]$. Ngoài ra, hãy kiểm tra điều kiện $X \ge 0$ trước khi dùng bất đẳng thức Markov, và điều kiện $\mathbb{E}[X^2] < \infty$ trước khi dùng bất đẳng thức Chebyshev.
:::

::: check chk:exp-inequalities
1. Thời gian $T$ để một sinh viên làm xong một bài thi có giá trị trung bình là 60 phút. Hãy chặn xác suất để một sinh viên cần từ 2 giờ trở lên.
2. Một biến có kỳ vọng 50 và độ lệch chuẩn 5. Hãy tìm một cận dưới cho $\mathbb{P}(40 < X < 60)$.
3. Vì sao bất đẳng thức Markov không đúng với một biến nhận giá trị âm? Hãy cho một ví dụ.
:::
