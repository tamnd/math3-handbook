---
title: "Quy tắc bước và công thức"
source: content/S20-sequences-and-series/07-recursion-fibonacci/01-rcs-rules.md
source_hash: "a353629f"
translator: agent
reviewed_by: ""
---

Ở Chương 1, ta đã cho một dãy số bằng một công thức cho số hạng thứ $n$ của nó, chẳng hạn $a_n = n^2$. Với một công thức như vậy, ta có thể tính ngay số hạng thứ 100. Có một cách thứ hai để cho một dãy số: nói nó bắt đầu từ đâu, và nói cách tìm mỗi số hạng từ số hạng đứng trước. Một bảng tính làm việc theo cách này khi một cột được điền bằng một công thức tham chiếu tới ô ngay phía trên.

## Hai cách cho một dãy số

::: definition def:rcs-recursive (Công thức truy hồi)
Một **công thức truy hồi** cho một dãy số $(a_n)$ cho một hoặc vài số hạng đầu, và một quy tắc tính mỗi số hạng về sau từ các số hạng đứng trước nó. Một **công thức tường minh** cho số hạng $a_n$ trực tiếp từ chỉ số $n$.
:::

Quy tắc $a_1 = 5$, $a_{n+1} = a_n + 3$ là công thức truy hồi. Nó cho các số hạng 5, 8, 11, 14, và cứ thế, lần lượt từng số hạng. Để tìm $a_{100}$ bằng nó, trước hết ta phải tính 99 số hạng đứng trước. Công thức $a_n = 3n + 2$ là công thức tường minh. Nó cho cùng dãy số đó, và nó cho ngay $a_{100} = 302$.

::: example ex:rcs-known (Các dãy số cũ dưới dạng mới)
1. Một [[arithmetic-sequence]] với số hạng đầu $a$ và công sai $d$ có công thức truy hồi $a_1 = a$, $a_{n+1} = a_n + d$. Công thức tường minh của nó là $a_n = a + (n - 1)d$, theo @prop:ari-nth.
2. Một [[geometric-sequence]] với số hạng đầu $a$ và [[common-ratio|công bội]] $r$ có quy tắc $a_1 = a$, $a_{n+1} = r a_n$, và công thức tường minh $a_n = a r^{n-1}$.
3. Các giai thừa có quy tắc $1! = 1$, $(n + 1)! = (n + 1) \cdot n!$. Quy tắc này dùng cả chỉ số $n$ lẫn số hạng đứng trước. Công thức tường minh là tích $n! = 1 \cdot 2 \cdot 3 \cdots n$.
:::

Khi quy tắc là $a_{n+1} = f(a_n)$ với một hàm số $f$, mỗi bước chạy cỗ máy $f$ một lần. Vậy $a_2 = f(a_1)$, $a_3 = f(f(a_1))$, và nói chung $a_n$ là phép lặp $f^{n-1}(a_1)$ của S17 (@def:fcomp-iterate).

## Tháp Hà Nội

Ở @exr:dbl-hanoi của S18, ta đã gặp một câu đố với ba cọc và $n$ cái đĩa. Một nước đi chuyển đĩa trên cùng của một cọc sang một cọc khác, và không bao giờ được đặt một đĩa lên trên một đĩa nhỏ hơn. Gọi $M_n$ là số nước đi ít nhất để chuyển cả $n$ cái đĩa từ cọc thứ nhất sang cọc thứ ba.

@fig:rcs-hanoi cho thấy kế hoạch. Đĩa lớn nhất chỉ có thể di chuyển khi mọi đĩa khác nằm trên cùng một cọc khác. Vậy ta chuyển $n$ đĩa trên cùng sang cọc giữa, chuyển đĩa lớn nhất, rồi chuyển $n$ đĩa đó lên trên nó. Điều này cho quy tắc
$$ M_1 = 1, \qquad M_{n+1} = 2M_n + 1. $$
Các số hạng đầu là 1, 3, 7, 15, 31, 63. Mỗi số hạng nhỏ hơn một lũy thừa của 2 một đơn vị, và ta đoán công thức tường minh $M_n = 2^n - 1$.

::: figure fig:rcs-hanoi {fig=s20-rcs-hanoi width=0.85}
Kế hoạch với $n + 1$ cái đĩa. (a) Lúc bắt đầu. (b) Sau $M_n$ nước đi, $n$ đĩa trên cùng nằm ở cọc giữa. (c) Một nước đi chuyển đĩa lớn nhất sang cọc thứ ba. (d) Sau $M_n$ nước đi nữa, $n$ cái đĩa nằm trên đĩa lớn nhất.
:::

Một phỏng đoán từ sáu số hạng không phải là một chứng minh. Nhưng ở đây ta có thể chứng minh phỏng đoán bằng một sự kiện tổng quát về các công thức truy hồi.

::: proposition prop:rcs-same-start (Cùng điểm bắt đầu và cùng quy tắc)
Cho một quy tắc tính số hạng có chỉ số $n + 1$ từ $n$ và số hạng có chỉ số $n$. Nếu hai dãy số $(a_n)$ và $(b_n)$ đều tuân theo quy tắc này, và $a_1 = b_1$, thì $a_n = b_n$ với mọi $n \ge 1$.
:::

::: proof
Giả sử $a_n = b_n$ với một chỉ số $n$ nào đó. Quy tắc tính $a_{n+1}$ từ $n$ và $a_n$, và nó tính $b_{n+1}$ từ $n$ và $b_n$. Các đầu vào như nhau, nên $a_{n+1} = b_{n+1}$. Vậy đẳng thức truyền từ mỗi chỉ số sang chỉ số tiếp theo. Nó đúng với $n = 1$, nên nó đúng với $n = 2$, rồi với $n = 3$, và theo cách này với mọi chỉ số. Chương 8 gọi kiểu lập luận này là một chứng minh quy nạp.
:::

