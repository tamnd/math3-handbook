---
title: Lời giải
source: content/A1-linear-algebra/02-systems/solutions.md
source_hash: "053c1f20"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:two-pictures
1. $x \begin{bmatrix} 2 \\ 1 \end{bmatrix} + y \begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} 5 \\ 1 \end{bmatrix}$. Cộng hai phương trình được $3x = 6$, nên $x = 2$ và $y = 1$: $2(2, 1) + 1(1, -1) = (5, 1)$.
2. Chia đôi phương trình thứ hai được $x + 2y = 2.5$, nên hai đường thẳng song song và phân biệt. Hệ vô nghiệm.
3. Theo cột: $1 \cdot (1, 0) + 1 \cdot (0, 1) + 1 \cdot (2, -1) = (3, 0)$. Theo hàng: $(1, 0, 2) \cdot (1, 1, 1) = 3$ và $(0, 1, -1) \cdot (1, 1, 1) = 0$. Cả hai cách đều cho $(3, 0)$.
4. $3x - y = 0$ và $x + 2 = y$ là tuyến tính. $xy = 1$ và $x + 1/y = 2$ thì không.
:::

::: answer chk:elimination
1. $R_2 \to R_2 - 2R_1$ cho $-3y = -3$, nên $y = 1$, rồi $2x = 5 - 1$, nên $x = 2$.
2. $R_3 \to R_3 + 4R_1$.
3. Nó không thuộc loại nào trong ba loại, nhưng nó là $R_1 \to 2R_1$ rồi đến $R_1 \to R_1 + R_2$, tức là hai phép biến đổi hàng. Vì vậy nó không làm thay đổi tập nghiệm.
4. $z = 2$, rồi $y = 1 + z = 3$, rồi $x = 2 - y - z = -3$.
:::

::: answer chk:row-reduction
1. Có. Các cột trụ là cột 1 và cột 3.
2. $R_2 \to R_2 - 2R_1$ cho hàng $(0, 0, 1)$, và $R_1 \to R_1 - 3R_2$ cho $(1, 2, 0)$. Dạng rút gọn là $\left[\begin{smallmatrix} 1 & 2 & 0 \\ 0 & 0 & 1 \end{smallmatrix}\right]$ và hạng bằng 2.
3. $x_1$ là biến trụ, còn $x_2$, $x_3$ là biến tự do: $\mathbf{s}_2 = (-2, 1, 0)$ và $\mathbf{s}_3 = (1, 0, 1)$.
4. $5 - 3 = 2$.
:::

::: answer chk:solution-sets
1. $x_3$ là biến tự do, $x_1 = 2 - 4x_3$ và $x_2 = 3 + x_3$, nên $\mathbf{x} = (2, 3, 0) + x_3(-4, 1, 1)$.
2. $R_2 \to R_2 - 2R_1$ cho $0 = h - 6$. Hệ tương thích khi và chỉ khi $h = 6$.
3. Có: $4 + 0 - 1 = 3$ và $4 - 0 - 3 = 1$. Đó là điểm ứng với $z = -1$.
4. Vô số nghiệm. Hệ thuần nhất có $6 - 4 = 2$ nghiệm đặc biệt.
:::

::: answer chk:homogeneous
1. $x_1 = x_2 - 2x_3 + x_4$ với $x_2$, $x_3$, $x_4$ là biến tự do: $\mathbf{s}_2 = (1, 1, 0, 0)$, $\mathbf{s}_3 = (-2, 0, 1, 0)$, $\mathbf{s}_4 = (1, 0, 0, 1)$.
2. Có, theo @cor:more-unknowns: 3 ẩn và 2 phương trình. Dạng rút gọn là $\left[\begin{smallmatrix} 1 & 0 & -1 \\ 0 & 1 & 2 \end{smallmatrix}\right]$, và nghiệm đặc biệt là $(1, -2, 1)$.
3. $A(\mathbf{x} + \mathbf{y}) = \mathbf{0} + \mathbf{b} = \mathbf{b}$, nên nó là nghiệm của $A\mathbf{x} = \mathbf{b}$.
4. $R_2 \to R_2 - kR_1$ cho $(4 - k^2)y = 0$. Hệ có nghiệm khác không khi và chỉ khi $k^2 = 4$, tức là $k = 2$ hoặc $k = -2$.
:::

