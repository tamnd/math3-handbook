---
title: "Một đại lượng chỉ đi theo một chiều"
source: content/D11-olympiad-combinatorics/03-monovariants/01-mono-one-way.md
source_hash: "e6022556"
translator: agent
reviewed_by: ""
---

Viết các số nguyên vào một bảng có một số hàng và cột. Một nước đi chọn một hàng có tổng âm, hoặc một cột có tổng âm, và đổi dấu mọi phần tử trong đó. Nếu không hàng nào và không cột nào có tổng âm, không nước đi nào khả thi và quá trình dừng. Nó có luôn dừng không?

@fig:mono-signs cho thấy một bảng 3 hàng và 4 cột. Hàng đầu tiên của nó có tổng $-2$. Đổi dấu hàng đó cho một hàng có tổng $2$, và khi đó cột đầu tiên có tổng âm. Một nước đi có thể tạo ra một tổng âm mới ở chỗ khác, nên không hiển nhiên là các nước đi sẽ có lúc hết. Trong bảng này chúng hết sau bốn nước đi.

::: figure fig:mono-signs {fig=d11-mono-signs}
Quá trình đổi dấu trên một bảng với các tổng hàng ở bên phải và các tổng cột ở bên dưới. Bên trái: lúc đầu, với tổng $-2$. Bên phải: lúc cuối, sau khi đổi dấu các hàng 1 và 3 và các cột 1 và 3. Tổng đã tăng lên 16, và không hàng hay cột nào có tổng âm.
:::

## Theo dõi tổng

Xét tổng $T$ của mọi phần tử. Một nước đi đổi dấu một hàng có tổng $r < 0$. Các phần tử của hàng đó đóng góp $r$ vào $T$ trước nước đi và $-r$ sau nước đi, và các phần tử khác không thay đổi. Vậy $T$ tăng thêm $-2r = 2 \lvert r \rvert$. Điều tương tự đúng với một cột. Mọi nước đi đều làm tăng $T$.

Tổng không thể tăng mãi mãi. Một nước đi chỉ đổi dấu, nên giá trị tuyệt đối của mỗi phần tử không bao giờ thay đổi. Cho $A$ là tổng các giá trị tuyệt đối của mọi phần tử. Khi đó $A$ là một bất biến, và $T \le A$ tại mọi thời điểm. Trong bảng của @fig:mono-signs, $A = 22$.

::: proposition prop:mono-signs (Đổi dấu trong một bảng)
Bắt đầu với một bảng số nguyên, và cho một nước đi đổi dấu một hàng hoặc một cột có tổng âm. Khi đó mọi dãy nước đi đều dừng, sau nhiều nhất $(A - T_0)/2$ nước đi, trong đó $T_0$ là tổng lúc đầu và $A$ là tổng các giá trị tuyệt đối của các phần tử. Khi nó dừng, mọi hàng và mọi cột đều có tổng ít nhất là 0.
:::

::: proof
Các phần tử là số nguyên, nên một tổng hàng hay tổng cột âm thì không quá $-1$, và mỗi nước đi làm tăng $T$ ít nhất 2. Sau $m$ nước đi, $T \ge T_0 + 2m$. Vì $T \le A$, ta được $T_0 + 2m \le A$, nên $m \le (A - T_0)/2$. Quá trình dừng khi không nước đi nào khả thi, tức là khi không hàng hay cột nào có tổng âm.
:::

::: lean prop:mono-signs
:::

Với bảng của @fig:mono-signs, cận là $(22 + 2)/2 = 12$ nước đi, và quá trình thực hiện 4. Một cận từ một đơn biến thường còn xa sự thật, nhưng nó vẫn là một cận.

Mệnh đề nói nhiều hơn “quá trình dừng”. Nó chứng minh một sự kiện về các bảng: dấu của một bảng số nguyên bất kỳ có thể được đổi, theo hàng và cột, sao cho mọi tổng hàng và mọi tổng cột đều ít nhất là 0. Ta đã chứng minh rằng trạng thái đó tồn tại bằng cách chỉ ra rằng một quá trình đạt tới nó. @exr:mono-signs-real làm điều tương tự cho một bảng số thực.

## Định nghĩa

