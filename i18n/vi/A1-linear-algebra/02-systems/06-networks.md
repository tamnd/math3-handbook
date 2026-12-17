---
title: Mạng lưới và cân bằng
source: content/A1-linear-algebra/02-systems/06-networks.md
source_hash: "0f567662"
translator: agent
reviewed_by: ""
---

Hệ phương trình tuyến tính xuất hiện bất cứ khi nào có một đại lượng được bảo toàn: điện tích tại nút nối các dây dẫn, xe cộ tại một giao lộ, nguyên tử trong một phản ứng hóa học. Trong mỗi trường hợp, một định luật nói rằng lượng đi vào bằng lượng đi ra, và mỗi nơi định luật được áp dụng cho một phương trình tuyến tính. Mục này lập ba hệ như vậy và giải chúng bằng các phương pháp của @sec:row-reduction. Mỗi lần như thế, hạng cho ta biết một điều gì đó về mạng lưới.

## Dòng điện trong một mạch điện

@fig:circuit vẽ một mạch điện có hai nguồn pin và ba điện trở. Các ẩn là các cường độ dòng điện $I_1$, $I_2$ và $I_3$, tính bằng ampe, trong ba nhánh, theo chiều của các mũi tên. Một dòng điện âm chảy ngược chiều mũi tên của nó. Hai định luật xác định các dòng điện. Định luật Ohm nói rằng dòng điện $I$ chạy qua một điện trở $R$ ôm làm điện áp giảm $RI$ vôn giữa hai đầu điện trở. Kirchhoff phát biểu hai định luật còn lại vào năm 1845 [@kirchhoff1845]. Định luật về dòng điện: tại mỗi nút, tổng các dòng điện đi vào bằng tổng các dòng điện đi ra. Định luật về điện áp: dọc theo mỗi vòng kín, tổng điện áp của các nguồn pin bằng tổng độ giảm điện áp trên các điện trở.

::: figure fig:circuit {fig=a1-circuit width=0.55}
Một mạch điện có hai nguồn pin. Các dòng điện $I_1$, $I_2$, $I_3$ chảy theo chiều các mũi tên khi chúng dương. Các nút $A$ và $B$ cho định luật về dòng điện, còn vòng bên trái và vòng bên phải cho định luật về điện áp.
:::

Tại nút $A$, các dòng $I_1$ và $I_3$ đi vào và $I_2$ đi ra, nên $I_1 + I_3 = I_2$. Dọc theo vòng bên trái, nguồn pin 14 vôn đẩy $I_1$ qua 2 ôm và $I_2$ qua 4 ôm, nên $2I_1 + 4I_2 = 14$. Dọc theo vòng bên phải, nguồn pin 6 vôn đẩy $I_3$ qua 2 ôm và $I_2$ qua 4 ôm, nên $2I_3 + 4I_2 = 6$. Hệ và quá trình rút gọn của nó là

$$ \left[\begin{array}{rrr|r} 1 & -1 & 1 & 0 \\ 2 & 4 & 0 & 14 \\ 0 & 4 & 2 & 6 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & -1 & 1 & 0 \\ 0 & 6 & -2 & 14 \\ 0 & 4 & 2 & 6 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & -1 & 1 & 0 \\ 0 & 6 & -2 & 14 \\ 0 & 0 & 10 & -10 \end{array}\right], $$

trước hết là $R_2 \to R_2 - 2R_1$ rồi đến $R_3 \to 3R_3 - 2R_2$, theo lối không dùng phân số của @ex:nine-chapters. Thế ngược cho $I_3 = -1$, rồi $6I_2 = 14 + 2I_3 = 12$, nên $I_2 = 2$, rồi $I_1 = I_2 - I_3 = 3$. Các dòng điện là 3 A chạy lên ở nhánh trái, 2 A chạy xuống ở nhánh giữa, và 1 A chạy xuống ở nhánh phải. Dấu trừ cho biết dòng điện ở nhánh phải chảy ngược chiều mũi tên của nó, nên nguồn pin mạnh hơn bên trái đang nạp điện cho nguồn pin yếu hơn bên phải.

