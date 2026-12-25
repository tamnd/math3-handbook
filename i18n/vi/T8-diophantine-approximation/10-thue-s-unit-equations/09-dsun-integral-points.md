---
title: "Điểm nguyên trên các đường cong"
source: content/T8-diophantine-approximation/10-thue-s-unit-equations/09-dsun-integral-points.md
source_hash: "870a74a2"
translator: agent
reviewed_by: ""
---

Những đường cong phẳng $f(x, y) = 0$ nào chứa vô hạn điểm có tọa độ nguyên? Siegel trả lời câu hỏi này vào năm 1929.

::: theorem thm:dsun-siegel (Siegel, phát biểu mà không chứng minh) {lean="none: Mathlib has neither the genus of a curve in this form nor the theorem"}
Cho $C$ là đường cong $f(x, y) = 0$, trong đó $f \in \mathbb{Z}[x, y]$ bất khả quy trên $\mathbb{C}$. Nếu $C$ có vô hạn điểm trong $\mathbb{Z}^2$ thì $C$ có một phép tham số hóa bằng các hàm hữu tỉ, và có nhiều nhất hai điểm ở vô cực trên mô hình trơn của nó.
:::

Đây là **định lý Siegel về điểm nguyên** [@siegel1929]. Nói cách khác, một đường cong có giống ít nhất $1$ có hữu hạn điểm nguyên, và một đường cong có giống $0$ với ít nhất ba điểm ở vô cực cũng vậy. Một phương trình Thue với $n \geq 3$ có $n$ điểm ở vô cực, tức là các hướng tiệm cận của @fig:dsun-cubic. Định lý này không hữu hiệu.

Với các đường cong $y^2 = f(x)$, phương trình phần tử khả nghịch cho một chứng minh trực tiếp. Ta lấy một đa thức bậc ba $f$ có các nghiệm hữu tỉ. T4 xét các điểm nguyên trên các đường cong eliptic nói chung.

::: proposition prop:dsun-hyperelliptic (Ba nghiệm hữu tỉ) {lean="none: rests on the finiteness of the S-unit equation, which is not in Mathlib"}
Cho $f \in \mathbb{Z}[x]$ là một đa thức bậc ba có ba nghiệm hữu tỉ khác nhau. Khi đó $y^2 = f(x)$ chỉ có hữu hạn nghiệm nguyên $x, y$.
:::

::: proof
Viết $f = a(x - r_1)(x - r_2)(x - r_3)$, và đặt $X = ax$, $Y = ay$ và $e_i = ar_i$. Khi đó $Y^2 = a^2f(x) = (X - e_1)(X - e_2)(X - e_3)$. Các $e_i$ là nghiệm của một đa thức monic có hệ số nguyên, nên chúng là số nguyên. Có nhiều nhất ba $X$ với $Y = 0$. Vậy giả sử $Y \neq 0$.

*Các bình phương.* Viết $X - e_i = d_iz_i^2$, trong đó $d_i$ là một số nguyên mang dấu và không có ước chính phương $> 1$. Nếu một số nguyên tố $p$ chia hết $X - e_i$ và $X - e_j$ với $i \neq j$ thì nó chia hết $e_i - e_j$. Nếu $p$ không chia hết hiệu nào trong các hiệu này, nó chia hết nhiều nhất một trong ba thừa số, với số mũ chẵn, vì tích là $Y^2$. Vậy $d_i$ là $\pm$ một tích các số nguyên tố khác nhau chia hết $D = (e_1 - e_2)(e_1 - e_3)(e_2 - e_3)$. Có hữu hạn bộ ba $(d_1, d_2, d_3)$. Cố định một bộ ba.

*Các phần tử khả nghịch.* Đặt $L = \mathbb{Q}(\sqrt{d_1}, \sqrt{d_2}, \sqrt{d_3})$, và gọi $S$ là tập các iđêan nguyên tố của $\mathcal{O}_L$ chia hết $D$. Đặt $w_i = \sqrt{d_i}\,z_i \in \mathcal{O}_L$, khi đó $w_i^2 = X - e_i$. Với $i \neq j$, ta có $(w_i - w_j)(w_i + w_j) = e_j - e_i$. Cả hai thừa số thuộc $\mathcal{O}_L$ và chia hết $D$, nên chúng là phần tử $S$-khả nghịch. Các đồng nhất thức $(w_1 - w_2) + (w_2 - w_3) = w_1 - w_3$ và $(w_1 + w_2) - (w_2 + w_3) = w_1 - w_3$, chia cho $w_1 - w_3$, là hai phương trình $u + v = 1$ trong các phần tử $S$-khả nghịch của $L$. Theo @thm:dsun-s-unit, cả $\frac{w_1 - w_2}{w_1 - w_3}$ lẫn $\frac{w_1 + w_2}{w_1 - w_3}$ nhận hữu hạn giá trị. Tích $\frac{e_2 - e_1}{(w_1 - w_3)^2}$ của chúng cũng vậy, và do đó $w_1 - w_3$ cũng vậy, rồi đến $w_1 + w_3 = \frac{e_3 - e_1}{w_1 - w_3}$, rồi đến $w_1$ và $X = w_1^2 + e_1$.
:::

Với cận của Győry thay cho @thm:dsun-s-unit, chứng minh này hữu hiệu. Với các nghiệm không hữu tỉ, cùng chứng minh này áp dụng được trên trường mà chúng sinh ra, nhờ tính hữu hạn của nhóm lớp.

::: example ex:dsun-congruent (Đường cong y² = x³ - x)
Các điểm nguyên của nó là $(0, 0)$, $(1, 0)$ và $(-1, 0)$. Với $x \leq -2$, giá trị này âm. Với $x \geq 1$, các số $x$ và $x^2 - 1$ nguyên tố cùng nhau và có tích là một số chính phương. Vậy $x^2 - 1 = s^2$, điều này cho $(x - s)(x + s) = 1$, $x = 1$ và $s = 0$.
:::

## Điểm nguyên qua định lý không gian con

Năm 2002, Corvaja và Zannier cho một chứng minh mới của định lý Siegel mà không dùng đa tạp Jacobi [@corvajazannier2002b]. Trường hợp chính của nó là một đường cong có ít nhất ba điểm ở vô cực. Lấy các hàm trên $C$ có các cực ở vô cực với cấp không quá $N$. Tại các điểm nguyên, một cơ sở nhận các giá trị có mẫu số bị chặn. Gần một điểm $P$ ở vô cực, ta chọn một cơ sở khác, gồm các hàm triệt tiêu tại $P$ với các cấp ngày càng cao. Điều này cho các dạng tuyến tính theo cơ sở thứ nhất có tích nhỏ. Định lý không gian con (@thm:dsub-p-adic) đặt các điểm nguyên lên hữu hạn thiết diện siêu phẳng, mỗi thiết diện có hữu hạn điểm. Một đường cong có giống ít nhất $1$ với ít điểm ở vô cực hơn trước hết được thay bằng một phủ không phân nhánh.

::: check chk:dsun-integral-points
1. Trong chứng minh của @prop:dsun-hyperelliptic cho $y^2 = x^3 - x$, những $d_i$ nào có thể xảy ra?
2. Đường cong $x^3 - 2y^3 = 1$ có những điểm nào ở vô cực, và @thm:dsun-siegel nói gì?
3. Vì sao chứng minh của @prop:dsun-hyperelliptic cần ba nghiệm mà không phải hai?
:::
