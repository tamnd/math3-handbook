---
title: Bài tập
source: content/A1-linear-algebra/02-systems/exercises.md
source_hash: "083779d2"
translator: agent
reviewed_by: ""
---

::: exercise exr:two-by-two {level=1}
Giải mỗi hệ bằng phép khử và thế ngược, rồi thử lại đáp số vào cả hai phương trình.

(a) $x + 3y = 5$, $2x - y = 3$.

(b) $2x + 4y = 6$, $3x + 5y = 7$.

(c) Với hệ ở (a), vẽ hình ảnh theo hàng và hình ảnh theo cột, như trong @fig:row-picture-2d và @fig:column-picture-2d.
:::

::: exercise exr:three-by-three {level=1}
Giải bằng phép khử và thế ngược:

$$ \begin{aligned} x + 2y + z &= 3 \\ 2x + 5y + 3z &= 8 \\ -x + y + 4z &= 9 \end{aligned} $$

Ghi lại từng phép biến đổi hàng mà bạn dùng.
:::

::: exercise exr:which-echelon {level=1}
Với mỗi ma trận, cho biết nó có dạng bậc thang, có dạng bậc thang rút gọn, hay không có dạng nào. Với các ma trận có dạng bậc thang, chỉ ra các cột trụ.

$$ \text{(a)} \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 3 \end{bmatrix} \quad \text{(b)} \begin{bmatrix} 1 & 4 & 2 \\ 0 & 2 & 1 \\ 0 & 0 & 0 \end{bmatrix} \quad \text{(c)} \begin{bmatrix} 0 & 1 & 2 \\ 1 & 0 & 3 \end{bmatrix} \quad \text{(d)} \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix} \quad \text{(e)} \begin{bmatrix} 1 & 2 & 0 & 1 \\ 0 & 0 & 1 & 4 \\ 0 & 0 & 0 & 0 \end{bmatrix} \quad \text{(f)} \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix} $$
:::

::: exercise exr:reduce-and-solve {level=1}
Đưa ma trận mở rộng của hệ $x_1 + 2x_2 - x_3 = 1$, $2x_1 + 4x_2 + x_3 = 5$ về dạng bậc thang rút gọn. Chỉ ra các biến trụ và các biến tự do, và viết mọi nghiệm.
:::

::: exercise exr:read-solution-sets {level=1}
Mỗi ma trận dưới đây là dạng bậc thang rút gọn của ma trận mở rộng của một hệ. Cho biết hệ vô nghiệm, có đúng một nghiệm hay có vô số nghiệm, và viết nghiệm tổng quát khi hệ có nghiệm.

$$ \begin{gathered} \text{(a)} \left[\begin{array}{rrr|r} 1 & 0 & 0 & 3 \\ 0 & 1 & 0 & -1 \\ 0 & 0 & 1 & 2 \end{array}\right] \quad \text{(b)} \left[\begin{array}{rrr|r} 1 & 0 & 2 & 1 \\ 0 & 1 & -1 & 4 \\ 0 & 0 & 0 & 1 \end{array}\right] \\[6pt] \text{(c)} \left[\begin{array}{rrrr|r} 1 & -3 & 0 & 0 & 2 \\ 0 & 0 & 1 & 0 & 5 \\ 0 & 0 & 0 & 1 & -1 \end{array}\right] \quad \text{(d)} \left[\begin{array}{rrr|r} 1 & 0 & -1 & 0 \\ 0 & 1 & 2 & 0 \\ 0 & 0 & 0 & 0 \end{array}\right] \end{gathered} $$
:::

::: exercise exr:special-solutions {level=1}
Tìm dạng bậc thang rút gọn, hạng và các nghiệm đặc biệt của

$$ A = \begin{bmatrix} 1 & 2 & 0 & -1 \\ 2 & 4 & 1 & 1 \end{bmatrix}. $$

Kiểm tra từng nghiệm đặc biệt $\mathbf{s}$ bằng cách tính $A\mathbf{s}$ như một tổ hợp các cột của $A$.
:::

::: exercise exr:parameter-two {level=2}
Với những số $h$ và $k$ nào thì hệ $x + hy = 2$, $4x + 8y = k$ vô nghiệm, có đúng một nghiệm, hay có vô số nghiệm? Mô tả từng trường hợp trong hình ảnh theo hàng.
:::

::: exercise exr:parameter-three {level=2}
Với những số $a$ nào thì hệ

$$ \begin{aligned} x + y + az &= 1 \\ x + ay + z &= 1 \\ ax + y + z &= 1 \end{aligned} $$

vô nghiệm, có đúng một nghiệm, hay có vô số nghiệm? Tìm nghiệm khi hệ có đúng một nghiệm.
:::

