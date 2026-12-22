---
title: "Một số như một hàm"
source: content/G13-schemes/02-spectrum-of-a-ring/01-aff-opening.md
source_hash: "67fe5410"
translator: agent
reviewed_by: ""
---

## Giá trị và không điểm

Cho $f \in \mathbb{C}[t]$ là một đa thức và $a \in \mathbb{C}$. Phép chia cho $t - a$ cho ta $f = (t - a)q + f(a)$. Vậy giá trị $f(a)$ là số dư của $f$, hay nói cách khác là lớp của $f$ trong trường $\mathbb{C}[t]/(t - a) \cong \mathbb{C}$. Ta làm theo điều này cho vành $\mathbb{Z}$. Các số nguyên tố thay chỗ các đa thức $t - a$, và *giá trị* của một số $n$ tại số nguyên tố $p$ là lớp của $n$ trong trường $\mathbb{F}_p = \mathbb{Z}/p$. Với $n = 90$ ta được

| số nguyên tố $p$ | 2 | 3 | 5 | 7 | 11 | 13 | 17 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| giá trị của $90$ trong $\mathbb{F}_p$ | 0 | 0 | 0 | 6 | 2 | 12 | 5 |

Tổng và tích của các số cho tổng và tích của các giá trị, vì $\mathbb{Z} \to \mathbb{F}_p$ là một đồng cấu vành. Một số $n \ne 0$ chỉ có hữu hạn không điểm, đó là các ước nguyên tố của nó, cũng như một đa thức chỉ có hữu hạn nghiệm. Các giá trị tại các điểm khác nhau nằm trong các trường khác nhau, nên ta không thể hỏi $90$ có cùng một giá trị tại $7$ và tại $11$ hay không. Nhưng tại mỗi điểm ta có thể hỏi giá trị có bằng $0$ hay không.

Một đa thức $f$ có không điểm cấp $m$ tại $a$ khi $(t - a)^m$ chia hết $f$ còn $(t - a)^{m + 1}$ thì không. Cũng theo cách này, số $90$ có không điểm cấp $2$ tại số nguyên tố $3$. Giá trị của $90$ tại $3$ không cho thấy được điều đó. Lớp của $90$ trong $\mathbb{Z}/9$ cũng là $0$, và lớp của nó trong $\mathbb{Z}/27$ là $9 \ne 0$. Vậy các vành mịn hơn $\mathbb{Z}/3^m$ giữ được những gì mà giá trị bỏ quên, như vành $k[x]/(x^2)$ đã làm trong @sec:lrs-opening.

## Cực điểm

Một hàm hữu tỉ như $\frac{t - 7}{(t - 2)^2(t - 3)}$ là một hàm bên ngoài các cực điểm $2$ và $3$ của nó. Số hữu tỉ
$$ \frac{7}{12} = \frac{7}{2^2 \cdot 3} $$
có không điểm cấp $1$ tại $7$, cực điểm cấp $2$ tại $2$ và cực điểm cấp $1$ tại $3$. Tại mỗi số nguyên tố $p \ne 2, 3$, số $12$ là một phần tử khả nghịch của $\mathbb{F}_p$, nên $7/12$ có một giá trị tại đó. Tại $5$ ta có $7 = 2$ và $12 = 2$, nên giá trị là $1$. Tại $11$ giá trị là $7/1 = 7$.

Những số hữu tỉ nào không có cực điểm bên ngoài $2$ và $3$? Đó là các số $a/(2^i 3^j)$ với $a \in \mathbb{Z}$, và ta có thể viết mỗi số đó với mẫu số là một lũy thừa của $6$. Chúng tạo thành vành $\mathbb{Z}[1/6]$. Đây là địa phương hóa của $\mathbb{Z}$ tại các lũy thừa của $6$, và cũng là địa phương hóa tại các lũy thừa của $12$, hoặc của $18$. Cả ba số này có cùng các không điểm là $2$ và $3$. Vậy vành các hàm phụ thuộc vào tập mở, chứ không phụ thuộc vào số mà ta chọn để mô tả tập ấy.

## Những gì ta phải dựng

Còn một điểm nữa. Trường $\mathbb{Q}$ cũng là một trường chứa các giá trị: đồng cấu $\mathbb{Z} \to \mathbb{Q}$ cho số $90$ giá trị $90$. Hạt nhân của nó là iđêan nguyên tố $(0)$. Vậy ta lấy mọi iđêan nguyên tố làm điểm, và không gian là $\operatorname{Spec}\mathbb{Z}$ mà bạn đã biết từ A7. Điều còn thiếu là các hàm trên các tập mở của nó, cho $\mathbb{Z}$ và cho mọi vành khác.

::: check chk:aff-opening
1. Tìm các không điểm của $100$ cùng với cấp của chúng, và các giá trị của $100$ tại $3$ và tại $7$.
2. Tìm các không điểm và các cực điểm của $45/14$, cùng với cấp của chúng, và giá trị tại $11$.
3. Hai số có cùng các giá trị tại $2$, $3$ và $5$. Bạn nói được gì về chúng? Bạn nói được gì nếu chúng có cùng các giá trị tại mọi số nguyên tố?
:::
