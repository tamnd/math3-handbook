---
title: "Định lý Bézout và định lý về nghiệm và nhân tử"
source: content/S17-functions-and-graphs/08-remainder-factor/index.md
source_hash: "e61d18cc"
translator: agent
reviewed_by: ""
---

Hãy chia đa thức
$$ p(x) = x^3 - 4x^2 + x + 6 $$
cho $x$, cho $x - 1$ và cho $x - 4$. Phép chia dài hay sơ đồ Horner của Chương 7 cho các dư 6, 4 và 10. Bây giờ hãy tính các giá trị của $p$ tại 0, 1 và 4:
$$ p(0) = 6, \qquad p(1) = 1 - 4 + 1 + 6 = 4, \qquad p(4) = 64 - 64 + 4 + 6 = 10. $$
Đó là cùng những số ấy. Trong @fig:rft-opening, mỗi dư là một độ cao trên đồ thị của $p$. Tại $-1$, 2 và 3 độ cao bằng 0, và ở đó phép chia không để lại gì: $x + 1$, $x - 2$ và $x - 3$ là các nhân tử của $p$.

::: figure fig:rft-opening {fig=s17-rft-opening width=1}
Đồ thị của $y = x^3 - 4x^2 + x + 6$. Dư của phép chia cho $x - a$ là độ cao của đồ thị ứng với $a$: 6 ứng với 0, 4 ứng với 1 và 10 ứng với 4. Ứng với các nghiệm $-1$, 2 và 3 độ cao bằng 0, và phép chia không có dư.
:::

Đây không phải là một sự trùng hợp. Trong chương này ta chứng minh rằng dư của $p$ khi chia cho $x - a$ luôn là $p(a)$. Với sự kiện này, ta có thể tìm một dư mà không cần làm phép chia. Chẳng hạn, dư của $x^{100} - 2x^{51} + 3$ khi chia cho $x - 1$ là $1 - 2 + 3 = 2$. Từ cùng sự kiện đó ta có định lý về nghiệm và nhân tử: $x - a$ là một nhân tử của $p$ khi và chỉ khi $a$ là một nghiệm. Sau đó ta chứng minh rằng một đa thức bậc $n$ có nhiều nhất $n$ nghiệm, và hai đa thức bằng nhau tại đủ nhiều số thì bằng nhau. Cuối cùng ta tìm đa thức có bậc nhỏ nhất đi qua các điểm cho trước.

::: note {for=teachers}
Chương này biến định lý về phép chia của Chương 7 thành các sự kiện về nghiệm và giá trị. Các kết quả chính là định lý Bézout (@thm:rft-remainder), định lý về nghiệm và nhân tử (@thm:rft-factor) và chặn trên của số nghiệm (@thm:rft-at-most-n). Mục 4 chứng minh định lý về hằng đẳng thức (@thm:rft-identity), mà S15, Chương 3 đã phát biểu nhưng không chứng minh tổng quát. Mục 5 xây dựng đa thức nội suy ở dạng Lagrange. Các lỗi thường gặp là dấu của $a$ trong $x - a$ (@pit:rft-sign, @pit:rft-root-sign) và niềm tin rằng một quy luật của các giá trị xác định giá trị tiếp theo (@pit:rft-next-term).
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tìm dư của một đa thức khi chia cho $x - a$ hay cho $ax - b$ mà không làm phép chia, và dùng nó để tìm các hệ số chưa biết;
2. phát biểu và chứng minh định lý về nghiệm và nhân tử, và dùng nó để phân tích đa thức thành nhân tử khi bạn biết một số nghiệm;
3. chứng minh rằng một đa thức bậc $n$ có nhiều nhất $n$ nghiệm, và một đường thẳng nằm ngang cắt đồ thị của nó nhiều nhất $n$ lần;
4. chứng minh rằng hai đa thức có bậc nhiều nhất là $n$ bằng nhau tại $n + 1$ số thì có cùng các hệ số, và tìm các hệ số chưa biết bằng cách so sánh;
5. tìm đa thức có bậc nhỏ nhất đi qua các điểm cho trước, và giải thích vì sao một danh sách các giá trị không xác định giá trị tiếp theo.

## Kiến thức cần có

Bạn cần [[polynomial|đa thức]] của S15, Chương 3, cùng với [[polynomial-degree|bậc]] và [[leading-coefficient|hệ số cao nhất]]. Các chứng minh dùng hai sự kiện từ đó: bậc của một tổng (@prop:poly-degree-sum) và bậc của một tích (@prop:poly-degree-product). Bạn cần [[root-of-polynomial|nghiệm]] của một đa thức và tính chất tích bằng không của S15, Chương 6 (@thm:zp-zero-product). Từ Chương 7, bạn cần định lý về phép chia (@thm:pdiv-division) và sơ đồ Horner (@thm:pdiv-synthetic).
