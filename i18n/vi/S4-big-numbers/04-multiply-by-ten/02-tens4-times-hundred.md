---
title: Nhân với 100 và nhân với 1000
source: content/S4-big-numbers/04-multiply-by-ten/02-tens4-times-hundred.md
source_hash: "5cffdebb"
translator: agent
reviewed_by: ""
---

Kim đã hỏi về các gói 100 chiếc bút chì. Để tính $36 \times 100$, bạn có thể nhân với 10 hai lần. Trong mục này bạn thấy phép nhân với 100 và nhân với 1000 làm gì với các chữ số.

## Nhân với 10, rồi nhân với 10 lần nữa

Một trăm là $10 \times 10$. Vậy để nhân với 100, bạn có thể nhân với 10, rồi nhân với 10 lần nữa. Hãy nhìn @fig:tens4-machine (a). Số 36 đi vào một máy nhân 10 và đi ra thành 360. Rồi 360 đi vào một máy nhân 10 thứ hai và đi ra thành 3600.

::: figure fig:tens4-machine {fig=s4-tens4-machine width=0.75}
(a) 36 đi qua hai máy nhân 10: 360, rồi 3600. (b) Một máy nhân 100 đưa 36 thẳng đến 3600.
:::

Hai máy nối tiếp nhau làm cùng một việc như một máy nhân 100, như trong @fig:tens4-machine (b). Vậy $36 \times 100 = 3600$, và 36 gói 100 chiếc bút chì là 3600 chiếc bút chì.

## Hai hàng và ba hàng

Mỗi lần nhân với 10 dời các chữ số đi một hàng. Vậy nhân với 100 dời chúng sang trái hai hàng, và hai chữ số 0 điền vào hàng chục và hàng đơn vị. Hãy nhìn @fig:tens4-chart-more (a).

::: figure fig:tens4-chart-more {fig=s4-tens4-chart-more width=0.95}
(a) Nhân với 100: các chữ số của 36 dời sang trái hai hàng, và hai chữ số 0 điền vào các hàng trống: 3600. (b) Nhân với 1000: các chữ số dời sang trái ba hàng: $36\,000$.
:::

Một nghìn là $10 \times 10 \times 10$. Vậy nhân với 1000 dời các chữ số sang trái ba hàng, như trong @fig:tens4-chart-more (b). Ba chữ số 0 điền vào hàng trăm, hàng chục và hàng đơn vị: $36 \times 1000 = 36\,000$.

::: proposition prop:tens4-hundred-thousand (Nhân với 100 và nhân với 1000)
Khi bạn nhân một số tự nhiên với 100, mỗi chữ số dời sang trái hai hàng, và hai chữ số 0 điền vào các hàng trống. Khi bạn nhân với 1000, mỗi chữ số dời sang trái ba hàng, và ba chữ số 0 điền vào các hàng trống.
:::

::: proof (Vì sao lại như vậy)
$100 = 10 \times 10$, nên nhân với 100 là nhân với 10 hai lần, như trong @fig:tens4-machine. Mỗi lần, mỗi chữ số dời sang trái một hàng (@prop:tens4-times-ten). Sau hai lần, mỗi chữ số đã dời đi hai hàng. Tương tự, $1000 = 10 \times 10 \times 10$, nên nhân với 1000 dời mỗi chữ số đi ba hàng.
:::

Bạn đã gặp điều này ở Chương 1. Một nghìn lần một nghìn là một triệu: $1000 \times 1000 = 1\,000\,000$. Chữ số 1 của 1000 dời sang trái ba hàng, từ hàng nghìn đến hàng triệu.

::: example ex:tens4-hundred-times (Nhân với 100 và 1000)
Tính (a) $125 \times 100$, (b) $52 \times 1000$ và (c) $100 \times 80$.

*Đáp án.* (a) Các chữ số dời sang trái hai hàng: $12\,500$. (b) Các chữ số dời sang trái ba hàng: $52\,000$. (c) $100 \times 80$ cũng bằng $80 \times 100$. Các chữ số 8 và 0 dời đi hai hàng: 8000.
:::

::: pitfall pit:tens4-count-zeros (Giữ lại các chữ số 0 của số đó)
Lan viết $40 \times 100 = 400$. Bạn ấy chỉ viết một chữ số 0 sau chữ số 4. Nhưng 40 đã có sẵn một chữ số 0, và chữ số 0 đó cũng dời đi. Các chữ số của 40 dời sang trái hai hàng, và có thêm hai chữ số 0 mới: 4000. Thử lại: 40 trăm là 4 nghìn.
:::

::: check chk:tens4-times-hundred
1. Tính $27 \times 100$ và $27 \times 1000$.
2. 50 gói 100 chiếc thì có bao nhiêu chiếc bút chì?
3. Số nào lớn hơn: $45 \times 100$ hay $450 \times 10$?
:::
