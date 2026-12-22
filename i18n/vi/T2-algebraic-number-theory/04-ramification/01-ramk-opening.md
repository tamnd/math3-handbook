---
title: "Một quy luật modulo 20"
source: content/T2-algebraic-number-theory/04-ramification/01-ramk-opening.md
source_hash: "64fe1a4b"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với hai thí nghiệm. Thí nghiệm thứ nhất có một quy luật mà T1 giải thích được. Thí nghiệm thứ hai có một quy luật mà không đồng dư nào giải thích, và nó dẫn tới nhóm Galois.

## Thí nghiệm thứ nhất

Cho $p$ là một số nguyên tố khác $2$ và $5$. Một nghiệm của $x^2 \equiv -5 \pmod p$ cho một cách phân tích của một iđêan. Nếu $r^2 \equiv -5 \pmod p$ thì A7, @prop:dede-quadratic-primes, nói rằng
$$ (p) = (p, \sqrt{-5} - r)\,(p, \sqrt{-5} + r) $$ {#eq:ramk-opening-split}
trong $\mathbb{Z}[\sqrt{-5}]$, với hai nguyên tố khác nhau có chuẩn $p$. Nếu phương trình vô nghiệm thì $(p)$ là một nguyên tố có chuẩn $p^2$. Vậy các điểm đặc của @fig:ramk-opening là các số nguyên tố $p$ mà $(p)$ có hai nhân tử. Chẳng hạn $4^2 = 16 \equiv -5 \pmod 7$, và $(7) = (7, \sqrt{-5} - 4)(7, \sqrt{-5} + 4)$. Các bình phương modulo $11$ là $0, 1, 3, 4, 5, 9$, và $-5 \equiv 6$ không nằm trong số đó, nên $(11)$ là một iđêan nguyên tố.

Bảng modulo $20$ là một hệ quả của T1. Số $-1$ là một bình phương modulo $p$ khi và chỉ khi $p \equiv 1 \pmod 4$. Số $5$ là một bình phương modulo $p$ khi và chỉ khi $p \equiv \pm 1 \pmod 5$ (T1, @prop:rcp-three-five). Tích $-5 = (-1) \cdot 5$ là một bình phương khi cả hai thừa số là bình phương hoặc khi cả hai đều không phải. Trường hợp thứ nhất cho $p \equiv 1, 9 \pmod{20}$ và trường hợp thứ hai cho $p \equiv 3, 7 \pmod{20}$. Vậy
$$ x^2 \equiv -5 \pmod p \text{ có nghiệm} \iff p \equiv 1, 3, 7, 9 \pmod{20} . $$ {#eq:ramk-mod-20}

Lập luận này dùng luật thuận nghịch bậc hai, vì quy tắc cho $5$ dùng luật đó. Nó đúng, nhưng nó không nói số $20$ có liên quan gì tới trường này. Ta ghi lại hai gợi ý. Số $-20$ là biệt thức của $\mathbb{Q}(\sqrt{-5})$. Và các lớp $1, 3, 7, 9$ là một nhóm con của $(\mathbb{Z}/20\mathbb{Z})^\times$, vì $3 \cdot 7 \equiv 1$, $3^2 \equiv 7^2 \equiv 9$ và $9^2 \equiv 1 \pmod{20}$. Một nhóm con gợi ra một đồng cấu có hạt nhân này. Ta tìm thấy nó trong @sec:ramk-frobenius, và khi đó lập luận đi theo chiều ngược lại: sự phân rã của các số nguyên tố chứng minh luật thuận nghịch.

## Thí nghiệm thứ hai

Bây giờ lấy $x^3 \equiv 2 \pmod p$. Số nghiệm với các số nguyên tố từ $5$ tới $43$ như sau.

| $p$ | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 | 37 | 41 | 43 |
| ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| số nghiệm | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 3 | 0 | 1 | 3 |

Bây giờ có ba loại số nguyên tố. Một loại thì dễ. Nếu $p \equiv 2 \pmod 3$ thì $3$ nguyên tố cùng nhau với cấp $p - 1$ của nhóm $\mathbb{F}_p^\times$. Vậy phép lấy lập phương là một song ánh của $\mathbb{F}_p$, và có đúng một nghiệm. Nếu $p \equiv 1 \pmod 3$ thì $\mathbb{F}_p$ chứa ba căn bậc ba của $1$, và có ba nghiệm hoặc không có nghiệm nào.

Nhưng là trường hợp nào trong hai trường hợp đó? Các số nguyên tố $7, 13, 19, 37$ không có nghiệm, còn $31, 43, 109, 127, 157$ có ba nghiệm. Modulo $9$, danh sách thứ nhất là $7, 4, 1, 1$ và danh sách thứ hai là $4, 7, 1, 1, 4$. Vậy thặng dư modulo $9$ không quyết định. Các số nguyên tố $19$ và $109$ bằng nhau modulo $90$, và chúng thuộc hai loại khác nhau. Bạn đọc có thể thử các môđun khác. @sec:ramk-shapes giải thích vì sao mọi môđun đều thất bại. Mục đó cũng cho một quy tắc thuộc kiểu khác. Về lâu dài, một phần sáu của tất cả các số nguyên tố có ba nghiệm, một nửa có một nghiệm, và một phần ba không có nghiệm.

::: check chk:ramk-opening
1. Dùng @eq:ramk-mod-20 để quyết định $x^2 \equiv -5 \pmod p$ có nghiệm hay không với $p = 101$, $103$ và $1009$.
2. Tìm một nghiệm của $x^2 \equiv -5 \pmod{29}$, và viết hai nguyên tố của $\mathbb{Z}[\sqrt{-5}]$ trên $29$.
3. Phương trình $x^3 \equiv 2 \pmod p$ có bao nhiêu nghiệm với $p = 2$ và với $p = 3$?
:::
