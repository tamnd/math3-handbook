---
title: Hai hình ảnh
source: content/A1-linear-algebra/02-systems/01-two-pictures.md
source_hash: "cbf939a0"
translator: agent
reviewed_by: ""
---

Đây là hai phương trình hai ẩn:

$$ \begin{aligned} x - 2y &= 1 \\ 3x + 2y &= 11 \end{aligned} $$ {#eq:two-by-two}

Có thể bạn đã giải một cặp như thế ở phổ thông bằng phương pháp thế. Phương trình thứ nhất cho $x = 1 + 2y$; thay vào phương trình thứ hai, ta được $3 + 6y + 2y = 11$, nên $y = 1$ và khi đó $x = 3$. Phương pháp thế dùng được cho hai phương trình, nhưng với năm phương trình thì việc ghi chép sẽ rối tung. Trước khi xây dựng một phương pháp không bị rối, ta nhìn hệ nhỏ này theo hai cách. Mỗi cách là một hình ảnh, và mỗi hình ảnh giải thích một điều mà hình ảnh kia che khuất.

## Hình ảnh theo hàng

Xét từng phương trình một. Các cặp $(x, y)$ thỏa mãn $x - 2y = 1$ tạo thành một [[line>]] trong mặt phẳng; $(1, 0)$, $(3, 1)$ và $(5, 2)$ là ba điểm của nó. Các cặp thỏa mãn $3x + 2y = 11$ tạo thành một đường thẳng thứ hai, đi qua $(1, 4)$ và $(3, 1)$. Một nghiệm của hệ phải thỏa mãn cả hai phương trình, nên nó là một điểm nằm trên cả hai đường thẳng. @fig:row-picture-2d vẽ hai đường thẳng này. Chúng cắt nhau tại $(3, 1)$, và bạn có thể thử điểm đó vào cả hai phương trình: $3 - 2 = 1$ và $9 + 2 = 11$.

::: figure fig:row-picture-2d {fig=a1-row-picture-2d width=0.55}
Hình ảnh theo hàng của @eq:two-by-two. Mỗi phương trình là một đường thẳng, và nghiệm $(3, 1)$ là điểm duy nhất nằm trên cả hai đường thẳng.
:::

Cách nhìn này là **hình ảnh theo hàng**. Vẽ riêng từng phương trình của hệ, như một đường thẳng trong mặt phẳng hay một [[plane>]] trong không gian, rồi tìm các điểm nằm trên tất cả chúng. Đây là hình ảnh của đại số phổ thông, và nó hiệu quả với hai ẩn. Với ba ẩn, bạn phải vẽ các mặt phẳng trong không gian, khó hơn nhiều; với bốn ẩn thì không thể vẽ được nữa.

## Hình ảnh theo cột

Bây giờ hãy đọc cùng hệ đó theo chiều dọc các cột thay vì theo chiều ngang các hàng. Các số nhân với $x$ tạo thành một [[vector>]], các số nhân với $y$ tạo thành một vectơ thứ hai, và các vế phải tạo thành một vectơ thứ ba:

$$ x \begin{bmatrix} 1 \\ 3 \end{bmatrix} + y \begin{bmatrix} -2 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ 11 \end{bmatrix}. $$ {#eq:two-by-two-columns}

Một phương trình vectơ này nói đúng điều mà hai phương trình của @eq:two-by-two nói. Các thành phần thứ nhất cho $x - 2y = 1$, các thành phần thứ hai cho $3x + 2y = 11$. Nhưng câu hỏi giờ đây nghe khác đi. Nó hỏi: [[linear-combination>|tổ hợp tuyến tính]] nào của các vectơ $\mathbf{a}_1 = (1, 3)$ và $\mathbf{a}_2 = (-2, 2)$ bằng vectơ $\mathbf{b} = (1, 11)$? Đáp số vẫn là cặp số ấy, $x = 3$ và $y = 1$:

$$ 3 \begin{bmatrix} 1 \\ 3 \end{bmatrix} + 1 \begin{bmatrix} -2 \\ 2 \end{bmatrix} = \begin{bmatrix} 3 - 2 \\ 9 + 2 \end{bmatrix} = \begin{bmatrix} 1 \\ 11 \end{bmatrix}. $$

@fig:column-picture-2d vẽ tổng này. Ba bản sao của $\mathbf{a}_1$ và một bản sao của $\mathbf{a}_2$, đặt nối đuôi nhau, dừng tại điểm $\mathbf{b}$.

::: figure fig:column-picture-2d {fig=a1-column-picture-2d width=0.55}
Hình ảnh theo cột của cùng hệ đó. Các cột $\mathbf{a}_1$ và $\mathbf{a}_2$ là các vectơ, và $3\mathbf{a}_1 + \mathbf{a}_2 = \mathbf{b}$: nghiệm $x = 3$, $y = 1$ cho biết cần cộng bao nhiêu lần mỗi cột.
:::

Đây là **hình ảnh theo cột**: các cột của hệ là các vectơ và các ẩn là các hệ số. Một nghiệm là một cách chọn hệ số sao cho tổ hợp các cột đi đến vế phải. Hai hình ảnh cho thấy những điều khác nhau. Trong hình ảnh theo hàng, nghiệm là một điểm nơi các đường thẳng cắt nhau. Trong hình ảnh theo cột, nghiệm là một danh sách hệ số, còn điểm ta nhìn vào là $\mathbf{b}$. Hình ảnh theo hàng giải thích vì sao một hệ có thể vô nghiệm hoặc có cả một đường thẳng nghiệm. Hình ảnh theo cột biến câu hỏi thành một câu hỏi về tổ hợp các vectơ. Từ Chương 4 trở đi, câu hỏi đó dẫn dắt cả cuốn sách. Một hệ có nghiệm khi và chỉ khi $\mathbf{b}$ nằm trong [[span>]] của các cột.

## Hệ phương trình tuyến tính và ma trận của chúng

Bây giờ ta nói một cách tổng quát hệ phương trình là gì. Khuôn mẫu của @eq:two-by-two là: mỗi phương trình cộng các tích của số với ẩn, rồi cho tổng bằng một số.

::: definition def:linear-system (Hệ phương trình tuyến tính)
Cho $m$ và $n$ là các số nguyên dương. Một **hệ phương trình tuyến tính** gồm $m$ phương trình với $n$ ẩn $x_1, \dots, x_n$ là một danh sách các phương trình

$$ \begin{aligned} a_{11}x_1 + a_{12}x_2 + \dots + a_{1n}x_n &= b_1 \\ a_{21}x_1 + a_{22}x_2 + \dots + a_{2n}x_n &= b_2 \\ &\;\;\vdots \\ a_{m1}x_1 + a_{m2}x_2 + \dots + a_{mn}x_n &= b_m \end{aligned} $$

<!-- mhb:allow C006 S11 is a prerequisite of S24 through S12 to S23, which are not written yet -->
trong đó các hệ số $a_{ij}$ và các vế phải $b_i$ là những số thực cho trước. Một nghiệm của hệ là một vectơ $\mathbf{x} = (x_1, \dots, x_n)$ thuộc $\mathbb{R}^n$ thỏa mãn cả $m$ phương trình. [[solution-set|Tập nghiệm]] của hệ là tập hợp tất cả các nghiệm của nó.
:::

Chữ “tuyến tính” cho biết những gì được phép xuất hiện: mỗi ẩn được nhân với một số, và các tích được cộng lại. Một phương trình như $x^2 + y = 1$ không tuyến tính, $xy = 2$ hay $\sin x = y$ cũng vậy. Chỉ số thứ nhất của $a_{ij}$ chỉ phương trình, chỉ số thứ hai chỉ ẩn, nên $a_{23}$ là hệ số của $x_3$ trong phương trình thứ hai.

Các hệ số lấp đầy một bảng gồm $m$ hàng và $n$ cột, gọi là **ma trận hệ số** $A$ của hệ. Phần tử của nó ở hàng $i$, cột $j$ là $a_{ij}$. Hàng $i$ chứa các hệ số của phương trình thứ $i$, còn cột $j$ chứa các hệ số của ẩn $x_j$ trong tất cả các phương trình. Với @eq:two-by-two,

$$ A = \begin{bmatrix} 1 & -2 \\ 3 & 2 \end{bmatrix}, \qquad \mathbf{b} = \begin{bmatrix} 1 \\ 11 \end{bmatrix}. $$

Chương 3 nghiên cứu ma trận như một đối tượng riêng. Ở đây, ma trận là một cách viết hệ mà không phải chép đi chép lại các ẩn. Hình ảnh theo cột cho ta biết một ma trận nên tác động lên một vectơ thế nào. Cho $A$ là ma trận có $m$ hàng và $n$ cột $\mathbf{a}_1, \dots, \mathbf{a}_n$, đó là các vectơ thuộc $\mathbb{R}^m$, và cho $\mathbf{x}$ thuộc $\mathbb{R}^n$. **Tích ma trận với vectơ** của $A$ và $\mathbf{x}$ là tổ hợp các cột với các thành phần của $\mathbf{x}$ làm hệ số:

$$ A\mathbf{x} = x_1 \mathbf{a}_1 + x_2 \mathbf{a}_2 + \dots + x_n \mathbf{a}_n. $$ {#eq:matrix-vector}

Tích này là một vectơ thuộc $\mathbb{R}^m$, và nó chỉ được định nghĩa khi số thành phần của $\mathbf{x}$ bằng số cột của $A$. Với tích này, toàn bộ hệ của @def:linear-system là một phương trình duy nhất:

$$ A\mathbf{x} = \mathbf{b}. $$ {#eq:system}

Còn một cách thứ hai để tính $A\mathbf{x}$, theo hàng. Thành phần thứ $i$ của $x_1 \mathbf{a}_1 + \dots + x_n \mathbf{a}_n$ là $a_{i1}x_1 + \dots + a_{in}x_n$, chính là [[dot-product>|tích vô hướng]] của hàng $i$ của $A$ với $\mathbf{x}$. Như vậy @eq:system nói hai điều cùng lúc. Theo cột, nó nói rằng một tổ hợp các cột bằng $\mathbf{b}$. Theo hàng, nó nói rằng tích vô hướng của mỗi hàng với $\mathbf{x}$ bằng thành phần tương ứng của $\mathbf{b}$, và đó là $m$ phương trình của hình ảnh theo hàng.

::: example ex:matrix-vector (Hai cách nhân)
Cho $A$ là ma trận của @eq:two-by-two và $\mathbf{x} = (3, 1)$. Theo cột,

$$ A\mathbf{x} = 3 \begin{bmatrix} 1 \\ 3 \end{bmatrix} + 1 \begin{bmatrix} -2 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ 11 \end{bmatrix}. $$

Theo hàng, thành phần thứ nhất là $(1, -2) \cdot (3, 1) = 3 - 2 = 1$ và thành phần thứ hai là $(3, 2) \cdot (3, 1) = 9 + 2 = 11$. Cả hai cách đều cho $\mathbf{b}$, nên $\mathbf{x} = (3, 1)$ là nghiệm của $A\mathbf{x} = \mathbf{b}$. Khi tính bằng tay thì theo hàng nhanh hơn; còn để hiểu thì theo cột cho bạn biết nhiều hơn.
:::

Tích này có hai quy tắc mà ta dùng đi dùng lại. Chúng nói rằng $A$ đối xử với tổng và bội của các vectơ theo cách một số đối xử với chúng.

::: proposition prop:mulvec-linear (Tích có tính tuyến tính)
Với ma trận $A$, các vectơ $\mathbf{x}$, $\mathbf{y}$ và số $c$: $A(\mathbf{x} + \mathbf{y}) = A\mathbf{x} + A\mathbf{y}$ và $A(c\mathbf{x}) = c(A\mathbf{x})$.
:::

::: proof
Giả sử $A$ có các cột $\mathbf{a}_1, \dots, \mathbf{a}_n$. Theo @eq:matrix-vector, $A(\mathbf{x} + \mathbf{y}) = (x_1 + y_1)\mathbf{a}_1 + \dots + (x_n + y_n)\mathbf{a}_n$. Khai triển từng số hạng rồi gom các số hạng chứa $x$ và các số hạng chứa $y$; kết quả là $(x_1\mathbf{a}_1 + \dots + x_n\mathbf{a}_n) + (y_1\mathbf{a}_1 + \dots + y_n\mathbf{a}_n) = A\mathbf{x} + A\mathbf{y}$. Tương tự, $A(c\mathbf{x}) = (cx_1)\mathbf{a}_1 + \dots + (cx_n)\mathbf{a}_n = c(x_1\mathbf{a}_1 + \dots + x_n\mathbf{a}_n) = c(A\mathbf{x})$. Cả hai bước chỉ dùng các quy tắc về tổng và bội của vectơ ở Chương 1.
:::

Lean phát biểu hai quy tắc thành một mệnh đề, nối bằng ký hiệu $\land$ nghĩa là “và”:

::: lean prop:mulvec-linear
:::

Có một loại hệ xuất hiện thường xuyên đến mức được đặt tên riêng.

::: definition def:homogeneous-system (Hệ thuần nhất)
Hệ phương trình tuyến tính $A\mathbf{x} = \mathbf{b}$ là **thuần nhất** nếu mọi vế phải của nó đều bằng không, tức là nếu $\mathbf{b} = \mathbf{0}$.
:::

Hệ thuần nhất $A\mathbf{x} = \mathbf{0}$ luôn có ít nhất một nghiệm, đó là [[zero-vector>|vectơ không]], vì $A\mathbf{0}$ là tổ hợp các cột với mọi hệ số bằng không. Trong hình ảnh theo hàng, các đường thẳng hay mặt phẳng của nó đều đi qua gốc tọa độ. @sec:homogeneous đặt câu hỏi khi nào nó có nghiệm khác.

## Ba phương trình ba ẩn

Ví dụ xuyên suốt của chương này là

$$ \begin{aligned} x + y + z &= 6 \\ 2x + y - z &= 1 \\ x - y + 2z &= 5 \end{aligned} $$ {#eq:three-by-three}

Trong hình ảnh theo hàng, mỗi phương trình là một mặt phẳng trong không gian, với [[normal-vector>|vectơ pháp tuyến]] lần lượt là $(1, 1, 1)$, $(2, 1, -1)$ hay $(1, -1, 2)$ như ở Chương 1. Hai trong ba mặt phẳng cắt nhau theo một đường thẳng, và mặt phẳng thứ ba cắt đường thẳng đó tại một điểm. Hình mở đầu chương, @fig:systems-opening, vẽ ba mặt phẳng và điểm $(1, 2, 3)$ nơi chúng gặp nhau. Hãy kiểm tra: $1 + 2 + 3 = 6$, $2 + 2 - 3 = 1$ và $1 - 2 + 6 = 5$.

Trong hình ảnh theo cột có ba cột thuộc $\mathbb{R}^3$, và chính ba số ấy là hệ số của chúng:

$$ 1 \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} + 2 \begin{bmatrix} 1 \\ 1 \\ -1 \end{bmatrix} + 3 \begin{bmatrix} 1 \\ -1 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 + 2 + 3 \\ 2 + 2 - 3 \\ 1 - 2 + 6 \end{bmatrix} = \begin{bmatrix} 6 \\ 1 \\ 5 \end{bmatrix}. $$

Hình ảnh theo hàng trong không gian khó vẽ bằng tay, và ba mặt phẳng có thể gặp nhau theo những cách khó hình dung. Hình ảnh theo cột vẫn chỉ là ba mũi tên và một tổng. Với bốn ẩn thì không hình ảnh nào vẽ được, nhưng hình ảnh theo cột vẫn có nghĩa: một tổ hợp của bốn vectơ thuộc $\mathbb{R}^4$.

## Có bao nhiêu nghiệm

Hình ảnh theo hàng cho thấy ngay rằng một hệ không nhất thiết có đúng một nghiệm. @fig:lines-three-cases vẽ ba trường hợp có thể xảy ra với hai đường thẳng trong mặt phẳng.

::: figure fig:lines-three-cases {fig=a1-lines-three-cases width=0.85}
Hai phương trình hai ẩn. (a) $x + y = 3$ và $x - y = 1$ cắt nhau tại một điểm duy nhất $(2, 1)$. (b) $x + y = 3$ và $x + y = 1$ song song: không có điểm nào nằm trên cả hai. (c) $x + y = 3$ và $2x + 2y = 6$ là cùng một đường thẳng, và mọi điểm của nó đều là nghiệm.
:::

Ở (b), hai vế trái bằng nhau còn hai vế phải thì không, nên một nghiệm sẽ cho $3 = 1$. Ở (c), phương trình thứ hai gấp đôi phương trình thứ nhất, nên nó không thêm điều kiện gì, và tập nghiệm là cả một đường thẳng. Trong không gian, ba mặt phẳng có nhiều cách gặp nhau hơn. @fig:planes-meet vẽ ba khả năng. Trường hợp (c) đáng xem lại: không có hai mặt phẳng nào song song, vậy mà không có điểm nào nằm trên cả ba. Hai phương trình đầu, $z = 3$ và $x = 1$, buộc $x + z = 4$, còn phương trình thứ ba lại đòi $x + z = 5$.

::: figure fig:planes-meet {fig=a1-planes-meet width=0.9}
Ba mặt phẳng trong không gian. (a) Các mặt phẳng của @eq:three-by-three gặp nhau tại một điểm. (b) Các mặt phẳng $z = 3$, $x = 1$ và $x + z = 4$ có chung cả một đường thẳng. (c) Các mặt phẳng $z = 3$, $x = 1$ và $x + z = 5$ cắt nhau từng đôi một theo ba đường thẳng song song, và không có điểm nào nằm trên cả ba.
:::

Trong mọi hình vẽ cho đến giờ, tập nghiệm hoặc rỗng, hoặc chỉ có một điểm, hoặc vô hạn. Nó không bao giờ gồm hai hay năm điểm. @sec:general-solution chứng minh rằng điều này đúng với mọi hệ phương trình tuyến tính, với số phương trình và số ẩn bất kỳ.

::: pitfall pit:rows-and-columns
Một hàng của $A$ chứa các hệ số của một phương trình; một cột chứa các hệ số của một ẩn trong tất cả các phương trình. Với @eq:two-by-two, cột thứ nhất là $(1, 3)$, không phải $(1, -2)$. Nếu bạn lấy các hàng làm vectơ của hình ảnh theo cột, bạn sẽ giải một hệ khác.
:::

::: pitfall pit:counting-equations
Số phương trình và số ẩn không quyết định số nghiệm. Ba phương trình ba ẩn có thể vô nghiệm, như ở @fig:planes-meet (c), và hai phương trình hai ẩn có thể có vô số nghiệm, như ở @fig:lines-three-cases (c).
:::

::: check chk:two-pictures
1. Viết hệ $2x + y = 5$, $x - y = 1$ dưới dạng tổ hợp của hai cột, và tìm các hệ số cho ra vế phải.
2. Vẽ hình ảnh theo hàng của $x + 2y = 3$, $2x + 4y = 5$. Hệ có bao nhiêu nghiệm?
3. Tính $A\mathbf{x}$ theo cột và theo hàng với $A = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & -1 \end{bmatrix}$ và $\mathbf{x} = (1, 1, 1)$.
4. Phương trình nào sau đây tuyến tính theo $x$ và $y$: $3x - y = 0$, $xy = 1$, $x + 2 = y$, $x + 1/y = 2$?
:::
