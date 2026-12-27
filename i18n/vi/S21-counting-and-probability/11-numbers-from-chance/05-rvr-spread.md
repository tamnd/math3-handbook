---
title: "Cách trung bình bao xa"
source: content/S21-counting-and-probability/11-numbers-from-chance/05-rvr-spread.md
source_hash: "0f8cc6e6"
translator: agent
reviewed_by: ""
---

Ba trò chơi ở một hội chợ có cùng giá chơi. Trò chơi A luôn trả 2. Trò chơi B trả 0 hoặc 4, mỗi số với xác suất $\frac{1}{2}$. Trò chơi C trả 20 với xác suất $\frac{1}{10}$ và 0 trong các trường hợp còn lại. Mỗi trò chơi có số tiền thắng kỳ vọng là 2. Nhưng chúng không giống nhau. Ở trò chơi A, bạn biết số tiền thắng trước khi chơi. Ở trò chơi C, bạn không thắng gì 9 lần trong 10 lần, và thỉnh thoảng thắng một số tiền lớn. Giá trị kỳ vọng không thấy sự khác nhau này. Ta cần một số thứ hai đo các giá trị trải rộng cách trung bình bao xa. @fig:rvr-spread cho thấy ba trò chơi.

::: figure fig:rvr-spread {fig=s21-rvr-spread width=0.95}
Các phân phối của số tiền thắng trong các trò chơi A, B và C. Đường nét đứt đánh dấu số tiền thắng kỳ vọng 2 trong mỗi trò chơi. Các độ lệch chuẩn là 0, 2 và 6.
:::

## Phương sai và độ lệch chuẩn

Khoảng cách của một giá trị đến trung bình là $X - E(X)$. Trung bình của nó là $E(X) - E(X) = 0$, theo @prop:rvr-linear, vì các khoảng cách dương và âm triệt tiêu nhau. Vì vậy trước hết ta bình phương các khoảng cách.

::: definition def:rvr-variance (Phương sai và độ lệch chuẩn) {lean="none: the school form of ProbabilityTheory.variance for a random variable with finitely many values"}
Cho $X$ là một biến ngẫu nhiên với giá trị kỳ vọng $E(X)$. **Phương sai** của $X$ là trung bình của bình phương khoảng cách đến $E(X)$:
$$ \operatorname{Var}(X) = E\Big(\big(X - E(X)\big)^2\Big). $$
**Độ lệch chuẩn** của $X$ là $\sigma = \sqrt{\operatorname{Var}(X)}$.
:::

Phương sai ít nhất bằng 0, vì nó là trung bình của các bình phương. Nó bằng 0 chỉ khi $X$ bằng $E(X)$ với xác suất 1. Độ lệch chuẩn có cùng đơn vị với $X$: nếu $X$ là một độ dài tính bằng mét, thì $\operatorname{Var}(X)$ tính bằng mét vuông và $\sigma$ tính bằng mét. Nói đại khái, $\sigma$ là một khoảng cách điển hình của $X$ đến trung bình của nó.

::: example ex:rvr-three-games (Ba trò chơi)
Ở trò chơi A, số tiền thắng luôn là 2, nên $\operatorname{Var}(A) = 0$ và $\sigma = 0$. Ở trò chơi B, khoảng cách đến 2 là $-2$ hoặc 2, và bình phương của nó luôn là 4, nên $\operatorname{Var}(B) = 4$ và $\sigma = 2$. Ở trò chơi C, bình phương khoảng cách là $(0 - 2)^2 = 4$ với xác suất $\frac{9}{10}$ và $(20 - 2)^2 = 324$ với xác suất $\frac{1}{10}$. Vậy
$$ \operatorname{Var}(C) = 4 \cdot \frac{9}{10} + 324 \cdot \frac{1}{10} = 3.6 + 32.4 = 36, $$
và $\sigma = 6$.
:::

## Một cách ngắn hơn

::: theorem thm:rvr-shortcut (Phương sai từ trung bình của bình phương)
Với mỗi biến ngẫu nhiên $X$,
$$ \operatorname{Var}(X) = E(X^2) - E(X)^2. $$
:::

::: proof
Viết $m = E(X)$, một số. Khi đó $(X - m)^2 = X^2 - 2mX + m^2$. Theo tính tuyến tính của kỳ vọng và @prop:rvr-linear,
$$ \operatorname{Var}(X) = E(X^2) - 2m E(X) + m^2 = E(X^2) - 2m^2 + m^2 = E(X^2) - m^2. $$
:::

::: example ex:rvr-die-var (Một con xúc xắc)
Với một con xúc xắc, $E(X) = \frac{7}{2}$ và $E(X^2) = \frac{91}{6}$ theo @pit:rvr-square. Vậy
$$ \operatorname{Var}(X) = \frac{91}{6} - \frac{49}{4} = \frac{182 - 147}{12} = \frac{35}{12} \approx 2.92, $$
và $\sigma \approx 1.71$.
:::

Với một biến chỉ thị $I_A$ có $P(A) = p$, ta có $I_A^2 = I_A$, vì $0^2 = 0$ và $1^2 = 1$. Vậy $E(I_A^2) = p$, và
$$ \operatorname{Var}(I_A) = p - p^2 = p(1 - p). $$
Nó lớn nhất, bằng $\frac{1}{4}$, tại $p = \frac{1}{2}$, và nó bằng 0 tại $p = 0$ và $p = 1$, khi hoàn toàn không có sự ngẫu nhiên.

