---
title: "Một biệt thức gồm ba phần địa phương"
source: content/T5-local-fields/08-different-discriminant/01-ldif-opening.md
source_hash: "c856d35c"
translator: agent
reviewed_by: ""
---

Đặt $h(x) = x^3 - 10$ và $E = \mathbb{Q}(\sqrt[3]{10})$. Biệt thức của $x^3 - m$ là $-27m^2$, nên
$$ \operatorname{disc}h = -2700 = -2^2 \cdot 3^3 \cdot 5^2 , \qquad d_E = -300 = -2^2 \cdot 3 \cdot 5^2 . $$ {#eq:ldif-opening}
Số thứ hai lấy từ @prop:nrmd-pure-cubic, vì $10 \equiv 1 \pmod 9$. Chứng minh trong T2 cần một cơ sở nguyên, và ở đây cơ sở đó chứa số kỳ lạ $\frac13(1 + \sqrt[3]{10} + \sqrt[3]{10}^{\,2})$. Bây giờ ta không dùng cơ sở nguyên mà xét các bổ sung đầy đủ của $E$. Chúng đã được tìm trong @ex:lext-cube-root-ten.

*Các số nguyên tố $2$ và $5$.* Trên $\mathbb{Q}_2$ và trên $\mathbb{Q}_5$, đa thức $x^3 - 10$ là một đa thức Eisenstein. Do đó chỉ có một bổ sung đầy đủ $L$, và $\mathcal{O}_L = \mathbb{Z}_p[\sqrt[3]{10}]$ theo @thm:lunr-eisenstein. Cơ sở $1, x, x^2$ của vành này có biệt thức $-2700$. Từ đó ta được số mũ $2$ khi $p = 2$ và cả khi $p = 5$.

*Số nguyên tố $3$.* Ở đây $10 = c^3$ với $c \in \mathbb{Z}_3$. Do đó
$$ x^3 - 10 = (x - c)(x^2 + cx + c^2) , $$ {#eq:ldif-opening-three}
và có hai bổ sung đầy đủ là $\mathbb{Q}_3$ và $\mathbb{Q}_3(\zeta_3)$. Nhân tử bậc hai có biệt thức $c^2 - 4c^2 = -3c^2$, và $c$ là một phần tử khả nghịch. Vậy bổ sung đầy đủ thứ hai cho số mũ $1$. Bổ sung đầy đủ thứ nhất cho số mũ $0$.

Nhưng đa thức lại có số mũ $3$. Hai thừa số $3$ còn lại ở đâu? Giá trị của nhân tử bậc hai tại $c$ là $3c^2$. Biệt thức của một tích $h_1h_2$ bằng $\operatorname{disc}(h_1)\operatorname{disc}(h_2)$ nhân với bình phương của tích mọi hiệu giữa một nghiệm của $h_1(x)$ và một nghiệm của $h_2(x)$. Ở đây bình phương này là $(3c^2)^2 = 9c^4$. Do đó
$$ -2700 = 1 \cdot (-3c^2) \cdot 9c^4 . $$
Thừa số $9$ không gắn với trường nào trong hai trường này. Nó cho biết rằng các nghiệm của hai nhân tử nằm gần nhau, tức là $x^3 - 10$ là một đa thức không tốt đối với số nguyên tố $3$.

*Các số nguyên tố khác.* Khi $p \neq 2, 3, 5$, biệt thức $-2700$ là một phần tử khả nghịch trong $\mathbb{Z}_p$, và số mũ bằng $0$.

Gộp các số mũ của các trường lại, ta được $2^2 \cdot 3 \cdot 5^2 = 300$. Đây chính là $\lvert d_E \rvert$. Phép tính này gợi ra một kế hoạch.

1. Định nghĩa biệt thức cho một mở rộng của $\mathbb{Q}_p$, và tìm các quy tắc cho nó (@sec:ldif-different).
2. Tính biệt thức từ một đa thức (@sec:ldif-derivative) hoặc từ nhóm Galois (@sec:ldif-hilbert). Nó có thể lớn đến đâu (@sec:ldif-exponent)?
3. Chứng minh rằng $\lvert d_E \rvert$ luôn là tích của các phần địa phương (@sec:ldif-local-global), và dùng điều này cho từng họ trường (@sec:ldif-pure, @sec:ldif-finite).

::: check chk:ldif-opening
1. Làm tương tự với $x^3 - 2$. Những số nguyên tố nào xuất hiện, và bạn dùng đa thức nào khi $p = 3$?
2. Giả sử $m > 1$ không có nhân tử bình phương và $m \equiv \pm1 \pmod 9$. Tìm lũy thừa lớn nhất của $3$ là ước của biệt thức của $\mathbb{Q}(\sqrt[3]m)$, và lũy thừa lớn nhất là ước của biệt thức của $x^3 - m$.
3. Tìm các phần địa phương của biệt thức của $\mathbb{Q}(\sqrt{-5})$.
:::
