---
title: "Hai phương trình trong không gian"
source: content/G7-algebraic-varieties/04-dimension-of-varieties/01-vdim-opening.md
source_hash: "2f2a9d90"
translator: agent
reviewed_by: ""
---

## Một đường cong cần bao nhiêu phương trình?

Một đa thức không hằng theo $x, y, z$ có tập không điểm là một mặt. Một đường cong cần nhiều hơn. Trục $z$ là tập không điểm của $x$ và $y$, nên hai phương trình là đủ cho một đường thẳng. Hai phương trình có luôn đủ cho một đường cong không, và hai phương trình có luôn cho một đường cong không?

Câu hỏi thứ hai có câu trả lời là không, vì một lý do mà ta có thể nhìn thấy.

::: example ex:vdim-plane-line (Một mặt phẳng sống sót qua hai phương trình)
Cho $X = V(xz, yz) \subseteq \mathbb{A}^3$. Theo @ex:avar-plane-line các thành phần của nó là mặt phẳng $z = 0$ và đường thẳng $x = y = 0$. Các đa thức $xz$ và $yz$ có nhân tử chung $z$, và nhân tử này cho mặt phẳng. Các nhân tử còn lại $x$ và $y$ không có nhân tử chung, và chúng cho đường thẳng.

Bây giờ hãy cắt trong hai bước. Mặt $V(xz)$ gồm các mặt phẳng $x = 0$ và $z = 0$. Trên mặt phẳng $x = 0$ hàm $yz$ khác $0$, và nó cắt mặt phẳng này theo hai đường thẳng $y = 0$ và $z = 0$. Trên mặt phẳng $z = 0$ hàm $yz$ bằng $0$ ở mọi nơi, nên nó không cắt bỏ gì.
:::

Ví dụ cho thấy quy tắc mà ta sẽ chứng minh. Một phương trình trên một đa tạp *bất khả quy* có hai khả năng. Hoặc nó đúng trên toàn bộ đa tạp, hoặc mỗi thành phần của tập không điểm của nó có số chiều nhỏ hơn một đơn vị. Trong trường hợp thứ hai tập không điểm cũng có thể rỗng. Trên một đa tạp khả quy mỗi thành phần tự quyết định cho mình. Vậy phải đếm số chiều trên các thành phần.

Điều này cũng chặn dưới số các phương trình. Giả sử một đường cong trong $\mathbb{A}^3$ là tập không điểm của $m$ đa thức. Mỗi bước hạ số chiều của một thành phần nhiều nhất một đơn vị, nên $m \ge 2$. Câu hỏi tiếp theo là $m = 2$ có đủ không.

## Một đường cong với ba mặt bậc hai

Chương 2 đã nghiên cứu đường bậc ba xoắn trong $\mathbb{P}^3$ (@def:pvar-twisted-cubic), là tập các điểm $[s^3 : s^2t : st^2 : t^3]$. Trong các tọa độ $x, y, z, w$ nó là tập không điểm chung của ba mặt bậc hai (@prop:pvar-twisted-cubic):
$$ xz - y^2 , \qquad xw - yz , \qquad yw - z^2 . $$ {#eq:vdim-three-quadrics}
Hai mặt bất kỳ trong số chúng có một đường thẳng chung không nằm trên đường cong (@prop:pvar-two-quadrics). Vậy nếu lấy các phương trình từ danh sách này thì ta cần cả ba.

Nhưng không ai bắt ta phải lấy các mặt bậc hai từ danh sách này. Trong @sec:vdim-computing ta thay hai trong các mặt bậc hai bằng một mặt bậc ba, và khi đó hai phương trình xác định đường cong. Vậy “đường cong cần bao nhiêu phương trình” và “bao nhiêu đa thức sinh ra iđêan của nó” là hai câu hỏi, với các câu trả lời $2$ và $3$.

## Một số chiều nên làm được gì?

Trước khi định nghĩa số chiều của một đa tạp, ta hãy thu thập những gì ta mong muốn ở nó.

- Một điểm có số chiều $0$, còn $\mathbb{A}^n$ và $\mathbb{P}^n$ có số chiều $n$.
- Với một không gian con tuyến tính nó là số chiều của đại số tuyến tính.
- Một phần mở khác rỗng của một đa tạp bất khả quy có cùng số chiều với toàn bộ đa tạp.
- Số chiều của một tích là tổng của các số chiều.
- Một ánh xạ có các thớ hữu hạn không làm tăng số chiều.

Mong muốn thứ nhất loại trừ số điểm: trên một trường vô hạn một đường thẳng và một mặt phẳng có số điểm như nhau. Mong muốn cuối cùng cho thấy các tập hợp là không đủ. Một song ánh giữa một đường thẳng và một mặt phẳng tồn tại với tư cách ánh xạ của các tập hợp, nhưng nó không là một cấu xạ. Một số chiều phải dùng các hàm hoặc tôpô của đa tạp. Ta bắt đầu với tôpô.

::: check chk:vdim-opening
1. Tìm các thành phần của $V(xz, yz, z^2 - z) \subseteq \mathbb{A}^3$. Bạn chờ đợi những số chiều nào?
2. Tìm hai đa thức trong $k[x, y, z]$ có tập không điểm chung là rỗng, và hai đa thức không có nhân tử chung mà tập không điểm chung chứa ba đường thẳng khác nhau.
3. Những điểm nào của đường thẳng $x = y = 0$ trong $\mathbb{P}^3$ nằm trên đường bậc ba xoắn, và những mặt nào trong ba mặt bậc hai triệt tiêu trên đường thẳng này?
:::
