---
title: "Đấu giá giá thứ hai"
source: content/C21-game-theory/06-bayesian-games/04-bayg-second-price.md
source_hash: "625696a1"
translator: agent
reviewed_by: ""
---

Từ đây cho đến @sec:bayg-purification, các kiểu là các giá trị trong một khoảng, nên các tập $T_i$ vô hạn. Mục này và mục sau xét mô hình đơn giản nhất loại này, các cuộc đấu giá một vật với các giá trị riêng độc lập.

## Mô hình

Có $n \ge 2$ người đấu giá. Giá trị $v_i$ của người đấu giá $i$ đối với vật là kiểu của cô. Các giá trị độc lập, mỗi giá trị có cùng hàm phân phối $F$ trên $[0, 1]$, và người đấu giá $i$ biết $v_i$ và $F$ nhưng không biết các giá trị khác. Các giá trị là *riêng*: giá trị của người đấu giá $i$ không phụ thuộc vào thông tin của những người khác. Mỗi người đấu giá nộp một giá đặt $b_i \ge 0$. Giá đặt cao nhất thắng; nếu nhiều giá đặt cùng bằng giá cao nhất, người thắng được rút đều trong số đó. Người thắng trả một giá, những người khác không trả gì, và lợi ích của người thắng là giá trị của cô trừ đi giá phải trả.

Một chiến lược của người đấu giá $i$ là một hàm đặt giá $\beta_i : [0, 1] \to [0, \infty)$. Với các cuộc đấu giá, ta dùng @prop:bayg-interim làm định nghĩa cân bằng: một bộ $(\beta_1, \dots, \beta_n)$ là một cân bằng Bayes-Nash nếu với mọi người đấu giá $i$ và mọi giá trị $v_i$, giá đặt $\beta_i(v_i)$ cực đại hóa lợi ích kỳ vọng của cô. Kỳ vọng lấy theo các giá trị của những người đấu giá khác, những người theo các hàm đặt giá của họ. Mọi hàm đặt giá trong chương này đều đơn điệu, nên các kỳ vọng được định nghĩa tốt.

::: definition def:bayg-second-price (Đấu giá giá thứ hai) {lean="none: không dự định nối với Lean"}
Trong **đấu giá giá thứ hai**, người đặt giá cao nhất thắng và trả giá cao nhất trong các giá đặt khác.
:::

Nó còn được gọi là đấu giá Vickrey, theo bài báo năm 1961 của Vickrey về đấu giá và đấu thầu kín cạnh tranh [@vickrey1961]. Một giá đặt $b_i$ *trội yếu* so với một giá đặt $b_i'$ với giá trị $v_i$ nếu nó cho lợi ích ít nhất bằng chống lại mọi bộ $b_{-i}$ các giá đặt khác, và cho lợi ích lớn hơn chống lại một bộ nào đó. Một giá đặt là *trội yếu* nếu nó trội yếu so với mọi giá đặt khác.

::: proposition prop:bayg-second-price (Đặt giá trung thực) {lean="none: không dự định nối với Lean"}
Trong đấu giá giá thứ hai, với mọi người đấu giá và mọi giá trị $v_i$, giá đặt $b_i = v_i$ là trội yếu. Vậy đặt giá bằng giá trị là một cân bằng Bayes-Nash, với mọi phân phối $F$.
:::

::: proof
Cố định $v = v_i$ và các giá đặt khác, và đặt $c = \max_{j \ne i} b_j$. Với giá đặt $b$, người đấu giá $i$ thua nếu $b < c$ và nhận $0$. Nếu $b > c$, cô thắng và nhận $v - c$. Nếu $b = c$, cô thắng với một xác suất $\rho \in (0, 1]$ và nhận $\rho(v - c)$. Vậy lợi ích của cô chỉ phụ thuộc vào $b$ qua vị trí của $b$ so với $c$.

Cho $b \ne v$. Nếu $c < \min(v, b)$, cả hai giá đặt đều thắng với giá $c$. Nếu $c > \max(v, b)$, cả hai đều thua. Trong các trường hợp này các lợi ích bằng nhau. Còn lại trường hợp $c$ nằm giữa $v$ và $b$, kể cả hai đầu mút.

Nếu $b < v$ và $b \le c \le v$: giá đặt $v$ nhận $v - c \ge 0$ khi $c < v$, và $\rho'(v - c) = 0$ khi $c = v$. Giá đặt $b$ nhận $0$ hoặc $\rho(v - c)$, không vượt quá $v - c$. Vậy giá đặt $v$ nhận ít nhất bằng, và nó nhận nhiều hơn ngặt khi $b < c < v$.

Nếu $b > v$ và $v \le c \le b$: giá đặt $v$ nhận $0$, vì nó thua hoặc hòa với giá $c = v$. Giá đặt $b$ nhận $v - c \le 0$ hoặc $\rho(v - c) \le 0$. Vậy một lần nữa giá đặt $v$ nhận ít nhất bằng, và nó nhận nhiều hơn ngặt khi $v < c < b$.

