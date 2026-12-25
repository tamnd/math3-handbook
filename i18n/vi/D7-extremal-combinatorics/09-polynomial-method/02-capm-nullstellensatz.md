---
title: "Một đa thức không triệt tiêu"
source: content/D7-extremal-combinatorics/09-polynomial-method/02-capm-nullstellensatz.md
source_hash: "3ae076b8"
translator: agent
reviewed_by: ""
---

## Nghiệm trên một lưới

Một đa thức một biến bậc $t$, khác đa thức không, có không quá $t$ nghiệm trong một trường. Vậy trên mỗi tập gồm $t + 1$ phần tử, đa thức này có một giá trị khác 0. Ta nói được gì khi có nhiều biến hơn? Đa thức $xy$ bằng 0 trên hai đường thẳng, nên việc đếm các nghiệm không giúp được gì. Ta cho các biến chạy trong một lưới.

Với các tập hữu hạn $S_1, \dots, S_m \subseteq F$, *lưới* $S_1 \times \dots \times S_m$ là tập mọi điểm $(s_1, \dots, s_m)$ với $s_i \in S_i$. [Bậc toàn phần]{.idx} của một đơn thức $x_1^{t_1} \cdots x_m^{t_m}$ là $t_1 + \dots + t_m$, và bậc toàn phần $\deg f$ của một đa thức $f \ne 0$ là bậc toàn phần lớn nhất của các đơn thức của nó. Bổ đề Schwartz-Zippel (@thm:gmx-schwartz-zippel) nói rằng $f$ hiếm khi bằng 0 trên một lưới $S^m$ với $\lvert S \rvert > \deg f$. Định lý tiếp theo đòi hỏi ít hơn: các tập $S_i$ có thể nhỏ hơn nhiều, nếu ta biết một hệ số của $f$. Trường hợp đơn giản nhất cho thấy cách đọc một hệ số từ các giá trị.

::: example ex:capm-two-by-two (Hệ số của $xy$ trên một lưới 2 nhân 2)
Cho $f(x, y) = a + bx + cy + dxy + ex^2 + gy^2$ là một đa thức có bậc toàn phần không vượt quá 2. Khi đó
$$ f(1, 1) - f(1, 0) - f(0, 1) + f(0, 0) = d . $$
Các số hạng $a$, $bx$, $cy$, $ex^2$ và $gy^2$ triệt tiêu, vì mỗi số hạng này không phụ thuộc vào một trong hai biến. Vậy nếu $d \ne 0$, thì $f$ không thể bằng 0 tại cả bốn điểm của $\{0, 1\}^2$. Đa thức có thể chứa $x^2$ và $y^2$, và ta không cần thông tin gì về các số hạng đó.
:::

::: theorem thm:capm-nullstellensatz (Nullstellensatz tổ hợp)
Cho $F$ là một trường, $m \ge 1$, và $f \in F[x_1, \dots, x_m]$. Cho $t_1, \dots, t_m \ge 0$ là các số nguyên sao cho $\deg f = t_1 + \dots + t_m$ và hệ số của $x_1^{t_1} \cdots x_m^{t_m}$ trong $f$ khác 0. Cho $S_1, \dots, S_m$ là các tập con hữu hạn của $F$ sao cho $\lvert S_i \rvert > t_i$ với mọi $i$. Khi đó có một điểm $s \in S_1 \times \dots \times S_m$ với $f(s) \ne 0$.
:::

Đây là **Nullstellensatz tổ hợp** (Combinatorial Nullstellensatz) của N. Alon [@alon1999]. Chứng minh viết hệ số này thành một tổng các giá trị của $f$ trên lưới với các trọng số cố định, như trong ví dụ.

::: proof
Ta có thể bỏ bớt phần tử của các tập $S_i$, nên giả sử $\lvert S_i \rvert = t_i + 1$.

