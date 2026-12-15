---
title: "Chỉ có một cách"
source: content/S10-integers-and-rational-numbers/07-prime-factorization/03-only-one-way.md
source_hash: "3eceadfd"
translator: agent
reviewed_by: ""
---

Cây của Ana và cây của Ben cho 360 trong @fig:prm-opening tách số đó theo những cách khác nhau. Nhưng cả hai đều kết thúc với cùng các số nguyên tố. Hãy thử một cách thứ ba: $360 = 2 \times 180 = 2 \times 12 \times 15 = 2 \times (2 \times 2 \times 3) \times (3 \times 5)$. Một lần nữa các số nguyên tố là 2, 2, 2, 3, 3 và 5. Có phải lúc nào cũng như vậy không? Chứng minh dùng một sự kiện về số nguyên tố. Ta phát biểu nó ở đây và kiểm tra nó trên các ví dụ. Một chứng minh đầy đủ có trong một cuốn sách sau.

::: proposition prop:prm-euclid (Một số nguyên tố chia hết một tích)
Nếu một số nguyên tố $p$ chia hết một tích $a \times b$ của các số tự nhiên, thì $p$ chia hết $a$ hoặc $p$ chia hết $b$.
:::

Chẳng hạn, 3 chia hết $4 \times 15 = 60$, và 3 chia hết 15. Và 7 chia hết $6 \times 14 = 84$, và 7 chia hết 14. Với một số không phải là số nguyên tố, sự kiện này có thể sai: 6 chia hết $4 \times 9 = 36$, nhưng 6 không chia hết 4 và không chia hết 9.

::: theorem thm:prm-fundamental (Định lý cơ bản của số học)
Mọi số tự nhiên lớn hơn 1 đều là tích của các số nguyên tố theo đúng một cách, nếu ta không kể thứ tự của các thừa số.
:::

@prop:prm-tree-ends cho thấy có ít nhất một cách. Phần khó là “đúng một cách”, và @prop:prm-euclid cho ta phần đó.

::: proof
Giả sử một số có hai danh sách các số nguyên tố, mỗi danh sách có tích bằng số đó. Lấy một số nguyên tố $p$ từ danh sách thứ nhất. Nó chia hết số đó, nên nó chia hết tích của danh sách thứ hai. Dùng @prop:prm-euclid lặp lại nhiều lần: $p$ chia hết một trong các số nguyên tố của danh sách thứ hai. Một số nguyên tố không có ước nào ngoài 1 và chính nó, nên số nguyên tố đó là $p$. Gạch bỏ $p$ một lần trong mỗi danh sách. Hai danh sách ngắn hơn vẫn có tích bằng nhau. Lặp lại cho đến khi danh sách thứ nhất hết. Khi đó tích của danh sách thứ hai bằng 1, nên danh sách thứ hai cũng hết. Vậy hai danh sách có cùng các số nguyên tố, mỗi số xuất hiện cùng số lần.
:::

## Một thế giới mà ở đó điều này sai

Định lý này có hiển nhiên không? Hãy nhìn một thế giới có ít số hơn. Chỉ lấy các số 1, 4, 7, 10, 13, 16, ..., các số lớn hơn một bội của 3 đúng 1 đơn vị. Tích của hai số như vậy lại là một số như vậy: chẳng hạn, $4 \times 7 = 28$. Gọi một số trong thế giới này là một “số nguyên tố thế giới” nếu nó lớn hơn 1 và không phải là tích của hai số nhỏ hơn trong thế giới. Khi đó 4, 10 và 25 là các số nguyên tố thế giới. Không có hai số nào của thế giới, cả hai đều lớn hơn 1, có tích bằng 4, 10 hay 25. @fig:prm-world cho thấy phần đầu của thế giới này.

::: figure fig:prm-world {fig=s10-prm-world width=0.85}
Trong thế giới 1, 4, 7, 10, 13, ..., các số được khoanh tròn không tách được. Số 100 tách được thành $4 \times 25$ và thành $10 \times 10$: hai tích khác nhau của các số nguyên tố thế giới.
:::

