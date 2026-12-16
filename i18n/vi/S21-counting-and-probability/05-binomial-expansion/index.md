---
title: "Định lý nhị thức"
source: content/S21-counting-and-probability/05-binomial-expansion/index.md
source_hash: "a95579c7"
translator: agent
reviewed_by: ""
---

Tính $11^2 = 121$, $11^3 = 1331$ và $11^4 = 14641$. Các chữ số là các số trong các hàng của tam giác Pascal ở Chương 4. Quy luật này có tiếp tục không, để $11^5$ là “1 5 10 10 5 1”? Không thể như vậy, vì 10 không phải là một chữ số. Thực ra $11^5 = 161051$. Tại sao các hàng của tam giác xuất hiện trong các lũy thừa của 11, và tại sao quy luật có vẻ bị phá vỡ ở lũy thừa bậc năm?

::: figure fig:bnt-opening {fig=s21-bnt-opening width=0.9}
Các hàng 0 đến 5 của tam giác Pascal và các lũy thừa $11^0$ đến $11^5$. Đến $11^4$, các chữ số của lũy thừa là các số của hàng. Ở hàng 5, hai số có hai chữ số, và quy luật có vẻ bị phá vỡ.
:::

Câu trả lời nằm trong @fig:bnt-opening và trong một công thức. Viết $11 = 10 + 1$. Khi đó $11^n = (10 + 1)^n$, và định lý nhị thức của chương này cho biết cách khai triển $(a + b)^n$ với mọi số tự nhiên $n$. Các số đứng trước các số hạng là các hệ số nhị thức của Chương 3, tạo thành các hàng của tam giác Pascal. Vậy định lý nối phép đếm của các Chương 1 đến 4 với đại số của S15.

::: note {for=teachers}
@sec:bnt-expand khai triển $(a + b)^n$ với $n$ nhỏ và cho thấy mỗi tích trước khi ta thu gọn các số hạng là một xâu các chữ cái a và b. @sec:bnt-theorem chứng minh định lý nhị thức hai lần: bằng cách đếm các xâu, và bằng quy nạp với quy tắc Pascal. @sec:bnt-terms tìm một số hạng của một khai triển mà không cần các số hạng khác, và dùng các số hạng đầu để ước lượng các lũy thừa như $1.02^{10}$. @sec:bnt-sums thay các giá trị đặc biệt vào định lý và thu được các tổng của hệ số nhị thức, cùng với các chứng minh bằng phép đếm. Các lỗi thường gặp là $(a + b)^n = a^n + b^n$, mất một dấu hoặc mất một lũy thừa trong một số hạng như $(-2x)^3$, và sai lệch một đơn vị khi câu hỏi yêu cầu số hạng thứ tư. Hãy yêu cầu học sinh viết số hạng tổng quát trước mỗi phép tính.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. giải thích bằng các xâu chữ cái tại sao hệ số của $a^{n-k} b^k$ trong $(a + b)^n$ là $\binom{n}{k}$;
2. phát biểu định lý nhị thức và chứng minh nó bằng phép đếm và bằng quy nạp;
3. khai triển đầy đủ một lũy thừa như $(2x - 3)^5$;
4. tìm một số hạng của một khai triển, như hệ số của $x^5$ hay số hạng không chứa $x$;
5. ước lượng một lũy thừa như $1.02^{10}$ bằng các số hạng đầu của một khai triển;
6. tìm các tổng của hệ số nhị thức bằng định lý và bằng một phép đếm.

## Những gì bạn cần

Từ S15, bạn cần biết khai triển các dấu ngoặc và [[square-of-sum|bình phương của một tổng]] $(a + b)^2 = a^2 + 2ab + b^2$, và các quy tắc của lũy thừa. Từ S20, bạn cần [[sigma-notation|ký hiệu sigma]] cho các tổng và [[mathematical-induction>|chứng minh bằng quy nạp]]. Từ @sec:multiplication-principle, bạn cần các [[letter-string|xâu]] chữ cái và số $2^n$ các tập con của một tập có $n$ phần tử. Từ @sec:choosing-subsets, bạn cần các [[binomial-coefficient-school|hệ số nhị thức]] $\binom{n}{k} = \frac{n!}{k!\,(n - k)!}$ và tính đối xứng $\binom{n}{k} = \binom{n}{n - k}$ của chúng. Từ @sec:pascals-triangle, bạn cần quy tắc Pascal (@thm:pas-rule) $\binom{n}{k} = \binom{n - 1}{k - 1} + \binom{n - 1}{k}$.
