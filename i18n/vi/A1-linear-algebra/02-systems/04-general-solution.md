---
title: Tập nghiệm
source: content/A1-linear-algebra/02-systems/04-general-solution.md
source_hash: "e50f0832"
translator: agent
reviewed_by: ""
---

Hai mặt phẳng không song song trong không gian cắt nhau theo một đường thẳng. Lấy hai mặt phẳng $x + y + z = 3$ và $x - y + 3z = 1$, rồi rút gọn hàng ma trận mở rộng của chúng. Bước $R_2 \to R_2 - R_1$ cho hàng $(0, -2, 2, -2)$, bước $R_2 \to -\frac{1}{2}R_2$ biến nó thành $(0, 1, -1, 1)$, và $R_1 \to R_1 - R_2$ khử cột 2:

$$ \left[\begin{array}{rrr|r} 1 & 1 & 1 & 3 \\ 1 & -1 & 3 & 1 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & 1 & 1 & 3 \\ 0 & -2 & 2 & -2 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & 0 & 2 & 2 \\ 0 & 1 & -1 & 1 \end{array}\right]. $$

Các biến trụ là $x$ và $y$, còn $z$ là biến tự do. Các hàng cho $x = 2 - 2z$ và $y = 1 + z$, nên nghiệm là các điểm

$$ \begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 2 - 2z \\ 1 + z \\ z \end{bmatrix} = \begin{bmatrix} 2 \\ 1 \\ 0 \end{bmatrix} + z \begin{bmatrix} -2 \\ 1 \\ 1 \end{bmatrix}, \qquad z \in \mathbb{R}. $$ {#eq:line-of-solutions}

Đây là dạng tham số của một đường thẳng, với biến tự do làm tham số. @fig:free-variable-line vẽ hai mặt phẳng và đánh dấu vài điểm của đường thẳng. Điểm $(2, 1, 0)$ ứng với $z = 0$, và vectơ $(-2, 1, 1)$ chỉ phương của đường thẳng. Vectơ đó là nghiệm đặc biệt của hệ thuần nhất $x + y + z = 0$, $x - y + 3z = 0$. Mục này chứng minh rằng mọi tập nghiệm đều có dạng như @eq:line-of-solutions: một nghiệm, cộng với mọi nghiệm của hệ thuần nhất.

::: figure fig:free-variable-line {fig=a1-free-variable-line width=0.5}
Hai mặt phẳng $x + y + z = 3$ và $x - y + 3z = 1$ cắt nhau theo đường thẳng gồm các điểm $(2 - 2z, 1 + z, z)$. Mỗi giá trị của biến tự do $z$ cho một điểm của đường thẳng.
:::

## Khi nào hệ có nghiệm

Một hệ phương trình tuyến tính là **tương thích** nếu nó có ít nhất một nghiệm, và không tương thích nếu nó vô nghiệm. Rút gọn hàng cho biết trường hợp nào xảy ra. Đổi vế phải cuối cùng của @eq:free-example từ 5 thành 6 và lặp lại các bước của @ex:gauss-jordan:

$$ \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 2 & 6 & 1 & 7 & 4 \\ 1 & 3 & 2 & 8 & 6 \end{array}\right] \longrightarrow \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 0 & 0 & 1 & 3 & 2 \\ 0 & 0 & 2 & 6 & 5 \end{array}\right] \longrightarrow \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 0 & 0 & 1 & 3 & 2 \\ 0 & 0 & 0 & 0 & 1 \end{array}\right]. $$

Hàng cuối là phương trình $0x_1 + 0x_2 + 0x_3 + 0x_4 = 1$, tức là $0 = 1$. Không cách chọn ẩn nào thỏa mãn nó, nên hệ cuối vô nghiệm, và theo @thm:row-operations-preserve, hệ đầu cũng vậy. Trong hình ảnh theo hàng, mặt phẳng thứ ba không chạm vào đường thẳng nơi hai mặt phẳng đầu cắt nhau. Thuật toán Gauss-Jordan sẽ làm tiếp và dùng hàng này để khử cột cuối phía trên nó, nhưng kết luận đã rõ: cột cuối của ma trận mở rộng có phần tử trụ.

Một hàng $(0, \dots, 0 \mid c)$ với $c \neq 0$ là cách duy nhất khiến một hệ vô nghiệm. Một hàng không $(0, \dots, 0 \mid 0)$ thì vô hại; đó là phương trình $0 = 0$.

