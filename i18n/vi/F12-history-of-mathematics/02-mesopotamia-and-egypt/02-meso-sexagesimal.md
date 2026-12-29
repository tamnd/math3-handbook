---
title: Các số trong cơ số 60
source: content/F12-history-of-mathematics/02-mesopotamia-and-egypt/02-meso-sexagesimal.md
source_hash: "a69d82da"
translator: agent
reviewed_by: ""
---

Những người chép thời Babylon cổ viết các chữ số từ 1 đến 59 bằng hai dấu: một nêm đứng cho hàng đơn vị và một móc góc cho hàng chục [@hoyrup2017, p. 14]. Một số là một dãy các chữ số như vậy, và mỗi vị trí có giá trị gấp sáu mươi lần vị trí ở bên phải nó.

::: definition def:meso-sexagesimal (Cách ghi số theo vị trí cơ số 60) {lean="none: a way of writing numbers, not a statement"}
Trong **cách ghi số theo vị trí cơ số 60**, ta viết $d_k, \dots, d_0; e_1, \dots, e_m$, với các chữ số là những số nguyên từ 0 đến 59, để chỉ số $\sum_{i=0}^{k} d_i 60^i + \sum_{j=1}^{m} e_j 60^{-j}$. Dấu chấm phẩy đứng sau vị trí hàng đơn vị, và dấu phẩy ngăn cách các vị trí.
:::

Vậy $1;24,51,10 = 1 + 24/60 + 51/60^2 + 10/60^3$ và $14,30 = 870$. Dấu chấm phẩy và các dấu phẩy là của chúng tôi. Một tấm đất sét không cho thấy chỗ kết thúc của phần nguyên, nên các chữ số 45 có thể có nghĩa là $45$, $45/60$ hoặc $45 \cdot 60$ [@hoyrup2017, p. 14]. Robson nói thêm rằng hệ này không thể biểu thị bất kỳ loại số không nào [@robson2001, p. 174]. Khi chép các chữ số mà không quyết định độ lớn của chúng, chúng tôi ngăn cách chúng bằng dấu cách, như trong 1 24 51 10. Høyrup viết 45′ cho $45/60$ và 14‵30 cho $14 \cdot 60 + 30$ (p. 14).

## Số nghịch đảo và số chính quy

Với những người chép, phép chia không phải là một phép toán riêng. Để chia 30 cho 4, họ đọc trong một bảng rằng số nghịch đảo của 4 là 15′, rồi nhân 15′ với 30 [@hoyrup2017, p. 20]. Một **bảng nghịch đảo** liệt kê các số $n$ cùng với các chữ số của $1/n$. Bảng chuẩn thời Babylon cổ bắt đầu bằng hai phần ba và một nửa của 1, rồi cho số nghịch đảo của 29 số chính quy từ 3 đến 1 21 (p. 21). Một nửa là số nghịch đảo của 2, nên bảng phủ 30 số chính quy từ 2 đến 1 21.

::: definition def:meso-regular (Số chính quy) {lean="none: the theorem below carries the content"}
Một số nguyên dương $n$ là một **số chính quy (cơ số 60)** nếu các ước nguyên tố duy nhất của nó là 2, 3 và 5, tức là $n = 2^a 3^b 5^c$ với các số nguyên $a, b, c \ge 0$.
:::

@fig:meso-reciprocals cho thấy các số chính quy đến 60 cùng với số vị trí của số nghịch đảo của chúng, mà định lý tiếp theo cho ta.

