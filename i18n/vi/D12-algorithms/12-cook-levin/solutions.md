---
title: "Lời giải"
source: content/D12-algorithms/12-cook-levin/solutions.md
source_hash: "b7e4bcc0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ckl-sat
1. Không. Bốn mệnh đề tuyển có cả bốn mẫu dấu trên $x_1$ và $x_2$, và mỗi phép gán của hai biến làm một trong số chúng sai.
2. $(\neg x_1 \vee \neg x_2) \wedge (\neg x_1 \vee \neg x_3) \wedge (\neg x_2 \vee \neg x_3)$: mỗi mệnh đề tuyển cấm một cặp biến cùng đúng.
3. Bước 1 tìm thấy mệnh đề tuyển đơn $(\neg x_1)$ và đặt $x_1 = 0$. Sau đó $(x_1 \vee x_2)$ buộc $x_2 = 1$, và $(\neg x_2 \vee x_3)$ buộc $x_3 = 1$. Mọi biến đã có giá trị và không mệnh đề tuyển nào sai, nên lời gọi trả về đúng mà không cần lựa chọn nào.
:::

::: answer chk:ckl-cook-levin
1. $T$ là số lớn hơn trong hai số $q(10) = 100$ và $10 + 1 + 10 = 21$, nên $T = 100$. Bảng cấu hình có 101 hàng, mỗi hàng 101 ô, nên có 10,201 ô.
2. Nếu không có các mệnh đề tuyển này, hàng 0 có thể chứa một xâu như $x\#0\sqcup 1$, với một lỗ hổng trong chứng chỉ. Đây không phải là bắt đầu của một lần chạy trên bất kỳ $x\#y$ nào, và $V$ có thể chấp nhận nó dù $x \notin A$. Các mệnh đề tuyển buộc các ô tự do chứa một xâu $y$ theo sau là các ký hiệu trống.
3. Mọi phép gán thỏa mãn các nhóm 1, 2 và 3 mô tả một lần chạy của $V$ trên một $x\#y$ nào đó, và lần chạy này không chấp nhận. Vậy hàng $T$ không chứa trạng thái chấp nhận nào, và mệnh đề tuyển của nhóm 4 sai. Do đó $\varphi_x$ không thỏa được.
:::

::: answer chk:ckl-three-sat
1. $(x_1 \vee x_2 \vee y_1) \wedge (\neg y_1 \vee x_3 \vee y_2) \wedge (\neg y_2 \vee x_4 \vee x_5)$. Với $t = 4$, đặt $y_i$ đúng với $i \le 2$, nên $y_1 = y_2 = 1$. Hai mệnh đề tuyển đầu đúng nhờ $y_1$ và $y_2$, và mệnh đề tuyển cuối đúng nhờ $x_4$.
2. Giá trị của các biến mới phụ thuộc vào mệnh đề tuyển. Cho $(x_1 \vee x_2 \vee x_3 \vee x_4)$ và $(x_5 \vee x_6 \vee x_7 \vee x_8)$ dùng chung $y_1$. Nếu chỉ $x_1$ và $x_8$ đúng, chuỗi thứ nhất cần $y_1 = 0$ và chuỗi thứ hai cần $y_1 = 1$. Vậy một công thức thỏa được có thể trở thành không thỏa được.
3. Các cung là $\neg x_1 \to x_2$ và $\neg x_2 \to x_1$ cho mệnh đề tuyển thứ nhất, $x_1 \to x_2$ và $\neg x_2 \to \neg x_1$ cho mệnh đề tuyển thứ hai, và $x_2 \to x_1$ và $\neg x_1 \to \neg x_2$ cho mệnh đề tuyển thứ ba. Các thành phần liên thông mạnh là $\{x_1, x_2\}$ và $\{\neg x_1, \neg x_2\}$, nên không biến nào nằm trong thành phần của phủ định của nó. Công thức thỏa được, với $x_1 = x_2 = 1$.
:::