*Một biến.* Cho $S \subseteq F$ có $t + 1$ phần tử. Với $a \in S$, đặt
$$ w_S(a) = \prod_{b \in S, \, b \ne a} \frac{1}{a - b} . $$
Ta khẳng định rằng $\sum_{a \in S} w_S(a) \, a^k$ bằng 0 với $0 \le k < t$ và bằng 1 với $k = t$. Đa thức
$$ g(x) = \sum_{a \in S} a^k \prod_{b \in S, \, b \ne a} \frac{x - b}{a - b} $$
có bậc không vượt quá $t$ và có giá trị $a^k$ tại mỗi $a \in S$. Vậy $g(x) - x^k$ có bậc không vượt quá $t$ và có $t + 1$ nghiệm, nên nó là đa thức không. Hệ số của $x^t$ trong $g(x)$ là $\sum_a w_S(a) a^k$. Trong $x^k$, hệ số này bằng 0 với $k < t$ và bằng 1 với $k = t$.

*Nhiều biến.* Ta chứng minh rằng
$$ \sum_{s \in S_1 \times \dots \times S_m} w_{S_1}(s_1) \cdots w_{S_m}(s_m) \, f(s) = \text{hệ số của } x_1^{t_1} \cdots x_m^{t_m} \text{ trong } f . $$ {#eq:capm-coefficient}
Cả hai vế đều tuyến tính theo $f$, nên ta có thể lấy một đơn thức $f = x_1^{k_1} \cdots x_m^{k_m}$ với $k_1 + \dots + k_m \le t_1 + \dots + t_m$. Vế trái là tích của $m$ tổng $\sum_{a \in S_i} w_{S_i}(a) a^{k_i}$. Nếu $k_i = t_i$ với mọi $i$, thì mỗi thừa số bằng 1. Nếu không, thì $k_i < t_i$ với một $i$ nào đó, vì nếu $k_i \ge t_i$ với mọi $i$ thì cận của tổng cho $k_i = t_i$ với mọi $i$. Khi đó thừa số ứng với $i$ này bằng 0. Vậy @eq:capm-coefficient đúng.

Vế phải khác 0. Vậy có một giá trị $f(s)$ trên lưới khác 0.
:::

@fig:capm-nullstellensatz cho thấy một trường hợp mà chỉ còn lại một điểm. Đa thức $f = (x^2 + y^2 - 1)(x^2 + y^2 - 2)$ trên $\mathbb{R}$ có bậc toàn phần 4, và $x^2 y^2$ có hệ số 2. Vậy đa thức này không thể bằng 0 trên toàn bộ $\{-1, 0, 1\}^2$, và quả thật $f(0, 0) = 2$. Trọng số của gốc tọa độ trong @eq:capm-coefficient là $w_S(0)^2 = \big( \frac{1}{(0 + 1)(0 - 1)} \big)^2 = 1$.

::: figure fig:capm-nullstellensatz {fig=d7-capm-nullstellensatz width=1}
Lưới $\{-1, 0, 1\}^2$ và tập nghiệm của $f = (x^2 + y^2 - 1)(x^2 + y^2 - 2)$, gồm hai đường tròn có bán kính $1$ và $\sqrt 2$. Chúng đi qua tám điểm của lưới. Điểm rỗng là điểm duy nhất có $f \ne 0$.
:::

::: pitfall pit:capm-top-degree (Đơn thức phải có bậc cao nhất)
Lấy $f = x^2 - x$ trên một trường bất kỳ, và $S = \{0, 1\}$. Đơn thức $x$ có hệ số $-1 \ne 0$, và $\lvert S \rvert > 1$. Nhưng $f$ bằng 0 trên $S$. Định lý không áp dụng được, vì bậc toàn phần của $f$ là 2 chứ không phải 1. Trong chứng minh, ta không kiểm soát được các đơn thức bậc cao hơn: ở đây $k = 2 > t = 1$. Hãy luôn kiểm tra hai điều: tổng các số $t_i$ là bậc toàn phần của $f$, và mỗi tập $S_i$ có nhiều hơn $t_i$ phần tử.
:::

Để dùng định lý, ta tìm một đa thức $f$ bằng 0 trên toàn bộ lưới nếu khẳng định của ta sai. Sau đó ta tính một hệ số.

## Phủ hình lập phương

Cần bao nhiêu mặt phẳng để phủ tám đỉnh của một hình lập phương trong $\mathbb{R}^3$? Hai mặt phẳng là đủ, đó là $x_1 = 0$ và $x_1 = 1$. Bây giờ ta muốn các mặt phẳng phủ bảy đỉnh và không đi qua đỉnh cuối cùng. @fig:capm-cube cho thấy hai cách làm với ba mặt phẳng.

::: figure fig:capm-cube {fig=d7-capm-cube width=1}
Ba mặt phẳng phủ mọi đỉnh của hình lập phương trừ gốc tọa độ. (a) Các mặt phẳng $x_1 = 1$, $x_2 = 1$ và $x_3 = 1$. (b) Các mặt phẳng $x_1 + x_2 + x_3 = k$ với $k = 1, 2, 3$. Hình chỉ vẽ một mảnh nhỏ của mặt phẳng ứng với $k = 3$.
:::

::: theorem thm:capm-cube-cover (Alon-Füredi)
Cho $n \ge 1$. Cho $H_1, \dots, H_m$ là các siêu phẳng trong $\mathbb{R}^n$ mà hợp của chúng chứa mọi đỉnh của hình lập phương $\{0, 1\}^n$ trừ đúng một đỉnh. Khi đó $m \ge n$. Với mỗi $n$, có $n$ siêu phẳng như vậy.
:::

::: proof
*Đủ.* Các siêu phẳng $x_i = 1$ với $i = 1, \dots, n$ phủ mọi đỉnh trừ $(0, \dots, 0)$. Với $n = 1$, đây là điểm 1 trên đường thẳng $\mathbb{R}$, một siêu phẳng có số chiều 0.

*Cần.* Ánh xạ $x_i \mapsto 1 - x_i$ giữ nguyên hình lập phương và biến siêu phẳng thành siêu phẳng. Vậy ta có thể giả sử đỉnh không được phủ là $0$. Khi đó $H_j$ có một phương trình $a_j \cdot x = b_j$ với $a_j \in \mathbb{R}^n$ và $b_j \ne 0$, trong đó $a \cdot x$ là tích vô hướng thông thường. Ta chia cho $b_j$ và được $b_j = 1$. Giả sử $m < n$. Đặt
$$ f(x) = \prod_{j=1}^{m} (1 - a_j \cdot x) - \prod_{i=1}^{n} (1 - x_i) . $$
Tích thứ nhất có bậc toàn phần không vượt quá $m < n$. Vậy $f$ có bậc toàn phần $n$, và hệ số của $x_1 x_2 \cdots x_n$ trong $f$ là $-(-1)^n \ne 0$. Theo @thm:capm-nullstellensatz với $t_i = 1$ và $S_i = \{0, 1\}$, có một đỉnh $s$ với $f(s) \ne 0$. Với $s = 0$, cả hai tích đều bằng 1, nên $f(0) = 0$. Với mỗi đỉnh khác, tích thứ nhất bằng 0, vì $s$ nằm trong một $H_j$ nào đó, và tích thứ hai bằng 0, vì có một $s_i$ bằng 1. Vậy $f$ bằng 0 trên toàn bộ hình lập phương, mâu thuẫn.
:::

Hai siêu phẳng phủ được cả hình lập phương với mọi $n$. Vậy việc bỏ qua đúng một đỉnh rất tốn kém. N. Alon và Z. Füredi chứng minh định lý này năm 1993, cho các lưới tổng quát hơn [@alonfuredi1993]. Nếu mỗi đỉnh còn lại phải được phủ hai lần, thì cần thêm một siêu phẳng nữa (@exr:capm-double-cover).

::: check chk:capm-nullstellensatz
1. Cho $f = x^2 y + x y^2 + 1$ trên $\mathbb{R}$. Các tập $S_1$ và $S_2$ phải lớn đến mức nào để @thm:capm-nullstellensatz cho một điểm có $f \ne 0$?
2. Chứng minh của @thm:capm-nullstellensatz dùng giả thiết $F$ là một trường ở chỗ nào?
3. Trong chứng minh của @thm:capm-cube-cover, điều gì không còn đúng khi $m = n$?
:::
