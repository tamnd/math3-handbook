---
title: Phép đo hình tròn
source: content/F12-history-of-mathematics/04-archimedes-and-apollonius/03-arch-circle.md
source_hash: "85f98b19"
translator: agent
reviewed_by: ""
---

Measurement of a Circle có ba mệnh đề. Mệnh đề thứ nhất cho diện tích, và mệnh đề thứ ba chặn tỉ số của chu vi với đường kính.

## Diện tích

Mệnh đề 1 viết [@heath1897, p. 91]:

> “Diện tích của mọi hình tròn bằng một tam giác vuông trong đó một trong hai cạnh góc vuông bằng bán kính, và cạnh kia bằng chu vi, của hình tròn.”

Archimedes chứng minh nó bằng các đa giác nằm trong và nằm ngoài hình tròn. Ở dạng hiện đại, ta nêu tên các sự kiện về các đa giác mà chứng minh dùng.

::: theorem thm:arch-circle-area (Measurement of a Circle, Mệnh đề 1) {lean="none: the statement takes the area and the circumference as given magnitudes with three properties, and Mathlib defines the area of a disc by a measure"}
Cho một hình tròn có bán kính $r$, chu vi $L$ và diện tích $C$. Giả sử rằng

1. một đa giác đều nội tiếp trong hình tròn có diện tích nhỏ hơn $C$ và chu vi nhỏ hơn $L$;
2. một đa giác đều ngoại tiếp hình tròn có diện tích lớn hơn $C$ và chu vi lớn hơn $L$;
3. với mỗi $e > 0$ có một đa giác đều nội tiếp và một đa giác đều ngoại tiếp mà diện tích của chúng khác $C$ ít hơn $e$.

Khi đó $C = rL/2$.
:::

::: proof
Đặt $K = rL/2$. Cắt một đa giác đều nội tiếp từ tâm thành các tam giác. Mỗi tam giác có một cạnh của đa giác làm đáy và có cùng chiều cao $h < r$. Vậy diện tích của đa giác bằng $h/2$ nhân với chu vi của nó, và theo sự kiện 1, số này nhỏ hơn $rL/2 = K$. Các tam giác của một đa giác ngoại tiếp có chiều cao $r$, nên diện tích của nó bằng $r/2$ nhân với chu vi của nó, và theo sự kiện 2, số này lớn hơn $K$.

Giả sử $C > K$. Theo sự kiện 3, có một đa giác nội tiếp với diện tích lớn hơn $C - (C - K) = K$. Điều này không thể xảy ra. Giả sử $C < K$. Theo sự kiện 3, có một đa giác ngoại tiếp với diện tích nhỏ hơn $C + (K - C) = K$. Điều này cũng không thể xảy ra. Vậy $C = K$.
:::

Sự kiện 3 là phương pháp vét cạn của @sec:eucl-exhaustion: nhân đôi số cạnh lấy đi nhiều hơn một nửa phần còn lại, và @lem:eucl-x1 làm cho phần còn lại nhỏ. Khác với Euclid trong XII.2, Archimedes dùng cả hai loại đa giác, mỗi loại cho một trường hợp. Với công thức hiện đại $L = 2\pi r$, định lý nói rằng $C = \pi r^2$, nhưng Archimedes không viết công thức nào như thế.

## Nhân đôi các đa giác

Mệnh đề 3 chặn tỉ số $L : d$, trong đó $d$ là đường kính. Archimedes bắt đầu từ các hình lục giác và nhân đôi số cạnh bốn lần, cho tới 96. @fig:arch-polygons cho thấy bước đầu tiên của ông. Đường thẳng $CA$ tiếp xúc với đường tròn tại $A$, và góc $AOC$ bằng $30^\circ$, nên $AC$ bằng một nửa cạnh của hình lục giác ngoại tiếp. Đường thẳng $OD$ chia đôi góc $AOC$, nên $AD$ bằng một nửa cạnh của đa giác 12 cạnh ngoại tiếp.

::: figure fig:arch-polygons {fig=f12-arch-polygons width=0.45}
Một hình tròn với hình lục giác và đa giác 12 cạnh ngoại tiếp và hình lục giác nội tiếp. $CA$ tiếp xúc với đường tròn tại $A$, góc $AOC$ bằng $30^\circ$, và $OD$ chia đôi góc đó. Theo Measurement of a Circle, Mệnh đề 3 [@heath1897, pp. 93-94].
:::

