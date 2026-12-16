---
title: Tất cả các thừa số, theo từng cặp
source: content/S4-big-numbers/08-factors-and-multiples/03-fmul-pairs.md
source_hash: "9472b80a"
translator: agent
reviewed_by: ""
---

Làm thế nào để bạn chắc chắn rằng mình đã tìm được tất cả các thừa số của một số? Hãy tìm chúng theo từng cặp, và dừng lại đúng chỗ.

## Tìm các thừa số của 18

Thử các số 1, 2, 3, và cứ thế tiếp tục. Mỗi khi 18 chia hết cho một số, hãy viết nó cùng với số đi cặp với nó.

- $1 \times 18 = 18$, nên 1 và 18 là thừa số.
- $2 \times 9 = 18$, nên 2 và 9 là thừa số.
- $3 \times 6 = 18$, nên 3 và 6 là thừa số.
- 18 không chia hết cho 4 và 5: $18 \div 4 = 4$ dư 2, và $18 \div 5 = 3$ dư 3.
- Số tiếp theo, 6, đã có trong một cặp. Dừng lại.

Các thừa số của 18 là 1, 2, 3, 6, 9 và 18. Hãy viết chúng từ nhỏ nhất đến lớn nhất. Khi đó số đầu tiên và số cuối cùng tạo thành một cặp, số thứ hai và số thứ hai tính từ cuối tạo thành một cặp, và cứ thế tiếp tục.

## Cầu vồng của 36

Các cặp thừa số của 36 là $1 \times 36$, $2 \times 18$, $3 \times 12$, $4 \times 9$ và $6 \times 6$. 36 không chia hết cho 5. Trong @fig:s4-fmul-rainbow, một đường cong nối hai thừa số của mỗi cặp. Các đường cong trông giống một cầu vồng.

::: figure fig:s4-fmul-rainbow {fig=s4-fmul-rainbow width=0.8}
Các thừa số của 36, với một đường cong trên mỗi cặp thừa số. Số 6 ở giữa đi cặp với chính nó, vì $6 \times 6 = 36$.
:::

Các thừa số của 36 là 1, 2, 3, 4, 6, 9, 12, 18 và 36. Thừa số ở giữa, 6, không có đường cong, vì số đi cặp với nó chính là 6. Hình chữ nhật 6 hàng 6 ô là một hình vuông. Vậy 36 có 9 thừa số, một số lượng lẻ. Một số bằng một số tự nhiên nhân với chính nó, như $4 = 2 \times 2$, $9 = 3 \times 3$ hay $36 = 6 \times 6$, có một số lượng thừa số lẻ.

::: proposition prop:fmul-pairs (Thừa số đi theo cặp)
Nếu 36 chia hết cho một số, thì kết quả của phép chia cũng là một thừa số của 36. Hai thừa số đó tạo thành một cặp thừa số. Điều này cũng đúng với mọi số tự nhiên.
:::

::: proof (Vì sao lại như vậy)
Hãy nhìn lại @fig:s4-fmul-rectangles, với 24 ô vuông. Nếu 3 là một thừa số của 24, các ô vuông tạo thành 3 hàng bằng nhau, và mỗi hàng có $24 \div 3 = 8$ ô vuông. Hãy xoay hình chữ nhật. Bây giờ có 8 hàng, mỗi hàng 3 ô. Vậy 8 cũng là một thừa số của 24, và $3 \times 8 = 24$. Mỗi hình chữ nhật có hai cạnh, và mỗi cạnh cho một thừa số.
:::

Vì vậy, bạn chỉ cần thử các thừa số nhỏ. Khi số bạn thử lớn hơn số đi cặp với nó, bạn đã tìm được tất cả các cặp.

::: example ex:fmul-forty (Các thừa số của 40)
Tìm tất cả các thừa số của 40.

*Đáp án.* $1 \times 40$, $2 \times 20$, $4 \times 10$ và $5 \times 8$. 40 không chia hết cho các số 3, 6 và 7. Số tiếp theo, 8, đã có trong một cặp, nên dừng lại. Các thừa số của 40 là 1, 2, 4, 5, 8, 10, 20 và 40.
:::

::: pitfall pit:fmul-stop-early (Đừng dừng quá sớm)
Ben tìm các thừa số của 36: 1 và 36, 2 và 18, 3 và 12, 4 và 9. Rồi bạn ấy thử 5. Bạn ấy dừng lại, vì 36 không chia hết cho 5. Bạn ấy đã bỏ sót cặp 6 và 6. Gặp một số mà 36 không chia hết cho nó thì chưa phải là lý do để dừng lại. Chỉ dừng lại khi số tiếp theo đã có trong một cặp.
:::

::: check chk:fmul-pairs
1. Tìm tất cả các thừa số của 16. Thừa số nào không có số đi cặp?
2. Tìm tất cả các thừa số của 30.
3. Số nào nhỏ hơn 20 có nhiều thừa số nhất?
:::
