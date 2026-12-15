---
title: "Một tích không đổi"
source: content/S9-ratio-and-rate/11-inverse-proportion/02-constant-product.md
source_hash: "6c14f02c"
translator: agent
reviewed_by: ""
---

Một người đi xe đạp đi 120 km từ thị trấn này đến thị trấn kế tiếp. Với vận tốc 20 km/h chuyến đi mất 6 giờ. Với vận tốc 40 km/h nó mất 3 giờ. Với vận tốc 60 km/h nó mất 2 giờ. Trong mỗi trường hợp vận tốc nhân với thời gian bằng $120$, là quãng đường. Quãng đường không đổi khi người đi xe đạp đi nhanh hơn: nó được chia cho ít giờ hơn. @fig:ivp-trip cho thấy các vận tốc và thời gian trong một bảng.

::: figure fig:ivp-trip {fig=s9-ivp-trip width=0.9}
Một chuyến đi 120 km với bốn vận tốc. Khi vận tốc được nhân với một số (các mũi tên phía trên bảng), thời gian được chia cho cùng số đó (các mũi tên phía dưới bảng). Vận tốc nhân với thời gian bằng 120 ở mỗi cột.
:::

Những người thợ sơn, những cái bánh và chuyến đi có cùng một quy luật. Trong mỗi câu chuyện có hai đại lượng, và tích của chúng là một tổng lượng cố định: 24 giờ công sơn, 12 cái bánh, 120 km. Quy luật này có một cái tên.

## Định nghĩa

::: definition def:ivp-inverse (Tỉ lệ nghịch) {lean="none: a name for a pattern in a story, which a learner tests on a table of values"}
Hai đại lượng $x$ và $y$, cả hai đều lớn hơn 0, **tỉ lệ nghịch** với nhau nếu tích của chúng là cùng một số $c$ với mọi cặp giá trị đi cùng nhau:
$$x \times y = c.$$
Số $c$ là tích không đổi. Ta cũng nói rằng $x$ và $y$ có quan hệ **tỉ lệ nghịch**.
:::

Tích không đổi là tổng lượng của câu chuyện. Với những người thợ sơn đó là khối lượng công việc, 24 giờ công sơn. Với chuyến đi đó là quãng đường, 120 km. Với một kho lương thực đó là lượng lương thực, được đếm bằng “số ngày ăn của một người”.

Từ $x \times y = c$ bạn có thể tìm $y$ với mỗi $x$: chia cả hai vế cho $x$, và $y = c \div x$. Theo cách tương tự, $x = c \div y$. Vậy nếu bạn biết tích không đổi và một trong hai đại lượng, bạn có thể tìm đại lượng kia.

::: example ex:ivp-c-from-pair (Tìm tích không đổi, rồi tìm giá trị còn thiếu)
Năm cái máy bơm làm cạn một cái ao trong 12 giờ. Tất cả các máy bơm đều như nhau. 6 máy bơm mất bao lâu?

Tích không đổi là $5 \times 12 = 60$ giờ máy bơm. Đó là khối lượng công việc mà cái ao cần. Sáu máy bơm chia nhau khối lượng đó, nên mỗi máy làm việc $60 \div 6 = 10$ giờ. 6 máy bơm làm cạn ao trong 10 giờ.
:::

::: example ex:ivp-not-inverse (Một phản ví dụ: tuổi của hai chị em)
Ana 4 tuổi và chị của bạn ấy 10 tuổi. Năm sau họ 5 và 11 tuổi, và năm sau nữa, 6 và 12 tuổi. Các tích là $4 \times 10 = 40$, $5 \times 11 = 55$ và $6 \times 12 = 72$. Chúng không bằng nhau, nên tuổi của hai chị em không tỉ lệ nghịch. Ở đây hiệu không đổi: người chị luôn hơn 6 tuổi. Cả hai tuổi đều tăng, nên đây thậm chí không phải là một câu chuyện “nhiều hơn thì ít hơn”.
:::

## Gấp đôi thì giảm một nửa

Các mũi tên của @fig:ivp-trip cho thấy một quy tắc. Từ 20 km/h đến 40 km/h vận tốc được nhân với 2, và thời gian đi từ 6 giờ xuống 3 giờ: nó được chia cho 2. Từ 40 km/h đến 60 km/h vận tốc được nhân với $1.5$, và thời gian đi từ 3 xuống 2 giờ: nó được chia cho $1.5$.

::: proposition prop:ivp-double-half (Nhân một đại lượng, chia đại lượng kia)
Giả sử $x$ và $y$ tỉ lệ nghịch. Nếu $x$ được nhân với một số $n$ lớn hơn 0, thì $y$ được chia cho $n$. Đặc biệt, nếu $x$ gấp đôi, thì $y$ giảm một nửa.
:::