Theo Elements VI.3, đường phân giác chia $AC$ theo tỉ số của hai cạnh, $CD : DA = OC : OA$. Do đó $OA : AD = (OC + OA) : CA$. Với $OA = 1$ và góc $AOC = \theta$, đây là quy tắc
$$ \cot\tfrac{\theta}{2} = \cot\theta + \csc\theta, \qquad \csc^2\tfrac{\theta}{2} = \cot^2\tfrac{\theta}{2} + 1. $$ {#eq:arch-bisector}
Archimedes dùng nó với các độ dài thay cho các côtang. Với một người đọc hiện đại, nó cho hai công thức truy hồi. Lấy một hình tròn có đường kính 1, và gọi $P_n$ và $p_n$ là chu vi của đa giác đều $n$ cạnh ngoại tiếp và nội tiếp. Một cạnh của đa giác $n$ cạnh bên ngoài bằng $\tan(\pi/n)$ và một cạnh của đa giác bên trong bằng $\sin(\pi/n)$, nên $P_n = n\tan(\pi/n)$ và $p_n = n\sin(\pi/n)$.

::: proposition prop:arch-doubling (Nhân đôi các đa giác) {lean="none: two identities of trigonometry, and the text proves them in three lines from the half-angle formulas"}
Với mọi $n \ge 3$,
$$ P_{2n} = \frac{2p_nP_n}{p_n + P_n}, \qquad p_{2n} = \sqrt{p_n P_{2n}}. $$
:::

::: proof
Đặt $\theta = \pi/n$. Khi đó
$$ \frac{1}{P_n} + \frac{1}{p_n} = \frac{\cos\theta + 1}{n\sin\theta} = \frac{1}{n\tan(\theta/2)} = \frac{2}{P_{2n}}, $$
vì $(1 + \cos\theta)/\sin\theta = \cot(\theta/2)$. Đây là công thức thứ nhất. Với công thức thứ hai, $\sin\theta = 2\sin(\theta/2)\cos(\theta/2)$ cho
$$ p_nP_{2n} = 2n^2\sin\theta\tan\tfrac{\theta}{2} = 4n^2\sin^2\tfrac{\theta}{2} = p_{2n}^2. $$
:::

Vậy $P_{2n}$ là trung bình điều hòa của $p_n$ và $P_n$, và $p_{2n}$ là trung bình nhân của $p_n$ và $P_{2n}$. Chương trình trong examples/F12/archimedes chạy các công thức truy hồi từ $P_6 = 2\sqrt3$ và $p_6 = 3$.

::: example ex:arch-perimeters (Các chu vi từ 6 tới 96 cạnh)
Các giá trị chính xác với $n = 12$ là $P_{12} = 12(2 - \sqrt3)$ và $p_{12} = 3(\sqrt6 - \sqrt2)$. Bảng cho các chu vi với sáu chữ số thập phân, và bên cạnh chúng là các cận mà các phân số của Archimedes cho.

| $n$ | $P_n$ | Archimedes, cận trên | $p_n$ | Archimedes, cận dưới |
| --- | --- | --- | --- | --- |
| $6$ | $3.464102$ | $3.464151$ | $3$ | $3$ |
| $12$ | $3.215390$ | $3.215412$ | $3.105829$ | $3.105765$ |
| $24$ | $3.159660$ | $3.159729$ | $3.132629$ | $3.132447$ |
| $48$ | $3.146086$ | $3.146193$ | $3.139350$ | $3.139224$ |
| $96$ | $3.142715$ | $3.142827$ | $3.141032$ | $3.140910$ |

Mỗi phân số nằm về phía an toàn của giá trị chính xác.
:::

## Các cận

Archimedes cần $\sqrt3$, vì $\cot 30^\circ = \sqrt3$ và $\csc 30^\circ = 2$. Ông dùng $265/153 < \sqrt3 < 1351/780$ (pp. 94 và 96) và không nói ông đã tìm ra chúng như thế nào. Cả hai đều dễ kiểm tra: $265^2 = 70225 < 70227 = 3 \cdot 153^2$, và $1351^2 = 1825201 > 1825200 = 3 \cdot 780^2$. Theo cách nói hiện đại, $265^2 - 3 \cdot 153^2 = -2$ và $1351^2 - 3 \cdot 780^2 = 1$.

Sau đó ông áp dụng @eq:arch-bisector bốn lần với các phân số. Với các đa giác bên ngoài, ông giữ các cận dưới của $\cot$ và $\csc$, và với các đa giác bên trong, ông giữ các cận trên. Sau mỗi lần khai căn, ông làm tròn theo hướng an toàn. Bảng liệt kê các số của ông, như Heath cho ở pp. 94-98. Trong chuỗi bên ngoài, đơn vị là 153. Trong chuỗi bên trong, đơn vị đổi hai lần, vì Archimedes chia cho một thừa số chung: $5924\tfrac34 : 780 = 1823 : 240$ và $3661\tfrac{9}{11} : 240 = 1007 : 66$.

| góc | $\cot$ ngoài, ít nhất | $\csc$ ngoài, ít nhất | $\cot$ trong, nhiều nhất | $\csc$ trong, nhiều nhất | đơn vị trong |
| --- | --- | --- | --- | --- | --- |
| $30^\circ$ | $265$ | $306$ | $1351$ | $1560$ | $780$ |
| $15^\circ$ | $571$ | $591\tfrac18$ | $2911$ | $3013\tfrac34$ | $780$ |
| $7\tfrac12^\circ$ | $1162\tfrac18$ | $1172\tfrac18$ | $1823$ | $1838\tfrac{9}{11}$ | $240$ |
| $3\tfrac34^\circ$ | $2334\tfrac14$ | $2339\tfrac14$ | $1007$ | $1009\tfrac16$ | $66$ |
| $1\tfrac78^\circ$ | $4673\tfrac12$ |  | $2016\tfrac16$ | $2017\tfrac14$ | $66$ |

Góc $1\tfrac78^\circ$ là $\pi/96$. Archimedes kết thúc bằng câu [@heath1897, p. 98]: “Vậy tỉ số của chu vi với đường kính < 3 1/7 nhưng > 3 10/71.”

::: theorem thm:arch-pi-bounds (Các cận của Archimedes) {lean="none: the proof runs the two chains of the table in exact fractions, and Mathlib bounds pi by another chain of square roots that starts from the square"}
$$ \frac{223}{71} < \pi < \frac{22}{7}. $$
:::

::: proof
Kế hoạch là kẹp $\pi$ giữa hai chu vi với 96 cạnh, rồi chặn các chu vi này bằng các phân số của bảng.

Với $0 < x < \pi/2$ ta có $\sin x < x < \tan x$. Với $x = \pi/96$ điều này cho $p_{96} < \pi < P_{96}$.

Chuỗi bên ngoài. Gọi $c_k$ và $s_k$ là các số ở hàng $k$ chia cho 153, nên $c_0 \le \cot(\pi/6)$ và $s_0 = \csc(\pi/6)$. Giả sử $c_k \le \cot\theta$ và $s_k \le \csc\theta$ với góc $\theta$ của hàng $k$. Theo @eq:arch-bisector, $\cot(\theta/2) \ge c_k + s_k$, và bảng có $c_{k+1} = c_k + s_k$. Ngoài ra $\csc(\theta/2) = (\cot^2(\theta/2) + 1)^{1/2} \ge (c_{k+1}^2 + 1)^{1/2}$, và mỗi $s_{k+1}$ trong bảng có $s_{k+1}^2 \le c_{k+1}^2 + 1$. Chẳng hạn $591\tfrac18^2 = 349428.77$, số này không lớn hơn $571^2 + 153^2 = 349450$. Bằng quy nạp, $\cot(\pi/96) \ge 4673\tfrac12/153$, và
$$ P_{96} = \frac{96}{\cot(\pi/96)} \le \frac{96 \cdot 153}{4673\tfrac12} = \frac{14688}{4673\tfrac12} < \frac{22}{7}, $$
vì $7 \cdot 14688 = 102816 < 102817 = 22 \cdot 4673\tfrac12$.

Chuỗi bên trong. Ở đây mọi bất đẳng thức đều đổi chiều. Các số là các cận trên của $\cot$ và $\csc$, và bình phương của mỗi số ở cột $\csc$ không nhỏ hơn bình phương của số ở cột $\cot$ cộng với bình phương của đơn vị. Một lần đổi đơn vị chia cả hai số của một tỉ số cho cùng một thừa số và giữ nguyên tỉ số. Vậy $\csc(\pi/96) \le 2017\tfrac14/66$, và
$$ p_{96} = \frac{96}{\csc(\pi/96)} \ge \frac{96 \cdot 66}{2017\tfrac14} = \frac{6336}{2017\tfrac14} > \frac{223}{71}, $$
vì $71 \cdot 6336 = 449856 > 449846\tfrac34 = 223 \cdot 2017\tfrac14$. Cùng với $p_{96} < \pi < P_{96}$, điều này chứng minh định lý.
:::

Chương trình trong examples/F12/archimedes kiểm tra mọi bình phương của bảng bằng các phân số chính xác.

## Phát biểu lại làm mất gì

Archimedes chặn một tỉ số của hai độ dài, chu vi với đường kính. Ông không có số $\pi$ và không có hàm $\sin$. Mỗi cận là một tỉ số của hai đường thẳng trong một hình vẽ, và khoảng chênh cuối cùng là 1 phần 102817. Archimedes coi việc so sánh mỗi chu vi đa giác với chu vi hình tròn là đã biết, và ông không chứng minh điều gì về độ dài của một đường cong. Các công thức truy hồi của @prop:arch-doubling là một bản tóm tắt hiện đại: Archimedes làm bốn bước với các con số và không phát biểu quy tắc nào cho $n$ cạnh.

::: check chk:arch-circle

1. Trong @thm:arch-circle-area, sự kiện nào loại bỏ $C > K$, và sự kiện nào loại bỏ $C < K$?
2. Kiểm tra $1162\tfrac18^2 + 153^2 \ge 1172\tfrac18^2$.
3. Vì sao chuỗi bên trong cần các cận trên của $\csc$, còn chuỗi bên ngoài cần các cận dưới của $\cot$?
:::
