---
title: "Giải các trò chơi ma trận"
source: content/C21-game-theory/02-zero-sum-games/04-zsum-solving.md
source_hash: "24f1bf80"
translator: agent
reviewed_by: ""
---

@alg:lpsx-game giải mọi trò chơi ma trận bằng một quy hoạch tuyến tính, và hàm `Solve` của gói `examples/C21/zerosum` làm việc này bằng số học chính xác. Các trò chơi nhỏ cũng có thể giải bằng tay. Các công cụ là một phép thử tính tối ưu, tính đối xứng, và một hình vẽ cho các trò chơi có hai hàng. Trong mục này, $A$ là một ma trận cỡ $m \times n$ với giá trị $v = \mathrm{val}(A)$.

::: proposition prop:zsum-equalizer (Phép thử cho các chiến lược tối ưu) {lean="none: không dự định nối với Lean"}
1. $X^* = \{ x \in \Delta_m : x^{\mathsf T} A \ge v \mathbf 1^{\mathsf T} \}$ và $Y^* = \{ y \in \Delta_n : A y \le v \mathbf 1 \}$. Chúng là các đa diện lồi khác rỗng.
2. Cho $x \in X^*$ và $y \in Y^*$. Khi đó $(A y)_i = v$ với mọi $i$ có $x_i > 0$, và $(x^{\mathsf T} A)_j = v$ với mọi $j$ có $y_j > 0$.
3. Cho $x \in \Delta_m$, $y \in \Delta_n$ và $w \in \mathbb{R}$ thỏa $x^{\mathsf T} A \ge w \mathbf 1^{\mathsf T}$ và $A y \le w \mathbf 1$. Khi đó $w = v$, $x \in X^*$ và $y \in Y^*$.
:::

::: proof
Phần 1 là @def:zsum-lower-upper-value cùng với @eq:zsum-pure-reply. Các tập này được cho bởi hữu hạn bất đẳng thức tuyến tính và nằm trong một đơn hình, nên chúng là các đa diện lồi, và chúng khác rỗng theo @thm:zsum-minimax. Với phần 2, phần 1 cho $v \le x^{\mathsf T} A y \le v$, nên $v = \sum_i x_i (A y)_i$ là một trung bình của các số $(A y)_i \le v$ với các trọng số $x_i$, do đó $(A y)_i = v$ ở mọi chỗ có $x_i > 0$. Nửa còn lại cũng vậy. Với phần 3, $w \le \min_j (x^{\mathsf T} A)_j \le v \le \max_i (A y)_i \le w$, nên cả bốn số bằng nhau.
:::

Phần 3 là phép thử mà ta dùng nhiều nhất: để kiểm tra một phỏng đoán, hãy tính $x^{\mathsf T} A$ và $A y$. Phần 2 nói rằng, trước một chiến lược tối ưu của người chơi kia, mỗi chiến lược thuần trong giá của một chiến lược tối ưu cho đúng bằng giá trị. Đây là điều kiện về giá của Chương 1 cho các trò chơi tổng bằng không.

::: definition def:zsum-equalizing (Chiến lược san bằng) {lean="none: không dự định nối với Lean"}
Một chiến lược $x \in \Delta_m$ là một **chiến lược san bằng** của người chơi 1 nếu mọi thành phần của $x^{\mathsf T} A$ bằng nhau. Một chiến lược $y \in \Delta_n$ là chiến lược san bằng của người chơi 2 nếu mọi thành phần của $A y$ bằng nhau.
:::

Nếu cả hai người chơi đều có chiến lược san bằng, phần 3 cho thấy chúng là tối ưu và thành phần chung là giá trị. Trong trò trốn tìm với các xác suất tìm thấy $d_1, \dots, d_m > 0$, chiến lược có $x_i$ tỉ lệ với $1/d_i$ là chiến lược san bằng cho cả hai người chơi, với mọi thành phần bằng $1 / \sum_k (1/d_k)$. Điều này chứng minh các khẳng định của @sec:zsum-opening. Một chiến lược san bằng của chỉ một người chơi không nhất thiết tối ưu: với các hàng $(1, 0)$, $(0, 1)$ và $(0, 0)$, hàng thứ ba là chiến lược san bằng với lợi ích $0$, trong khi giá trị là $\frac12$.