::: answer chk:networks
1. $2I_1 - 2I_3 = 8$. Đó là phương trình của vòng trái trừ đi phương trình của vòng phải, nên mọi nghiệm của hai phương trình đó đều thỏa mãn nó; thêm nó vào hệ thì nó rút gọn thành một hàng không và hạng vẫn là 3.
2. Không. Với $x_4 = 0$, nghiệm tổng quát cho $x_2 = -200$, một lưu lượng âm trên đường một chiều.
3. Hiđrô cho $2x_1 = 2x_3$ và oxy cho $2x_2 = x_3$, nên $2\,\mathrm{H_2} + \mathrm{O_2} \to 2\,\mathrm{H_2O}$.
4. Mỗi nguyên tố cho một phương trình, nên hệ là thuần nhất với 3 phương trình 5 ẩn, và @cor:more-unknowns áp dụng được.
:::

::: answer chk:cost
1. Năm phép tính: hệ số nhân $c/a$, rồi $d - (c/a)b$ (hai phép tính) và $f - (c/a)e$ (hai phép tính).
2. Số phương trình gấp bốn thì chi phí gấp khoảng $4^3 = 64$ lần: khoảng 6.4 giây.
3. Phần tử $-3$, phần tử có giá trị tuyệt đối lớn nhất ở cột 1.
4. Trừ hai phương trình được $0.01y = 0.02$, nên $y = 2$ và $x = 0$. Một thay đổi $0.01$ trong dữ liệu đã dịch chuyển nghiệm từ $(1, 1)$ đến $(0, 2)$.
:::

## Bài tập

::: solution exr:two-by-two
(a) $R_2 \to R_2 - 2R_1$ cho $-7y = -7$, nên $y = 1$, và $x = 5 - 3y = 2$. Thử lại: $2 + 3 = 5$ và $4 - 1 = 3$.

(b) $R_2 \to R_2 - \frac{3}{2}R_1$ cho $(5 - 6)y = 7 - 9$, nên $y = 2$, và $2x = 6 - 4y = -2$, nên $x = -1$. Thử lại: $-2 + 8 = 6$ và $-3 + 10 = 7$.

(c) Hình ảnh theo hàng: đường thẳng $x + 3y = 5$ đi qua $(5, 0)$ và $(2, 1)$, và đường thẳng $2x - y = 3$ đi qua $(0, -3)$ và $(2, 1)$; chúng cắt nhau tại $(2, 1)$. Hình ảnh theo cột: các cột $(1, 2)$ và $(3, -1)$, và $2(1, 2) + 1(3, -1) = (5, 3)$, chính là vế phải.
:::

::: solution exr:three-by-three
$R_2 \to R_2 - 2R_1$ cho $(0, 1, 1 \mid 2)$ và $R_3 \to R_3 + R_1$ cho $(0, 3, 5 \mid 12)$. Sau đó $R_3 \to R_3 - 3R_2$ cho $(0, 0, 2 \mid 6)$. Thế ngược: $z = 3$, $y = 2 - z = -1$, $x = 3 - 2y - z = 2$. Nghiệm là $(2, -1, 3)$; thử lại phương trình thứ ba: $-2 - 1 + 12 = 9$.
:::

::: solution exr:which-echelon
(a) Dạng bậc thang rút gọn, các cột trụ là 1 và 2. (b) Dạng bậc thang nhưng không rút gọn: phần tử trụ ở cột 2 là 2, không phải 1, và số 4 phía trên nó không bằng 0; các cột trụ là 1 và 2. (c) Không có dạng nào: phần tử dẫn đầu của hàng 2 nằm bên trái phần tử dẫn đầu của hàng 1. (d) Không có dạng nào: một hàng không nằm trên một hàng khác không. (e) Dạng bậc thang rút gọn, các cột trụ là 1 và 3. (f) Dạng bậc thang rút gọn không có phần tử trụ nào; hạng của nó bằng 0.
:::