::: theorem thm:meso-regular (Số nghịch đảo hữu hạn trong cơ số 60) {lean="none: a short fact of elementary number theory"}
Cho $n \ge 1$ là một số nguyên. Số $1/n$ có khai triển cơ số 60 hữu hạn khi và chỉ khi $n$ chính quy. Nếu $n = 2^a 3^b 5^c$, thì số vị trí ít nhất sau dấu chấm phẩy là
$$ k = \max\left( \lceil a/2 \rceil, b, c \right). $$ {#eq:meso-places}
:::

::: proof
Trước hết, $1/n = 0;e_1, \dots, e_j$ với các chữ số nào đó khi và chỉ khi $60^j/n$ là một số nguyên. Nếu $1/n = 0;e_1, \dots, e_j$, thì $60^j/n = e_1 60^{j-1} + \dots + e_j$ là một số nguyên. Ngược lại, cho $M = 60^j/n$ là một số nguyên và $n \ge 2$. Khi đó $M < 60^j$, nên $M = e_1 60^{j-1} + \dots + e_j$ với các chữ số $e_i$, và $1/n = 0;e_1, \dots, e_j$. Với $n = 1$, lấy $j = 0$.

Bây giờ $60^j = 2^{2j} 3^j 5^j$. Cho một số nguyên tố $p$ khác 2, 3 và 5 chia hết $n$. Nếu $n$ chia hết $60^j$, thì theo @thm:euclid-lemma, $p$ sẽ chia hết 2, 3 hoặc 5, điều này sai. Vậy $1/n$ không có khai triển hữu hạn. Nếu $n = 2^a 3^b 5^c$, thì theo tính duy nhất của phân tích ra thừa số nguyên tố (@thm:fundamental-theorem-arithmetic), $n$ chia hết $60^j$ khi và chỉ khi $a \le 2j$, $b \le j$ và $c \le j$. Số $j$ nhỏ nhất như vậy là số $k$ của @eq:meso-places.
:::

::: figure fig:meso-reciprocals {fig=f12-meso-reciprocals width=0.95}
26 số chính quy từ 1 đến 60. Chiều cao của mỗi cột là số vị trí của số nghịch đảo, theo @eq:meso-places. Các chỗ trống là những số có một ước nguyên tố khác.
:::

Vậy có 26 số chính quy từ 1 đến 60, nhưng một bảng bắt đầu từ 2 chỉ có 25 số trong chúng tính đến 60.

::: example ex:meso-seven (7 không có số nghịch đảo hữu hạn)
Theo @thm:meso-regular, $1/7$ không có khai triển hữu hạn. Chu kỳ đến từ một tích: $8,34,17 = 30857$ và $7 \cdot 30857 = 215999 = 60^3 - 1$. Vậy $1/7 = 30857/(60^3 - 1) = 0;8,34,17,8,34,17,\dots$, với khối chữ số lặp lại mãi mãi. Høyrup tường thuật rằng các bài toán có những số chia như vậy được dựng ngược từ những kết quả đã biết, nên các phép chia cho kết quả chính xác (p. 21).
:::

## Phương pháp thừa số

Một số chính quy không có trong bảng thì tách được thành các thừa số có trong bảng, và $1/(uv) = (1/u)(1/v)$. Robson mô tả kỹ thuật này từ tấm đất sét Str 366 ở Uruk [@robson2001, pp. 193-194].

::: example ex:meso-factors (Số nghịch đảo của 2 05)
Ta muốn tìm $1/2\,05$, trong đó $2\,05 = 125$. Bảng cho $1/5 = 0;12$. Khi đó $2\,05 \cdot 0;12 = 25$, và bảng cho $1/25 = 0;2,24$. Vậy $1/2\,05 = 0;12 \cdot 0;2,24 = 1728/60^3 = 0;0,28,48$, vì $1728 = 28 \cdot 60 + 48$. Phép kiểm tra là một tích các số nguyên: $2\,05 \cdot 28\,48 = 125 \cdot 1728 = 1\,00\,00\,00$. Ba vị trí phù hợp với @eq:meso-places cho $125 = 5^3$.
:::

::: check chk:meso-sexagesimal

1. Viết $1;30$ và $0;0,30$ dưới dạng phân số. Vì sao các chữ số 1 30 trên một tấm đất sét có thể chỉ số nào trong hai số đó cũng được?
2. Dùng @eq:meso-places để tìm số vị trí của $1/45$, rồi tìm $1/45$.
3. Tìm $1/1\,04$ bằng thừa số, với $1\,04 = 4 \cdot 16$.
:::
