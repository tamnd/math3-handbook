---
title: "Nhiều lần dùng, nhiều kênh"
source: content/P5-information-theory/07-channel-capacity/07-cpty-composition.md
source_hash: "70de4f2d"
translator: agent
reviewed_by: ""
---

Chỉ dùng một kênh một lần thì hiếm khi đủ. Mục này tính dung lượng của một từ gồm nhiều lần dùng, của hai kênh song song, và của một lựa chọn giữa hai kênh. Cuối mục, ta hỏi điều gì còn lại nếu không cho phép sai số nào.

## Nhiều lần dùng

::: theorem thm:cpty-n-letters (Thông tin của một từ không vượt quá tổng) {lean="none: chưa có trong Mathlib"}
Cho $W_1, \ldots, W_n$ là các kênh, trong đó $W_i$ đi từ $\mathcal{X}_i$ đến $\mathcal{Y}_i$. Cho $X^n$ là một từ ngẫu nhiên với phân phối đồng thời bất kỳ, và giả sử đầu ra $Y^n$ có xác suất $\prod_i W_i(y_i \mid x_i)$ khi biết $X^n = x^n$. Khi đó
$$ I(X^n; Y^n) \le \sum_{i=1}^n I(X_i; Y_i) \le \sum_{i=1}^n C(W_i) . $$ {#eq:cpty-n-letters}
Nếu $X_1, \ldots, X_n$ độc lập, thì bất đẳng thức thứ nhất là một đẳng thức.
:::

::: proof
Lấy tổng của phân phối đồng thời theo mọi chữ cái trừ $x_i$ và $y_i$. Ta được $\mathbb{P}(X_i = x, Y_i = y) = \mathbb{P}(X_i = x) W_i(y \mid x)$. Vậy cặp $(X_i, Y_i)$ thuộc về kênh $W_i$, và $I(X_i; Y_i) \le C(W_i)$. Đây là bất đẳng thức thứ hai.

Cố định một từ $x^n$ có xác suất dương. Khi biết $X^n = x^n$, các chữ cái của $Y^n$ độc lập. Theo @cor:entr-subadditivity, $H(Y^n \mid X^n = x^n) = \sum_i H(W_i(\cdot \mid x_i))$. Trung bình theo $x^n$ là
$$ H(Y^n \mid X^n) = \sum_{i=1}^n H(Y_i \mid X_i) . $$
Cũng theo hệ quả đó, $H(Y^n) \le \sum_i H(Y_i)$. Ta trừ hai hệ thức và dùng @eq:mutu-forms:
$$ I(X^n; Y^n) = H(Y^n) - H(Y^n \mid X^n) \le \sum_{i=1}^n \big( H(Y_i) - H(Y_i \mid X_i) \big) = \sum_{i=1}^n I(X_i; Y_i) . $$
Nếu các đầu vào độc lập, thì phân phối đồng thời của $X^n$ và $Y^n$ là một tích theo $i$. Vậy các đầu ra cũng độc lập, và $H(Y^n) = \sum_i H(Y_i)$.
:::

Vậy máy chữ mang không quá $n \log 13$ bit trong $n$ lần gõ, với mỗi cách chọn các từ. Định lý cần một kênh không nhớ. Trong @ex:cpty-one-noise, mỗi $I(X_i; Y_i)$ đều bằng 0, nhưng cả từ có thể mang $n - 1$ bit. Định lý cũng cần kênh được dùng không có phản hồi, vì chứng minh dùng đến phân phối đồng thời.

Hai kênh *song song* lập thành kênh tích. Các đầu vào của kênh tích là các cặp $(x_1, x_2)$, và kênh tích có xác suất $W_1(y_1 \mid x_1) W_2(y_2 \mid x_2)$ cho đầu ra $(y_1, y_2)$. Tích của $n$ kênh được định nghĩa theo cùng cách, với một thừa số cho mỗi kênh.

::: corollary cor:cpty-product (Các kênh song song) {lean="none: chưa có trong Mathlib"}
Tích của $W_1, \ldots, W_n$ có dung lượng $C(W_1) + \cdots + C(W_n)$. Nói riêng, $C(W^n) = n \, C(W)$.
:::

::: proof
Định lý cho cận trên với mỗi phân phối đầu vào. Lấy các đầu vào độc lập, trong đó $X_i$ có một phân phối tốt nhất đối với $W_i$. Khi đó thông tin là $\sum_i I(X_i; Y_i) = \sum_i C(W_i)$.
:::

## Lựa chọn giữa hai kênh

Bây giờ giả sử mỗi lần bên gửi chỉ dùng một trong hai kênh. Hai kênh không có chữ cái đầu vào chung và không có chữ cái đầu ra chung, nên bên đọc thấy được kênh nào đã được dùng. Đây là *tổng* của hai kênh. Ma trận của tổng có hai ma trận kia trên đường chéo và các số 0 ở những chỗ khác.

::: proposition prop:cpty-sum (Tổng của hai kênh) {lean="none: chưa có trong Mathlib"}
Cho các kênh $W_1$ và $W_2$ có dung lượng lần lượt là $C_1$ và $C_2$. Tổng của hai kênh có dung lượng $C$ với
$$ 2^C = 2^{C_1} + 2^{C_2} . $$ {#eq:cpty-sum}
Một phân phối tốt nhất dùng $W_1$ với xác suất $\mu = 2^{C_1 - C}$, và bên trong mỗi kênh, phân phối đó là một phân phối tốt nhất của kênh ấy.
:::

::: proof
Cho một phân phối dùng $W_1$ với xác suất $\lambda$, với phân phối $p_1$ bên trong $W_1$ và phân phối $p_2$ bên trong $W_2$. Nếu $\lambda$ bằng 0 hoặc 1, thì một trong hai phân phối này là tùy ý. Cho $U$ bằng 1 hoặc 2, tùy theo kênh đang được dùng. Biến $U$ là một hàm của đầu ra $Y$, vì hai bảng chữ cái đầu ra rời nhau. Vậy @thm:entr-chain-rule cho $H(Y) = H(U, Y) = H(U) + H(Y \mid U)$, và số này là $h(\lambda) + \lambda H(p_1 W_1) + (1 - \lambda) H(p_2 W_2)$. Theo @eq:mutu-ipw, thông tin của tổng là
$$ I = h(\lambda) + \lambda I(p_1, W_1) + (1 - \lambda) I(p_2, W_2) \le h(\lambda) + \lambda C_1 + (1 - \lambda) C_2 , $$
với đẳng thức nếu $p_1$ và $p_2$ là các phân phối tốt nhất. Đặt $S = 2^{C_1} + 2^{C_2}$ và $\mu = 2^{C_1}/S$. Khi đó $0 < \mu < 1$, $C_1 = \log S + \log \mu$ và $C_2 = \log S + \log(1 - \mu)$. Vậy vế phải là
$$ \log S + h(\lambda) + \lambda \log \mu + (1 - \lambda) \log (1 - \mu) = \log S - d(\lambda \,\Vert\, \mu) . $$
Theo @thm:mutu-nonnegative, vế phải đạt giá trị lớn nhất $\log S$ khi và chỉ khi $\lambda = \mu$.
:::

Vậy $2^C$ đếm các chữ cái. Một kênh có dung lượng $C$ có giá trị bằng $2^C$ chữ cái không có nhiễu, và một lựa chọn thì cộng các số này.

::: example ex:cpty-silence (Một bit hoặc im lặng)
Lấy kênh nhị phân đối xứng với nhiễu 0.1, và cho phép bên gửi cũng có thể im lặng. Bên đọc luôn nhận ra sự im lặng. Một chữ cái im lặng là một kênh có một đầu vào, nên dung lượng của kênh này là 0, và nó được tính là $2^0 = 1$ chữ cái. Bit được tính là $2^{0.531} = 1.445$ chữ cái. Vậy
$$ C = \log (1.445 + 1) = 1.290 . $$
Bên gửi tốt nhất im lặng với xác suất $\frac1{2.445} = 0.409$. Khả năng im lặng làm dung lượng tăng hơn gấp đôi.
:::

@fig:cpty-parallel cho thấy hai cách này. Nếu hai bit có nhiễu 0.1 đặt song song, thì dung lượng là 1.062. Khi được dùng như một lựa chọn, chúng có dung lượng $\log (2 \cdot 1.445) = 1.531$, vì chính sự lựa chọn là một bit không có nhiễu.

::: figure fig:cpty-parallel {fig=p5-cpty-parallel width=1.0 panels=2}
Hai cách dùng một bit có nhiễu và một kênh thứ hai. Bên trái: song song, cả hai kênh được dùng mỗi lần, và các dung lượng cộng lại. Bên phải: một lựa chọn, mỗi lần một trong hai kênh được dùng, và các số $2^{C}$ cộng lại.
:::

## Không có sai số nào

Ta sẽ thấy rằng dung lượng là giới hạn đối với các sai số nhỏ nhưng khác 0. Ta có thể gửi được gì nếu bên đọc không bao giờ được phép sai?

Hai chữ cái đầu vào khác nhau $x$ và $x'$ *có thể nhầm lẫn* với nhau nếu có một đầu ra $y$ với $W(y \mid x) > 0$ và $W(y \mid x') > 0$. Vẽ một đồ thị có các đỉnh là các chữ cái đầu vào và có một cạnh giữa hai chữ cái có thể nhầm lẫn với nhau. Hai từ khác nhau $x^n$ và $z^n$ có thể nhầm lẫn với nhau nếu chúng có thể cho cùng một từ đầu ra. Theo @eq:cpty-memoryless, điều này có nghĩa là tại mỗi vị trí ta có $x_i = z_i$, hoặc $x_i$ và $z_i$ có thể nhầm lẫn với nhau. Gọi $\alpha_n$ là số lớn nhất các từ độ dài $n$ sao cho không có hai từ nào trong số đó có thể nhầm lẫn với nhau. Với $n = 1$, đây là số độc lập của đồ thị.

::: proposition prop:cpty-zero-limit (Giới hạn tồn tại) {lean="none: chưa có trong Mathlib"}
Với mỗi kênh $W$, các số $\frac1n \log \alpha_n$ hội tụ tới cận trên đúng của chúng, và giới hạn này nằm giữa 0 và $C(W)$.
:::

::: proof
Đặt $a_n = \log \alpha_n$ và $a_0 = 0$. Một từ thì luôn được phép, nên $a_n \ge 0$. Lấy một tập tốt gồm $\alpha_m$ từ độ dài $m$ và một tập tốt gồm $\alpha_n$ từ độ dài $n$, rồi ghép mỗi từ của tập thứ nhất với mỗi từ của tập thứ hai. Hai từ ghép khác nhau thì khác nhau ở một trong hai phần, và ở phần đó chúng không thể nhầm lẫn với nhau. Vậy $a_{m+n} \ge a_m + a_n$.

*Giới hạn.* Gọi $s$ là cận trên đúng của các số $\frac{a_n}n$. Số $s$ không vượt quá $\log |\mathcal{X}|$, vì $\alpha_n \le |\mathcal{X}|^n$. Cho $\varepsilon > 0$, và chọn $m$ với $\frac{a_m}m > s - \varepsilon$. Với $n \ge m$, viết $n = km + r$ với $0 \le r < m$. Khi đó $a_n \ge k a_m + a_r \ge k a_m$, và
$$ s \ge \frac{a_n}n \ge \frac{km}n \cdot \frac{a_m}m \ge \Big( 1 - \frac mn \Big) \frac{a_m}m . $$
Vế phải lớn hơn $s - \varepsilon$ với mọi $n$ đủ lớn. Vậy $\frac{a_n}n \to s$.

*Cận.* Cho $X^n$ có phân phối đều trên một tập tốt gồm $\alpha_n$ từ. Từ đầu ra xác định từ đầu vào. Vậy $I(X^n; Y^n) = H(X^n) = \log \alpha_n$, và theo @thm:cpty-n-letters số này không vượt quá $n C$.
:::

::: definition def:cpty-zero-error (Dung lượng không sai số) {lean="none: chưa có trong Mathlib"}
**Dung lượng không sai số** của kênh $W$ là
$$ C_0(W) = \lim_{n \to \infty} \frac1n \log \alpha_n . $$ {#eq:cpty-zero-error}
:::

Chỉ các vị trí của các số 0 trong ma trận là quan trọng. Với kênh nhị phân đối xứng có $0 < \varepsilon < 1$, mọi từ đều có thể nhầm lẫn với nhau, nên $\alpha_n = 1$ và $C_0 = 0$, dù $\varepsilon$ nhỏ đến đâu. Với máy chữ có 26 phím, 13 phím an toàn cho $C_0 \ge \log 13 = C$, nên $C_0 = C$.

::: example ex:cpty-pentagon (Năm phím)
Cho máy chữ chỉ có 5 phím, $0, 1, 2, 3, 4$. Như trong @eq:cpty-typewriter, thông tin là $H(Y) - 1$, và phân phối đều cho giá trị lớn nhất $C = \log 5 - 1 = \log \frac52 = 1.322$. Đồ thị là một chu trình độ dài 5, và $\alpha_1 = 2$. Vậy một lần gõ mang 1 bit không có sai số.

Các từ độ dài 2 cho kết quả tốt hơn. Lấy năm từ $(i, 2i \bmod 5)$, tức là
$$ (0, 0), \quad (1, 2), \quad (2, 4), \quad (3, 1), \quad (4, 3) . $$
Hai từ trong số đó với các chữ cái đầu tiên $i \ne j$ chỉ có thể nhầm lẫn với nhau nếu cả $i - j$ và $2(i - j)$ đều bằng $1$ hoặc $-1$ modulo 5. Nhưng nếu $i - j = \pm 1$, thì $2(i - j) = \pm 2$. Vậy $\alpha_2 \ge 5$, trong khi các chữ cái riêng lẻ chỉ cho $2^2 = 4$ từ.

Không thể có nhiều hơn năm từ. Trong các từ bắt đầu bằng $i$ hoặc $i + 1$, các chữ cái đầu tiên bằng nhau hoặc có thể nhầm lẫn với nhau. Vậy các chữ cái thứ hai phải khác nhau và không thể nhầm lẫn với nhau, và có nhiều nhất 2 từ như vậy. Lấy tổng theo năm giá trị của $i$. Mỗi từ được đếm hai lần, nên $2 \alpha_2 \le 10$. Do đó $\alpha_2 = 5$ và
$$ C_0 \ge \tfrac12 \log 5 = 1.161 . $$
:::

@fig:cpty-pentagon cho thấy năm từ này. Shannon tìm ra năm từ như vậy vào năm 1956 [@shannon1956]. Năm 1979, László Lovász chứng minh rằng các từ dài hơn không giúp gì thêm: $C_0 = \frac12 \log 5$ [@lovasz1979a]. Cận của ông cho các đồ thị cần những công cụ không có trong tập này.

::: figure fig:cpty-pentagon {fig=p5-cpty-pentagon width=1.0 panels=2}
Bên trái: năm phím, với một cạnh giữa hai phím có thể nhầm lẫn với nhau. Bên phải: 25 từ độ dài 2. Năm từ được đánh dấu đôi một an toàn. Hình vuông tô màu cho thấy bốn đầu ra có thể có của từ (1, 2).
:::

Với 7 phím, đến ngày 27 tháng 12 năm 2026, giá trị của $C_0$ vẫn chưa được biết. Cận của Lovász cho $2^{C_0} \le 3.3177$. Một bản thảo của Pjotr Buys, Sven Polak và Jeroen Zuiddam vào tháng 7 năm 2026 cho $2^{C_0} \ge 3.258805$, với một chứng minh được kiểm tra bằng Lean [@buys2026]. Một bản thảo của Ravi Tandon vào tháng 8 năm 2026 nâng số này lên 3.258832 [@tandon2026]. Các cận dưới được công bố sau đó lớn hơn một chút, tới khoảng 3.25886 vào tháng 12 năm 2026, và không phải tất cả các cận này đều đã được kiểm tra. Vậy tìm phân phối tốt nhất của một kênh là một phép tính ngắn, nhưng dung lượng của kênh khi không có sai số có thể nằm ngoài tầm với ngay cả với một chu trình độ dài 7.

::: check chk:cpty-composition
1. Một bên gửi có hai kênh xóa nhị phân với $\alpha = \frac12$. Tìm dung lượng nếu cả hai kênh được dùng mỗi lần, và nếu mỗi lần một trong hai kênh được chọn.
2. Dung lượng không sai số của kênh xóa nhị phân có $0 < \alpha < 1$ là bao nhiêu?
3. Cho $X_1$ là một bit cân đối và $X_2 = X_1$, và gửi cả hai qua kênh nhị phân đối xứng với nhiễu 0.1. Thông tin $I(X^2; Y^2)$ có bằng $2 \cdot 0.531$ không?
:::
