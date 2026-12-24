---
title: "Bảy mở rộng bậc hai"
source: content/T5-local-fields/06-unramified-ramified/01-lunr-opening.md
source_hash: "925864fa"
translator: agent
reviewed_by: ""
---

Ta xét các trường $\mathbb{Q}_2(\sqrt d)$ với $d = 5, 3, 7, 2, 10, 6, 14$. Với mỗi trường, ta cần một phần tử cho thấy trường lớn lên như thế nào.

**Trường với $d = 5$.** Phần tử $\omega = \frac{1 + \sqrt5}2$ là một nghiệm của $x^2 - x - 1$. Modulo $2$, đa thức này là $x^2 + x + 1$ và không có nghiệm trong $\mathbb{F}_2$. Do đó lớp của $\omega$ không nằm trong $\mathbb{F}_2$, và trường thặng dư có bốn phần tử. Vậy $f = 2$, và $e = 1$ vì $ef = 2$. Vành các số nguyên là $\mathbb{Z}_2[\omega]$ chứ không phải $\mathbb{Z}_2[\sqrt5]$.

Trường này còn có một tên khác. Ba phần tử khác không của $\mathbb{F}_4$ là các căn bậc ba của $1$, và theo bổ đề Hensel, chúng được nâng thành các căn bậc ba của đơn vị. Do đó trường này chứa một nghiệm của $x^2 + x + 1$. Đa thức này có biệt thức $-3$, và đúng là $-3 = 5 \cdot (-\frac35)$, trong đó $-\frac35 \equiv 1 \pmod 8$ là một bình phương trong $\mathbb{Z}_2$.

**Các số $d$ chẵn.** Ở đây $v(\sqrt d) = \frac12$, nên $e = 2$.

**Các trường với $d = 3$ và $d = 7$.** Số $\sqrt d$ là một phần tử khả nghịch, và lớp của nó là $1$. Do đó ta xét $\Pi = \sqrt d - 1$. Phần tử này là một nghiệm của $(x + 1)^2 - d$. Khi $d = 3$, đa thức này là $x^2 + 2x - 2$, và khi $d = 7$, nó là $x^2 + 2x - 6$. Tích của hai nghiệm có định giá $1$, nên $v(\Pi) = \frac12$ và $e = 2$.

Bảng sau tập hợp các kết quả. Cột cuối cùng ghi định giá của biệt thức của đa thức.

| $d$ | phần tử sinh của $\mathcal{O}_L$ | đa thức | $e$ | $f$ | $v(\text{disc})$ |
| --- | --- | --- | --- | --- | --- |
| $5$ | $\frac{1 + \sqrt5}2$ | $x^2 - x - 1$ | $1$ | $2$ | $0$ |
| $3$ | $\sqrt3 - 1$ | $x^2 + 2x - 2$ | $2$ | $1$ | $2$ |
| $7$ | $\sqrt7 - 1$ | $x^2 + 2x - 6$ | $2$ | $1$ | $2$ |
| $2$ | $\sqrt2$ | $x^2 - 2$ | $2$ | $1$ | $3$ |
| $10$ | $\sqrt{10}$ | $x^2 - 10$ | $2$ | $1$ | $3$ |
| $6$ | $\sqrt6$ | $x^2 - 6$ | $2$ | $1$ | $3$ |
| $14$ | $\sqrt{14}$ | $x^2 - 14$ | $2$ | $1$ | $3$ |

Trong sáu trường cuối, iđêan sinh bởi $2$ là một bình phương: nó bằng $\Pi^2\mathcal{O}_L$. Trong trường đầu tiên, số $2$ vẫn là một phần tử đơn trị hóa.

Bảng này gợi ra ba câu hỏi, và chương này trả lời chúng.

1. Có đúng một trường với $f = 2$. Có phải mỗi mở rộng tách được của trường thặng dư luôn ứng với đúng một mở rộng không phân nhánh không (@sec:lunr-unramified)?
2. Sáu đa thức của các trường với $e = 2$ có một dạng chung: mọi hệ số trừ hệ số đầu tiên đều chẵn, và hệ số cuối cùng không chia hết cho $4$. Đây có phải là một quy tắc không (@sec:lunr-eisenstein)?
3. Chỉ có hữu hạn trường. Điều này có đúng với mỗi bậc không, và có công thức nào cho số các trường không (@sec:lunr-finite)?

::: check chk:lunr-opening
1. Trong bảy trường trên, trường nào chứa $\sqrt{-1}$, và trường nào chứa $\sqrt{-2}$?
2. Số $\sqrt3 + \sqrt7$ có phải là một phần tử khả nghịch trong $\mathbb{Q}_2(\sqrt3, \sqrt7)$ không? Hãy dùng $(\sqrt7 + \sqrt3)(\sqrt7 - \sqrt3) = 4$.
3. Cho $p$ lẻ, và cho $\varepsilon$ là một phần tử khả nghịch không phải là bình phương modulo $p$. Trong các trường $\mathbb{Q}_p(\sqrt\varepsilon)$, $\mathbb{Q}_p(\sqrt p)$, $\mathbb{Q}_p(\sqrt{\varepsilon p})$, trường nào có trường thặng dư lớn hơn?
:::
