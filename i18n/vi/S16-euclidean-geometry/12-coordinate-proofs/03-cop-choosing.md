---
title: "Chọn hệ trục"
source: content/S16-euclidean-geometry/12-coordinate-proofs/03-cop-choosing.md
source_hash: "3929e40d"
translator: agent
reviewed_by: ""
---

Bây giờ ta dùng tọa độ để chứng minh định lý. Công việc gồm hai phần: đặt hình lên hệ trục, rồi tính toán. Một cách chọn hệ trục tốt làm cho phép tính ngắn. Một cách chọn tồi làm cho phép tính dài, hoặc chứng minh được ít hơn điều định lý nói.

::: definition def:cop-coordinate-proof (Chứng minh bằng tọa độ)
Một **chứng minh bằng tọa độ** của một định lý chọn một hệ trục, gán cho các điểm của hình những tọa độ bằng chữ, và chứng minh khẳng định bằng cách tính toán với các công thức của @sec:cop-axes và @sec:cop-lines.
:::

## Ta được chọn hệ trục

Ở @def:cop-axes, trục hoành, điểm $O$ và cách ghép số trên các trục đều được chọn tự do. Vì vậy trong một chứng minh, ta có thể đặt gốc tọa độ tại một điểm bất kỳ của hình và đặt trục hoành dọc theo một đường thẳng bất kỳ đi qua điểm đó. Ta cũng có thể chọn phía nào của $O$ trên mỗi trục ứng với các số dương (@def:prf-axiom-ruler (c)). Các định lý của cuốn sách này nói về độ dài, góc, đường thẳng song song và trung điểm, và không điều nào trong số đó phụ thuộc vào hệ trục. Hệ trục là một công cụ ta đặt lên hình, giống như ta đặt thước dọc theo một đoạn thẳng ở chỗ thuận tiện.

Bốn quy tắc sau giúp ích:

1. Đặt gốc tọa độ tại một điểm có nhiều điều kiện gặp nhau, như một đỉnh hoặc một trung điểm, và đặt một trục dọc theo một đường thẳng của hình.
2. Cho tọa độ bằng chữ, không bằng số. Một chứng minh bằng số chỉ chứng minh định lý cho một hình.
3. Nếu chứng minh cần đến trung điểm, hãy viết $2a$ thay cho $a$. Khi đó tọa độ của các trung điểm không có phân số.
4. Đếm số chữ, như ở @pit:cop-special-position dưới đây.

## Hình bình hành và trung điểm

::: example ex:cop-parallelogram (Hai đường chéo của hình bình hành)
Ta chứng minh bằng tọa độ rằng hai đường chéo của hình bình hành cắt nhau tại trung điểm của mỗi đường, như ở @thm:pgm-properties. Cho $ABCD$ là một hình bình hành. Đặt $A$ tại gốc tọa độ và trục hoành dọc theo $AB$, với $B$ ở phía dương, sao cho $A = (0, 0)$ và $B = (a, 0)$ với $a > 0$ (@fig:cop-placing (a)). Đặt $D = (b, c)$; khi đó $c \ne 0$, vì $D$ không nằm trên đường thẳng $AB$. Đặt $C = (p, q)$.

Cạnh $DC$ song song với $AB$, là đường nằm ngang, nên $DC$ nằm ngang (@thm:cop-parallel), và $q = c$. Cạnh $BC$ song song với $AD$. Nếu $b \ne 0$, đường thẳng $AD$ có hệ số góc $\frac{c}{b}$, và đường thẳng $BC$ có hệ số góc $\frac{c}{p - a}$, nên $p - a = b$. Nếu $b = 0$, đường thẳng $AD$ thẳng đứng, nên $BC$ cũng thẳng đứng, và $p = a = a + b$. Trong cả hai trường hợp,
$$ C = (a + b,\ c) . $$
Theo @cor:cop-midpoint, trung điểm của $AC$ là $\left( \frac{a + b}{2}, \frac{c}{2} \right)$, và trung điểm của $BD$ cũng là $\left( \frac{a + b}{2}, \frac{c}{2} \right)$. Vậy hai đường chéo cắt nhau tại trung điểm chung của chúng, tức là chúng cắt nhau tại trung điểm của mỗi đường. Công thức khoảng cách cho ngay các tính chất khác: $AB = DC = a$ và $AD^2 = BC^2 = b^2 + c^2$.
:::

