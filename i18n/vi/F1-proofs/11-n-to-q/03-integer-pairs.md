---
title: Số nguyên là một tập thương
source: content/F1-proofs/11-n-to-q/03-integer-pairs.md
source_hash: "8bd6633d"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{N}$, phương trình $x + 5 = 2$ không có nghiệm. Chương 6 đã xây dựng các số nguyên để sửa điều này (@def:int-pair): một cặp $(a, b)$ các số tự nhiên đại diện cho hiệu $a - b$, và $(a, b) \sim (c, d)$ nghĩa là $a + d = b + c$. Các số nguyên là các lớp, và $\mathbb{Z}$ là tập thương $(\mathbb{N} \times \mathbb{N})/{\sim}$. Chương 6 đã chứng minh rằng phép cộng
$$ [(a, b)] + [(c, d)] = [(a + c, b + d)] $$
xác định tốt, và rằng các lớp $[(m, 0)]$ tạo thành một bản sao của $\mathbb{N}$ (@prop:int-from-pairs). Các chứng minh ở đó dùng các quy tắc của phép cộng và luật giản ước trong $\mathbb{N}$, và giờ đây @sec:nat-arithmetic đã chứng minh các quy tắc này từ các tiên đề. Mục này thêm số đối, phép nhân và thứ tự, và phát biểu các quy tắc của $\mathbb{Z}$.

## Số đối

Định nghĩa $-[(a, b)] = [(b, a)]$. Quy tắc này xác định tốt: nếu $a + b' = b + a'$ thì $b + a' = a + b'$, tức là $(b, a) \sim (b', a')$. Và
$$ [(a, b)] + [(b, a)] = [(a + b, a + b)] = [(0, 0)] , $$
là lớp của 0. Vậy mỗi số nguyên $x$ có một số đối $-x$ với $x + (-x) = 0$. Bây giờ mỗi phương trình $x + y = w$ trong $\mathbb{Z}$ có nghiệm $x = w + (-y)$, và ta viết $w - y$ thay cho $w + (-y)$. Trong $\mathbb{Z}$, phép trừ luôn thực hiện được. Phương trình $x + 5 = 2$ có nghiệm $x = [(2, 5)] = [(0, 3)]$, tức là $-3$.

## Phép nhân

