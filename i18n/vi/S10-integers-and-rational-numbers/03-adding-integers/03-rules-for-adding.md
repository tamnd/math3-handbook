---
title: "Quy tắc cộng"
source: content/S10-integers-and-rational-numbers/03-adding-integers/03-rules-for-adding.md
source_hash: "824a0338"
translator: agent
reviewed_by: ""
---

Thẻ và trục số dùng tốt với những số nhỏ. Nhưng $-348 + 275$ bằng bao nhiêu, hay $-46.8 + (-19.5)$ bằng bao nhiêu? Không ai muốn vẽ 348 tấm thẻ. Ta cần những quy tắc dùng được cho hai số bất kỳ. Các tấm thẻ cho ta biết những quy tắc đó phải như thế nào.

## Hai số cùng dấu

Khi cả hai số đều là số dương, bạn cộng như trước đây: $3 + 5 = 8$. Khi cả hai số đều là số âm, cả hai lần di chuyển đều đi sang trái. @fig:iad-same-signs cho thấy $3 + 5$ và $-3 + (-5)$, mỗi tổng là hai lần di chuyển từ 0. Trong cả hai trường hợp, độ lớn của tổng là $3 + 5 = 8$. Chỉ có hướng là khác nhau.

::: figure fig:iad-same-signs {fig=s10-iad-same-signs width=1}
Hai số cùng dấu. (a) Từ 0, các lần di chuyển $+3$ và $+5$ dừng ở $8$, nên $3 + 5 = 8$. (b) Từ 0, các lần di chuyển $-3$ và $-5$ dừng ở $-8$, nên $-3 + (-5) = -8$.
:::

::: proposition prop:iad-same-signs (Cộng hai số cùng dấu)
Để cộng hai số âm, bạn cộng các [[absolute-value-as-distance|giá trị tuyệt đối]] của chúng và đặt dấu âm cho kết quả. Ví dụ, $-3 + (-5) = -(3 + 5) = -8$.
:::

::: proof
Ta nghĩ đến các tấm thẻ. Số $-3$ là 3 thẻ âm, và $-5$ là 5 thẻ âm. Gộp lại, chúng là $3 + 5 = 8$ thẻ âm. Không có thẻ dương nào, nên không có [[zero-pair|cặp triệt tiêu]] nào để lấy ra. Tám thẻ âm có giá trị $-8$. Cách lập luận này đúng với hai số âm bất kỳ: các thẻ của hai nhóm đều cùng một loại, và số thẻ là tổng của hai độ lớn.
:::

Với phân số và số thập phân, thẻ kém tiện hơn, nhưng các lần di chuyển vẫn dùng được theo cùng một cách. Hai lần di chuyển sang trái, có độ lớn 1.5 và 2.25, đưa bạn đi $1.5 + 2.25 = 3.75$ đơn vị sang trái. Vậy $-1.5 + (-2.25) = -3.75$.

## Hai số khác dấu

Khi hai số khác dấu, các cặp triệt tiêu xuất hiện. @fig:iad-diff-signs cho thấy hai trường hợp. Trong $8 + (-3)$, có 3 cặp triệt tiêu, và còn lại 5 thẻ dương. Trong $6 + (-9)$, có 6 cặp triệt tiêu, và còn lại 3 thẻ âm.

::: figure fig:iad-diff-signs {fig=s10-iad-diff-signs width=1}
Hai số khác dấu. (a) $8 + (-3)$: ba cặp triệt tiêu, và còn lại 5 thẻ dương, nên tổng là 5. (b) $6 + (-9)$: sáu cặp triệt tiêu, và còn lại 3 thẻ âm, nên tổng là $-3$.
:::

::: proposition prop:iad-different-signs (Cộng hai số khác dấu)
Để cộng một số dương và một số âm, bạn lấy giá trị tuyệt đối lớn hơn trừ đi giá trị tuyệt đối nhỏ hơn. Tổng mang dấu của số có giá trị tuyệt đối lớn hơn. Nếu hai giá trị tuyệt đối bằng nhau, tổng bằng 0.
:::