::: figure fig:cop-placing {fig=s16-cop-placing width=0.85}
(a) Một hình bình hành có đỉnh $A$ tại gốc tọa độ và cạnh $AB$ trên trục hoành. (b) Một tam giác có đỉnh $B$ tại gốc tọa độ và cạnh $BC$ trên trục hoành; các tọa độ có thừa số 2, nên các trung điểm $M$ và $N$ không có phân số.
:::

::: example ex:cop-midpoint-theorem (Định lý đường trung bình)
Cho $M$ và $N$ là trung điểm của các cạnh $AB$ và $AC$ của tam giác $ABC$. Ta chứng minh lại @thm:pgm-midpoint: $MN \parallel BC$ và $MN = \frac12 BC$.

Đặt $B$ tại gốc tọa độ và trục hoành dọc theo $BC$, với $B = (0, 0)$, $C = (2c, 0)$ và $A = (2a, 2b)$, trong đó $c > 0$ và $b \ne 0$ (@fig:cop-placing (b)). Khi đó
$$ M = (a, b) , \qquad N = (a + c,\ b) . $$
Cả hai điểm đều có tung độ $b$, nên $MN$ nằm ngang, giống như $BC$, và $MN \parallel BC$ vì $b \ne 0$. Theo @prop:cop-level-distance, $MN = (a + c) - a = c$, và $BC = 2c$.
:::

Hãy so sánh với chứng minh ở Chương 5, chứng minh đó cần một hình bình hành thứ hai và phải xét cẩn thận các phía của đường thẳng. Ở đây công sức đã dồn vào @sec:cop-axes và @sec:cop-lines, và bản thân chứng minh chỉ dài vài dòng.

::: pitfall pit:cop-special-position (Cách chọn hệ trục làm mất trường hợp)
Một học sinh chứng minh một định lý cho mọi tam giác có các đỉnh $A = (0, a)$, $B = (-b, 0)$ và $C = (b, 0)$. Phép tính ngắn và đúng. Nhưng trong tam giác này $AB = AC = \sqrt{a^2 + b^2}$, nên nó là tam giác cân, và chứng minh chỉ đúng cho tam giác cân.

Đếm số chữ sẽ tìm ra lỗi. Nếu không kể cách chọn hệ trục, một tam giác được xác định bởi ba số, chẳng hạn ba cạnh của nó (@thm:cgr-sss). Vậy cách đặt một tam giác tổng quát cần ba chữ. Cách đặt ở @ex:cop-midpoint-theorem có ba chữ $a$, $b$ và $c$, nhưng cách đặt ở trên chỉ có hai. Tổng quát, $n$ điểm có $2n$ tọa độ, và cách chọn hệ trục có thể cố định ba trong số đó: hai cho gốc tọa độ và một cho hướng của trục hoành. Vậy một hình gồm $n$ điểm tự do cần $2n - 3$ chữ. Một hình bình hành được xác định bởi ba đỉnh của nó, nên nó cần $2 \cdot 3 - 3 = 3$ chữ, như ở @ex:cop-parallelogram. Một tứ giác cần 5 chữ.
:::

## Định lý Varignon cho mọi tứ giác

Bổ đề sau cho biết khi nào bốn điểm tạo thành một hình bình hành. Nó xét các bước đi từ một điểm đến điểm tiếp theo: độ thay đổi của hai tọa độ.

::: lemma lem:cop-same-steps (Các bước bằng nhau cho một hình bình hành)
Cho $P$, $Q$, $R$, $S$ là các điểm sao cho $P$, $Q$, $R$ không nằm trên một đường thẳng, và
$$ x_Q - x_P = x_R - x_S , \qquad y_Q - y_P = y_R - y_S . $$
Khi đó $PQRS$ là một hình bình hành, với $PQ = SR$.
:::

