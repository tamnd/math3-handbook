---
title: "Làm tròn một bất đẳng thức"
source: content/C7-combinatorial-optimization/07-total-unimodularity/06-tuni-chvatal-gomory.md
source_hash: "c23a36f4"
translator: agent
reviewed_by: ""
---

Hãy quay lại xưởng của @ex:tuni-plane. Góc $(\frac94, \frac{15}{4})$ của nó không nguyên. Ta muốn một bất đẳng thức cắt bỏ góc này và giữ lại mọi điểm nguyên. Lấy $\frac34$ của hàng $x + y \le 6$ và $\frac14$ của hàng $5x + 9y \le 45$, rồi cộng lại:
$$ 2x + 3y \le 15.75 . $$
Với $x$ và $y$ nguyên, vế trái là một số nguyên. Vậy nó nhiều nhất là 15, và ta đã chứng minh $2x + 3y \le 15$. Tại góc ấy, vế trái là $15.75$, nên góc này biến mất. Như @fig:tuni-rounding cho thấy, chỉ một đường thẳng này đã cho cả bao nguyên. Góc tốt nhất mới là $(0, 5)$ với giá trị 40.

::: figure fig:tuni-rounding {fig=c7-tuni-rounding width=0.62}
Đường nét đứt $2x + 3y = 15.75$ đi qua góc không nguyên. Không điểm nguyên nào nằm giữa nó và đường nét liền $2x + 3y = 15$, nên ta có thể dời bất đẳng thức vào trong.
:::

## Nhát cắt

