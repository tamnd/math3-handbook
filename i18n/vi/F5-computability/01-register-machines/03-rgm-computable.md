---
title: Hàm bộ phận và hàm tính được
source: content/F5-computability/01-register-machines/03-rgm-computable.md
source_hash: "e4a4a1ca"
translator: agent
reviewed_by: ""
---

Một chương trình biến một đầu vào thành một đầu ra khi lần chạy của nó dừng, và thành không gì cả khi nó chạy mãi. Vậy đối tượng tự nhiên mà một chương trình tính là một hàm có thể không xác định tại một số đầu vào. Mục này đặt tên cho các hàm như vậy, định nghĩa khi nào một chương trình tính một hàm như vậy, và viết các chương trình cho số học ở trường phổ thông.

## Hàm bộ phận

::: definition def:rgm-partial-function (Hàm bộ phận)
Cho $A$ và $B$ là các tập. Một **hàm bộ phận** $f$ từ $A$ tới $B$, viết là $f \colon A \rightharpoonup B$, là một hàm từ một tập con $\operatorname{dom} f$ của $A$ tới $B$. Tập $\operatorname{dom} f$ là *miền xác định* của $f$. Với $a \in A$, ta viết $f(a) \downarrow$, và nói rằng $f(a)$ *xác định*, khi $a \in \operatorname{dom} f$, và $f(a) \uparrow$, và nói rằng $f(a)$ *không xác định*, trong trường hợp ngược lại. Hàm bộ phận là *toàn phần* khi $\operatorname{dom} f = A$.
:::

::: lean def:rgm-partial-function
:::

Một hàm toàn phần là một hàm theo nghĩa của F1, và mọi hàm đều là một hàm bộ phận. Hàm rỗng, với miền xác định rỗng, cũng là một hàm bộ phận. Với hai biểu thức được dựng từ các hàm bộ phận, ta viết $e_1 \simeq e_2$ khi hoặc cả hai đều không xác định, hoặc cả hai đều xác định và bằng nhau. Vậy $f \simeq g$ có nghĩa là $f$ và $g$ có cùng miền xác định và trùng nhau trên đó. Một hàm hợp như $f(g(a))$ xác định khi $g(a)$ xác định và $f$ xác định tại $g(a)$. Ngược lại, nó không xác định.

## Hàm tính được

Mỗi chương trình, với $k$ được chọn là số các đầu vào, cho một hàm bộ phận.

::: definition def:rgm-computable (Hàm tính được)
Cho $P$ là một chương trình và $k \ge 0$. Hàm bộ phận $\varphi^{(k)}_P \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ *được tính bởi* $P$ xác định tại $(x_1, \dots, x_k)$ khi lần chạy của $P$ trên đầu vào $x_1, \dots, x_k$ dừng. Giá trị của nó tại đó là số trong $R_0$ khi kết thúc lần chạy.

Một hàm bộ phận $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ là một **hàm tính được** khi $f = \varphi^{(k)}_P$ với một chương trình $P$ nào đó. Khi đó ta nói rằng $P$ *tính* $f$.
:::

::: lean def:rgm-computable
:::

Vậy $P$ tính $f$ khi hai điều sau đúng với mọi đầu vào $x$: lần chạy trên $x$ dừng đúng khi $f(x)$ xác định, và khi nó dừng, $R_0$ chứa $f(x)$. Một hàm toàn phần là tính được khi có một chương trình dừng trên mọi đầu vào với giá trị đúng. Các hàm tính được cũng được gọi là các hàm bộ phận tính được, và một số sách gọi chúng là các hàm đệ quy bộ phận, vì một lý do mà Chương 4 giải thích. Ta viết $\varphi_P$ thay cho $\varphi^{(k)}_P$ khi $k$ đã rõ.

Mỗi chương trình tính đúng một hàm bộ phận $k$ đối số với mỗi $k$, và nhiều chương trình tính cùng một hàm. Add của @eq:rgm-add tính $(x, y) \mapsto x + y$ theo @prop:rgm-add. Chương trình Loop tính hàm rỗng, với mọi $k$. Chương trình rỗng và chương trình $\mathrm{halt}$ tính hàm hằng $0$. Chương trình $\mathrm{inc}(0), \mathrm{halt}$ tính hàm hằng $1$.

## Phép nhân

Một tích $xy$ là $y$ được cộng $x$ lần. Chương trình Mult cộng $y$ vào $R_0$ một lần cho mỗi đơn vị của $x$. Để cộng $y$ mà vẫn giữ nó, chương trình chuyển $R_2$ sang cả $R_0$ và $R_3$, rồi chuyển $R_3$ trở lại $R_2$. Thanh ghi $4$ không bao giờ được tăng, nên $\mathrm{dec}(4, k)$ là “đi tới $k$”.