::: proposition prop:rvr-var-linear (Đổi thang đo)
Với mỗi biến ngẫu nhiên $X$ và mọi số $a$ và $b$, $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$, và độ lệch chuẩn của $aX + b$ bằng $|a|$ nhân với độ lệch chuẩn của $X$.
:::

::: proof
Theo @prop:rvr-linear, $aX + b - E(aX + b) = a\big(X - E(X)\big)$. Bình phương của nó là $a^2 \big(X - E(X)\big)^2$, và trung bình của nó là $a^2 \operatorname{Var}(X)$. Lấy căn bậc hai.
:::

Một phép dịch thêm $b$ dời mọi giá trị đi cùng một lượng, nên nó không thay đổi độ trải rộng. Một phép đổi đơn vị, như từ mét sang xentimét, nhân độ lệch chuẩn với 100.

## Tổng của các biến ngẫu nhiên độc lập

Với trung bình của một tổng, @thm:rvr-linearity không cần điều kiện nào. Với phương sai của một tổng, ta cần một điều kiện. Ở Chương 9, hai biến cố $A$ và $B$ là [[independent-events-school|độc lập]] khi $P(A \cap B) = P(A)P(B)$. Ta gọi hai biến ngẫu nhiên $X$ và $Y$ là độc lập khi các biến cố $X = x$ và $Y = y$ độc lập với mỗi giá trị $x$ của $X$ và mỗi giá trị $y$ của $Y$. Các số trên hai con xúc xắc là độc lập theo nghĩa này.

::: theorem thm:rvr-independent (Tích và tổng của các biến ngẫu nhiên độc lập)
Nếu $X$ và $Y$ là các biến ngẫu nhiên độc lập, thì $E(XY) = E(X)E(Y)$ và
$$ \operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y). $$
:::

::: proof
Xếp các kết quả theo cặp giá trị $(x, y)$ của $X$ và $Y$. Như trong chứng minh của @thm:rvr-outcomes,
$$ \begin{aligned} E(XY) &= \sum_{x, y} xy\, P(X = x \text{ và } Y = y) = \sum_{x, y} xy\, P(X = x) P(Y = y) \\ &= \Big(\sum_x x P(X = x)\Big)\Big(\sum_y y P(Y = y)\Big). \end{aligned} $$
Đây là $E(X)E(Y)$. Với phương sai, khai triển $(X + Y)^2$ và dùng @thm:rvr-shortcut:
$$ \begin{aligned} \operatorname{Var}(X + Y) &= E(X^2) + 2E(XY) + E(Y^2) - \big(E(X) + E(Y)\big)^2 \\ &= \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\big(E(XY) - E(X)E(Y)\big). \end{aligned} $$
Ngoặc cuối cùng bằng 0.
:::

Cùng phép khai triển đó dùng được cho $n$ biến ngẫu nhiên $X_1, \dots, X_n$ khi hai biến bất kỳ trong số chúng là độc lập: khi đó $\operatorname{Var}(X_1 + \dots + X_n) = \operatorname{Var}(X_1) + \dots + \operatorname{Var}(X_n)$. Với tổng $S$ của hai con xúc xắc, $\operatorname{Var}(S) = \frac{35}{12} + \frac{35}{12} = \frac{35}{6}$, và $\sigma \approx 2.42$. Chương 12 dùng quy tắc này cho số lần thành công trong $n$ phép thử.

::: pitfall pit:rvr-double (Hai lần cùng một con xúc xắc)
Kim nói: “$\operatorname{Var}(X + X) = \operatorname{Var}(X) + \operatorname{Var}(X) = 2 \operatorname{Var}(X)$.” Nhưng $X + X = 2X$, và @prop:rvr-var-linear cho $\operatorname{Var}(2X) = 4 \operatorname{Var}(X)$. Quy tắc cho tổng cần các biến ngẫu nhiên độc lập, và $X$ không độc lập với chính nó. Nhân đôi một lần gieo làm các giá trị trải rộng hơn so với cộng hai lần gieo: $2X$ với một con xúc xắc có $\sigma \approx 3.42$, nhưng tổng của hai con xúc xắc có $\sigma \approx 2.42$.
:::

::: check chk:rvr-spread
1. Một biến ngẫu nhiên nhận các giá trị 1 và 5, mỗi giá trị với xác suất $\frac{1}{2}$. Tìm phương sai và độ lệch chuẩn của nó.
2. Tìm phương sai của số mặt 6 trong hai lần gieo một con xúc xắc, bằng bảng của @chk:rvr-distribution. Kiểm tra đáp số bằng @thm:rvr-independent.
3. Một biến ngẫu nhiên $X$ có $E(X) = 10$ và $\sigma = 3$. Tìm trung bình và độ lệch chuẩn của $Y = 2X - 5$ và của $Z = 100 - X$.
4. Bạn sẽ chọn trò chơi nào trong các trò chơi A, B và C, và tại sao? Giá trị kỳ vọng có giúp bạn chọn không?
:::