::: exercise exr:balance {level=2}
Cân bằng mỗi phương trình hóa học với các số nguyên dương nhỏ nhất, bằng cách lập một hệ thuần nhất và giải nó.

(a) $x_1\,\mathrm{Fe} + x_2\,\mathrm{O_2} \to x_3\,\mathrm{Fe_2O_3}$ (sắt bị gỉ).

(b) $x_1\,\mathrm{C_2H_6} + x_2\,\mathrm{O_2} \to x_3\,\mathrm{CO_2} + x_4\,\mathrm{H_2O}$ (etan cháy).
:::

::: exercise exr:interpolation {level=2 compute=true}
Một parabol $y = a + bx + cx^2$ đi qua các điểm $(1, 2)$, $(2, 3)$ và $(3, 6)$.

(a) Viết ba điều kiện thành một hệ phương trình tuyến tính với các ẩn $a$, $b$, $c$, rồi giải hệ đó.

(b) Cho $x_1$, $x_2$, $x_3$ là ba số đôi một khác nhau. Chứng minh rằng hệ thuần nhất ứng với một parabol đi qua $(x_1, 0)$, $(x_2, 0)$ và $(x_3, 0)$ chỉ có nghiệm tầm thường. Suy ra rằng qua ba điểm bất kỳ có hoành độ đôi một khác nhau có đúng một đường cong $y = a + bx + cx^2$.

(c) Kiểm tra (a) bằng `RREFRat` trong phần ví dụ, hoặc bằng bất kỳ chương trình nào rút gọn hàng được với phân số.
:::

::: exercise exr:consistency-condition {level=2}
Cho $A = \begin{bmatrix} 1 & 2 \\ 2 & 5 \\ 3 & 7 \end{bmatrix}$. Tìm điều kiện của $\mathbf{b} = (b_1, b_2, b_3)$ để $A\mathbf{x} = \mathbf{b}$ có nghiệm. Hệ có nghiệm khi $\mathbf{b} = (1, 1, 2)$ không? Khi $\mathbf{b} = (1, 1, 1)$ thì sao? Điều kiện đó nói gì trong hình ảnh theo cột?
:::

::: exercise exr:roundabout {level=2}
Ba đường phố một chiều tạo thành một tam giác với các giao lộ $A$, $B$, $C$. Đường 1 chạy từ $A$ đến $B$, đường 2 từ $B$ đến $C$, đường 3 từ $C$ đến $A$. Mỗi giờ có 300 xe đi vào tam giác tại $A$, 100 xe rời đi tại $B$ và 200 xe rời đi tại $C$. Viết một phương trình cho mỗi giao lộ, tìm nghiệm tổng quát cho các lưu lượng $x_1$, $x_2$, $x_3$, và tìm lưu lượng nhỏ nhất có thể trên mỗi đường.
:::

::: exercise exr:reversible {level=3}
(a) Chứng minh rằng nếu một phép biến đổi hàng biến ma trận $A$ thành $B$ thì có một phép biến đổi hàng cùng loại biến $B$ thành $A$. Viết các phần tử của các hàng trước và sau mỗi bước.

(b) Chứng minh rằng $\sim$ là một quan hệ tương đương trên tập các ma trận cùng cỡ.

(c) Định nghĩa của $R_i \to R_i + cR_j$ đòi hỏi $i \ne j$. Hãy chỉ ra bằng một ví dụ rằng “$R_i \to R_i + cR_i$” có thể làm thay đổi tập nghiệm của một hệ.
:::

::: exercise exr:more-unknowns-induction {level=3 lean=true}
Chứng minh @cor:more-unknowns mà không dùng dạng bậc thang rút gọn, bằng quy nạp theo số phương trình $m$. Nếu không phương trình nào chứa $x_1$, hãy chỉ ra ngay một nghiệm khác không. Trong trường hợp ngược lại, dùng một phương trình để khử $x_1$ khỏi các phương trình khác.
:::

::: exercise exr:all-rref-2x3 {level=3}
Tìm mọi ma trận cỡ $2 \times 3$ có dạng bậc thang rút gọn. Phân loại chúng theo các cột trụ, và dùng chữ cái cho các phần tử có thể nhận giá trị tùy ý.
:::

::: exercise exr:one-for-all {level=3}
Cho $A$ là ma trận cỡ $n \times n$. Chứng minh rằng nếu $A\mathbf{x} = \mathbf{b}$ có đúng một nghiệm với một vế phải $\mathbf{b}$ nào đó, thì $A\mathbf{x} = \mathbf{c}$ có đúng một nghiệm với mọi vế phải $\mathbf{c}$. Điều đó còn đúng với ma trận cỡ $3 \times 2$ không?
:::

