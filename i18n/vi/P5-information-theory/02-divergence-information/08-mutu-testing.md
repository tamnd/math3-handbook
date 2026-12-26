---
title: "Kiểm định giữa hai phân phối"
source: content/P5-information-theory/02-divergence-information/08-mutu-testing.md
source_hash: "c00ad2b5"
translator: agent
reviewed_by: ""
---

Một nhà máy có hai cỗ máy. Một máy làm ra các sản phẩm theo phân phối $p$, máy kia theo phân phối $q$. Ta nhận $n$ sản phẩm từ một trong hai máy và phải nói máy nào đã làm ra chúng. Có thể mắc hai loại sai lầm, và thường thì một loại tệ hơn nhiều so với loại kia. Xác suất của loại sai lầm tệ hơn có thể nhỏ đến đâu nếu ta chấp nhận một xác suất cố định cho loại kia?

Một kiểm định là một tập $A \subseteq \mathcal{X}^n$. Với một từ trong $A$ ta nói “$p$”, và với mọi từ khác ta nói “$q$”. Sai số dưới $p$ là $p^n(A^c)$, và sai số dưới $q$ là $q^n(A)$. Với $0 < \varepsilon < 1$, gọi
$$ \beta_n(\varepsilon) = \min \{ q^n(A) : A \subseteq \mathcal{X}^n, \ p^n(A) \ge 1 - \varepsilon \} $$ {#eq:mutu-beta}
là sai số nhỏ nhất dưới $q$ khi sai số dưới $p$ không vượt quá $\varepsilon$.

Những từ nào nên thuộc $A$? Đó là những từ dễ xảy ra dưới $p$ hơn nhiều so với dưới $q$. Vậy con số quan trọng của một từ là
$$ \ell(x^n) = \log \frac{p^n(x^n)}{q^n(x^n)} = \sum_{i=1}^n \log \frac{p(x_i)}{q(x_i)} . $$ {#eq:mutu-log-ratio}
Dưới $p$, số này là một tổng của $n$ số hạng độc lập có trung bình $D(p \,\Vert\, q)$. Vậy dưới $p$ ta chờ đợi $\ell(x^n)$ ở gần $n D(p \,\Vert\, q)$, và xác suất của một từ như vậy dưới $q$ nhỏ hơn khoảng $2^{n D(p \,\Vert\, q)}$ lần. Đó là toàn bộ chứng minh, chỉ còn thiếu các cận cho chữ “gần”.

::: theorem thm:mutu-stein (Bổ đề Stein) {lean="none: chưa có trong Mathlib"}
Cho $p$ và $q$ là các phân phối trên $\mathcal{X}$ với $D = D(p \,\Vert\, q) < \infty$. Gọi $\sigma^2$ là phương sai của $\log \frac{p(X)}{q(X)}$ khi $X$ có phân phối $p$. Với mọi $n \ge 1$ và $0 < \varepsilon < 1$,
$$ nD - \sigma \sqrt{\frac n\varepsilon} \ \le \ \log \frac1{\beta_n(\varepsilon)} \ \le \ nD + \sigma \sqrt{\frac{2n}{1 - \varepsilon}} + \log \frac2{1 - \varepsilon} . $$ {#eq:mutu-stein}
Vậy $-\frac1n \log \beta_n(\varepsilon) \to D(p \,\Vert\, q)$ với mỗi $\varepsilon$ cố định. Đây là **bổ đề Stein cho kiểm định**.
:::

::: proof
Cho $X_1, \ldots, X_n$ độc lập và có cùng phân phối $p$, và đặt $L = \ell(X^n)$. Vì $D < \infty$, nên các số hạng của $L$ hữu hạn với xác suất $1$. Trung bình của $L$ là $nD$. Theo @thm:variance-of-sum, phương sai của $L$ là $n \sigma^2$. Vậy @thm:chebyshev-inequality cho $\mathbb{P}(\lvert L - nD \rvert \ge s) \le n \sigma^2/s^2$ với $s > 0$. Nếu $\sigma = 0$, thì $L = nD$ với xác suất $1$. Trong trường hợp này, hai phần dưới đây đúng với $s = 0$ và $t = 0$.

*Một kiểm định tốt.* Đặt $s = \sigma \sqrt{n/\varepsilon}$, và gọi $A$ là tập các từ có $p^n(x^n) > 0$ và $\ell(x^n) \ge nD - s$. Khi đó $p^n(A^c) \le n \sigma^2/s^2 = \varepsilon$. Với $x^n \in A$ ta có $q^n(x^n) \le 2^{-(nD - s)} p^n(x^n)$. Lấy tổng trên $A$ ta được $q^n(A) \le 2^{-(nD - s)}$. Đây là nửa bên trái của @eq:mutu-stein.

*Không kiểm định nào tốt hơn nhiều.* Cho $A$ là một tập bất kỳ với $p^n(A) \ge 1 - \varepsilon$. Đặt $t = \sigma \sqrt{2n/(1 - \varepsilon)}$, và gọi $B$ là tập các từ có $p^n(x^n) > 0$ và $\ell(x^n) \le nD + t$. Khi đó $p^n(B^c) \le n \sigma^2/t^2 = \frac{1 - \varepsilon}2$, nên
$$ p^n(A \cap B) \ge (1 - \varepsilon) - \frac{1 - \varepsilon}2 = \frac{1 - \varepsilon}2 . $$
Với các từ trong $B$ ta có $q^n(x^n) \ge 2^{-(nD + t)} p^n(x^n)$. Do đó $q^n(A) \ge q^n(A \cap B) \ge 2^{-(nD + t)} \frac{1 - \varepsilon}2$. Bất đẳng thức này cũng đúng với tập $A$ tốt nhất, và đó là nửa bên phải.

Chia cho $n$. Cả hai cận tiến tới $D$.
:::

Với $p = q$ ta có $D = \sigma = 0$. Khi đó định lý nói rằng $\beta_n(\varepsilon)$ không trở nên nhỏ, và thật ra số này ít nhất là $1 - \varepsilon$. Định lý dành cho một $\varepsilon$ cố định. Nếu $\varepsilon$ giảm theo $n$, thì cận bên trái có thể không còn cho thông tin gì, và số mũ có thể nhỏ hơn $D$.

::: remark rem:mutu-infinite (Độ phân kỳ vô hạn)
Cho $D(p \,\Vert\, q) = \infty$. Khi đó có một chữ cái $x$ với $p(x) > 0 = q(x)$. Gọi $A$ là tập các từ chứa chữ cái này. Biến cố này không bao giờ xảy ra dưới $q$, nên sai số dưới $q$ bằng $0$. Sai số dưới $p$ là $(1 - p(x))^n$, và không vượt quá $\varepsilon$ với mọi $n$ đủ lớn. Vậy $\beta_n(\varepsilon) = 0$ kể từ một $n$ nào đó trở đi.
:::

@fig:mutu-stein cho thấy vì sao kiểm định có hiệu quả. Hai phân phối của $\frac1n \ell(X^n)$, dưới $p$ và dưới $q$, có các trung bình lần lượt là $D(p \,\Vert\, q)$ và $-D(q \,\Vert\, p)$. Khi có nhiều mẫu hơn, các phân phối này trở nên hẹp và tách rời nhau.

::: figure fig:mutu-stein {fig=p5-mutu-stein width=1.0 panels=2}
Các phân phối của $\frac1n \ell(X^n)$, trung bình của lôgarit của thương, với các đồng xu $0.5$ (phân phối $p$) và $0.6$ (phân phối $q$). Bên trái: $n = 20$. Phần lớn của hai phân phối chồng lên nhau. Bên phải: $n = 200$. Phần lớn của hai phân phối đã tách rời nhau. Trục hoành ở hình bên phải có tỉ lệ phóng to gấp ba lần. Các đường thẳng đứng là các trung bình $D(p \,\Vert\, q) = 0.0294$ và $-D(q \,\Vert\, p) = -0.0290$.
:::

## Hai đồng xu và một nghìn lần tung

Cho $p$ là đồng xu cân đối và $q$ là đồng xu với xác suất $0.6$. Khi đó $D(p \,\Vert\, q) = 0.02945$ và $\sigma = \frac12 \log \frac{0.6}{0.4} = 0.2925$. Với $n = 1000$, số hạng chính là $nD = 29.4$, nên ước đoán đầu tiên cho sai số dưới $q$ là khoảng $2^{-29}$.

Giá trị chính xác là một tổng hữu hạn. Mọi từ có cùng xác suất $2^{-n}$ dưới $p$. Vậy tập $A$ tốt nhất lấy $\lceil (1 - \varepsilon) 2^n \rceil$ từ có xác suất nhỏ nhất dưới $q$, và đó là các từ có ít mặt ngửa nhất. Chương trình cộng các số hạng nhị thức dưới dạng phân số chính xác. Bảng sau cho $\log \frac1{\beta_n(\varepsilon)}$ và hai cận của @thm:mutu-stein.

| $n$ | $nD$ | chính xác, $\varepsilon = 0.1$ | các cận, $\varepsilon = 0.1$ | chính xác, $\varepsilon = 0.5$ | các cận, $\varepsilon = 0.5$ |
| --- | --- | --- | --- | --- | --- |
| $100$ | $2.9$ | $2.11$ | từ $-6.3$ đến $8.5$ | $5.51$ | từ $-1.2$ đến $10.8$ |
| $1000$ | $29.4$ | $22.50$ | từ $0.2$ đến $44.4$ | $33.47$ | từ $16.4$ đến $49.9$ |
| $5000$ | $147.2$ | $126.95$ | từ $81.8$ đến $179.2$ | $152.39$ | từ $118.0$ đến $190.6$ |

Vậy với $1000$ lần tung và $\varepsilon = 0.1$, sai số dưới $q$ là $2^{-22.5}$, tức là $1.7 \cdot 10^{-7}$. Với $\varepsilon = 0.5$, sai số này là $2^{-33.5}$. Với $\varepsilon = 0.1$, giá trị chính xác thấp hơn $nD$ lần lượt $0.8$, $6.9$ và $20.3$ trong ba hàng, tức là phần chênh lệch tăng cỡ $\sqrt n$. Với $\varepsilon = 0.5$, giá trị chính xác chỉ cao hơn $nD$ lần lượt $2.6$, $4.0$ và $5.2$. Vậy với $\varepsilon = 0.1$, số mũ cho một lần tung hội tụ chậm: các giá trị là $0.0211$, $0.0225$ và $0.0254$, còn giới hạn là $0.0294$. Giá trị của $\varepsilon$ làm thay đổi độ lớn của phần chênh lệch, nhưng không làm thay đổi giới hạn.

## Xử lý dữ liệu cho một cận nhanh

Có một con đường thứ hai dẫn đến nửa bên phải của @eq:mutu-stein. Đặt $a = p^n(A) \ge 1 - \varepsilon$ và $b = q^n(A)$. Theo @thm:mutu-divergence-processing và @prop:mutu-divergence-chain, $nD \ge d(a \,\Vert\, b)$. Vì $d(a \,\Vert\, b) \ge a \log \frac1b - h(a) \ge a \log \frac1b - 1$, nên ta được
$$ \log \frac1{\beta_n(\varepsilon)} \le \frac{nD + 1}{1 - \varepsilon} . $$ {#eq:mutu-weak-converse}
Cách này chỉ cần hai dòng, và với $n = 1000$ và $\varepsilon = 0.1$, cận này là $33.8$, tốt hơn $44.4$. Nhưng với $n$ lớn, cận này cho số mũ $D/(1 - \varepsilon)$ chứ không phải $D$. Với $\varepsilon = 0.5$, số mũ này gấp đôi giá trị đúng. Một cận thuộc loại này được gọi là một phần đảo yếu, còn cận trong @eq:mutu-stein là phần đảo mạnh. Chương 8 gặp lại sự khác biệt này với các kênh.

Nếu cả hai sai số tệ như nhau thì sao? Khi đó số mũ tốt nhất cho sai số lớn hơn trong hai sai số là một con số khác, đối xử với $p$ và $q$ như nhau. @exr:mutu-chernoff tìm con số này.

::: check chk:mutu-testing
1. Trong một xét nghiệm y tế, $p$ là phân phối của một phép đo với người khỏe mạnh và $q$ là phân phối với người bệnh. Ta chấp nhận $5$ phần trăm báo động giả và muốn bỏ sót càng ít người bệnh càng tốt. Độ phân kỳ nào cho số mũ?
2. Hai phân phối có $D(p \,\Vert\, q) = 0.5$. Cần khoảng bao nhiêu mẫu để $\beta_n(0.1) \approx 10^{-6}$?
3. Cho $p = (\frac12, \frac12, 0)$ và $q = (\frac14, \frac14, \frac12)$. Tìm $\beta_n(\varepsilon)$ với $\varepsilon = 0.01$, chính xác nếu không kể việc làm tròn, và so sánh với @eq:mutu-stein.
:::