::: corollary cor:consistency (Tính tương thích)
Hệ $A\mathbf{x} = \mathbf{b}$ có nghiệm khi và chỉ khi $\operatorname{rank} [A \mid \mathbf{b}] = \operatorname{rank} A$.
:::

::: proof
Cho $A$ cỡ $m \times n$, và đặt $[R \mid \mathbf{c}] = \operatorname{rref}([A \mid \mathbf{b}])$. Bỏ cột cuối của một ma trận có dạng bậc thang rút gọn ta được một ma trận có dạng bậc thang rút gọn, và các phép biến đổi hàng đưa $[A \mid \mathbf{b}]$ về $[R \mid \mathbf{c}]$ cũng đưa $A$ về $R$. Theo @thm:rref-unique, $R = \operatorname{rref}(A)$. Vậy các phần tử trụ của $[A \mid \mathbf{b}]$ là các phần tử trụ của $A$, cộng thêm một phần tử trụ nữa nếu cột cuối là một cột trụ.

Nếu cột cuối là một cột trụ thì phần tử trụ của nó là phần tử dẫn đầu của một hàng $(0, \dots, 0 \mid 1)$, hệ $R\mathbf{x} = \mathbf{c}$ chứa phương trình $0 = 1$ nên vô nghiệm, và $\operatorname{rank} [A \mid \mathbf{b}] = \operatorname{rank} A + 1$. Nếu không, hai hạng bằng nhau. Khi đó $R$ có các phần tử trụ ở các hàng từ $1$ đến $r$ và các cột $p_1, \dots, p_r$. Hơn nữa $c_{r+1}, \dots, c_m$ đều bằng không, vì một số khác không trong chúng sẽ là một phần tử trụ ở cột cuối. Cho mọi biến tự do bằng 0 và $x_{p_i} = c_i$ với $i = 1, \dots, r$. Khi đó hàng $i \le r$ của $R\mathbf{x}$ là $x_{p_i} = c_i$, còn các hàng khác là $0 = 0$, nên $\mathbf{x}$ là nghiệm của $R\mathbf{x} = \mathbf{c}$. Trong cả hai trường hợp, @thm:row-operations-preserve chuyển kết luận về cho $A\mathbf{x} = \mathbf{b}$.
:::

::: lean cor:consistency
:::

Hình ảnh theo cột nói cùng điều đó bằng một giọng khác. $A\mathbf{x}$ là một tổ hợp các cột của $A$, nên hệ có nghiệm khi và chỉ khi $\mathbf{b}$ là một tổ hợp của các cột. Lấy $A = \left[\begin{smallmatrix} 1 & 2 \\ 2 & 4 \end{smallmatrix}\right]$. Các cột $\mathbf{a}_1 = (1, 2)$ và $\mathbf{a}_2 = (2, 4)$ của nó nằm trên cùng một đường thẳng qua gốc tọa độ, và mọi tổ hợp của chúng đều nằm trên đường thẳng đó, như @fig:consistency-column cho thấy. Vế phải $\mathbf{b} = (3, 6)$ nằm trên đường thẳng, và $[A \mid \mathbf{b}]$ rút gọn thành $\left[\begin{smallmatrix} 1 & 2 & 3 \\ 0 & 0 & 0 \end{smallmatrix}\right]$, có hạng 1, bằng hạng của $A$. Vế phải $\mathbf{b}' = (4, 3)$ nằm ngoài đường thẳng, và $R_2 \to R_2 - 2R_1$ biến $[A \mid \mathbf{b}']$ thành $\left[\begin{smallmatrix} 1 & 2 & 4 \\ 0 & 0 & -5 \end{smallmatrix}\right]$, có hạng 2.

::: figure fig:consistency-column {fig=a1-consistency-column width=0.5}
Hình ảnh theo cột của một hệ tương thích và một hệ không tương thích có cùng ma trận. Các cột $\mathbf{a}_1 = (1, 2)$ và $\mathbf{a}_2 = (2, 4)$ nằm trên một đường thẳng, và mọi tổ hợp của chúng cũng vậy. $A\mathbf{x} = \mathbf{b}$ có nghiệm khi $\mathbf{b} = (3, 6)$, điểm nằm trên đường thẳng, và vô nghiệm khi $\mathbf{b}' = (4, 3)$, điểm nằm ngoài.
:::

## Một nghiệm cộng các nghiệm thuần nhất

