---
title: "Nhiễu phá hủy bao nhiêu"
source: content/P5-information-theory/02-divergence-information/06-mutu-contraction.md
source_hash: "65199f21"
translator: agent
reviewed_by: ""
---

Bất đẳng thức xử lý dữ liệu nói rằng nhiễu không thể thêm thông tin. Trong xích gồm mười bản sao, mỗi bước còn làm nhiều hơn thế: ít nhất $36$ phần trăm thông tin bị mất đi. Khẳng định này có đúng với mọi biến gửi một bit qua nhiễu, hay chỉ đúng với xích này?

Trong cả mục này, $p \in [0, 1]$ là nhiễu của một kênh đối xứng nhị phân, và
$$ \eta = (1 - 2p)^2 . $$ {#eq:mutu-eta}
Với $p = 0.1$, hệ số này là $0.64$. Với $p = \frac12$, đầu ra không phụ thuộc vào đầu vào, và $\eta = 0$.

## Hai đồng xu sau khi qua nhiễu

Trước hết ta so sánh hai đồng xu. Kênh biến các xác suất $a$ và $b$ thành $a * p$ và $b * p$. Với $a = 0.9$, $b = 0.5$ và $p = 0.1$, các xác suất mới là $0.82$ và $0.5$. Độ phân kỳ giảm từ $0.531$ xuống $0.320$, còn $0.64 \cdot 0.531 = 0.340$ lớn hơn một chút. Theo thứ tự kia, $d(0.5 \,\Vert\, 0.9) = 0.737$ trở thành $d(0.5 \,\Vert\, 0.82) = 0.380$, và $0.64 \cdot 0.737 = 0.472$.

::: lemma lem:mutu-two-coins (Nhiễu trên hai đồng xu) {lean="none: chưa có trong Mathlib"}
Cho $a, p \in [0, 1]$ và $0 < b < 1$. Khi đó
$$ d(a * p \,\Vert\, b * p) \le (1 - 2p)^2 \, d(a \,\Vert\, b) . $$ {#eq:mutu-two-coins-noise}
:::

::: proof
Với $p = 0$ và $p = 1$, hai vế bằng nhau. Cho $0 < p < 1$. Khi đó $t = b * p$ nằm trong $(0, 1)$, vì số này là một trung bình của $p$ và $1 - p$. Với $s = a * p$ cũng vậy. Ta khảo sát hiệu của hai vế như một hàm của $a$:
$$ f(a) = (1 - 2p)^2 \, d(a \,\Vert\, b) - d(a * p \,\Vert\, t) , \qquad 0 \le a \le 1 . $$
Hàm này liên tục, và $f(b) = 0$. Với $0 < a < 1$, đạo hàm của $d(a \,\Vert\, b)$ theo $a$ là $\log \frac{a}{1 - a} - \log \frac b{1 - b}$. Đạo hàm của $a * p$ là $1 - 2p$. Vậy
$$ f'(a) = (1 - 2p)^2 \Big( \log \frac a{1 - a} - \log \frac b{1 - b} \Big) - (1 - 2p) \Big( \log \frac s{1 - s} - \log \frac t{1 - t} \Big) , $$
và $f'(b) = 0$, vì $s = t$ khi $a = b$. Đạo hàm cấp hai là
$$ f''(a) = \frac{(1 - 2p)^2}{\ln 2} \Big( \frac1{a(1 - a)} - \frac1{s(1 - s)} \Big) . $$ {#eq:mutu-second-derivative}

Theo @eq:mutu-star, $\lvert 1 - 2s \rvert = \lvert 1 - 2a \rvert \, \lvert 1 - 2p \rvert \le \lvert 1 - 2a \rvert$. Vì $s(1 - s) = \frac14 (1 - (1 - 2s)^2)$, nên ta được $s(1 - s) \ge a(1 - a)$. Do đó $f'' \ge 0$ trên $(0, 1)$. Vậy $f$ lồi trên khoảng này theo @prop:convex-second-derivative, và đồ thị của $f$ nằm phía trên tiếp tuyến tại $b$, tức là đường thẳng $0$. Vậy $f \ge 0$ trên $(0, 1)$, và do tính liên tục, bất đẳng thức này cũng đúng tại $0$ và $1$.
:::

Bước với $s(1 - s)$ là lý do của sự mất mát: nhiễu đẩy một xác suất về phía $\frac12$, nơi độ phân kỳ cong ít nhất.

## Một bit

::: theorem thm:mutu-contraction (Nhiễu trên một bit) {lean="none: chưa có trong Mathlib"}
Cho $U \to X \to Y$ là một bộ ba Markov, trong đó $U$ chỉ nhận hữu hạn giá trị, $X$ là một bit, và $Y$ là đầu ra của kênh đối xứng nhị phân với nhiễu $p$ khi đầu vào là $X$. **Bất đẳng thức xử lý dữ liệu mạnh** cho kênh này là
$$ I(U; Y) \le (1 - 2p)^2 \, I(U; X) . $$ {#eq:mutu-contraction}
:::

::: proof
Đặt $b = \mathbb{P}(X = 1)$, và $a_u = \mathbb{P}(X = 1 \mid U = u)$ với mỗi $u$ thỏa mãn $\mathbb{P}(U = u) > 0$. Nếu $b = 0$ hoặc $b = 1$, thì $X$ là hằng số, và $a_u = b$ với mọi $u$ như vậy. Khi đó $Y$ độc lập với $U$, và cả hai vế bằng $0$.

Cho $0 < b < 1$. Theo @eq:mutu-mean-divergence, với $U$ ở vị trí của $X$,
$$ I(U; X) = \sum_u \mathbb{P}(U = u) \, d(a_u \,\Vert\, b) . $$
Nhiễu không nhìn vào $U$, nên $\mathbb{P}(Y = 1 \mid U = u) = a_u * p$ và $\mathbb{P}(Y = 1) = b * p$. Do đó $I(U; Y) = \sum_u \mathbb{P}(U = u) \, d(a_u * p \,\Vert\, b * p)$. Bây giờ dùng @lem:mutu-two-coins cho mỗi số hạng.
:::

Vậy mỗi bước có nhiễu trên một bit giữ lại nhiều nhất phần $\eta$ của thông tin, dù $U$ là biến nào. Với mười bản sao, $X_0 \to X_{k-1} \to X_k$ cho $I(X_0; X_k) \le \eta \, I(X_0; X_{k-1})$. Do đó $I(X_0; X_k) \le \eta^k = (1 - 2p)^{2k}$, chính là đường nét đứt trong @fig:mutu-processing. Hệ số $\eta$ là hệ số tốt nhất cho một bit, như @exr:mutu-best-constant cho thấy.

## Nhiều bit

Bây giờ cho $X^n = (X_1, \ldots, X_n)$ là các bit, và cho mỗi bit đi qua kênh có nhiễu của riêng bit đó: $Y_i = X_i + Z_i$ modulo $2$. Các nhiễu $Z_1, \ldots, Z_n$ là các bit độc lập, mỗi bit có $\mathbb{P}(Z_i = 1) = p$, và các nhiễu này độc lập với $(U, X^n)$.

::: theorem thm:mutu-contraction-many (Nhiễu trên nhiều bit độc lập) {lean="none: chưa có trong Mathlib"}
Nếu $X_1, \ldots, X_n$ độc lập và $U$ chỉ nhận hữu hạn giá trị, thì
$$ I(U; Y^n) \le (1 - 2p)^2 \, I(U; X^n) . $$ {#eq:mutu-contraction-many}
:::

Ở đây $U$ và $X^n$ có thể phụ thuộc nhau theo cách bất kỳ. Các bit $X_i$ không cần cân đối.

::: proof
Ta quy nạp theo $n$. Trường hợp $n = 1$ là @thm:mutu-contraction. Cho $n \ge 2$, và giả sử khẳng định đúng với $n - 1$ bit và với mọi biến $U$.

*Đầu ra cuối cùng.* Theo quy tắc dây chuyền,
$$ I(U; Y^n) = I(U; Y^{n-1}) + I(U; Y_n \mid Y^{n-1}) . $$
Cố định một giá trị $y$ của $Y^{n-1}$ có xác suất dương. Nhiễu $Z_n$ độc lập với $(U, X_n, Y^{n-1})$. Vậy khi biết $Y^{n-1} = y$, đó vẫn là một nhiễu với xác suất $p$ và độc lập với $(U, X_n)$. Vì thế @thm:mutu-contraction đúng dưới điều kiện này. Lấy trung bình theo $y$ ta được $I(U; Y_n \mid Y^{n-1}) \le \eta \, I(U; X_n \mid Y^{n-1})$. Lại theo quy tắc dây chuyền, $I(U; X_n \mid Y^{n-1}) = I(U; X_n, Y^{n-1}) - I(U; Y^{n-1})$. Kết hợp lại,
$$ I(U; Y^n) \le (1 - \eta) \, I(U; Y^{n-1}) + \eta \, I(U; X_n, Y^{n-1}) . $$ {#eq:mutu-many-one}

*Các đầu ra đầu tiên.* Đặt $J = I(U; X^{n-1} \mid X_n)$. Khi biết $X_n = x$, các bit $X_1, \ldots, X_{n-1}$ độc lập. Các nhiễu của chúng độc lập với nhau và độc lập với $(U, X^{n-1})$. Vậy giả thiết quy nạp áp dụng được dưới điều kiện này, và lấy trung bình theo $x$ ta được $I(U; Y^{n-1} \mid X_n) \le \eta J$. Do đó
$$ I(U; X_n, Y^{n-1}) = I(U; X_n) + I(U; Y^{n-1} \mid X_n) \le I(U; X_n) + \eta J . $$ {#eq:mutu-many-two}

*Khi không có điều kiện.* Giả thiết quy nạp cũng cho $I(U; Y^{n-1}) \le \eta \, I(U; X^{n-1})$. Vì $X_n$ và $X^{n-1}$ độc lập, nên @eq:mutu-independent-condition cho $I(X^{n-1}; U) \le I(X^{n-1}; U \mid X_n)$. Vậy
$$ I(U; Y^{n-1}) \le \eta J . $$ {#eq:mutu-many-three}

*Tổng.* Ta có $1 - \eta \ge 0$. Thay @eq:mutu-many-two và @eq:mutu-many-three vào @eq:mutu-many-one:
$$ I(U; Y^n) \le (1 - \eta) \eta J + \eta \, I(U; X_n) + \eta^2 J = \eta \big( I(U; X_n) + J \big) . $$
Theo quy tắc dây chuyền, biểu thức trong ngoặc là $I(U; X_n) + I(U; X^{n-1} \mid X_n) = I(U; X^n)$.
:::

Không thể bỏ giả thiết các $X_i$ độc lập. Cho $X$ là một bit cân đối, cho $n = 2$ và $U = X_1 = X_2 = X$. Khi đó $Y_1$ và $Y_2$ là hai lần nhìn có nhiễu vào cùng một bit. Với $p = 0.1$, hai đầu ra này trùng nhau với xác suất $0.82$, và tính trực tiếp cho $I(X; Y_1, Y_2) = 0.742$. Nhưng $0.64 \cdot I(X; X_1, X_2) = 0.64$. Lặp lại một thông điệp giúp chống nhiễu, còn với các bit độc lập thì không có sự lặp lại.

## Câu hỏi nào chịu nhiễu tốt nhất?

Cho $X^n$ là $n$ bit cân đối độc lập, và cho $f$ là một hàm từ $\{0, 1\}^n$ đến $\{0, 1\}$. Hàm này là một câu hỏi có hoặc không về từ đó. Các bit có nhiễu $Y^n$ cho biết bao nhiêu về câu trả lời? Với $U = f(X^n)$ ta có $I(U; X^n) = H(U) \le 1$. Vậy @thm:mutu-contraction-many cho
$$ I(f(X^n); Y^n) \le (1 - 2p)^2 . $$ {#eq:mutu-boolean-bound}

::: example ex:mutu-three-bits (Mọi câu hỏi về ba bit)
Với $n = 3$ có $2^8 = 256$ hàm. Với $p = 0.1$, chương trình tính $I(f(X^3); Y^3)$ cho tất cả các hàm này, và @fig:mutu-functions cho thấy các giá trị. Giá trị lớn nhất là $0.5310$. Đó là giá trị của sáu hàm $x_i$ và $1 - x_i$, những hàm chỉ hỏi về một bit. Giá trị tiếp theo là $0.4572$, cho hàm đa số của ba bit và các hàm nhận được từ hàm đó bằng cách đổi $0$ và $1$ cho nhau ở một số vị trí. Tích $x_1 x_2$ cho $0.3975$. Tính chẵn lẻ $x_1 + x_2 + x_3$ modulo $2$ cho $0.1984 = 1 - h(p_3)$, với $p_3 = 0.244$ lấy từ @ex:mutu-ten-copies.

Ta kiểm tra bằng tay giá trị cho tính chẵn lẻ. Tính chẵn lẻ của $Y^3$ khác tính chẵn lẻ của $X^3$ khi và chỉ khi số lỗi là lẻ, và điều đó có xác suất $p * p * p = 0.244$. Do tính đối xứng, không có gì khác trong $Y^3$ giúp ích thêm.
:::

::: figure fig:mutu-functions {fig=p5-mutu-functions width=1.0}
Thông tin $I(f(X^3); Y^3)$ cho tất cả $256$ hàm của ba bit cân đối với nhiễu $0.1$. Trục hoành là số các từ có $f = 1$. Nhiều hàm dùng chung một chấm. Đường nét đứt là $1 - h(0.1) = 0.531$, và đường phía trên là cận $(1 - 2p)^2 = 0.64$.
:::

Vậy không câu hỏi nào về ba bit hơn được câu hỏi về một bit. Khẳng định này có đúng với mọi $n$ không?

::: remark rem:mutu-courtade-kumar (Giả thuyết Courtade-Kumar) {lean="none: một giả thuyết"}
Thomas Courtade và Gowtham Kumar nêu giả thuyết sau [@courtadekumar2014]. Với mọi $n \ge 1$, mọi $p \in [0, 1]$ và mọi $f : \{0, 1\}^n \to \{0, 1\}$, trong đó $X^n$ có phân phối đều trên $\{0, 1\}^n$,
$$ I(f(X^n); Y^n) \le 1 - h(p) . $$ {#eq:mutu-courtade-kumar}
Hàm $f(x) = x_1$ đạt tới cận này. Với $p = 0.1$, giả thuyết cho $0.531$, còn @eq:mutu-boolean-bound chứng minh được $0.64$.

Tình trạng vào ngày 25 tháng 12 năm 2026: từ tháng 9 năm 2026, một số bản thảo chưa bình duyệt tuyên bố có chứng minh hoặc có các phát biểu mạnh hơn, trong đó có [@chengohari2026; @kytran2026; @mahdavifar2026; @openai2026ba; @openai2026bb; @ky2026]. Chúng tôi chưa biết phiên bản nào đã qua phản biện. Phần tóm tắt của bản thảo đầu tiên nói rằng Lean đã kiểm tra toàn bộ chứng minh của bản thảo đó. Trong sách này, phát biểu trên vẫn là một giả thuyết, và không chứng minh nào dùng đến phát biểu này.
:::

@fig:mutu-contraction so sánh cận đã chứng minh với giá trị của giả thuyết khi $p \le \frac12$. Cả hai đều đối xứng qua $\frac12$. Chúng trùng nhau tại $p = 0$ và $p = \frac12$. Khi $p \to \frac12$, thương của $1 - h(p)$ và $(1 - 2p)^2$ tiến tới $\frac1{2 \ln 2} = 0.721$.

::: figure fig:mutu-contraction {fig=p5-mutu-contraction width=1.0}
Hệ số $(1 - 2p)^2$ của bất đẳng thức xử lý dữ liệu mạnh và giá trị $1 - h(p)$ của một bit có nhiễu, với nhiễu $p$ từ $0$ đến $\frac12$. Tại $p = 0.1$, hai giá trị là $0.640$ và $0.531$.
:::

::: check chk:mutu-contraction
1. Một bit đi qua hai kênh đối xứng nhị phân, trước hết với nhiễu $0.1$ rồi với nhiễu $0.2$. Kênh đơn nào làm cùng việc đó? Kiểm tra rằng $\eta$ của kênh này là tích của hai hệ số kia.
2. Cho $X_1, \ldots, X_n$ là các bit cân đối độc lập và cho $U = X_1 + \cdots + X_n$ modulo $2$. Tính $I(U; Y^n)$ và so sánh với @thm:mutu-contraction-many.
3. Bước nào trong chứng minh của @thm:mutu-contraction-many không còn đúng khi $X_1 = X_2$?
:::
