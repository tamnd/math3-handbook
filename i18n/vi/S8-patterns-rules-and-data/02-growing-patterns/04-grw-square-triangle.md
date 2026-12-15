---
title: Số chính phương và số tam giác
source: content/S8-patterns-rules-and-data/02-growing-patterns/04-grw-square-triangle.md
source_hash: "2a0261fa"
translator: agent
reviewed_by: ""
---

Kim xếp các chấm thành hình vuông: 1 hàng 1 chấm, 2 hàng 2 chấm, 3 hàng 3 chấm, và cứ thế. @fig:grw-squares cho thấy bốn hình vuông đầu tiên. Khi các chấm tạo thành một hình vuông theo cách này, số chấm là một **số chính phương**. Các số chính phương là $1 \times 1 = 1$, $2 \times 2 = 4$, $3 \times 3 = 9$, $4 \times 4 = 16$, và cứ thế.

::: figure fig:grw-squares {fig=s8-grw-squares width=1}
Các số chính phương 1, 4, 9 và 16. Các chấm trắng là những chấm mà mỗi bước thêm vào bước trước nó.
:::

Các khoảng cách giữa các số chính phương là 3, 5, 7. Chúng không bằng nhau, nên các số chính phương không tuân theo một quy tắc bước. Nhưng các khoảng cách cũng có một mẫu: chúng là các số lẻ. Các chấm trắng trong @fig:grw-squares cho thấy vì sao.

::: proposition prop:grw-square-gaps (Các khoảng cách của các số chính phương)
Để đi từ hình vuông có $n$ hàng tới hình vuông có $n + 1$ hàng, bạn thêm $n + n + 1$ chấm. Đây luôn là một số lẻ: 3, 5, 7, 9 và cứ thế.
:::

::: proof (Vì sao lại như vậy)
Lấy hình vuông có $n$ hàng, mỗi hàng $n$ chấm. Đặt một hàng mới gồm $n$ chấm ở trên và một cột mới gồm $n$ chấm ở bên phải. Một góc vẫn còn trống, nên thêm 1 chấm nữa. Bạn đã thêm $n + n + 1$ chấm. Phần $n + n$ là một số chẵn, nên thêm một nữa thì được một số lẻ.
:::

::: example ex:grw-odd-sums (Cộng các số lẻ)
Bắt đầu với 1 chấm và cộng thêm các khoảng cách: $1 + 3 = 4$, $1 + 3 + 5 = 9$, $1 + 3 + 5 + 7 = 16$. 10 số lẻ đầu tiên có tổng bằng số chính phương thứ 10, $10 \times 10 = 100$.
:::

Ben xếp các chấm thành bậc thang: một hàng 1 chấm, rồi 2 chấm, rồi 3 chấm, và cứ thế. Khi các chấm tạo thành một bậc thang theo cách này, số chấm là một **số tam giác**. @fig:grw-triangles (a) cho thấy 1, 3, 6 và 10. Mỗi bước thêm một hàng mới có nhiều hơn hàng trước nó một chấm.

::: figure fig:grw-triangles {fig=s8-grw-triangles width=1}
(a) Các số tam giác 1, 3, 6 và 10; các chấm trắng là hàng mới. (b) Hai bậc thang 4 hàng lấp đầy một hình chữ nhật 5 chấm nhân 4 chấm.
:::

Để tìm số tam giác thứ 10, bạn có thể cộng $1 + 2 + 3 + \dots + 10$. Có một cách nhanh hơn. @fig:grw-triangles (b) đặt hai bậc thang 4 hàng cạnh nhau. Chúng lấp đầy một hình chữ nhật gồm 4 hàng, mỗi hàng 5 chấm: $4 \times 5 = 20$ chấm. Một bậc thang là một nửa của nó: $20 \div 2 = 10$.

::: proposition prop:grw-triangle (Các số tam giác)
Số tam giác có $n$ hàng là $n \times (n + 1) \div 2$.
:::

::: proof (Vì sao lại như vậy)
Lấy hai bậc thang có $n$ hàng. Xoay bậc thang thứ hai lại và đặt nó cạnh bậc thang thứ nhất. Bây giờ mỗi hàng có $n + 1$ chấm, và có $n$ hàng. Vậy hai bậc thang có $n \times (n + 1)$ chấm, và một bậc thang có một nửa số đó.
:::

::: example ex:grw-tenth-triangle (Số tam giác thứ 10)
Số tam giác có 10 hàng là $10 \times 11 \div 2 = 110 \div 2 = 55$. Vậy $1 + 2 + 3 + \dots + 10 = 55$.
:::

::: example ex:grw-cans (Một chồng lon)
Một cửa hàng xếp các lon thành bậc thang, với 1 lon ở trên cùng và mỗi hàng bên dưới có thêm một lon. Một chồng 12 hàng có $12 \times 13 \div 2 = 78$ lon.
:::

::: pitfall pit:grw-square-step (Các số chính phương tăng theo những khoảng cách khác nhau)
Ben nói: “Các số chính phương bắt đầu bằng 1, 4, nên chúng tăng 3. Số tiếp theo là 7.” Các khoảng cách của các số chính phương lớn dần: 3, rồi 5, rồi 7. Hãy luôn kiểm tra nhiều hơn một khoảng cách trước khi dùng một quy tắc bước.
:::

::: check chk:grw-square-triangle
1. Viết các số chính phương từ 1 đến 100.
2. Số tam giác thứ 20 là số nào?
3. 50 có phải là một số tam giác không? 36 có phải là một số tam giác không? 36 có phải là một số chính phương không?
:::
