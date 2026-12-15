---
title: Những định lý đầu tiên
source: content/S16-euclidean-geometry/01-what-is-a-proof/05-prf-first-theorems.md
source_hash: "642c5811"
translator: agent
reviewed_by: ""
---

Bây giờ ta có bốn tiên đề, và ta chứng minh được những định lý đầu tiên. Một chứng minh có thể được viết bằng lời, như các chứng minh của @sec:prf-ruler. Trong lúc học, một bảng hai cột giúp ta dễ thấy từng lý do.

::: definition def:prf-two-column (Chứng minh hai cột)
Một **chứng minh hai cột** bắt đầu với giả thiết (Giả thiết), điều cần chứng minh (Cần chứng minh) và một hình vẽ. Sau đó là một bảng. Mỗi hàng có một khẳng định ở bên trái và lý do của nó ở bên phải. Một lý do là giả thiết, một tiên đề, một định nghĩa, một định lý đã chứng minh, hoặc các hàng trước cùng với một quy tắc của lôgic hay đại số. Hàng cuối cùng là điều cần chứng minh.
:::

## Hai góc đối đỉnh

::: figure fig:prf-vertical {fig=s16-prf-vertical width=0.45}
Hai đường thẳng $AB$ và $CD$ cắt nhau tại $O$. Góc 1 và góc 3 là hai góc đối đỉnh, và góc 2 kề bù với mỗi góc đó.
:::

::: theorem thm:prf-vertical-angles (Hai góc đối đỉnh thì bằng nhau)
Nếu hai góc là hai góc đối đỉnh thì chúng bằng nhau.
:::

::: proof
Giả thiết: hai đường thẳng $AB$ và $CD$ cắt nhau tại $O$, với $O$ nằm giữa $A$ và $B$ và nằm giữa $C$ và $D$, như trong @fig:prf-vertical. Viết $\angle 1 = \angle AOC$, $\angle 2 = \angle COB$ và $\angle 3 = \angle BOD$.

Cần chứng minh: $\angle 1 = \angle 3$.

| Khẳng định | Lý do |
| --- | --- |
| 1. $OA$ và $OB$ là hai tia đối nhau | Giả thiết, và @def:prf-segment-ray |
| 2. $\angle 1 + \angle 2 = 180^\circ$ | 1, và Tiên đề 4 (d): hai góc kề bù |
| 3. $OC$ và $OD$ là hai tia đối nhau | Giả thiết, và @def:prf-segment-ray |
| 4. $\angle 2 + \angle 3 = 180^\circ$ | 3, và Tiên đề 4 (d): hai góc kề bù |
| 5. $\angle 1 + \angle 2 = \angle 2 + \angle 3$ | 2 và 4: cả hai đều bằng $180^\circ$ |
| 6. $\angle 1 = \angle 3$ | 5: trừ $\angle 2$ ở cả hai vế |

Cũng chứng minh đó, với $\angle 3$ thay cho $\angle 1$, cho thấy $\angle 2 = \angle AOD$, góc thứ tư tại $O$.
:::

Đây là cùng chứng minh đó viết bằng lời: góc 2 kề bù với góc 1 và với góc 3, nên cả $\angle 1$ và $\angle 3$ đều bằng $180^\circ - \angle 2$. Chứng minh bằng lời ngắn hơn, và có cùng các lý do. Từ Chương 6 trở đi, phần lớn các chứng minh của sách được viết bằng lời.

::: example ex:prf-vertical-numbers (Dùng định lý)
Hai đường thẳng cắt nhau, và một trong bốn góc bằng $38^\circ$. Góc đối đỉnh với nó bằng $38^\circ$ theo @thm:prf-vertical-angles. Hai góc còn lại kề bù với nó, nên mỗi góc bằng $180^\circ - 38^\circ = 142^\circ$, theo Tiên đề 4 (d).
:::

## Chứng minh bằng phản chứng

