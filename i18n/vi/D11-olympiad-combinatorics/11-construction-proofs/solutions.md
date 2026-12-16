---
title: Lời giải
source: content/D11-olympiad-combinatorics/11-construction-proofs/solutions.md
source_hash: "9bcf1512"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cons-bound-and-example
1. Mỗi khối của @ex:cons-kings chứa nhiều nhất một quân vua. Có 16 khối và 16 quân vua, nên không khối nào trống, và mỗi khối chứa đúng một quân vua.
2. Với $n = 9$ ta được $\lfloor \sqrt{8} \rfloor = 2$, với $n = 10$ ta được 3, và với $n = 17$ ta được 4.
3. Hàng 0 là $0 \cdot 2 + 0$, nên quân xe của nó ở cột 0. Các hàng 1, 2 và 3 có quân xe ở các cột 2, 1 và 3. Các hàng 0 và 1 có quân xe ở các cột 0 và 2, các hàng 1 và 2 ở 2 và 1, và các hàng 2 và 3 ở 1 và 3. Mỗi cặp này giao với mỗi cặp cột $\{0, 1\}$, $\{1, 2\}$ và $\{2, 3\}$.
4. Các khối cột là các cột từ 2 đến $k^2 + 1$, ngay cạnh cột 1. Chúng chỉ tồn tại khi $k^2 + 1 \le n$.
:::

::: answer chk:cons-induction
1. Mã $G_4$ là $0000$, $0001$, $0011$, $0010$, $0110$, $0111$, $0101$, $0100$, $1100$, $1101$, $1111$, $1110$, $1010$, $1011$, $1001$, $1000$. Từ đầu tiên và từ cuối cùng chỉ khác nhau ở vị trí đầu tiên.
2. Danh sách $G_3$ bắt đầu bằng $000$, $001$, $011$, $010$, $110$, nên $110$ ở vị trí 4.
3. Các đỉnh là các từ $0$ và $1$. Bốn mũi tên là $00$, một khuyên tại $0$, rồi $01$ từ $0$ đến $1$, rồi $10$ từ $1$ đến $0$, và $11$, một khuyên tại $1$.
4. Các cửa sổ của $0011$, đọc quanh vòng tròn, là $00$, $01$, $11$, $10$. Các cửa sổ của $0101$ là $01$, $10$, $01$, $10$, và thiếu $00$.
5. Khi dừng tại $w \ne v$, đường đi đã dùng nhiều hơn một mũi tên đi vào $w$ so với số mũi tên đi ra. Bậc vào bằng bậc ra, nên vẫn còn một mũi tên chưa dùng đi ra khỏi $w$, và đường đi không dừng ở đó.
:::

::: answer chk:cons-greedy
1. $\frac{3}{7} = \frac{1}{3} + \frac{1}{11} + \frac{1}{231}$. Sau $\frac{1}{3}$ phần còn lại là $\frac{2}{21}$, và sau $\frac{1}{11}$ phần còn lại là $\frac{1}{231}$.
2. Với $n = 1$, bất đẳng thức $\frac{1}{n} \le \frac{p}{q}$ sẽ nói rằng $p \ge q$. Nhưng $p < q$.
3. Số tiền 6. Thuật toán tham lam trả $4 + 1 + 1$, nhưng $3 + 3$ dùng hai đồng xu. Với các số tiền từ 1 đến 5, các cách trả tham lam $1$, $1 + 1$, $3$, $4$, $4 + 1$ là tốt nhất.
4. Đánh số các đỉnh $v_1, \dots, v_6$ quanh chu trình. Chọn $v_1$: điều này xóa $v_6, v_1, v_2$ và để lại đường đi $v_3 v_4 v_5$. Chọn $v_4$ tiếp theo cho một tập có kích thước 2, và chọn $v_3$ rồi $v_5$ cho một tập có kích thước 3. Cận hứa hẹn $6/3 = 2$.
:::