::: proof
Biểu diễn hai số bằng thẻ, một nhóm thẻ dương và một nhóm thẻ âm. Mỗi thẻ của nhóm nhỏ hơn tạo một cặp triệt tiêu với một thẻ của nhóm lớn hơn. Vậy số cặp triệt tiêu bằng độ lớn nhỏ hơn. Các thẻ còn lại đều đến từ nhóm lớn hơn, nên chúng cùng loại với nhóm đó. Số thẻ còn lại bằng độ lớn lớn hơn trừ đi độ lớn nhỏ hơn. Nếu hai độ lớn bằng nhau, mọi thẻ đều nằm trong một cặp triệt tiêu, và tổng bằng 0.
:::

::: example ex:iad-rules (Dùng các quy tắc)
1. $-7 + 4$: khác dấu. $7 - 4 = 3$, và $-7$ có giá trị tuyệt đối lớn hơn, nên tổng là $-3$.
2. $8 + (-3)$: khác dấu. $8 - 3 = 5$, và $8$ có giá trị tuyệt đối lớn hơn, nên tổng là $5$.
3. $-348 + 275$: khác dấu. $348 - 275 = 73$, và $-348$ có giá trị tuyệt đối lớn hơn, nên tổng là $-73$.
4. $-46.8 + (-19.5)$: cùng dấu. $46.8 + 19.5 = 66.3$, nên tổng là $-66.3$.
5. $\tfrac{2}{3} + (-\tfrac{1}{4})$: khác dấu. $\tfrac{2}{3} - \tfrac{1}{4} = \tfrac{8}{12} - \tfrac{3}{12} = \tfrac{5}{12}$, và $\tfrac{2}{3}$ có giá trị tuyệt đối lớn hơn, nên tổng là $\tfrac{5}{12}$.
:::

::: example ex:iad-rules-non (Một phản ví dụ)
Leo viết $-7 + 4 = -11$. Bạn ấy đã cộng các giá trị tuyệt đối, như với hai số cùng dấu. Nhưng $-7$ và $4$ khác dấu, nên bốn cặp triệt tiêu bị loại bỏ. Một phép thử nhanh cho thấy lỗi sai: theo @prop:iad-direction, cộng một số dương phải cho một số lớn hơn, mà $-11$ lại nhỏ hơn $-7$.
:::

## Một cách làm cho hai số bất kỳ

Hai quy tắc gộp lại cho ta một cách làm.

::: example ex:iad-method (Cộng hai số bất kỳ)
Tìm $-15 + 23$.

Bước 1. Nhìn các dấu. Một số là số âm và một số là số dương, nên dùng quy tắc cho hai số khác dấu.

Bước 2. Tìm các giá trị tuyệt đối. $\lvert -15 \rvert = 15$ và $\lvert 23 \rvert = 23$.

Bước 3. Lấy giá trị tuyệt đối lớn hơn trừ đi giá trị tuyệt đối nhỏ hơn. $23 - 15 = 8$.

Bước 4. Đặt cho kết quả dấu của số có giá trị tuyệt đối lớn hơn. Đó là $23$, một số dương. Vậy $-15 + 23 = 8$.

Bước 5. Kiểm tra bằng một lần di chuyển. Từ $-15$, một lần di chuyển 23 đơn vị sang phải đi qua 0 sau 15 đơn vị, và đi tiếp 8 đơn vị nữa. Nó dừng ở 8.
:::

::: pitfall pit:iad-sign-larger (Dấu của giá trị tuyệt đối lớn hơn)
Trong tổng của hai số khác dấu, dấu của kết quả là dấu của số có giá trị tuyệt đối lớn hơn. Đó không phải là dấu của số đứng đầu, và cũng không phải là dấu của số lớn hơn. Trong $-15 + 23$, số đứng đầu là số âm, nhưng tổng là số dương.
:::

::: check chk:iad-rules-for-adding
1. Tìm $-9 + (-6)$, $-9 + 6$, $9 + (-6)$ và $-6 + 9$.
2. Tìm $-125 + 80$ và $-3.6 + (-4.5)$.
3. Tìm $-\tfrac{3}{4} + \tfrac{1}{2}$.
4. Mai nói: “Tổng của hai số âm luôn là số âm, và tổng của hai số dương luôn là số dương.” Bạn ấy có đúng không? Bạn có thể nói gì về tổng của một số dương và một số âm?
:::
