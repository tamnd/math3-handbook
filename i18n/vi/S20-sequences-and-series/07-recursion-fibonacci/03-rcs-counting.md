---
title: "Cầu thang, viên gạch lát và nhịp điệu"
source: content/S20-sequences-and-series/07-recursion-fibonacci/03-rcs-counting.md
source_hash: "7a0212be"
translator: agent
reviewed_by: ""
---

Các số Fibonacci không chỉ đếm thỏ. Chúng còn đếm số cách xây một vật từ các phần có kích thước 1 và kích thước 2. Phương pháp lần nào cũng như nhau: nhìn vào phần đầu tiên, và dùng các số đếm cho những vật nhỏ hơn.

## Leo cầu thang

Một cầu thang có $n$ bậc. Bạn leo lên bằng những bước dài một bậc hoặc hai bậc. Có bao nhiêu cách leo cầu thang? Gọi $c_n$ là số cách. Với $n = 4$, @fig:rcs-stairs cho thấy cả năm cách.

::: figure fig:rcs-stairs {fig=s20-rcs-stairs width=0.95}
Năm cách leo bốn bậc với các bước dài 1 và 2: 1+1+1+1, 1+1+2, 1+2+1, 2+1+1 và 2+2. Các cung cho thấy các bước.
:::

::: proposition prop:rcs-stairs (Bước một bậc và bước hai bậc)
Số cách leo $n$ bậc với các bước dài 1 và 2 là $c_n = F_{n+1}$.
:::

::: proof
Một bậc có một cách, nên $c_1 = 1$. Hai bậc có hai cách, 1+1 và 2, nên $c_2 = 2$. Bây giờ lấy $n + 2$ bậc và nhìn vào bước đầu tiên. Nếu bước đó dài 1, thì còn lại $n + 1$ bậc, và có $c_{n+1}$ cách leo chúng. Nếu bước đó dài 2, thì còn lại $n$ bậc, với $c_n$ cách. Mỗi cách có đúng một bước đầu tiên, nên $c_{n+2} = c_{n+1} + c_n$. Dãy số $(F_{n+1})$ bắt đầu bằng $F_2 = 1$ và $F_3 = 2$ và tuân theo cùng quy tắc. Theo @prop:rcs-two-start, $c_n = F_{n+1}$ với mọi $n$.
:::

Vậy một cầu thang 10 bậc có $F_{11} = 89$ cách leo, và một cầu thang 20 bậc có $F_{21} = 10\,946$ cách leo.

::: pitfall pit:rcs-order (Thứ tự có ý nghĩa)
Hai cách leo 1+2 và 2+1 là hai cách khác nhau, vì các bước đến theo thứ tự khác nhau. Nếu bạn chỉ đếm có bao nhiêu bước của mỗi độ dài, bạn sẽ được một đáp số khác. Với bốn bậc có ba lựa chọn như vậy (bốn bước 1, hai bước 1 và một bước 2, hai bước 2), chứ không phải năm.
:::

## Ô vuông và quân domino

Cùng số đếm đó xuất hiện trong một bài toán lát. Một dải cao 1 đơn vị và dài $n$ đơn vị. Bạn phủ nó bằng các ô vuông kích thước $1 \times 1$ và các quân domino kích thước $1 \times 2$, không có khe hở và không chồng lên nhau. Mỗi cách lát, đọc từ trái sang phải, là một cách leo $n$ bậc: một ô vuông là một bước dài 1 và một quân domino là một bước dài 2. Vậy dải có $F_{n+1}$ cách lát. @fig:rcs-tilings cho thấy tám cách lát một dải dài 5.

::: figure fig:rcs-tilings {fig=s20-rcs-tilings width=0.65}
$F_6 = 8$ cách lát một dải $1 \times 5$ bằng ô vuông và quân domino. Năm cách bên trái bắt đầu bằng một ô vuông, và ba cách bên phải bắt đầu bằng một quân domino.
:::

Các cách lát giúp ta dễ thấy một số đẳng thức. Cắt một dải dài $m + n$ tại điểm $m$. Hoặc vết cắt đi giữa hai viên gạch, hoặc nó đi qua giữa một quân domino, như trong @fig:rcs-split.

::: figure fig:rcs-split {fig=s20-rcs-split width=0.9}
Một dải dài $m + n$, ở đây với $m = 4$ và $n = 3$. Bên trái: vết cắt tại $m$ nằm giữa hai viên gạch. Bên phải: một quân domino phủ các ô $m$ và $m + 1$.
:::

Trong trường hợp thứ nhất, cách lát là một cách lát dài $m$ tiếp theo là một cách lát dài $n$. Có $F_{m+1} F_{n+1}$ cách như vậy. Trong trường hợp thứ hai, một quân domino phủ các ô $m$ và $m + 1$, với một cách lát dài $m - 1$ đứng trước nó và một cách lát dài $n - 1$ đứng sau nó. Có $F_m F_n$ cách như vậy. Tất cả các cách lát dài $m + n$ có số lượng là $F_{m+n+1}$, nên
$$ F_{m+n+1} = F_{m+1} F_{n+1} + F_m F_n. $$

::: example ex:rcs-split (Kiểm tra vết cắt)
Lấy $m = 4$ và $n = 3$. Vế trái là $F_8 = 21$. Vế phải là $F_5 F_4 + F_4 F_3 = 5 \cdot 3 + 3 \cdot 2 = 15 + 6 = 21$. Lấy $m = n = 5$: khi đó $F_{11} = 89$ và $F_6^2 + F_5^2 = 64 + 25 = 89$.
:::

Với $m = n$, đẳng thức nói rằng $F_{2n+1} = F_{n+1}^2 + F_n^2$. Vậy tổng các bình phương của hai số Fibonacci kề nhau lại là một số Fibonacci.

## Âm tiết dài và âm tiết ngắn

Các nhà thơ ở Ấn Độ đã đếm những mẫu này từ rất lâu trước Leonardo. Trong thơ tiếng Phạn, một âm tiết ngắn chiếm một phách và một âm tiết dài chiếm hai phách. Có bao nhiêu nhịp điệu lấp đầy một dòng thơ $n$ phách? Đây lại là số đếm của cầu thang, nên đáp số là $F_{n+1}$. Các học giả Virahanka (giữa năm 600 và năm 800), Gopala (trước năm 1135) và Hemacandra (khoảng năm 1150) đã đưa ra quy tắc rằng mỗi số đếm là tổng của hai số đếm đứng trước nó [@singh1985]. Các số mà ta gọi là số Fibonacci cổ hơn cuốn sách của Leonardo rất nhiều.

::: check chk:rcs-counting
1. Có bao nhiêu cách leo 6 bậc với các bước dài 1 và 2?
2. Liệt kê ba cách lát một dải $1 \times 3$ bằng ô vuông và quân domino.
3. Dùng đẳng thức vết cắt với $m = 6$ và $n = 4$ để tính $F_{11}$ từ các số Fibonacci nhỏ hơn.
4. Trong một cầu thang 7 bậc, có bao nhiêu cách leo dùng đúng hai bước dài 2?
:::