::: solution exr:reduce-and-solve
$R_2 \to R_2 - 2R_1$ cho $(0, 0, 3 \mid 3)$, $R_2 \to \frac{1}{3}R_2$ cho $(0, 0, 1 \mid 1)$, và $R_1 \to R_1 + R_2$ cho $(1, 2, 0 \mid 2)$. Các biến trụ là $x_1$ và $x_3$, còn $x_2$ là biến tự do. Các nghiệm là $(2 - 2t, t, 1)$ với mọi số $t$, tức là $(2, 0, 1) + t(-2, 1, 0)$.
:::

::: solution exr:read-solution-sets
(a) Đúng một nghiệm: $(3, -1, 2)$. (b) Vô nghiệm: hàng cuối nói $0 = 1$. (c) Vô số nghiệm: $x_2$ là biến tự do, và $\mathbf{x} = (2, 0, 5, -1) + t(3, 1, 0, 0)$. (d) Hệ là thuần nhất với $x_3$ là biến tự do: $\mathbf{x} = t(1, -2, 1)$, vô số nghiệm.
:::

::: solution exr:special-solutions
$R_2 \to R_2 - 2R_1$ cho $(0, 0, 1, 3)$, và ma trận $\left[\begin{smallmatrix} 1 & 2 & 0 & -1 \\ 0 & 0 & 1 & 3 \end{smallmatrix}\right]$ đã ở dạng rút gọn. Hạng bằng 2, các biến tự do là $x_2$ và $x_4$, và $\mathbf{s}_2 = (-2, 1, 0, 0)$, $\mathbf{s}_4 = (1, 0, -3, 1)$. Thử lại: $A\mathbf{s}_2 = -2(1, 2) + (2, 4) = \mathbf{0}$ và $A\mathbf{s}_4 = (1, 2) - 3(0, 1) + (-1, 1) = \mathbf{0}$.
:::

::: solution exr:parameter-two
$R_2 \to R_2 - 4R_1$ cho $(8 - 4h)y = k - 8$. Nếu $h \ne 2$ thì $y = (k - 8)/(8 - 4h)$ và hệ có đúng một nghiệm: hai đường thẳng có hệ số góc khác nhau. Nếu $h = 2$ và $k = 8$ thì phương trình thứ hai bằng 4 lần phương trình thứ nhất, hai đường thẳng trùng nhau, và hệ có vô số nghiệm. Nếu $h = 2$ và $k \ne 8$ thì hàng cuối nói $0 = k - 8 \ne 0$: hai đường thẳng song song và phân biệt, và hệ vô nghiệm.
:::

::: solution exr:parameter-three
$R_2 \to R_2 - R_1$ cho $(a - 1)y + (1 - a)z = 0$, và $R_3 \to R_3 - aR_1$ cho $(1 - a)y + (1 - a^2)z = 1 - a$.

Nếu $a = 1$ thì cả ba phương trình đều là $x + y + z = 1$: một mặt phẳng, và hệ có vô số nghiệm.

Nếu $a \ne 1$, chia hàng thứ hai mới cho $a - 1$ và hàng thứ ba cho $1 - a$: $y - z = 0$ và $y + (1 + a)z = 1$. Trừ hai phương trình được $(2 + a)z = 1$. Nếu $a = -2$ thì điều này nói $0 = 1$, và hệ vô nghiệm. Ngược lại, $z = 1/(a + 2)$, $y = z$, và $x = 1 - y - az = 1 - (1 + a)/(a + 2) = 1/(a + 2)$. Vậy với $a \ne 1$ và $a \ne -2$, nghiệm duy nhất là $x = y = z = 1/(a + 2)$; thử lại phương trình thứ nhất: $(2 + a)/(a + 2) = 1$.
:::

::: solution exr:balance
(a) Sắt: $x_1 = 2x_3$. Oxy: $2x_2 = 3x_3$. Biến tự do là $x_3$; với $x_3 = 2$ ta được $x_1 = 4$ và $x_2 = 3$: $4\,\mathrm{Fe} + 3\,\mathrm{O_2} \to 2\,\mathrm{Fe_2O_3}$.

