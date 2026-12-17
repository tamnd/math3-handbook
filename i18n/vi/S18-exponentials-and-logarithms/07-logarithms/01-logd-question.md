---
title: "Lũy thừa nào cho 10?"
source: content/S18-exponentials-and-logarithms/07-logarithms/01-logd-question.md
source_hash: "2b2838a3"
translator: agent
reviewed_by: ""
---

Ta tìm số $x$ với $2^x = 10$. Có số như vậy không? Có phải chỉ có một số không? Và làm sao tìm các chữ số thập phân của nó? Trong mục này ta trả lời ba câu hỏi đó, với mọi cơ số dương khác 1, bằng các công cụ của Chương 3 và Chương 4.

## Dò theo từng chữ số thập phân

Vì $2^3 = 8 < 10 < 16 = 2^4$, quy tắc thứ tự (@prop:rexp-order-real) cho biết số mũ nằm giữa 3 và 4. Bây giờ hãy thử các số mũ $3.1$, $3.2$, và cứ thế, với máy tính bỏ túi. Ta được $2^{3.3} \approx 9.85 < 10$ và $2^{3.4} \approx 10.56 > 10$, nên số mũ nằm giữa $3.3$ và $3.4$. Thêm một chữ số thập phân nữa: $2^{3.32} \approx 9.987 < 10$ và $2^{3.33} \approx 10.056 > 10$. Bảng dưới đây cho thấy các bước đầu tiên.

| số mũ | lũy thừa dưới | lũy thừa trên |
|---|---|---|
| 3 và 4 | 8 | 16 |
| 3,3 và 3,4 | 9,849 | 10,556 |
| 3,32 và 3,33 | 9,987 | 10,056 |
| 3,321 và 3,322 | 9,9936 | 10,0005 |
| 3,3219 và 3,3220 | 9,99981 | 10,00050 |

Mỗi hàng chốt thêm một chữ số thập phân của số mũ: $x = 3.3219\ldots$ Đây là phép kẹp của Chương 3, chạy theo chiều ngược lại. Ở đó ta biết số mũ và kẹp lũy thừa. Ở đây ta biết lũy thừa và kẹp số mũ. @fig:logd-search cho thấy ba bước đầu tiên.

::: figure fig:logd-search {fig=s18-logd-search width=1}
Phép dò tìm số mũ $x$ với $2^x = 10$. (a) Trên đồ thị của $y = 2^x$, đường thẳng $y = 10$ cắt đường cong giữa $x = 3$ và $x = 4$. (b) Các khoảng số mũ $[3, 4]$, $[3.3, 3.4]$ và $[3.32, 3.33]$, mỗi khoảng nằm trong khoảng trước nó.
:::

## Đúng một nghiệm

Phép dò dùng được với mọi cơ số $b > 1$ và mọi giá trị đích $y > 0$. Chương 4 đã biến một phép dò kiểu này thành một chứng minh. Ở đó khoảng số mũ được chia đôi ở mỗi bước, còn ở đây nó được chia thành mười phần, nhưng lập luận vẫn như vậy.

::: theorem thm:logd-exists (Một số mũ cho mỗi số dương)
Cho $b > 0$ với $b \ne 1$. Nếu $y > 0$, có đúng một số thực $x$ với $b^x = y$. Nếu $y \le 0$, không có số thực $x$ nào với $b^x = y$.
:::

::: proof
Với $y > 0$, đây là @thm:expf-range. Chứng minh của định lý đó kẹp số mũ trong các khoảng lồng nhau, và tính đầy đủ của tập số thực (@rem:rexp-complete) cho một số nằm trong tất cả các khoảng đó. Với $y \le 0$, mọi lũy thừa $b^x$ với $b > 0$ đều dương (@thm:expf-shape khi $b > 1$, và @def:rexp-small-base khi $0 < b < 1$). Vậy không lũy thừa nào bằng $y$.
:::