Bây giờ hãy nhìn 100. Nó ở trong thế giới, vì $100 = 3 \times 33 + 1$. Và $100 = 4 \times 25 = 10 \times 10$. Đây là hai cách khác nhau để viết 100 thành tích của các số nguyên tố thế giới, như trong @fig:prm-world. Vậy trong thế giới này, định lý sai. Số nguyên tố thế giới 10 chia hết $4 \times 25$ trong thế giới, nhưng 10 không chia hết 4 và cũng không chia hết 25. Vậy @prop:prm-euclid cũng sai trong thế giới này. Định lý đúng với các số tự nhiên nhờ một tính chất mà thế giới này không có.

::: example ex:prm-one-way (Dùng tính chất chỉ có một cách)
1. $2^4 \times 3$ và $3^2 \times 5$ là hai số khác nhau, vì chúng có phân tích ra thừa số nguyên tố khác nhau. Kiểm tra: 48 và 45.
2. Không lũy thừa nào của 3 là số chẵn. Nếu 2 chia hết $3^5$, thì phân tích ra thừa số nguyên tố của $3^5$ sẽ có một số 2. Nhưng phân tích ra thừa số nguyên tố duy nhất của nó là $3 \times 3 \times 3 \times 3 \times 3$.
3. 7 không chia hết $2^{10}$, vì 7 không có trong phân tích ra thừa số nguyên tố $2^{10}$.
4. $15$ chia hết $2 \times 3^2 \times 5$, vì $3 \times 5$ là một phần của phân tích. Thương là $2 \times 3 = 6$.
:::

::: example ex:prm-one-way-non (Một ví dụ sai: vì sao 1 không phải là số nguyên tố)
Giả sử ta gọi 1 là số nguyên tố. Khi đó $6 = 2 \times 3 = 1 \times 2 \times 3 = 1 \times 1 \times 2 \times 3$, và 6 sẽ có nhiều phân tích ra thừa số nguyên tố. Định lý sẽ sai. Đây là một lý do tốt để không gọi 1 là số nguyên tố.
:::

## Cách làm: một số có chia hết số kia không?

::: example ex:prm-method-divide (30 có chia hết số này không?)
Hãy xét xem 30 có chia hết $n = 2^3 \times 3^2 \times 7$ không.

Bước 1. Phân tích 30 ra thừa số nguyên tố: $30 = 2 \times 3 \times 5$.

Bước 2. Tìm từng số nguyên tố của 30 trong phân tích của $n$. Các số nguyên tố 2 và 3 có ở đó, nhưng 5 thì không.

Bước 3. Nếu 30 chia hết $n$, thì $n = 30 \times m$, và phân tích của $n$ sẽ có một số 5. Theo @thm:prm-fundamental, nó không có.

Bước 4. Vậy 30 không chia hết $n$. Kiểm tra: $n = 504$, và $504 \div 30 = 16.8$, không phải là số tự nhiên.
:::

::: pitfall pit:prm-order (Đổi thứ tự không tạo ra phân tích mới)
$2 \times 3 \times 2$ và $2^2 \times 3$ là cùng một phân tích của 12, theo thứ tự khác nhau. “Đúng một cách” có nghĩa là cùng các số nguyên tố, mỗi số xuất hiện cùng số lần. Nó không có nghĩa là cùng thứ tự hay cùng một cây.
:::

::: check chk:prm-only-one-way
1. Viết 180 thành tích của các số nguyên tố bằng hai cây khác nhau. Kiểm tra rằng các số nguyên tố là như nhau.
2. $2^5 \times 3$ có thể bằng $2^3 \times 7$ không? Giải thích mà không nhân.
3. 14 có chia hết $2^2 \times 5 \times 7$ không? 21 có chia hết số đó không?
4. Trong thế giới 1, 4, 7, 10, ..., 16 có phải là số nguyên tố thế giới không? 28 thì sao?
:::