::: answer chk:ckl-independent-set
1. 9 đỉnh và 15 cạnh: 9 cạnh trong các tam giác, và 6 cạnh giữa các literal đối nhau. Chúng nối $x_1$ trong $C_1$ với $\neg x_1$ trong $C_2$ và $C_3$, $\neg x_2$ trong $C_1$ với $x_2$ trong $C_2$, $x_2$ trong $C_2$ với $\neg x_2$ trong $C_3$, và $x_3$ trong $C_1$ và $C_2$ với $\neg x_3$ trong $C_3$.
2. $x_3$ trong $C_1$, $x_3$ trong $C_2$ và $\neg x_2$ trong $C_3$. Nó cho $x_2 = 0$ và $x_3 = 1$, với giá trị bất kỳ của $x_1$.
3. Ba đỉnh của một tam giác kề nhau từng đôi một, nên một tập độc lập chứa nhiều nhất một đỉnh trong số đó. Có $m$ tam giác, nên một tập $m$ đỉnh có nhiều nhất một đỉnh trong mỗi tam giác thì có đúng một đỉnh trong mỗi tam giác.
:::

::: answer chk:ckl-colouring
1. Cạnh tới $B$ cấm màu của $B$, nên mỗi đỉnh literal có màu của $T$ hoặc của $F$. Hai màu này là các giá trị chân lý.
2. Màu bất kỳ. Đỉnh $p$ không thể có màu của $B$, và $q$ không thể có màu của $F$. Các lựa chọn $(p, q) = (T, B)$, $(F, T)$ và $(F, B)$ cho $r$ các màu của $F$, $B$ và $T$.
3. $3 + 2 \cdot 3 + 6 \cdot 3 = 27$.
:::

::: answer chk:ckl-hamiltonian
1. $3 \cdot (3 \cdot 3 + 3) + 3 + 2 = 41$.
2. Bảy phép gán thỏa mãn $C_1$, tức mọi phép gán trừ $x_1 = 0$, $x_2 = 1$, $x_3 = 0$. Mỗi phép gán duyệt các hàng theo các chiều của nó, và ghé thăm $c_1$ bằng một đường vòng từ một hàng có literal đúng.
3. Với hai đỉnh $v_{\mathrm{in}}$ và $v_{\mathrm{out}}$ cho mỗi nút, một chu trình có thể đi vào $v_{\mathrm{in}}$ từ $u_{\mathrm{out}}$ và rời nó tới một $w_{\mathrm{out}}$ nào đó, rồi đi tiếp tới $w_{\mathrm{in}}$. Nó sẽ đi qua $w$ ngược chiều và không đi theo cung nào của $D$. Đỉnh $v_{\mathrm{mid}}$ có bậc 2, nên một chu trình đi qua ba đỉnh của $v$ thành một đoạn liền.
:::

::: answer chk:ckl-subset-sum
1. Với các cột $x_3, x_2, x_1, C_1$ như trong @fig:ckl-subset-sum: $y_1 = 0011$, $z_1 = 0010$, $y_2 = 0101$, $z_2 = 0100$, $y_3 = 1000$, $z_3 = 1001$, $g_1 = h_1 = 0001$, và $t = 1113$.
2. Trong cơ số 2 một vị trí có năm chữ số một sẽ có nhớ sang vị trí tiếp theo, và một tổng có thể bằng $t$ mà các chữ số ở mỗi vị trí không bằng nhau. Cơ số 10 là cơ số thuận tiện đầu tiên lớn hơn 5. Cơ số 6 cũng dùng được.
3. $S = 15$ và $t = 10 \le S$, nên thêm $p = 20$ và $q = 25$. Thể hiện $3, 5, 7, 20, 25$ có tổng 60, và $\{3, 7, 20\}$ và $\{5, 25\}$ đều có tổng 30. Phía của $p$ chứa $3 + 7 = 10$.
:::

::: answer chk:ckl-karp
1. Chẳng hạn phủ tập, phủ chính xác, cây Steiner, tập nút phản hồi và quy hoạch nguyên 0-1.
2. Cách thứ nhất: nó chính xác, và nó tốn thời gian mũ.
3. Với mười mệnh đề tuyển cho mỗi biến, một vài lựa chọn làm nhiều mệnh đề tuyển trở thành mệnh đề tuyển đơn, và lan truyền đơn vị đi tới một mệnh đề tuyển sai ở gần gốc của cây. Cây thấp. Kích thước của nó vẫn tăng theo hàm mũ theo $n$ với một tỉ số cố định, nhưng chậm hơn so với gần ngưỡng.
:::

