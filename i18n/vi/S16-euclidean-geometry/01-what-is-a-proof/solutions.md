---
title: Lời giải
source: content/S16-euclidean-geometry/01-what-is-a-proof/solutions.md
source_hash: "79317825"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:prf-why
1. Có, 16, miễn là không có ba đường thẳng nào đi qua cùng một điểm bên trong đường tròn.
2. $41^2 + 41 + 41 = 41 \cdot 43 = 1763$. Đó không phải là số nguyên tố.
3. Không: một phép đo không có trong danh sách các lý do. Có: một định nghĩa là một lý do.
:::

::: answer chk:prf-terms
1. Điểm, đường thẳng, khoảng cách và số đo góc.
2. Quá rộng. Một tứ giác có góc vuông ở cả hai đầu của một cạnh, và các góc $60^\circ$ và $120^\circ$ ở hai đỉnh còn lại, có hai góc vuông nhưng không phải là hình chữ nhật.
3. 10, mỗi cặp điểm một đường thẳng.
:::

::: answer chk:prf-ruler
1. $PQ = |-3 - 5| = 8$, và trung điểm có số $\frac{-3 + 5}{2} = 1$.
2. $A$, vì $BA + AC = 4 + 3 = 7 = BC$.
3. Có: $A$ là gốc của tia $AB$. Có: $B$ là gốc của tia $BA$.
4. Có. $P$ nằm cùng phía với $Q$ còn $R$ thì không, nên $P$ và $R$ nằm khác phía, và đoạn thẳng $PR$ cắt $\ell$ theo Tiên đề 3 (b).
:::

::: answer chk:prf-angles
1. Không. Hai cạnh của một góc không nằm trên một đường thẳng, mà ở đây $A$, $O$ và $B$ thẳng hàng.
2. $180^\circ - 47^\circ = 133^\circ$.
3. Theo Tiên đề 4 (c), $2\angle DOB + \angle DOB = 81^\circ$, nên $\angle DOB = 27^\circ$.
4. Hai cặp.
:::

::: answer chk:prf-first-theorems
1. $\angle 1 + 3\angle 1 = 180^\circ$, nên $\angle 1 = 45^\circ$ và $\angle 2 = 135^\circ$. Theo @thm:prf-vertical-angles, $\angle 3 = \angle 1 = 45^\circ$ và $\angle AOD = \angle 2 = 135^\circ$.
2. Giả thiết: hai đường thẳng phân biệt $\ell$ và $m$. Cần chứng minh: chúng không có hai điểm chung phân biệt.

| Khẳng định | Lý do |
| --- | --- |
| 1. Giả sử $P \ne Q$ nằm trên $\ell$ và trên $m$ | giả sử, để đi đến mâu thuẫn |
| 2. $\ell$ và $m$ đều chứa $P$ và $Q$ | 1 |
| 3. $\ell = m$ | 2 và Tiên đề 1 (a) |
| 4. Điều này mâu thuẫn với giả thiết, nên điều giả sử là sai | 3, và $\ell \ne m$ là giả thiết |

3. Hai góc bên cạnh góc vuông tạo với nó thành hai góc kề bù, nên mỗi góc bằng $180^\circ - 90^\circ = 90^\circ$. Góc thứ tư là góc đối đỉnh với góc vuông, nên nó bằng $90^\circ$ theo @thm:prf-vertical-angles.
:::

::: answer chk:prf-converse
1. Giả thiết: một điểm nằm trên đường vuông góc với $\ell$ tại $P$. Kết luận: điểm đó cách đều $A$ và $B$.
2. “Nếu hai đường thẳng cắt nhau thì chúng vuông góc.” Mệnh đề này sai: hai đường thẳng có thể cắt nhau theo một góc $30^\circ$.
3. “Nếu $n$ không chẵn thì $n^2$ không chẵn”, tức là, nếu $n$ lẻ thì $n^2$ lẻ.
:::

## Bài tập

::: solution exr:prf-name-reason
(a) Một định lý, @thm:prf-lines-meet-once. (b) Một tiên đề, Tiên đề 1 (a). (c) Một định nghĩa, @def:prf-between. (d) Một tiên đề, Tiên đề 4 (d). (e) Một định lý, @prop:prf-midpoint.
:::

::: solution exr:prf-six-points-lines
Mỗi cặp điểm cho đúng một đường thẳng, theo Tiên đề 1 (a). Không có hai cặp nào cho cùng một đường thẳng, vì nếu không thì có ba điểm thẳng hàng, như trong @ex:prf-four-points. Có $\frac{6 \cdot 5}{2} = 15$ cặp, nên có 15 đường thẳng. Nếu có ba điểm thẳng hàng thì 3 cặp của chúng cho một đường thẳng thay vì ba, nên có $15 - 3 + 1 = 13$ đường thẳng.
:::

