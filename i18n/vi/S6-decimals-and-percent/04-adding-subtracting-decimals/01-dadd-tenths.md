---
title: "Cộng phần mười và phần trăm"
source: content/S6-decimals-and-percent/04-adding-subtracting-decimals/01-dadd-tenths.md
source_hash: "8b0d7bda"
translator: agent
reviewed_by: ""
---

Một số thập phân đếm các phần của một cái nguyên. Chữ số sau dấu thập phân đếm phần mười, và chữ số tiếp theo đếm phần trăm. Vậy ta có thể cộng các số thập phân như ta cộng các quả táo: 3 phần mười và 4 phần mười là 7 phần mười, như 3 quả táo và 4 quả táo là 7 quả táo.

## Phần mười trên trục số

Kim đi bộ 0.6 km đến công viên. Rồi bạn ấy đi bộ 0.7 km đến nhà bạn mình. Tất cả bạn ấy đi bộ bao xa? Hãy nhìn @fig:dadd-tenths-line. Mỗi bước nhỏ trên trục số là một phần mười. Một bước nhảy 0.6 là 6 bước, và một bước nhảy 0.7 là 7 bước nữa.

::: figure fig:dadd-tenths-line {fig=s6-dadd-tenths-line width=0.9}
Một trục số từ 0 đến 2 theo phần mười. Một bước nhảy 0.6 đi từ 0 đến 0.6, và một bước nhảy 0.7 đi từ 0.6 đến 1.3.
:::

Cộng lại, các bước nhảy là 13 bước một phần mười. Mười phần mười tạo thành 1 cái nguyên, vậy 13 phần mười là 1 cái nguyên và 3 phần mười. Kim đi bộ $0.6 + 0.7 = 1.3$ km.

## Phần mười trên hình vuông một trăm ô

Ta có thể thấy cùng phép cộng đó trên các hình vuông một trăm ô. Một hình vuông là một cái nguyên. Một cột của hình vuông là một phần mười. Ở @fig:dadd-tenths-squares, hình vuông thứ nhất có 6 cột được tô màu: đây là 0.6. Rồi ta gạch chéo 7 cột cho 0.7.

::: figure fig:dadd-tenths-squares {fig=s6-dadd-tenths-squares width=0.85}
Hai hình vuông một trăm ô. Hình vuông thứ nhất có 6 cột được tô màu và 4 cột có gạch chéo. Hình vuông thứ hai có 3 cột có gạch chéo.
:::

Hình vuông thứ nhất chỉ còn 4 cột, vậy phần gạch chéo tiếp tục sang một hình vuông thứ hai. Bây giờ hình vuông thứ nhất đã đầy: 1 cái nguyên. Hình vuông thứ hai có 3 cột có gạch chéo: 3 phần mười. Vậy một lần nữa $0.6 + 0.7 = 1.3$.

::: example ex:dadd-hundredths (Hai độ dài ngắn)
Cây bút chì của Ben dài 0.12 m. Cây bút sáp màu của bạn ấy dài 0.07 m. Bạn ấy đặt chúng nối tiếp nhau. Cây bút chì là 12 phần trăm mét, và cây bút sáp màu là 7 phần trăm mét. Cộng lại chúng là $12 + 7 = 19$ phần trăm mét, vậy $0.12 + 0.07 = 0.19$ m.
:::

## Vì sao cách này đúng

Một số thập phân là một phân số có mẫu số 10 hoặc 100. Vậy $0.6 = \frac{6}{10}$ và $0.7 = \frac{7}{10}$. Ở S5, Chương 5, bạn đã cộng các phân số cùng mẫu số: cộng các tử số và giữ nguyên mẫu số.

::: proposition prop:dadd-same-place (Cộng các phần cùng cỡ)
Phần mười cộng với phần mười, và phần trăm cộng với phần trăm. Với các số tự nhiên $a$ và $b$,
$$\frac{a}{10} + \frac{b}{10} = \frac{a + b}{10}, \qquad \frac{a}{100} + \frac{b}{100} = \frac{a + b}{100}.$$
Khi $a$ không nhỏ hơn $b$, điều tương tự cũng đúng với phép trừ, với $a - b$ thay cho $a + b$.
:::

::: proof (Vì sao lại như vậy)
Trên trục số của @fig:dadd-tenths-line, $\frac{a}{10}$ là $a$ bước một phần mười, và $\frac{b}{10}$ là $b$ bước nữa cùng cỡ. Cộng lại chúng là $a + b$ bước, vậy tổng là $\frac{a + b}{10}$. Với phần trăm, hãy chia mỗi phần mười thành 10 bước nhỏ hơn và đếm theo cùng cách. Bớt đi $b$ bước từ $a$ bước thì còn lại $a - b$ bước.
:::

Vậy để cộng hai số thập phân có một chữ số sau dấu thập phân, ta có thể cộng số phần mười của chúng như cộng các số tự nhiên, rồi viết kết quả theo phần mười một lần nữa. 13 phần mười là 1.3, và 25 phần mười là 2.5.

::: pitfall pit:dadd-point-seven (Mười ba phần mười không phải là 0.13)
Một số bạn đọc viết $0.6 + 0.7 = 0.13$. Các bạn ấy thấy “6 cộng 7 là 13”, và đặt 13 sau dấu thập phân. Nhưng 13 phần mười nhiều hơn 10 phần mười, tức là 1 cái nguyên. Vậy tổng lớn hơn 1. Kết quả 0.13 là 13 phần trăm, nhỏ hơn 0.6. Tổng không thể nhỏ hơn một trong các số mà bạn cộng.
:::

::: check chk:dadd-tenths
1. Hãy tìm $0.4 + 0.5$ và $0.8 + 0.9$. Vẽ một trục số cho phép cộng thứ hai.
2. Hãy tìm $0.25 + 0.13$ và $0.9 - 0.4$.
3. Ben nói rằng $0.5 + 0.5 = 0.10$. Bạn ấy có đúng không? Hãy nói vì sao.
:::
