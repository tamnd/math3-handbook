---
title: Hệ thuần nhất
source: content/A1-linear-algebra/02-systems/05-homogeneous.md
source_hash: "500909d0"
translator: agent
reviewed_by: ""
---

Hệ thuần nhất $A\mathbf{x} = \mathbf{0}$ luôn có nghiệm: $\mathbf{x} = \mathbf{0}$, vì $A\mathbf{0} = \mathbf{0}$. Đó là **nghiệm tầm thường**. Vì vậy với một hệ thuần nhất, câu hỏi không bao giờ là nó có tương thích hay không. Câu hỏi là nó có nghiệm nào khác $\mathbf{0}$ hay không, và Chương 4 và Chương 5 được xây dựng trên câu hỏi đó. Một nghiệm khác không của $A\mathbf{x} = \mathbf{0}$ là một tổ hợp các cột của $A$, với các hệ số không đồng thời bằng không, có tổng bằng không; nó nói rằng có một cột dựng được từ các cột khác. Các nhà hóa học gặp câu hỏi này khi cân bằng một phản ứng (@sec:networks), và Chương 5 xây dựng khái niệm số chiều dựa trên nó.

Trước hết, xét một phương trình ba ẩn, $x + 2y - z = 0$. Các nghiệm của nó tạo thành một mặt phẳng qua gốc tọa độ. Rút gọn hàng không phải làm gì: ma trận $[1 \;\; 2 \;\; {-1}]$ đã có dạng bậc thang rút gọn, $x$ là biến trụ, còn $y$ và $z$ là biến tự do. Các nghiệm đặc biệt là

$$ \mathbf{s}_1 = \begin{bmatrix} -2 \\ 1 \\ 0 \end{bmatrix} \ (y = 1, z = 0), \qquad \mathbf{s}_2 = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix} \ (y = 0, z = 1), $$

và theo @thm:rank-nullity, các nghiệm là các tổ hợp $c_1\mathbf{s}_1 + c_2\mathbf{s}_2$. @fig:null-plane vẽ mặt phẳng cùng với hai nghiệm đặc biệt nằm trong đó. Tổng của chúng, $(-1, 1, 1)$, nằm trong cùng mặt phẳng, và mọi bội của từng nghiệm cũng vậy: bạn có thể kiểm tra $-1 + 2 - 1 = 0$.

::: figure fig:null-plane {fig=a1-null-plane width=0.5}
Các nghiệm của $x + 2y - z = 0$ tạo thành một mặt phẳng qua gốc tọa độ. Các nghiệm đặc biệt $\mathbf{s}_1 = (-2, 1, 0)$ và $\mathbf{s}_2 = (1, 0, 1)$ nằm trong mặt phẳng đó, và tổng của chúng cũng vậy: mặt phẳng đóng với phép cộng và phép nhân với số.
:::

## Tổng và bội của các nghiệm

Điều mà hình vẽ cho thấy với một mặt phẳng đúng với mọi hệ thuần nhất.

::: proposition prop:homogeneous-closed (Nghiệm của hệ thuần nhất)
Nếu $\mathbf{x}$ và $\mathbf{y}$ là nghiệm của $A\mathbf{x} = \mathbf{0}$ thì $\mathbf{x} + \mathbf{y}$ và $c\mathbf{x}$, với mọi số $c$, cũng là nghiệm.
:::

::: proof
Theo @prop:mulvec-linear, $A(\mathbf{x} + \mathbf{y}) = A\mathbf{x} + A\mathbf{y} = \mathbf{0} + \mathbf{0} = \mathbf{0}$ và $A(c\mathbf{x}) = c(A\mathbf{x}) = c\mathbf{0} = \mathbf{0}$.
:::

::: lean prop:homogeneous-closed
:::

Vậy tập nghiệm của một hệ thuần nhất chứa $\mathbf{0}$ và đóng với phép cộng và phép nhân với số. Chương 4 gọi một tập như vậy là một không gian con, và gọi tập này là không gian null của $A$. Một hệ có vế phải khác không không có tính chất đó. Tập nghiệm của $x + 2y = 4$ trong @fig:particular-plus-null không chứa $\mathbf{0}$, và tổng của hai nghiệm $(4, 0)$ và $(0, 2)$ là $(4, 2)$, không phải là nghiệm.

## Nhiều ẩn hơn phương trình

Khi nào một hệ thuần nhất có nghiệm khác không? Đúng khi nó có biến tự do. Nếu có một biến tự do thì nghiệm đặc biệt của nó có một thành phần bằng 1, nên khác $\mathbf{0}$. Nếu không có biến tự do nào, @thm:rank-nullity nói rằng nghiệm duy nhất là tổ hợp rỗng, tức $\mathbf{0}$. Vậy $A\mathbf{x} = \mathbf{0}$ chỉ có nghiệm tầm thường khi và chỉ khi $\operatorname{rank} A = n$, số ẩn. Vì hạng không vượt quá số hàng, một ma trận thấp và rộng không thể đạt đến mức đó.

::: corollary cor:more-unknowns (Nhiều ẩn hơn phương trình)
Một hệ thuần nhất có số ẩn nhiều hơn số phương trình thì có một nghiệm khác $\mathbf{0}$.
:::

::: proof
Cho hệ là $A\mathbf{x} = \mathbf{0}$ với $m$ phương trình và $n > m$ ẩn. Mỗi phần tử trụ của $\operatorname{rref}(A)$ nằm trên một hàng riêng, nên $\operatorname{rank} A \le m < n$. Có ít nhất một cột không có phần tử trụ, nên có một biến tự do, và nghiệm đặc biệt của nó là một nghiệm có một thành phần bằng 1.
:::