::: proof
Các đẳng thức cho $x_P + x_R = x_Q + x_S$ và $y_P + y_R = y_Q + y_S$. Theo @cor:cop-midpoint, các đoạn thẳng $PR$ và $QS$ có cùng trung điểm $M$. Điểm $Q$ không nằm trên đường thẳng $PR$, nên hai đường chéo là hai đoạn thẳng khác nhau, và chúng cắt nhau tại trung điểm $M$ của mỗi đường. Theo dấu hiệu (c) của @thm:pgm-tests, $PQRS$ là một hình bình hành. Theo @eq:cop-distance, $PQ^2 = (x_Q - x_P)^2 + (y_Q - y_P)^2 = SR^2$.
:::

::: theorem thm:cop-varignon (Định lý Varignon bằng tọa độ)
Cho $A$, $B$, $C$, $D$ là bốn điểm, và $P$, $Q$, $R$, $S$ là trung điểm của $AB$, $BC$, $CD$, $DA$. Nếu $P$, $Q$, $R$ không nằm trên một đường thẳng thì $PQRS$ là một hình bình hành. Các cạnh $PQ$ và $SR$ của nó có cùng hệ số góc với $AC$ hoặc thẳng đứng như $AC$, và $PQ = SR = \frac12 AC$.
:::

::: proof
Theo @cor:cop-midpoint,
$$ x_Q - x_P = \frac{x_B + x_C}{2} - \frac{x_A + x_B}{2} = \frac{x_C - x_A}{2} , \qquad x_R - x_S = \frac{x_C + x_D}{2} - \frac{x_D + x_A}{2} = \frac{x_C - x_A}{2} , $$
và điều tương tự đúng với các tung độ. Theo @lem:cop-same-steps, $PQRS$ là một hình bình hành. Bước đi từ $P$ đến $Q$ bằng một nửa bước đi từ $A$ đến $C$, nên hai đường thẳng có cùng hệ số góc hoặc cùng thẳng đứng, và $PQ^2 = \frac14 AC^2$ theo @eq:cop-distance.
:::

Chương 5 đã chứng minh định lý Varignon (@thm:pgm-varignon) cho tứ giác lồi, và chứng minh đó phải dùng các phía của đường thẳng một cách cẩn thận. Chứng minh bằng tọa độ không cần sự cẩn thận đó: nó đúng cả với tứ giác lõm và tứ giác tự cắt (@fig:cop-varignon). Điều kiện về $P$, $Q$, $R$ chỉ không thỏa mãn trong một trường hợp đặc biệt, mà @exr:cop-varignon-line sẽ tìm ra. Đây là một điểm mạnh của tọa độ: một phép tính không phụ thuộc vào thứ tự các điểm trên một đường thẳng hay vào các phía của một đường thẳng. @sec:cop-compare cho thấy chính điều này cũng có thể che giấu các trường hợp.

::: figure fig:cop-varignon {fig=s16-cop-varignon width=0.8}
Các trung điểm $P$, $Q$, $R$, $S$ của các cạnh của (a) một tứ giác lõm, tức là tứ giác có một góc lớn hơn $180^\circ$ tại $C$, và (b) một tứ giác tự cắt. Trong cả hai trường hợp, $PQRS$ là hình bình hành có các cạnh song song với các đường chéo nét đứt $AC$ và $BD$.
:::

## Độ dài đường trung tuyến

::: theorem thm:cop-apollonius (Định lý Apollonius)
Cho $D$ là trung điểm của cạnh $BC$ của tam giác $ABC$. Khi đó
$$ AB^2 + AC^2 = 2\,AD^2 + 2\,BD^2 . $$
:::

