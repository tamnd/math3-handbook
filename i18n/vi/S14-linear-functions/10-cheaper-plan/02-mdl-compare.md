---
title: "Phương án nào rẻ hơn?"
source: content/S14-linear-functions/10-cheaper-plan/02-mdl-compare.md
source_hash: "7feeb617"
translator: agent
reviewed_by: ""
---

Hãy nhìn lại hai gói cước điện thoại ở đầu chương, $y = 4x + 50$ cho gói A và $y = x + 110$ cho gói B. Gói A bắt đầu thấp hơn, còn gói B tăng chậm hơn. Vậy lúc đầu gói A rẻ hơn, và tới một lúc nào đó gói B đuổi kịp. Điểm đó ở đâu, và điều gì xảy ra sau nó?

## Giao điểm quyết định

Hai gói có chi phí bằng nhau khi $4x + 50 = x + 110$. Điều này cho $3x = 60$ và $x = 20$. Vậy hai đường thẳng cắt nhau tại $(20, 130)$. Để quyết định gói nào rẻ hơn với một giá trị $x$, ta so sánh các chi phí, như trong [[linear-inequality|bất phương trình bậc nhất]] $4x + 50 < x + 110$ của S11. Định lý sau làm việc này cho mọi cặp phương án cùng một lúc.

::: theorem thm:mdl-cheaper (Mô hình nào trong hai mô hình thấp hơn)
Cho $y = m_1 x + b_1$ và $y = m_2 x + b_2$ là hai mô hình tuyến tính với $m_1 > m_2$, và đặt
$$x^{*} = \frac{b_2 - b_1}{m_1 - m_2}.$$
Khi đó $m_1 x + b_1 < m_2 x + b_2$ với $x < x^{*}$, hai giá trị bằng nhau với $x = x^{*}$, và $m_1 x + b_1 > m_2 x + b_2$ với $x > x^{*}$.
:::

::: proof
Theo @prop:mdl-sum, hiệu của hai giá trị là
$$(m_1 x + b_1) - (m_2 x + b_2) = (m_1 - m_2)x - (b_2 - b_1) = (m_1 - m_2)(x - x^{*}),$$
vì $(m_1 - m_2)x^{*} = b_2 - b_1$. Thừa số thứ nhất $m_1 - m_2$ là số dương. Vậy hiệu này cùng dấu với $x - x^{*}$: nó âm với $x < x^{*}$, bằng 0 với $x = x^{*}$, và dương với $x > x^{*}$.
:::

Nói bằng lời: mô hình có tỉ suất lớn hơn thì thấp hơn trước giao điểm và cao hơn sau giao điểm. Mô hình có tỉ suất nhỏ hơn thắng với các đầu vào lớn.

::: example ex:mdl-phone (Hai gói cước điện thoại)
Gói A có tỉ suất lớn hơn, $m_1 = 4$ và $b_1 = 50$. Gói B có $m_2 = 1$ và $b_2 = 110$. Khi đó $x^{*} = \frac{110 - 50}{4 - 1} = 20$. Theo @thm:mdl-cheaper, gói A rẻ hơn với ít hơn 20 gigabyte, hai gói có chi phí bằng nhau tại 20 gigabyte, và gói B rẻ hơn với nhiều hơn 20 gigabyte. Kiểm tra với 10 gigabyte: A tốn 90 và B tốn 120. Với 30 gigabyte: A tốn 170 và B tốn 140.
:::

::: example ex:mdl-never (Một phản ví dụ: các gói không bao giờ đổi chỗ)
Gói C tốn 60 mỗi tháng và 4 cho mỗi gigabyte. Nó có cùng tỉ suất với gói A, nên định lý không áp dụng được. Các đường thẳng $y = 4x + 50$ và $y = 4x + 60$ song song, như trong Chương 5, và chúng không bao giờ cắt nhau. Gói A rẻ hơn 10 với mọi lượng dữ liệu.

Gói D tốn 40 mỗi tháng và 3 cho mỗi gigabyte. So với gói A, $x^{*} = \frac{40 - 50}{4 - 3} = -10$. Mọi lượng dữ liệu đều ít nhất là 0, nên nó nằm bên phải $-10$. Vậy gói D rẻ hơn gói A với mọi lượng dữ liệu. Giao điểm có tồn tại, nhưng nằm ngoài các đầu vào có nghĩa.
:::