Hệ quả này đếm chứ không tính: nó cho biết có một nghiệm khác không mà không cần tìm ra nghiệm đó. Đây là lý do ba vectơ trong $\mathbb{R}^2$, hay năm vectơ trong $\mathbb{R}^4$, không bao giờ độc lập. Chương 5 dùng nó để chứng minh rằng mọi cơ sở của một không gian đều có cùng số vectơ.

## Các nghiệm đặc biệt nói gì về các cột

Trở lại ma trận của @eq:free-example, với các cột $\mathbf{a}_1 = (1, 2, 1)$, $\mathbf{a}_2 = (3, 6, 3)$, $\mathbf{a}_3 = (0, 1, 2)$ và $\mathbf{a}_4 = (2, 7, 8)$. Ma trận có 3 hàng và 4 cột, nên @cor:more-unknowns bảo đảm $A\mathbf{x} = \mathbf{0}$ có một nghiệm khác không, và @sec:row-reduction đã tìm được hai nghiệm, đó là các nghiệm đặc biệt $\mathbf{s}_1 = (-3, 1, 0, 0)$ và $\mathbf{s}_2 = (-2, 0, -3, 1)$. Hãy kiểm tra chúng trong hình ảnh theo cột. $A\mathbf{s}_1 = -3\mathbf{a}_1 + \mathbf{a}_2$, và

$$ -3 \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} + \begin{bmatrix} 3 \\ 6 \\ 3 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}, \qquad -2 \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} - 3 \begin{bmatrix} 0 \\ 1 \\ 2 \end{bmatrix} + \begin{bmatrix} 2 \\ 7 \\ 8 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}. $$

Đọc như những khẳng định về các cột, hai nghiệm đặc biệt nói rằng $\mathbf{a}_2 = 3\mathbf{a}_1$ và $\mathbf{a}_4 = 2\mathbf{a}_1 + 3\mathbf{a}_3$. Mỗi cột tự do là một tổ hợp của các cột trụ đứng trước nó, và nghiệm đặc biệt ghi lại các hệ số. Các cột trụ $\mathbf{a}_1$ và $\mathbf{a}_3$ là những cột không dựng được từ các cột đứng trước. Mọi tổ hợp của bốn cột đều đã là một tổ hợp của $\mathbf{a}_1$ và $\mathbf{a}_3$. Vì vậy, trong hình ảnh theo cột của hệ này, bốn cột chỉ sinh ra một mặt phẳng trong $\mathbb{R}^3$, và đó là lý do $\mathbf{b} = (1, 4, 6)$ ở @sec:general-solution có thể nằm ngoài mặt phẳng đó.

Chương 5 biến điều này thành một định lý: các cột trụ của $A$ là một cơ sở của bao tuyến tính của các cột, và hạng là số chiều của nó.

Ma trận vuông là trường hợp gặp nhiều nhất. Với ma trận $A$ cỡ $n \times n$, bốn khẳng định sau là tương đương. Thứ nhất, $A\mathbf{x} = \mathbf{0}$ chỉ có nghiệm tầm thường. Thứ hai, $\operatorname{rank} A = n$. Thứ ba, $\operatorname{rref}(A)$ là ma trận có các số 1 trên đường chéo và các số 0 ở những chỗ khác. Thứ tư, $A\mathbf{x} = \mathbf{b}$ có đúng một nghiệm với mọi $\mathbf{b}$. Ba khẳng định đầu tương đương nhau theo những gì ta đã chứng minh, và khẳng định thứ tư suy ra từ @cor:consistency, vì $[A \mid \mathbf{b}]$ chỉ có $n$ hàng nên không thể có nhiều hơn $n$ phần tử trụ. Chương 3 gọi một ma trận như vậy là khả nghịch.

::: lean cor:more-unknowns
:::

::: pitfall pit:homogeneous-only
@cor:more-unknowns nói về hệ thuần nhất. Một hệ có số ẩn nhiều hơn số phương trình và có vế phải khác không có thể hoàn toàn vô nghiệm: $x + y + z = 1$, $x + y + z = 2$. Điều hệ quả cho ta là: nếu một hệ như vậy có nghiệm thì nó có vô số nghiệm.
:::

::: pitfall pit:more-equations
Số phương trình nhiều hơn số ẩn không buộc nghiệm tầm thường là nghiệm duy nhất. Ba phương trình $x + y = 0$, $2x + 2y = 0$, $3x + 3y = 0$ có nghiệm $(1, -1)$. Chỉ có hạng là quyết định.
:::

::: check chk:homogeneous
1. Tìm các nghiệm đặc biệt của $x_1 - x_2 + 2x_3 - x_4 = 0$.
2. Hệ $\left[\begin{smallmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{smallmatrix}\right]\mathbf{x} = \mathbf{0}$ có nghiệm khác không không? Trả lời mà không tính toán, rồi tìm một nghiệm như vậy.
3. Nếu $\mathbf{x}$ là nghiệm của $A\mathbf{x} = \mathbf{0}$ và $\mathbf{y}$ là nghiệm của $A\mathbf{y} = \mathbf{b}$, thì $\mathbf{x} + \mathbf{y}$ là nghiệm của hệ nào?
4. Với những số $k$ nào thì hệ $x + ky = 0$, $kx + 4y = 0$ có nghiệm khác không?
:::
