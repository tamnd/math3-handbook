---
title: Ghi chú
source: content/A4-rings/04-factorization-domains/notes.md
source_hash: "4de09ae4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euclid đã chứng minh bổ đề mang tên ông, và cùng với nó là tính duy nhất của phân tích trong $\mathbb{Z}$, dù ông không phát biểu định lý cơ bản ở dạng hiện đại. Euler đã tính toán với các số $a + b\sqrt{-2}$ và $a + b\sqrt{-3}$ trong cuốn đại số năm 1770 của ông [@euler1770]. Ông giải $x^2 + 2 = y^3$ bằng cách phân tích vế trái thành $(x + \sqrt{-2})(x - \sqrt{-2})$, và ông xử lý các số này như thể chúng phân tích duy nhất. Với $\mathbb{Z}[\sqrt{-2}]$ điều này đúng (@exr:ufd-sqrt-minus-two), nhưng với $\mathbb{Z}[\sqrt{-3}]$ thì sai (@sec:ufd-failure).

Gauss đưa vào vành $\mathbb{Z}[i]$ năm 1832, trong bài báo thứ hai của ông về các thặng dư trùng phương. Ông chứng minh rằng vành này có phân tích duy nhất, tìm các phần tử nguyên tố của nó, và phát biểu luật thuận nghịch trùng phương theo các phần tử đó. Eisenstein dùng $\mathbb{Z}[\omega]$ theo cùng cách cho luật thuận nghịch bậc ba [@lemmermeyer2000].

Năm 1847 Lamé công bố một chứng minh định lý lớn Fermat dùng phân tích duy nhất cho các số nguyên chia đường tròn, và Liouville lập tức nghi ngờ bước đó [@kleiner1998]. Kummer đã thấy rằng bước này sai, và cùng năm đó ông công bố lý thuyết các số lý tưởng của mình [@kummer1847]. Dedekind biến các số lý tưởng thành các iđêan, tức là các tập số thông thường, và chứng minh phân tích duy nhất của iđêan trong mọi vành số nguyên đại số [@dedekind1996]. Bài báo năm 1877 của ông là một bài đọc đầu tiên tốt về lý thuyết này.

Các lớp trừu tượng gồm miền Euclid, PID và UFD đến từ đại số của các thập niên 1920 và 1930. Năm 1949 Motzkin tìm ra một tính chất mà mọi miền Euclid đều có và $\mathbb{Z}[\tfrac{1 + \sqrt{-19}}{2}]$ không có [@motzkin1949]. Campoli đưa ra một chứng minh ngắn rằng vành này là một PID [@campoli1988].

## Đi tiếp từ đây

Chương 5 chứng minh bổ đề Gauss và chỉ ra rằng $R[x]$ là một UFD khi $R$ là một UFD. Vậy $\mathbb{Z}[x]$ và $F[x_1, \dots, x_n]$ là các UFD, và chúng không phải PID. Chương 6 dùng phân tích duy nhất trong $F[x]$ để kiểm tra tính bất khả quy của đa thức. Chương 9 phân loại các môđun hữu hạn sinh trên một PID. Trong chương đó, phân tích của chương này trở thành sự phân tích một môđun thành các phần cyclic. Chương 11 nghiên cứu các vành trong đó mọi xích tăng các iđêan đều dừng, như @lem:ufd-ascending-principal làm cho một PID.

T2 Lý thuyết số đại số nghiên cứu các vành số nguyên của các trường số. Mỗi vành như vậy có phân tích duy nhất của iđêan, như @ex:ufd-ideal-factorization cho thấy với $\mathbb{Z}[\sqrt{-5}]$. Nhóm lớp đo vành đó cách một PID bao xa. Một số nguyên tố $p$ của $\mathbb{Z}$ tách, trơ hoặc phân nhánh trong vành lớn hơn, như trong @thm:ufd-gaussian-primes. Tổng của hai bình phương trở thành một trường hợp của lý thuyết dạng toàn phương nhị phân.

## Sách khác

[@dummitfoote2004, Chapter 8] trình bày miền Euclid, PID và UFD theo cùng thứ tự với chương này. Sách chứng minh rằng $\mathbb{Z}[\tfrac{1 + \sqrt{-19}}{2}]$ là một PID và không phải miền Euclid, và tìm các phần tử nguyên tố của $\mathbb{Z}[i]$. [@irelandrosen1990, Chapter 1] chứng minh phân tích duy nhất trong $\mathbb{Z}$, $F[x]$, $\mathbb{Z}[i]$ và $\mathbb{Z}[\omega]$ bằng cùng lập luận Euclid. Chương 9 của sách dùng $\mathbb{Z}[\omega]$ cho luật thuận nghịch bậc ba, và Chương 17 kể câu chuyện về định lý lớn Fermat với $n = 3$.