::: definition def:tuni-chvatal-gomory (Nhát cắt Chvátal-Gomory) {lean="none: Mathlib không có mặt phẳng cắt"}
Cho $P = \{x \in \mathbb{R}^n : Ax \le b, \ x \ge 0\}$ với $A$ và $b$ nguyên. Với mỗi hàng $y \ge 0$, bất đẳng thức
$$ \lfloor yA \rfloor x \le \lfloor yb \rfloor $$ {#eq:tuni-cut}
là một **nhát cắt Chvátal-Gomory** của $P$. Ở đây $\lfloor yA \rfloor$ được làm tròn xuống ở từng phần tử. Tập $P'$ gồm các điểm của $P$ thỏa mọi nhát cắt này là *bao đóng thứ nhất* (first closure) của $P$. Ta đặt $P^{(0)} = P$ và $P^{(i + 1)} = (P^{(i)})'$, và gọi mỗi bước là một *vòng*. Tập đa diện $P$ cần $t$ vòng nếu $t$ là số nhỏ nhất với $P^{(t)} = P_I$.
:::

::: proposition prop:tuni-closure (Bao đóng thứ nhất) {lean="none: một hệ quả ngắn của định nghĩa"}
Bao đóng thứ nhất là một tập đa diện có dữ liệu nguyên, và $P_I \subseteq P' \subseteq P$.
:::

::: proof
Gọi $x$ là một điểm nguyên của $P$. Vì $x \ge 0$ và $y \ge 0$, ta có $\lfloor yA \rfloor x \le yAx \le yb$. Vế trái là một số nguyên, nên nó nhiều nhất là $\lfloor yb \rfloor$. Vậy $P'$ chứa mọi điểm nguyên của $P$. Nó lồi, nên nó chứa $P_I$.

Viết $y = q + r$ với $q = \lfloor y \rfloor$. Khi đó $\lfloor yA \rfloor = qA + \lfloor rA \rfloor$ và $\lfloor yb \rfloor = qb + \lfloor rb \rfloor$. Vậy nhát cắt của $y$ là tổng của nhát cắt của $r$ và một tổ hợp các hàng của $Ax \le b$. Do đó chỉ các $y$ có phần tử trong $[0, 1)$ là quan trọng. Với các $y$ này, các số nguyên trong $\lfloor yA \rfloor$ và $\lfloor yb \rfloor$ bị chặn, nên chỉ có hữu hạn nhát cắt khác nhau.
:::

Bao đóng này không phụ thuộc vào cách ta mô tả $P$. Giả sử $P$ khác rỗng, $w$ là một hàng nguyên, và $wx \le \delta$ đúng trên $P$. Theo @cor:pldy-valid, có một hàng $y \ge 0$ với $w \le yA$ và $yb \le \delta$. Vậy $w \le \lfloor yA \rfloor$, và trên $P'$ ta có $wx \le \lfloor yA \rfloor x \le \lfloor yb \rfloor \le \lfloor \delta \rfloor$. Nói bằng lời: *với mỗi bất đẳng thức hợp lệ có hệ số nguyên, ta được phép làm tròn vế phải xuống*.

## Các bất đẳng thức bông hoa là nhát cắt

Trong một tam giác, ba điều kiện $x(\delta(v)) \le 1$ với các trọng số $\frac12$ cho $x_{12} + x_{13} + x_{23} \le \frac32$. Sau khi làm tròn, vế phải là 1, và đây là bất đẳng thức của tập lẻ gồm cả ba đỉnh.

::: proposition prop:tuni-blossom-cut (Các bất đẳng thức bông hoa sau một lần làm tròn) {lean="none: Mathlib không có đa diện cặp ghép"}
Cho $G = (V, E)$ là một đồ thị không có khuyên, và cho $P$ được xác định bởi $x(\delta(v)) \le 1$ với $v \in V$ và $x \ge 0$. Với mỗi $U \subseteq V$ có số phần tử lẻ, bất đẳng thức $x(E[U]) \le \frac12 (\lvert U \rvert - 1)$ là một nhát cắt Chvátal-Gomory của $P$. Vậy bao đóng thứ nhất của $P$ là đa diện cặp ghép của $G$.
:::

::: proof
Cho các hàng của các đỉnh trong $U$ trọng số $\frac12$ và các hàng khác trọng số 0. Một cạnh có cả hai đầu trong $U$ nhận hệ số $\frac12 + \frac12 = 1$. Một cạnh có một đầu trong $U$ nhận $\frac12$, và số này được làm tròn xuống 0. Vế phải $\frac12 \lvert U \rvert$ được làm tròn xuống $\frac12 (\lvert U \rvert - 1)$. Theo @thm:mpol-matching-polytope, các bất đẳng thức này cùng với các bất đẳng thức của $P$ mô tả đa diện cặp ghép. Vậy $P'$ nằm trong đa diện cặp ghép, và theo @prop:tuni-closure, $P'$ chứa nó.
:::

Ở đây một vòng là đủ, dù số các tập lẻ là hàm mũ theo $\lvert V \rvert$. Nhưng ta vẫn phải *tìm ra* các trọng số thích hợp.

## Trọng số từ bảng đơn hình

Gomory đã tìm ra những trọng số đọc được từ bảng cuối cùng của phương pháp đơn hình [@gomory1958]. Trong bài toán của xưởng, gọi $s_1$ và $s_2$ là các biến bù của hai hàng. Tại góc tốt nhất, hàng của $y$ là
$$ y - \tfrac54 s_1 + \tfrac14 s_2 = \tfrac{15}{4} . $$
Phần lẻ của các hệ số $-\frac54$ và $\frac14$ là $\frac34$ và $\frac14$. Đó chính là các trọng số ở trên.

::: proposition prop:tuni-gomory (Nhát cắt của Gomory) {lean="none: Mathlib không có phương pháp đơn hình"}
Cho $\bar x$ là một nghiệm cơ sở chấp nhận được của $Ax + s = b$, $x, s \ge 0$, với $A$ và $b$ nguyên. Cho $x_v$ là một ẩn cơ sở có giá trị $\bar x_v$ không nguyên. Gọi $r_i$ là hệ số của biến bù $s_i$ trong hàng của $x_v$ của bảng đơn hình, và đặt $y_i = r_i - \lfloor r_i \rfloor$. Khi đó $\bar x$ vi phạm nhát cắt của $y$.
:::

::: proof
Hàng của $x_v$ là tổ hợp $r(Ax + s) = rb$ của các phương trình ban đầu, vì các hệ số của nó ở các biến bù là $r$. Vậy $rb = \bar x_v$. Từ $y = r - \lfloor r \rfloor$, ta được $\lfloor yA \rfloor = \lfloor rA \rfloor - \lfloor r \rfloor A$ và $\lfloor yb \rfloor = \lfloor \bar x_v \rfloor - \lfloor r \rfloor b$. Đặt $\bar s = b - A\bar x$. Khi đó
$$ \lfloor yA \rfloor \bar x = \lfloor rA \rfloor \bar x - \lfloor r \rfloor (b - \bar s) = \bigl( \lfloor rA \rfloor \bar x + \lfloor r \rfloor \bar s \bigr) - \lfloor r \rfloor b . $$
Trong hàng của $x_v$, hệ số của $x_v$ là 1 và hệ số của các ẩn cơ sở khác là 0, và phép làm tròn không thay đổi các hệ số này. Các ẩn không cơ sở bằng 0. Vậy biểu thức trong ngoặc bằng $\bar x_v$. Nó lớn hơn $\lfloor \bar x_v \rfloor$, nên nhát cắt bị vi phạm.
:::

**Phương pháp mặt phẳng cắt** là vòng lặp của @alg:pldy-cutting-loop với các nhát cắt này: giải bài toán nới lỏng, dừng nếu nghiệm nguyên, nếu không thì thêm một nhát cắt và sửa nghiệm bằng phương pháp đơn hình đối ngẫu của C4. Với bài toán của xưởng, việc chọn hàng rất quan trọng. Nếu dùng hàng của $y$, thì một nhát cắt là đủ. Nếu dùng hàng của $x$, thì chương trình cần ba nhát cắt:

| các nhát cắt đến lúc này | giá trị |
| --- | --- |
| chưa có | $41.25$ |
| $4x + 7y \le 35$ | $41$ |
| và $3x + 5y \le 25$ | $40.5$ |
| và $2x + 3y \le 15$ | $40$ |

Nếu chọn cẩn thận các hàng và các phép đổi cơ sở, thì phương pháp dừng sau hữu hạn nhát cắt. Ta phát biểu điều này mà không chứng minh [@schrijver1986, Chương 23].

## Cần bao nhiêu vòng?

Các vòng có luôn kết thúc không? Có. Với một đa diện lồi, đây là một định lý của Chvátal [@chvatal1973a], và Schrijver đã chứng minh nó cho mọi tập đa diện hữu tỉ [@schrijver1980]: *có một số $t$ với $P^{(t)} = P_I$*. Ta phát biểu định lý này mà không chứng minh. @exr:tuni-cube-rounds hướng dẫn bạn chứng minh điều này cho các tập đa diện trong hình lập phương $0 \le x \le 1$, khi đó $t$ bị chặn bởi một đa thức theo $n$ [@eisenbrandschulz2003]. Không có hình lập phương thì không có cận nào chỉ phụ thuộc vào $n$. Trong @exr:tuni-long-triangle, bạn tìm những tam giác trong mặt phẳng cần số vòng lớn tùy ý.

::: pitfall pit:tuni-floor-sign (Làm tròn vế trái cần điều kiện về dấu)
Ta được phép làm tròn xuống các hệ số ở vế trái chỉ vì $x \ge 0$. Nếu một ẩn có thể âm, thì hệ số của nó trong $yA$ phải nguyên ngay từ đầu. Nếu ta vẫn làm tròn hệ số không nguyên, thì từ $\frac12 x \le -\frac12$ ta sẽ được $0 \le -1$, dù $x = -1$ là một nghiệm.
:::

::: check chk:tuni-chvatal-gomory
1. Bạn được nhát cắt nào từ $3x + 5y \le 11$ với trọng số $\frac13$? Còn với $\frac15$ thì sao?
2. Các trọng số $(\frac34, \frac14)$ đã cho bao nguyên của bài toán của xưởng. Các trọng số $(\frac74, \frac14)$ cho nhát cắt nào, và vì sao nhát cắt đó không nói gì mới?
3. Với những chu trình nào thì bất đẳng thức $x(E) \le \frac12(k - 1)$ là mới, so với các bất đẳng thức $x(\delta(v)) \le 1$?
4. Vì sao $P' = P$ nếu $P$ là nguyên?
:::