Một số định lý nói rằng một điều gì đó không thể xảy ra. Một cách tốt để chứng minh chúng là giả sử điều đó xảy ra, rồi đi đến một mệnh đề mâu thuẫn với một tiên đề hoặc một định lý. Khi đó giả sử là sai. Đó là chứng minh bằng phản chứng. Bạn đã gặp một chứng minh như vậy ở S12, Chương 8, khi chứng minh rằng $\sqrt{2}$ không phải là một phân số.

::: theorem thm:prf-lines-meet-once (Hai đường thẳng cắt nhau nhiều nhất tại một điểm)
Hai đường thẳng phân biệt có nhiều nhất một điểm chung.
:::

::: proof
Cho $\ell$ và $m$ là hai đường thẳng phân biệt. Giả sử ngược lại rằng chúng có hai điểm chung phân biệt $P$ và $Q$. Khi đó $\ell$ là một đường thẳng chứa $P$ và $Q$, và $m$ cũng vậy. Theo Tiên đề 1 (a), chỉ có một đường thẳng chứa $P$ và $Q$, nên $\ell = m$. Điều này mâu thuẫn với giả thiết $\ell$ và $m$ phân biệt. Vậy giả sử là sai, và $\ell$ và $m$ có nhiều nhất một điểm chung.
:::

Vậy hai đường thẳng phân biệt hoặc cắt nhau tại đúng một điểm, hoặc không cắt nhau. Trong trường hợp thứ hai, chúng song song; Chương 3 nói về chúng.

## Đường vuông góc tại một điểm của đường thẳng

Định lý tiếp theo cần một sự kiện về các phía của một đường thẳng.

::: lemma lem:prf-ray-one-side (Một tia xuất phát từ đường thẳng nằm ở một phía)
Cho $P$ là một điểm của đường thẳng $\ell$, và $X$ là một điểm không nằm trên $\ell$. Khi đó mọi điểm của tia $PX$ khác $P$ đều ở phía của $\ell$ chứa $X$. Tia đối của $PX$, bỏ đi $P$, nằm ở phía kia.
:::

::: proof
Hai đường thẳng $\ell$ và $PX$ phân biệt, vì $X$ nằm trên đường này mà không nằm trên đường kia, nên theo @thm:prf-lines-meet-once chúng chỉ cắt nhau tại $P$. Cho $Y \ne P$ là một điểm của tia $PX$. Nếu $Y = X$ thì không có gì phải chứng minh. Nếu không, đoạn thẳng $XY$ nằm trên đường thẳng $PX$, và nó không chứa $P$, vì $P$ không nằm giữa $X$ và $Y$ ($P$ là gốc của tia). Vậy đoạn thẳng $XY$ không cắt $\ell$, và theo Tiên đề 3 (b), $X$ và $Y$ ở cùng một phía. Với một điểm $Z \ne P$ của tia đối, $P$ nằm giữa $X$ và $Z$. Vậy đoạn thẳng $XZ$ cắt $\ell$ tại $P$, và theo Tiên đề 3 (a), $Z$ ở phía kia.
:::

::: theorem thm:prf-perpendicular-unique (Một đường vuông góc tại một điểm)
Cho $P$ là một điểm của đường thẳng $\ell$. Khi đó có đúng một đường thẳng đi qua $P$ và vuông góc với $\ell$.
:::

::: proof
Chọn một điểm $A \ne P$ trên $\ell$ (Tiên đề 1 (b)), và chọn một phía của $\ell$.

Có một đường thẳng như vậy. Theo Tiên đề 4 (b), có một tia $PQ$ với $Q$ ở phía đã chọn và $\angle APQ = 90^\circ$. Vậy đường thẳng $PQ$ cắt $\ell$ tại $P$ thành một góc vuông, và nó vuông góc với $\ell$.