Khi đã biết một hệ là tương thích, bất kỳ nghiệm nào của nó cũng là một **nghiệm riêng**, thường ký hiệu là $\mathbf{x}_p$. Chứng minh của @cor:consistency dựng ra một nghiệm như vậy: cho các biến tự do bằng 0 và đọc các biến trụ từ cột cuối. Với đường thẳng của @eq:line-of-solutions, cách đó cho $\mathbf{x}_p = (2, 1, 0)$. Nhưng nghiệm này không có gì tốt hơn các nghiệm khác; $(0, 2, 1)$ cũng là một nghiệm riêng của cùng hệ đó, như bạn có thể thử vào cả hai phương trình.

::: theorem thm:solution-structure (Cấu trúc của tập nghiệm)
Cho $\mathbf{x}_p$ là một nghiệm của $A\mathbf{x} = \mathbf{b}$. Khi đó các nghiệm của $A\mathbf{x} = \mathbf{b}$ chính là các vectơ $\mathbf{x}_p + \mathbf{x}_h$, trong đó $\mathbf{x}_h$ là một nghiệm của $A\mathbf{x} = \mathbf{0}$.
:::

::: proof
Nếu $A\mathbf{x}_h = \mathbf{0}$ thì $A(\mathbf{x}_p + \mathbf{x}_h) = A\mathbf{x}_p + A\mathbf{x}_h = \mathbf{b} + \mathbf{0} = \mathbf{b}$ theo @prop:mulvec-linear, nên $\mathbf{x}_p + \mathbf{x}_h$ là một nghiệm. Ngược lại, nếu $A\mathbf{x} = \mathbf{b}$, đặt $\mathbf{x}_h = \mathbf{x} - \mathbf{x}_p$. Khi đó $A\mathbf{x}_h = A\mathbf{x} - A\mathbf{x}_p = \mathbf{b} - \mathbf{b} = \mathbf{0}$, và $\mathbf{x} = \mathbf{x}_p + \mathbf{x}_h$.
:::

Kết hợp với @thm:rank-nullity, điều này cho **nghiệm tổng quát** của một hệ tương thích: một nghiệm riêng cộng với mọi tổ hợp của các nghiệm đặc biệt,