::: proof
Đặt $D$ tại gốc tọa độ và trục hoành dọc theo $BC$: $B = (-d, 0)$, $C = (d, 0)$ với $d > 0$, và $A = (p, q)$ với $q \ne 0$. Đó là ba chữ, đúng như một tam giác cần. Theo @eq:cop-distance,
$$ AB^2 + AC^2 = (p + d)^2 + q^2 + (p - d)^2 + q^2 = 2(p^2 + q^2) + 2d^2 = 2\,AD^2 + 2\,BD^2 . $$
:::

Với các cạnh $a = BC$, $b = CA$ và $c = AB$, định lý cho độ dài đường trung tuyến: $BD = \frac{a}{2}$, nên
$$ AD^2 = \frac{2b^2 + 2c^2 - a^2}{4} . $$ {#eq:cop-median}

::: example ex:cop-median (Đường trung tuyến tính từ các cạnh)
Một tam giác có các cạnh $AB = 5$, $AC = 7$ và $BC = 6$. Theo @eq:cop-median, đường trung tuyến kẻ từ $A$ có $AD^2 = \frac{50 + 98 - 36}{4} = 28$, nên $AD = 2\sqrt7 \approx 5.29$.
:::

## Diện tích từ tọa độ

Phần này dùng công thức $\frac12 \cdot \text{đáy} \cdot \text{chiều cao}$ cho diện tích tam giác, công thức mà Chương 10 chứng minh từ tiên đề về diện tích.

::: proposition prop:cop-triangle-area (Diện tích tam giác từ các đỉnh)
Cho $A = (x_A, y_A)$, $B = (x_B, y_B)$ và $C = (x_C, y_C)$ là các đỉnh của một tam giác. Đặt $p = x_B - x_A$, $q = y_B - y_A$, $u = x_C - x_A$ và $v = y_C - y_A$. Khi đó
$$ \operatorname{area}(ABC) = \tfrac12\,|pv - qu| . $$ {#eq:cop-triangle-area}
:::

::: proof
Đường thẳng $AB$ có phương trình $qx - py = q x_A - p y_A$. Điểm $A$ thỏa mãn phương trình này, và $B$ cũng vậy, vì $q(x_A + p) - p(y_A + q) = q x_A - p y_A$. Theo @exr:cop-distance-line (b), chiều cao kẻ từ $C$ là
$$ h = \frac{|q x_C - p y_C - q x_A + p y_A|}{\sqrt{p^2 + q^2}} = \frac{|qu - pv|}{\sqrt{p^2 + q^2}} , $$
và đáy là $AB = \sqrt{p^2 + q^2}$. Vậy diện tích là $\frac12 \cdot AB \cdot h = \frac12 |pv - qu|$.
:::

Nếu khai triển $pv - qu$, ta được
$$ (x_A y_B - x_B y_A) + (x_B y_C - x_C y_B) + (x_C y_A - x_A y_C) . $$
Cùng quy luật đó cho diện tích của một đa giác $P_1 P_2 \dots P_n$ có các cạnh không cắt nhau: nó bằng $\frac12$ giá trị tuyệt đối của tổng các số $x_i y_{i+1} - x_{i+1} y_i$, trong đó $P_{n+1}$ nghĩa là $P_1$. Đây là công thức “dây giày”. Ở đây ta không chứng minh nó với $n > 3$; @exr:cop-shoelace kiểm tra nó trên một ví dụ của Chương 10.

::: check chk:cop-choosing
1. Cách đặt một hình chữ nhật tổng quát cần bao nhiêu chữ? Một hình vuông thì sao?
2. Một học sinh chứng minh một điều cho mọi hình bình hành với $A = (0, 0)$, $B = (a, 0)$, $C = (a, c)$ và $D = (0, c)$. Học sinh đó đã chứng minh được điều gì?
3. Một tam giác có các cạnh $AB = 4$, $AC = 6$ và $BC = 8$. Tìm độ dài đường trung tuyến kẻ từ $A$.
4. Tìm diện tích tam giác có các đỉnh $(1, 1)$, $(5, 2)$ và $(2, 4)$.
:::
