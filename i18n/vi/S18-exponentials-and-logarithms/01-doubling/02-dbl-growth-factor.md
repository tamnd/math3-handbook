---
title: "Tăng theo một hệ số"
source: content/S18-exponentials-and-logarithms/01-doubling/02-dbl-growth-factor.md
source_hash: "59d6e55d"
translator: agent
reviewed_by: ""
---

Số gạo trên bàn cờ nhân đôi từ ô này sang ô kế tiếp. Nhiều đại lượng tăng theo cùng cách đó, nhưng với một hệ số khác. Một đám vi khuẩn tăng gấp ba mỗi giờ. Dân số một thị trấn tăng 3 % mỗi năm. Trong mỗi trường hợp, một bước nhân đại lượng với cùng một số.

## Hệ số tăng và giá trị ban đầu

::: definition def:dbl-growth (Tăng theo một hệ số cố định)
Một đại lượng thay đổi theo từng bước, và các giá trị của nó là $Q_0, Q_1, Q_2, \dots$. Nó tăng theo hệ số cố định $b > 1$ khi mỗi giá trị bằng $b$ lần giá trị liền trước: $Q_{n+1} = b \cdot Q_n$ với mỗi $n$. Số $b$ là **hệ số tăng**, và giá trị đầu tiên $a = Q_0$ là **giá trị ban đầu**.
:::

Các bước có thể là giờ, năm, ô của một bàn cờ hay lần gấp của một tờ giấy. Với số gạo, các bước là các ô, giá trị ban đầu là 1 và hệ số tăng là 2.

::: proposition prop:dbl-formula (Quy tắc của sự tăng theo một hệ số)
Nếu một đại lượng có giá trị ban đầu $a$ và tăng theo hệ số $b$, thì sau $n$ bước giá trị của nó là
$$ Q_n = a \cdot b^n. $$
:::

::: proof
Quy tắc $Q_{n+1} = b \cdot Q_n$ cho $Q_1 = a \cdot b$, rồi $Q_2 = b \cdot Q_1 = a \cdot b^2$, rồi $Q_3 = a \cdot b^3$. Mỗi bước thêm đúng một thừa số $b$ và không gì khác. Sau $n$ bước có $n$ thừa số $b$, nên $Q_n = a \cdot b^n$.
:::

Một đại lượng có dạng này thể hiện **tăng trưởng theo hàm mũ**: số bước $n$ nằm ở [[exponent]]. Từ “hàm mũ” cho biết biến nằm ở đâu, chứ không cho biết đại lượng tăng nhanh thế nào lúc đầu.

::: example ex:dbl-bacteria
Một đám vi khuẩn có 100 con lúc giữa trưa, và mỗi giờ mỗi con vi khuẩn chia đôi. Lúc 6 giờ chiều có bao nhiêu vi khuẩn?

Giá trị ban đầu là $a = 100$ và hệ số tăng là $b = 2$, với mỗi bước là một giờ. Sau 6 bước có $100 \cdot 2^6 = 6400$ vi khuẩn. @fig:dbl-bacteria cho thấy các số đếm.
:::

::: figure fig:dbl-bacteria {fig=s18-dbl-bacteria width=0.8}
Đám vi khuẩn của @ex:dbl-bacteria, được đếm mỗi giờ từ giữa trưa. Các chiều cao là $100 \cdot 2^n$ với $n = 0, 1, \dots, 6$. Mỗi mũi tên nhân với 2.
:::

## Các tỉ số bằng nhau

Làm thế nào ta nhận ra sự tăng theo một hệ số trong một bảng? Ta chia mỗi giá trị cho giá trị liền trước nó.

::: proposition prop:dbl-ratio-test (Phép thử tỉ số)
Cho $Q_0, Q_1, Q_2, \dots$ là các giá trị dương. Chúng có dạng $Q_n = a \cdot b^n$ khi và chỉ khi tỉ số $\frac{Q_{n+1}}{Q_n}$ là cùng một số $b$ với mọi $n$. Khi đó $a = Q_0$.
:::

