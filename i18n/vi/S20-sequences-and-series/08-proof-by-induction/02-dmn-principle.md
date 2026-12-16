---
title: "Nguyên lý domino"
source: content/S20-sequences-and-series/08-proof-by-induction/02-dmn-principle.md
source_hash: "811c67ac"
translator: agent
reviewed_by: ""
---

Hãy dựng các quân domino thành một hàng dài. Khi nào mọi quân domino đều đổ? Hai điều là đủ. Quân đầu tiên đổ. Và các quân đứng gần nhau đến mức mỗi quân đang đổ làm đổ quân tiếp theo. Khi đó quân thứ nhất làm đổ quân thứ hai, quân thứ hai làm đổ quân thứ ba, và cứ thế, không bao giờ dừng. Phương pháp của mục này biến hình ảnh đó thành một chứng minh.

## Hai điều kiện

@fig:dmn-dominoes cho thấy riêng từng điều kiện. Ở hình (a), quân đầu tiên đổ, nhưng hàng có một khoảng trống, và sự đổ dừng lại ở khoảng trống. Ở hình (b), không có khoảng trống, nhưng không ai đẩy quân đầu tiên, và không quân nào đổ. Chỉ khi có cả hai điều kiện thì cả hàng mới đổ.

::: figure fig:dmn-dominoes {fig=s20-dmn-dominoes width=1}
(a) Quân đầu tiên đổ, nhưng khoảng trống sau quân thứ tư làm sự đổ dừng lại. (b) Các quân đứng gần nhau, nhưng không ai đẩy quân đầu tiên. (c) Quân đầu tiên đổ và mỗi quân làm đổ quân tiếp theo, nên tất cả đều đổ.
:::

Bây giờ gọi $P(n)$ là một mệnh đề về một số tự nhiên $n$, chẳng hạn “$1 + 3 + \dots + (2n - 1) = n^2$”. Với mỗi $n$, mệnh đề đúng hoặc sai. Hãy hình dung $P(1), P(2), P(3), \dots$ là một hàng quân domino, và “$P(n)$ đúng” là “quân domino $n$ đổ”.

::: theorem thm:dmn-principle (Nguyên lý quy nạp)
Cho $P(n)$ là một mệnh đề với mỗi số tự nhiên $n \ge 1$. Giả sử rằng

1. $P(1)$ đúng, và
2. với mọi $n \ge 1$, nếu $P(n)$ đúng thì $P(n + 1)$ đúng.

Khi đó $P(n)$ đúng với mọi số tự nhiên $n \ge 1$.
:::

::: proof
Giả sử $P(n)$ sai với một $n \ge 1$ nào đó. Trong các số tự nhiên làm cho $P$ sai, có một số nhỏ nhất; gọi số đó là $m$. Theo điều kiện 1, $P(1)$ đúng, nên $m \ne 1$ và $m \ge 2$. Khi đó $m - 1 \ge 1$, và $P(m - 1)$ đúng, vì $m - 1$ nhỏ hơn số nhỏ nhất làm mệnh đề sai. Theo điều kiện 2 với $n = m - 1$, mệnh đề $P(m)$ đúng. Điều này mâu thuẫn với cách chọn $m$. Vậy không có số nào làm mệnh đề sai, và $P(n)$ đúng với mọi $n \ge 1$.
:::

Chứng minh dùng một sự kiện về các số tự nhiên: mọi tập khác rỗng các số tự nhiên đều có một phần tử nhỏ nhất. Một tập các số nguyên âm hoặc các phân số có thể không có phần tử nhỏ nhất, và chứng minh không dùng được ở đó. Trong F1, nguyên lý này và sự kiện trên được nghiên cứu như hai dạng của cùng một tính chất của các số tự nhiên.

@fig:dmn-chain cho thấy nguyên lý dưới dạng một chuỗi. Điều kiện 1 cho mắt xích đầu tiên. Điều kiện 2 cho mọi mũi tên. Để đến được $P(100)$, hãy đi theo 99 mũi tên từ $P(1)$. Định lý thay 99 bước này, và mọi chuỗi khác, bằng một lập luận duy nhất.

::: figure fig:dmn-chain {fig=s20-dmn-chain width=1}
Chuỗi các mệnh đề $P(1) \Rightarrow P(2) \Rightarrow P(3) \Rightarrow \cdots$. Bước cơ sở làm cho $P(1)$ đúng. Bước quy nạp cho mỗi mũi tên, nên tính đúng truyền dọc theo cả chuỗi.
:::

## Các từ ngữ của một chứng minh quy nạp

::: definition def:dmn-induction (Chứng minh quy nạp)
Một **chứng minh quy nạp** của “$P(n)$ với mọi $n \ge 1$” có hai phần.

- **Bước cơ sở**: một chứng minh rằng $P(1)$ đúng.
- **Bước quy nạp**: một chứng minh rằng $P(n)$ kéo theo $P(n + 1)$, với một $n \ge 1$ tùy ý. Trong chứng minh này ta giả sử $P(n)$; giả sử này là **giả thiết quy nạp**.

Khi đó @thm:dmn-principle cho $P(n)$ với mọi $n \ge 1$.
:::

