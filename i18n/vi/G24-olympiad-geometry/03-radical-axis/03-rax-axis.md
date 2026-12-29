---
title: "Trục đẳng phương"
source: content/G24-olympiad-geometry/03-radical-axis/03-rax-axis.md
source_hash: "dcbf1abb"
translator: agent
reviewed_by: ""
---

Chứng minh của @ex:rax-two-chords chỉ cần một điểm có cùng phương tích đối với hai đường tròn. Bây giờ ta tìm mọi điểm như thế. Hai đường tròn khác nhau có cùng tâm thì không có điểm nào như vậy. Tại mọi điểm, hiệu của hai phương tích bằng hiệu các bình phương của hai bán kính, và hiệu này khác không. Khi hai tâm khác nhau, hiệu của hai phương tích là một hàm số bậc nhất theo vị trí của điểm.

## Hiệu của hai phương tích

::: lemma lem:rax-difference (Hiệu của hai phương tích) {lean="none: G24 không viết Lean"}
Cho $\Gamma_1$ và $\Gamma_2$ là hai đường tròn có tâm $O_1 \ne O_2$ và bán kính $\rho_1$ và $\rho_2$, và đặt $d = \lvert O_1 O_2 \rvert$. Trên đường thẳng $O_1 O_2$, với chiều dương từ $O_1$ đến $O_2$, gọi $K$ là điểm có
$$ \overline{O_1 K} = \frac{d^2 + \rho_1^2 - \rho_2^2}{2d} , $$
và gọi $\ell$ là đường thẳng đi qua $K$ và vuông góc với $O_1 O_2$. Với một điểm $P$, gọi $F$ là chân đường vuông góc kẻ từ $P$ đến $O_1 O_2$, và đặt $\delta(P) = \overline{KF}$. Khi đó
$$ \operatorname{pow}(P, \Gamma_1) - \operatorname{pow}(P, \Gamma_2) = 2d \, \delta(P) . $$
:::

Số $\delta(P)$ là khoảng cách từ $P$ đến $\ell$ kèm theo dấu: nó dương khi $P$ nằm về phía của $\ell$ mà chiều từ $O_1$ đến $O_2$ hướng tới.

::: proof
Theo @thm:pyt-similar trong các tam giác $PFO_1$ và $PFO_2$, có góc vuông tại $F$, ta được $\lvert PO_i \rvert^2 = \lvert PF \rvert^2 + \lvert FO_i \rvert^2$ với $i = 1, 2$. Điều này cũng đúng khi $P = F$ hoặc $F = O_i$. Vậy hiệu của hai phương tích là $\lvert FO_1 \rvert^2 - \lvert FO_2 \rvert^2 - \rho_1^2 + \rho_2^2$. Lấy cái thước trên $O_1 O_2$ với $O_1$ ở số $0$ và $O_2$ ở số $d$, và cho $F$ ở số $x$. Khi đó $\lvert FO_1 \rvert^2 - \lvert FO_2 \rvert^2 = x^2 - (x - d)^2 = 2dx - d^2$. Với $k = \overline{O_1 K}$, hiệu của hai phương tích trở thành $2dx - (d^2 + \rho_1^2 - \rho_2^2) = 2d(x - k)$, và $x - k = \overline{KF}$.
:::

## Trục đẳng phương ở mỗi vị trí

::: definition def:rax-radical-axis (Trục đẳng phương) {lean="none: G24 không viết Lean; trục đẳng phương không có trong Mathlib"}
Cho $\Gamma_1$ và $\Gamma_2$ là hai đường tròn có tâm khác nhau. Tập hợp các điểm $P$ với $\operatorname{pow}(P, \Gamma_1) = \operatorname{pow}(P, \Gamma_2)$ là **trục đẳng phương** của $\Gamma_1$ và $\Gamma_2$.
:::

Hai đường tròn *tiếp xúc* với nhau khi chúng có đúng một điểm chung.

::: theorem thm:rax-radical-axis (Trục đẳng phương) {lean="none: G24 không viết Lean; trục đẳng phương không có trong Mathlib"}
Cho $\Gamma_1$ và $\Gamma_2$ là hai đường tròn có tâm khác nhau.

(a) Trục đẳng phương là đường thẳng $\ell$ của @lem:rax-difference. Nó vuông góc với đường nối tâm.

(b) Nếu hai đường tròn cắt nhau tại hai điểm $X$ và $Y$ thì trục đẳng phương là đường thẳng $XY$.

(c) Nếu hai đường tròn tiếp xúc với nhau tại $T$ thì $T$ nằm trên đường nối tâm, và trục đẳng phương là tiếp tuyến chung tại $T$.

(d) Nếu hai đường tròn không có điểm chung thì mọi điểm của trục đẳng phương đều nằm bên ngoài cả hai đường tròn.

(e) Từ một điểm của trục đẳng phương nằm bên ngoài hai đường tròn, các đoạn tiếp tuyến kẻ đến hai đường tròn dài bằng nhau.
:::

@fig:rax-axis cho thấy ba vị trí.

::: figure fig:rax-axis {fig=g24-rax-axis width=1.0}
Trục đẳng phương, vẽ bằng nét đứt, của hai đường tròn cắt nhau, tiếp xúc với nhau, và không có điểm chung. Trong mỗi hình, trục vuông góc với đường nối tâm. Trong hình thứ ba, trục đi qua khoảng giữa hai đường tròn.
:::

