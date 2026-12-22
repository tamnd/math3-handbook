---
title: Phương pháp ma trận chuyển
source: content/D2-combinatorics/06-transfer-matrix/03-tfm-method.md
source_hash: "f10db5c6"
translator: agent
reviewed_by: ""
---

Nhiều bài toán đếm trở thành bài toán đếm hành trình khi bạn chọn đúng đồ thị. Các đối tượng được dựng từng bước một, và một lượng nhỏ bộ nhớ, gọi là trạng thái, quyết định những bước nào có thể đi tiếp. Mục này lập đồ thị, chứng minh định lý đếm cho nó, và giải ba ví dụ.

## Đồ thị có trọng số và ma trận của chúng

Ta cho phép các cạnh có hướng và có trọng số. Một đồ thị có hướng có trọng số có một tập hữu hạn các đỉnh $1, \dots, m$, mà ta gọi là các trạng thái, và một tập hữu hạn các cạnh. Mỗi cạnh đi từ một trạng thái $i$ đến một trạng thái $j$, ở đây cho phép $j = i$, và hai cạnh có thể nối cùng các trạng thái. Mỗi cạnh $e$ có một trọng số $w(e)$, là một số hay một đa thức. Một hành trình độ dài $n$ là một danh sách $n$ cạnh trong đó mỗi cạnh bắt đầu tại nơi cạnh trước nó kết thúc. Trọng số của nó là tích các trọng số của các cạnh của nó, và một hành trình độ dài 0 tại một trạng thái có trọng số 1.

::: definition def:tfm-transfer-matrix (Ma trận chuyển)
**Ma trận chuyển** của một đồ thị có hướng có trọng số với các trạng thái $1, \dots, m$ là ma trận $m \times m$ $A$ có phần tử $a_{ij}$ là tổng các trọng số của các cạnh từ $i$ đến $j$.
:::

::: lean def:tfm-transfer-matrix
:::

Khi mỗi trọng số bằng 1, $a_{ij}$ là số cạnh từ $i$ đến $j$. Với một đồ thị của A1, mỗi cạnh là hai cạnh có hướng, mỗi chiều một cạnh, và ma trận chuyển là ma trận kề.

::: theorem thm:tfm-transfer (Định lý ma trận chuyển)
Cho $A$ là ma trận chuyển của một đồ thị có hướng có trọng số, gọi $W_{ij}(n)$ là tổng các trọng số của các hành trình độ dài $n$ từ $i$ đến $j$, và đặt $Q(x) = \det(I - xA)$. Khi đó $W_{ij}(n) = (A^n)_{ij}$, nên
$$ \sum_{n \ge 0} W_{ij}(n) x^n = \frac{(-1)^{i+j} \det (I - xA)_{(j,i)}}{Q(x)} , $$
và tổng các trọng số của các hành trình đóng độ dài $n \ge 1$ có đánh dấu điểm xuất phát có hàm sinh $-x Q'(x)/Q(x)$.
:::

::: proof
Khẳng định thứ nhất được chứng minh như @thm:walks, bằng quy nạp theo $n$. Một hành trình độ dài $n + 1$ từ $i$ đến $j$ là một hành trình độ dài $n$ từ $i$ đến một $l$ nào đó và một cạnh từ $l$ đến $j$. Trọng số của nó là tích các trọng số của chúng. Với $l$ cố định, tổng các trọng số này là $W_{il}(n) \, a_{lj}$, theo luật phân phối, nên $W_{ij}(n + 1) = \sum_l W_{il}(n) a_{lj}$, phần tử $(i, j)$ của $A^n A$. Phần còn lại là @prop:tfm-cramer-entries và @thm:tfm-cycle-trace.
:::

::: lean thm:tfm-transfer
:::

