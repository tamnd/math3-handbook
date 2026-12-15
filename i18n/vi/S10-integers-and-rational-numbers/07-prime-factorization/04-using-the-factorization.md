---
title: "Dùng phân tích ra thừa số nguyên tố"
source: content/S10-integers-and-rational-numbers/07-prime-factorization/04-using-the-factorization.md
source_hash: "8a5fe34b"
translator: agent
reviewed_by: ""
---

Một thầy giáo muốn xếp 72 chiếc ghế thành các hàng bằng nhau. Có bao nhiêu số hàng khác nhau có thể xếp được? Mỗi số hàng có thể xếp là một ước của 72. Ta có thể thử mọi số từ 1 đến 72. [[factorization-into-primes|Phân tích ra thừa số nguyên tố]] cho một cách nhanh hơn. Vì $72 = 2^3 \times 3^2$, mọi ước của 72 đều là tích của một số trong các số nguyên tố này.

::: proposition prop:prm-divisors (Các ước suy ra từ phân tích)
Cho $n$ là một số tự nhiên lớn hơn 1. Một số tự nhiên $d$ chia hết $n$ khi và chỉ khi mọi số nguyên tố của $d$ đều là số nguyên tố của $n$, và mỗi số nguyên tố có mặt trong $d$ không nhiều lần hơn trong $n$.
:::

::: proof
Giả sử $d$ chia hết $n$, tức là $n = d \times e$. Đặt phân tích ra thừa số nguyên tố của $d$ cạnh phân tích ra thừa số nguyên tố của $e$. Gộp lại, chúng cho một tích các số nguyên tố bằng $n$. Theo @thm:prm-fundamental, đây là phân tích ra thừa số nguyên tố của $n$. Vậy mọi số nguyên tố của $d$ đều có trong phân tích của $n$, với số lần ít nhất bằng số lần trong $d$. Ngược lại, giả sử các số nguyên tố của $d$ là một phần của các số nguyên tố của $n$. Gọi $e$ là tích của các số nguyên tố của $n$ còn lại. Khi đó $d \times e = n$, nên $d$ chia hết $n$.
:::

Vậy một ước của $72 = 2^3 \times 3^2$ có dạng $2^i \times 3^j$, trong đó $i$ là 0, 1, 2 hoặc 3, và $j$ là 0, 1 hoặc 2. Ở đây $2^0$ và $3^0$ có nghĩa là 1: số nguyên tố đó không được dùng. @fig:prm-divisors cho thấy tất cả các ước trong một bảng. Có $4 \times 3 = 12$ ước, nên thầy giáo có 12 cách chọn.

::: figure fig:prm-divisors {fig=s10-prm-divisors width=0.4}
Các ước của $72 = 2^3 \times 3^2$. Mỗi hàng dùng một lũy thừa của 2, mỗi cột dùng một lũy thừa của 3, và mỗi ô là tích của chúng.
:::

::: proposition prop:prm-count (Số các ước)
Nếu $n = p^a \times q^b$ với hai số nguyên tố khác nhau $p$ và $q$, thì $n$ có $(a + 1) \times (b + 1)$ ước. Quy tắc này cũng đúng khi có nhiều số nguyên tố hơn: cộng 1 vào mỗi số mũ, rồi nhân lại.
:::

::: proof
Theo @prop:prm-divisors, một ước dùng số nguyên tố $p$ một số lần từ 0 đến $a$. Đó là $a + 1$ cách chọn. Tương tự, nó có $b + 1$ cách chọn cho $q$. Mỗi cặp cách chọn cho một ước, và các cặp khác nhau cho các ước khác nhau, theo @thm:prm-fundamental. Vậy có $(a + 1) \times (b + 1)$ ước.
:::

## Số chính phương

Một số chính phương là một số tự nhiên bằng $m \times m$ với một số tự nhiên $m$ nào đó, chẳng hạn $36 = 6 \times 6$. Hãy nhìn các phân tích ra thừa số nguyên tố: $36 = 2^2 \times 3^2$ và $144 = 2^4 \times 3^2$. Tất cả các số mũ đều chẵn.

::: proposition prop:prm-square (Số chính phương có các số mũ chẵn)
Một số tự nhiên lớn hơn 1 là số chính phương khi và chỉ khi mọi số mũ trong phân tích ra thừa số nguyên tố của nó đều chẵn.
:::

::: proof
Nếu $n = m \times m$, thì phân tích ra thừa số nguyên tố của $n$ là phân tích của $m$ viết hai lần. Vậy mỗi số nguyên tố có mặt một số chẵn lần. Ngược lại, nếu mọi số mũ của $n$ đều chẵn, hãy đưa một nửa số lần của mỗi số nguyên tố vào $m$. Khi đó $m \times m = n$.
:::

::: example ex:prm-divisors (Các ước và số chính phương)
1. $60 = 2^2 \times 3 \times 5$ có $3 \times 2 \times 2 = 12$ ước.
2. $2^5 = 32$ có 6 ước: 1, 2, 4, 8, 16 và 32.
3. $900 = 2^2 \times 3^2 \times 5^2$ là số chính phương: $900 = 30 \times 30$.
4. $72 = 2^3 \times 3^2$ không phải là số chính phương, vì số mũ 3 là số lẻ. Nhưng $2 \times 72 = 144 = 12 \times 12$ là số chính phương.
5. Một số nguyên tố có đúng 2 ước. Số mũ của nó là 1, và $1 + 1 = 2$.
:::

::: example ex:prm-divisors-non (Một ví dụ sai)
Ben đếm số ước của $72 = 2^3 \times 3^2$ là $3 \times 2 = 6$. Bạn ấy nhân các số mũ. Nhưng số mũ của 2 trong một ước cũng có thể là 0, nên có 4 cách chọn, không phải 3. Số đúng là $(3 + 1) \times (2 + 1) = 12$.
:::

## Cách làm: đếm các ước

::: example ex:prm-method-count (Các ước của 360)
360 có bao nhiêu ước? Những ước nào là số chính phương?

Bước 1. Phân tích ra thừa số nguyên tố: $360 = 2^3 \times 3^2 \times 5$.

Bước 2. Cộng 1 vào mỗi số mũ: $3 + 1 = 4$, $2 + 1 = 3$, và $1 + 1 = 2$.

Bước 3. Nhân lại: $4 \times 3 \times 2 = 24$. Vậy 360 có 24 ước.

Bước 4. Một ước là số chính phương cần các số mũ chẵn: $2^0$ hoặc $2^2$, rồi $3^0$ hoặc $3^2$, rồi $5^0$. Điều này cho $2 \times 2 \times 1 = 4$ ước là số chính phương: 1, 4, 9 và 36.
:::

::: pitfall pit:prm-plus-one (Nhớ số mũ 0)
Mỗi số nguyên tố cũng có thể vắng mặt trong một ước. Đó là lý do bạn cộng 1 vào mỗi số mũ trước khi nhân. Hãy kiểm tra trên một số nhỏ: $4 = 2^2$ có 3 ước là 1, 2 và 4, không phải 2 ước.
:::

::: check chk:prm-using-the-factorization
1. Liệt kê tất cả các ước của $2^2 \times 7 = 28$.
2. $2^4 \times 3^3$ có bao nhiêu ước?
3. $2^6 \times 5^2$ có phải là số chính phương không? Nếu có, nó là bình phương của số nào?
4. Tìm số tự nhiên nhỏ nhất mà khi nhân với $2 \times 3^2 \times 5$ thì được một số chính phương.
:::
