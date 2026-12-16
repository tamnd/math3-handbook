---
title: "Giá trị trung bình của một biến ngẫu nhiên"
source: content/S21-counting-and-probability/11-numbers-from-chance/03-rvr-expected.md
source_hash: "30d5875a"
translator: agent
reviewed_by: ""
---

Ở S13, Chương 10, bạn đã tìm [[expected-value]] của một trò chơi: nhân mỗi số tiền thắng với xác suất của nó, rồi cộng các tích lại. Một số tiền thắng là một biến ngẫu nhiên, nên cùng quy tắc đó dùng được cho mỗi biến ngẫu nhiên.

## Giá trị kỳ vọng

::: definition def:rvr-expected (Giá trị kỳ vọng của một biến ngẫu nhiên) {lean="none: the school form of the expectation of a random variable with finitely many values, a finite sum of values times probabilities"}
Cho $X$ là một biến ngẫu nhiên với các giá trị khác nhau $x_1, \dots, x_k$. Giá trị kỳ vọng của $X$ là
$$ E(X) = x_1 P(X = x_1) + x_2 P(X = x_2) + \dots + x_k P(X = x_k). $$
:::

Giá trị kỳ vọng còn được gọi là trung bình hay kỳ vọng của $X$. Như ở S13, nó là giá trị trung bình của $X$ trong nhiều lần lặp lại phép thử: trong $n$ lần lặp lại, giá trị $x_i$ xuất hiện khoảng $n P(X = x_i)$ lần, nên tổng các giá trị là khoảng $n E(X)$.

::: example ex:rvr-die-mean (Một con xúc xắc, bốn đồng xu)
Với một con xúc xắc, mỗi số từ 1 đến 6 có xác suất $\frac{1}{6}$, nên $E(X) = \frac{1 + 2 + \dots + 6}{6} = \frac{21}{6} = 3.5$. Với số mặt ngửa $X$ khi tung bốn đồng xu, bảng của @sec:rvr-distribution cho
$$ E(X) = 0 \cdot \frac{1}{16} + 1 \cdot \frac{4}{16} + 2 \cdot \frac{6}{16} + 3 \cdot \frac{4}{16} + 4 \cdot \frac{1}{16} = \frac{32}{16} = 2. $$
:::

## Điểm cân bằng

Hãy coi biểu đồ cột như một tấm ván mỏng có các quả cân: một quả cân $P(X = x_i)$ tại vị trí $x_i$. Tấm ván cân bằng trên một điểm nằm dưới $E(X)$. Nếu biểu đồ đối xứng qua một giá trị $c$, như biểu đồ của tổng hai con xúc xắc đối xứng qua 7, thì tấm ván cân bằng tại $c$, nên $E(S) = 7$. Các giá trị $c - d$ và $c + d$ có cùng xác suất, và tích của chúng với xác suất đó có tổng bằng $2c$ nhân với xác suất đó.

::: example ex:rvr-max-mean (Số lớn hơn)
Với số lớn hơn $M$ của hai con xúc xắc, @ex:rvr-max cho $P(M = m) = \frac{2m - 1}{36}$. Vậy
$$ E(M) = \frac{1 \cdot 1 + 2 \cdot 3 + 3 \cdot 5 + 4 \cdot 7 + 5 \cdot 9 + 6 \cdot 11}{36} = \frac{161}{36} \approx 4.47. $$
Biểu đồ nghiêng về bên phải, và điểm cân bằng nằm bên phải giá trị ở giữa 3.5. @fig:rvr-balance cho thấy điều đó.
:::

::: figure fig:rvr-balance {fig=s21-rvr-balance width=0.8}
Phân phối của số lớn hơn $M$ của hai con xúc xắc như các quả cân trên một tấm ván. Tấm ván cân bằng trên hình tam giác nằm dưới $E(M) = \frac{161}{36} \approx 4.47$.
:::

## Một tổng theo các kết quả

Ta cũng có thể cộng theo các kết quả, không cần bảng phân phối. Dạng này là dạng mà ta dùng trong các chứng minh.