Trên đồ thị, định lý nói rằng mọi đường thẳng nằm ngang ở phía trên trục $x$ cắt đường cong $y = b^x$ đúng một lần, và một đường thẳng nằm trên trục hoặc ở dưới trục thì không bao giờ cắt đường cong (@fig:expf-hline). Cơ số 1 bị loại ra, vì $1^x = 1$ với mọi $x$. Phương trình $1^x = 1$ nhận mọi số thực làm nghiệm, còn $1^x = 2$ không có nghiệm nào.

## Mỗi bước là một phép so sánh các số tự nhiên

Máy tính bỏ túi cho $2^{3.3} \approx 9.85$. Ta có thể kiểm tra rằng $2^{3.3} < 10$ mà không cần máy tính không? Số mũ $3.3$ là phân số $\frac{33}{10}$, và một số mũ phân số có thể được khử bằng một lũy thừa.

::: proposition prop:logd-compare (So sánh với lũy thừa nguyên)
Cho $b > 0$ và $y > 0$, và cho $p$ và $q$ là các số nguyên với $q \ge 1$. Khi đó $b^{p/q} < y$ khi và chỉ khi $b^p < y^q$. Điều tương tự đúng khi thay $<$ bằng $>$ hoặc $=$.
:::

::: proof
Với các số dương $u$ và $v$, quy tắc “$u < v$ kéo theo $u^q < v^q$” có được bằng cách nhân bất đẳng thức $u < v$ với chính nó $q$ lần. Điều ngược lại cũng đúng: nếu $u \ge v$ thì $u^q \ge v^q$. Vậy $u < v$ khi và chỉ khi $u^q < v^q$, và tương tự với $>$ và $=$. Áp dụng điều này cho $u = b^{p/q}$ và $v = y$. Theo quy tắc lũy thừa của lũy thừa (@thm:rexp-laws), $u^q = b^{(p/q) \cdot q} = b^p$.
:::

::: example ex:logd-compare
(a) Có phải $2^{3.3} < 10$ không? Theo @prop:logd-compare với $p = 33$ và $q = 10$, điều này đúng khi và chỉ khi $2^{33} < 10^{10}$. Vì $2^{33} = 8\,589\,934\,592 < 10\,000\,000\,000$, câu trả lời là có.

(b) Có phải $2^{3.4} > 10$ không? Ở đây $3.4 = \frac{17}{5}$, nên ta so sánh $2^{17} = 131\,072$ với $10^5 = 100\,000$. Lũy thừa của 2 lớn hơn, nên $2^{3.4} > 10$.

Vậy nghiệm của $2^x = 10$ nằm giữa $3.3$ và $3.4$, hoàn toàn không cần máy tính.
:::

::: example ex:logd-whole
Tìm số mũ $x$ trong mỗi trường hợp.

(a) $3^x = 81$. Vì $3^4 = 81$, nghiệm là $x = 4$, và theo @thm:logd-exists đó là nghiệm duy nhất.

(b) $5^x = \frac{1}{25}$. Vì $5^{-2} = \frac{1}{25}$, $x = -2$.

(c) $8^x = 2$. Vì $8^{1/3} = 2$, $x = \frac{1}{3}$.

(d) $2^x = -4$. Phương trình không có nghiệm, vì mọi lũy thừa của 2 đều dương.
:::

::: pitfall pit:logd-negative-power
Một học sinh viết: “$2^x = -4$, nên $x = -2$.” Nhưng $2^{-2} = \frac{1}{4}$, một số dương. Một số mũ âm cho một lũy thừa dương nhỏ, không bao giờ cho một lũy thừa âm. Hãy kiểm tra mọi câu trả lời bằng cách thay nó trở lại vào phương trình.
:::

::: check chk:logd-question
1. Nghiệm của $3^x = 50$ nằm giữa hai số tự nhiên nào? Hãy giải thích.
2. Giải $4^x = 64$, $10^x = 0.01$ và $9^x = 3$.
3. Dùng máy tính bỏ túi để tìm nghiệm của $2^x = 5$ đến một chữ số thập phân.
4. Vì sao phương trình $\left(\frac{1}{3}\right)^x = 0$ không có nghiệm?
:::