::: proof
Gọi $c$ là tích không đổi, nên $x \times y = c$. Giá trị mới của $x$ là $n \times x$, và giá trị mới của $y$ phải cho cùng tích $c$ với nó. Vậy $y$ mới là $c \div (n \times x)$. Bây giờ hãy thử số $y \div n$: $(n \times x) \times (y \div n) = x \times y = c$, vì nhân với $n$ và chia cho $n$ triệt tiêu nhau. Chỉ có một số cho tích $c$ với $n \times x$, nên $y$ mới là $y \div n$.
:::

Chứng minh dùng tích. Bạn cũng có thể thấy quy tắc này bằng diện tích của một hình chữ nhật. Mô hình diện tích ở đầu chương dùng một ô vuông cho một người thợ sơn làm việc trong một giờ. Khi đó cả nhóm là một hình chữ nhật: số thợ sơn là chiều rộng của nó, số giờ là chiều cao của nó, và khối lượng công việc là diện tích của nó.

Hãy cắt hình chữ nhật 4 và 6 thành một nửa trên và một nửa dưới, như ở @fig:ivp-double-half. Mỗi nửa rộng 4 và cao 3. Đặt hai nửa cạnh nhau. Hình chữ nhật mới rộng 8 và cao 3. Các ô vuông vẫn là những ô vuông cũ, nên diện tích vẫn là 24. Chiều rộng gấp đôi và chiều cao giảm một nửa. Trong câu chuyện: 8 thợ sơn làm cùng khối lượng công việc như 4 thợ sơn, trong một nửa thời gian.

::: figure fig:ivp-double-half {fig=s9-ivp-double-half width=0.9}
Gấp đôi chiều rộng thì chiều cao giảm một nửa. (a) Một hình chữ nhật rộng 4 ô vuông và cao 6 ô vuông, được cắt theo đường nét đứt thành hai nửa. (b) Hai nửa đặt cạnh nhau: rộng 8 ô vuông và cao 3 ô vuông. Không ô vuông nào bị mất đi hay thêm vào, nên diện tích là 24 ở cả hai.
:::

## Một ví dụ có lời giải

::: example ex:ivp-worked-product (Một bảng có ô trống)
Các đại lượng $x$ và $y$ tỉ lệ nghịch. Hãy điền vào bảng.

| $x$ | 2 | 3 | 5 | ? |
| --- | --- | --- | --- | --- |
| $y$ | 15 | ? | ? | 1 |

Bước 1. Tìm một cặp đầy đủ. Cột đầu tiên có $x = 2$ và $y = 15$.

Bước 2. Tìm tích không đổi: $c = 2 \times 15 = 30$.

Bước 3. Với $x = 3$: $y = 30 \div 3 = 10$. Với $x = 5$: $y = 30 \div 5 = 6$.

Bước 4. Với $y = 1$: $x = 30 \div 1 = 30$.

Bước 5. Kiểm tra mỗi cột: $2 \times 15$, $3 \times 10$, $5 \times 6$ và $30 \times 1$ đều bằng 30.
:::

::: pitfall pit:ivp-direct-method (Cách làm của tỉ lệ thuận trên một câu chuyện tỉ lệ nghịch)
“4 thợ sơn mất 6 giờ. Vậy 8 thợ sơn mất 12 giờ.” Kết quả này gấp đôi thời gian vì số thợ sơn gấp đôi. Đó là quy tắc của tỉ lệ thuận. Ở đây nhiều thợ sơn hơn nghĩa là ít thời gian hơn, nên thời gian phải giảm. Trước khi tính, hãy nói bằng lời kết quả nên lớn hơn hay nhỏ hơn. Rồi tìm tích không đổi: $4 \times 6 = 24$ và $24 \div 8 = 3$ giờ.
:::

::: check chk:ivp-product
1. Các đại lượng $x$ và $y$ tỉ lệ nghịch, và $y = 8$ khi $x = 6$. Hãy tìm $y$ khi $x = 4$, $x = 12$ và $x = 16$.
2. Một chiếc ô tô mất 3 giờ cho một chuyến đi với vận tốc 80 km/h. Với vận tốc 60 km/h nó mất bao lâu? Tích không đổi là bao nhiêu, và nó có nghĩa gì trong câu chuyện?
3. Hãy vẽ một hình chữ nhật 3 và 8 ô vuông. Hãy cắt nó và ghép các mảnh lại thành một hình chữ nhật 6 và 4. Nó cho thấy quy tắc nào của mục này?
:::