::: exercise exr:lights-out {level=4 compute=true source=anderson1998}
Trò chơi Lights Out được chơi trên một bảng đèn cỡ $5 \times 5$. Bấm vào một đèn sẽ đổi trạng thái (bật hoặc tắt) của chính nó và của các đèn kề bên ở phía trên, phía dưới, bên trái và bên phải, như trong @fig:lights-out. Mục tiêu là tắt hết mọi đèn.

(a) Chứng minh rằng thứ tự các lần bấm không quan trọng, và bấm một đèn hai lần thì không có tác dụng gì. Vì vậy một lời giải là một tập các đèn cần bấm, tức là một vectơ $\mathbf{x}$ có 25 thành phần, mỗi thành phần bằng 0 hoặc 1.

(b) Viết trò chơi thành một hệ phương trình tuyến tính $A\mathbf{x} = \mathbf{b}$ gồm 25 phương trình trên trường có hai phần tử, ở đó $1 + 1 = 0$. Ở đây $\mathbf{b}$ là bảng ban đầu.

(c) Rút gọn hàng $A$ bằng một chương trình, tính theo modulo 2, và tìm hạng của nó. Những bảng nào có thể tắt hết đèn? Bảng ở @fig:lights-out (a) có phải là một trong số đó không, và lời giải ngắn nhất cần bao nhiêu lần bấm?

(d) Trong tất cả $2^{25}$ bảng, bao nhiêu phần có thể tắt hết đèn?

Anderson và Feil [@anderson1998] giải trò chơi theo cách này.
:::

::: figure fig:lights-out {fig=a1-lights-out width=0.5}
Lights Out trên bảng cỡ $5 \times 5$. Bấm vào ô được đánh dấu ở (a) sẽ đổi trạng thái của ô đó và bốn ô kề bên, cho ra bảng (b).
:::

::: exercise exr:gauss-jordan-count {level=4 compute=true source=trefethenbau1997}
@prop:elimination-count đếm phép khử rồi đến thế ngược. Hãy đếm số phép tính của @alg:gauss-jordan trên một ma trận mở rộng cỡ $n \times (n + 1)$ có các phần tử trụ khác không và không cần đổi chỗ hàng, khi thuật toán không làm phép tính nào trên các phần tử mà nó biết sẽ trở thành 0 hoặc 1. Chứng minh rằng số phép tính là $n^3$ cộng với các số hạng bậc thấp hơn theo $n$, so với $\frac{2}{3}n^3$ cộng các số hạng bậc thấp hơn của phép khử kèm thế ngược, và giải thích phần tăng thêm một nửa đó đến từ đâu. Sau đó viết chương trình đo thời gian cả hai cách trên các hệ ngẫu nhiên và so sánh với số đếm của bạn. Trefethen và Bau [@trefethenbau1997, Lecture 20] bàn về số đếm này.
:::

## Cùng trao đổi

1. Giải thích cho một người bạn vì sao một hệ có số ẩn nhiều hơn số phương trình không bao giờ có đúng một nghiệm. Sau đó cùng nhau tìm một hệ có số phương trình nhiều hơn số ẩn mà có đúng một nghiệm, và một hệ như thế có vô số nghiệm.
2. Với hai phương trình hai ẩn, bạn thấy hình ảnh nào hữu ích hơn, hình ảnh theo hàng hay hình ảnh theo cột? Còn với năm phương trình năm ẩn? Thảo luận với một bạn học xem mỗi hình ảnh có thể cho thấy điều gì mà hình ảnh kia không thể.
3. Một chương trình máy tính trả về một nghiệm của một hệ có 1000 ẩn. Thảo luận xem bạn sẽ kiểm tra nghiệm đó thế nào. Nếu $A\mathbf{x}$ gần $\mathbf{b}$ thì điều đó cho bạn biết gì, và không cho bạn biết gì? Hãy dùng @fig:roundoff.
4. Giảng ý chính của @sec:elimination cho một người biết đại số phổ thông: vì sao thay một phương trình bằng tổng của nó với một bội của phương trình khác thì tập nghiệm không đổi? Dùng hai đường thẳng của @fig:row-op-pencil, và không quá một công thức.
5. Dự án: viết một chương trình ngắn, bằng ngôn ngữ bất kỳ hoặc trên một bảng tính, để rút gọn hàng một ma trận gồm các phân số. Thử nó trên bài toán thóc ở đầu chương và trên hai hệ do bạn tự đặt, rồi dùng nó, tính theo modulo 2, để giải một bảng Lights Out do một người bạn sắp xếp. Cho bạn ấy xem các lần bấm và cách chương trình tìm ra chúng.
