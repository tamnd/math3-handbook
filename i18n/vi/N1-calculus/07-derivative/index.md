---
title: Đạo hàm
source: content/N1-calculus/07-derivative/index.md
source_hash: "a7b0a86b"
translator: agent
reviewed_by: ""
---

Một hòn đá rơi từ trạng thái đứng yên. Sau $t$ giây, nó đã rơi được khoảng $s(t) = 5t^2$ mét. Giữa thời điểm $1$ và $1 + h$, nó rơi được $s(1 + h) - s(1) = 10h + 5h^2$ mét, nên vận tốc trung bình của nó trên khoảng thời gian này là $10 + 5h$ mét trên giây. Với $h = 0.1$, số này bằng $10.5$, và với $h = 0.001$, nó bằng $10.005$. Khi $h$ dần tới 0, các vận tốc trung bình dần tới 10, và ta gọi 10 là vận tốc của hòn đá tại thời điểm 1. Giới hạn này cũng có một hình ảnh. Vận tốc trung bình là hệ số góc của đường thẳng đi qua hai điểm trên đồ thị của $s$, và khi điểm thứ hai tiến về điểm thứ nhất, đường thẳng này trở thành tiếp tuyến. @fig:der-secant-to-tangent minh họa điều này cho một hàm khác.

::: figure fig:der-secant-to-tangent {fig=n1-secant-to-tangent width=0.8}
Đồ thị của $f(x) = x^2/4 + \tfrac12$ và các đường thẳng đi qua $P = (1, f(1))$ và $Q_h = (1 + h, f(1 + h))$ với $h = 2, 1, \tfrac12$. Hệ số góc của chúng là $\tfrac12 + h/4$, tức là $1$, $\tfrac34$ và $\tfrac58$. Khi $h \to 0$, các hệ số góc dần tới $\tfrac12$, và các đường thẳng trở thành tiếp tuyến tại $P$, được vẽ bằng màu.
:::

Vận tốc và hệ số góc đều là giới hạn thuộc loại của Chương 5, tại một điểm mà thương không xác định. Chương này định nghĩa đạo hàm là một giới hạn như vậy và tính nó cho các lũy thừa, đa thức, hàm hữu tỉ và căn thức. Sau đó chương chỉ ra rằng một hàm khả vi gần với tiếp tuyến của nó, với sai số nhỏ so với bước $h$. Các tập sau mở rộng dạng này của đạo hàm cho hàm nhiều biến. Tiếp theo là các quy tắc cho tổng, tích, thương và hàm hợp, với một chứng minh đầy đủ của quy tắc dây chuyền, rồi đến quy tắc tính đạo hàm của hàm ngược. Chương kết thúc với đạo hàm cấp cao và các lớp $C^k$ gồm các hàm có $k$ đạo hàm liên tục. Đạo hàm của $\exp$, $\sin$ và $\cos$ cần các định nghĩa của Chương 16; ở đây các hàm này chỉ xuất hiện trong những ví dụ có đánh dấu.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính đạo hàm từ định nghĩa, và xác định tại những điểm nào một hàm như $|x|$ không có đạo hàm;
- viết một hàm khả vi gần một điểm dưới dạng tiếp tuyến của nó cộng với một sai số nhỏ so với bước, và dùng điều này để ước lượng giá trị;
- chứng minh và áp dụng các quy tắc cho tổng, tích, thương và hàm hợp, và quy tắc tính đạo hàm của hàm ngược;
- tính đạo hàm cấp cao, và xác định một hàm như $x|x|$ thuộc lớp $C^k$ nào.

## Kiến thức cần có

Bạn cần giới hạn của hàm số (@def:function-limit), giới hạn một phía (@def:one-sided-limit) và các quy tắc tính giới hạn của tổng, tích và thương (@prop:cont-limit-algebra), cùng với định lý kẹp cho hàm số (@prop:cont-squeeze), tất cả đều ở Chương 5. Cũng từ chương đó, bạn cần khái niệm liên tục (@def:continuous-at), dạng của nó theo dãy (@thm:sequential-criterion), và sự kiện một hàm liên tục giữ nguyên dấu gần một điểm (@prop:cont-sign). Từ Chương 6, bạn cần hàm đơn điệu ngặt (@def:strictly-monotone) và tính liên tục của hàm ngược của chúng (@thm:continuous-inverse). Căn bậc hai và căn bậc $n$ là những căn của Chương 1 (@thm:reals-nth-root). Chứng minh quy nạp và định lý nhị thức là những nội dung của F1, Chương 7.
