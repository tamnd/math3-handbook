---
title: "Định lý"
source: content/P5-information-theory/04-equipartition/02-aepr-theorem.md
source_hash: "34339717"
translator: agent
reviewed_by: ""
---

Cho $X_1, X_2, \ldots$ là các chữ cái độc lập có cùng phân phối $p$ trên $\mathcal{X}$. Xác suất của một từ là một tích, nên lôgarit của xác suất này là một tổng:
$$ \log \frac1{p(x^n)} = \sum_{i=1}^n \log \frac1{p(x_i)} . $$ {#eq:aepr-sum}
Bây giờ hãy thay từ ngẫu nhiên vào công thức xác suất của chính nó. Số $p(X^n)$ là một biến ngẫu nhiên: trước hết ta rút ra một từ, rồi ta hỏi từ này có xác suất bằng bao nhiêu. Theo @eq:aepr-sum, lôgarit của số này là một tổng của các biến độc lập có cùng phân phối, và trung bình của mỗi biến là
$$ \mathbb{E} \log \frac1{p(X_1)} = \sum_x p(x) \log \frac1{p(x)} = H(p) . $$ {#eq:aepr-mean}
Vậy luật số lớn cho ta ngay rằng $\frac1n \log \frac1{p(X^n)}$ ở gần $H(p)$.

Lấy một phân phối trên bốn chữ cái $a, b, c, d$ với các xác suất $\frac12, \frac14, \frac18, \frac18$. Các lôgarit $\log \frac1{p(x)}$ là $1, 2, 3, 3$, và $H(p) = 1.75$. Từ $abacadab$ có lôgarit $1 + 2 + 1 + 3 + 1 + 3 + 1 + 2 = 14$, nên xác suất của từ này là $2^{-14}$, và $\frac{14}8 = 1.75$ đúng bằng entropy. Từ $aaaaaaaa$ có trung bình $1$, còn $dddddddd$ có trung bình $3$. Các từ dài xuất hiện có trung bình gần $1.75$.

Gần đến mức nào? Phương sai của một số hạng quyết định điều này.

::: definition def:aepr-varentropy (Phương sai thông tin) {lean="none: chưa có trong Mathlib"}
Cho $X$ có phân phối $p$ trên $\mathcal{X}$. **Phương sai thông tin** (varentropy) của $p$ là phương sai của $\log \frac1{p(X)}$,
$$ V(p) = \sum_{x : p(x) > 0} p(x) \Bigl( \log \frac1{p(x)} - H(p) \Bigr)^2 . $$ {#eq:aepr-varentropy}
:::

Với bốn chữ cái ở trên, $V = \frac12 \cdot 0.75^2 + \frac14 \cdot 0.25^2 + \frac14 \cdot 1.25^2 = 0.6875$. Với một đồng xu có xác suất $a$, trong đó $0 < a < 1$, biến này nhận hai giá trị $\log \frac1a$ và $\log \frac1{1 - a}$, nên
$$ V = a(1 - a) \Bigl( \log \frac{1 - a}a \Bigr)^2 . $$ {#eq:aepr-coin-varentropy}
Với $a = 0.1$, số này là $0.09 \cdot (\log 9)^2 = 0.9044$. Với đồng xu cân đối, phương sai thông tin bằng $0$.

Một chữ cái có $p(x) = 0$ sẽ cho lôgarit $\infty$. Tập $\mathcal{X}$ được phép có các chữ cái như vậy, nhưng chúng không xuất hiện, và chứng minh nói rõ vì sao chúng không gây hại.

::: theorem thm:aepr-iid (Tính chất phân hoạch đều tiệm cận) {lean="none: chưa có trong Mathlib"}
Cho $X_1, X_2, \ldots$ độc lập và có cùng phân phối $p$ trên tập hữu hạn $\mathcal{X}$. Với xác suất một, $p(X^n) > 0$ với mọi $n$. Với mọi $n \ge 1$ và $\varepsilon > 0$,
$$ \mathbb{P}\Bigl( \Bigl\lvert \frac1n \log \frac1{p(X^n)} - H(p) \Bigr\rvert \ge \varepsilon \Bigr) \le \frac{V(p)}{n \varepsilon^2} . $$ {#eq:aepr-chebyshev}
Vậy $\frac1n \log \frac1{p(X^n)} \to H(p)$ theo xác suất. Sự hội tụ này cũng đúng với xác suất một. Đây là **tính chất phân hoạch đều tiệm cận**.
:::

::: proof
Biến cố $p(X_i) = 0$ có xác suất $\sum_{x : p(x) = 0} p(x) = 0$. Hợp của một họ đếm được các biến cố có xác suất $0$ có xác suất $0$. Vậy với xác suất một, mọi $p(X_i)$ đều dương, và khi đó $p(X^n) > 0$ với mọi $n$.

Đặt $L_i = \log \frac1{p(X_i)}$ nếu $p(X_i) > 0$, và $L_i = 0$ trong trường hợp ngược lại. Các biến $L_1, L_2, \ldots$ độc lập và có cùng phân phối. Chúng bị chặn: với $m = \min \{ p(x) : p(x) > 0 \}$ ta có $0 \le L_i \le \log \frac1m$, vì chỉ có hữu hạn chữ cái. Trung bình là $H(p)$ và phương sai là $V(p)$.

Với xác suất một, $\frac1n \log \frac1{p(X^n)}$ là trung bình của $L_1, \ldots, L_n$, với mọi $n$. Luật yếu số lớn (@thm:weak-law) cho @eq:aepr-chebyshev, và vế phải của bất đẳng thức này tiến tới $0$. Các biến bị chặn, nên $\mathbb{E}(L_i - H(p))^4$ là cùng một số hữu hạn với mọi $i$. Do đó @thm:strong-law-fourth-moment cho sự hội tụ với xác suất một.
:::

Với đồng xu có $a = 0.1$, $n = 1000$ và $\varepsilon = 0.05$, cận này là $\frac{0.9044}{1000 \cdot 0.0025} = 0.362$. Xác suất đúng nhỏ hơn nhiều. Trung bình $\frac1n \log \frac1{p(x^n)}$ của một từ có $k$ chữ số $1$ là $0.152 + 3.170 \, \frac kn$. Số này cách $0.469$ không quá $0.05$ khi và chỉ khi $85 \le k \le 115$. Vậy xác suất đúng là $1 - 0.898 = 0.102$. Bất đẳng thức Chebyshev khá thô, nhưng nó đúng với mỗi phân phối và mỗi $n$, và cận của nó tiến tới $0$. @exr:aepr-hoeffding cho một cận giảm theo hàm mũ.

@fig:aepr-paths cho thấy dạng mạnh của định lý. Mỗi đường đi theo một dãy các lần tung, và các đường chụm lại ở độ cao $0.469$.

::: figure fig:aepr-paths {fig=p5-aepr-paths width=1.0}
Hai mươi dãy ngẫu nhiên từ đồng xu với xác suất $0.1$. Mỗi đường cho thấy $\frac1n \log \frac1{p(X^n)}$ với $n$ từ $10$ đến $2000$. Đường nét đứt là entropy $h(0.1) = 0.469$. Tại $n = 2000$, mọi giá trị nằm giữa $0.432$ và $0.508$.
:::

## “Đều” ở đây nghĩa là gì

Cụm từ “phân hoạch đều” nói rằng xác suất được chia đều. Điều này chỉ đúng với các số mũ.

::: pitfall pit:aepr-equal (Các số mũ gần bằng nhau không có nghĩa là các xác suất gần bằng nhau)
Lấy hai từ của dải, một từ có $85$ và một từ có $115$ chữ số $1$. Xác suất của chúng là $2^{-421.4}$ và $2^{-516.5}$. Xác suất thứ nhất lớn gấp $9^{30} = 2^{95}$ lần xác suất thứ hai. Cái gần bằng nhau là số mũ tính trên mỗi chữ cái, $0.421$ và $0.517$. Theo @eq:aepr-chebyshev, số mũ $\log \frac1{p(X^n)}$ thường lệch so với $nH(p)$ không quá một bội của $\sqrt n$, nhưng một thừa số $2^{c \sqrt n}$ lớn lên vô hạn. Thừa số này chỉ nhỏ khi so với $2^{nH}$.
:::

Định lý cũng không phải là một khẳng định về trung bình của $p(X^n)$. Với đồng xu, trung bình này là $(0.1^2 + 0.9^2)^n = 0.82^n = 2^{-0.286 n}$, lớn hơn $2^{-0.469 n}$ rất nhiều. Một ít từ có xác suất cao, hầu như không bao giờ xuất hiện, quyết định trung bình của xác suất. Trung bình của lôgarit không gặp vấn đề này.

Còn một cách đọc nữa cũng có ích. Theo @thm:aepr-iid, mỗi nguồn có số mũ riêng của mình, và một phân phối sai có một số mũ khác. Nếu các chữ cái có phân phối $p$ và ta tính xác suất bằng một phân phối $q$, thì $\frac1n \log \frac1{q(X^n)}$ tiến tới $\sum_x p(x) \log \frac1{q(x)} = H(p) + D(p \,\Vert\, q)$. Đây là @eq:mutu-cross, và chứng minh vẫn như vậy nếu $q(x) > 0$ với mọi chữ cái có $p(x) > 0$. Vậy một từ dài, qua chính số mũ của nó, cho thấy phân phối nào hợp với nó hơn.

::: check chk:aepr-theorem
1. Cho $p = (\frac12, \frac14, \frac18, \frac18)$. Với những $n$ nào thì @eq:aepr-chebyshev cho thấy $\frac1n \log \frac1{p(X^n)}$ cách $1.75$ không quá $0.1$ với xác suất ít nhất $0.99$?
2. Định lý nói gì nếu $\mathcal{X}$ có một chữ cái? Định lý nói gì về phân phối đều trên $6$ chữ cái?
3. Một nguồn có phân phối $p = (0.1, 0.9)$, và ta dùng phân phối $q = (0.5, 0.5)$. Giới hạn của $\frac1n \log \frac1{q(X^n)}$ là gì? Kiểm tra rằng giới hạn đó bằng $H(p) + D(p \,\Vert\, q)$.
:::