::: answer chk:cons-algorithms
1. Gán cho mỗi đồng xu trong $B_j$ trọng số $2^{6-j}$. Một thao tác loại 1 lấy đi trọng số $2^{6-j}$ và thêm $2 \cdot 2^{5-j}$, nên tổng trọng số không đổi. Nó bắt đầu bằng $32 + 16 + 8 + 4 + 2 + 1 = 63$, và mỗi đồng xu trong $B_6$ có trọng số 1.
2. $(2, 0, 0) \to (1, 2, 0) \to (1, 1, 2) \to (1, 0, 4) \to (0, 4, 0)$. Bước cuối là thao tác loại 2 trên hộp đầu tiên.
3. Tổng 100 chia cho 3 dư 1. Vậy nó chỉ ra các hộp của số dư 0 và 1, và hộp thứ ba là hộp của số dư 2.
4. Lá bài $z$ thuộc $Z$, và @lem:cons-change đặt $z - 1$ vào $Y$ và $z + 1$ vào $X$.
:::

::: answer chk:cons-sharp
1. Hàng $12 = 2^3 + 4$, nên hình tròn đỏ của nó ở vị trí $2 \cdot 4 + 1 = 9$.
2. Số $k$ phải đúng với mọi tam giác. Một tam giác mà trong đó không đường đi nào có quá $\lfloor \log_2 n \rfloor + 1$ hình tròn đỏ cho thấy một $k$ lớn hơn thất bại. Bất đẳng thức kia là một khẳng định về mọi tam giác, và một ví dụ không thể chứng minh nó.
3. $S_1 = 1$. Hàng 2 có các số $2, 1$, nên $S_2 = 3$. Hàng 3 có các số $2, 2, 2$, nên $S_3 = 6$. Cận cho $1$, $1 \cdot 2 + 0 + 1 = 3$ và $1 \cdot 3 + 2 + 1 = 6$, nên nó đúng với đẳng thức.
4. Khi Amy đặt viên đá đỏ đầu tiên vào một chu trình, Ben lấy vị trí đối diện. Hai vị trí còn lại của chu trình cách viên đá đỏ $\sqrt{5}$, nên Amy không bao giờ được dùng chúng.
:::

## Bài tập

::: solution exr:cons-kings-seven
Câu trả lời là 16. Đặt quân vua vào các ô $(r, c)$ với $r$ và $c$ thuộc $\{1, 3, 5, 7\}$. Hai ô bất kỳ trong số này khác nhau ít nhất 2 theo hàng hoặc theo cột, nên không có hai quân vua nào tấn công nhau. Với cận, chia bàn cờ thành chín khối $2 \times 2$ trên các hàng và cột từ 1 đến 6, ba mảnh $1 \times 2$ ở cột 7, ba mảnh $2 \times 1$ ở hàng 7, và ô đơn $(7, 7)$. Đó là 16 mảnh. Hai ô bất kỳ của một mảnh đều chạm nhau, nên mỗi mảnh chứa nhiều nhất một quân vua.
:::

::: solution exr:cons-rooks-small
(a) Đánh số các hàng và cột từ 1. Đặt quân xe của các hàng từ 1 đến 6 ở các cột 1, 3, 5, 2, 4, 6. Ba hàng liên tiếp chứa các cột $\{1, 3, 5\}$, $\{3, 5, 2\}$, $\{5, 2, 4\}$ hoặc $\{2, 4, 6\}$. Mỗi tập này giao với mỗi khối cột $\{1, 2, 3\}$, $\{2, 3, 4\}$, $\{3, 4, 5\}$ và $\{4, 5, 6\}$.

(b) Ba hàng liên tiếp chứa ba quân xe, ở ba cột khác nhau. Một khối ba cột chỉ để lại hai cột khác, nên một trong ba quân xe nằm trong khối.

Với $n = 6$ và $n = 5$, @prop:cons-rooks cho $k = \lfloor \sqrt{5} \rfloor = 2$ và $k = \lfloor \sqrt{4} \rfloor = 2$. Vậy có một cách đặt không có hình vuông trống $3 \times 3$ nào, như trong cả hai phần.
:::

::: solution exr:cons-gray-four
Mã $G_4$ nằm trong lời giải của @chk:cons-induction. Với $t = 0, 1, \dots, 14$, bit thay đổi nằm ở các vị trí

$$
0, 1, 0, 2, 0, 1, 0, 3, 0, 1, 0, 2, 0, 1, 0.
$$

Các số $t + 1 = 1, 2, \dots, 15$ kết thúc bằng đúng bấy nhiêu chữ số 0 trong hệ nhị phân: ví dụ $8 = 1000_2$ kết thúc bằng 3 chữ số 0, và bước từ $0100$ sang $1100$ thay đổi bit ở vị trí 3.
:::

