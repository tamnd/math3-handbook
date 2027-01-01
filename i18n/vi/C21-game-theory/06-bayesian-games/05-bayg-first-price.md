---
title: "Đấu giá giá thứ nhất"
source: content/C21-game-theory/06-bayesian-games/05-bayg-first-price.md
source_hash: "ff2aa97c"
translator: agent
reviewed_by: ""
---

Trong **đấu giá giá thứ nhất**, người đặt giá cao nhất thắng và trả giá đặt của chính mình. Bây giờ một giá đặt bằng giá trị cho lợi ích $0$, nên mọi người đấu giá đều hạ giá đặt của mình xuống dưới giá trị, và mức hạ phụ thuộc vào việc những người khác làm gì. Không có chiến lược trội, và ta tìm một cân bằng Bayes-Nash đối xứng: một hàm đặt giá $\beta$ mà mọi người đấu giá đều dùng. Mô hình là mô hình của @sec:bayg-second-price: $n \ge 2$ người đấu giá, các giá trị riêng độc lập có hàm phân phối $F$ trên $[0, 1]$, và các trường hợp hòa được phá đều.

## Một phỏng đoán từ điều kiện bậc nhất

Giả sử những người khác đặt $\beta(v_j)$, trong đó $\beta$ tăng ngặt và khả vi, và cho $G = F^{n - 1}$ là hàm phân phối của giá trị khác cao nhất $Y_i$, như trong @sec:bayg-second-price. Một người đấu giá có giá trị $v$ đặt $\beta(w)$ thắng đúng những người khác có giá trị nhỏ hơn $w$, nên cô thắng với xác suất $G(w)$ và nhận
$$ \pi(w, v) = \bigl(v - \beta(w)\bigr) G(w) . $$ {#eq:bayg-first-price-payoff}
Nếu $\beta$ là một cân bằng, giá trị $v$ làm tốt nhất với $w = v$, nên đạo hàm theo $w$ bằng không tại $w = v$:
$$ v g(v) - \beta'(v) G(v) - \beta(v) g(v) = 0, \qquad \text{tức là} \qquad \bigl(G \beta\bigr)'(v) = v g(v) , $$
trong đó $g = G'$. Lấy tích phân từ $0$, tại đó $G(0)\beta(0) = 0$. Điều này cho $G(v) \beta(v) = \int_0^v t g(t) \, dt$, tích phân @eq:bayg-second-price-payment. Định lý sau chứng minh rằng phỏng đoán này là một cân bằng, và là cân bằng duy nhất thuộc loại của nó.

::: theorem thm:bayg-first-price (Cân bằng đối xứng của đấu giá giá thứ nhất) {lean="none: không dự định nối với Lean"}
Cho $n \ge 2$, và cho $F(y) = \int_0^y f(t) \, dt$, trong đó $f$ là một mật độ liên tục trên $[0, 1]$ với $f > 0$ trên $(0, 1)$. Đặt $G = F^{n - 1}$ và $g = G'$. Định nghĩa $\beta(0) = 0$ và
$$ \beta(v) = v - \frac{1}{G(v)} \int_0^v G(t) \, dt \qquad (0 < v \le 1) . $$ {#eq:bayg-first-price-bid}

1. $\beta(v) = \mathbb{E}[Y_i \mid Y_i < v]$ với $v > 0$, và $\beta$ liên tục và tăng ngặt trên $[0, 1]$, với $0 < \beta(v) < v$ khi $0 < v \le 1$.
2. Bộ chiến lược trong đó mọi người đấu giá đặt $\beta(v_i)$ là một cân bằng Bayes-Nash của đấu giá giá thứ nhất.
3. Trong cân bằng này, mỗi giá trị $v$ trả trung bình cùng một khoản như trong đấu giá giá thứ hai với các giá đặt trung thực, và người bán nhận cùng một doanh thu kỳ vọng $\mathbb{E}[V_{(2)}]$ trong cả hai cuộc đấu giá.
4. Nếu $s$ là một hàm đặt giá liên tục trên $[0, 1]$, khả vi trên $(0, 1)$ và tăng ngặt, và việc mọi người đấu giá đặt $s(v_i)$ là một cân bằng Bayes-Nash, thì $s = \beta$.
:::

::: proof
Phần 1. Hàm $G$ khả vi liên tục với $g = (n - 1) F^{n - 2} f$, dương trên $(0, 1)$; nên $G(v) > 0$ với $v > 0$. Tích phân từng phần (@thm:integration-by-parts) cho
$$ \int_0^v t g(t) \, dt = v G(v) - \int_0^v G(t) \, dt , $$
nên $G(v) \beta(v) = \int_0^v t g(t) \, dt$. Chia cho $G(v) = \mathbb{P}(Y_i < v)$ cho [[conditional-expectation|trung bình có điều kiện]] của $Y_i$ khi biết biến cố $\{Y_i < v\}$. Vì $0 < t < v$ trên $(0, v)$ và $g > 0$ ở đó, tích phân nằm ngặt giữa $0$ và $v G(v)$, nên $0 < \beta(v) < v$. Đặc biệt $\beta(v) \to 0$ khi $v \to 0$, và $\beta$ liên tục trên $[0, 1]$. Trên $(0, 1)$, quy tắc đạo hàm của thương cho
$$ \beta'(v) = \frac{v g(v) G(v) - g(v) \int_0^v t g(t) \, dt}{G(v)^2} = \frac{g(v)}{G(v)} \bigl(v - \beta(v)\bigr) > 0 , $$
nên $\beta$ tăng ngặt trên $[0, 1]$.

Phần 2. Cho những người khác đặt $\beta(v_j)$, và cho người đấu giá $i$ có giá trị $v$. Vì $F$ liên tục và $\beta$ tăng ngặt, hai người đấu giá hòa với xác suất $0$, và một giá đặt $b$ bằng $\beta(v_j)$ với xác suất $0$. Một giá đặt $b \ge \beta(1)$ thắng với xác suất $1$ và cho $v - b \le v - \beta(1)$, là lợi ích của giá đặt $\beta(1)$. Mỗi giá đặt $b \in [0, \beta(1)]$ bằng $\beta(w)$ với một $w \in [0, 1]$ nào đó, theo định lý giá trị trung gian, và nó cho @eq:bayg-first-price-payoff. Vậy chỉ cần so sánh các giá đặt $\beta(w)$. Theo phần 1,
$$ \pi(w, v) = v G(w) - \int_0^w t g(t) \, dt , $$
nên
$$ \pi(v, v) - \pi(w, v) = v \bigl(G(v) - G(w)\bigr) - \int_w^v t g(t) \, dt = \int_w^v (v - t) g(t) \, dt . $$
Nếu $w < v$, hàm dưới dấu tích phân không âm trên $[w, v]$. Nếu $w > v$, tích phân bằng $\int_v^w (t - v) g(t) \, dt$, với hàm dưới dấu tích phân không âm. Trong cả hai trường hợp $\pi(v, v) \ge \pi(w, v)$, nên giá đặt $\beta(v)$ là một giá đặt tốt nhất cho giá trị $v$, và theo dạng trung gian của định nghĩa, bộ chiến lược là một cân bằng.

Phần 3. Một người đấu giá có giá trị $v$ thắng với xác suất $G(v)$ và khi đó trả $\beta(v)$, nên cô trả trung bình $\beta(v) G(v) = \int_0^v t \, dG(t)$. Đây là @eq:bayg-second-price-payment, khoản trả trung bình của giá trị $v$ trong đấu giá giá thứ hai với các giá đặt trung thực. Doanh thu kỳ vọng là tổng theo các người đấu giá của các trung bình của các khoản trả này theo $v_i$, nên nó như nhau trong cả hai cuộc đấu giá, và trong đấu giá giá thứ hai nó bằng $\mathbb{E}[V_{(2)}]$.

Phần 4. Cho $s$ là một cân bằng như vậy. Như trong phần 2, một người đấu giá có giá trị $v$ đặt $s(w)$ thắng với xác suất $G(w)$ và nhận $(v - s(w)) G(w)$. Với $v \in (0, 1)$, hàm $w \mapsto (v - s(w)) G(w)$ khả vi trên $(0, 1)$ và đạt cực đại trên $(0, 1)$ tại $w = v$, nên đạo hàm của nó bằng không tại đó:
$$ \bigl(G s\bigr)'(v) = v g(v) \qquad (0 < v < 1) . $$
Với $0 < \delta < v < 1$, lấy tích phân từ $\delta$ đến $v$ cho $G(v) s(v) - G(\delta) s(\delta) = \int_\delta^v t g(t) \, dt$. Khi $\delta \to 0$, $G(\delta) \to 0$ và $s(\delta)$ vẫn bị chặn, vì $s$ liên tục trên $[0, 1]$. Vậy $G(v) s(v) = \int_0^v t g(t) \, dt$, và $s(v) = \beta(v)$ với $0 < v < 1$. Do tính liên tục, $s = \beta$ trên $[0, 1]$.
:::

Phần 1 cho giá đặt một ý nghĩa. Một người đấu giá có giá trị $v$ đặt đúng khoản mà cô kỳ vọng phải trả trong đấu giá giá thứ hai nếu cô thắng ở đó: trung bình của giá trị khác cao nhất, khi biết rằng nó nhỏ hơn $v$. Phần 3 là một trường hợp riêng của định lý tương đương doanh thu của lý thuyết đấu giá, mà tập C34 sẽ xét trong ngôn ngữ của thiết kế cơ chế; chúng tôi không phát biểu nó ở đây.

::: example ex:bayg-first-price-uniform (Các giá trị đều)
Cho $F(y) = y$. Khi đó $G(t) = t^{n - 1}$, $\int_0^v G(t) \, dt = v^n / n$, và @eq:bayg-first-price-bid cho
$$ \beta(v) = v - \frac{v^n / n}{v^{n - 1}} = \frac{n - 1}{n} \, v . $$
Với $n = 2$, đây là giá đặt $v/2$ của @sec:bayg-opening. Khi $n$ tăng, giá đặt tiến gần đến giá trị: với nhiều đối thủ hơn, một người đấu giá hạ giá ít hơn, vì một giá đặt thấp thua thường xuyên hơn. @fig:bayg-first-price vẽ các hàm đặt giá. Người thắng trả $\frac{n - 1}{n} V_{(1)}$, trong đó $V_{(1)}$ là giá trị cao nhất, và theo công thức đuôi $\mathbb{E}[V_{(1)}] = \int_0^1 (1 - y^n) \, dy = \frac{n}{n + 1}$. Vậy doanh thu kỳ vọng là $\frac{n - 1}{n} \cdot \frac{n}{n + 1} = \frac{n - 1}{n + 1}$, doanh thu của @ex:bayg-second-price-uniform, như phần 3 nói.
:::

::: figure fig:bayg-first-price {fig=c21-bayg-first-price width=0.75}
Giá đặt cân bằng $\beta(v) = (n - 1) v / n$ của đấu giá giá thứ nhất với các giá trị đều, cho $n = 2$, $3$ và $5$ người đấu giá, nằm dưới đường chéo $b = v$ mà trên đó những người đấu giá của đấu giá giá thứ hai đặt giá.
:::

::: example ex:bayg-first-price-nonuniform (Một giá đặt không tuyến tính)
Cho $n = 2$ và $F(y) = (y + y^2)/2$, với mật độ $f(y) = \frac12 + y$, nên các giá trị cao có khả năng xảy ra cao hơn các giá trị thấp. Ở đây $G = F$ và $\int_0^v G(t) \, dt = \frac{v^2}{4} + \frac{v^3}{6}$, nên
$$ \beta(v) = v - \frac{v^2/4 + v^3/6}{(v + v^2)/2} = v - \frac{3v + 2v^2}{6(1 + v)} = \frac{v(3 + 4v)}{6(1 + v)} . $$
Chẳng hạn $\beta(\frac12) = \frac{5}{18}$ và $\beta(1) = \frac{7}{12}$, so với các giá đặt $\frac14$ và $\frac12$ với các giá trị đều: các giá trị cao của đối thủ có nhiều khả năng xảy ra hơn, nên một người đấu giá đặt cao hơn. Về doanh thu, theo @eq:bayg-second-highest với $n = 2$, $\mathbb{P}(V_{(2)} > y) = (1 - F(y))^2$, và công thức đuôi cho
$$ \mathbb{E}[V_{(2)}] = \int_0^1 \Bigl(1 - \frac{y + y^2}{2}\Bigr)^2 dy = \int_0^1 \Bigl(1 - y - \frac34 y^2 + \frac12 y^3 + \frac14 y^4\Bigr) dy = \frac{17}{40} . $$
Vậy cả hai cuộc đấu giá cho người bán $\frac{17}{40}$, nhiều hơn $\frac13$ của các giá trị đều. Chương trình của chương này tính doanh thu của đấu giá giá thứ nhất dưới dạng $\mathbb{E}[\beta(V_{(1)})]$ bằng các đa thức hữu tỉ chính xác, và tìm được cùng giá trị $\frac{17}{40}$.
:::

Định lý cần những người đấu giá có các giá trị cùng một phân phối, và nó tìm một cân bằng đối xứng. Các mô hình trong đó các phân phối khác nhau nằm ngoài chương này. @exr:bayg-first-price-four tính giá đặt cho bốn người đấu giá, @exr:bayg-first-price-reserve thêm một giá sàn, và @exr:bayg-all-pay xét cuộc đấu giá trong đó mọi người đấu giá đều trả giá đặt của mình.

::: check chk:bayg-first-price
1. Trong một cuộc đấu giá giá thứ nhất với ba người đấu giá và các giá trị đều, một người đấu giá có giá trị $0.9$ đặt bao nhiêu?
2. Trong @ex:bayg-first-price-nonuniform, xác suất để một người đấu giá có giá trị $\frac12$ thắng là bao nhiêu?
3. Vì sao $\beta(v) < v$ với mọi $v > 0$ trong @thm:bayg-first-price, mà không cần tính toán gì?
:::
