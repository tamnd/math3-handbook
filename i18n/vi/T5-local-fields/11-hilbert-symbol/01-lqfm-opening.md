---
title: "Đường cônic có điểm ở đâu?"
source: content/T5-local-fields/11-hilbert-symbol/01-lqfm-opening.md
source_hash: "543ec9fd"
translator: agent
reviewed_by: ""
---

Xét phương trình
$$ x^2 + y^2 = 3z^2 . $$ {#eq:lqfm-opening}
Phương trình này luôn có nghiệm $(0, 0, 0)$. Vì thế từ nay, khi nói đến một *nghiệm* hay một *điểm*, ta hiểu là một nghiệm có ít nhất một tọa độ khác $0$. Nếu $(x, y, z)$ là một nghiệm thì $(cx, cy, cz)$ với $c \neq 0$ cũng là một nghiệm. Vậy một nghiệm trong $\mathbb{Q}_p$ cho một nghiệm nguyên thủy, có các tọa độ thuộc $\mathbb{Z}_p$ và không cùng chia hết cho $p$. Ta lần lượt xét các chỗ của $\mathbb{Q}$.

*Các số thực.* Bộ $(\sqrt3, 0, 1)$ là một nghiệm.

*Các số nguyên tố $p > 3$.* Ta tìm một nghiệm modulo $p$ với $z = 1$. Biểu thức $x^2$ nhận $\frac{p + 1}2$ giá trị modulo $p$, và $3 - y^2$ cũng nhận $\frac{p + 1}2$ giá trị. Tổng cộng số giá trị này lớn hơn $p$, nên có $x$ và $y$ sao cho $x^2 \equiv 3 - y^2$. Vì $3 \not\equiv 0$, một trong hai số này khả nghịch, và khi đó đạo hàm tương ứng $2x$ hoặc $2y$ cũng khả nghịch. Ta cố định các biến khác. Theo @prop:lhen-newton, ta có thể sửa biến này để được một nghiệm trong $\mathbb{Z}_p$. Với $p = 5$, ta có thể lấy $x = 2$, $y = 2$ modulo $5$, vì $4 + 4 = 8 \equiv 3$.

*Số nguyên tố $3$.* Cho $(x, y, z)$ là một nghiệm nguyên thủy trong $\mathbb{Z}_3$. Khi đó $x^2 + y^2 \equiv 0 \pmod 3$. Các bình phương modulo $3$ là $0$ và $1$, nên $x$ và $y$ chia hết cho $3$. Bây giờ $3z^2$ chia hết cho $9$, nên $z$ cũng chia hết cho $3$. Điều này mâu thuẫn, và phương trình không có nghiệm trong $\mathbb{Q}_3$.

*Số nguyên tố $2$.* Cho $(x, y, z)$ là một nghiệm nguyên thủy trong $\mathbb{Z}_2$. Vì $-3 \equiv 1 \pmod 4$, ta có $x^2 + y^2 + z^2 \equiv 0 \pmod 4$. Các bình phương bằng $0$ hoặc $1$ modulo $4$. Vậy modulo $4$ tổng này bằng số tọa độ lẻ, tức là $1$, $2$ hoặc $3$. Số đó khác $0$ modulo $4$, và phương trình không có nghiệm trong $\mathbb{Q}_2$.

Ta nói rằng $2$ và $3$ là các *chỗ xấu* của @eq:lqfm-opening. Chỉ cần một chỗ xấu là đủ để thấy rằng không có nghiệm hữu tỉ.

::: example ex:lqfm-minus-one (Phương trình $x^2 + y^2 = -z^2$)
Trên $\mathbb{R}$, phương trình không có nghiệm, vì vế trái không âm còn vế phải không dương. Với $p = 2$, ta dùng được lập luận ở trên, với cùng tổng $x^2 + y^2 + z^2$. Với một số nguyên tố lẻ $p$, cũng phép đếm đó cho $x$ và $y$ với $x^2 + y^2 \equiv -1$, và nghiệm này nâng lên được. Vậy các chỗ xấu là $2$ và $\mathbb{R}$.
:::

Trong cả hai ví dụ đều có hai chỗ xấu, trong đó $\mathbb{R}$ cũng được tính là một chỗ. Trong hai hàng cuối của @fig:lqfm-opening, các chỗ xấu là $\mathbb{R}$ cùng với $2$, và $\mathbb{R}$ cùng với $3$. Hàng đầu tiên, $x^2 + y^2 = 5z^2$, có nghiệm $(2, 1, 1)$ trong $\mathbb{Q}$, nên không có chỗ nào xấu. Số chỗ xấu có luôn là số chẵn không? Có. Đây là một định lý của Hilbert, và Chương 12 chứng minh nó. Vậy nếu đã kiểm tra mọi chỗ trừ một chỗ thì ta biết câu trả lời ở chỗ cuối cùng.

Để chứng minh một định lý như vậy, ta cần một cách tính toán với các câu trả lời. Ta viết câu trả lời tại một chỗ $v$ dưới dạng một dấu. Với $a, b \in \mathbb{Q}^\times$, ta đặt
$$ (a, b)_v = \begin{cases} 1 & \text{nếu } z^2 = ax^2 + by^2 \text{ có nghiệm trong trường } \mathbb{Q}_v , \\ -1 & \text{nếu không.} \end{cases} $$ {#eq:lqfm-sign}
Ở đây $v$ là một số nguyên tố $p$, hoặc $v = \infty$ với $\mathbb{Q}_\infty = \mathbb{R}$. Phương trình @eq:lqfm-opening chính là $x^2 = 3z^2 - y^2$. Vậy dấu của nó tại $v$ là $(3, -1)_v$. Ta đã thấy rằng dấu này bằng $-1$ với $v = 2$ và $v = 3$, và bằng $1$ với mọi $v$ khác. Số chỗ xấu là số chẵn có nghĩa là tích của mọi dấu bằng $1$.

Dấu ứng với $bb'$ phụ thuộc vào các dấu ứng với $b$ và $b'$ như thế nào? Dấu của tích bằng tích của các dấu. Chứng minh trong @sec:lqfm-symbol dùng các chuẩn từ các mở rộng bậc hai. Trước đó, ta cần một số kiến thức đại số về các dạng toàn phương, đúng trên mọi trường.

::: check chk:lqfm-opening
1. Tìm một nghiệm của $x^2 + y^2 = 3z^2$ modulo $7$ với $z = 1$. Bạn có thể sửa tọa độ nào để được một nghiệm trong $\mathbb{Z}_7$?
2. Chứng tỏ rằng $3$ là một chỗ xấu của $x^2 + y^2 = -3z^2$, còn $2$ thì không. Gợi ý: $-7$ là một bình phương trong $\mathbb{Q}_2$.
3. Những số nguyên tố nào có thể là chỗ xấu của $x^2 + y^2 = 15z^2$? Hãy quyết định với các số nguyên tố lẻ. Khi đó định lý của Hilbert nói gì về $2$?
:::
