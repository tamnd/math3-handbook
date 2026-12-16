---
title: "Những khối hình ghép từ các hình hộp"
source: content/S7-shapes-area-and-volume/10-volume-of-boxes/05-cubv-solids-from-boxes.md
source_hash: "69d6df35"
translator: agent
reviewed_by: ""
---


Nhiều khối hình không phải là một hình hộp. Một bậc thềm, một ngôi nhà hay một chữ L có thể được xây từ hai hình hộp trở lên. Trong mục này, bạn tìm thể tích của chúng, và bạn thấy điều gì xảy ra với một thể tích khi một hình hộp lớn lên.

## Ghép các hình hộp

Ở Chương 6, bạn đã tìm diện tích của một [[composite-shape|hình ghép]] bằng cách cắt nó thành các hình chữ nhật. Bạn có thể làm điều tương tự với một khối hình: cắt nó thành các hình hộp, tìm thể tích của từng hình hộp, rồi cộng lại.

::: example ex:cubv-two-cuts (Một khối hình, hai cách cắt)
Khối hình ở @fig:cubv-composite dài 5 cm và rộng 3 cm. Phần bên trái của nó cao 4 cm, và phần bên phải cao 2 cm.

Cách cắt (a) cắt ngang, ở độ cao 2 cm. Hình hộp dưới là $5 \times 3 \times 2 = 30\ \text{cm}^3$. Hình hộp trên là $2 \times 3 \times 2 = 12\ \text{cm}^3$. Tổng là $30 + 12 = 42\ \text{cm}^3$.

Cách cắt (b) cắt dọc từ trên xuống. Hình hộp bên trái là $2 \times 3 \times 4 = 24\ \text{cm}^3$. Hình hộp bên phải là $3 \times 3 \times 2 = 18\ \text{cm}^3$. Tổng là $24 + 18 = 42\ \text{cm}^3$.

Cả hai cách cắt cho cùng một thể tích, vì các khối lập phương vẫn là những khối ấy. Hai hình hộp không được chồng lên nhau, nếu không thì có những khối lập phương bị đếm hai lần.
:::

::: figure fig:cubv-composite {fig=s7-cubv-composite width=0.8}
Một khối hình được cắt thành hai hình hộp theo hai cách. (a) Một nhát cắt ngang. (b) Một nhát cắt dọc từ trên xuống. Hình hộp màu xám là một trong hai phần.
:::

## Bỏ đi một mảnh

Đôi khi tìm thể tích của một hình hộp nguyên rồi trừ đi mảnh bị thiếu thì dễ hơn.

::: example ex:cubv-take-away (Một hình hộp bị cắt đi một bậc)
Khối hình ở @fig:cubv-take-away là một hình hộp dài 6 cm, rộng 4 cm và cao 3 cm, bị cắt đi một mảnh ở phía trên bên phải. Mảnh đó dài 2 cm, rộng 4 cm và cao 1 cm. Hình hộp nguyên là $6 \times 4 \times 3 = 72\ \text{cm}^3$. Mảnh đó là $2 \times 4 \times 1 = 8\ \text{cm}^3$. Vậy khối hình là $72 - 8 = 64\ \text{cm}^3$.
:::

::: figure fig:cubv-take-away {fig=s7-cubv-take-away width=0.75}
(a) Một khối hình làm từ một hình hộp bị cắt đi một mảnh. (b) Hình hộp nguyên, với mảnh bị thiếu màu xám.
:::

## Cùng thể tích, khác hình hộp

Kim có 24 khối lập phương cạnh 1 cm. Bạn ấy xây các hình hộp, và mỗi lần đều dùng hết cả 24 khối. Mỗi hình hộp có thể tích $24\ \text{cm}^3$, nhưng trông các hình hộp khác nhau. Bạn ấy có thể xây sáu hình hộp: $1 \times 1 \times 24$, $1 \times 2 \times 12$, $1 \times 3 \times 8$, $1 \times 4 \times 6$, $2 \times 2 \times 6$ và $2 \times 3 \times 4$.

Hình hộp $1 \times 1 \times 24$ là một thanh dài và mảnh. Hình hộp $2 \times 3 \times 4$ là gần với khối lập phương nhất. Ở Chương 11, bạn sẽ thấy rằng các hình hộp này cần lượng bìa khác nhau để bọc chúng, dù chúng chứa cùng một thể tích.

## Gấp đôi mọi cạnh

Điều gì xảy ra với thể tích nếu một hình hộp lớn lên? Hãy nhìn @fig:cubv-double. Một khối lập phương cạnh 1 cm có thể tích $1\ \text{cm}^3$. Gấp đôi mỗi cạnh lên 2 cm, và khối lập phương chứa $2 \times 2 \times 2 = 8$ khối nhỏ. Với cạnh 3 cm, nó chứa 27 khối.

::: figure fig:cubv-double {fig=s7-cubv-double width=0.7}
Các khối lập phương cạnh 1 cm, 2 cm và 3 cm. Chúng chứa 1, 8 và 27 khối lập phương cạnh 1 cm.
:::

::: proposition prop:cubv-double (Gấp đôi mọi cạnh)
Nếu bạn gấp đôi chiều dài, chiều rộng và chiều cao của một hình hộp thì thể tích của nó lớn gấp 8 lần.
:::

::: proof (Vì sao lại như vậy)
Hình hộp mới có các độ dài $2l$, $2w$ và $2h$. Thể tích của nó là $2l \times 2w \times 2h = (2 \times 2 \times 2) \times (l \times w \times h) = 8 \times l \times w \times h$. Mỗi lần gấp đôi cho một thừa số 2, và có ba độ dài.
:::

Hình hộp ở @fig:cubv-base-height là $5 \times 4 \times 3 = 60\ \text{cm}^3$. Một hình hộp có các cạnh gấp đôi là $10 \times 8 \times 6 = 480\ \text{cm}^3$, và $480 = 8 \times 60$. Nếu bạn chỉ gấp đôi chiều cao, thể tích là $5 \times 4 \times 6 = 120\ \text{cm}^3$, tức lớn gấp 2 lần.

::: pitfall pit:cubv-double-twice (Gấp đôi các cạnh, không phải gấp đôi thể tích)
Lan nghĩ rằng một hình hộp có các cạnh gấp đôi thì chứa được gấp đôi. Nó chứa được gấp 8 lần. Một khối lập phương cạnh 2 cm không phải là 2 khối lập phương cạnh 1 cm. Nó là 8 khối lập phương cạnh 1 cm.
:::

::: check chk:cubv-solids
1. Một khối hình gồm một hình hộp 6 cm nhân 2 cm nhân 2 cm và một hình hộp 2 cm nhân 2 cm nhân 3 cm đặt trên nó. Tìm thể tích của khối hình.
2. Một hình hộp 5 cm nhân 5 cm nhân 4 cm bị khoét một lỗ xuyên qua, 1 cm nhân 1 cm nhân 4 cm. Tìm thể tích phần còn lại.
3. Kể ra hai hình hộp khác nhau mà bạn có thể xây bằng 12 khối lập phương cạnh 1 cm.
4. Một khối lập phương có cạnh 3 cm. Một khối lập phương khác có cạnh 6 cm. Thể tích của nó lớn gấp bao nhiêu lần?
:::
