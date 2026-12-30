---
title: "Giá trị và điểm yên ngựa"
source: content/C21-game-theory/02-zero-sum-games/02-zsum-saddle.md
source_hash: "45df2c97"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với các trò chơi bất kỳ, hữu hạn hay vô hạn, vì các mục sau cần mức tổng quát này.

::: definition def:zsum-zero-sum-game (Trò chơi tổng bằng không) {lean="none: không dự định nối với Lean"}
Một **trò chơi tổng bằng không** của hai người chơi là một bộ ba $(X, Y, u)$ gồm hai tập khác rỗng $X$ và $Y$ và một hàm $u \colon X \times Y \to \mathbb{R}$. Người chơi 1 chọn $x \in X$, cùng lúc đó người chơi 2 chọn $y \in Y$, và người chơi 2 trả $u(x, y)$ cho người chơi 1. *Trò chơi hỗn hợp* của một ma trận $A$ cỡ $m \times n$ là trò chơi tổng bằng không $(\Delta_m, \Delta_n, u)$ với $u(x, y) = x^{\mathsf T} A y$.
:::

Vậy người chơi 1 muốn $u$ lớn và người chơi 2 muốn $u$ nhỏ. Một trò chơi hữu hạn mà các lợi ích có tổng bằng không là một trò chơi hai ma trận $(A, -A)$, và mở rộng hỗn hợp của nó là trò chơi hỗn hợp của $A$. Các trò chơi ma trận của @def:lpsx-matrix-game là các trò chơi hỗn hợp theo nghĩa này, nhưng C4 viết $P$ cho ma trận, $y \in \Delta_m$ cho người chơi hàng và $x \in \Delta_n$ cho người chơi cột. Ta viết $A$, viết $x$ cho người chơi hàng và $y$ cho người chơi cột, và ta chỉ đổi sang các chữ của C4 khi trích dẫn C4.

