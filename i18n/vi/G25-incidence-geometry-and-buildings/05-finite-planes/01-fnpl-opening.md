---
title: "Một trăm mười một điểm"
source: content/G25-incidence-geometry-and-buildings/05-finite-planes/01-fnpl-opening.md
source_hash: "e38846ec"
translator: agent
reviewed_by: ""
---

Giả sử có một mặt phẳng cấp $10$. Theo @thm:rpp-counts, mặt phẳng này có $10^2 + 10 + 1 = 111$ điểm và $111$ đường thẳng. Mỗi đường thẳng có $11$ điểm, và mỗi điểm nằm trên $11$ đường thẳng. Ma trận liên thuộc của mặt phẳng này có $111$ hàng và $111$ cột, nên ma trận có $12321$ phần tử. Đúng $111 \cdot 11 = 1221$ phần tử trong số đó là $1$, và hai hàng khác nhau bất kỳ có một số $1$ ở đúng một cột chung.

Bạn có điền được một bảng như vậy không? Với một lũy thừa của số nguyên tố $q$, mặt phẳng $\mathbf{P}^2(\mathbb{F}_q)$ cho một mặt phẳng cấp $q$. Các cấp đầu tiên không phải là lũy thừa của số nguyên tố là $6$, $10$ và $12$. Bảng dưới đây cho thấy tình trạng của các cấp nhỏ tính đến ngày 2026-12-31. Mỗi sự kiện trong hàng cuối của bảng được chứng minh hoặc được thuật lại ở phần sau của chương này.

| Cấp $n$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
| -------- | ---- | ---- | ---- | ---- | ------ | ---- | ---- | ---- | ------ | ---- | ------ |
| Số điểm $n^2 + n + 1$ | $7$ | $13$ | $21$ | $31$ | $43$ | $57$ | $73$ | $91$ | $111$ | $133$ | $157$ |
| Lũy thừa của số nguyên tố | có | có | có | có | không | có | có | có | không | có | không |
| Có một mặt phẳng | có | có | có | có | không | có | có | có | không | có | còn mở |

Với cấp $6$, một trang đại số là đủ, và @sec:fnpl-bruck-ryser đưa ra trang này. Ý tưởng là so sánh hai dạng toàn phương trên các số hữu tỉ. Một mặt phẳng cấp $6$ sẽ làm cho $6$ là tổng hai bình phương của các số hữu tỉ, và điều này sai. Cùng trang đó không nói gì về cấp $10$, vì $10 = 3^2 + 1^2$.

Với cấp $10$, không có lập luận ngắn nào được biết. Câu trả lời là một cuộc tìm kiếm bằng máy tính kéo dài. Cuộc tìm kiếm này kết thúc năm 1989 và không tìm thấy mặt phẳng nào [@lam1989]. Trong các năm 2020 và 2021, các cuộc tìm kiếm mới cho các chứng chỉ mà một chương trình khác có thể kiểm tra từng bước [@bright2020; @bright2020b; @bright2020c; @bright2021]. @sec:fnpl-ten kể các cuộc tìm kiếm này đã làm gì, những phần nào là định lý, và bạn phải tin vào điều gì.

::: example ex:fnpl-seven (Ma trận của mặt phẳng cấp 2)
Lấy các số $0, 1, \dots, 6$ làm các điểm, và với mỗi $i$, cho đường thẳng $L_i$ là $\{i, i + 1, i + 3\}$, với các số được lấy modulo $7$. Vậy $L_0 = \{0, 1, 3\}$ và $L_4 = \{4, 5, 0\}$. Với các hàng $L_0, \dots, L_6$ và các cột $0, \dots, 6$, ma trận liên thuộc là
$$ A = \begin{pmatrix} 1 & 1 & 0 & 1 & 0 & 0 & 0 \\ 0 & 1 & 1 & 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 1 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 & 1 & 0 & 1 \\ 1 & 0 & 0 & 0 & 1 & 1 & 0 \\ 0 & 1 & 0 & 0 & 0 & 1 & 1 \\ 1 & 0 & 1 & 0 & 0 & 0 & 1 \end{pmatrix} . $$
Lấy hai hàng, chẳng hạn $L_0$ và $L_2$. Hai hàng này cùng có một số $1$ chỉ ở cột $3$. Bạn có thể kiểm tra cả $21$ cặp hàng theo cách này, và cũng kiểm tra mọi cặp cột. Vậy $7$ điểm và $7$ đường thẳng này là một mặt phẳng cấp $2$, mặt phẳng Fano của @prop:rpp-fano. @sec:fnpl-singer giải thích vì sao các hiệu của $0$, $1$ và $3$ làm cho điều này đúng.
:::

Chương này nghiên cứu ma trận của một mặt phẳng bằng đại số theo ba cách. @sec:fnpl-matrix và @sec:fnpl-bruck-ryser dùng các trị riêng của ma trận và dạng toàn phương của ma trận trên các số hữu tỉ. @sec:fnpl-singer dùng vành các đa thức modulo $x^v - 1$ cho các mặt phẳng có một nhóm cyclic. @sec:fnpl-code dùng không gian hàng trên một trường có $p$ phần tử, và mã này là công cụ của cuộc tìm kiếm cho cấp $10$. Ở giữa các mục đó, @sec:fnpl-ovals và @sec:fnpl-segre nghiên cứu các oval, tức là các tập gồm $n + 1$ điểm của một mặt phẳng cấp $n$ mà không có ba điểm nào cùng nằm trên một đường thẳng. @sec:fnpl-small dựng các mặt phẳng cấp $2$, $3$ và $4$ và chỉ ra rằng mỗi mặt phẳng này là duy nhất.

::: check chk:fnpl-opening
1. Ma trận liên thuộc của một mặt phẳng cấp $12$ có bao nhiêu phần tử $1$?
2. Cho hai hàng khác nhau của ma trận liên thuộc của một mặt phẳng cấp $n$. Cả hai hàng có một số $1$ ở bao nhiêu cột? Đúng một trong hai hàng có một số $1$ ở bao nhiêu cột?
3. Trong @ex:fnpl-seven, đường thẳng nào nối hai điểm $2$ và $6$? Điểm nào nằm trên cả $L_1$ và $L_5$?
:::