::: solution exr:cons-de-bruijn-small
Các cửa sổ của $0011$ là $00$, $01$, $11$, $10$. Các cửa sổ của dãy thứ hai, đọc quanh vòng tròn, là $0000$, $0001$, $0010$, $0100$, $1001$, $0011$, $0110$, $1101$, $1010$, $0101$, $1011$, $0111$, $1111$, $1110$, $1100$ và $1000$. Đó là 16 từ có độ dài 4, mỗi từ một lần.
:::

::: solution exr:cons-egyptian-run
$\frac{3}{7} = \frac{1}{3} + \frac{1}{11} + \frac{1}{231}$, như trong @chk:cons-greedy. Với $\frac{5}{6}$, bước đầu tiên lấy $\frac{1}{2}$ và để lại $\frac{1}{3}$, nên $\frac{5}{6} = \frac{1}{2} + \frac{1}{3}$. Với $\frac{2}{9}$, bước đầu tiên lấy $\frac{1}{5}$, vì $\frac{1}{5} \le \frac{2}{9} < \frac{1}{4}$, và để lại $\frac{10 - 9}{45} = \frac{1}{45}$. Vậy $\frac{2}{9} = \frac{1}{5} + \frac{1}{45}$. Kiểm tra: $\frac{77 + 21 + 1}{231} = \frac{99}{231} = \frac{3}{7}$, $\frac{3 + 2}{6} = \frac{5}{6}$ và $\frac{9 + 1}{45} = \frac{2}{9}$.
:::

::: solution exr:cons-coins-seven
Số tiền là 14. Thuật toán tham lam trả $10 + 1 + 1 + 1 + 1$ với năm đồng xu, còn $7 + 7$ dùng hai đồng. Với các số tiền $a$ nhỏ hơn, thuật toán tham lam là tốt nhất. Nếu $a < 7$, chỉ các đồng 1 là vừa. Nếu $7 \le a \le 9$, một cách trả dùng nhiều nhất một đồng 7, và thuật toán tham lam dùng một đồng, nên nó tốt nhất. Nếu $10 \le a \le 13$, thuật toán tham lam dùng $a - 9$ đồng xu. Một cách trả không có đồng 10 dùng nhiều nhất một đồng 7 và do đó ít nhất $1 + (a - 7) = a - 6$ đồng xu, nhiều hơn.
:::

::: solution exr:cons-gray-formula
Viết $g(t) = t \oplus \lfloor t/2 \rfloor$. Ta dùng quy nạp theo $d$. Với $d = 1$, $g(0) = 0$ và $g(1) = 1$, đó là $G_1$. Giả sử khẳng định đúng với $G_d$. Với $t < 2^d$, vị trí $t$ của $G_{d+1}$ chứa một chữ số 0 theo sau là vị trí $t$ của $G_d$, và $g(t)$ có bit $0$ ở vị trí $d$. Vậy khẳng định đúng ở đó.

Bây giờ cho $t = 2^d + s$ với $0 \le s < 2^d$. Theo phép phản chiếu, vị trí $t$ của $G_{d+1}$ chứa một chữ số 1 theo sau là vị trí $2^d - 1 - s$ của $G_d$. Viết $\bar s = 2^d - 1 - s$, nên $\bar s = s \oplus (2^d - 1)$ là $s$ với $d$ bit của nó bị đảo. Số $g(t)$ có bit 1 ở vị trí $d$. Các $d$ bit thấp của nó là $s \oplus (2^{d-1} + \lfloor s/2 \rfloor)$, vì bit cao nhất của $t$ chuyển vào vị trí $d - 1$ của $\lfloor t/2 \rfloor$. Theo giả thiết quy nạp, từ ta cần là

$$
g(\bar s) = \bar s \oplus \lfloor \bar s / 2 \rfloor = s \oplus (2^d - 1) \oplus \lfloor s/2 \rfloor \oplus (2^{d-1} - 1) = s \oplus \lfloor s/2 \rfloor \oplus 2^{d-1}.
$$

Số này bằng các $d$ bit thấp của $g(t)$.
:::