Chỉ có một đường thẳng như vậy. Giả sử ngược lại rằng $m$ và $n$ là hai đường thẳng phân biệt đi qua $P$, cả hai đều vuông góc với $\ell$, như trong @fig:prf-perpendicular. Theo @lem:prf-ray-one-side, mỗi đường thẳng có một tia gốc $P$ nằm ở phía đã chọn: một tia $PQ$ trên $m$ và một tia $PR$ trên $n$. Mỗi đường thẳng tạo với $\ell$ bốn góc tại $P$, và theo @thm:prf-vertical-angles và Tiên đề 4 (d), nếu một trong bốn góc bằng $90^\circ$ thì cả bốn góc đều bằng $90^\circ$. Vậy $\angle APQ = 90^\circ$ và $\angle APR = 90^\circ$. Đây là hai tia ở phía đã chọn tạo với $PA$ cùng một góc, mà Tiên đề 4 (b) nói rằng chỉ có một tia như vậy. Vậy hai tia $PQ$ và $PR$ trùng nhau, và $m = n$ theo Tiên đề 1 (a). Điều này mâu thuẫn với giả sử $m$ và $n$ phân biệt.
:::

::: figure fig:prf-perpendicular {fig=s16-prf-perpendicular width=0.49}
Nếu cả $m$ và $n$ đều vuông góc với $\ell$ tại $P$ thì hai tia $PQ$ và $PR$ ở cùng một phía của $\ell$ đều tạo với $PA$ góc $90^\circ$. Tiên đề 4 (b) chỉ cho phép một tia như vậy.
:::

Hãy nhìn lại chứng minh: hình vẽ cho thấy hai đường thẳng không thể tồn tại. Hình vẽ trong một chứng minh bằng phản chứng thường trông sai, và nó nên như vậy: nó vẽ giả sử mà chứng minh chỉ ra là sai.

::: pitfall pit:prf-circular (Một chứng minh dùng chính điều phải chứng minh)
Đây là một “chứng minh” của @thm:prf-vertical-angles.

| Khẳng định | Lý do |
| --- | --- |
| 1. $\angle 1 = \angle 3$ | hai góc đối đỉnh |
| 2. $\angle 1 + \angle 2 = \angle 3 + \angle 2$ | cộng $\angle 2$ vào cả hai vế của 1 |
| 3. $\angle 1 + \angle 2 = 180^\circ$ và $\angle 3 + \angle 2 = 180^\circ$ | hai góc kề bù |
| 4. Vậy $\angle 1 = \angle 3$ | 2 và 3 |

Mỗi bước đều suy ra từ các bước trước, và dòng cuối cùng là đúng. Nhưng hàng 1 đã là điều cần chứng minh, và lý do “hai góc đối đỉnh” của nó chính là định lý. Chứng minh đi vòng quanh: nó chỉ đúng nếu định lý đúng. Lỗi này gọi là lập luận vòng quanh. Để tìm ra nó, hãy đọc từng lý do và hỏi: đây là giả thiết, một tiên đề, một định nghĩa hay một định lý đã chứng minh? Nếu một lý do là chính định lý, hoặc một định lý cần đến nó, thì chứng minh không đứng vững.
:::

Một lý do sai khác hay gặp là “theo hình vẽ”. Một hình vẽ chỉ cho thấy hai đường thẳng cắt nhau, hay một điểm nằm trong một góc, cho trường hợp được vẽ. Trong sách này, một sự kiện như vậy cần một tiên đề hoặc một định lý, chẳng hạn @lem:prf-ray-one-side.

::: check chk:prf-first-theorems
1. Trong @fig:prf-vertical, $\angle 2 = 3 \angle 1$. Tìm cả bốn góc tại $O$.
2. Viết chứng minh của @thm:prf-lines-meet-once theo hai cột.
3. Hai đường thẳng cắt nhau tại $O$, và một trong bốn góc tại $O$ là góc vuông. Vì sao ba góc còn lại cũng là góc vuông?
:::