::: proposition prop:zsum-symmetric (Trò chơi đối xứng) {lean="none: không dự định nối với Lean"}
Cho $A$ là một ma trận vuông với $A^{\mathsf T} = -A$. Khi đó $\mathrm{val}(A) = 0$, và hai người chơi có cùng các chiến lược tối ưu.
:::

::: proof
Với mỗi $x$, $x^{\mathsf T} A x = (x^{\mathsf T} A x)^{\mathsf T} = -x^{\mathsf T} A x$, nên $x^{\mathsf T} A x = 0$. Do đó $\min_y x^{\mathsf T} A y \le 0$ với mỗi $x$, và $v \le 0$. Tương tự, $\max_x x^{\mathsf T} A y \ge y^{\mathsf T} A y = 0$, và $v \ge 0$. Một chiến lược $x$ là tối ưu cho người chơi 1 khi $x^{\mathsf T} A y \ge 0$ với mọi $y$. Vì $x^{\mathsf T} A y = -y^{\mathsf T} A x$, điều này đúng khi và chỉ khi $y^{\mathsf T} A x \le 0$ với mọi $y$, tức là khi $x$ tối ưu cho người chơi 2.
:::

Một trò chơi trong đó hai người chơi có cùng các chiến lược và đổi vai cho nhau một cách công bằng có một ma trận như vậy, và mệnh đề nói rằng trò chơi đó công bằng.

::: example ex:zsum-morra (Trò Morra hai ngón)
Mỗi người chơi giơ một hoặc hai ngón tay và cùng lúc đó nói ra một phỏng đoán về số ngón tay của người kia. Nếu đúng một người đoán đúng, người kia trả cho người đó tổng số ngón tay đã giơ; nếu không, không ai trả. Một chiến lược là một cặp (giơ, đoán). Với thứ tự $(1, 1)$, $(1, 2)$, $(2, 1)$, $(2, 2)$,
$$ A = \begin{pmatrix} 0 & 2 & -3 & 0 \\ -2 & 0 & 0 & 3 \\ 3 & 0 & 0 & -4 \\ 0 & -3 & 4 & 0 \end{pmatrix} . $$
Ở đây $A^{\mathsf T} = -A$, nên giá trị là $0$. Đặt $x = (0, p, 1 - p, 0)$. Khi đó $x^{\mathsf T} A = (3 - 5p, 0, 0, 7p - 4)$, và vectơ này $\ge 0$ khi và chỉ khi $\frac47 \le p \le \frac35$. Theo phần 1 của @prop:zsum-equalizer, mỗi chiến lược như vậy là tối ưu, và theo @prop:zsum-symmetric, nó tối ưu cho cả hai người chơi. Vậy một người chơi giỏi giơ một ngón và đoán hai, hoặc giơ hai và đoán một, với xác suất của cách thứ nhất nằm giữa $\frac47$ và $\frac35$. Ở đây các tập tối ưu không phải là các điểm đơn.
:::

## Trò chơi có hai hàng

Khi $m = 2$, viết $x = (t, 1 - t)$ với $t \in [0, 1]$. Trước cột $j$, người chơi 1 nhận $L_j(t) = t a_{1j} + (1 - t) a_{2j}$, một đường thẳng theo $t$. Theo @eq:zsum-pure-reply, chiến lược $x$ bảo đảm bao dưới $g(t) = \min_j L_j(t)$, và $v = \max_t g(t)$. Hàm $g$ lõm và tuyến tính từng khúc, nên giá trị lớn nhất của nó đạt tại $t = 0$, tại $t = 1$ hoặc tại chỗ hai đường thẳng cắt nhau. Các đường thẳng đi qua điểm cao nhất cho biết người chơi 2 nên trộn những cột nào.