Tổng $T$ không phải là một bất biến, vì mọi nước đi đều thay đổi nó. Nhưng nó chỉ thay đổi theo một chiều. Ta đặt tên cho những đại lượng như vậy.

::: definition def:mono-monovariant (Đơn biến)
Cho $f$ là một hàm từ các trạng thái của một quá trình vào các số thực. Khi đó $f$ là một **đơn biến** nếu mọi nước đi thay đổi $f$ theo cùng một chiều: hoặc $f(t) \le f(s)$ với mọi nước đi từ một trạng thái $s$ tới một trạng thái $t$, hoặc $f(t) \ge f(s)$ với mọi nước đi. Nó là ngặt nếu bất đẳng thức là ngặt với mọi nước đi.
:::

::: lean def:mono-monovariant
:::

Theo ngôn ngữ của @def:ivt-state-graph, một đơn biến ngặt giảm, hoặc tăng, dọc theo mọi cạnh của [[state-graph|đồ thị trạng thái]]. Nếu nó giảm, hãy thay $f$ bằng $-f$ để nó tăng, nên việc ta chọn chiều nào không quan trọng. Ta nói rằng $f$ giảm khi $f(t) \le f(s)$ với mọi nước đi, và giảm ngặt khi $f(t) < f(s)$.

Một [[process-invariant|bất biến]] là một đơn biến của cả hai loại cùng lúc. Trong bảng, $A$ là một bất biến và $T$ là một đơn biến ngặt, và chứng minh cần cả hai: $T$ tăng ở mỗi nước đi, và $A$ ngăn nó tăng mãi mãi. Khuôn mẫu này trở lại hết lần này tới lần khác. Một đơn biến di chuyển theo một chiều, và một thứ khác cho nó một sàn hay một trần.

## Một đơn biến có thể làm gì

Một đơn biến ngặt có một công dụng đầu tiên không cần sàn: một quá trình có một đơn biến ngặt không bao giờ quay lại một trạng thái mà nó đã rời đi. Nếu các trạng thái $s_0, s_1, \dots, s_m$ nối tiếp nhau và $f$ giảm ngặt, thì $f(s_0) > f(s_1) > \dots > f(s_m)$, nên các trạng thái đều khác nhau. Đồ thị trạng thái không có chu trình có hướng nào.

Khi quá trình có hữu hạn trạng thái, điều này đủ để làm nó dừng: một dãy các trạng thái khác nhau từ một tập hữu hạn là hữu hạn. Bảng của @fig:mono-signs có hữu hạn trạng thái, vì mỗi phần tử trong 12 phần tử của nó giữ nguyên giá trị tuyệt đối và chỉ có thể đổi dấu. Vậy quá trình dừng sau ít hơn $2^{12}$ nước đi, ngay cả khi ta không biết gì thêm về $T$. Cận của @prop:mono-signs tốt hơn nhiều, nhưng lập luận này cũng dùng được cho một bảng số thực.

Chương 2 đã dùng một đơn biến. Trong bài toán viên đá của USAMO 2015, @ex:ivt-stones, tổng của $\lvert D \rvert$ giảm ít nhất 2 ở mỗi nước đi đá, và điều đó chứng minh rằng các nước đi đạt tới cách xếp đích.

Phần còn lại của chương dùng đơn biến theo bốn cách. Mục 2 làm một quá trình dừng khi nó có vô hạn trạng thái. Mục 3 chỉ ra rằng một trạng thái không thể đạt tới, vì đơn biến có giá trị sai ở đó. Mục 5 chặn và đếm số bước, và Mục 6 tìm nơi quá trình kết thúc.

::: check chk:mono-one-way
1. Chạy quá trình đổi dấu trên bảng với các hàng $-1, 2$ và $3, -5$. Chọn một hàng có tổng âm khi có, và nếu không thì chọn một cột. Cho biết tổng sau mỗi nước đi.
2. Trên một bảng các số nguyên dương, một nước đi xóa hai số $a$ và $b$ và viết $a + b$. Hãy nêu một bất biến và một đơn biến ngặt.
3. Giải thích vì sao một đơn biến ngặt không bao giờ có thể là một bất biến của một quá trình có ít nhất một nước đi.
:::
