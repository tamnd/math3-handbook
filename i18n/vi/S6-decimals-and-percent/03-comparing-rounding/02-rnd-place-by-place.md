---
title: "So sánh theo từng hàng"
source: content/S6-decimals-and-percent/03-comparing-rounding/02-rnd-place-by-place.md
source_hash: "065983bc"
translator: agent
reviewed_by: ""
---

Quả bí ngô nào nặng hơn, quả 2.3 kg của Lan hay quả 2.25 kg của Ben? Cả hai số đều có 2 đơn vị. Vậy ta so sánh các phần sau dấu chấm: 0.3 và 0.25.

## So sánh bằng hình vẽ

Hãy nhìn @fig:rnd-squares-compare. Ở (a), 0.3 là 3 cột đầy của hình vuông một trăm ô. Ở (b), 0.25 là 2 cột đầy và 5 ô của cột thứ ba. 3 cột đầy nhiều hơn 2 cột đầy và một phần của một cột. Vậy $0.3 > 0.25$, và $2.3 > 2.25$. Quả bí ngô của Lan nặng hơn quả bí ngô của Ben.

::: figure fig:rnd-squares-compare {fig=s6-rnd-squares-compare width=0.75}
Hai hình vuông một trăm ô. (a) 0.3: 3 cột đầy được tô màu. (b) 0.25: 2 cột đầy và 5 ô được tô màu. Phần được tô màu của (a) lớn hơn.
:::

Ta cũng có thể đếm ô. 0.3 là 30 ô, vì $0.3 = 0.30$. Còn 0.25 là 25 ô. 30 ô nhiều hơn 25 ô.

## Xếp thẳng các hàng

Vẽ hình thì mất thời gian, nên ta dùng bảng giá trị theo vị trí. Hãy nhìn @fig:rnd-chart-compare. Khối lượng của ba quả bí ngô nằm trong bảng, với các dấu chấm thẳng hàng, cái này dưới cái kia. Số 2.3 không có phần trăm, nên ta viết một chữ số 0 màu xám vào hàng phần trăm của nó. Bây giờ mỗi số có hai chữ số thập phân.

::: figure fig:rnd-chart-compare {fig=s6-rnd-chart-compare width=0.8}
Một bảng giá trị theo vị trí với các khối lượng 2.30 (Lan), 2.25 (Ben) và 2.08 (Kim). Chữ số 0 màu xám lấp vào hàng phần trăm còn trống của 2.3. Khung đánh dấu hàng phần mười: hàng đầu tiên tính từ bên trái mà ở đó các chữ số không giống nhau.
:::

Hãy đọc bảng từ bên trái. Các chữ số hàng đơn vị giống nhau: 2, 2 và 2. Ở hàng phần mười, các chữ số là 3, 2 và 0. Chúng không giống nhau, nên hàng phần mười quyết định: $2.30 > 2.25 > 2.08$. Ta không cần nhìn hàng phần trăm. Quả bí ngô của Lan nặng nhất, và quả bí ngô của Kim nhẹ nhất.

::: proposition prop:rnd-first-difference (So sánh theo từng hàng)
Để so sánh hai số thập phân, hãy viết chúng với cùng số chữ số thập phân. Rồi so sánh các chữ số theo từng hàng, từ bên trái. Ở hàng đầu tiên mà các chữ số không giống nhau, số nào có chữ số lớn hơn thì số đó lớn hơn.
:::

::: proof (Vì sao lại như vậy)
Hãy lấy 2.30 và 2.25. Cả hai đều có 2 chữ số thập phân, nên cả hai đều đếm theo phần trăm: 2.30 là 230 phần trăm, và 2.25 là 225 phần trăm. Bây giờ ta so sánh hai số tự nhiên, 230 và 225, với cùng một đơn vị. Ở S2, Chương 2, bạn đã so sánh các số tự nhiên theo từng hàng từ bên trái: hàng đầu tiên mà các chữ số không giống nhau sẽ quyết định. Ở đây hàng đó là hàng chục của 230 và 225, tức là hàng phần mười của 2.30 và 2.25. Vậy $230 > 225$, và $2.30 > 2.25$.
:::

::: example ex:rnd-whole-first (Phần nguyên đi trước)
Hãy so sánh 12.5 và 9.87. Hãy xếp thẳng các dấu chấm: 12.50 và 09.87. Hàng đầu tiên là hàng chục: 1 và 0. Vậy $12.5 > 9.87$. Số 9.87 có nhiều chữ số sau dấu chấm hơn, nhưng nó có ít đơn vị hơn.
:::

::: example ex:rnd-three-places (So sánh theo phần nghìn)
Hãy so sánh 0.407 và 0.47. Hãy viết $0.47 = 0.470$, để cả hai số đều có ba chữ số thập phân. Hàng đơn vị là 0 và 0, và hàng phần mười là 4 và 4. Hàng phần trăm là 0 và 7, và $0 < 7$. Vậy $0.407 < 0.47$.
:::

::: pitfall pit:rnd-longer-larger (Nhiều chữ số hơn không có nghĩa là lớn hơn)
Ben đã nói rằng $2.25 > 2.3$, vì $25 > 3$. Bạn ấy đã đọc các chữ số sau dấu chấm như một số tự nhiên. Nhưng 25 là 25 phần trăm, còn 3 là 3 phần mười. Để so sánh chúng, hãy viết $2.3 = 2.30$. Khi đó 30 phần trăm nhiều hơn 25 phần trăm.
:::

::: pitfall pit:rnd-shorter-larger (Ít chữ số hơn không có nghĩa là lớn hơn)
Kim nói rằng $0.4 > 0.45$, “vì 0.4 có phần mười, mà phần mười lớn hơn phần trăm”. Nhưng 0.45 cũng có 4 phần mười, và thêm 5 phần trăm nữa. Hãy viết $0.4 = 0.40$. Khi đó 40 phần trăm ít hơn 45 phần trăm, nên $0.4 < 0.45$.
:::

::: check chk:rnd-compare
1. Hãy viết $<$, $>$ hoặc $=$ vào ô trống. (a) $0.7 \;\square\; 0.68$ (b) $3.05 \;\square\; 3.5$ (c) $1.20 \;\square\; 1.2$ (d) $0.099 \;\square\; 0.1$
2. Kim nói rằng $5.9 < 5.10$, vì $9 < 10$. Bạn ấy có đúng không? Hãy giải thích.
3. Túi nào nặng hơn, túi 1.5 kg hay túi 1.45 kg?
:::