::: theorem thm:rvr-outcomes (Giá trị kỳ vọng theo các kết quả)
Trong một mô hình xác suất với không gian mẫu $\Omega$ và các xác suất $p(\omega)$ của các kết quả,
$$ E(X) = \sum_{\omega \in \Omega} X(\omega)\, p(\omega). $$
:::

::: proof
Xếp các kết quả theo giá trị của $X$. Các kết quả với $X(\omega) = x_i$ tạo thành biến cố $\{X = x_i\}$. Các số hạng của chúng trong tổng là $x_i p(\omega)$, và chúng có tổng bằng $x_i P(X = x_i)$. Mỗi kết quả thuộc đúng một trong các nhóm này, nên tổng theo tất cả các kết quả là $x_1 P(X = x_1) + \dots + x_k P(X = x_k) = E(X)$.
:::

Với tổng của hai con xúc xắc, định lý cho $E(S) = \frac{1}{36} \sum (r + b)$ theo 36 cặp. Mỗi số từ 1 đến 6 là số thứ nhất của 6 cặp và là số thứ hai của 6 cặp, nên tổng là $12 \cdot 21 = 252$, và $E(S) = \frac{252}{36} = 7$.

::: proposition prop:rvr-linear (Đổi thang đo)
Với mỗi biến ngẫu nhiên $X$ và mọi số $a$ và $b$,
$$ E(aX + b) = aE(X) + b. $$
:::

::: proof
Theo @thm:rvr-outcomes, $E(aX + b) = \sum (aX(\omega) + b)\, p(\omega) = a \sum X(\omega)\, p(\omega) + b \sum p(\omega) = aE(X) + b$, vì các số $p(\omega)$ có tổng bằng 1.
:::

::: example ex:rvr-game-mean (Trò chơi ở hội chợ)
Trong @ex:rvr-game, số tiền thắng $W$ là 10 với xác suất $\frac{6}{36} = \frac{1}{6}$ và là 0 trong các trường hợp còn lại. Vậy $E(W) = \frac{10}{6} = \frac{5}{3}$, và tiền lãi $G = W - 3$ có $E(G) = \frac{5}{3} - 3 = -\frac{4}{3}$. Trung bình một người chơi mất khoảng 1.33 mỗi ván, và gian hàng được số đó. Một giá công bằng là $\frac{5}{3} \approx 1.67$, giá làm cho $E(G) = 0$.
:::

::: pitfall pit:rvr-square (Trung bình của bình phương)
Sam nói: “Với một con xúc xắc $E(X) = 3.5$, nên $E(X^2) = 3.5^2 = 12.25$.” Nhưng theo định nghĩa,
$$ E(X^2) = \frac{1 + 4 + 9 + 16 + 25 + 36}{6} = \frac{91}{6} \approx 15.17. $$
@prop:rvr-linear chỉ dùng được cho $aX + b$. Với các quy tắc khác, như $X^2$, hãy tìm các giá trị của biến ngẫu nhiên mới và dùng lại định nghĩa. Cũng để ý rằng $E(X)$ không nhất thiết là một giá trị của $X$: một con xúc xắc không bao giờ ra 3.5.
:::

::: check chk:rvr-expected
1. Dùng bảng của bạn từ câu 1 của @chk:rvr-distribution để tìm số mặt 6 kỳ vọng trong hai lần gieo một con xúc xắc.
2. Một biến ngẫu nhiên nhận các giá trị $-2$, 0 và 5 với các xác suất 0.5, 0.3 và 0.2. Tìm $E(X)$ và $E(4X - 1)$.
3. Một vé giá 2. Nó thắng 100 với xác suất 0.01, thắng 10 với xác suất 0.05, và không thắng gì trong các trường hợp còn lại. Tìm tiền lãi kỳ vọng của một vé.
4. Với số lá át $A$ trong hai lá bài (@ex:rvr-aces), tìm $E(A)$ và rút gọn phân số.
:::