::: definition def:zsum-lower-upper-value (Giá trị dưới, giá trị trên và giá trị) {lean="none: không dự định nối với Lean"}
Cho $(X, Y, u)$ là một trò chơi tổng bằng không. **Giá trị dưới** và **giá trị trên** của nó là
$$ \underline{v} = \sup_{x \in X} \inf_{y \in Y} u(x, y) , \qquad \overline{v} = \inf_{y \in Y} \sup_{x \in X} u(x, y) , $$ {#eq:zsum-values}
là các số trong $[-\infty, \infty]$. Nếu $\underline{v} = \overline{v}$ và số $v$ chung này hữu hạn, thì $v$ là **giá trị của trò chơi**, và ta nói rằng trò chơi có giá trị. Khi đó $x^* \in X$ là một **chiến lược tối ưu** của người chơi 1 nếu $\inf_y u(x^*, y) = v$, và $y^* \in Y$ là một chiến lược tối ưu của người chơi 2 nếu $\sup_x u(x, y^*) = v$. Ta viết $X^*$ và $Y^*$ cho các tập chiến lược tối ưu.
:::

Chiến lược $x$ bảo đảm cho người chơi 1 lượng $\inf_y u(x, y)$, dù người chơi 2 chọn gì. Vậy giá trị dưới là cận trên đúng của những gì người chơi 1 có thể bảo đảm, và tương tự, giá trị trên là cận dưới đúng của các mức mà người chơi 2 có thể giữ người chơi 1 không vượt quá. Luôn luôn
$$ \underline{v} \le \overline{v} . $$ {#eq:zsum-lower-upper}
Đây là @prop:ldual-minimax-inequality với hai chữ $x$ và $y$ đổi chỗ cho nhau và $F(y, x) = u(x, y)$. Nói bằng lời: những gì người chơi 1 có thể bảo đảm không vượt quá mức mà người chơi 2 có thể giữ người chơi 1 không vượt quá.

::: definition def:zsum-saddle-point (Điểm yên ngựa của trò chơi) {lean="none: không dự định nối với Lean"}
Một **điểm yên ngựa của trò chơi** $(X, Y, u)$ là một cặp $(x^*, y^*) \in X \times Y$ với
$$ u(x, y^*) \le u(x^*, y^*) \le u(x^*, y) \qquad \text{với mọi } x \in X , \ y \in Y . $$ {#eq:zsum-saddle}
:::

Vậy $x^*$ là một phản ứng tốt nhất với $y^*$ và $y^*$ là một phản ứng tốt nhất với $x^*$: một điểm yên ngựa là một [[nash-equilibrium|cân bằng Nash]] thuần của trò chơi có các lợi ích $u$ và $-u$. Tên gọi này không liên quan đến các điểm tới hạn không phải cực trị của giải tích. Nó đến từ hình dạng của đồ thị của $u$ gần $(x^*, y^*)$: đi lên theo một hướng và đi xuống theo hướng kia.

::: proposition prop:zsum-saddle (Điểm yên ngựa và giá trị) {lean="none: không dự định nối với Lean"}
Cho $(X, Y, u)$ là một trò chơi tổng bằng không.

1. Trò chơi có một điểm yên ngựa khi và chỉ khi nó có giá trị và cả hai người chơi đều có chiến lược tối ưu.
2. Khi đó, tập các điểm yên ngựa là $X^* \times Y^*$, và $u(x^*, y^*) = v$ tại mỗi điểm yên ngựa.
:::

::: proof
Cho $(x^*, y^*)$ là một điểm yên ngựa, và đặt $c = u(x^*, y^*)$. Theo bất đẳng thức bên phải của @eq:zsum-saddle, $\inf_y u(x^*, y) \ge c$, và $y = y^*$ cho thấy cận dưới đúng đó bằng $c$. Vậy $\underline{v} \ge c$. Tương tự, $\sup_x u(x, y^*) = c$ và $\overline{v} \le c$. Cùng với @eq:zsum-lower-upper, ta có $\underline{v} = \overline{v} = c$. Vậy trò chơi có giá trị $c$, và $x^* \in X^*$ và $y^* \in Y^*$.

Ngược lại, cho trò chơi có giá trị $v$, và cho $x^* \in X^*$ và $y^* \in Y^*$. Với mọi $x$ và $y$,
$$ u(x, y^*) \le \sup_{x'} u(x', y^*) = v = \inf_{y'} u(x^*, y') \le u(x^*, y) . $$
Với $x = x^*$ và $y = y^*$, điều này cho $u(x^*, y^*) = v$, và khi đó nó chính là @eq:zsum-saddle. Vậy mọi cặp trong $X^* \times Y^*$ đều là điểm yên ngựa, và theo đoạn thứ nhất, mọi điểm yên ngựa đều nằm trong $X^* \times Y^*$ và có lợi ích $v$.
:::

Vậy mọi điểm yên ngựa cho cùng một lợi ích, và các điểm yên ngựa có thể ghép lẫn với nhau: nếu $(x, y)$ và $(x', y')$ là các điểm yên ngựa thì $(x, y')$ và $(x', y)$ cũng vậy. Điều này sai với các cân bằng của các trò chơi tổng quát, như trận chiến giới tính của Chương 1 cho thấy.

::: example ex:zsum-pure-saddle (Một điểm yên ngựa thuần)
Cho $X = Y = \{ 1, 2, 3 \}$ và $u(i, j) = a_{ij}$ với
$$ A = \begin{pmatrix} 4 & 1 & 3 \\ 2 & 0 & 1 \\ 5 & 1 & 2 \end{pmatrix} . $$
Các giá trị nhỏ nhất của các hàng là $1$, $0$ và $1$, nên $\underline{v} = 1$. Các giá trị lớn nhất của các cột là $5$, $1$ và $3$, nên $\overline{v} = 1$. Trò chơi có giá trị $1$ với $X^* = \{ 1, 3 \}$ và $Y^* = \{ 2 \}$, và các điểm yên ngựa là $(1, 2)$ và $(3, 2)$: đó là các phần tử nhỏ nhất trong hàng của mình và lớn nhất trong cột của mình.
:::

Phần lớn các trò chơi không có điểm yên ngựa trong các chiến lược thuần. Trong trò khớp đồng xu, với $A = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$, mọi hàng có giá trị nhỏ nhất $-1$ và mọi cột có giá trị lớn nhất $1$, nên $\underline{v} = -1 < 1 = \overline{v}$. Người chơi phải đi trước, hoặc người có lựa chọn bị biết trước, sẽ thua. Trong trò chơi hỗn hợp, các đồng xu $x = y = (\frac12, \frac12)$ cho $u(x, y') = u(x', y) = 0$ với mọi $x'$ và $y'$, nên chúng lập thành một điểm yên ngựa và giá trị là $0$. Mục tiếp theo chỉ ra rằng điều này luôn xảy ra trong các trò chơi hỗn hợp.

::: check chk:zsum-saddle
1. Tìm $\underline{v}$ và $\overline{v}$ cho trò chơi thuần với $A = \begin{pmatrix} 3 & 0 \\ 1 & 2 \end{pmatrix}$.
2. Vì sao trò chơi $X = Y = \mathbb{N}$ với $u(x, y) = x$ không có giá trị?
:::