**Phương pháp ma trận chuyển** đếm một tập đối tượng theo ba bước. Trước hết chọn các trạng thái, sao cho mỗi đối tượng cỡ $n$ là một hành trình độ dài $n$ trong một đồ thị các trạng thái, và mỗi hành trình là một đối tượng. Sau đó viết ma trận chuyển, với một trọng số ghi lại mọi tham số khác. Cuối cùng, đọc hàm sinh từ @thm:tfm-transfer. Thường thì các đối tượng là các hành trình bắt đầu trong một tập $S$ các trạng thái và kết thúc trong một tập $T$. Khi đó hàm sinh là tổng các phần tử $(i, j)$ của $(I - xA)^{-1}$ với $i \in S$ và $j \in T$. Tổng này là $\mathbf{u}^{\mathsf T} (I - xA)^{-1} \mathbf{v}$, trong đó các vectơ $\mathbf{u}$ và $\mathbf{v}$ gồm số không và số một đánh dấu $S$ và $T$.

## Các từ không có hai số một kề nhau

Gọi $a_n$ là số từ độ dài $n$ trên các chữ cái 0 và 1 trong đó không có hai số một nào kề nhau. D1 đã tìm ra $a_n = F_{n+2}$ bằng một hệ thức truy hồi (@exr:rec-no-adjacent-ones). Sau đây là cùng phép đếm đó bằng một ma trận chuyển. Trạng thái của một từ là chữ cái cuối của nó. Sau một số 0 bạn có thể viết chữ cái nào cũng được, còn sau một số 1 thì chỉ được viết số 0. @fig:tfm-state-graph vẽ đồ thị và ma trận của nó.

::: figure fig:tfm-state-graph {fig=d2-tfm-state-graph width=0.8}
Các trạng thái của các từ không có hai số một kề nhau là các chữ cái cuối 0 và 1. Các cạnh được tô màu là các bước viết một số 1. Ma trận chuyển có các hàng $(1, 1)$ và $(1, 0)$, và từ 01001 là hành trình $0, 1, 0, 0, 1$ qua các trạng thái.
:::

Một từ độ dài $n \ge 1$ là chữ cái đầu của nó theo sau bởi một hành trình độ dài $n - 1$ bắt đầu tại trạng thái đó, nên với $\mathbf{u} = (1, 1)$,
$$ \sum_{n \ge 1} a_n x^n = x \, \mathbf{u}^{\mathsf T} (I - xA)^{-1} \mathbf{u} = \frac{x \bigl(1 + x + x + (1 - x)\bigr)}{1 - x - x^2} = \frac{2x + x^2}{1 - x - x^2} . $$
Các hệ số là $2, 3, 5, 8, \dots$, và nghịch đảo của ma trận chính là nghịch đảo ta đã tìm trong @sec:tfm-walks.

## Tô màu một đường đi và một chu trình

Một phép tô màu đúng của một đồ thị bằng $q$ màu gán cho mỗi đỉnh một màu sao cho hai đầu của mỗi cạnh có màu khác nhau. Với một đường đi $v_1, \dots, v_n$, các màu $c_1, c_2, \dots, c_n$ tạo thành một hành trình độ dài $n - 1$ trong đồ thị $K_q$ của các màu, trong đó hai màu được nối khi chúng khác nhau. Vậy ma trận chuyển là $A = J - I$, trong đó $J$ là ma trận $q \times q$ toàn số một. Số phép tô màu của đường đi là tổng các phần tử của $A^{n-1}$, tức là $q (q - 1)^{n-1}$, vì mỗi hàng của $A$ có tổng $q - 1$.

Một chu trình $C_n$ với $n \ge 3$ thêm cạnh $v_n v_1$. Giờ các màu tạo thành một hành trình đóng độ dài $n$ có đánh dấu điểm xuất phát, là màu của $v_1$. @fig:tfm-cycle-colourings vẽ một phép tô màu như vậy và hành trình của nó.

::: figure fig:tfm-cycle-colourings {fig=d2-tfm-cycle-colourings width=0.9}
Trái: một phép tô màu đúng của chu trình $C_5$ bằng ba màu, bắt đầu tại đỉnh được đánh dấu $v_1$. Phải: cùng phép tô màu đó dưới dạng một hành trình đóng độ dài 5 trong tam giác của ba màu. Mỗi phép trong 30 phép tô màu là một hành trình như vậy.
:::