(b) Cacbon: $2x_1 = x_3$. Hiđrô: $6x_1 = 2x_4$. Oxy: $2x_2 = 2x_3 + x_4$. Với $x_1 = t$: $x_3 = 2t$, $x_4 = 3t$ và $x_2 = \frac{7}{2}t$. Các số tự nhiên nhỏ nhất ứng với $t = 2$: $2\,\mathrm{C_2H_6} + 7\,\mathrm{O_2} \to 4\,\mathrm{CO_2} + 6\,\mathrm{H_2O}$. Thử lại oxy: $14 = 8 + 6$.
:::

::: solution exr:interpolation
(a) Các điều kiện là $a + b + c = 2$, $a + 2b + 4c = 3$, $a + 3b + 9c = 6$. $R_2 \to R_2 - R_1$ cho $(0, 1, 3 \mid 1)$, $R_3 \to R_3 - R_1$ cho $(0, 2, 8 \mid 4)$, và $R_3 \to R_3 - 2R_2$ cho $(0, 0, 2 \mid 2)$. Vậy $c = 1$, $b = 1 - 3c = -2$, $a = 2 - b - c = 3$, và parabol là $y = 3 - 2x + x^2$.

(b) Một nghiệm $(a, b, c)$ của hệ thuần nhất làm cho $p(x) = a + bx + cx^2$ bằng không tại ba số khác nhau $x_1$, $x_2$, $x_3$. Nếu $c \ne 0$ thì $p$ có bậc 2 và có nhiều nhất hai nghiệm; nếu $c = 0$ và $b \ne 0$ thì $p$ có một nghiệm; nếu $b = c = 0$ thì $p = a$ và $a = 0$. Vậy $c = 0$, rồi $b = 0$, rồi $a = 0$: chỉ có nghiệm tầm thường. Theo @thm:rank-nullity, ma trận cỡ $3 \times 3$ của hệ không có biến tự do, nên có hạng 3. Theo phần cuối của @sec:homogeneous, khi đó hệ có đúng một nghiệm với mọi vế phải, tức là với mọi cách chọn ba tung độ.

(c) Phần kiểm thử của gói Go chứa hệ này và kiểm tra dạng rút gọn với $(3, -2, 1)$ ở cột cuối.
:::

::: solution exr:consistency-condition
$R_2 \to R_2 - 2R_1$ và $R_3 \to R_3 - 3R_1$ cho các hàng $(0, 1 \mid b_2 - 2b_1)$ và $(0, 1 \mid b_3 - 3b_1)$, và $R_3 \to R_3 - R_2$ cho $(0, 0 \mid b_3 - b_2 - b_1)$. Hệ có nghiệm khi và chỉ khi $b_3 = b_1 + b_2$. Với $(1, 1, 2)$ thì có: $y = b_2 - 2b_1 = -1$ và $x = b_1 - 2y = 3$. Với $(1, 1, 1)$ thì không. Trong hình ảnh theo cột, hai cột $(1, 2, 3)$ và $(2, 5, 7)$ đều thỏa mãn “thành phần thứ ba = thành phần thứ nhất + thành phần thứ hai”, nên mọi tổ hợp của chúng nằm trong mặt phẳng $b_3 = b_1 + b_2$, và vế phải phải nằm trong mặt phẳng đó.
:::

::: solution exr:roundabout
Giao lộ $A$: $300 + x_3 = x_1$. Giao lộ $B$: $x_1 = x_2 + 100$. Giao lộ $C$: $x_2 = x_3 + 200$. Ma trận mở rộng của $x_1 - x_3 = 300$, $x_1 - x_2 = 100$, $x_2 - x_3 = 200$, qua các bước $R_2 \to R_2 - R_1$, $R_2 \to -R_2$ và $R_3 \to R_3 - R_2$, rút gọn thành

$$ \left[\begin{array}{rrr|r} 1 & 0 & -1 & 300 \\ 0 & 1 & -1 & 200 \\ 0 & 0 & 0 & 0 \end{array}\right]. $$

Với $x_3 = t$, các lưu lượng là $(300 + t, 200 + t, t)$. Các lưu lượng không thể âm, nên $t \ge 0$, và các lưu lượng nhỏ nhất là 300, 200 và 0 xe mỗi giờ, cùng đạt tại $t = 0$. Nghiệm đặc biệt $(1, 1, 1)$ là dòng xe chạy vòng quanh tam giác.
:::

