---
title: "Số đạo hàm này là cần thiết"
source: content/G9-differential-topology/01-sard-theorem/05-msrd-sharp.md
source_hash: "6f77e394"
translator: agent
reviewed_by: ""
---

Định lý đòi hỏi hai đạo hàm cho một hàm trên mặt phẳng. Bây giờ ta dựng một hàm có một đạo hàm liên tục mà các giá trị tới hạn chứa một khoảng.

## Một tập Cantor có độ dài $0$ với các khoảng hở co chậm

Ta dựng một tập $C \subseteq [0, 1]$ giống như tập một phần ba giữa $K$, nhưng với các độ dài khác. Ở bước $n = 0, 1, 2, \dots$ ta có $2^n$ khoảng đóng rời nhau có cùng độ dài
$$ \ell_n = \frac{2^{-n}}{n + 1} . $$
Bước $0$ là khoảng $[0, 1]$. Từ mỗi khoảng của bước $n$, ta bỏ một khoảng mở ở giữa sao cho còn lại hai khoảng độ dài $\ell_{n+1}$. Các khoảng bị bỏ là các khoảng hở của bước $n$. Chúng có độ dài
$$ \ell_n - 2\ell_{n+1} = 2^{-n}\Bigl( \frac{1}{n+1} - \frac{1}{n+2} \Bigr) = \frac{2^{-n}}{(n+1)(n+2)} . $$ {#eq:msrd-gap}
Gọi $C$ là tập các điểm nằm trong các khoảng của mọi bước. Tập này compact. Các khoảng của bước $n$ có tổng độ dài $1/(n + 1)$, và tổng này tiến tới $0$. Vậy $C$ có độ đo không. Mỗi điểm của $C$ được xác định bởi địa chỉ của nó, tức là dãy các lựa chọn trái hoặc phải. Điều này cũng đúng với $K$, trong đó các khoảng của bước $n$ có độ dài $3^{-n}$ và các khoảng hở có độ dài $3^{-n-1}$. Ta đưa mỗi điểm và mỗi khoảng hở của $C$ tới điểm và khoảng hở của $K$ có cùng địa chỉ. Độ dốc trên một khoảng hở của bước $n$ là thương của hai độ dài:
$$ s_n = \frac{3^{-n-1}}{2^{-n}/\bigl((n+1)(n+2)\bigr)} = \Bigl( \frac{2}{3} \Bigr)^n \frac{(n+1)(n+2)}{3} . $$ {#eq:msrd-slope}
Các độ dốc tiến tới $0$. Nhân tử $1/(n + 1)$ trong $\ell_n$ có hai tác dụng: $C$ có độ đo không, và khi $n$ lớn các khoảng hở của $C$ dài hơn nhiều so với các khoảng hở của $K$.

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $10$ | $20$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $s_n$ | $0.667$ | $1.333$ | $1.778$ | $1.975$ | $1.975$ | $1.844$ | $0.763$ | $0.046$ |

Thương $s_{n+1}/s_n = \frac{2(n + 3)}{3(n + 1)}$ lớn hơn $1$ khi $n < 3$, bằng $1$ khi $n = 3$ và nhỏ hơn $1$ khi $n > 3$. Vậy độ dốc lớn nhất là $s_3 = s_4 = 160/81$.

::: lemma lem:msrd-cantor-function (Một hàm đi lên trên một tập Cantor) {lean="none: Mathlib có tập Cantor, nhưng không có hàm nào thuộc loại này"}
Có một hàm tăng $g \colon \mathbb{R} \to [0, 1]$ thuộc lớp $C^1$ với $g(C) = K$ và $g'(x) = 0$ với mỗi $x \in C$.
:::

::: proof
Cho $h$ là hàm bậc thang trơn @eq:pou-step. Hàm này tăng từ $0$ khi $t \leq 0$ đến $1$ khi $t \geq 1$. Vậy $h' \geq 0$, và $h'$ bằng $0$ tại $0$ và tại $1$. Gọi $c$ là giá trị lớn nhất của $h'$. Ta dựng đạo hàm trước. Đặt
$$ G(x) = s_n \, h'\Bigl( \frac{x - a}{b - a} \Bigr) \quad \text{trên mỗi khoảng hở } (a, b) \text{ của bước } n , $$ {#eq:msrd-gap-function}
và $G = 0$ trên $C$ và bên ngoài $[0, 1]$. Khi đó $0 \leq G \leq cs_n$ trên khoảng hở, và tích phân của $G$ trên khoảng hở là $s_n(b - a) = 3^{-n-1}$, đúng bằng độ dài của khoảng hở của $K$ có cùng địa chỉ.

*$G$ liên tục.* Ta chỉ cần xét các điểm của $C$. Cho $x \in C$ và $\varepsilon > 0$. Chỉ có hữu hạn khoảng hở chứa các điểm với $G \geq \varepsilon$, vì $cs_n < \varepsilon$ khi $n$ lớn. Trong mỗi khoảng hở, các điểm này tạo thành một tập compact, vì $G$ tiến tới $0$ ở cả hai đầu. Vậy tập $G \geq \varepsilon$ compact và không chứa $x$. Do đó $0 \leq G < \varepsilon$ ở gần $x$.

Đặt $g(x) = \int_{0}^x G(t) \, dt$. Hàm này tăng và thuộc lớp $C^1$, và $g' = G$ bằng $0$ trên $C$.

*Các giá trị trên $C$.* Cho $x \in C$. Tích phân của $G$ trên tất cả các khoảng của bước $n$ không vượt quá $\max G/(n + 1)$, và số này tiến tới $0$. Vậy $g(x)$ là tổng của các tích phân trên các khoảng hở của $C$ ở bên trái $x$. Gọi $y \in K$ là điểm có cùng địa chỉ với $x$. Tập $K$ cũng có độ dài $0$, nên $y$ là tổng độ dài của các khoảng hở của $K$ ở bên trái $y$. Hai tổng có các số hạng như nhau. Vậy $g(x) = y$, và $g(C) = K$.
:::

@fig:msrd-cantor cho thấy các bước đầu tiên. Giá trị lớn nhất của $h'$ là $c = 2$, đạt được tại $t = \frac12$ (@chk:msrd-sharp). Do đó $g' \leq 2s_3 = 320/81$.

::: figure fig:msrd-cantor {fig=g9-msrd-cantor width=0.95}
Hàm $g$ giữa hai tập Cantor. Các thanh dưới trục ngang là các khoảng trong những bước đầu của $C$, và các thanh cạnh trục đứng là các khoảng của $K$. Trên mỗi khoảng hở của $C$, đồ thị đi lên một lần qua khoảng hở của $K$ có cùng địa chỉ.
:::

## Một hàm trên mặt phẳng

::: theorem thm:msrd-whitney-example (Trên mặt phẳng, một đạo hàm là không đủ) {lean="none: Mathlib không có ví dụ nào thuộc loại này"}
Hàm $f(x, y) = g(x) + g(y)$ trên $\mathbb{R}^2$ thuộc lớp $C^1$. Mỗi điểm của $C \times C$ là điểm tới hạn, và $f(C \times C) = [0, 2]$. Vậy tập các giá trị tới hạn của $f$ không có độ đo không.
:::

::: proof
Các đạo hàm riêng của $f$ là $g'(x)$ và $g'(y)$. Chúng liên tục và triệt tiêu khi $x, y \in C$. Ta có $f(C \times C) = K + K$. Vì vậy chỉ cần chứng tỏ $K + K = [0, 2]$. Cho $c \in [0, 2]$, và viết $c/2$ trong hệ cơ số ba, $c/2 = \sum_{j \geq 1} a_j 3^{-j}$ với các chữ số $a_j \in \{0, 1, 2\}$. Chọn $b_j, b'_j \in \{0, 1\}$ với $a_j = b_j + b'_j$. Khi đó
$$ c = \sum_{j \geq 1} 2b_j 3^{-j} + \sum_{j \geq 1} 2b'_j 3^{-j} . $$
Cả hai tổng chỉ có các chữ số $0$ và $2$, nên chúng nằm trong $K$ (@prop:cpt-cantor-digits).
:::

@fig:msrd-sum cho thấy một chứng minh thứ hai. Tập $K \times K$ nằm trong bốn hình vuông cạnh $\frac13$ ở các góc của hình vuông đơn vị. Trên các hình vuông đó $x + y$ nhận mọi giá trị trong $[0, \frac23]$, $[\frac23, \frac43]$ và $[\frac43, 2]$. Vậy mỗi đường thẳng $x + y = c$ với $0 \leq c \leq 2$ gặp một trong các hình vuông, và ở đó hình vẽ lặp lại. Điểm chung của các hình vuông lồng nhau nằm trên đường thẳng và nằm trong $K \times K$.

::: figure fig:msrd-sum {fig=g9-msrd-sum width=0.95}
Các hình vuông của bước $1$ (a) và của bước $2$ (b) của $K \times K$, và ba đường thẳng $x + y = c$. Bóng của bốn hình vuông theo phương của các đường thẳng phủ toàn bộ khoảng từ $0$ đến $2$. Vậy mỗi đường thẳng gặp một hình vuông của mỗi bước.
:::

Theo @thm:msrd-morse-sard, không hàm nào thuộc lớp $C^2$ trên mặt phẳng có tính chất này.

Số đạo hàm $m - n + 1$ là chặt với mọi $m > n \geq 1$. Đặt $q = m - n + 1 \geq 2$. @exr:msrd-sum-of-m, với $q$ thay cho $m$, dựng một hàm thuộc lớp $C^{q-1}$ trên $\mathbb{R}^q$ có các giá trị tới hạn chứa một khoảng. Tích của hàm này với ánh xạ đồng nhất của $\mathbb{R}^{n-1}$ là một ánh xạ từ $\mathbb{R}^m$ vào $\mathbb{R}^n$ thuộc lớp $C^{m-n}$. Các giá trị tới hạn của nó chứa một tập có điểm trong. Định lý đòi hỏi thêm một đạo hàm.

## Một cung gồm các điểm tới hạn

Một tập các điểm tới hạn như vậy có thể liên thông hay không? Năm 1935 Whitney đưa ra một ví dụ: một hàm thuộc lớp $C^1$ trên mặt phẳng và một cung gồm các điểm tới hạn mà trên đó hàm không phải là hằng (@fig:msrd-whitney-arc) [@whitney1935b]. Theo @exr:msrd-connected một cung như vậy có độ dài vô hạn.

::: figure fig:msrd-whitney-arc {fig=g9-msrd-whitney-arc width=0.95}
Ba bước dẫn tới cung của Whitney. (a) Trong hình vuông có bốn hình vuông với cạnh bằng một phần ba, và các đường ngắn nối chúng với nhau. (b), (c) Ở các bước sau, mỗi hình vuông nhỏ được thay bằng một bản sao thu nhỏ của hình (a). Giới hạn của các đường đi là một cung.
:::

Hàm có giá trị $0$ ở điểm đầu của cung và $1$ ở điểm cuối. Nó tăng thêm $\frac14$ trên mỗi hình vuông trong bốn hình vuông và không đổi giữa các hình vuông đó. Cho $x$ và $y$ là hai điểm của cung nằm trong các hình vuông của mọi bước, và gọi $n$ là bước cuối cùng mà hai điểm còn nằm trong cùng một hình vuông. Khi đó giá trị tại hai điểm chênh nhau không quá $4^{-n}$, và khoảng cách giữa chúng ít nhất là một hằng số nhân với $3^{-n}$. Vậy hiệu của hai giá trị không vượt quá một hằng số nhân với $|x - y|^{\log 4/\log 3}$, và số mũ này lớn hơn $1$. Một ước lượng tương tự đúng cho các điểm trên các đường nối. Khi đó một định lý mở rộng của Whitney cho một hàm thuộc lớp $C^1$ trên mặt phẳng với $df = 0$ trên cung.

## Giữa một đạo hàm và đạo hàm tiếp theo

Cho $m > n$. Bates chứng minh rằng định lý vẫn đúng cho các ánh xạ thuộc lớp $C^{m-n}$ có các đạo hàm cấp $m - n$ là Lipschitz địa phương [@bates1993]. Norton chỉ ra rằng một tập các điểm tới hạn phải có số chiều Hausdorff lớn nếu ảnh của nó không có độ đo không [@norton1986]. @exr:msrd-hoelder chứng minh một trường hợp của kết quả này.

::: check chk:msrd-sharp
1. Các khoảng và các khoảng hở của bước $2$ có độ dài bao nhiêu đối với $C$ và đối với $K$?
2. Hãy tìm hai điểm của $K$ có tổng bằng $1$, và hai điểm có tổng bằng $\frac54$.
3. Vì sao cách dựng này không dùng được với $\ell_n = 3^{-n}$?
4. Tập các điểm tới hạn của $f(x, y) = g(x) + g(y)$ có bằng $C \times C$ hay không?
5. Viết hàm bậc thang dưới dạng $h = 1/(1 + e^w)$ với $w = \frac1t - \frac{1}{1 - t}$. Hãy chứng tỏ $h' \leq 2$, và đẳng thức xảy ra tại $t = \frac12$.
:::
