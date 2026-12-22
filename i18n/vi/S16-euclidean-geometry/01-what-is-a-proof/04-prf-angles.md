---
title: Góc và thước đo góc
source: content/S16-euclidean-geometry/01-what-is-a-proof/04-prf-angles.md
source_hash: "06bb84e4"
translator: agent
reviewed_by: ""
---

Ở S7, bạn đã đo góc bằng thước đo góc, theo độ, từ 0 đến 180. Tiên đề thứ tư biến thước đo góc thành một quy tắc của hình học, giống như Tiên đề 2 đã làm với cái thước. Trước hết ta định nghĩa góc.

::: definition def:prf-angle (Góc và miền trong của góc)
Cho $A$, $O$ và $B$ là ba điểm không thẳng hàng. Góc $\angle AOB$ là hình gồm hai tia $OA$ và $OB$. Điểm $O$ là đỉnh của góc, và hai tia là hai cạnh của góc. Một điểm $D$ nằm trong miền trong của $\angle AOB$ nếu $D$ ở cùng phía với $B$ đối với đường thẳng $OA$, và ở cùng phía với $A$ đối với đường thẳng $OB$.
:::

Như vậy, trong sách này một góc luôn nhỏ hơn góc bẹt: hai cạnh của nó không nằm trên một đường thẳng. Miền trong là vùng nằm giữa hai cạnh, được tô đậm trong @fig:prf-angle (a). Ta viết $\angle AOB$ cho cả góc và số đo của nó theo độ, như trong $\angle AOB = 62^\circ$.

::: figure fig:prf-angle {fig=s16-prf-angle width=0.95}
(a) Miền trong của $\angle AOB$ được tô đậm; $D$ nằm trong đó, nên $\angle AOD + \angle DOB = \angle AOB$. (b) Hai tia $OA$ và $OB$ đối nhau, nên $\angle AOC$ và $\angle COB$ là hai góc kề bù, và $x + y = 180^\circ$.
:::

::: definition def:prf-axiom-protractor (Tiên đề 4: thước đo góc)
(a) Mỗi góc $\angle AOB$ có một số nằm giữa 0 và 180, là số đo của nó theo độ.

(b) Cho $OA$ là một tia trên đường thẳng $\ell$, và chọn một phía của $\ell$. Với mỗi số $x$ mà $0 < x < 180$, có đúng một tia $OB$, với $B$ ở phía đã chọn, sao cho $\angle AOB = x^\circ$.

(c) Nếu $D$ nằm trong miền trong của $\angle AOB$ thì $\angle AOD + \angle DOB = \angle AOB$.

(d) Nếu $OA$ và $OB$ là hai tia đối nhau và $C$ không nằm trên đường thẳng $AB$ thì $\angle AOC + \angle COB = 180^\circ$.
:::

Phần (b) chính là thước đo góc: đặt thước dọc theo $OA$, ở một phía của đường thẳng, và mỗi số trên vạch chia cho một tia. Phần (c) là phép cộng góc. Phần (d) là sự kiện các góc trên một đường thẳng có tổng bằng $180^\circ$; ta đặt tên cho cặp góc này.

::: definition def:prf-linear-pair (Hai góc kề bù)
Hai góc $\angle AOC$ và $\angle COB$ là **hai góc kề bù** nếu $OA$ và $OB$ là hai tia đối nhau và $C$ không nằm trên đường thẳng $AB$.
:::

Theo Tiên đề 4 (d), hai góc kề bù có tổng bằng $180^\circ$. Như ở S7, góc $90^\circ$ là góc vuông, và hai đường thẳng vuông góc nếu chúng cắt nhau và một trong các góc tại giao điểm của chúng là góc vuông. Định nghĩa tiếp theo chuẩn bị cho định lý đầu tiên của @sec:prf-first-theorems.

::: definition def:prf-vertical (Hai góc đối đỉnh)
Cho hai đường thẳng cắt nhau tại một điểm $O$. Hai góc tại $O$ là *hai góc đối đỉnh* nếu mỗi cạnh của góc này là tia đối của một cạnh của góc kia.
:::

Trong @fig:prf-vertical (ở mục sau), cạnh $OA$ của góc 1 là tia đối của cạnh $OB$ của góc 3, và $OC$ là tia đối của $OD$. Vậy góc 1 và góc 3 là hai góc đối đỉnh. Đây là tên mà S12, Chương 1 đã dùng. Nhiều sách tiếng Anh gọi chúng là vertical angles.

::: example ex:prf-linear-pair-algebra (Một phương trình từ hai góc kề bù)
Hai góc $\angle AOC = (3x + 10)^\circ$ và $\angle COB = (2x - 5)^\circ$ là hai góc kề bù. Tìm số đo của chúng.

Theo Tiên đề 4 (d), $(3x + 10) + (2x - 5) = 180$, nên $5x + 5 = 180$ và $x = 35$. Hai góc là $3 \cdot 35 + 10 = 115^\circ$ và $2 \cdot 35 - 5 = 65^\circ$. Thử lại: $115 + 65 = 180$.
:::

::: example ex:prf-angle-addition (Phép cộng góc)
Trong @fig:prf-angle (a), $\angle AOB = 62^\circ$ và $D$ nằm trong miền trong với $\angle AOD = 30^\circ$. Theo Tiên đề 4 (c), $\angle DOB = 62^\circ - 30^\circ = 32^\circ$. Nếu thay vào đó ta được cho $\angle AOD = 70^\circ$ thì $D$ không thể nằm trong miền trong của $\angle AOB$: theo Tiên đề 4 (c), góc $\angle DOB$ sẽ bằng $62^\circ - 70^\circ < 0$, điều mà Tiên đề 4 (a) không cho phép.
:::

::: check chk:prf-angles
1. Khi $O$ nằm giữa $A$ và $B$, hình gồm hai tia $OA$ và $OB$ có phải là một góc theo nghĩa của sách này không?
2. Một góc trong hai góc kề bù bằng $47^\circ$. Tìm góc kia.
3. $D$ nằm trong miền trong của $\angle AOB$, với $\angle AOD = 2\angle DOB$ và $\angle AOB = 81^\circ$. Tìm $\angle DOB$.
4. Hai đường thẳng cắt nhau tại $O$. Chúng tạo ra bao nhiêu cặp góc đối đỉnh?
:::