## Bài tập

::: solution exr:ckl-satisfy
Các mệnh đề tuyển nói $x_1 \to x_3$, $x_2 \to x_3$ và không có cả $x_1$ lẫn $x_2$. Nếu $x_1 = 1$, thì $x_3 = 1$ và $x_2 = 0$. Nếu $x_1 = 0$ và $x_2 = 1$, thì $x_3 = 1$. Nếu $x_1 = x_2 = 0$, mệnh đề tuyển thứ nhất cần $x_3 = 0$. Vậy các phép gán thỏa mãn là $000$, $011$ và $101$, cho $x_1 x_2 x_3$. DPLL đặt $x_1 = 1$. Sau đó lan truyền đơn vị đặt $x_3 = 1$ nhờ mệnh đề tuyển thứ hai và $x_2 = 0$ nhờ mệnh đề tuyển thứ tư. Không mệnh đề tuyển nào sai, nên nó trả về $101$ sau một lựa chọn.
:::

::: solution exr:ckl-graph-hand
Đồ thị có 9 đỉnh và 15 cạnh: 9 cạnh trong các tam giác và 6 cạnh giữa các literal đối nhau. Một tập độc lập là $x_1$ trong $C_1$, $\neg x_2$ trong $C_2$ và $x_1$ trong $C_3$. Nó cho $x_1 = 1$ và $x_2 = 0$, và $x_3$ có thể nhận giá trị bất kỳ. Các đỉnh $x_2$ trong $C_1$, $\neg x_2$ trong $C_2$ và $x_1$ trong $C_3$ có một đỉnh trong mỗi tam giác nhưng không độc lập, vì hai đỉnh đầu đối nhau. Công thức có năm phép gán thỏa mãn, và đồ thị có mười hai tập độc lập gồm ba đỉnh.
:::

::: solution exr:ckl-subset-sum-hand
Với các cột $x_3, x_2, x_1, C_3, C_2, C_1$, các số là $y_1 = 001001$, $z_1 = 001110$, $y_2 = 010010$, $z_2 = 010101$, $y_3 = 100011$, $z_3 = 100100$, $g_1 = h_1 = 000001$, $g_2 = h_2 = 000010$, $g_3 = h_3 = 000100$, và $t = 111333$. Phép gán chọn $y_1$, $y_2$ và $z_3$, với tổng $111111$. Mỗi mệnh đề tuyển có một literal đúng, nên thêm cả hai số bù của mỗi mệnh đề tuyển: $111111 + 222 = 111333$.
:::

::: solution exr:ckl-two-occurrences
Lặp lại các bước sau. Nếu một mệnh đề tuyển rỗng, trả lời không. Nếu không còn mệnh đề tuyển nào, trả lời có. Nếu một biến $x$ chỉ xuất hiện với một dấu, cho nó giá trị làm các literal này đúng, và xóa các mệnh đề tuyển chứa nó. Chúng được thỏa mãn, và $x$ không xuất hiện ở đâu khác. Ngược lại $x$ xuất hiện trong đúng hai mệnh đề tuyển, $C = (x \vee C')$ và $D = (\neg x \vee D')$. Thay chúng bằng mệnh đề tuyển $C' \vee D'$.

Công thức mới thỏa được khi và chỉ khi công thức cũ thỏa được. Một phép gán thỏa mãn $C$ và $D$ làm $C'$ hoặc $D'$ đúng, vì $x$ và $\neg x$ không cùng đúng. Ngược lại, nếu một phép gán làm $C' \vee D'$ đúng, đặt $x = 0$ khi $C'$ đúng, điều này thỏa mãn $D$, và $x = 1$ trong trường hợp còn lại, điều này thỏa mãn $C$. Mệnh đề tuyển mới nhận lấy các lần xuất hiện của $C'$ và $D'$, nên mỗi biến vẫn xuất hiện trong nhiều nhất hai mệnh đề tuyển. Mỗi bước loại bỏ một biến, nên có nhiều nhất $n$ bước, mỗi bước trong thời gian đa thức.
:::

