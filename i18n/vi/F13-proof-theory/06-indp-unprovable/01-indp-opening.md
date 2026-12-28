---
title: "Một dãy không vội vàng"
source: content/F13-proof-theory/06-indp-unprovable/01-indp-opening.md
source_hash: "371f465a"
translator: agent
reviewed_by: ""
---

Một số dương có thể được viết thành một tổng các lũy thừa trong đó không có số nào khác ngoài 1 và 2. Ta viết số ấy trong cơ số 2, rồi viết các số mũ trong cơ số 2, rồi đến các số mũ của các số mũ, và cứ thế tiếp tục. Với 100, ta được
$$ 100 = 2^6 + 2^5 + 2^2 = 2^{2^2 + 2} + 2^{2^2 + 1} + 2^2 . $$
Đây là *biểu diễn di truyền* trong cơ số 2. Trong cơ số 3, các hệ số 1 và 2 được phép dùng, và trong cơ số $b$ là các hệ số $1, \dots, b - 1$. Vậy $26 = 3^2 \cdot 2 + 3 \cdot 2 + 2$. @fig:indp-hereditary cho thấy biểu diễn của 100 dưới dạng một cây.

::: figure fig:indp-hereditary {fig=f13-indp-hereditary width=0.95}
Số 100 dưới dạng một cây. Mỗi nút ứng với một tổng các lũy thừa, và các con của nút là các số mũ. Với cơ số là 2, cây này là số 100. Với cơ số là $\omega$, cũng cây ấy là số thứ tự $\omega^{\omega^\omega + \omega} + \omega^{\omega^\omega + 1} + \omega^\omega$.
:::

Hãy nhớ lại từ @eq:oar-bump hai việc mà F3 làm với một biểu diễn như vậy. *Phép nâng cơ số* cho $B_b(m)$, là số có được khi ta viết $m$ trong cơ số di truyền $b$ rồi thay mỗi $b$ bằng $b + 1$. Còn $o_b(m)$ là số thứ tự có được khi ta thay mỗi $b$ bằng $\omega$. Vậy $B_2(4) = 3^3 = 27$ và $o_2(4) = \omega^\omega$. Hình trên cho thấy $o_2(100)$.

## Quy tắc

*Dãy Goodstein* bắt đầu từ $m$ có số hạng đầu là $m$ trong cơ số 2 (@def:oar-goodstein). Trong mỗi bước, cơ số $b$ trở thành $b + 1$, ta nâng cơ số của số đang có, rồi trừ đi 1. Khi số ấy là 0 thì dãy đã kết thúc.

::: example ex:indp-from-three (Dãy bắt đầu từ 3)
Ta có $3 = 2 + 1$ trong cơ số 2. Phép nâng cơ số cho $3 + 1 = 4$, và trừ đi 1 ta được 3. Trong cơ số 3, số 3 là $3^1$. Phép nâng cơ số biến nó thành 4, và trừ đi 1 ta lại được 3. Trong cơ số 4, số 3 là một chữ số, và phép nâng cơ số không làm gì với các chữ số.

| Cơ số | Số | Số thứ tự |
| --- | --- | --- |
| 2 | $3 = 2 + 1$ | $\omega + 1$ |
| 3 | $3 = 3$ | $\omega$ |
| 4 | $3$ | $3$ |
| 5 | $2$ | $2$ |
| 6 | $1$ | $1$ |
| 7 | $0$ | $0$ |

Dãy kết thúc ở cơ số 7. Nó đã đi 5 bước, vì mỗi bước cộng 1 vào cơ số và cơ số đầu tiên là 2.
:::

Với mỗi dãy kết thúc, ta phân biệt hai số. *Cơ số cuối* là cơ số của số hạng đầu tiên bằng 0. *Số bước* là cơ số cuối trừ đi 2. Khi bắt đầu từ 3, cơ số cuối là 7 và số bước là 5. Cũng theo cách ấy, bạn tìm được các cơ số cuối 3 và 5 cho các số bắt đầu 1 và 2, với 1 và 3 bước. Với số bắt đầu 0 thì không có gì phải làm: cơ số cuối là 2.

Bây giờ hãy bắt đầu từ 4.