$$ \begin{array}{llcll} 1 & \mathrm{dec}(1, 9) & \quad & 6 & \mathrm{dec}(3, 1) \\ 2 & \mathrm{dec}(2, 6) & & 7 & \mathrm{inc}(2) \\ 3 & \mathrm{inc}(0) & & 8 & \mathrm{dec}(4, 6) \\ 4 & \mathrm{inc}(3) & & 9 & \mathrm{halt} \\ 5 & \mathrm{dec}(4, 2) & & & \end{array} $$ {#eq:rgm-mult}

Một danh sách lệnh có các bước nhảy thì khó đọc, và một lưu đồ vẽ cùng chương trình đó thành các hộp và mũi tên. @fig:rgm-flowchart là lưu đồ của Mult.

::: figure fig:rgm-flowchart {fig=f5-rgm-flowchart width=0.95}
Lưu đồ của Mult. Một hộp kiểm tra hỏi một thanh ghi có chứa $0$ hay không; mũi tên “sai” của nó trừ $1$ khỏi thanh ghi. Vòng lặp trong bên trái chuyển $R_2$ sang $R_0$ và $R_3$, vòng lặp trong bên phải chuyển $R_3$ trở lại $R_2$, và vòng lặp ngoài chạy một lần cho mỗi đơn vị của $R_1$. Các số nhỏ là các lệnh mà mỗi hộp đại diện.
:::

::: proposition prop:rgm-mult (Phép nhân) {lean="none: chứng minh theo dõi từng bước một lần chạy của chương trình, và chứng minh này dài"}
Trên mọi đầu vào $x, y$, chương trình Mult của @eq:rgm-mult dừng sau $x(7y + 3) + 1$ bước, với $xy$ trong $R_0$.
:::

::: proof
Ta chỉ ra rằng từ $(1; a, b, y, 0, 0)$ với $b > 0$, lần chạy tới $(1; a + y, b - 1, y, 0, 0)$ sau $7y + 3$ bước. Lệnh 1 trừ $1$ khỏi $R_1$, trong $1$ bước. Vòng lặp gồm các lệnh 2 đến 5 chạy $y$ lần, và mỗi vòng $4$ bước chuyển một đơn vị từ $R_2$ sang $R_0$ và sang $R_3$. Sau đó lệnh 2 thấy $R_2 = 0$ và nhảy tới 6, trong $1$ bước. Lúc này $R_0 = a + y$, $R_2 = 0$ và $R_3 = y$. Vòng lặp gồm các lệnh 6 đến 8 chạy $y$ lần, và mỗi vòng $3$ bước chuyển một đơn vị từ $R_3$ trở lại $R_2$. Sau đó lệnh 6 thấy $R_3 = 0$ và nhảy tới 1, trong $1$ bước. Tổng cộng là $1 + 4y + 1 + 3y + 1 = 7y + 3$.

Bằng quy nạp theo số vòng, lần chạy tới $(1; xy, 0, y, 0, 0)$ sau $x(7y + 3)$ bước. Sau đó lệnh 1 thấy $R_1 = 0$ và nhảy tới 9, là halt.
:::

Trên đầu vào $3, 4$, lần chạy mất $3 \cdot 31 + 1 = 94$ bước và cho $12$. Số bước tăng như $7xy$, nhanh hơn nhiều so với độ dài của các đầu vào viết trong hệ thập phân. Tốc độ không có vai trò gì trong chương này. Một chương trình tính một hàm là đủ tốt, dù nó chạy chậm đến đâu, và Chương 14 quay lại với tốc độ.

Cùng ý tưởng đó cho phép trừ cắt cụt, hàm $x \mathbin{\dot -} y$ bằng $x - y$ khi $x \ge y$ và bằng $0$ trong trường hợp ngược lại. Chương trình Monus của gói trước hết lấy một đơn vị từ $R_1$ cho mỗi đơn vị của $R_2$, rồi chuyển phần còn lại của $R_1$ sang $R_0$. Trên đầu vào $5, 2$, nó dừng sau $17$ bước với $3$.

## Phép chia có dư

Với $x \in \mathbb{N}$ và $y \ge 1$, phép chia có dư cho các số duy nhất $q, s \in \mathbb{N}$ với $x = qy + s$ và $s < y$. Chương trình Div đếm các đơn vị của $x$ theo các vòng gồm $y$ đơn vị. Trong mỗi vòng, nó chuyển từng đơn vị của $R_2$ sang $R_3$, và lấy một đơn vị từ $R_1$ cho mỗi đơn vị đó. Khi $R_2$ hết, một vòng hoàn tất: nó cộng $1$ vào $R_0$ và chuyển $R_3$ trở lại $R_2$. Khi $R_1$ hết trước, $R_3$ chứa các đơn vị của vòng cuối chưa hoàn tất, và đó là số dư.

$$ \begin{array}{llcll} 1 & \mathrm{dec}(2, 5) & \quad & 6 & \mathrm{dec}(3, 1) \\ 2 & \mathrm{dec}(1, 9) & & 7 & \mathrm{inc}(2) \\ 3 & \mathrm{inc}(3) & & 8 & \mathrm{dec}(4, 6) \\ 4 & \mathrm{dec}(4, 1) & & 9 & \mathrm{halt} \\ 5 & \mathrm{inc}(0) & & & \end{array} $$ {#eq:rgm-div}

::: proposition prop:rgm-div (Phép chia) {lean="none: chứng minh theo dõi từng bước một lần chạy của chương trình, và chứng minh này dài"}
Cho $x, y \in \mathbb{N}$. Nếu $y \ge 1$ thì lần chạy của Div của @eq:rgm-div trên $x, y$ dừng với thương $q$ của $x$ cho $y$ trong $R_0$ và số dư $s$ trong $R_3$. Nếu $y = 0$ thì lần chạy không bao giờ dừng. Vậy Div tính hàm bộ phận $(x, y) \mapsto \lfloor x / y \rfloor$, không xác định khi $y = 0$.
:::

::: proof
Cho $y \ge 1$. Ta khẳng định rằng mỗi lần lần chạy ở lệnh 1, có các số $q$ và $s$ với $s \le y$ và $qy + s \le x$, và các thanh ghi chứa
$$ R_0 = q, \quad R_1 = x - (qy + s), \quad R_2 = y - s, \quad R_3 = s, \quad R_4 = 0. $$
Lúc bắt đầu điều này đúng với $q = s = 0$. Giả sử nó đúng tại lệnh 1. Nếu $R_2 > 0$, tức là $s < y$, thì lệnh 1 trừ khỏi $R_2$. Nếu lúc này $R_1 > 0$ thì các lệnh 2 đến 4 trừ khỏi $R_1$, cộng vào $R_3$ và quay lại 1, và khẳng định đúng với $s + 1$ thay cho $s$. Nếu $R_1 = 0$ thì lệnh 2 nhảy tới halt. Nếu $R_2 = 0$, tức là $s = y$, thì lệnh 1 nhảy tới 5, lệnh này cộng $1$ vào $R_0$, và các lệnh 6 đến 8 chuyển $R_3$ trở lại $R_2$, rồi quay lại 1. Khẳng định đúng với $q + 1$ và $0$ thay cho $q$ và $s$.

Mỗi lần qua lệnh 2 làm giảm $R_1$, thanh ghi không thể xuống dưới $0$, nên lần chạy dừng. Nó dừng tại lệnh 2 với $R_1 = 0$, tức là $x = qy + s$, với $R_2 = y - s - 1$ sau phép trừ ở lệnh 1, nên $s < y$. Vậy $q$ là thương và $s$ là số dư, và chúng nằm trong $R_0$ và $R_3$.

Cho $y = 0$. Lúc bắt đầu $R_2 = R_3 = 0$, nên lệnh 1 nhảy tới 5, $R_0$ tăng thêm $1$, và lệnh 6 nhảy trở lại 1, với $R_2 = R_3 = 0$ một lần nữa. Lần chạy đi vòng qua ba lệnh này mãi mãi.
:::

@fig:rgm-division theo dõi các thanh ghi trên đầu vào $17, 5$. Lần chạy mất $124$ bước và kết thúc tại cấu hình $(9; 3, 0, 2, 2, 0)$, với $17 = 3 \cdot 5 + 2$. Phép thử `TestStatedRuns` của gói kiểm tra $125$ cấu hình của lần chạy này. Chương trình Rem của gói chạy Div rồi chuyển $R_3$ sang $R_0$, nên nó tính số dư $x \bmod y$; trên $17, 5$ nó dừng sau $138$ bước với $2$.

::: figure fig:rgm-division {fig=f5-rgm-division width=1.0}
Các thanh ghi của Div trên đầu vào $17, 5$, theo bước $t$. $R_1$ đếm ngược từ $17$. $R_2$ và $R_3$ chuyển qua lại số $5$: mỗi lần $R_2$ hết, $R_0$ tăng thêm $1$ và $R_3$ đổ trở lại vào $R_2$. Tại $t = 124$ lần chạy dừng với thương $3$ trong $R_0$ và số dư $2$ trong $R_3$.
:::

Lần chạy của Div trên $x, 0$ không bao giờ dừng, và nó cũng không bao giờ lặp lại một cấu hình, vì $R_0$ tăng thêm $1$ sau mỗi ba bước. Đây là ví dụ đã hứa trong @sec:rgm-machines: riêng một phép thử tìm các cấu hình lặp lại không thể chỉ ra rằng một lần chạy không bao giờ dừng. Liệu có phép thử nào khác làm được hay không là bài toán dừng của Chương 6.

::: check chk:rgm-computable
1. Chương trình $\mathrm{dec}(1, 3), \mathrm{dec}(2, 2)$ tính hàm bộ phận một đối số nào? Hàm hai đối số nào?
2. Mult mất bao nhiêu bước trên đầu vào $0, y$, và trên đầu vào $x, 0$?
3. Hàm $x \mapsto x \mathbin{\dot -} 1$ có toàn phần không? Hàm $(x, y) \mapsto \lfloor x / y \rfloor$ có toàn phần trên $\mathbb{N}^2$ không? Trên $\mathbb{N} \times \{ 1, 2, 3, \dots \}$ thì sao?
:::