::: solution exr:ckl-colour-search
Nếu $D(G)$ sai, không có phép tô màu nào. Ngược lại, lần lượt với mỗi cặp đỉnh không kề nhau $u, v$, hỏi $D$ về đồ thị có thêm cạnh $uv$, và giữ cạnh đó khi câu trả lời là có. Đồ thị cuối cùng $G^*$ có một phép tô màu với ba màu, và không thể thêm cạnh nào vào $G^*$ mà không mất tính chất này. Lấy một phép tô màu $c$ của $G^*$. Nếu $c(u) \ne c(v)$ và $uv$ không là cạnh, thì $c$ cũng tô màu $G^* + uv$, điều này không thể xảy ra. Vậy hai đỉnh không kề nhau trong $G^*$ khi và chỉ khi chúng có cùng màu. Các lớp không kề nhau có nhiều nhất ba lớp, và tô mỗi lớp bằng một màu cho một phép tô màu của $G^*$, và do đó của $G$. Thuật toán thực hiện nhiều nhất $n(n - 1)/2 + 1$ lời gọi.
:::

::: solution exr:ckl-bin-packing
Với PARTITION, cho $S$ là tổng các số. Nếu $S$ lẻ, ánh xạ thể hiện thành một thể hiện không cố định của SUBSET-SUM. Ngược lại ánh xạ nó thành chính các số đó với đích $S/2$: một tập có tổng $S/2$ là một phía của một phân hoạch. BIN-PACKING thuộc NP, với thùng của mỗi đồ vật làm chứng chỉ. Để chứng minh tính khó, ánh xạ một thể hiện của PARTITION có tổng chẵn $S$ thành cùng các kích thước, $b = 2$ và $C = S/2$. Hai thùng sức chứa $S/2$ chứa các đồ vật có tổng kích thước $S$ chỉ khi cả hai đều đầy, nên một cách xếp là một phân hoạch. Các tổng lẻ đi tới một thể hiện không cố định.
:::

::: solution exr:ckl-ham-path
HAM-PATH thuộc NP, với đường đi làm chứng chỉ. Cho $G$ có $n \ge 3$ đỉnh, và chọn một đỉnh $v$. Dựng $G'$ từ $G$ bằng cách thêm một đỉnh $v'$ có cùng các láng giềng như $v$, một đỉnh $s$ chỉ nối với $v$, và một đỉnh $t$ chỉ nối với $v'$. Nếu $v, u_1, \dots, u_{n-1}, v$ là một chu trình Hamilton của $G$, thì $s, v, u_1, \dots, u_{n-1}, v', t$ là một đường đi Hamilton của $G'$, vì $u_{n-1}$ là một láng giềng của $v$ và do đó của $v'$. Ngược lại, $s$ và $t$ có bậc 1, nên một đường đi Hamilton của $G'$ nhận chúng làm hai đầu. Nó có dạng $s, v, u_1, \dots, u_{n-1}, v', t$, trong đó $u_1, \dots, u_{n-1}$ là các đỉnh khác của $G$. Khi đó $u_{n-1}$ là một láng giềng của $v'$, nên của $v$, và $v, u_1, \dots, u_{n-1}, v$ là một chu trình Hamilton của $G$.
:::

::: solution exr:ckl-start-clauses
Với $n = 1$, ô 0 chứa $(q_0, 1)$ và ô 1 chứa $\#$. Các ô 2 và 3 tự do, và các ô 4 và 5 chứa ký hiệu trống. Các mệnh đề tuyển là các mệnh đề tuyển đơn $(z_{0,0,(q_0,1)})$, $(z_{0,1,\#})$, $(z_{0,4,\sqcup})$ và $(z_{0,5,\sqcup})$, các mệnh đề tuyển $(z_{0,j,0} \vee z_{0,j,1} \vee z_{0,j,\sqcup})$ với $j = 2, 3$, và $(\neg z_{0,2,\sqcup} \vee z_{0,3,\sqcup})$. Đó là 7 mệnh đề tuyển. Cùng với nhóm 1, các ô tự do chứa $\sqcup\sqcup$, $0\sqcup$, $1\sqcup$ hoặc một trong bốn xâu gồm hai bit. 7 cách điền này ứng với 7 chứng chỉ có độ dài nhiều nhất 2: xâu rỗng, 0, 1, 00, 01, 10 và 11.
:::