::: proof
Nếu $Q_n = a \cdot b^n$, thì $\frac{Q_{n+1}}{Q_n} = \frac{a \cdot b^{n+1}}{a \cdot b^n} = b$ với mọi $n$, theo quy tắc chia hai lũy thừa trong [[laws-of-exponents|các quy tắc tính lũy thừa]]. Ngược lại, nếu mỗi tỉ số bằng $b$, thì $Q_{n+1} = b \cdot Q_n$ với mọi $n$, và @prop:dbl-formula cho $Q_n = Q_0 \cdot b^n$.
:::

Một quy tắc bậc nhất có các hiệu bằng nhau: từ bước này sang bước sau nó cộng thêm cùng một số. Sự tăng theo một hệ số có các tỉ số bằng nhau: từ bước này sang bước sau nó nhân với cùng một số. @fig:dbl-ratios cho thấy hai phép thử trên cùng một dãy số.

::: figure fig:dbl-ratios {fig=s18-dbl-ratios width=0.9}
Dãy 3, 6, 12, 24, 48. Các tỉ số ở phía trên đều bằng 2, nên dãy tăng theo hệ số 2. Các hiệu ở phía dưới là 3, 6, 12 và 24, không bằng nhau, nên dãy không phải là bậc nhất.
:::

::: example ex:dbl-which-table
Những dãy nào tăng theo một hệ số cố định? Hãy cho quy tắc.

(a) 5; 15; 45; 135 (b) 2; 6; 10; 14 (c) 80; 88; 96,8; 106,48

(a) Các tỉ số là $\frac{15}{5} = \frac{45}{15} = \frac{135}{45} = 3$. Vậy $Q_n = 5 \cdot 3^n$. (b) Các tỉ số là 3, rồi $\frac{10}{6}$, chúng khác nhau. Các hiệu đều bằng 4, nên dãy này là bậc nhất: $Q_n = 2 + 4n$. (c) Các tỉ số là $\frac{88}{80} = 1.1$, $\frac{96.8}{88} = 1.1$ và $\frac{106.48}{96.8} = 1.1$. Vậy $Q_n = 80 \cdot 1.1^n$.
:::

## Phần trăm thành hệ số

Tăng $p$ % trong một bước là cộng thêm $\frac{p}{100}$ của đại lượng vào chính nó. Giá trị mới là $Q \cdot \left(1 + \frac{p}{100}\right)$. Số này là [[multiplier]] của S9, và nó là hệ số tăng. Tăng 3 % có hệ số $1.03$, và tăng 50 % có hệ số $1.5$.

::: example ex:dbl-town
Một thị trấn có 20 000 người, và số dân tăng 3 % mỗi năm. Hãy viết số dân sau $n$ năm, và tính nó với $n = 10$.

Hệ số là $b = 1.03$, nên số dân sau $n$ năm là $20\,000 \cdot 1.03^n$. Sau 10 năm số dân là $20\,000 \cdot 1.03^{10} \approx 20\,000 \cdot 1.3439 \approx 26\,900$.
:::

::: pitfall pit:dbl-add-percents (Các phần trăm không cộng dồn)
“Thị trấn tăng 10 % mỗi năm, nên trong ba năm nó tăng 30 %.” Điều này sai. Hệ số của ba năm là $1.1^3 = 1.331$, nên mức tăng là 33,1 %. Mỗi năm thêm 10 % của một số lớn hơn năm trước (@fig:dbl-percents). Các mức tăng của nhiều bước nhân với nhau; chúng không cộng lại.
:::

::: figure fig:dbl-percents {fig=s18-dbl-percents width=0.75}
Một đại lượng bằng 100 tăng 10 % mỗi năm. Các cột cho thấy 100; 110; 121 và 133,1. Đường nét đứt ở mức 130 là câu trả lời sai của @pit:dbl-add-percents. Mỗi năm thêm nhiều hơn năm trước: 10, rồi 11, rồi 12,1.
:::

::: check chk:dbl-growth-factor
1. Một đại lượng có giá trị ban đầu 7 và hệ số tăng 2. Hãy viết giá trị của nó sau $n$ bước, và tính giá trị đó với $n = 5$.
2. Dãy 4; 6; 9; 13,5 có tăng theo một hệ số cố định không? Nếu có, hãy cho quy tắc.
3. Hãy cho hệ số tăng của mức tăng 8 % mỗi năm, và của mức tăng 100 % mỗi năm.
4. Một giá tiền tăng 5 % mỗi năm trong hai năm. Tổng cộng nó đã tăng bao nhiêu phần trăm?
:::