Vậy để chứng minh một công thức tường minh, ta kiểm tra hai điều: công thức cho đúng số hạng đầu, và công thức tuân theo quy tắc.

::: example ex:rcs-hanoi-proof (Công thức cho tháp)
Cho $b_n = 2^n - 1$. Khi đó $b_1 = 1 = M_1$. Và với mọi $n$,
$$ 2b_n + 1 = 2(2^n - 1) + 1 = 2^{n+1} - 1 = b_{n+1}, $$
nên $(b_n)$ tuân theo quy tắc $b_{n+1} = 2b_n + 1$. Theo @prop:rcs-same-start, $M_n = 2^n - 1$ với mọi $n$. Câu đố với 10 cái đĩa cần $2^{10} - 1 = 1023$ nước đi. Số $2^n - 1$ cũng là [[geometric-sum]] $1 + 2 + 4 + \dots + 2^{n-1}$ của Chương 5.
:::

::: pitfall pit:rcs-no-start (Một quy tắc cần điểm bắt đầu của nó)
Quy tắc $a_{n+1} = 2a_n + 1$ không có số hạng đầu thì không xác định một dãy số. Từ $a_1 = 1$, nó cho 1, 3, 7, 15, 31, nhưng từ $a_1 = 2$, nó cho 2, 5, 11, 23, 47. Một công thức truy hồi luôn đi kèm với số hạng đầu của nó, và một công thức tường minh phải khớp với số hạng đó.
:::

## Các quy tắc dạng $a_{n+1} = r a_n + c$

Quy tắc của tháp là một trường hợp của quy tắc $a_{n+1} = r a_n + c$, với các số cố định $r$ và $c$. Mỗi bước chạy hàm số bậc nhất $f(x) = rx + c$. Với $r \ne 1$, @thm:fcomp-linear-iterate của S17 cho các phép lặp của $f$ quanh [[fixed-point-of-function|điểm bất động]] $p = \frac{c}{1 - r}$ của nó. Trong ngôn ngữ của dãy số, định lý đó nói như sau.

::: proposition prop:rcs-linear (Quy tắc $a_{n+1} = r a_n + c$)
Cho $r \ne 1$, cho $p = \frac{c}{1 - r}$, và cho $a_{n+1} = r a_n + c$ với mọi $n \ge 1$. Khi đó
$$ a_n = p + r^{n-1}(a_1 - p) \quad \text{với mọi } n \ge 1. $$
:::

::: proof
Cho $b_n = p + r^{n-1}(a_1 - p)$. Khi đó $b_1 = p + (a_1 - p) = a_1$. Vì $p = \frac{c}{1 - r}$ nên $p - rp = c$, do đó $rp + c = p$. Suy ra
$$ r b_n + c = rp + c + r^n(a_1 - p) = p + r^n (a_1 - p) = b_{n+1}. $$
Vậy $(b_n)$ có cùng điểm bắt đầu và cùng quy tắc với $(a_n)$, và $a_n = b_n$ theo @prop:rcs-same-start.
:::

Với tháp, $r = 2$ và $c = 1$, nên $p = -1$ và lại có $M_n = -1 + 2^{n-1}(1 + 1) = 2^n - 1$. Dư nợ của một khoản vay trong @prop:cmpd-loan của S18 tuân theo một quy tắc cùng dạng.

::: example ex:rcs-pond (Cá trong ao)
Một cái ao có 500 kg cá. Mỗi năm người đánh cá lấy đi 20 % lượng cá, rồi cá con bổ sung thêm 300 kg. Gọi $a_n$ là khối lượng cá tính bằng kg ở đầu năm thứ $n$. Khi đó $a_1 = 500$ và $a_{n+1} = 0.8 a_n + 300$. Ở đây $p = \frac{300}{0.2} = 1500$, nên
$$ a_n = 1500 - 1000 \cdot 0.8^{n-1}. $$
Các khối lượng là 500, 700, 860, 988, và cứ thế. Vì $0.8^{n-1}$ ngày càng nhỏ, khối lượng tiến ngày càng gần 1500 kg, nhưng luôn nhỏ hơn 1500 kg (@fig:rcs-pond). Một cái ao có 1500 kg cá thì giữ nguyên 1500 kg: người đánh cá lấy đi 300 kg, và cá con bổ sung 300 kg.
:::

::: figure fig:rcs-pond {fig=s20-rcs-pond width=0.7}
Các khối lượng $a_n = 1500 - 1000 \cdot 0.8^{n-1}$ của @ex:rcs-pond với $n = 1$ đến 15, biểu diễn bằng các chấm. Chúng tăng dần về phía điểm bất động 1500 (đường nét đứt), và mỗi khoảng cách tới đường đó bằng 0,8 lần khoảng cách trước.
:::

::: check chk:rcs-rules
1. Viết năm số hạng đầu của dãy số có $a_1 = 2$ và $a_{n+1} = 3a_n - 2$.
2. Cho một công thức truy hồi và một công thức tường minh của dãy số 7, 11, 15, 19, và cứ thế.
3. Dùng @prop:rcs-same-start để chứng minh rằng dãy số của câu 1 là $a_n = 3^{n-1} + 1$.
4. Một quy tắc là $a_{n+1} = 0.5 a_n + 6$. Tìm điểm bất động $p$, và công thức tường minh với $a_1 = 20$.
:::