::: solution exr:ckl-three-cells
Cho $\delta(r, s) = (r', s', \mathrm{R})$. Lấy một hàng có $(r, s)$ ở ô $j - 1$, ký hiệu $b$ ở ô $j$ và $c$ ở ô $j + 1$. Lấy một hàng thứ hai có $s$ ở ô $j - 1$, cùng $b$ và $c$, và đầu đọc tại một ô $h \ge j + 2$. Trong cấu hình kế tiếp của hàng thứ nhất ô $j$ chứa $(r', b)$, và trong cấu hình kế tiếp của hàng thứ hai nó chứa $b$. Hai hàng trùng nhau ở các ô $j$ và $j + 1$, nên một quy tắc chỉ nhìn các ô này không thể xác định ô $j$ của hàng tiếp theo. Theo ví dụ đối xứng với một bước sang trái, ô $j + 1$ cũng cần thiết.

Với các bước chuyển có $D = \mathrm{S}$, thay đổi trường hợp 2 của quy tắc: $\nu = (r', s')$ khi $D = \mathrm{S}$ hoặc khi đầu đọc không thể di chuyển. Trường hợp 3 không đổi, vì một đầu đọc đứng yên không đi vào ô láng giềng. Trong chứng minh, một bước với $D = \mathrm{S}$ chỉ thay đổi ô $h$, mà trường hợp 2 cho, và mọi ô khác giữ ký hiệu của chúng theo trường hợp cuối của 3.
:::

::: solution exr:ckl-set-cover
Cả hai bài toán đều thuộc NP, với các tập hoặc các đỉnh được chọn làm chứng chỉ. Ánh xạ một đồ thị $G$ và $k$ thành SET-COVER với $U$ là tập các cạnh, một tập $S_v$ gồm các cạnh tại $v$ cho mỗi đỉnh $v$, và cùng $k$. Một tập đỉnh $C$ phủ mọi cạnh khi và chỉ khi các tập $S_v$ với $v \in C$ có hợp bằng $U$.

Với DOMINATING-SET, xóa các đỉnh cô lập của $G$, và với mỗi cạnh $uv$ thêm một đỉnh mới $w_{uv}$ nối với $u$ và $v$. Gọi kết quả là $G'$, và giữ $k$. Một phủ đỉnh $C$ của $G$ là một tập trội của $G'$: mỗi đỉnh cũ nằm trên một cạnh, nên nó thuộc $C$ hoặc có một láng giềng trong $C$, và mỗi $w_{uv}$ có $u$ hoặc $v$ trong $C$. Ngược lại, cho $D$ là một tập trội của $G'$. Thay mỗi $w_{uv}$ trong $D$ bằng $u$. Tập mới không lớn hơn và vẫn là tập trội. Khi đó mỗi $w_{uv}$ bị trội bởi $u$ hoặc $v$, đỉnh nằm trong tập, nên tập là một phủ đỉnh của $G$ gồm nhiều nhất $k$ đỉnh.
:::

::: solution exr:ckl-planar
3-COLOURING của đồ thị phẳng thuộc NP. Vẽ $G$ trên mặt phẳng với các đỉnh ở vị trí tổng quát và các cạnh là các đoạn thẳng. Khi đó hai cạnh cắt nhau tại nhiều nhất một điểm, không có ba cạnh nào đi qua một điểm, và có nhiều nhất $m^2$ chỗ cắt nhau. Lấy một cạnh $uv$, và cho nó cắt các cạnh khác tại các điểm $1, \dots, r$, theo thứ tự từ $u$. Đặt một bản sao $H_i$ của khối ghép tại điểm $i$, với $W$ và $E$ dọc theo $uv$. Đồng nhất $W$ của $H_1$ với $u$ và $E$ của $H_i$ với $W$ của $H_{i+1}$, và nối $E$ của $H_r$ với $v$ bằng một cạnh. Mỗi khối ghép nằm trên hai cạnh, và cạnh cắt đi qua nó từ $N$ tới $S$ theo cùng cách. Kết quả $G'$ là phẳng và có kích thước đa thức.

Trong một phép tô màu của $G'$, các đỉnh $W$ và $E$ của mỗi khối ghép có cùng màu. Vậy $E$ của $H_r$ có màu của $u$, và cạnh cuối cùng cho $u$ và $v$ các màu khác nhau. Do đó phép tô màu thu hẹp thành một phép tô màu của $G$. Ngược lại, một phép tô màu $c$ của $G$ cho các đỉnh $W$ và $E$ trên cạnh $uv$ màu $c(u)$, và khối ghép mở rộng các màu này. Đỉnh $E$ của $H_r$ có màu $c(u) \ne c(v)$, nên cạnh cuối cùng không vi phạm.
:::

::: solution exr:ckl-four-occurrences
Bài toán thuộc NP. Cho $\varphi$ là một công thức của 3-SAT, và cho $x$ xuất hiện trong $k \ge 2$ mệnh đề tuyển. Thay các lần xuất hiện của nó bằng các biến mới $x_1, \dots, x_k$, mỗi biến cho một mệnh đề tuyển. Thêm các mệnh đề tuyển $(\neg x_i \vee x_{i+1} \vee f_i)$ với $i = 1, \dots, k$, với $x_{k+1} = x_1$ và một biến mới $f_i$ cho mỗi mệnh đề tuyển, và năm mệnh đề tuyển
$$
(\neg f_i \vee p_i \vee q_i),\ (\neg f_i \vee \neg p_i \vee r_i),\ (\neg f_i \vee \neg q_i \vee \neg r_i),\ (p_i \vee \neg q_i \vee r_i),\ (\neg p_i \vee q_i \vee \neg r_i),
$$
với ba biến mới $p_i, q_i, r_i$. Với $f_i = 1$ năm mệnh đề tuyển không thể cùng đúng: ba mệnh đề tuyển đầu loại $p_i = q_i = 0$, $p_i = 1, r_i = 0$ và $q_i = r_i = 1$, và hai mệnh đề tuyển cuối loại hai phép gán còn lại $010$ và $101$ của $p_i q_i r_i$. Với $f_i = 0$, $p_i = q_i = r_i = 0$ thỏa mãn chúng. Vậy năm mệnh đề tuyển buộc $f_i = 0$, và khi đó chu trình các mệnh đề tuyển nói $x_1 \to x_2 \to \dots \to x_k \to x_1$, nên mọi $x_i$ bằng nhau. Công thức mới thỏa được khi và chỉ khi $\varphi$ thỏa được.

Mỗi $x_i$ xuất hiện trong 3 mệnh đề tuyển, mỗi $f_i$ trong 4, và mỗi biến trong $p_i, q_i, r_i$ trong 4. Mỗi mệnh đề tuyển có ba literal trên ba biến khác nhau, và kích thước là $O(|\varphi|)$.
:::

::: solution exr:ckl-integer-programs
Nó thuộc NP, với $x$ làm chứng chỉ. Với một công thức của 3-SAT có các biến $x_1, \dots, x_n$, viết một hàng cho mỗi mệnh đề tuyển: tổng của $x_i$ trên các literal dương của nó và của $1 - x_i$ trên các literal âm của nó phải ít nhất bằng 1. Chuyển các hằng số sang vế phải cho một hàng của $A$ với các phần tử $1$, $-1$ và $0$, và một phần tử của $b$ bằng 1 trừ số literal âm. Một vectơ trong $\{0, 1\}^n$ thỏa mãn hàng khi và chỉ khi phép gán làm một literal của mệnh đề tuyển đúng.
:::

::: solution exr:ckl-cook-paper
Cook gọi một tập $S$ là P-quy dẫn được về $T$ nếu một máy truy vấn quyết định $S$ trong thời gian đa thức với một oracle cho $T$. Điều này cho phép nhiều câu hỏi tới $T$ và bất kỳ cách dùng nào của các câu trả lời, trong khi $\le_p$ cho phép một câu hỏi và trả về câu trả lời của nó. Mọi tập $\le_p$-quy dẫn được đều P-quy dẫn được, và các phép P-quy dẫn cũng quy dẫn một tập về phần bù của nó. Cook chứng minh rằng mọi tập được chấp nhận bởi một máy không tất định trong thời gian đa thức đều P-quy dẫn được về các hằng đúng ở dạng chuẩn tuyển. Một công thức ở dạng DNF là hằng đúng khi và chỉ khi phủ định của nó, một công thức ở dạng CNF, không thỏa được. Vậy tập của ông là phần bù của CNF-SAT, sai khác phép phủ định này, và chứng minh của ông viết một công thức cho một lần chạy, như trong @thm:ckl-cook-levin. Ông chứng minh rằng các hằng đúng với nhiều nhất ba literal trong mỗi hạng tử, và các cặp đồ thị mà đồ thị thứ nhất đẳng cấu với một đồ thị con của đồ thị thứ hai, cũng khó như vậy.
:::

::: solution exr:ckl-karp-paper
Với CLIQUE, Karp lấy một đỉnh cho mỗi cặp gồm một literal và một mệnh đề tuyển chứa nó, với $k$ là số mệnh đề tuyển. Hai đỉnh được nối khi các mệnh đề tuyển của chúng khác nhau và các literal của chúng không đối nhau. Đây là phần bù của $G_\varphi$ của @prop:ckl-independent-set, nên hai phép quy dẫn khớp nhau, sai khác @prop:npc-independent-clique. Với CHROMATIC NUMBER, với $n \ge 4$ biến, ông lấy các đỉnh $v_i$, $x_i$ và $\bar x_i$ cho mỗi biến và $c_j$ cho mỗi mệnh đề tuyển. Các $v_i$ tạo thành một clique. Mỗi $v_i$ được nối với $x_j$ và $\bar x_j$ với $j \ne i$, mỗi $x_i$ với $\bar x_i$, và mỗi $c_j$ với các literal không thuộc $C_j$. Câu hỏi là một phép tô màu với $n + 1$ màu. Màu $i$ trên $x_i$ hoặc $\bar x_i$ đánh dấu literal đúng, và literal kia nhận màu thêm. Đỉnh $c_j$ cần màu của một literal đúng của $C_j$. Vậy số màu tăng theo $n$, trong khi @thm:ckl-colouring dùng ba màu. Với 0-1 INTEGER PROGRAMMING, Karp viết một bất đẳng thức cho mỗi mệnh đề tuyển, giống như @exr:ckl-integer-programs.
:::

::: solution exr:ckl-levin-paper
Theo nghĩa của Levin, một bài toán tìm kiếm hỏi, với một $x$ cho trước, một $y$ nào đó có độ dài bị chặn bởi một đa thức theo $|x|$ với một quan hệ $R(x, y)$ được kiểm tra trong thời gian đa thức. Một bài toán tìm kiếm là phổ dụng nếu mọi bài toán như vậy quy dẫn về nó, với một ánh xạ cho các thể hiện và một ánh xạ cho các lời giải theo chiều ngược lại, cả hai trong thời gian đa thức. Ghi chú của ông phát biểu rằng một số bài toán là phổ dụng, trong đó có bài toán phủ một tập hữu hạn bằng các tập con cho trước. Một bài toán tìm kiếm phổ dụng cho một bài toán quyết định NP-đầy đủ: có $y$ nào không? Một thủ tục cho bài toán tìm kiếm cũng quyết định nó. Với chiều ngược lại, @thm:npc-search-decision chỉ ra rằng với CLIQUE một thủ tục quyết định tìm được một lời giải với $n + 1$ lời gọi. Điều tương tự đúng với mọi bài toán NP-đầy đủ, vì các câu hỏi “có một lời giải bắt đầu bằng các bit này không?” thuộc NP và quy dẫn về nó. Levin cũng chỉ ra rằng một bài toán tìm kiếm loại này có một thuật toán tối ưu sai khác một thừa số hằng, không kể thời gian kiểm tra một lời giải. Thuật toán chạy song song mọi chương trình và kiểm tra các đầu ra của chúng.
:::

::: solution exr:ckl-tovey-paper
Cho mỗi mệnh đề tuyển có ba literal trên ba biến khác nhau, và cho mỗi biến xuất hiện trong nhiều nhất ba mệnh đề tuyển. Dựng đồ thị hai phía với các mệnh đề tuyển ở một phía và các biến ở phía kia, với một cạnh khi biến xuất hiện trong mệnh đề tuyển. Một tập $X$ các mệnh đề tuyển có $3|X|$ cạnh, và mỗi láng giềng của nó nhận nhiều nhất ba cạnh trong số đó, nên $X$ có ít nhất $|X|$ láng giềng. Theo định lý Hall (@thm:hall) đồ thị có một cặp ghép phủ mọi mệnh đề tuyển. Cho mỗi biến được ghép giá trị làm literal của nó trong mệnh đề tuyển của nó đúng, và cho các biến khác giá trị bất kỳ. Khi đó mỗi mệnh đề tuyển có một literal đúng. Một cặp ghép của một đồ thị hai phía được tìm trong thời gian đa thức, chẳng hạn bằng các luồng của Chương 9, nên điều này cho một phép gán thỏa mãn trong thời gian đa thức.
:::

::: solution exr:ckl-threshold
Chúng tôi chạy `TestThreshold` bằng `go test -run Threshold -v -threshold` trên một máy chủ Linux với Go 1.26, với 400 công thức ở mỗi tỉ số. Bảng cho tỉ lệ các công thức thỏa được, và trong ngoặc là thời gian trung bình cho mỗi công thức để sinh công thức và chạy `DPLL`.

| $r$ | $n = 10$ | $n = 20$ | $n = 40$ |
|---|---|---|---|
| 2.0 | 1.000 (0.03 ms) | 1.000 (0.4 ms) | 1.000 (0.6 ms) |
| 3.0 | 0.993 (0.12 ms) | 1.000 (0.4 ms) | 1.000 (1.7 ms) |
| 3.5 | 0.960 (0.06 ms) | 0.988 (0.4 ms) | 0.998 (2.8 ms) |
| 4.0 | 0.850 (0.08 ms) | 0.860 (0.8 ms) | 0.848 (6.8 ms) |
| 4.5 | 0.660 (0.10 ms) | 0.530 (0.8 ms) | 0.380 (9.6 ms) |
| 5.0 | 0.505 (0.33 ms) | 0.330 (0.8 ms) | 0.138 (5.8 ms) |
| 5.5 | 0.278 (0.33 ms) | 0.120 (1.2 ms) | 0.010 (5.8 ms) |
| 6.0 | 0.225 (0.96 ms) | 0.062 (1.1 ms) | 0.005 (4.2 ms) |
| 7.0 | 0.072 (0.19 ms) | 0.003 (0.6 ms) | 0.000 (3.9 ms) |

Tỉ lệ giảm từ gần 1 xuống gần 0 giữa $r = 3.5$ và $r = 6$. Các đường cong cắt nhau gần $r = 4$, và sự sụt giảm dốc hơn khi $n$ tăng. Với $n = 40$ nó nằm giữa $r = 4$ và $r = 5$, phù hợp với ngưỡng gần $4.27$. Thời gian của các lần chạy nhỏ có nhiễu, nhưng với $n = 40$ tỉ số chậm nhất là $4.5$, gần chỗ sụt giảm.

Hàm kiểm thử `TestThreshold` chạy trước lượt quét với $n = 20$ mà @sec:ckl-karp trích dẫn, rồi mới chạy bảng, nên cột $n = 20$ là một mẫu thứ hai gồm 400 công thức ở mỗi tỉ số. Các tỉ lệ của nó khác các tỉ lệ của mục đó tối đa 0.067, tại $r = 5$. Hai mẫu gồm 400 công thức thường khác nhau cỡ này.
:::
