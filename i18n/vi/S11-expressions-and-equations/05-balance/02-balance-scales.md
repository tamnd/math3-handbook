---
title: Cân đĩa
source: content/S11-expressions-and-equations/05-balance/02-balance-scales.md
source_hash: "65379d0d"
translator: agent
reviewed_by: ""
---

Cân đĩa so sánh hai khối lượng. Đặt một hộp có khối lượng $x$ chưa biết lên một đĩa cân, và đặt các quả cân 1 ki-lô-gam bên cạnh nó. Trên đĩa cân bên trái của @fig:bal-level có hai hộp và 3 quả cân, nên vế trái nặng $2x + 3$. Đĩa cân bên phải có 9 quả cân. Nếu mỗi hộp nặng 3 ki-lô-gam, vế trái nặng $2 \cdot 3 + 3 = 9$, và cân thăng bằng.

::: figure fig:bal-level {fig=s11-bal-level width=0.5}
Cân của $2x + 3 = 9$ khi mỗi hộp nặng 3. Cả hai đĩa cân đều nặng 9, nên đòn cân nằm ngang.
:::

Một chiếc cân thăng bằng là một phương trình đúng. Mỗi đĩa cân là một vế của phương trình, và cân thăng bằng khi hai vế có cùng giá trị. Vì vậy phương trình $2x + 3 = 9$ đặt ra một câu hỏi: với khối lượng $x$ nào của hộp thì cân thăng bằng?

## Số sai làm cân nghiêng

Nếu một hộp nặng 2 ki-lô-gam, vế trái nặng $7$ và vế phải nặng $9$. Đĩa cân bên phải nặng hơn nên hạ xuống. Nếu một hộp nặng 4 ki-lô-gam, vế trái nặng $11$, và đĩa cân bên trái hạ xuống. @fig:bal-tilt vẽ cả hai chiếc cân.

::: figure fig:bal-tilt {fig=s11-bal-tilt width=0.85}
Cân của $2x + 3 = 9$ với một khối lượng sai. Ở (a), mỗi hộp nặng 2, và đĩa cân bên phải nặng hơn. Ở (b), mỗi hộp nặng 4, và đĩa cân bên trái nặng hơn.
:::

Một chiếc cân nghiêng là một phương trình sai với số đó. Một số quá nhỏ và một số quá lớn đều làm cân nghiêng, nhưng theo hai hướng ngược nhau. Điều này cho bạn biết nên tìm nghiệm theo hướng nào.

## Bớt cùng một thứ ở cả hai đĩa cân

Bạn có thể giải $2x + 3 = 9$ trên cân mà không cần đoán. Cân đang thăng bằng. Nếu bạn bớt 3 quả cân ở đĩa bên trái và 3 quả cân ở đĩa bên phải, cả hai đĩa mất cùng một khối lượng. Vì vậy cân vẫn thăng bằng, như trong @fig:bal-take-away.

::: figure fig:bal-take-away {fig=s11-bal-take-away width=0.85}
Ở (a), các quả cân bị gạch chéo được bớt đi ở cả hai đĩa: 3 quả ở bên trái và 3 quả ở bên phải. Chiếc cân (b) còn lại vẫn thăng bằng, và nó cho thấy $2x = 6$.
:::

Bây giờ hai hộp cân bằng với 6 quả cân. Chia đôi mỗi đĩa cân: một hộp ở bên trái, và một nửa của 6 quả cân, tức là 3 quả cân, ở bên phải. Một nửa của chiếc cân thăng bằng thì cũng thăng bằng. @fig:bal-halve vẽ chiếc cân cuối cùng, cho ta đọc được $x = 3$.

::: figure fig:bal-halve {fig=s11-bal-halve width=0.85}
Ở (a), hai hộp cân bằng với 6 quả cân. Ở (b), mỗi đĩa cân được chia đôi: một hộp cân bằng với 3 quả cân, nên mỗi hộp nặng 3.
:::

