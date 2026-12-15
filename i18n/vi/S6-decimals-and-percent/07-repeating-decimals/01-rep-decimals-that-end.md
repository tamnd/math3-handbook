---
title: "Các số thập phân kết thúc"
source: content/S6-decimals-and-percent/07-repeating-decimals/01-rep-decimals-that-end.md
source_hash: "ed2f01fa"
translator: agent
reviewed_by: ""
---

Ở Chương 6, bạn đã thấy rằng $\frac{3}{4} = 3 \div 4 = 0.75$. Phép chia theo cột đi đến số dư 0, và số thập phân dừng lại sau hai chữ số. Những phân số nào cũng như vậy?

## Làm cho mẫu số là 10, 100 hoặc 1000

Một phân số có mẫu số 10, 100 hoặc 1000 rất dễ viết thành số thập phân: $\frac{7}{10} = 0.7$, $\frac{35}{100} = 0.35$ và $\frac{375}{1000} = 0.375$. Một số thập phân như 0.75 hoặc 0.375, có một chữ số cuối cùng sau dấu thập phân, là một **số thập phân hữu hạn**. Nó kết thúc.

Để viết $\frac{7}{20}$ thành số thập phân, hãy tìm một phân số bằng nó có mẫu số 100. Hãy hỏi: số nào nhân với 20 được 100? Câu trả lời là 5. Hãy nhìn @fig:rep-power-of-ten.

::: figure fig:rep-power-of-ten {fig=s6-rep-power-of-ten width=1}
Hai phân số với một mẫu số mới. Bên trái: $\frac{7}{20}$ nhân $\frac{5}{5}$ là $\frac{35}{100} = 0.35$. Bên phải: $\frac{3}{8}$ nhân $\frac{125}{125}$ là $\frac{375}{1000} = 0.375$. Dưới mỗi phân số, mẫu số được viết thành tích của các thừa số nhỏ.
:::

Với $\frac{3}{8}$, không có số tự nhiên nào nhân với 8 được 10 hoặc 100. Nhưng $8 \times 125 = 1000$, vậy $\frac{3}{8} = \frac{375}{1000} = 0.375$.

::: example ex:rep-twenty-fifths (Phần hai mươi lăm)
Hãy viết $\frac{9}{25}$ thành số thập phân. Vì $25 \times 4 = 100$, hãy nhân tử số và mẫu số với 4: $\frac{9}{25} = \frac{36}{100} = 0.36$. Kiểm tra bằng một phép chia theo cột: $9 \div 25 = 0.36$.
:::

## Nhìn vào các thừa số

Vì sao 1000 chia hết cho 8, trong khi 10, 100 và 1000 đều không chia hết cho 3? Hãy nhìn các thừa số của các lũy thừa của mười:
$$10 = 2 \times 5, \qquad 100 = 2 \times 2 \times 5 \times 5, \qquad 1000 = 2 \times 2 \times 2 \times 5 \times 5 \times 5.$$
Mỗi số là một tích của các số 2 và các số 5, có số các số 2 bằng số các số 5. Ở @fig:rep-power-of-ten, $20 = 2 \times 2 \times 5$ và $8 = 2 \times 2 \times 2$. Chúng cũng chỉ được tạo thành từ các số 2 và các số 5.

::: proposition prop:rep-ends (Các phân số kết thúc)
Nếu mẫu số của một phân số chỉ là một tích của các số 2 và các số 5, thì số thập phân của phân số đó kết thúc.
:::

::: proof (Vì sao lại như vậy)
Hãy đếm các số 2 và các số 5 ở mẫu số. Nếu có ít số 5 hơn số 2, hãy nhân tử số và mẫu số với 5 cho đến khi hai số đếm bằng nhau. Nếu có ít số 2 hơn, hãy nhân cả hai với 2. Bây giờ mỗi số 2 đi cặp với một số 5, và $2 \times 5 = 10$. Vậy mẫu số mới là 10, 100, 1000 hoặc một lũy thừa lớn hơn của mười. Một phân số có mẫu số như vậy là một số thập phân kết thúc.
:::

Với $\frac{3}{8}$, mẫu số có ba số 2 và không có số 5 nào. Ta nhân với $5 \times 5 \times 5 = 125$, như ở @fig:rep-power-of-ten.

## Một phép thử cho mẫu số

Mệnh đề trên cho ta một phép thử. Hãy viết phân số ở dạng tối giản. Rồi:

1. Chia mẫu số cho 2, lặp đi lặp lại, chừng nào kết quả còn là một số tự nhiên.
2. Rồi chia cho 5, lặp đi lặp lại, theo cùng cách đó.
3. Nếu bạn đi đến 1, số thập phân kết thúc. Nếu bạn dừng ở một số lớn hơn 1, số thập phân không kết thúc.

Phần cuối của bước 3 cũng đúng, nhưng lý do của nó dùng đến số nguyên tố, mà bạn gặp ở S10. Trong mục tiếp theo, bạn thấy lý do với mẫu số 3.

@fig:rep-test cho thấy phép thử với các mẫu số 40 và 12.

::: figure fig:rep-test {fig=s6-rep-test width=0.5}
Phép thử với 40 và với 12. Mỗi mũi tên là một phép chia. Phép thử với 40 đi đến 1. Phép thử với 12 dừng ở 3.
:::

::: example ex:rep-test (Phép thử cho hai phân số)
Với $\frac{1}{40}$: $40 \div 2 = 20$, $20 \div 2 = 10$, $10 \div 2 = 5$, rồi $5 \div 5 = 1$. Ta đi đến 1, vậy số thập phân kết thúc: $\frac{1}{40} = \frac{25}{1000} = 0.025$.

Với $\frac{1}{12}$: $12 \div 2 = 6$, $6 \div 2 = 3$. Ta không thể chia 3 cho 2 hoặc cho 5, và $3 > 1$. Vậy số thập phân của $\frac{1}{12}$ không kết thúc.
:::

Bảng cho thấy phép thử với các mẫu số từ 2 đến 12.

| Mẫu số | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Số cuối cùng của phép thử | 1 | 3 | 1 | 1 | 3 | 7 | 1 | 9 | 1 | 11 | 3 |
| Số thập phân có kết thúc không? | có | không | có | có | không | không | có | không | có | không | không |

::: pitfall pit:rep-simplest-first (Hãy rút gọn trước)
Kim nhìn $\frac{3}{12}$. Phép thử với 12 dừng ở 3, nên bạn ấy nói rằng số thập phân không kết thúc. Nhưng $\frac{3}{12} = \frac{1}{4} = 0.25$, và nó kết thúc. Thừa số 3 của mẫu số được rút gọn với tử số. Luôn luôn viết phân số ở dạng tối giản trước khi dùng phép thử.
:::

::: check chk:rep-ends
1. Hãy viết $\frac{9}{20}$ và $\frac{3}{25}$ thành số thập phân.
2. Hãy dùng phép thử. Số thập phân của $\frac{1}{50}$ có kết thúc không? Số thập phân của $\frac{1}{30}$ có kết thúc không?
3. Số thập phân của $\frac{6}{15}$ có kết thúc không? Hãy viết phân số ở dạng tối giản trước.
:::