::: example ex:zsum-two-by-four (Một trò chơi $2 \times 4$)
Cho
$$ A = \begin{pmatrix} 0 & 3 & 2 & 5 \\ 4 & 1 & 3 & 0 \end{pmatrix} , $$
nên $L_1 = 4 - 4t$, $L_2 = 1 + 2t$, $L_3 = 3 - t$ và $L_4 = 5t$. @fig:zsum-two-by-n vẽ bao dưới. Điểm cao nhất của nó ở $t = \frac12$, nơi $L_1$ và $L_2$ cắt nhau với giá trị $2$, trong khi ở đó $L_3 = L_4 = \frac52$. Vậy ta đoán rằng người chơi 2 trộn các cột $1$ và $2$, và phương trình $3 (1 - q) = 4q + (1 - q)$ san bằng hai hàng cho $q = \frac13$. Với $x = (\frac12, \frac12)$ và $y = (\frac13, \frac23, 0, 0)$,
$$ x^{\mathsf T} A = \left( 2, 2, \tfrac52, \tfrac52 \right) , \qquad A y = (2, 2)^{\mathsf T} , $$
nên theo phần 3 của @prop:zsum-equalizer, giá trị là $2$ và cả hai chiến lược đều tối ưu.
:::

::: figure fig:zsum-two-by-n {fig=c21-zsum-two-by-n width=0.7}
Bốn đường thẳng $L_j(t)$ của @ex:zsum-two-by-four và bao dưới của chúng (màu nhấn). Điểm cao nhất của bao dưới ở $t = \frac12$ với độ cao $2$, nơi các đường thẳng của các cột $1$ và $2$ cắt nhau. Điểm cao nhất này là giá trị, và $x = (\frac12, \frac12)$ là chiến lược tối ưu của người chơi 1.
:::

Cùng hình vẽ đó giải các trò chơi có hai cột: khi đó người chơi 2 cực tiểu hóa bao trên $\max_i$ của $m$ đường thẳng.

::: example ex:zsum-blotto (Đại tá Blotto)
Trong một **trò chơi Đại tá Blotto**, hai đại tá chia các đơn vị quân của mình cho các chiến trường. Mỗi chiến trường thuộc về đại tá có nhiều đơn vị hơn ở đó, và một chiến trường có số quân bằng nhau là hòa. Lợi ích của đại tá A là số chiến trường ông thắng trừ đi số chiến trường ông thua. Cho A có $3$ đơn vị và B có $2$ đơn vị trên hai chiến trường. Các chiến lược của A là $(3, 0)$, $(2, 1)$, $(1, 2)$, $(0, 3)$, và của B là $(2, 0)$, $(1, 1)$, $(0, 2)$. Ma trận là
$$ A = \begin{pmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix} . $$
Hàng thứ hai không nhỏ hơn hàng thứ nhất, và hàng thứ ba không nhỏ hơn hàng thứ tư, nên A không mất gì nếu ông không bao giờ dồn mọi đơn vị vào một chiến trường. Khi bỏ hai hàng này, cột giữa không nhỏ hơn hai cột kia, nên B không nên chia quân. Với $x = (0, \frac12, \frac12, 0)$ và $y = (\frac12, 0, \frac12)$, ta có $x^{\mathsf T} A = (\frac12, 1, \frac12)$ và $A y = \frac12 \mathbf 1$. Vậy giá trị là $\frac12$. Đại tá mạnh hơn thắng trung bình, nhưng B giữ ông chỉ được nửa chiến trường bằng cách dồn mọi đơn vị của mình vào một chiến trường được chọn bằng một đồng xu cân đối.
:::

::: check chk:zsum-solving
1. Chứng minh rằng $x = (\frac12, \frac12)$ là chiến lược san bằng cho cả hai người chơi trong trò khớp đồng xu, và suy ra rằng nó tối ưu.
2. Trong @ex:zsum-two-by-four, vì sao người chơi 2 không bao giờ dùng các cột $3$ và $4$ trong một chiến lược tối ưu?
3. Tìm giá trị của trò chơi đối xứng kéo, búa, bao.
:::