::: solution exr:cons-de-bruijn-letters
Với $k = 1$, dãy $0, 1, \dots, q - 1$ thỏa mãn. Với $k \ge 2$, dựng một đồ thị như $D_k$: các đỉnh là $q^{k-1}$ từ có độ dài $k - 1$, và mỗi từ $x_1 \dots x_k$ là một mũi tên từ $x_1 \dots x_{k-1}$ đến $x_2 \dots x_k$. Mỗi đỉnh $w$ có $q$ mũi tên $wa$ đi ra và $q$ mũi tên $aw$ đi vào. Đồ thị liên thông, vì một đường đi có thể thêm từng chữ cái của một từ đích bất kỳ. Theo @lem:cons-directed-euler, nó có một chu trình Euler, với $q^k$ mũi tên. Các chữ cái cuối của các mũi tên tạo thành dãy, như trong chứng minh của @thm:cons-de-bruijn. Với $q = 3$ và $k = 2$, dãy $001021122$ có các cửa sổ $00$, $01$, $10$, $02$, $21$, $11$, $12$, $22$, $20$.
:::

::: solution exr:cons-de-bruijn-three
Cho dãy là $x_1 \dots x_8$ với $x_1 x_2 x_3 = 000$. Nếu $x_4 = 0$, cửa sổ $000$ xuất hiện hai lần, và nếu $x_8 = 0$, cửa sổ $x_8 x_1 x_2$ lại là $000$. Vậy dãy là $0001abc1$, với các cửa sổ $000$, $001$, $01a$, $1ab$, $abc$, $bc1$, $c10$, $100$. Từ $111$ phải là một cửa sổ. Nó có thể là $1ab$ với $a = b = 1$, hoặc $abc$, hoặc $bc1$ với $b = c = 1$.

Nếu $a = b = 1$, thì $c = 1$ làm $111$ xuất hiện hai lần, và $c = 0$ cho $00011101$, thỏa mãn. Nếu $abc = 111$, thì $1ab = 111$ cũng vậy. Nếu $b = c = 1$ và $a = 0$, ta được $00010111$, thỏa mãn. Vậy có đúng hai dãy.
:::

::: solution exr:cons-egyptian-split
(a) $\frac{1}{n + 1} + \frac{1}{n(n + 1)} = \frac{n + 1}{n(n + 1)} = \frac{1}{n}$.

(b) Với $k = 3$, $1 = \frac{1}{2} + \frac{1}{3} + \frac{1}{6}$. Cho $k$ mẫu số khác nhau có tổng 1, cho $d$ là mẫu số lớn nhất, và thay $\frac{1}{d}$ bằng $\frac{1}{d + 1} + \frac{1}{d(d + 1)}$. Vì $d \ge 2$, các mẫu số mới lớn hơn $d$ và khác nhau. Vậy ta được $k + 1$ mẫu số khác nhau, và quy nạp theo $k$ hoàn tất chứng minh.

(c) Cho $1 = \frac{1}{a} + \frac{1}{b}$ với $a < b$. Khi đó $\frac{1}{a} > \frac{1}{2}$, nên $a = 1$, và khi đó $\frac{1}{b} = 0$, điều không thể.
:::

::: solution exr:cons-boxes-finite
Viết trạng thái là danh sách $(b_1, \dots, b_6)$ các số tự nhiên. Một thao tác loại 1 trên $B_j$ giảm $b_j$ đi 1 và chỉ thay đổi $b_{j+1}$, nằm sau. Một thao tác loại 2 trên $B_k$ giảm $b_k$ đi 1 và chỉ thay đổi $b_{k+1}$ và $b_{k+2}$. Trong cả hai trường hợp, vị trí đầu tiên mà hai danh sách khác nhau là vị trí của hộp được chọn, và danh sách mới nhỏ hơn ở đó. Vậy mọi thao tác đều làm giảm trạng thái theo thứ tự của @def:mono-lex. Theo @thm:mono-lex-wellfounded, không có dãy giảm vô hạn, nên mọi dãy thao tác đều hữu hạn.
:::

::: solution exr:cons-knights
Câu trả lời là 32. Một nước đi của quân mã đi từ ô sáng sang ô tối, nên 32 quân mã trên các ô sáng không tấn công nhau. Với cận, chia bàn cờ thành tám mảnh gồm 2 hàng và 4 cột. Trong một mảnh với các ô $(r, c)$, $r \in \{1, 2\}$, $c \in \{1, 2, 3, 4\}$, các cặp