Vậy giá đặt $v$ không bao giờ tệ hơn $b$, và nó tốt hơn ngặt chống lại bộ trong đó một người đấu giá khác đặt một số nằm ngặt giữa $b$ và $v$ và những người còn lại đặt $0$. Điều này đúng với mọi bộ giá đặt, nên nó đúng theo kỳ vọng chống lại mọi hàm đặt giá của những người khác. Đặc biệt, khi những người khác đặt giá bằng giá trị của họ, giá đặt $v_i$ cực đại hóa lợi ích kỳ vọng của mọi giá trị $v_i$. Lập luận chỉ dùng $\rho > 0$, nên nó đúng với mọi quy tắc phá thế hòa.
:::

Chứng minh hoàn toàn không dùng xác suất: giá đặt $v_i$ là tốt nhất chống lại mọi bộ giá đặt, không chỉ theo kỳ vọng. Vậy cân bằng không phụ thuộc vào $F$, cũng không phụ thuộc vào điều người đấu giá $i$ tin về những người khác. Đây là một tính chất mạnh hơn một cân bằng Bayes-Nash. Đấu giá giá thứ hai có những cân bằng khác, với các chiến lược bị trội yếu; @exr:bayg-second-price-other tìm một cân bằng trong đó người bán nhận $0$.

## Doanh thu

Khi mọi người đấu giá đặt giá bằng giá trị của mình, người thắng là người đấu giá có giá trị cao nhất, và cô trả giá trị cao thứ hai. Đặt $Y_i = \max_{j \ne i} v_j$ là giá trị cao nhất của những người khác. Nếu $F$ liên tục, các trường hợp hòa có xác suất $0$, và $Y_i$ có hàm phân phối
$$ G(y) = \mathbb{P}(Y_i \le y) = F(y)^{n - 1} , $$
theo tính độc lập. Vậy khoản trả kỳ vọng của người đấu giá $i$ có giá trị $v$ là
$$ \mathbb{E}\bigl[Y_i \mathbf{1}_{\{Y_i < v\}}\bigr] = \int_0^v t \, dG(t) , $$ {#eq:bayg-second-price-payment}
một tích phân mà @sec:bayg-first-price gặp lại. Để tính doanh thu của người bán, ta cần phân phối của giá trị cao thứ hai $V_{(2)}$. Nó không vượt quá $y$ nếu mọi giá trị đều không vượt quá $y$, hoặc nếu đúng một giá trị lớn hơn $y$:
$$ \mathbb{P}(V_{(2)} \le y) = F(y)^n + n F(y)^{n - 1} \bigl(1 - F(y)\bigr) . $$ {#eq:bayg-second-highest}

::: example ex:bayg-second-price-uniform (Các giá trị đều)
Cho $F(y) = y$ trên $[0, 1]$. Theo @eq:bayg-second-highest và công thức đuôi (@prop:tail-formula),
$$ \mathbb{E}[V_{(2)}] = \int_0^1 \bigl(1 - y^n - n y^{n - 1} + n y^n\bigr) \, dy = 1 - \frac{1}{n + 1} - 1 + \frac{n}{n + 1} = \frac{n - 1}{n + 1} . $$
Vậy doanh thu kỳ vọng là $\frac13$, $\frac12$ và $\frac23$ với $n = 2$, $3$ và $5$, và nó dần tới $1$ khi $n$ tăng. Theo @eq:bayg-second-price-payment với $G(t) = t^{n - 1}$, một người đấu giá có giá trị $v$ trả trung bình $\frac{n - 1}{n} v^n$, và cô thắng với xác suất $v^{n - 1}$. Chương trình của chương này tính các doanh thu này bằng số học chính xác, và nó kiểm tra chúng bằng một mô phỏng $10^5$ cuộc đấu giá với mỗi $n$, với một hạt giống cố định.
:::

Đấu giá giá thứ hai không phải là cuộc đấu giá cho người bán nhiều nhất. Một người bán đặt một giá sàn, tức là một giá đặt thấp nhất được chấp nhận, có thể được lợi; @exr:bayg-first-price-reserve tính khoản lợi đó cho đấu giá giá thứ nhất. Cuộc đấu giá nào cực đại hóa doanh thu là một câu hỏi của thiết kế cơ chế, mà tập C34 xét.

::: check chk:bayg-second-price
1. Ba người đấu giá đặt $0.3$, $0.7$ và $0.5$ trong một cuộc đấu giá giá thứ hai. Ai thắng, và giá là bao nhiêu?
2. Trong @ex:bayg-second-price-uniform với $n = 2$, lợi ích kỳ vọng của một người đấu giá có giá trị $v$ là bao nhiêu?
3. Một người đấu giá có giá trị $0.6$ đặt $0.8$ trong một cuộc đấu giá giá thứ hai. Với những giá đặt khác cao nhất $c$ nào thì cô nhận lợi ích thấp hơn so với khi đặt $0.6$?
:::