::: proof
(a) Theo @lem:rax-difference, hai phương tích bằng nhau khi và chỉ khi $\delta(P) = 0$, tức là khi chân đường vuông góc $F$ là $K$. Điều này đúng với các điểm của $\ell$ và chỉ với các điểm đó.

(b) Hai điểm $X$ và $Y$ có phương tích $0$ đối với cả hai đường tròn, nên chúng nằm trên $\ell$. Hai điểm khác nhau xác định một đường thẳng, nên $\ell = XY$.

(c) Giả sử $T$ không nằm trên đường thẳng $O_1 O_2$. Gọi $F$ là chân đường vuông góc kẻ từ $T$ đến đường thẳng này, và gọi $T'$ là điểm sao cho $F$ là trung điểm của $TT'$. Theo @thm:pyt-similar, $\lvert O_i T' \rvert^2 = \lvert O_i F \rvert^2 + \lvert FT' \rvert^2 = \lvert O_i T \rvert^2$ với $i = 1, 2$, nên $T' \ne T$ là một điểm chung thứ hai. Điều này sai, nên $T$ nằm trên $O_1 O_2$. Điểm $T$ có phương tích $0$ đối với cả hai đường tròn, nên $T$ nằm trên $\ell$, và $T = K$. Vậy $\ell$ vuông góc với các bán kính $O_1 T$ và $O_2 T$ tại $T$, và theo @thm:cir-tangent-radius (a), nó tiếp xúc với cả hai đường tròn tại $T$.

(d) Một điểm của $\ell$ nằm trên $\Gamma_1$ có phương tích $0$ đối với $\Gamma_1$, nên cũng có phương tích $0$ đối với $\Gamma_2$, và nó là một điểm chung. Vậy $\ell$ không gặp $\Gamma_1$. Khoảng cách từ $O_1$ đến $\ell$ là $\lvert O_1 K \rvert$, nên theo @prop:cir-line-distance, $\lvert O_1 K \rvert > \rho_1$. Với $P$ nằm trên $\ell$, @thm:pyt-similar cho $\lvert O_1 P \rvert^2 = \lvert O_1 K \rvert^2 + \lvert KP \rvert^2 > \rho_1^2$. Với $\Gamma_2$ cũng vậy.

(e) Theo @prop:rax-power, bình phương của mỗi đoạn tiếp tuyến là phương tích của điểm đó đối với đường tròn tương ứng.
:::

Hai đường tròn có tâm khác nhau và không có điểm chung thì không có dây cung chung, nhưng chúng vẫn có trục đẳng phương. Lý do nằm ở @lem:rax-difference: hiệu của hai phương tích là một hàm số bậc nhất theo vị trí của điểm, và nó bằng không trên cả một đường thẳng. @exr:rax-construct-axis dựng đường thẳng này bằng thước và compa.

::: pitfall pit:rax-tangent-circles (Hai đường tròn tiếp xúc)
Với hai đường tròn tiếp xúc với nhau tại $T$, cụm từ “đường thẳng đi qua các điểm chung” không có nghĩa, vì chỉ có một điểm chung. Một chứng minh gọi trục đẳng phương là $XY$ phải xét riêng trường hợp này. Theo phần (c), trục là tiếp tuyến chung tại $T$, và một tích $\overline{PX} \cdot \overline{PY}$ trở thành $\lvert PT \rvert^2$.
:::

## Trung điểm của một tiếp tuyến chung

::: example ex:rax-tangent-midpoint (Dây cung chung chia đôi một tiếp tuyến chung)
Hai đường tròn $\Gamma_1$ và $\Gamma_2$ cắt nhau tại hai điểm $X$ và $Y$. Một tiếp tuyến chung tiếp xúc với $\Gamma_1$ tại $S$ và với $\Gamma_2$ tại $T$, với $S \ne T$. Chứng minh rằng đường thẳng $XY$ đi qua trung điểm của $ST$.
:::

*Từ hình vẽ đến ý tưởng.* Đường thẳng $XY$ là trục đẳng phương. Từ trung điểm $M$ của $ST$, hai đoạn tiếp tuyến $MS$ và $MT$ kẻ đến hai đường tròn dài bằng nhau. Đọc phần (e) theo chiều ngược lại, ta thấy $M$ nằm trên trục.

::: proof
Gọi $M$ là trung điểm của $ST$. Đường thẳng $MS$ tiếp xúc với $\Gamma_1$ tại $S$, nên @prop:rax-power cho $\operatorname{pow}(M, \Gamma_1) = \lvert MS \rvert^2$. Theo cùng cách đó, $\operatorname{pow}(M, \Gamma_2) = \lvert MT \rvert^2$. Hai số này bằng nhau, nên $M$ nằm trên trục đẳng phương, tức là đường thẳng $XY$ theo @thm:rax-radical-axis (b).
:::

@exr:rax-tangent-midpoints xét mọi tiếp tuyến chung của hai đường tròn.

::: check chk:rax-axis
1. Tìm trục đẳng phương của hai đường tròn $x^2 + y^2 = 9$ và $(x - 5)^2 + y^2 = 1$. Hai đường tròn này có cắt nhau không?
2. Hai đường tròn có bán kính $5$ và $3$, và hai tâm cách nhau $8$. Điểm $K$ nằm ở đâu? Giải thích câu trả lời bằng phần (c).
3. Hai đường tròn không có điểm chung. Một điểm nằm bên trong một trong hai đường tròn có thể có phương tích bằng nhau đối với cả hai không?
:::