$$
(1, 1)\text{ và }(2, 3), \quad (1, 2)\text{ và }(2, 4), \quad (1, 3)\text{ và }(2, 1), \quad (1, 4)\text{ và }(2, 2)
$$

cách nhau một nước đi của quân mã. Mỗi cặp chứa nhiều nhất một quân mã, nên mỗi mảnh chứa nhiều nhất 4, và cả bàn cờ nhiều nhất 32.
:::

::: solution exr:cons-stones-small
Câu trả lời là $4m^2$. Chứng minh của @prop:cons-stones vẫn đúng khi thay đổi các con số. Có $8m^2$ vị trí với $x + y$ chẵn. Trước lượt thứ $i$ của cô, hai người chơi đã đặt $2(i - 1)$ viên đá, số này nhỏ hơn $8m^2$ với $i \le 4m^2$, nên Amy đặt được ít nhất $4m^2$ viên đá. Bàn chia thành $m^2$ khối 4 nhân 4 vị trí, và do đó thành $4m^2$ chu trình. Với chiến lược của Ben, mỗi chu trình nhận nhiều nhất một viên đá đỏ.
:::

::: solution exr:cons-japanese-four
(a) Các hình tròn đỏ ở các vị trí 1, 1, 3, 1 của các hàng từ 1 đến 4. Một đường đi được cho bởi các vị trí của nó, bắt đầu từ 1 và tăng 0 hoặc 1. Các đường đi $1111$, $1112$, $1122$, $1123$, $1222$, $1223$, $1233$, $1234$ có 3, 2, 2, 2, 1, 1, 2, 2 hình tròn đỏ. Vậy đường đi tốt nhất có 3.

(b) $S_1 = M_1 = 1$. Khi đó $S_2 \ge 1 + 1 + 1 = 3$, và $M_2 \ge 3/2$, nên $M_2 \ge 2$. Khi đó $S_3 \ge 3 + 2 + 1 = 6$ và $M_3 \ge 2$. Khi đó $S_4 \ge 6 + 2 + 1 = 9$ và $M_4 \ge 9/4$, nên $M_4 \ge 3$. Vậy mọi tam giác có 4 hàng đều có một đường đi với 3 hình tròn đỏ, và câu trả lời với $n = 4$ là $3 = \lfloor \log_2 4 \rfloor + 1$.
:::

::: solution exr:cons-coins-best
Lấy một cách trả số tiền $a$ dùng ít đồng xu nhất. Nó có nhiều nhất một đồng 1, vì $1 + 1$ có thể đổi thành $2$. Nó có nhiều nhất hai đồng 2, vì $2 + 2 + 2$ có thể đổi thành $5 + 1$. Nó không có $2 + 2 + 1$, vì có thể đổi thành $5$. Nó có nhiều nhất một đồng 5, vì $5 + 5$ có thể đổi thành $10$. Mỗi lần đổi dùng ít đồng xu hơn. Vậy các đồng xu nhỏ hơn 10 có tổng giá trị nhiều nhất $5 + 2 + 2 = 9$.

Vậy cách trả dùng $\lfloor a/10 \rfloor$ đồng 10, như thuật toán tham lam. Cho $r < 10$ là phần còn lại. Các đồng 1 và 2 cho nhiều nhất $2 + 2 = 4$, nên cách trả dùng một đồng 5 đúng khi $r \ge 5$, như thuật toán tham lam. Phần còn lại $r' \le 4$ được trả bằng nhiều nhất hai đồng 2 và nhiều nhất một đồng 1, không phải $2 + 2 + 1$. Vậy $r' = 4$ là $2 + 2$, $r' = 3$ là $2 + 1$, $r' = 2$ là $2$, và $r' = 1$ là $1$. Đây lại là cách trả tham lam. Vậy thuật toán tham lam là tốt nhất.
:::

::: solution exr:cons-egyptian-code
Có 773 phân số như vậy. Khai triển tham lam của chúng có từ 1 đến 6 số hạng, và 7 phân số cần 6 số hạng: $\frac{27}{29}$, $\frac{30}{31}$, $\frac{33}{41}$, $\frac{34}{41}$, $\frac{36}{41}$, $\frac{35}{47}$ và $\frac{39}{47}$. Mẫu số cuối cùng lớn nhất đến từ