| Cơ số | Số | Viết trong cơ số này | Số thứ tự |
| --- | --- | --- | --- |
| 2 | 4 | $2^2$ | $\omega^\omega$ |
| 3 | 26 | $3^2 \cdot 2 + 3 \cdot 2 + 2$ | $\omega^2 \cdot 2 + \omega \cdot 2 + 2$ |
| 4 | 41 | $4^2 \cdot 2 + 4 \cdot 2 + 1$ | $\omega^2 \cdot 2 + \omega \cdot 2 + 1$ |
| 5 | 60 | $5^2 \cdot 2 + 5 \cdot 2$ | $\omega^2 \cdot 2 + \omega \cdot 2$ |
| 6 | 83 | $6^2 \cdot 2 + 6 + 5$ | $\omega^2 \cdot 2 + \omega + 5$ |
| 7 | 109 | $7^2 \cdot 2 + 7 + 4$ | $\omega^2 \cdot 2 + \omega + 4$ |
| 8 | 139 | $8^2 \cdot 2 + 8 + 3$ | $\omega^2 \cdot 2 + \omega + 3$ |
| 9 | 173 | $9^2 \cdot 2 + 9 + 2$ | $\omega^2 \cdot 2 + \omega + 2$ |
| 10 | 211 | $10^2 \cdot 2 + 10 + 1$ | $\omega^2 \cdot 2 + \omega + 1$ |

Các số tăng ở từng bước trong bảng này, và chúng còn tiếp tục tăng. Hãy nhìn cột thứ ba. Phần lớn $b^2 \cdot 2$ tăng theo cơ số, còn việc trừ đi 1 chỉ lấy đi một chút ở đầu nhỏ. Cột cuối cùng kể một câu chuyện khác. Ở đó cơ số không có ảnh hưởng gì, vì $\omega$ đứng vào chỗ của nó, và điều duy nhất mà một bước làm là trừ. Các số thứ tự giảm.

Đây là toàn bộ chứng minh rằng mỗi dãy đều kết thúc. Theo @lem:oar-hereditary, phép nâng cơ số không thay đổi số thứ tự, và trong cùng một cơ số, số nhỏ hơn có số thứ tự nhỏ hơn. Vậy các số thứ tự của các số hạng giảm ngặt, và các số thứ tự không thể giảm mãi mãi (@thm:oar-goodstein).

## “Mãi mãi” là bao lâu?

Khi nào thì dãy bắt đầu từ 4 kết thúc? Máy tính có thể cho ta biết, nếu ta hỏi về các số thứ tự chứ không hỏi về các số. Số thứ tự $\omega^2 \cdot 2 + \omega$ xuất hiện ở cơ số 11, còn $\omega^2 \cdot 2$ xuất hiện ở cơ số 23. Khi đó một trong hai số hạng bình phương bị tách nhỏ ra. Số thứ tự là $\omega^2$ ở cơ số
$$ 402\,653\,183 = 3 \cdot 2^{27} - 1 , $$
và cơ số cuối là
$$ 3 \cdot 2^{402\,653\,211} - 1 . $$ {#eq:indp-last-base-four}
Số này có $121\,210\,695$ chữ số. Bạn đã gặp nó rồi: đó là giá trị $F_3(2)$ của hệ thống phân cấp tăng nhanh, trong @eq:ptot-f3-of-2. Số 402 653 183 là $F_2(F_2(2))$. Đây không thể là một sự tình cờ, và mục tiếp theo giải thích điều đó.

Chứng minh bằng các số thứ tự không hé lộ gì về những số như vậy. Nó nói rằng dãy kết thúc, và không nói gì về thời gian. Một bạn đọc chỉ tin vào các đối tượng hữu hạn có thể hỏi liệu có làm được chứng minh ấy chỉ bằng các số hay không. Đó là một câu hỏi chính xác, vì ta biết một lý thuyết về các đối tượng hữu hạn: số học Peano. Còn lại ba câu hỏi.

- Cơ số cuối là gì, xét như một hàm của số bắt đầu?
- Lý thuyết $\mathsf{PA}$ có chứng minh rằng dãy bắt đầu từ 4 kết thúc không? Dãy bắt đầu từ 100 thì sao? Còn dãy bắt đầu từ mỗi $m$?
- Đây là một điều lạ của riêng một dãy kỳ quặc, hay các mệnh đề khác cũng có biểu hiện như vậy?

::: check chk:indp-opening

1. Tính dãy Goodstein bắt đầu từ 2 cùng với tất cả các cơ số và các số thứ tự của nó.
2. Biểu diễn di truyền của 19 trong cơ số 2 và trong cơ số 3 là gì?
3. Ở cơ số 10, dãy bắt đầu từ 4 có số hạng 211. Tính hai số hạng tiếp theo.
4. Dãy bắt đầu từ $m$ kết thúc sau 1000 bước. Cơ số cuối của nó là gì?
:::
