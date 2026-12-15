---
title: Tách thành chục và đơn vị
source: content/S3-multiplying-and-dividing/08-big-times-small/02-split-tens-and-ones.md
source_hash: "a8cb0322"
translator: agent
reviewed_by: ""
---

Mỗi xe buýt có 32 chỗ ngồi: 3 chục và 2 đơn vị. @fig:bts-split cho thấy 3 xe buýt như 3 hàng khối cơ số mười. Các thanh của 3 hàng là $3 \times 30 = 90$. Các khối đơn vị của 3 hàng là $3 \times 2 = 6$. Vậy $3 \times 32 = 90 + 6 = 96$.

::: figure fig:bts-split {fig=s3-bts-split width=0.75}
$3 \times 32$: 3 hàng, mỗi hàng 3 thanh và 2 khối đơn vị. Các thanh là 90 và các khối đơn vị là 6.
:::

::: proposition prop:bts-split (Nhân từng phần)
Để nhân một số có chục và đơn vị với một số nhỏ, hãy nhân các chục, nhân các đơn vị, rồi cộng hai tích lại. Ví dụ, $3 \times 32 = 3 \times 30 + 3 \times 2 = 90 + 6 = 96$.
:::

::: proof (Vì sao lại như vậy)
Mỗi nhóm 32 là một nhóm 30 và một nhóm 2. Vậy 3 nhóm 32 là 3 nhóm 30 và 3 nhóm 2. Đếm tất cả các thanh, rồi tất cả các khối đơn vị, rồi cộng lại.
:::

::: example ex:bts-legs-of-ants (Chân kiến)
Một con kiến có 6 chân. 14 con kiến có bao nhiêu chân? Đổi chỗ: $6 \times 14 = 6 \times 10 + 6 \times 4 = 60 + 24 = 84$. Vậy 14 con kiến có 84 chân.
:::

::: pitfall pit:bts-only-tens (Nhân cả các đơn vị nữa)
Ben viết $3 \times 32 = 90 + 2 = 92$. Bạn ấy đã nhân các chục nhưng không nhân các đơn vị. Mỗi xe buýt có thêm 2 chỗ, nên 3 xe buýt có thêm $3 \times 2 = 6$ chỗ, không phải 2.
:::

::: check chk:bts-split
1. Tìm $2 \times 34$ bằng cách tách 34 thành chục và đơn vị.
2. Tìm $4 \times 21$ và $3 \times 13$.
3. Một tuần có 7 ngày. 12 tuần có bao nhiêu ngày?
:::
