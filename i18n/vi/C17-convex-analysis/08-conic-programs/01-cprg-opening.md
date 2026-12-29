---
title: "Điểm có các con đường ngắn nhất"
source: content/C17-convex-analysis/08-conic-programs/01-cprg-opening.md
source_hash: "58f32ecc"
translator: agent
reviewed_by: ""
---

Ba thị trấn nằm tại $A = (0, 0)$, $B = (4, 0)$ và $C = (0, 3)$. Ta muốn xây một kho hàng tại một điểm $x$ của mặt phẳng, và các con đường từ $x$ đến mỗi thị trấn. Chi phí là tổng độ dài
$$ f(x) = \lVert x - A \rVert + \lVert x - B \rVert + \lVert x - C \rVert . $$ {#eq:cprg-towns-cost}
Hàm $f$ lồi và có giá trị nhỏ nhất, nhưng nó không khả vi tại các thị trấn. Vậy quy tắc $\nabla f(x) = 0$ không áp dụng được ở mọi điểm.

## Hàm mục tiêu tuyến tính và ba nón

Cho mỗi con đường một biến mới $t_i$ với $t_i \ge \lVert x - a_i \rVert$, trong đó $a_1 = A$, $a_2 = B$ và $a_3 = C$. Khi đó bài toán là
$$ \text{cực tiểu hóa } t_1 + t_2 + t_3 \quad \text{với ràng buộc} \quad (x - a_i, t_i) \in \mathbb{L}^3 , \quad i = 1, 2, 3 . $$ {#eq:cprg-towns-primal}
Ở đây $\mathbb{L}^3$ là nón Lorentz gồm các cặp $(y, t) \in \mathbb{R}^2 \times \mathbb{R}$ với $\lVert y \rVert \le t$. Hàm mục tiêu đã trở thành tuyến tính, các ràng buộc là các ánh xạ afin vào một nón, và không còn hàm nào có điểm gãy.

## Cận dưới từ các vectơ đơn vị

Lấy ba vectơ $v_1, v_2, v_3$ trong mặt phẳng với $\lVert v_i \rVert \le 1$. Bất đẳng thức Cauchy-Schwarz cho $\lVert x - a_i \rVert \ge \langle v_i, a_i - x \rangle$. Cộng ba bất đẳng thức lại:
$$ f(x) \ge \sum_{i=1}^3 \langle v_i, a_i \rangle - \Big\langle \sum_{i=1}^3 v_i , x \Big\rangle . $$
Nếu $v_1 + v_2 + v_3 = 0$, thì vế phải không phụ thuộc vào $x$. Vậy mỗi bộ ba như vậy cho một cận dưới của giá trị nhỏ nhất, và ta được bài toán đối ngẫu
$$ \text{cực đại hóa } \sum_{i=1}^3 \langle v_i, a_i \rangle \quad \text{với ràng buộc} \quad \lVert v_i \rVert \le 1 , \quad v_1 + v_2 + v_3 = 0 . $$ {#eq:cprg-towns-dual}
Đây là đối ngẫu yếu của cặp bài toán này, và @sec:cprg-cones chứng minh nó cho mọi quy hoạch nón.

## Đáp số chính xác

Đặt $s = (25 + 12 \sqrt3)^{1/2} \approx 6.766433$ và
$$ v_1 = \tfrac1s \big( -2 - \tfrac32 \sqrt3 , \, -\tfrac32 - 2 \sqrt3 \big) , \quad v_2 = \tfrac1s \big( 4 + \tfrac32 \sqrt3 , \, -\tfrac32 \big) , \quad v_3 = \tfrac1s \big( -2 , \, 3 + 2 \sqrt3 \big) . $$
Mỗi $v_i$ có $s^2 \lVert v_i \rVert^2 = 25 + 12 \sqrt3$, nên nó là một vectơ đơn vị. Tổng của ba vectơ bằng $0$. Giá trị đối ngẫu là
$$ \sum_{i=1}^3 \langle v_i, a_i \rangle = \frac{4 (4 + \frac32 \sqrt3) + 3 (3 + 2 \sqrt3)}{s} = \frac{25 + 12 \sqrt3}{s} = s . $$
Vậy không có kho hàng nào có chi phí nhỏ hơn $s$.

Tiếp theo, lấy điểm
$$ x^* = \Big( \frac{162 - 16 \sqrt3}{193} , \, \frac{384 - 138 \sqrt3}{193} \Big) \approx (0.695789, 0.751176) . $$
Với mỗi $i$, vectơ $a_i - x^*$ là một bội dương của $v_i$. Với $i = 2$, ta có $a_2 - x^* = \frac{1}{193} (610 + 16 \sqrt3, \, 138 \sqrt3 - 384)$, và $v_2$ song song với $(8 + 3 \sqrt3, -3)$. Hai tọa độ đầu đều dương, và định thức của hai vectơ là
$$ -3 (610 + 16 \sqrt3) - (138 \sqrt3 - 384)(8 + 3 \sqrt3) = (-1830 - 48 \sqrt3) - (-1830 - 48 \sqrt3) = 0 . $$
Khi đó bất đẳng thức Cauchy-Schwarz xảy ra dấu bằng, $\lVert a_i - x^* \rVert = \langle v_i, a_i - x^* \rangle$, và
$$ f(x^*) = \sum_{i=1}^3 \langle v_i, a_i \rangle - \Big\langle \sum_{i=1}^3 v_i , x^* \Big\rangle = s . $$
Giá trị của bài toán gốc và của bài toán đối ngẫu bằng nhau, nên $x^*$ là một điểm cực tiểu, và bộ ba $(v_i)$ chứng minh điều đó (@fig:cprg-towns). Ba con đường có độ dài $1.02391$, $3.38852$ và $2.35400$.

::: figure fig:cprg-towns {fig=c17-cprg-towns width=0.7}
Các thị trấn $A$, $B$, $C$ và kho hàng tốt nhất $x^*$. Các mũi tên, vẽ bằng $0.6$ độ dài thật, là các vectơ đơn vị $v_1, v_2, v_3$ của chứng chỉ đối ngẫu. Chúng chỉ từ $x^*$ đến các thị trấn, tổng của chúng bằng $0$, và hai mũi tên bất kỳ tạo với nhau góc $120^\circ$.
:::

Ba vectơ đơn vị có tổng bằng $0$ tạo với nhau các góc bằng nhau, đều là $120^\circ$, nên các con đường rời $x^*$ theo các góc này. Đây là mô tả cổ điển của điểm Fermat. Cũng có một cách dựng bằng thước: quay $B$ quanh $A$ một góc $60^\circ$, về phía không chứa $C$, đến điểm $P = (2, -2 \sqrt3)$. Khi đó $\lVert C - P \rVert^2 = 4 + (3 + 2 \sqrt3)^2 = 25 + 12 \sqrt3$, bình phương của giá trị tối ưu.

## Một chương trình

Hàm `SolveTowns` dùng phép lặp Weiszfeld: điểm mới là trung bình của các thị trấn với các trọng số $1/\lVert x - a_i \rVert$. Sau đó nó lập các vectơ đơn vị $v_i = (a_i - x)/\lVert a_i - x \rVert$ và giá trị đối ngẫu $\sum \langle v_i, a_i \rangle$. Các phép kiểm thử kiểm tra rằng giá trị gốc, giá trị đối ngẫu và $s$ khớp nhau tới $10^{-12}$, và rằng điểm tính được khớp với $x^*$.

Những bài toán nào khác có hàm mục tiêu tuyến tính và các ràng buộc trong một nón? Các mục sau trả lời câu hỏi này cho ba họ nón.

::: check chk:cprg-opening
(a) Chứng minh rằng $a_3 - x^*$ là một bội dương của $v_3$. (b) Giả sử $v_1 + v_2 + v_3 = w \ne 0$. Chứng minh rằng vế phải của cận dần tới $-\infty$ dọc theo một đường thẳng gồm các điểm $x$. (c) Với hai thị trấn $a_1 \ne a_2$, hãy tìm một cặp đối ngẫu $v_1, v_2$ có giá trị $\lVert a_1 - a_2 \rVert$.
:::
