---
title: "Số dư và tổng"
source: content/D11-olympiad-combinatorics/05-pigeonhole-arguments/04-php-remainders.md
source_hash: "510cdf42"
translator: agent
reviewed_by: ""
---

Số dư là những chiếc hộp thông dụng nhất trong các bài toán Olympic. Có đúng $n$ số dư theo môđun $n$, và hai số nguyên trong cùng một hộp khác nhau một bội của $n$. D1 đã dùng chúng để tìm một khối các số hạng liên tiếp có tổng chia hết cho $n$, trong một danh sách bất kỳ gồm $n$ số nguyên (@prop:pig-block-sum). Các đối tượng ở đó là $n + 1$ tổng $0, a_1, a_1 + a_2, \dots, a_1 + \dots + a_n$, trong $n$ hộp. Hai tổng có cùng số dư khác nhau một tổng khối chia hết cho $n$.

Vậy trong $n$ số nguyên bất kỳ, có một tập khác rỗng nào đó trong số chúng có tổng chia hết cho $n$. Số số hạng trong tập không được kiểm soát. Mục này đòi hỏi đúng $n$ số hạng.

## Định lý Erdős, Ginzburg và Ziv

::: theorem thm:php-egz (Định lý Erdős-Ginzburg-Ziv)
Cho $n \ge 1$. Trong $2n - 1$ số nguyên bất kỳ, có $n$ số có tổng chia hết cho $n$ [@egz1961].
:::

Số $2n - 1$ không thể hạ thấp. Lấy $n - 1$ số không và $n - 1$ số một. Một cách chọn $n$ số trong $2n - 2$ số này lấy $k$ số một, với $1 \le k \le n - 1$, và tổng $k$ của nó không chia hết cho $n$.

Ta chứng minh định lý với $n = 2$, $3$ và $4$. Trường hợp $n = 2$ là một bước chuồng bồ câu: trong ba số nguyên, có hai số cùng tính chẵn lẻ, và tổng của chúng chẵn.

Với $n = 3$, lấy năm số nguyên và xét số dư của chúng theo môđun 3. Nếu cả ba số dư 0, 1 và 2 đều xuất hiện, lấy một số nguyên với mỗi số dư. Tổng của chúng có số dư bằng số dư của $0 + 1 + 2 = 3$, tức là 0. Nếu không, nhiều nhất hai số dư xuất hiện trong năm số nguyên, nên một số dư $r$ xuất hiện ít nhất $\lceil 5/2 \rceil = 3$ lần. Ba số nguyên có số dư $r$ có tổng với số dư bằng số dư của $3r$, tức là 0.

Trường hợp $n = 4$ không cần ý tưởng mới. Nó dùng trường hợp $n = 2$ ba lần rồi thêm một lần nữa.

::: proof
Lấy bảy số nguyên. Trong ba số bất kỳ trong số chúng, có hai số có tổng chẵn, theo trường hợp $n = 2$. Lấy một cặp như vậy từ ba số đầu, và để nó sang một bên. Còn lại năm số nguyên, nên ta có thể lấy một cặp thứ hai có tổng chẵn từ ba số trong số chúng, rồi một cặp thứ ba từ ba số trong ba số cuối cùng. Điều này cho ba cặp rời nhau, với các tổng chẵn $2b_1$, $2b_2$ và $2b_3$. Lại theo trường hợp $n = 2$, hai trong các số $b_1$, $b_2$, $b_3$ có tổng chẵn, chẳng hạn $b_i + b_j = 2c$. Khi đó bốn số nguyên của các cặp $i$ và $j$ có tổng $2b_i + 2b_j = 4c$, chia hết cho 4.
:::

::: lean thm:php-egz
:::