::: hint exr:reversible
(a) Xét lần lượt từng loại trong ba loại. Với $R_i \to R_i + cR_j$, hàng $j$ không thay đổi, nên $R_i \to R_i - cR_j$ trừ đi đúng phần đã cộng vào. (b) Phản xạ: dãy rỗng. Đối xứng: hoàn tác các bước theo thứ tự ngược lại, nhờ (a). Bắc cầu: thực hiện dãy này rồi đến dãy kia. (c) Thử $c = -1$ trên hệ $x = 1$, $y = 2$.
:::

::: hint exr:more-unknowns-induction
Bắt đầu với $m = 0$: khi không có phương trình nào, mọi vectơ khác không đều là nghiệm. Ở bước quy nạp, nếu không phương trình nào chứa $x_1$ thì vectơ $(1, 0, \dots, 0)$ là một nghiệm. Ngược lại, đổi một phương trình có $a_{11} \ne 0$ lên đầu và trừ $a_{i1}/a_{11}$ lần phương trình đó khỏi phương trình thứ $i$. $m - 1$ phương trình cuối không còn chứa $x_1$: chúng tạo thành một hệ thuần nhất với $n - 1$ ẩn $x_2, \dots, x_n$, trong đó $n - 1 > m - 1$. Lấy nghiệm khác không của hệ này từ giả thiết quy nạp và giải phương trình đầu để tìm $x_1$. Kiểm tra rằng kết quả là nghiệm của hệ ban đầu.
:::

::: hint exr:all-rref-2x3
Các cột trụ tạo thành một tập gồm nhiều nhất hai trong ba cột 1, 2, 3. Có một tập không có cột nào, ba tập có một cột và ba tập có hai cột, tổng cộng bảy dạng. Với mỗi dạng, các phần tử không bị buộc phải bằng 0 hay 1 nằm bên phải một phần tử trụ, trong một cột không có phần tử trụ.
:::

::: hint exr:one-for-all
Theo @thm:solution-structure, có đúng một nghiệm với $\mathbf{b}$ nghĩa là $A\mathbf{x} = \mathbf{0}$ chỉ có nghiệm $\mathbf{0}$. Dùng @thm:rank-nullity để tìm hạng, rồi dùng @cor:consistency cho $\mathbf{c}$. Với ma trận cỡ $3 \times 2$, thử $\mathbf{b} = \mathbf{0}$ và một ma trận có hàng cuối bằng không.
:::

::: hint exr:lights-out
(a) Mỗi lần bấm cộng 1, theo modulo 2, vào các đèn mà nó tác động, và phép cộng không phụ thuộc vào thứ tự. (b) Cột $j$ của $A$ có số 1 tại đèn $j$ và tại mỗi đèn kề bên nó; $A$ là ma trận đối xứng. (c) Sửa `RREFRat` cho các số theo modulo 2, trong đó phần tử trụ là bất kỳ phần tử nào bằng 1 và trừ một hàng cũng giống như cộng hàng đó. Bạn sẽ tìm được hạng 23 và hai nghiệm đặc biệt. Một bảng $\mathbf{b}$ tắt hết đèn được khi và chỉ khi $[A \mid \mathbf{b}]$ cũng có hạng 23. Vì $A$ đối xứng, điều này xảy ra khi và chỉ khi, với mỗi nghiệm đặc biệt trong hai nghiệm đặc biệt, số đèn sáng của $\mathbf{b}$ nằm trong nghiệm đó là một số chẵn. (d) Đếm số bảng vượt qua cả hai phép thử.
:::

::: hint exr:gauss-jordan-count
Với phần tử trụ của cột $k$, gọi $j = n - k + 1$ là số cột tính từ cột ngay bên phải phần tử trụ đến cột vế phải, kể cả hai cột đó. Chia hàng trụ tốn $j$ phép chia, và khử mỗi hàng trong $n - 1$ hàng còn lại tốn $2j$ phép tính. Tính tổng $j(2n - 1)$ theo $j = 1, \dots, n$, và so sánh số hạng chính với số hạng chính của @prop:elimination-count. Các hàm đếm trong `count.go` của phần ví dụ cho các số chính xác để so sánh.
:::
