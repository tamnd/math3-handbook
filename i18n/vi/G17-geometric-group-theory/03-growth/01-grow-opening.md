---
title: "Đếm các hình cầu"
source: content/G17-geometric-group-theory/03-growth/01-grow-opening.md
source_hash: "35d27b0d"
translator: agent
reviewed_by: ""
---

Bảng này cho $b(n)$ với năm nhóm. Nhóm $\mathfrak{G}$ là nhóm Grigorchuk với bốn phần tử sinh cấp $2$, và @sec:grow-intermediate định nghĩa nó. Các nhóm $\mathbb{Z}^2$, $H(\mathbb{Z})$ và $L_2$ có trong @sec:wmet-gallery, còn $F_2$ có trong @ex:wmet-first-balls, mỗi nhóm với các phần tử sinh thường dùng của nó.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathbb{Z}^2$ | 5 | 13 | 25 | 41 | 61 | 85 | 113 | 145 | 181 |
| $H(\mathbb{Z})$ | 5 | 17 | 53 | 135 | 299 | 593 | 1069 | 1793 | 2845 |
| $L_2$ | 4 | 10 | 22 | 44 | 84 | 155 | 278 | 490 | 850 |
| $\mathfrak{G}$ | 5 | 11 | 23 | 40 | 68 | 108 | 176 | 271 | 427 |
| $F_2$ | 5 | 17 | 53 | 161 | 485 | 1457 | 4373 | 13121 | 39365 |

Với $n$ nhỏ, các số này không cho thấy cuối cùng nhóm nào tăng nhanh nhất. Tại $n = 9$, nhóm Heisenberg đang đi trước nhóm người thắp đèn. Nhưng các hình cầu của $L_2$ tăng như $1.618^n$ (@ex:grow-lamplighter), còn các hình cầu của $H(\mathbb{Z})$ chỉ tăng như một lũy thừa của $n$.

Lũy thừa nào? Một ma trận trong $H(\mathbb{Z})$ có ba tọa độ, nên ta chờ đợi $n^3$. Các số lại nói khác. Nếu $b(n)$ gần với $cn^d$, thì $b(2n)/b(n)$ gần với $2^d$. Với $\mathbb{Z}^2$ ta có $b(8)/b(4) = 3.54$, và tỉ số này tiến đến $2^2$ khi $n$ lớn hơn. Với $H(\mathbb{Z})$, máy tính tìm được
$$ b(12) = 8871 , \qquad b(24) = 141225 , \qquad \log_2 \frac{b(24)}{b(12)} = 3.993 . $$
Vậy số mũ là $4$. Lý do là phần tử $z = [x, y]$: với $4n$ bước ta đến được $z^{n^2}$, theo @prop:wmet-heisenberg-centre. Theo hướng của $z$, hình cầu có kích thước $n^2$ chứ không phải $n$, và $1 + 1 + 2 = 4$.

Một hệ thức ngắn như $yx = xyz^{-1}$ làm cho nhiều từ bằng nhau, và khi đó $b(n)$ vẫn nhỏ. Đây là câu hỏi của chương này. *Những nhóm nào có các hình cầu tăng không nhanh hơn một lũy thừa của $n$?* Nhóm Heisenberg là lũy linh. Ta sẽ thấy rằng đây không phải là sự tình cờ.

::: check chk:grow-opening
1. Tính $\log_2 (b(8)/b(4))$ cho $H(\mathbb{Z})$ và cho $F_2$ từ bảng. Số nào trong hai số này tăng không bị chặn nếu bạn lấy $b(2n)/b(n)$ với $n$ lớn hơn?
2. Có phải $b(n)$ không quá $1 + 4 + 4 \cdot 3 + \dots + 4 \cdot 3^{n-1}$ với mọi nhóm có các phần tử sinh $x^{\pm 1}, y^{\pm 1}$ không? Vì sao?
:::
