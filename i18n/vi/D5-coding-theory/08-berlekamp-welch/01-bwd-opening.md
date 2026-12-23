---
title: "Mười sáu byte sai"
source: content/D5-coding-theory/08-berlekamp-welch/01-bwd-opening.md
source_hash: "587e639f"
translator: agent
reviewed_by: ""
---

Mã $\operatorname{RS}_{256}[255, 223]$ có khoảng cách tối thiểu 33. Giả sử một từ mã $c$ được gửi đi, từ $y$ được nhận, và $d(y, c) \le 16$. Theo @thm:chan-correct-detect, không có từ mã nào khác ở gần $y$ đến thế.

Có $256^{223}$ từ mã, quá nhiều để so sánh tất cả với $y$. Ta cũng có thể đoán 16 vị trí sai, nội suy qua 239 chữ cái còn lại, rồi kiểm tra xem bậc có nhỏ hơn 223 hay không. Có $\binom{255}{16} \approx 9.45 \cdot 10^{24}$ lần đoán. Một máy kiểm tra $10^9$ lần đoán mỗi giây cần khoảng 300 triệu năm.

::: definition def:bwd-bounded-distance (Giải mã khoảng cách giới hạn)
Cho $C$ là một mã có khoảng cách tối thiểu $d$, và cho $t \ge 0$ với $2t + 1 \le d$. Phép **giải mã khoảng cách giới hạn** với bán kính $t$ ánh xạ một từ $y$ tới từ mã cách $y$ không quá $t$ nếu có một từ mã như vậy. Nếu không, nó báo thất bại. Bán kính lớn nhất có thể, $\lfloor (d - 1)/2 \rfloor$, là **bán kính giải mã duy nhất** của $C$.
:::

::: lean def:bwd-bounded-distance
:::

Hai từ mã cách $y$ không quá $t$ sẽ cách nhau không quá $2t < d$, nên có nhiều nhất một từ mã như vậy. Với một mã Reed-Solomon, ta có $d = n - k + 1$. Từ đây trở đi, $t = \lfloor (n - k)/2 \rfloor$ là bán kính giải mã duy nhất của nó, và $w = d(y, c)$ là số lỗi. Ta không biết $w$, nhưng trong các định lý ta giả thiết $w \le t$.

Phép giải mã theo từ mã gần nhất (@def:chan-nearest) thì khác. Nó tìm một từ mã gần nhất ở khoảng cách bất kỳ. Phép giải mã khoảng cách giới hạn bỏ cuộc khi $y$ không nằm trong quả cầu bán kính $t$ nào quanh một từ mã.

::: example ex:bwd-balls (Các quả cầu phủ được bao nhiêu)
Với $\operatorname{RS}_{16}[15, 11]$, ta có $t = 2$. Một quả cầu bán kính 2 có $1 + 15 \cdot 15 + \binom{15}{2} 15^2 = 23851$ từ, và các quả cầu quanh các từ mã rời nhau. Vậy chúng phủ một phần $16^{11} \cdot 23851 / 16^{15} \approx 0.364$ của tập mọi từ. Với các từ còn lại, bộ giải mã báo thất bại. Với $\operatorname{RS}_{256}[255, 223]$, thương tương ứng chỉ vào khoảng $2.6 \cdot 10^{-14}$. Vậy một từ ngẫu nhiên gần như chắc chắn dẫn tới thất bại, và bên nhận biết được rằng từ đó hỏng.
:::

::: check chk:bwd-opening
1. Tìm $t$ với $\operatorname{RS}_{16}[15, 5]$ và với $\operatorname{RS}_{16}[15, 6]$.
2. Bộ giải mã làm gì khi $t = 0$?
3. Với mã nhị phân nào có $d = 3$ của Chương 3 thì phép giải mã khoảng cách giới hạn với $t = 1$ không bao giờ báo thất bại?
:::
