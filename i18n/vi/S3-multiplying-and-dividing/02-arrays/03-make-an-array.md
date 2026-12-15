---
title: Xếp một mảng
source: content/S3-multiplying-and-dividing/02-arrays/03-make-an-array.md
source_hash: "af79780e"
translator: agent
reviewed_by: ""
---

Kim có 12 vật để đếm. Bạn ấy có thể xếp chúng thành một mảng không? @fig:arr-build cho thấy ba cách: 2 hàng, mỗi hàng 6, 3 hàng, mỗi hàng 4, và 1 hàng 12. Mỗi cách dùng hết cả 12 vật để đếm.

::: figure fig:arr-build {fig=s3-arr-build width=1}
Các mảng gồm 12 vật để đếm: (a) 2 hàng, mỗi hàng 6; (b) 3 hàng, mỗi hàng 4; (c) 1 hàng 12.
:::

Để xếp một mảng, hãy xếp các vật để đếm thành các hàng có cùng số lượng. Nếu hàng cuối cùng đầy, bạn có một mảng. Nếu hàng cuối cùng chưa đầy, hãy thử một số lượng khác cho mỗi hàng.

::: proposition prop:arr-make (Khi các hàng vừa đủ)
Bạn có thể xếp 12 vật để đếm thành các hàng 4, vì 3 hàng, mỗi hàng 4, là 12. Bạn không thể xếp chúng thành các hàng 5: hai hàng 5 dùng 10 vật để đếm, và 2 vật còn lại không đủ một hàng.
:::

::: proof (Vì sao lại như vậy)
Trong một mảng, mọi hàng đều đầy. Hãy xếp đầy từng hàng một. Nếu các vật để đếm vừa hết ở cuối một hàng, mọi hàng đều đầy, và bạn có một mảng. Nếu chúng hết ở giữa một hàng, hàng đó chưa đầy.
:::

::: example ex:arr-seven (Bảy vật để đếm)
Lan thử xếp một mảng gồm 7 vật để đếm. Các hàng 2: 2, 4, 6, và còn lại 1. Các hàng 3: 3, 6, và còn lại 1. Các hàng 4, 5 hoặc 6: một hàng đầy, và phần còn lại không đủ một hàng. Chỉ có 1 hàng 7 là được. Một số số, như 7, chỉ xếp được một hàng dài.
:::

::: pitfall pit:arr-last-row (Hàng cuối cùng bị thiếu)
Ben xếp 10 vật để đếm thành các hàng 3: 3, 3, 3 và 1. Bạn ấy nói: “4 hàng, mỗi hàng 3.” Nhưng hàng cuối cùng chỉ có 1 vật để đếm, nên đó không phải là một mảng. Bốn hàng đầy, mỗi hàng 3, sẽ cần 12 vật để đếm.
:::

## Trò chơi: Xây mảng

Một trò chơi cho hai người. Bạn cần một con xúc xắc, giấy kẻ ô vuông và hai cây bút chì. Mỗi người gieo xúc xắc hai lần. Lần gieo thứ nhất là số hàng, và lần gieo thứ hai là số ô trong mỗi hàng. Vẽ mảng của bạn lên giấy và viết phép nhân của nó. Người có nhiều ô vuông hơn thắng ván đó. @fig:arr-game cho thấy một ván: Lan gieo được 3 và 4, còn Ben gieo được 2 và 5.

::: figure fig:arr-game {fig=s3-arr-game width=1}
Một ván Xây mảng: (a) hai lần gieo 3 và 4 của Lan cho $3 \times 4 = 12$ ô vuông; (b) hai lần gieo 2 và 5 của Ben cho $2 \times 5 = 10$ ô vuông. Lan thắng ván này.
:::

::: check chk:arr-make
1. Bạn có thể xếp một mảng 10 vật để đếm với 2 hàng không? Với 3 hàng thì sao?
2. Tìm hai mảng gồm 8 vật để đếm.
3. Lan có 6 vật để đếm. Hãy viết tất cả các mảng mà bạn ấy có thể xếp.
:::