$$ \mathbf{x} = \mathbf{x}_p + c_1\mathbf{s}_1 + \dots + c_k\mathbf{s}_k, \qquad c_1, \dots, c_k \in \mathbb{R}, $$ {#eq:general-solution}

với $k = n - \operatorname{rank} A$. Với @eq:free-example, nghiệm riêng có các biến tự do bằng 0 là $\mathbf{x}_p = (1, 0, 2, 0)$, và các nghiệm đặc biệt đã được tìm trong @sec:row-reduction:

$$ \mathbf{x} = \begin{bmatrix} 1 \\ 0 \\ 2 \\ 0 \end{bmatrix} + x_2 \begin{bmatrix} -3 \\ 1 \\ 0 \\ 0 \end{bmatrix} + x_4 \begin{bmatrix} -2 \\ 0 \\ -3 \\ 1 \end{bmatrix}. $$

Đọc từng thành phần một, bạn lại được $x_1 = 1 - 3x_2 - 2x_4$ và $x_3 = 2 - 3x_4$. Nghiệm tổng quát chứa cùng thông tin với dạng rút gọn, nhưng được sắp xếp để lộ ra hình dạng của nó: tập nghiệm là tập nghiệm của hệ thuần nhất, được tịnh tiến bởi $\mathbf{x}_p$.

@fig:particular-plus-null vẽ trường hợp nhỏ nhất, một phương trình hai ẩn. Các nghiệm của $x + 2y = 0$ tạo thành một đường thẳng qua gốc tọa độ, gồm các tổ hợp của $\mathbf{s} = (-2, 1)$. Các nghiệm của $x + 2y = 4$ tạo thành đường thẳng song song đi qua $\mathbf{x}_p = (4, 0)$. Mỗi điểm của nó là $\mathbf{x}_p + c\mathbf{s}$; điểm $(0, 2)$ là $\mathbf{x}_p + 2\mathbf{s}$.

::: figure fig:particular-plus-null {fig=a1-particular-plus-null width=0.5}
Các nghiệm của $x + 2y = 4$ là các nghiệm của $x + 2y = 0$ được tịnh tiến bởi nghiệm riêng $\mathbf{x}_p = (4, 0)$. Mọi nghiệm đều có dạng $\mathbf{x}_p + c\mathbf{s}$ với $\mathbf{s} = (-2, 1)$; điểm $(0, 2)$ ứng với $c = 2$.
:::

## Ba trường hợp

Các đường thẳng của @fig:lines-three-cases và các mặt phẳng của @fig:planes-meet gợi ý rằng một hệ hoặc vô nghiệm, hoặc có một nghiệm, hoặc có vô số nghiệm, và không bao giờ có hai hay năm nghiệm. Bây giờ ta có thể chứng minh điều đó.

::: corollary cor:three-cases (Vô nghiệm, một nghiệm hoặc vô số nghiệm)
Trên tập số thực, một hệ phương trình tuyến tính hoặc vô nghiệm, hoặc có đúng một nghiệm, hoặc có vô số nghiệm.
:::

::: proof
Cho hệ là $A\mathbf{x} = \mathbf{b}$ với $n$ ẩn, và giả sử nó có một nghiệm $\mathbf{x}_p$. Nếu $A$ có hạng $n$ thì không có biến tự do và không có nghiệm đặc biệt nào, nên theo @thm:rank-nullity, nghiệm duy nhất của $A\mathbf{x} = \mathbf{0}$ là $\mathbf{0}$, và theo @thm:solution-structure, nghiệm duy nhất của $A\mathbf{x} = \mathbf{b}$ là $\mathbf{x}_p$. Nếu hạng nhỏ hơn $n$ thì có một nghiệm đặc biệt $\mathbf{s}$, và $\mathbf{x}_p + c\mathbf{s}$ là nghiệm với mọi số thực $c$. Hai số $c$ khác nhau cho hai vectơ khác nhau, vì $\mathbf{s}$ có một thành phần bằng 1, do đó $c\mathbf{s} \ne c'\mathbf{s}$ khi $c \ne c'$. Có vô số số thực, nên có vô số nghiệm.
:::

::: lean cor:three-cases
:::

Chứng minh còn cho biết ta đang ở trường hợp nào. Với một hệ có $n$ ẩn, hệ vô nghiệm khi $\operatorname{rank}[A \mid \mathbf{b}] > \operatorname{rank} A$; có một nghiệm khi cả hai hạng đều bằng $n$; và có vô số nghiệm khi hai hạng bằng nhau và nhỏ hơn $n$. Do đó một hệ vuông có ma trận hạng $n$ có đúng một nghiệm với mọi vế phải $\mathbf{b}$, đó là tình huống của @sec:elimination.

Cụm từ “trên tập số thực” là quan trọng. Phương pháp của chương này dùng được cho mọi loại số có thể cộng, trừ, nhân và chia cho bất kỳ số nào khác 0, cái mà đại số gọi là một trường. Trong trường chỉ có hai phần tử 0 và 1, ở đó $1 + 1 = 0$, một biến tự do có hai giá trị chứ không phải vô số, và một hệ có $k$ biến tự do có đúng $2^k$ nghiệm. @exr:lights-out giải một trò chơi đố theo cách đó.

::: lean thm:solution-structure
:::

::: pitfall pit:zero-row
Một hàng không ở cuối quá trình rút gọn không có nghĩa là hệ vô nghiệm hay có nhiều nghiệm. Hàng $(0, \dots, 0 \mid 0)$ nói $0 = 0$; dấu hiệu cảnh báo là $(0, \dots, 0 \mid c)$ với $c \ne 0$. Hãy đếm số biến tự do để phân biệt giữa một nghiệm và vô số nghiệm.
:::

::: check chk:solution-sets
1. Rút gọn hàng một hệ cho kết quả $\left[\begin{smallmatrix} 1 & 0 & 4 & 2 \\ 0 & 1 & -1 & 3 \\ 0 & 0 & 0 & 0 \end{smallmatrix}\right]$. Viết nghiệm tổng quát.
2. Với giá trị nào của $h$ thì hệ $x + 2y = 3$, $2x + 4y = h$ tương thích?
3. $(4, 0, -1)$ có phải là một nghiệm riêng của hệ trong @eq:line-of-solutions không? Nếu có, giá trị nào của $z$ cho nghiệm đó?
4. Một hệ gồm 4 phương trình 6 ẩn là tương thích và ma trận của nó có hạng 4. Hệ có bao nhiêu nghiệm, và hệ thuần nhất tương ứng có bao nhiêu nghiệm đặc biệt?
:::