Theo @thm:tfm-transfer số phép tô màu là $\operatorname{tr}(A^n)$, và ta tìm nó từ $Q(x) = \det(I - x(J - I))$. Ma trận $J$ có trị riêng $q$ một lần, trên vectơ toàn số một, và 0 trên các vectơ có tổng các phần tử bằng 0, một không gian số chiều $q - 1$. Vậy $A = J - I$ có trị riêng $q - 1$ một lần và $-1$ với bội $q - 1$, và
$$ Q(x) = \bigl(1 - (q - 1)x\bigr)(1 + x)^{q-1} , \qquad \frac{-x Q'(x)}{Q(x)} = \frac{(q - 1)x}{1 - (q - 1)x} - \frac{(q - 1)x}{1 + x} . $$
Hệ số của $x^n$ cho số phép tô màu đúng của $C_n$:
$$ \operatorname{tr}(A^n) = (q - 1)^n + (-1)^n (q - 1) . $$ {#eq:tfm-cycle-colourings}
Với $q = 3$ và $n = 5$ số này là $32 - 2 = 30$. Một đường đi và một chu trình khác nhau một cạnh, và số hạng $(-1)^n (q - 1)$ là phần hiệu chỉnh cho cạnh khép kín.

## Các từ có các dãy liền độ dài lẻ

Một dãy liền của một từ là một khối tối đại các chữ cái bằng nhau, nên 0001101 có các dãy liền 000, 11, 0 và 1. Có bao nhiêu từ độ dài $n$ trên 0 và 1 chỉ có các dãy liền độ dài lẻ? Ở đây chữ cái cuối không đủ làm bộ nhớ: sau 00 bạn phải viết thêm một số 0. Vậy trạng thái là chữ cái cuối cùng với tính chẵn lẻ của độ dài dãy liền cuối. Điều này cho bốn trạng thái, $(0, \text{lẻ})$, $(0, \text{chẵn})$, $(1, \text{lẻ})$ và $(1, \text{chẵn})$. Từ $(0, \text{lẻ})$ bạn có thể đi đến $(0, \text{chẵn})$ bằng một số 0 hoặc đến $(1, \text{lẻ})$ bằng một số 1, và từ $(0, \text{chẵn})$ chỉ đến được $(0, \text{lẻ})$ bằng một số 0. Các trạng thái với 1 hoạt động theo cùng cách.

Một từ bắt đầu tại một trạng thái có một dãy liền lẻ độ dài 1 và phải kết thúc tại một trạng thái như vậy. Với thứ tự các trạng thái như trên, các vectơ đánh dấu điểm đầu và điểm cuối đều là $\mathbf{u} = (1, 0, 1, 0)$, và @alg:tfm-faddeev cho $\det(I - xA) = 1 - 3x^2 + x^4$. Hàm sinh là
$$ x \, \mathbf{u}^{\mathsf T} (I - xA)^{-1} \mathbf{u} = \frac{2x (1 + x - x^2)}{(1 - x - x^2)(1 + x - x^2)} = \frac{2x}{1 - x - x^2} , $$
nên số đó là $2 F_n$. Định thức có một thừa số bị giản ước. Điều này thường gặp, và một đồ thị trạng thái nhỏ hơn sẽ cho ngay dạng rút gọn. Ở đây lý do là một song ánh. Một từ có các dãy liền lẻ được cho bởi chữ cái đầu của nó và danh sách độ dài các dãy liền của nó, một danh sách các số lẻ có tổng $n$. Gọi $b_n$ là số danh sách như vậy. Các danh sách có phần tử cuối bằng 1 có $b_{n-1}$ cái, và các danh sách có phần tử cuối ít nhất bằng 3 trở thành các danh sách cho $n - 2$ khi bạn trừ 2 khỏi phần tử đó. Vậy $b_n = b_{n-1} + b_{n-2}$ với $b_1 = b_2 = 1$, và $b_n = F_n$.

::: check chk:tfm-method
1. Viết ma trận chuyển của các từ trên 0, 1 và 2 trong đó không có hai chữ cái kề nhau nào bằng nhau, và đếm các từ độ dài 4.
2. Chu trình $C_6$ có bao nhiêu phép tô màu đúng bằng 4 màu?
3. Liệt kê 6 từ độ dài 4 chỉ có các dãy liền độ dài lẻ.
:::
