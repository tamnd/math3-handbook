---
title: Chu kỳ thập phân và giả thuyết Artin
source: content/T1-elementary-number-theory/02-primitive-roots/07-ord-decimals.md
source_hash: "e82fd72a"
translator: agent
reviewed_by: ""
---

Hãy chia 1 cho 7 bằng phép chia dài: $1/7 = 0.142857\,142857\ldots$, và khối sáu chữ số lặp lại mãi mãi. Chia 1 cho 13: $1/13 = 0.076923\,076923\ldots$, lại là sáu chữ số. Vì sao là sáu, và những số nguyên tố nào cho các khối dài nhất?

Cho $n \geq 2$ với $\gcd(n, 10) = 1$. **Chu kỳ thập phân** của $1/n$ là số $j \geq 1$ nhỏ nhất sao cho các chữ số thập phân của $1/n$ lặp lại với chu kỳ $j$ ngay từ chữ số đầu tiên.

::: proposition prop:ord-decimal-period (Chu kỳ là một cấp)
Cho $n \geq 2$ với $\gcd(n, 10) = 1$. Khi đó các chữ số thập phân của $1/n$ lặp lại ngay từ chữ số đầu tiên, và chu kỳ thập phân của $1/n$ là $\operatorname{ord}_n(10)$.
:::

::: proof
Đặt $k = \operatorname{ord}_n(10)$. Khi đó $n$ chia hết $10^k - 1$, chẳng hạn $10^k - 1 = nc$ với $0 < c < 10^k$. Vậy
$$
\frac{1}{n} = \frac{c}{10^k - 1} = c \left(10^{-k} + 10^{-2k} + 10^{-3k} + \cdots\right),
$$
và các chữ số của $1/n$ là $k$ chữ số của $c$, kể cả các chữ số 0 ở đầu, lặp lại mãi mãi. Ngược lại, giả sử các chữ số lặp lại với chu kỳ $j$ ngay từ chữ số đầu tiên, với khối $B$. Khi đó $10^j/n - 1/n = B$ là một số nguyên, nên $n \mid 10^j - 1$, và $j \geq k$ theo định nghĩa của cấp. Vậy chu kỳ nhỏ nhất là $k$.
:::

Với $n = 7$, $10^6 - 1 = 999999 = 7 \cdot 142857$, và $142857$ là khối lặp. Với một số nguyên tố $p \neq 2, 5$, chu kỳ chia hết $p - 1$, và nó bằng $p - 1$ khi và chỉ khi 10 là một căn nguyên thủy modulo $p$. Khi đó $1/p$ có chu kỳ dài nhất có thể. Những số nguyên tố như vậy được gọi là số nguyên tố chu kỳ đầy đủ. Dưới 200, chúng là 7, 17, 19, 23, 29, 47, 59, 61, 97, 109, 113, 131, 149, 167, 179, 181 và 193. Các số nguyên tố khác có chu kỳ ngắn: $1/11 = 0.0909\ldots$ có chu kỳ 2, $1/37 = 0.027027\ldots$ có chu kỳ 3, và $1/101$ có chu kỳ 4. @fig:ord-decimal-periods vẽ các chu kỳ cho các số nguyên tố dưới 200.

::: figure fig:ord-decimal-periods {fig=t1-ord-decimal-periods width=0.95}
Chu kỳ thập phân của $1/p$ với các số nguyên tố $p < 200$ khác 2 và 5. Mỗi điểm nằm trên hoặc dưới đường $p - 1$, tại một ước của $p - 1$. Mười bảy số nguyên tố chu kỳ đầy đủ (màu cam) nằm trên đường này.
:::

Điều tương tự đúng trong mọi cơ số $b$. Chu kỳ của $1/p$ trong cơ số $b$ là $\operatorname{ord}_p(b)$, và trong cơ số 2, các số nguyên tố chu kỳ đầy đủ là những số nhận 2 làm căn nguyên thủy.

## Giả thuyết Artin

Có vô hạn số nguyên tố chu kỳ đầy đủ không? Trong @fig:ord-decimal-periods, chúng chiếm hơn một phần ba số các số nguyên tố, và trong các số nguyên tố dưới $10^5$, 10 là căn nguyên thủy với 37.7% trong số đó, còn 2 là căn nguyên thủy với 37.6%. Người ta phỏng đoán rằng có vô hạn số như vậy, và cuối mục này nói những gì đã biết.

::: remark rem:ord-artin (Phát biểu của giả thuyết)
Cho $a$ là một số nguyên khác $-1$ và không phải là số chính phương. Khi đó $a$ là căn nguyên thủy modulo vô hạn số nguyên tố.
:::

Hai ngoại lệ là cần thiết. Phần tử khả nghịch $-1$ có cấp nhiều nhất là 2. Một số chính phương $a = b^2$ có $a^{(p-1)/2} = b^{p-1} \equiv 1$ với mọi số nguyên tố lẻ $p \nmid b$, nên cấp của nó nhiều nhất là $(p - 1)/2$. Emil Artin đề xuất **giả thuyết Artin** năm 1927. Ông cũng đưa ra một dự đoán cho tỉ lệ các số nguyên tố nhận $a$ làm căn nguyên thủy. Với $a = 2$ và với $a = 10$, dự đoán của ông là khoảng $0.3739558$, gần với các số đếm ở trên.

Những gì đã biết thì ít hơn, và khó hơn mọi thứ trong cuốn sách này. Năm 1967, Christopher Hooley chứng minh giả thuyết, cùng với tỉ lệ của Artin, với giả thuyết Riemann tổng quát, một khẳng định chưa được chứng minh về các không điểm của những hàm gắn với các trường số [@hooley1967]. Năm 1986, Roger Heath-Brown chứng minh, không dùng giả thiết chưa được chứng minh nào, rằng có nhiều nhất hai số nguyên tố $a$ làm giả thuyết sai [@heathbrown1986]. Vậy ít nhất một trong các số 2, 3 và 5 là căn nguyên thủy modulo vô hạn số nguyên tố. Nhưng với từng số $a$ cụ thể, kể cả 2, tính đến tháng 12 năm 2026 chưa có chứng minh nào đã được bình duyệt. Một bản thảo của OpenAI, đề ngày 4 tháng 10 năm 2026, tuyên bố rằng mỗi số nguyên $a$ khác $-1$ và khác các số chính phương là căn nguyên thủy modulo vô hạn số nguyên tố [@openai2026l]. Bản này không tuyên bố tỉ lệ của Artin. Một bản thảo thứ hai, đề ngày 11 tháng 12 năm 2026, tuyên bố giả thuyết mà Hooley đã dùng [@openai2026da]. Vào lúc viết sách, cả hai bản đều chưa được bình duyệt, và chương này không dùng đến chúng.

::: check chk:ord-decimals
1. Hãy tìm chu kỳ thập phân của $1/21$ và $1/27$ bằng @prop:ord-decimal-period.
2. Vì sao 4 không là căn nguyên thủy modulo bất kỳ số nguyên tố lẻ nào?
3. Hãy tìm các số nguyên tố $p$ sao cho $1/p$ có chu kỳ 5, dùng $10^5 - 1 = 99999 = 9 \cdot 41 \cdot 271$.
:::