::: solution exr:prf-ruler-numbers
(a) $PQ = |-4 - 3| = 7$, $QR = |3 - 1| = 2$ và $PR = |-4 - 1| = 5$.

(b) $R$, vì số 1 của nó nằm giữa $-4$ và $3$. Kiểm tra: $PR + RQ = 5 + 2 = 7 = PQ$.

(c) $\frac{-4 + 3}{2} = -\frac{1}{2}$.
:::

::: solution exr:prf-three-lines
$B$ nằm trong miền trong của $\angle AOC$, nên $\angle AOC = 40^\circ + 75^\circ = 115^\circ$ theo Tiên đề 4 (c). Hai tia $OA$ và $OD$ đối nhau, nên $\angle AOC$ và $\angle COD$ là hai góc kề bù, và $\angle COD = 180^\circ - 115^\circ = 65^\circ$. Tiếp theo, $\angle DOE = \angle AOB = 40^\circ$, $\angle EOF = \angle BOC = 75^\circ$ và $\angle FOA = \angle COD = 65^\circ$, mỗi lần theo @thm:prf-vertical-angles, vì $OD$, $OE$ và $OF$ lần lượt đối với $OA$, $OB$ và $OC$. Kiểm tra: tổng sáu góc bằng $360^\circ$.
:::

::: solution exr:prf-linear-pair-x
$(4x - 12) + (x + 7) = 180$, nên $5x - 5 = 180$ và $x = 37$. Hai góc là $136^\circ$ và $44^\circ$.
:::

::: solution exr:prf-converses
Cả bốn mệnh đề đều đúng, và cả bốn mệnh đề đảo đều sai.

(a) “Nếu một tam giác là tam giác cân thì nó là tam giác đều.” Tam giác có các cạnh 5, 5 và 3 là tam giác cân nhưng không phải tam giác đều.

(b) “Nếu hai góc bằng nhau thì chúng là góc vuông.” Hai góc $40^\circ$.

(c) “Nếu một số chia hết cho 3 thì nó chia hết cho 6.” Số 9.

(d) “Nếu $M$ nằm giữa $A$ và $B$ thì $M$ là trung điểm của $AB$.” Trên một thước thẳng với $A$ ở 0 và $B$ ở 4, điểm $M$ ở 1.
:::

::: solution exr:prf-definitions
(a) “Hình” quá rộng. Hai đường thẳng vuông góc tạo thành bốn góc vuông, nhưng chúng không phải là hình chữ nhật. Tốt hơn: hình chữ nhật là một tứ giác có bốn góc vuông.

(b) Đường thẳng kéo dài mãi, nên “trong hình vẽ” phụ thuộc vào cách vẽ. Tốt hơn: hai đường thẳng song song nếu chúng không có điểm chung nào (trong mặt phẳng).

(c) Quá rộng. Mỗi điểm trên đường vuông góc với $AB$ đi qua trung điểm của nó đều có $AM = MB$. Tốt hơn: trung điểm của $AB$ là điểm $M$ nằm giữa $A$ và $B$ với $AM = MB$.
:::

::: solution exr:prf-vertical-x
Hai góc đối đỉnh thì bằng nhau, nên $5x - 20 = 3x + 30$ và $x = 25$. Hai góc này bằng $105^\circ$. Hai góc còn lại kề bù với chúng, nên mỗi góc bằng $75^\circ$.
:::

::: solution exr:prf-midpoint-formula
Theo @prop:prf-between-numbers, một điểm có số $m$ nằm giữa $A$ và $B$ đúng khi $a < m < b$. Với $m$ như vậy, $AM = m - a$ và $MB = b - m$. Vậy $AM = MB$ nghĩa là $m - a = b - m$, tức là $m = \frac{a + b}{2}$. Số này nằm giữa $a$ và $b$, nên nó là số của trung điểm.
:::

::: solution exr:prf-collinear-test
(a) Giả sử ngược lại rằng ba điểm thẳng hàng. Theo @cor:prf-one-between, một trong ba điểm nằm giữa hai điểm kia, nên một khoảng cách bằng tổng của hai khoảng cách còn lại. Nhưng $3 + 5 = 8 \ne 7$, $3 + 7 = 10 \ne 5$ và $5 + 7 = 12 \ne 3$. Vậy ba điểm không thẳng hàng.