$$
\frac{35}{47} = \frac{1}{2} + \frac{1}{5} + \frac{1}{23} + \frac{1}{832} + \frac{1}{1498987} + \frac{1}{6740884579520}.
$$

Mẫu số cuối cùng có 13 chữ số, nên một chương trình cần các số nguyên lớn hơn 64 bit cho các lần chạy dài hơn, như `Egyptian` đã dùng.
:::

::: hint exr:cons-fleas
Câu trả lời là $k \ge \frac{1}{N - 1}$. Nếu $k \ge \frac{1}{N - 1}$, cho điểm bên trái nhất luôn nhảy qua điểm bên phải nhất. Mỗi khoảng cách mới giữa hai điểm kề nhau bằng $k$ lần tổng của $N - 1$ khoảng cách trước nó, nên ít nhất bằng trung bình của chúng. Sau $N - 1$ bước, mọi khoảng cách đều dương, và từ đó trở đi không khoảng cách nào nhỏ hơn khoảng cách nhỏ nhất trong số chúng. Nếu $k < \frac{1}{N - 1}$, cho $M$ là vị trí lớn nhất, $S$ là tổng các vị trí, $D = NM - S$ và $c = \frac{1}{k} - (N - 1) > 0$. Chứng tỏ rằng một bước nhảy làm $M$ tăng thêm $\delta$ thì làm $D$ giảm ít nhất $c\delta$, và một bước nhảy giữ nguyên $M$ thì làm $D$ giảm. Vậy $M + D/c$ không bao giờ tăng, và $M$ luôn nhỏ hơn giá trị ban đầu của $M + D/c$.
:::

::: hint exr:cons-caro-wei
Thay đổi quy tắc tham lam của @ex:cons-independent: chọn một đỉnh $v$ có bậc nhỏ nhất, và xóa nó cùng các đỉnh kề của nó. Mỗi đỉnh bị xóa $u$ có $d(u) \ge d(v)$, nên các đỉnh bị xóa đóng góp nhiều nhất $(d(v) + 1) \cdot \frac{1}{d(v) + 1} = 1$ vào tổng. Việc xóa đỉnh không làm tăng bậc của các đỉnh khác, nên tổng của đồ thị còn lại ít nhất bằng tổng cũ trừ 1. Dùng quy nạp mạnh theo số đỉnh. Để so sánh, dùng $d(v) \le \Delta$, và xét một hình sao có $n$ đỉnh.
:::

::: hint exr:cons-line-graph
Đọc các cửa sổ $w_1, w_2, \dots, w_{2^k}$ của một dãy theo thứ tự, bắt đầu với $w_1 = 0 \dots 0$. Hai cửa sổ liên tiếp chồng lên nhau ở $k - 1$ chữ cái, nên từ có độ dài $k + 1$ mà chúng phủ là một mũi tên của $D_{k+1}$ từ $w_i$ đến $w_{i+1}$, và cũng từ $w_{2^k}$ đến $w_1$. Với chiều ngược lại, bắt đầu một chu trình Hamilton tại đỉnh $0 \dots 0$ và viết ra chữ cái đầu tiên của mỗi đỉnh. Theo @exr:cons-de-bruijn-three, $D_4$ có 2 chu trình Hamilton.
:::

::: hint exr:cons-prefer-one
Theo quy tắc, không từ nào xuất hiện hai lần. Trước tiên chứng tỏ rằng quá trình chỉ dừng khi $k - 1$ chữ cái cuối của nó đều là 0. Nếu $k - 1$ chữ cái cuối tạo thành một từ $u$ không phải toàn số 0, thì $u$ không xuất hiện ở đầu, nên mỗi lần xuất hiện của $u$ đều có một chữ cái đứng trước. Đếm số lần xuất hiện của $u$ và của các từ $0u$, $1u$, $u0$, $u1$. Tiếp theo, quy tắc chỉ thêm $u0$ khi $u1$ đã xuất hiện. Vậy nếu một từ $xu$ bị thiếu và $u$ không phải toàn số 0, thì $u0$ cũng bị thiếu: đếm lại. Lặp lại bước này cho đến khi từ bị thiếu là $10 \dots 0$. Ở cuối quá trình, từ $0 \dots 0$ có độ dài $k - 1$ xuất hiện ba lần, một lần ở đầu, nên $10 \dots 0$ đã xuất hiện.
:::
