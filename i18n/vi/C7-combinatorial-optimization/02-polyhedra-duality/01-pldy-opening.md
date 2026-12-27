---
title: "Một góc có tọa độ một nửa"
source: content/C7-combinatorial-optimization/02-polyhedra-duality/01-pldy-opening.md
source_hash: "ff8d3f52"
translator: agent
reviewed_by: ""
---

Lấy đồ thị có các đỉnh 1, 2, 3 và các cạnh 12, 13, 23. Ta muốn một tập đỉnh lớn nhất có thể mà chứa nhiều nhất một đầu của mỗi cạnh. Hai đỉnh nào cũng được nối bằng một cạnh, nên câu trả lời là 1.

Bây giờ hãy viết câu hỏi bằng các con số. Đặt $x_i = 1$ nếu đỉnh $i$ được chọn, và $x_i = 0$ nếu không. Khi đó ta cực đại hóa $x_1 + x_2 + x_3$ với ràng buộc
$$ x_1 + x_2 \le 1, \qquad x_1 + x_3 \le 1, \qquad x_2 + x_3 \le 1, \qquad x_1, x_2, x_3 \in \{0, 1\} . $$ {#eq:pldy-triangle}

## Bài toán nới lỏng

Điều kiện $x_i \in \{0, 1\}$ là phần khó. Ta thay nó bằng $x_i \ge 0$, và được một bài toán quy hoạch tuyến tính. Nó là một bài toán nới lỏng (@def:gopt-relaxation). Các ràng buộc còn lại cho ngay $x_i \le 1$. Giá trị lớn nhất của nó là bao nhiêu? Hãy thử điểm $x = (1/2, 1/2, 1/2)$. Cả ba ràng buộc của các cạnh đều đúng, và tổng bằng $3/2$.

Không điểm nào tốt hơn. Cộng ba ràng buộc của các cạnh: $2x_1 + 2x_2 + 2x_3 \le 3$, nên $x_1 + x_2 + x_3 \le 3/2$. Một dòng này là một chứng minh, và ta tìm được nó với các hệ số nhân $1/2, 1/2, 1/2$ cho ba ràng buộc. Chúng là một nghiệm của bài toán đối ngẫu:
$$ \text{cực tiểu hóa } y_{12} + y_{13} + y_{23} \quad \text{với ràng buộc} \quad y_{12} + y_{13} \ge 1, \quad y_{12} + y_{23} \ge 1, \quad y_{13} + y_{23} \ge 1, \quad y \ge 0 . $$
Ràng buộc thứ nhất nói rằng $x_1$ có hệ số ít nhất bằng 1 trong tổng, và cứ thế tiếp tục.

Vậy bài toán quy hoạch tuyến tính trả lời $3/2$, còn câu trả lời đúng là 1. Nó cho một cận trên của bài toán, chứ không cho giá trị của bài toán.

## Các góc

Gọi $Q$ là tập các điểm $x \in \mathbb{R}^3$ với $x \ge 0$ và ba ràng buộc của các cạnh. Theo @prop:cvxs-extreme-active, một điểm của $Q$ là một góc khi và chỉ khi có ba ràng buộc độc lập trở thành đẳng thức tại đó. Có sáu ràng buộc, nên có 20 cách chọn ra ba. Chúng cho năm góc
$$ (0, 0, 0), \quad (1, 0, 0), \quad (0, 1, 0), \quad (0, 0, 1), \quad (1/2, 1/2, 1/2) . $$
Bốn góc đầu là các tập mà bài toán cho phép: tập rỗng và ba tập một đỉnh. Góc thứ năm không phải là một tập. Nó là nghiệm của ba ràng buộc của các cạnh khi chúng là đẳng thức, và nó nằm ở hình giữa của @fig:pldy-opening.

## Cách sửa

Ta tìm một bất đẳng thức mà cả bốn tập đều thỏa mãn, còn góc có tọa độ một nửa thì không. Một tập mà bài toán cho phép có nhiều nhất một đỉnh. Vậy $x_1 + x_2 + x_3 \le 1$ đúng với mọi tập đó, và sai tại $(1/2, 1/2, 1/2)$. Hãy thêm nó vào. Vì $x \ge 0$, nó kéo theo các ràng buộc của các cạnh. Vậy đa diện lồi mới là
$$ \{ x \in \mathbb{R}^3 : x \ge 0, \ x_1 + x_2 + x_3 \le 1 \} . $$
Nó có bốn ràng buộc và bốn góc: $(0, 0, 0)$, $(1, 0, 0)$, $(0, 1, 0)$ và $(0, 0, 1)$. Giá trị lớn nhất của $x_1 + x_2 + x_3$ là 1, và chứng minh đối ngẫu chỉ dài một dòng: dùng bất đẳng thức mới với hệ số nhân 1.

Theo nghĩa của đại số tuyến tính, bất đẳng thức mới không phải là một hệ quả của các bất đẳng thức khác, vì $(1/2, 1/2, 1/2)$ thỏa mãn tất cả các bất đẳng thức khác. Ta đã dùng việc $x$ là một điểm *nguyên*. Có thể thấy điều đó như sau: từ $2x_1 + 2x_2 + 2x_3 \le 3$ ta có $x_1 + x_2 + x_3 \le 3/2$, và một số nguyên nhiều nhất bằng $3/2$ thì nhiều nhất bằng 1.

::: example ex:pldy-weights (Cùng các đa diện lồi đó, với trọng số)
Cho các đỉnh có trọng số 4, 3, 2. Tập được phép nặng nhất là $\{1\}$, với trọng số 4. Trên $Q$, hàm $4x_1 + 3x_2 + 2x_3$ có các giá trị $0, 4, 3, 2$ tại bốn góc đầu và $9/2$ tại góc thứ năm. Vậy bài toán nới lỏng lại sai. Với các trọng số 5, 2, 1, giá trị thứ năm là 4, và bài toán nới lỏng cho câu trả lời đúng là 5. Nhưng một phương pháp phải dùng được cho mọi trọng số.
:::

## Các câu hỏi của chương

Với tam giác, ta đã đoán ra một bất đẳng thức và xem xét mọi góc. Với một đồ thị có 100 đỉnh thì không ai liệt kê nổi các góc. Vì vậy ta cần câu trả lời cho cả những họ bài toán.

1. Một bài toán cần những bất đẳng thức nào? Mục 2.5 cho thấy một đa diện lồi có số chiều đầy đủ có một danh sách nhỏ nhất, và nói cách nhận ra các bất đẳng thức của danh sách đó.
2. Làm sao chứng minh rằng một danh sách là đủ? Mục 2.6 cho thấy chỉ cần nhìn vào các *giá trị* tối ưu: nếu chúng là số nguyên với mọi trọng số nguyên, thì mọi góc đều là điểm nguyên.
3. Nếu danh sách dài thì sao? Với một số bài toán, danh sách nhỏ nhất có nhiều phần tử hơn sức chứa của mọi máy tính. Mục 2.8 và 2.9 cho thấy ta chỉ cần một cách nhanh để tìm ra một bất đẳng thức bị vi phạm.

::: check chk:pldy-opening
1. Tìm các trọng số $w_1, w_2, w_3 > 0$ sao cho có hai tập khác nhau cùng tối ưu trên đa diện lồi đã sửa.
2. Những ràng buộc nào của $Q$ trở thành đẳng thức tại $(1, 0, 0)$? Trong số đó có ba ràng buộc độc lập không?
3. Trong đồ thị đầy đủ có 4 đỉnh, ta cũng chỉ chọn được nhiều nhất một đỉnh. Giá trị lớn nhất của $x_1 + x_2 + x_3 + x_4$ với ràng buộc $x \ge 0$ và $x_i + x_j \le 1$ cho mọi $i \ne j$ là bao nhiêu?
:::