(b) $PQ + QR = 2 + 6 = 8 = PR$, nên $Q$ nằm giữa $P$ và $R$.
:::

::: solution exr:prf-right-angle-four
| Khẳng định | Lý do |
| --- | --- |
| 1. $\angle AOC = 90^\circ$ | Giả thiết |
| 2. $OA$, $OB$ là hai tia đối nhau; $OC$, $OD$ là hai tia đối nhau | Giả thiết, @def:prf-segment-ray |
| 3. $\angle AOC + \angle COB = 180^\circ$ | 2, Tiên đề 4 (d) |
| 4. $\angle COB = 90^\circ$ | 1 và 3 |
| 5. $\angle BOD = \angle AOC = 90^\circ$ | 2, @thm:prf-vertical-angles, và 1 |
| 6. $\angle DOA = \angle COB = 90^\circ$ | 2, @thm:prf-vertical-angles, và 4 |
:::

::: solution exr:prf-bisectors-perpendicular
$P$ nằm trong miền trong của $\angle AOC$, nên $\angle AOC = \angle AOP + \angle POC = 2\angle POC$ theo Tiên đề 4 (c). Tương tự, $\angle COB = 2\angle COQ$. Hai góc $\angle AOC$ và $\angle COB$ là hai góc kề bù, nên $2\angle POC + 2\angle COQ = 180^\circ$ và $\angle POC + \angle COQ = 90^\circ$. Vì $C$ nằm trong miền trong của $\angle POQ$, Tiên đề 4 (c) cho $\angle POQ = \angle POC + \angle COQ = 90^\circ$.
:::

::: solution exr:prf-find-error
Bước 1 sai. Nó phát biểu kết luận của định lý, và lý do của nó cũng sai: việc $N$ là một trung điểm cho $AN = \frac{1}{2}AM$, không phải $\frac{1}{4}AB$. Đây là lập luận vòng quanh, như trong @pit:prf-circular. Bỏ bước 1 đi, các bước 2 đến 4 là một chứng minh đúng.
:::

::: solution exr:prf-pattern-fails
Không. $2^{11} - 1 = 2047 = 23 \cdot 89$, không phải là số nguyên tố, dù 11 là số nguyên tố. Bốn trường hợp không chứng minh được một mệnh đề về mọi số nguyên tố.
:::

::: solution exr:prf-sides-same-opposite
Chỉ có hai phía. $C$ không nằm cùng phía với $B$, còn $A$ nằm cùng phía với $B$, nên $A$ và $C$ nằm khác phía. Theo Tiên đề 3 (b), đoạn thẳng $AC$ cắt $\ell$.
:::

::: hint exr:prf-regions-formula
Vẽ từng đường thẳng một. Một đường mới cắt $k$ đường đã vẽ thì bị chia thành $k + 1$ mảnh. Mỗi mảnh làm gì với các miền?
:::

::: solution exr:prf-regions-formula
Bắt đầu với đường tròn và chưa có đường thẳng nào: 1 miền. Vẽ từng đường thẳng một. Một đường mới cắt $k$ đường đã vẽ, tại $k$ điểm khác nhau, thì bị chia thành $k + 1$ mảnh, và mỗi mảnh chia một miền thành hai. Vậy đường đó thêm $k + 1$ miền: 1 cho chính đường đó và 1 cho mỗi giao điểm. Cuối cùng, mỗi đường thẳng đã thêm 1, và mỗi giao điểm đã thêm 1. Một giao điểm bên trong đường tròn đến từ hai đường thẳng có bốn đầu mút khác nhau. Bốn điểm bất kỳ trong $n$ điểm cho đúng một giao điểm: giao điểm của hai đường chéo của tứ giác mà chúng tạo thành. Vậy có $\binom{n}{4}$ giao điểm, và số miền là $1 + \binom{n}{2} + \binom{n}{4}$. Với $n = 1, \dots, 6$, công thức cho $1$, $1 + 1 = 2$, $1 + 3 = 4$, $1 + 6 + 1 = 8$, $1 + 10 + 5 = 16$ và $1 + 15 + 15 = 31$. Với $n = 7$, nó cho $1 + 21 + 35 = 57$.
:::

::: hint exr:prf-segment-in-ray
Đặt một thước thẳng trên đường thẳng với $A$ ở 0 và $B$ ở $b > 0$, rồi tìm các số của các điểm trên mỗi tia.
:::