## Ba phương án

Với ba phương án, ta so sánh chúng theo từng cặp, và các giao điểm chia các đầu vào thành các khoảng. @fig:mdl-three cho thấy ba cách trả tiền cho một bể bơi.

::: figure fig:mdl-three {fig=s14-mdl-three width=0.65}
Chi phí hằng tháng của ba cách trả tiền cho một bể bơi: $y = 20x$ theo lượt, $y = 10x + 60$ với một thẻ, và $y = 150$ với một vé tháng. Đường gấp khúc đậm là chi phí rẻ nhất với mỗi số lượt bơi. Nó chuyển từ phương án này sang phương án kia tại 6 và tại 9 lượt.
:::

::: example ex:mdl-three (Ba cách trả tiền)
Một bể bơi có ba mức giá. P: 20 cho mỗi lượt. Q: một thẻ giá 60 mỗi tháng, và sau đó 10 cho mỗi lượt. R: một vé tháng giá 150 mỗi tháng, với số lượt bất kỳ. Cách nào rẻ nhất với mỗi số lượt $x$ trong một tháng?

Bước 1. Viết các mô hình: P là $y = 20x$, Q là $y = 10x + 60$, và R là $y = 150$, với tỉ suất 0.

Bước 2. Tìm giao điểm của từng cặp. P và Q: $20x = 10x + 60$, nên $x = 6$. Q và R: $10x + 60 = 150$, nên $x = 9$. P và R: $20x = 150$, nên $x = 7.5$.

Bước 3. Dùng @thm:mdl-cheaper cho từng cặp. Với $x < 6$, P rẻ hơn Q, và vì $x < 7.5$ nên P rẻ hơn R. Với $6 < x < 9$, Q rẻ hơn P, và vì $x < 9$ nên Q rẻ hơn R. Với $x > 9$, R rẻ hơn Q, và vì $x > 7.5$ nên R rẻ hơn P.

Bước 4. Trả lời và kiểm tra. Trả theo lượt với tối đa 5 lượt, dùng thẻ với 7 hoặc 8 lượt, và mua vé tháng với 10 lượt trở lên. Với 6 lượt, P và Q đều tốn 120, và với 9 lượt, Q và R đều tốn 150. Kiểm tra với 8 lượt: P tốn 160, Q tốn 140, và R tốn 150.
:::

Giao điểm 7.5 của P và R không làm thay đổi câu trả lời, vì tại đó Q rẻ hơn cả hai.

::: pitfall pit:mdl-one-number (Một số không phải là câu trả lời)
Khi được hỏi gói cước điện thoại nào rẻ hơn, Lan tìm được $x = 20$ và viết “20 gigabyte”. Đây là nơi hai gói có chi phí bằng nhau, không phải câu trả lời cho câu hỏi. Câu trả lời nêu tên một gói cho mỗi khoảng đầu vào: gói A khi dưới 20 gigabyte và gói B khi trên 20 gigabyte. Hãy thử một đầu vào ở mỗi phía để chắc chắn phía nào là phía nào.
:::

::: check chk:mdl-compare
1. Gói E tốn $5x + 30$ và gói F tốn $3x + 70$. Với những $x$ nào thì gói E rẻ hơn?
2. Taxi A thu 10 lúc bắt đầu và 3 cho mỗi ki-lô-mét. Taxi B thu 4 lúc bắt đầu và 4 cho mỗi ki-lô-mét. Taxi nào rẻ hơn với một chuyến đi 4 km, và với một chuyến đi 10 km? Tiền cước của hai taxi bằng nhau ở đâu?
3. Hai gói tốn $6x + 25$ và $6x + 40$. Các đường thẳng của chúng cắt nhau ở đâu?
4. Gói G tốn 30 mỗi tháng và 5 cho mỗi giờ. Gói H tốn 20 mỗi tháng và 2 cho mỗi giờ. Gói H có rẻ hơn với mọi số giờ không? Hãy dùng @thm:mdl-cheaper.
:::