Cái tên có một lịch sử. Nó đến từ từ tiếng Anh “induction”, có nghĩa là một quy tắc tổng quát được tìm ra từ các ví dụ. Nhưng một chứng minh quy nạp không phải là một phỏng đoán từ các ví dụ. Đó là một chứng minh đầy đủ, và các ví dụ không đóng vai trò gì trong đó. Phần ghi chú ở cuối chương cho biết cái tên này từ đâu mà có.

## Tổng Gauss lần thứ ba

Chương 3 đã chứng minh $1 + 2 + \dots + n = \frac{n(n + 1)}{2}$ bằng hai hàng (@thm:gau-sum), và Chương 6 đã chứng minh nó bằng một tổng thu gọn. Đây là chứng minh thứ ba.

::: theorem thm:dmn-gauss (Tổng Gauss bằng quy nạp)
Với mọi số tự nhiên $n \ge 1$,
$$ 1 + 2 + \dots + n = \frac{n(n + 1)}{2}. $$
:::

::: proof
Gọi $P(n)$ là mệnh đề của định lý.

Bước cơ sở. Với $n = 1$, vế trái là 1 và vế phải là $\frac{1 \cdot 2}{2} = 1$. Vậy $P(1)$ đúng.

Bước quy nạp. Cho $n \ge 1$ và giả sử $P(n)$, tức là $1 + 2 + \dots + n = \frac{n(n + 1)}{2}$. Ta phải chứng minh $P(n + 1)$, tức là $1 + 2 + \dots + n + (n + 1) = \frac{(n + 1)(n + 2)}{2}$. Tổng đến $n + 1$ là tổng đến $n$, cộng với số hạng cuối $n + 1$. Theo giả thiết quy nạp,
$$ 1 + 2 + \dots + n + (n + 1) = \frac{n(n + 1)}{2} + (n + 1) = \frac{n(n + 1) + 2(n + 1)}{2} = \frac{(n + 1)(n + 2)}{2}. $$
Đó là $P(n + 1)$. Theo @thm:dmn-principle, $P(n)$ đúng với mọi $n \ge 1$.
:::

@fig:dmn-gauss-step cho thấy bước quy nạp bằng các ô vuông. Một hình bậc thang gồm $1 + 2 + \dots + n$ ô vuông, thêm một cột gồm $n + 1$ ô vuông, là hình bậc thang ứng với $n + 1$. Công thức phải tăng thêm đúng cột đó: từ $\frac{n(n + 1)}{2}$ đến $\frac{(n + 1)(n + 2)}{2}$ là một mức tăng $\frac{(n + 1)(n + 2 - n)}{2} = n + 1$.

::: figure fig:dmn-gauss-step {fig=s20-dmn-gauss-step width=0.42}
Bước quy nạp cho tổng Gauss với $n = 5$. Hình bậc thang gồm $1 + 2 + 3 + 4 + 5 = 15$ ô vuông là giả thiết quy nạp. Một cột mới gồm $6$ ô vuông, màu đậm, tạo nên hình bậc thang gồm $1 + 2 + \dots + 6 = 21$ ô vuông.
:::

## Cách viết bước quy nạp

Bước quy nạp là chứng minh của một mệnh đề dạng “nếu, thì”. Hãy viết theo thứ tự sau.

1. Gọi tên mệnh đề: “Gọi $P(n)$ là mệnh đề ...”.
2. Chứng minh bước cơ sở $P(1)$ bằng tính toán.
3. Viết “Giả sử $P(n)$ đúng với một $n \ge 1$ nào đó” và chép lại đầy đủ $P(n)$.
4. Viết “Ta phải chứng minh $P(n + 1)$” và chép lại đầy đủ $P(n + 1)$. Đặt $n + 1$ vào chỗ của mọi $n$.
5. Bắt đầu từ một vế của $P(n + 1)$, tìm $P(n)$ bên trong nó, và dùng giả thiết quy nạp ở đó. Sau đó tính toán cho đến khi đạt được vế kia.
6. Kết thúc bằng “Theo quy nạp, $P(n)$ đúng với mọi $n \ge 1$.”

Bước 4 là bước học sinh hay bỏ qua nhất. Khi mục tiêu đã nằm trên giấy, phép tính ở bước 5 có một hướng đi. Một chứng minh hai cột của S16 có cùng kế hoạch: các sự kiện đã cho, mục tiêu, và các lý do ở giữa.

::: pitfall pit:dmn-assume-target (Đừng giả sử điều bạn phải chứng minh)
Tom viết “Giả sử $P(n + 1)$” trong bước quy nạp, hoặc bạn ấy bắt đầu từ đẳng thức $P(n + 1)$ và biến đổi cả hai vế cho đến khi được $0 = 0$. Điều này giả sử luôn mục tiêu. Bước quy nạp chỉ giả sử $P(n)$, và kết thúc bằng $P(n + 1)$. Hãy bắt đầu từ một vế của $P(n + 1)$ và đi tới vế kia.
:::

::: check chk:dmn-principle
1. Trong nguyên lý quy nạp, hai điều kiện là gì?
2. Gọi $P(n)$ là “$2 + 4 + \dots + 2n = n(n + 1)$”. Viết đầy đủ $P(1)$, $P(n)$ và $P(n + 1)$.
3. Chứng minh $P(n)$ của câu 2 bằng quy nạp.
4. Một hàng 1000 quân domino có một khoảng trống giữa quân 500 và quân 501. Quân đầu tiên đổ. Những quân nào đổ?
:::