::: solution exr:prf-segment-in-ray
Đặt một thước thẳng trên đường thẳng $AB$ với $A$ ở 0 và $B$ ở $b > 0$ (Tiên đề 2 (c)). Theo @prop:prf-between-numbers, đoạn thẳng $AB$ là tập hợp các điểm có số thuộc $[0, b]$. Một điểm $C$ có $B$ nằm giữa $A$ và $C$ đúng khi $c > b$, nên tia $AB$ là tập hợp các số $\ge 0$. Một điểm $C$ có $A$ nằm giữa $B$ và $C$ đúng khi $c < 0$, nên tia $BA$ là tập hợp các số $\le b$. Các điểm nằm trên cả hai tia có số $\ge 0$ và $\le b$: đó là các điểm của đoạn thẳng $AB$.
:::

::: hint exr:prf-four-point-model
Ở câu (b), hãy liệt kê các đường thẳng đi qua điểm đó. Một đường thẳng đi qua điểm đó không cắt đường thẳng đã cho khi điểm thứ hai của nó không nằm trên đường thẳng đã cho.
:::

::: solution exr:prf-four-point-model
(a) Mỗi cặp điểm là một đường thẳng, nên qua hai điểm phân biệt có đúng một đường thẳng. Mỗi đường thẳng có 2 điểm. Không có đường thẳng nào có 3 điểm, nên $A$, $B$ và $C$ không nằm trên một đường thẳng.

(b) Lấy một điểm, chẳng hạn $A$, và một đường thẳng không đi qua nó, chẳng hạn $\{B, C\}$. Các đường thẳng đi qua $A$ là $\{A, B\}$, $\{A, C\}$ và $\{A, D\}$. Hai đường đầu cắt $\{B, C\}$, còn $\{A, D\}$ thì không. Vậy có đúng một đường thẳng đi qua $A$ không cắt đường thẳng đã cho. Điều này đúng với mọi cách chọn: đường thẳng đã cho chứa 2 trong 3 điểm còn lại, và điểm thứ ba cho đường thẳng duy nhất không cắt nó. Thế giới nhỏ này thậm chí có tính chất của tiên đề song song ở Chương 3, dù nó chỉ có 4 điểm. Tiên đề 2 loại bỏ nó.
:::

::: hint exr:prf-bisector-unique
Để chứng minh sự tồn tại, dùng Tiên đề 4 (b) với số $\frac{1}{2}\angle AOB$. Để chứng minh tính duy nhất, chỉ ra rằng mọi tia phân giác đều tạo với $OA$ một góc $\frac{1}{2}\angle AOB$.
:::

::: solution exr:prf-bisector-unique
Có một tia phân giác. Theo Tiên đề 4 (b), có một tia $OD$ với $D$ nằm cùng phía với $B$ đối với $OA$ và $\angle AOD = \frac{1}{2}\angle AOB$. Vì $\angle AOD < \angle AOB$, điểm $D$ nằm trong miền trong của $\angle AOB$, theo sự kiện đã cho. Theo Tiên đề 4 (c), $\angle DOB = \angle AOB - \angle AOD = \frac{1}{2}\angle AOB = \angle AOD$.

Chỉ có một tia phân giác. Cho $OE$ là một tia phân giác. Khi đó $E$ nằm trong miền trong, nên $\angle AOE + \angle EOB = \angle AOB$ theo Tiên đề 4 (c), và hai phần bằng nhau, nên $\angle AOE = \frac{1}{2}\angle AOB$. Ngoài ra $E$ nằm cùng phía với $B$ đối với $OA$. Theo tính duy nhất trong Tiên đề 4 (b), hai tia $OE$ và $OD$ trùng nhau.
:::

::: hint exr:prf-pasch
$A$ và $B$ nằm ở đâu đối với $\ell$? Sau đó hãy xét phía của $\ell$ chứa $C$.
:::

::: solution exr:prf-pasch
Đường thẳng $\ell$ cắt đoạn thẳng $AB$ tại một điểm khác $A$ và $B$. Nếu $A$ và $B$ nằm cùng phía đối với $\ell$ thì $AB$ không cắt $\ell$, theo Tiên đề 3 (a). Vậy $A$ và $B$ nằm khác phía. Điểm $C$ không nằm trên $\ell$, nên nó nằm ở một trong hai phía. Nếu $C$ nằm cùng phía với $A$ thì $C$ và $B$ nằm khác phía, và đoạn thẳng $BC$ cắt $\ell$ theo Tiên đề 3 (b). Nếu $C$ nằm cùng phía với $B$ thì $A$ và $C$ nằm khác phía, và đoạn thẳng $AC$ cắt $\ell$.
:::
