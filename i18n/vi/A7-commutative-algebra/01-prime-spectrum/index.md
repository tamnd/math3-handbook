---
title: "Iđêan nguyên tố và phổ"
source: content/A7-commutative-algebra/01-prime-spectrum/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Một đa thức $f \in \mathbb{C}[x]$ là một hàm trên đường thẳng $\mathbb{C}$, và giá trị của nó tại $a$ là phần dư của $f$ khi chia cho $x - a$. Một số nguyên $n$ cũng có giá trị tại mỗi số nguyên tố $p$ theo cùng cách ấy, đó là thặng dư $n \bmod p$ trong $\mathbb{F}_p$. Vậy $12$ triệt tiêu tại $2$ và tại $3$, và không triệt tiêu tại số nguyên tố nào khác. Một đa thức trong $\mathbb{Z}[x]$ có cùng lúc cả hai loại giá trị. Vậy $\mathbb{Z}[x]$ sống trên những điểm nào, và các điểm ấy tạo thành hình dạng gì (@fig:prsp-opening)?

::: figure fig:prsp-opening {fig=a7-prsp-opening width=0.95}
Bức tranh của Mumford về $\operatorname{Spec}\mathbb{Z}[x]$. Phía trên mỗi số nguyên tố $p$ của đường đáy là thớ $V(p)$, một bản sao của đường thẳng trên $\mathbb{F}_p$. Đường cong $V(x^2 + 1)$ cắt thớ trên $5$ tại hai điểm, cắt các thớ trên $3$ và $7$ tại mỗi thớ một điểm, và cắt thớ trên $2$ tại một điểm mà ở đó nó tiếp xúc.
:::

Câu trả lời của chương này là phổ nguyên tố. Các điểm của nó là các iđêan nguyên tố của vành, và mỗi phần tử của vành có một giá trị tại mỗi điểm, trong một trường phụ thuộc vào điểm đó. Các phần tử triệt tiêu tại mọi điểm là các phần tử lũy linh. Các tập điểm nơi một số phần tử triệt tiêu là các tập đóng của một tôpô, tôpô Zariski. Các iđêan căn ứng với các tập đóng, các iđêan nguyên tố ứng với các tập đóng bất khả quy, và các iđêan nguyên tố tối tiểu ứng với các thành phần bất khả quy. Các xích dài nhất gồm các tập đóng bất khả quy đo số chiều. Ta sẽ thấy $\mathbb{Z}$ có số chiều $1$ và $\mathbb{Z}[x]$ có số chiều $2$, nên @fig:prsp-opening là một mặt.

## Mục tiêu

Sau chương này, bạn có thể:

- liệt kê các iđêan nguyên tố của $\mathbb{Z}/n$, $k[x]$ và $\mathbb{Z}[x]$, và đọc các phần tử của vành như các hàm trên phổ;
- chứng minh rằng căn lũy linh là giao của các iđêan nguyên tố, và tính căn của một iđêan;
- tìm các tập đóng và các tập mở cơ bản của một phổ, và chứng minh rằng nó tựa compact;
- chuyển qua lại giữa iđêan căn và tập đóng, giữa iđêan nguyên tố và tập đóng bất khả quy, và giữa iđêan nguyên tố tối tiểu và thành phần bất khả quy;
- tìm các iđêan nguyên tố tối tiểu của một iđêan đơn thức, và các điểm đóng của $\operatorname{Spec}\mathbb{Z}[x]$ trên một đường cong;
- tính chiều Krull và độ cao trong các vành nhỏ, và chứng minh rằng $\mathbb{Z}[x]$ có số chiều $2$.

## Kiến thức cần có

Từ A4 bạn cần các [[commutative-ring|vành giao hoán]], các [[ideal|iđêan]], các [[nilpotent-element|phần tử lũy linh]] và [[idempotent-element|phần tử lũy đẳng]] và các [[ring-homomorphism|đồng cấu vành]] (Chương 1). Bạn cần các [[quotient-ring|vành thương]] cùng định lý tương ứng, và các [[prime-ideal|iđêan nguyên tố]] và [[maximal-ideal|iđêan tối đại]] (Chương 2). Bạn cần các [[principal-ideal-domain|miền iđêan chính]] (Chương 4), các [[multivariate-polynomial-ring|vành đa thức nhiều biến]] và [[gauss-lemma|bổ đề Gauss về đa thức]] (Chương 5). Bạn cần [[product-ring|tích của các vành]] cùng [[ring-chinese-remainder|định lý phần dư Trung Hoa cho vành]] (Chương 7), và các [[noetherian-ring|vành Noether]] cùng các [[affine-variety|đa tạp affine]] (Chương 11). Từ A2, Chương 1, bạn cần [[zorns-lemma|bổ đề Zorn]].