Cùng các bước đó chứng minh rằng định lý cho $m$ và cho $n$ cho ra định lý cho $mn$, trong @exr:php-egz-product. Lấy các nhóm $n$ số có tổng chia hết cho $n$, chừng nào còn lại ít nhất $2n - 1$ số nguyên, rồi chọn $m$ nhóm. Vậy định lý chỉ cần chứng minh cho các số nguyên tố, và đó là phần khó, @exr:php-egz-prime. Erdős, Ginzburg và Ziv chứng minh trường hợp nguyên tố bằng một bổ đề đếm các số dư của tổng các tập con theo môđun một số nguyên tố. Từ đó nhiều chứng minh đã được tìm ra, và một chứng minh dùng định lý Chevalley và Warning về các đa thức trên một trường hữu hạn.

## Số chính phương và lũy thừa bậc bốn

Cách ghép cặp của trường hợp $n = 4$ cũng giải một bài toán năm 1985, nơi các số dư được thay bằng tính chẵn lẻ của các số mũ.

::: proposition prop:php-fourth-power (IMO 1985, Bài 4)
Cho $M$ là một tập gồm 1985 số nguyên dương khác nhau, không số nào có ước nguyên tố lớn hơn 26. Khi đó $M$ có bốn phần tử khác nhau mà tích của chúng là lũy thừa bậc bốn của một số nguyên [@imo1985].
:::

Các số nguyên tố nhiều nhất là 26 là $2, 3, 5, 7, 11, 13, 17, 19, 23$, chín số nguyên tố. Vậy mỗi phần tử của $M$ là $2^{e_1} 3^{e_2} \cdots 23^{e_9}$ với các số tự nhiên $e_1, \dots, e_9$. Vectơ chẵn lẻ của nó là danh sách tính chẵn lẻ của $e_1, \dots, e_9$, một danh sách gồm chín chữ số 0 hoặc 1. Có $2^9 = 512$ vectơ chẵn lẻ. Hai số có cùng vectơ chẵn lẻ có tích với các số mũ chẵn, và đó là một số chính phương.

::: proof
Trong 513 phần tử bất kỳ của $M$, có hai phần tử có cùng vectơ chẵn lẻ, và tích của chúng là một số chính phương. Lấy một cặp như vậy, và để nó sang một bên. Lặp lại chừng nào còn ít nhất 513 phần tử. Trước cặp thứ $k$ ta có $1985 - 2(k - 1)$ phần tử, và số này ít nhất là 513 với $k \le 737$. Vậy ta được 737 cặp rời nhau, và tích của cặp $i$ là $c_i^2$ với một số nguyên dương $c_i$.

Mỗi $c_i$ không có ước nguyên tố lớn hơn 26, nên nó cũng có một vectơ chẵn lẻ. Có 737 số $c_i$ và chỉ 512 vectơ, nên có hai trong số chúng, $c_i$ và $c_j$ với $i \ne j$, có cùng vectơ. Khi đó $c_i c_j = d^2$ với một số nguyên $d$. Bốn phần tử của các cặp $i$ và $j$ khác nhau, và tích của chúng là $c_i^2 c_j^2 = d^4$.
:::

Chứng minh lại là trường hợp $n = 4$ của @thm:php-egz, bây giờ cho các vectơ chẵn lẻ thay vì các số nguyên. Một số chính phương là một tích có mọi tính chẵn lẻ bằng 0, và các cặp có cùng vectơ đóng vai trò của các cặp có tổng chẵn. Số 1985 là năm của kỳ thi Olympic, và nó lớn hơn rất nhiều so với điều chứng minh cần, @chk:php-remainders.

::: check chk:php-remainders
1. Kiểm tra khẳng định của trường hợp $n = 3$ trên các số nguyên $1, 4, 7, 2, 5$, và tìm ba số trong số chúng có tổng chia hết cho 3.
2. Chứng minh của @prop:php-fourth-power cần bao nhiêu phần tử của $M$?
3. Vì sao chứng minh không thể dừng sau bước đầu tiên, với 737 cặp có tích là số chính phương?
:::
