---
title: "Hàm số ngược: một cỗ máy chạy ngược"
source: content/S17-functions-and-graphs/06-inverse/index.md
source_hash: "cb3bb81b"
translator: agent
reviewed_by: ""
---

Một bể chứa 200 lít nước, và một máy bơm bơm thêm 15 lít mỗi phút. Sau $t$ phút, bể chứa $V = 200 + 15t$ lít. Đây là một cỗ máy: một thời gian đi vào, và một thể tích đi ra. Ta thường cần chiều ngược lại. Khi nào bể chứa 500 lít? Ta giải $200 + 15t = 500$ và được $t = 20$. Tổng quát, $t = \frac{V - 200}{15}$. Đây chính là cỗ máy đó chạy ngược: một thể tích đi vào, và một thời gian đi ra. @fig:finv-opening cho thấy cỗ máy và cỗ máy chạy ngược của nó.

::: figure fig:finv-opening {fig=s17-finv-opening width=1}
Cỗ máy $f$ đưa thời gian $t$ tính bằng phút tới thể tích $200 + 15t$ tính bằng lít. Cỗ máy chạy ngược $f^{-1}$ đưa thể tích $V$ tới thời gian $\frac{V - 200}{15}$. Thời gian 20 đi tới 500, và 500 đi trở lại 20.
:::

Không phải cỗ máy nào cũng chạy ngược được. Cỗ máy “bình phương đầu vào” đưa cả 3 và $-3$ tới 9. Từ đầu ra 9, ta không thể biết đầu vào nào đã đi vào. Trong chương này ta tìm chính xác những hàm số nào có một cỗ máy chạy ngược, tức là hàm số ngược. Ta tìm công thức của nó, và ta thấy rằng đồ thị của nó là ảnh đối xứng của đồ thị ban đầu qua đường thẳng $y = x$. Khi một hàm số không có hàm số ngược, ta thường có thể cắt bớt tập xác định của nó để phần còn lại có hàm số ngược. Đây là cách căn bậc hai nảy sinh từ phép bình phương.

::: note {for=teachers}
Mục 1 định nghĩa hàm số đơn ánh, chứng minh phép thử đường thẳng nằm ngang, và cho thấy các hàm số đồng biến và nghịch biến là đơn ánh. Mục 2 định nghĩa hàm số ngược cùng tập xác định và tập giá trị của nó, chứng minh hai quy tắc triệt tiêu, và tìm công thức bằng cách giải $y = f(x)$ theo $x$. Mục 3 chứng minh rằng đồ thị của $f$ và $f^{-1}$ là ảnh đối xứng của nhau qua $y = x$; lỗi hay gặp về chỗ hai đồ thị cắt nhau đáng được thảo luận trên lớp. Mục 4 thu hẹp các hàm số bậc hai về một phía của đỉnh, cho ta căn bậc hai và các hàm số họ hàng của nó. Mục 5 chứng minh các quy tắc cho hàm số ngược của hàm số ngược và của một hàm hợp, và nghiên cứu những hàm số là hàm số ngược của chính nó. Ký hiệu $f^{-1}$ không bao giờ có nghĩa là $\frac1f$; hãy nhắc lại điều này thường xuyên.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. xác định một hàm số có là đơn ánh hay không, bằng đại số và bằng phép thử đường thẳng nằm ngang;
2. tìm hàm số ngược của một hàm số, cùng tập xác định và tập giá trị của nó, và kiểm tra nó bằng phép lấy hàm hợp;
3. vẽ đồ thị của $f^{-1}$ từ đồ thị của $f$ bằng phép đối xứng qua đường thẳng $y = x$;
4. thu hẹp một hàm số không là đơn ánh, chẳng hạn một hàm số bậc hai, và tìm hàm số ngược của thu hẹp đó;
5. dùng các quy tắc $(f^{-1})^{-1} = f$ và $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$.

## Kiến thức cần có

Từ Chương 1, bạn cần tập xác định và tập giá trị (@def:dom-function, @def:dom-range), và phép thử đường thẳng đứng (@thm:dom-vertical-line). Từ Chương 5, bạn cần hàm hợp và hàm số đồng nhất (@def:fcomp-composition, @thm:fcomp-assoc). Từ S15, bạn cần dạng đỉnh của một hàm số bậc hai (@def:par-vertex-form) và căn bậc hai của một bình phương (@prop:surd-sqrt-square). Từ S14, Chương 5, bạn cần biết rằng hai đường thẳng có hệ số góc $m_1$ và $m_2$ vuông góc với nhau khi $m_1 m_2 = -1$.
