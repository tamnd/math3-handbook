---
title: "Phần nghìn"
source: content/S6-decimals-and-percent/02-decimal-places/01-thousandths.md
source_hash: "5a453008"
translator: agent
reviewed_by: ""
---

Ở Chương 1, bạn đã chia một cái nguyên thành 10 phần bằng nhau, là các phần mười. Rồi bạn chia mỗi phần mười thành 10 phần bằng nhau, là các phần trăm. Ta có thể làm tiếp: chia mỗi phần trăm thành 10 phần bằng nhau.

## Nhìn kĩ hơn trên trục số

Hãy nhìn @fig:dpl-zoom. Trục số ở trên đi từ 0 đến 1 theo phần mười. Đoạn từ 0.3 đến 0.4 được tô màu. Trục số ở giữa cho thấy đoạn này được kéo giãn ra, để ta nhìn thấy nhiều hơn. Nó được chia thành 10 phần trăm: 0.31, 0.32 và cứ thế đến 0.39. Rồi đoạn từ 0.34 đến 0.35 lại được kéo giãn ra, trên trục số ở dưới. Nó cũng được chia thành 10 phần bằng nhau.

::: figure fig:dpl-zoom {fig=s6-dpl-zoom width=1}
Ba trục số. Trục số ở trên đi từ 0 đến 1 theo phần mười. Trục số ở giữa kéo giãn đoạn từ 0.3 đến 0.4 và chia nó theo phần trăm. Trục số ở dưới kéo giãn đoạn từ 0.34 đến 0.35 và chia nó theo phần nghìn. Chấm tròn nằm ở 0.347.
:::

Khi ta chia một phần trăm thành 10 phần bằng nhau, mỗi phần là **một phần nghìn**. Một phần nghìn là $\frac{1}{1000}$ của một cái nguyên, vì 100 phần trăm làm thành một cái nguyên, và mỗi phần trăm có 10 phần nghìn: $100 \times 10 = 1000$. Ta viết một phần nghìn là 0.001. Chữ số 1 nằm ở vị trí thứ ba sau dấu chấm.

Chấm tròn trên trục số ở dưới cách 0.34 bảy bước. Mỗi bước là một phần nghìn, nên chấm tròn nằm ở 0.347. Ta đọc nó là “không phẩy ba bốn bảy”. Ta cũng có thể nói nó là gì: 347 phần nghìn, hay $\frac{347}{1000}$.

## Phần nghìn với các khối

Bạn đã biết bộ khối cơ số mười từ S2: một khối nhỏ là 1, một thanh là 10, một tấm là 100 và một khối lập phương lớn là 1000. Bây giờ hãy cho khối lập phương lớn là một cái nguyên. Hãy nhìn @fig:dpl-blocks.

::: figure fig:dpl-blocks {fig=s6-dpl-blocks width=0.95}
Các khối cơ số mười với khối lập phương lớn là một cái nguyên. Một tấm là một phần mười, một thanh là một phần trăm và một khối nhỏ là một phần nghìn.
:::

- Khối lập phương lớn được chia thành 10 tấm, nên một tấm là 0.1.
- Một tấm được chia thành 10 thanh, nên một thanh là 0.01.
- Một thanh được chia thành 10 khối nhỏ, nên một khối nhỏ là 0.001.

Khối lập phương lớn có 1000 khối nhỏ, nên một khối nhỏ là một phần nghìn của khối lập phương lớn.

::: proposition prop:dpl-ten-of-each (Mười đơn vị của một hàng làm thành một đơn vị của hàng tiếp theo)
10 phần nghìn làm thành 1 phần trăm. 10 phần trăm làm thành 1 phần mười. 10 phần mười làm thành 1 cái nguyên.
$$10 \times 0.001 = 0.01, \qquad 10 \times 0.01 = 0.1, \qquad 10 \times 0.1 = 1.$$
:::

::: proof (Vì sao lại như vậy)
Mỗi phần được chia thành 10 phần bằng nhau để tạo ra phần nhỏ hơn tiếp theo. Trong @fig:dpl-blocks, 10 khối nhỏ lấp đầy một thanh, 10 thanh lấp đầy một tấm và 10 tấm lấp đầy khối lập phương lớn. Với phân số: $10 \times \frac{1}{1000} = \frac{10}{1000} = \frac{1}{100}$, vì ta có thể chia cả tử số và mẫu số cho 10 (S5, Chương 3). Hai dòng kia cũng làm theo cùng một cách.
:::

Vậy 1 cái nguyên là 10 phần mười, hay 100 phần trăm, hay 1000 phần nghìn. Một phần trăm là 10 phần nghìn. Một phần mười là 100 phần nghìn.

::: example ex:dpl-read-thousandths (Đọc một số thập phân theo phần nghìn)
Hãy viết 0.064 thành phân số và bằng chữ. Chữ số 6 ở hàng phần trăm và chữ số 4 ở hàng phần nghìn. 6 phần trăm là 60 phần nghìn, nên 0.064 là 64 phần nghìn, hay $\frac{64}{1000}$. Bằng chữ: “không phẩy không sáu bốn”, hoặc “sáu mươi tư phần nghìn”.
:::

::: example ex:dpl-measure-mm (Phần nghìn của một mét)
Một mét có 1000 mi-li-mét, nên 1 mm là một phần nghìn của một mét. Một con bọ cánh cứng dài 23 mm. Theo mét, con bọ dài $\frac{23}{1000}$ m, tức là 0.023 m. Chương 8 cho bạn biết thêm về mét và mi-li-mét.
:::

::: pitfall pit:dpl-thousandth-bigger (Một phần nghìn không lớn hơn một phần trăm)
Từ “phần nghìn” có một số lớn bên trong. Nhưng một phần nghìn là một phần nhỏ: một phần trăm được chia thành 10. Trên trục số, 0.001 gần 0 hơn nhiều so với 0.01. Ta chia một cái nguyên thành càng nhiều phần thì mỗi phần càng nhỏ, như ở S5, Chương 4.
:::

::: check chk:dpl-thousandths
1. Một phần mười có bao nhiêu phần nghìn? Một cái nguyên có bao nhiêu phần nghìn?
2. Hãy viết 0.209 thành phân số, và đọc nó thành lời.
3. Ben nói rằng 0.005 lớn hơn 0.05, vì “phần nghìn” là một từ lớn hơn “phần trăm”. Bạn ấy có đúng không? Hãy nói vì sao.
:::