Còn nhiều định luật hơn những gì ta đã dùng. Nút $B$ cho $I_2 = I_1 + I_3$, cùng phương trình với nút $A$. Vòng ngoài, đi quanh cả hai nguồn pin, cho $2I_1 - 2I_3 = 14 - 6 = 8$, đó là phương trình của vòng trái trừ đi phương trình của vòng phải. Nếu ta đưa cả năm phương trình vào một ma trận mở rộng, rút gọn hàng sẽ biến các hàng thừa thành hàng không và hạng vẫn là 3. Các định luật Kirchhoff luôn sinh ra những phương trình phụ thuộc như vậy, và hạng đếm xem có bao nhiêu phương trình trong số đó mang thông tin.

## Giao thông trong một mạng lưới đường phố

@fig:traffic-network vẽ bốn đường phố một chiều bao quanh một khu nhà, với các giao lộ $A$, $B$, $C$, $D$. Các con số là số xe mỗi giờ đi vào hoặc rời khỏi khu nhà, đo ở rìa của nó. Các lưu lượng $x_1, x_2, x_3, x_4$ bên trong khu nhà không được đo. Tại mỗi giao lộ, số xe đến phải bằng số xe đi, nên mỗi giao lộ cho một phương trình:

$$ \begin{aligned} A&: & 500 + x_4 &= 300 + x_1 \\ B&: & 200 + x_1 &= 600 + x_2 \\ C&: & 400 + x_2 &= 300 + x_3 \\ D&: & 300 + x_3 &= 200 + x_4 \end{aligned} $$

::: figure fig:traffic-network {fig=a1-traffic-network width=0.55}
Bốn đường phố một chiều bao quanh một khu nhà. Các số bên ngoài là số xe mỗi giờ đo được; các lưu lượng từ $x_1$ đến $x_4$ bên trong khu nhà là các ẩn. Tại mỗi giao lộ, số xe đi vào bằng số xe đi ra.
:::

Chuyển các ẩn sang vế trái, ta được $x_1 - x_4 = 200$, $x_1 - x_2 = 400$, $-x_2 + x_3 = 100$ và $-x_3 + x_4 = 100$. Rút gọn hàng dùng $R_2 \to R_2 - R_1$, $R_2 \to -R_2$, $R_3 \to R_3 + R_2$ và $R_4 \to R_4 + R_3$:

$$ \left[\begin{array}{rrrr|r} 1 & 0 & 0 & -1 & 200 \\ 1 & -1 & 0 & 0 & 400 \\ 0 & -1 & 1 & 0 & 100 \\ 0 & 0 & -1 & 1 & 100 \end{array}\right] \longrightarrow \left[\begin{array}{rrrr|r} 1 & 0 & 0 & -1 & 200 \\ 0 & 1 & 0 & -1 & -200 \\ 0 & 0 & 1 & -1 & -100 \\ 0 & 0 & 0 & 0 & 0 \end{array}\right]. $$

Hạng bằng 3 và $x_4$ là biến tự do. Với $x_4 = t$, nghiệm tổng quát là

$$ \mathbf{x} = \begin{bmatrix} 200 \\ -200 \\ -100 \\ 0 \end{bmatrix} + t \begin{bmatrix} 1 \\ 1 \\ 1 \\ 1 \end{bmatrix}. $$

Nghiệm đặc biệt $(1, 1, 1, 1)$ là một dòng xe chạy vòng quanh khu nhà mãi. Cộng nó vào một lưu lượng không làm thay đổi giao lộ nào, nên các số đếm ở rìa không thể thấy nó, và bốn phương trình không thể xác định các lưu lượng. Hàng không cũng có ý nghĩa: bốn phương trình cộng lại cho $0 = 0$, vì 1400 xe mỗi giờ đi vào khu nhà bằng 1400 xe đi ra. Nếu các số đếm ở rìa không cân bằng, hàng cuối sẽ là $(0, 0, 0, 0 \mid c)$ với $c \ne 0$ và hệ sẽ không tương thích, một dấu hiệu của lỗi đếm.

Các đường phố là một chiều, nên các lưu lượng không thể âm. Thành phần thứ hai $t - 200$ buộc $t \ge 200$: ít nhất 200 xe mỗi giờ phải đi trên đường phố từ $D$ đến $A$, dù các tài xế quyết định thế nào. Đại số tuyến tính cho nghiệm tổng quát, còn các điều kiện của bài toán cắt ra phần có nghĩa của nó. Giải bài toán với các bất đẳng thức kiểu này là chủ đề của quy hoạch tuyến tính, trong tập C4 Tối ưu hóa.