Chiếc cân cho ta hai phép biến đổi giữ cho nó thăng bằng.

- Bớt cùng một khối lượng ở cả hai đĩa cân, hoặc đặt thêm cùng một khối lượng lên cả hai đĩa cân.
- Chia đôi cả hai đĩa cân, hoặc chia cả hai đĩa cân thành cùng một số phần bằng nhau.

Mỗi phép biến đổi đưa phương trình về một phương trình ngắn hơn. Khi ẩn nằm trên một đĩa cân và đĩa kia chỉ có quả cân, bạn đọc được đáp số.

::: example ex:bal-opening (Các túi bột mì)
Giải câu đố của cô bán hàng: $3x + 4 = x + 10$. @fig:bal-steps vẽ từng bước trên một chiếc cân.

Bước 1. Bớt một túi ở mỗi đĩa cân. Khi đó $2x + 4 = 10$.

Bước 2. Bớt 4 quả cân ở mỗi đĩa cân. Khi đó $2x = 6$.

Bước 3. Chia đôi cả hai đĩa cân. Khi đó $x = 3$.

Bước 4. Thử lại trong phương trình ban đầu: $3 \cdot 3 + 4 = 13$ và $3 + 10 = 13$.

Một túi nặng 3 ki-lô-gam.
:::

::: figure fig:bal-steps {fig=s11-bal-steps width=0.95}
Câu đố của cô bán hàng dưới dạng bốn chiếc cân thăng bằng. Các vật bị gạch chéo trên mỗi chiếc cân được bớt đi ở cả hai đĩa để được chiếc cân tiếp theo. Từ (c) sang (d), cả hai đĩa cân được chia đôi.
:::

Ở Bước 1, ta đã bớt một túi ở cả hai đĩa cân. Một túi có khối lượng chưa biết, nhưng khối lượng đó như nhau ở cả hai đĩa. Vì vậy ta có thể bớt đi một ẩn, miễn là ta bớt nó ở cả hai vế.

## Chỗ cân đĩa không làm được

Một chiếc cân chỉ chứa được những khối lượng dương. Xét $x + 5 = 2$. Nếu bạn bớt 5 quả cân ở cả hai đĩa, đĩa bên phải phải mất 5 quả cân, nhưng nó chỉ có 2 quả. Nghiệm là $x = -3$, vì $-3 + 5 = 2$. Không hộp nào nặng $-3$ ki-lô-gam được, nên chiếc cân không thể biểu diễn nghiệm này. Các phép biến đổi vẫn dùng được với phương trình: ta bớt 5 ở cả hai vế và được $x = 2 - 5 = -3$. Chiếc cân là một gợi ý cho các phép biến đổi. Chứng minh rằng các phép biến đổi là đúng thì dùng các số, và nó nằm ở @sec:equivalent-equations.

::: pitfall pit:bal-one-pan (Biến đổi cả hai vế)
Một người học giải $2x + 3 = 9$ và viết $2x = 9$ ở dòng tiếp theo. Người học đã bớt 3 quả cân ở đĩa bên trái mà không bớt gì ở đĩa bên phải, nên cân bị nghiêng. Phương trình mới có một nghiệm khác, $4.5$, và số này không thỏa mãn $2x + 3 = 9$. Mỗi phép biến đổi phải tác động lên cả hai vế. Hãy thử lại đáp số trong phương trình ban đầu: $2 \cdot 4.5 + 3 = 12 \ne 9$.
:::

::: check chk:bal-scales
1. Một chiếc cân có 4 hộp và 2 quả cân ở đĩa bên trái, 2 hộp và 8 quả cân ở đĩa bên phải. Hãy viết phương trình.
2. Giải phương trình ở câu 1 bằng các phép biến đổi trên cả hai đĩa cân. Thử lại đáp số.
3. Với phương trình ở câu 1, đĩa cân nào hạ xuống nếu mỗi hộp nặng 1?
:::
