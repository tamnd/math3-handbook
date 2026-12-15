---
title: Khái niệm không định nghĩa, định nghĩa và tiên đề đầu tiên
source: content/S16-euclidean-geometry/01-what-is-a-proof/02-prf-terms.md
source_hash: "a354fe61"
translator: agent
reviewed_by: ""
---

Một định nghĩa giải thích một từ mới bằng những từ đã có. Trung điểm của một đoạn thẳng là một điểm của đoạn thẳng cách đều hai đầu mút của nó: định nghĩa này dùng các từ điểm, đoạn thẳng và khoảng cách. Nếu ta định nghĩa cả những từ này, ta lại cần những từ có trước nữa, và cứ thế. Từ điển cũng gặp vấn đề này: nó định nghĩa mỗi từ bằng những từ khác, và cuối cùng thì đi vòng quanh.

Hình học chặn chuỗi đó ngay từ đầu. Một vài từ hoàn toàn không được định nghĩa. Ta gọi mỗi từ như vậy là một **khái niệm không định nghĩa**. Các khái niệm không định nghĩa của sách này là *điểm*, *đường thẳng*, *khoảng cách* và *số đo góc*. Ta không nói điểm hay đường thẳng là gì. Thay vào đó, các tiên đề nói điểm và đường thẳng hoạt động ra sao, và mọi sự kiện ta dùng về chúng đều phải đến từ một tiên đề hoặc một định lý. Vẽ một điểm thành một chấm và một đường thẳng thành một nét mảnh là để giúp mắt nhìn, không phải là một định nghĩa.

## Định nghĩa tốt

Mọi từ khác đều được định nghĩa, và một định nghĩa tốt có ba tính chất.

1. Nó chỉ dùng các khái niệm không định nghĩa và những từ đã được định nghĩa trước nó.
2. Nó chính xác: với mỗi đối tượng, ta quyết định được từ đó có áp dụng cho đối tượng ấy hay không.
3. Nó không quá rộng và không quá hẹp: nó bao gồm những đối tượng ta muốn nói đến, và chỉ những đối tượng đó.

::: example ex:prf-bad-definitions (Kiểm tra các định nghĩa)
“Hình vuông là tứ giác có bốn cạnh bằng nhau.” Định nghĩa này quá rộng. Một hình thoi có một góc $60^\circ$ có bốn cạnh bằng nhau nhưng không phải là hình vuông. Một định nghĩa tốt hơn: hình vuông là tứ giác có bốn cạnh bằng nhau và bốn góc vuông.

“Đường tròn là một hình tròn trịa.” Định nghĩa này không chính xác: từ “tròn trịa” không được định nghĩa, và một hình elip cũng tròn trịa. Một định nghĩa tốt: đường tròn tâm $O$ bán kính $r > 0$ là tập hợp mọi điểm $P$ có $OP = r$.

“Góc vuông là góc $90^\circ$.” Đây là một định nghĩa tốt, khi số đo góc đã có trong các tiên đề (Tiên đề 4 trong @sec:prf-angles).
:::

Một định nghĩa dùng được theo cả hai chiều. Định nghĩa đường tròn nói hai điều: mỗi điểm của đường tròn có $OP = r$, và mỗi điểm có $OP = r$ đều nằm trên đường tròn. Trong một chứng minh, bạn có thể dùng định nghĩa theo chiều nào cũng được. @sec:prf-converse sẽ quay lại điều này.

## Tiên đề đầu tiên

Tiên đề đầu tiên của ta nói về điểm và đường thẳng. Nó nói điều mà tiên đề thứ nhất của Euclid nói: qua hai điểm ta vẽ được một đường thẳng.

::: definition def:prf-axiom-incidence (Tiên đề 1: điểm và đường thẳng)
(a) Với hai điểm phân biệt bất kỳ, có đúng một đường thẳng chứa cả hai điểm đó.

(b) Mỗi đường thẳng chứa ít nhất hai điểm.

(c) Có ba điểm không cùng nằm trên một đường thẳng.
:::

Ta viết $AB$ cho đường thẳng đi qua hai điểm $A$ và $B$ khi rõ ràng là ta nói về đường thẳng, và khi đó văn bản ghi “đường thẳng $AB$”. Phần (a) nói rằng đường thẳng $AB$ tồn tại và chỉ có một.

::: definition def:prf-collinear (Các điểm thẳng hàng)
Các điểm được gọi là **thẳng hàng** nếu có một đường thẳng chứa tất cả chúng.
:::

Hai điểm phân biệt luôn thẳng hàng, theo phần (a) của Tiên đề 1. Ba điểm thì không nhất thiết: phần (c) nói rằng có ba điểm không thẳng hàng.

::: example ex:prf-four-points (Các đường thẳng qua bốn điểm)
Cho bốn điểm $A$, $B$, $C$ và $D$, không có ba điểm nào thẳng hàng. Có bao nhiêu đường thẳng chứa hai trong các điểm này? Theo Tiên đề 1, mỗi cặp điểm cho đúng một đường thẳng. Có 6 cặp: $AB$, $AC$, $AD$, $BC$, $BD$ và $CD$. Hai cặp có thể cho cùng một đường thẳng không? Nếu hai đường thẳng $AB$ và $AC$ trùng nhau thì $A$, $B$ và $C$ nằm trên một đường thẳng, điều này không được phép. Tương tự, không có hai đường nào trong 6 đường thẳng trùng nhau, nên có đúng 6 đường thẳng.
:::

Tiên đề 1 còn yếu. Một thế giới kỳ lạ cũng thỏa mãn nó: 3 điểm $A$, $B$, $C$ và 3 đường thẳng, mỗi đường thẳng là một trong các cặp $\{A, B\}$, $\{B, C\}$, $\{C, A\}$. Hai điểm bất kỳ nằm trên đúng một đường thẳng, mỗi đường thẳng có hai điểm, và ba điểm không nằm trên một đường thẳng. Vậy từ Tiên đề 1, ta thậm chí không chứng minh được rằng một đường thẳng có điểm thứ ba. Các tiên đề tiếp theo loại bỏ những thế giới như vậy: cái thước của Tiên đề 2 đặt vô số điểm lên mỗi đường thẳng.

::: check chk:prf-terms
1. Nêu bốn khái niệm không định nghĩa của sách này.
2. “Hình chữ nhật là tứ giác có hai góc vuông.” Định nghĩa này quá rộng hay quá hẹp? Hãy vẽ một hình minh họa.
3. Cho năm điểm, không có ba điểm nào thẳng hàng. Có bao nhiêu đường thẳng chứa hai trong các điểm đó?
:::