## Cân bằng một phương trình hóa học

Propan cháy trong oxy tạo ra cacbon đioxit và nước. Một phương trình cân bằng có cùng số nguyên tử của mỗi nguyên tố ở hai vế:

$$ x_1\,\mathrm{C_3H_8} + x_2\,\mathrm{O_2} \longrightarrow x_3\,\mathrm{CO_2} + x_4\,\mathrm{H_2O}. $$

Đếm từng nguyên tố. Cacbon: $3x_1 = x_3$. Hiđro: $8x_1 = 2x_4$. Oxy: $2x_2 = 2x_3 + x_4$. Đây là một hệ thuần nhất gồm ba phương trình bốn ẩn,

$$ \begin{bmatrix} 3 & 0 & -1 & 0 \\ 8 & 0 & 0 & -2 \\ 0 & 2 & -2 & -1 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix} = \mathbf{0}, $$

và @cor:more-unknowns bảo đảm có một nghiệm khác $\mathbf{0}$ trước khi ta tính bất cứ điều gì. Để tìm nghiệm đó, dùng $R_2 \to 3R_2 - 8R_1$, cho ta $(0, 0, 8, -6)$, rồi đổi chỗ hàng 2 và hàng 3:

$$ \begin{bmatrix} 3 & 0 & -1 & 0 \\ 0 & 2 & -2 & -1 \\ 0 & 0 & 8 & -6 \end{bmatrix}. $$

Đây là một dạng bậc thang với các phần tử trụ ở cột 1, 2, 3, nên $x_4$ là biến tự do. Đặt $x_4 = t$. Khi đó $8x_3 = 6t$, $2x_2 = 2x_3 + t$ và $3x_1 = x_3$ cho $x_3 = \frac{3}{4}t$, $x_2 = \frac{5}{4}t$ và $x_1 = \frac{1}{4}t$. Các nhà hóa học muốn các số tự nhiên nhỏ nhất, nên $t = 4$:

$$ \mathrm{C_3H_8} + 5\,\mathrm{O_2} \longrightarrow 3\,\mathrm{CO_2} + 4\,\mathrm{H_2O}. $$

Kiểm tra các nguyên tử: mỗi vế có 3 nguyên tử cacbon, 8 nguyên tử hiđro và 10 nguyên tử oxy. Mọi dạng cân bằng của phương trình đều là một bội của dạng này, vì hạng bằng 3 và có một nghiệm đặc biệt. Một phản ứng mà ma trận có hai biến tự do sẽ là hai phản ứng trộn lẫn với nhau, và các nguyên tử không đủ để xác định cách cân bằng của nó.

Phần kiểm thử của gói Go kiểm tra dạng rút gọn của cả ba hệ trong mục này, bằng số học chính xác và bằng dấu phẩy động.

::: pitfall pit:sign-convention
Chiều của mỗi mũi tên trong một mạch điện hay một mạng lưới là một lựa chọn được đưa ra trước khi giải, và các phương trình phải tuân theo lựa chọn đó. Một dòng điện ra kết quả âm không phải là lỗi; nó chảy theo chiều ngược lại. Đổi chiều một mũi tên giữa chừng, trong một phương trình mà không đổi trong các phương trình khác, mới là lỗi.
:::

::: pitfall pit:negative-balance
Một nghiệm của hệ cân bằng có thể có thành phần âm nếu $t$ âm, và một số phân tử âm thì vô nghĩa. Hãy chọn $t$ sao cho mọi thành phần đều là số nguyên dương. Nếu không có cách chọn $t$ nào làm được điều đó, phản ứng như đã viết không thể xảy ra.
:::

::: check chk:networks
1. Vòng ngoài của @fig:circuit cho phương trình nào, và vì sao nó không làm thay đổi nghiệm?
2. Đường phố từ $D$ đến $A$ trong @fig:traffic-network bị đóng, nên $x_4 = 0$. Các số đếm đo được có thể vẫn đúng không?
3. Cân bằng $x_1\,\mathrm{H_2} + x_2\,\mathrm{O_2} \to x_3\,\mathrm{H_2O}$.
4. Một phản ứng có 5 chất được tạo thành từ 3 nguyên tố. Vì sao hệ cân bằng của nó có nghiệm khác không?
:::