Tích $[(a, b)] \cdot [(c, d)]$ nên là gì? Nếu các cặp đại diện cho $a - b$ và $c - d$ thì đại số phổ thông cho
$$ (a - b)(c - d) = (ac + bd) - (ad + bc) , $$
và vế phải không có dấu trừ nào bên trong các dấu ngoặc. Điều này gợi ý định nghĩa
$$ [(a, b)] \cdot [(c, d)] = [(ac + bd, ad + bc)] . $$ {#eq:nq-int-mul}
Phép tính đại số ở trên chỉ là một chỉ dẫn: ta không thể dùng nó làm chứng minh, vì khi ta đưa ra định nghĩa thì các số nguyên chưa tồn tại. Điều ta phải chứng minh là quy tắc này xác định tốt.

::: proposition prop:nq-int-mul (Phép nhân số nguyên xác định tốt)
Nếu $(a, b) \sim (a', b')$ và $(c, d) \sim (c', d')$ thì
$$ (ac + bd, ad + bc) \sim (a'c' + b'd', a'd' + b'c') . $$
:::

::: proof
Ta thay từng cặp một. Trước hết, cho $(a, b) \sim (a', b')$, tức là $a + b' = a' + b$. Gọi số này là $t$. Ta phải chứng minh
$$ (ac + bd) + (a'd + b'c) = (ad + bc) + (a'c + b'd) . $$
Gom các số hạng chứa $c$ và các số hạng chứa $d$. Vế trái là $(a + b')c + (a' + b)d = tc + td$. Vế phải là $(a + b')d + (a' + b)c = td + tc$. Vậy hai vế bằng nhau. Công thức @eq:nq-int-mul không thay đổi khi ta đổi chỗ hai cặp, vì phép nhân trong $\mathbb{N}$ có tính giao hoán. Vậy cùng lập luận đó thay được cặp thứ hai. Thực hiện lần lượt hai lần thay, ta được khẳng định, theo tính bắc cầu.
:::

::: lean prop:nq-int-mul
:::

Bây giờ ta tính toán được với các dấu. Với $2 = [(2, 0)]$, $-2 = [(0, 2)]$ và $-3 = [(0, 3)]$:
$$ 2 \cdot (-3) = [(2 \cdot 0 + 0 \cdot 3, \; 2 \cdot 3 + 0 \cdot 0)] = [(0, 6)] = -6, \qquad (-2) \cdot (-3) = [(0 \cdot 0 + 2 \cdot 3, \; 0 \cdot 3 + 2 \cdot 0)] = [(6, 0)] = 6 . $$
Âm nhân âm thành dương vì tích của hai thành phần thứ hai, $2 \cdot 3$, rơi vào thành phần thứ nhất của kết quả. Đó không phải là một quy tắc thêm vào. Nó suy ra từ định nghĩa, và định nghĩa này là định nghĩa duy nhất giữ được luật phân phối (@exr:nq-minus-times-minus).

## Thứ tự

Với các số nguyên, $[(a, b)] \leq [(c, d)]$ nghĩa là $a + d \leq b + c$ trong $\mathbb{N}$. Ý tưởng là $a - b \leq c - d$, với các dấu trừ được chuyển vế. @exr:nq-int-order yêu cầu bạn chứng minh rằng quan hệ này xác định tốt. Trên bản sao của $\mathbb{N}$, nó là thứ tự cũ: $[(m, 0)] \leq [(n, 0)]$ nghĩa là $m + 0 \leq 0 + n$, tức là $m \leq n$.

::: proposition prop:nq-int-rules (Các quy tắc của ℤ)
Đặt $0 = [(0, 0)]$ và $1 = [(1, 0)]$. Với mọi số nguyên $x, y, w$:

1. $x + y = y + x$, $(x + y) + w = x + (y + w)$, $x + 0 = x$, và $x + (-x) = 0$;
2. $xy = yx$, $(xy)w = x(yw)$, $x \cdot 1 = x$, và $x(y + w) = xy + xw$;
3. $0 \neq 1$, và nếu $xy = 0$ thì $x = 0$ hoặc $y = 0$;
4. $\leq$ là một thứ tự toàn phần; nếu $x \leq y$ thì $x + w \leq y + w$; và nếu $0 \leq x$ và $0 \leq y$ thì $0 \leq xy$;
5. ánh xạ $\mathbb{N} \to \mathbb{Z}$, $m \mapsto [(m, 0)]$, là đơn ánh, và nó giữ nguyên tổng, tích và thứ tự.
:::

::: proof
Mỗi quy tắc trở thành một quy tắc của $\mathbb{N}$ khi ta viết các số nguyên dưới dạng các lớp của các cặp. Ta chứng minh ba quy tắc, và các quy tắc còn lại làm theo cùng cách.

Tính giao hoán của phép nhân: $[(c, d)] \cdot [(a, b)] = [(ca + db, cb + da)]$, và đây là $[(ac + bd, ad + bc)]$ theo tính giao hoán của $+$ và $\cdot$ trong $\mathbb{N}$.

Không có ước của không: theo phần 1 của @prop:int-from-pairs, mỗi số nguyên là $[(m, 0)]$ hoặc $[(0, m)]$ với $m \in \mathbb{N}$. Theo @eq:nq-int-mul, tích của hai lớp như vậy là $[(mn, 0)]$ hoặc $[(0, mn)]$. Nó bằng 0 chỉ khi $mn = 0$, và khi đó $m = 0$ hoặc $n = 0$ theo @prop:nq-mul-rules.

Ảnh của một tích: $[(m, 0)] \cdot [(n, 0)] = [(mn + 0, m \cdot 0 + 0 \cdot n)] = [(mn, 0)]$.
:::

::: lean prop:nq-int-rules
:::

Một tập có một phép cộng và một phép nhân tuân theo phần 1 và phần 2 là một vành giao hoán. Phần 3 làm cho $\mathbb{Z}$ là một miền nguyên, và A1 nghiên cứu những cấu trúc như vậy. Từ đây trở đi, ta đồng nhất số tự nhiên $m$ với số nguyên $[(m, 0)]$, như phần 5 cho phép. Ta viết các số nguyên là $\dots, -2, -1, 0, 1, 2, \dots$ và quên các cặp đi.

::: check chk:nq-int
1. Tính $[(1, 4)] \cdot [(5, 2)]$ bằng @eq:nq-int-mul. Đó là số nguyên nào?
2. Chứng minh rằng $-(-x) = x$ với mỗi số nguyên $x$.
3. Vì sao định nghĩa của $[(a, b)] \leq [(c, d)]$ dùng $a + d \leq b + c$, chứ không dùng $a \leq c$? Hãy tìm hai cặp cho thấy vấn đề của $a \leq c$.
:::
