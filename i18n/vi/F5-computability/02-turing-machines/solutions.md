---
title: Lời giải
source: content/F5-computability/02-turing-machines/solutions.md
source_hash: "1394e756"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:turm-analysis
1. Người đó phải nhớ phép nhớ, $0$ hoặc $1$, và họ đang ở đâu trong phương pháp: đang cộng một cột, hoặc đã xong. Vài trạng thái là đủ, bất kể độ dài của các số. Bản thân các chữ số, và các chữ số của tổng, được viết ra: hai mươi chữ số là nhiều hơn hẳn những gì một trạng thái tinh thần giữ được, và các số dài hơn sẽ cần nhiều hơn.
2. Các ký hiệu mà một người phân biệt được một cách chắc chắn nằm cách nhau một khoảng nhỏ nhất nào đó, và một ô vuông chỉ có chỗ cho hữu hạn hình dạng như vậy. Một số $20$ chữ số là một từ gồm $20$ ký hiệu. Người đó đọc nó từng chữ số một, và chỉ phân biệt hai số như vậy bằng cách đọc chữ số ở chỗ chúng khác nhau.
3. Người đó đọc ký hiệu đầu tiên, nhớ nó trong trạng thái tinh thần, và đi từng ô vuông tới cuối từ, nơi ký hiệu cuối cùng được đọc và so sánh. Một dấu trên giấy có thể ghi lại các ký hiệu nào đã được so sánh. Đây là kế hoạch của máy Pal của @sec:turm-examples.
:::

::: answer chk:turm-machine
1. Các cấu hình là $q_0\,1$, $1\,q_0\,\sqcup$, $11\,q_1\,\sqcup$, $1\,q_2\,1$, $q_3\,1$, $q_3\,\sqcup 1$ và $h\,1$. Lần chạy mất $6$ bước, và $2 \cdot 1 + 2 \cdot 0 + 4 = 6$.
2. Trên từ rỗng, đầu đọc đọc $\sqcup$ mãi mãi và dịch sang phải mãi mãi, nên lần chạy không bao giờ dừng. Trên $1$, máy không có hàng nào cho $(q_0, 1)$, nên nó dừng ngay, với $1$ dưới đầu đọc. Trên $1^x$, nó dừng ngay khi $x \ge 1$, với đầu ra $1^x$. Vậy nó tính hàm bộ phận bằng $x$ với $x \ge 1$ và không xác định tại $0$.
3. Nó là $01\,q\,\sqcup$. Nội dung từ ô đầu tiên không trống, ô $0$, tới ô bên trái đầu đọc là $01$. Không ô nào bên phải đầu đọc chứa một ký hiệu, nên $v$ là ký hiệu trống dưới đầu đọc.
:::

::: answer chk:turm-examples
1. Trên $0111$, $w = 0\,1^3$ và lần chạy mất $2 \cdot 4 + 2 = 10$ bước và để lại $1000$. Trên $111 = 1^3$, nó mất $2 \cdot 3 + 3 = 9$ bước và để lại $1000$, dài hơn một ký hiệu.
2. Các hàng là $q_0\,0110$, $r_0\,110$, $1\,r_0\,10$, $11\,r_0\,0$, $110\,r_0\,\sqcup$ và $11\,t_0\,0$. Ở hàng đầu tiên, đầu đọc ở trên ô $0$; ở hàng thứ hai, ô $0$ trống và đầu đọc ở trên ô $1$.
3. Trên các từ có ký hiệu đầu và ký hiệu cuối khác nhau, như $01000$: vòng đầu tiên tìm ra chỗ không khớp, việc này tốn $2m + 2 = 12$ bước với $m = 5$. Mọi từ khác độ dài $5$ mất trước hết một vòng $2 \cdot 5 + 1 = 11$ bước rồi ít nhất $2$ bước nữa.
:::

::: answer chk:turm-variants
1. Ô $-3 = -2 - 1$ được giữ bởi ô $2$ của $M'$, trên rãnh dưới. Một bước sang trái của $M$ đưa nó tới $-4 = -3 - 1$, trên rãnh dưới của ô $3$, nên đầu đọc của $M'$ dịch sang phải.
2. $\ell = 3$, vì $2^2 = 4 < 5 \le 8 = 2^3$. Một bước của $M$ tốn nhiều nhất $3 \cdot 3 + 2 = 11$ bước của $M_2$.
3. $(28 + 1)(2 \cdot 8 + 2 \cdot 28 + 2 \cdot 2 + 5) + 2 \cdot 8 + 3 = 29 \cdot 81 + 19 = 2368$. Gói đếm được $651$, ít hơn một phần ba của cận: các đầu đọc của Pal2 ở lại trong các ô của đầu vào, nên phần lớn các vòng không dịch các dấu đầu mút ra phía ngoài.
:::

::: answer chk:turm-equivalence
1. Băng là $\$\#11\#1\#$, vì $R_0$ là một khối rỗng. Sau $\mathrm{dec}(1, k)$, nó là $\$\#1\#1\#$, và máy chuyển sang trạng thái của lệnh tiếp theo.
2. Đầu đọc đọc $a = 19 \bmod 3 = 1$ và viết $b = 0$. Khi đó $L' = \lfloor 5 / 3 \rfloor = 1$ và $R' = 3 (19 - 1 + 0) + (5 \bmod 3) = 54 + 2 = 56$. Trên băng, các ô bên trái đầu đọc chứa $2, 1$ và các ô từ đầu đọc trở đi chứa $1, 0, 2$; sau khi viết, chúng chứa $0, 0, 2$. Đầu đọc dịch lên ô chứa $2$, nên các ô từ đầu đọc trở đi là $2, 0, 0, 2$, tức là $2 + 2 \cdot 27 = 56$, và ô duy nhất bên trái nó chứa $1 = L'$.
3. $N = 2^1 \cdot 3^0 \cdot 5^2 = 50$. Sau $\mathrm{inc}(1)$, nó là $3 \cdot 50 = 150$.
:::

::: answer chk:turm-busy-beaver
1. $\bigl(4 \cdot 3\bigr)^{4} = 20\,736$. Một bước viết một ký hiệu, nên sau $t$ bước có nhiều nhất $t$ ô chứa $1$. Do đó một máy để lại $\Sigma(n)$ chữ số một đã mất ít nhất $\Sigma(n)$ bước, và $S(n) \ge \Sigma(n)$.
2. Lần chạy là $A$ trên ký hiệu trống, rồi $B$, $A$, $B$, $A$, $B$, và bước cuối cùng đi vào $H$: $6$ bước, với $1111$ trên băng. Đây là máy vô địch với hai trạng thái: $\Sigma(2) = 4$ và $S(2) = 6$.
3. Cho $M$ để lại $\Sigma(n)$ chữ số một, và cho hàng $q, a \mapsto b, D, H$ là hàng mà qua đó nó dừng. Gửi hàng đó tới một trạng thái mới $X$ thay cho $H$, và cho $X$ các hàng $X, 1 \mapsto 1, \mathrm{R}, X$ và $X, \sqcup \mapsto 1, \mathrm{R}, H$. Khi đó $X$ đi sang phải qua các chữ số $1$ tới ký hiệu trống đầu tiên, viết $1$ vào đó và dừng. Có hữu hạn chữ số $1$, nên nó tìm được một ký hiệu trống, và máy mới để lại $\Sigma(n) + 1$ chữ số một.
:::

## Bài tập

::: solution exr:turm-succ-trace
Trên $111$, các cấu hình là $\mathit{right}\,111$, $1\,\mathit{right}\,11$, $11\,\mathit{right}\,1$, $111\,\mathit{right}\,\sqcup$, $11\,\mathit{carry}\,1$, $1\,\mathit{carry}\,10$, $\mathit{carry}\,100$, $\mathit{carry}\,\sqcup 000$, $\mathit{back}\,\sqcup 1000$ và $h\,1000$: $9 = 2 \cdot 3 + 3$ bước.

Trên $1000$, chúng là $\mathit{right}\,1000$, $1\,\mathit{right}\,000$, $10\,\mathit{right}\,00$, $100\,\mathit{right}\,0$, $1000\,\mathit{right}\,\sqcup$, $100\,\mathit{carry}\,0$, $10\,\mathit{back}\,01$, $1\,\mathit{back}\,001$, $\mathit{back}\,1001$, $\mathit{back}\,\sqcup 1001$ và $h\,1001$: $10 = 2 \cdot 4 + 2$ bước, và $s = 0$ trong chứng minh của @prop:turm-binary-successor.
:::

::: solution exr:turm-erase
Trong $q_0$, mỗi ký hiệu bị xóa và đầu đọc đi tiếp, một bước cho mỗi ký hiệu. Trên ký hiệu trống đầu tiên, ô $n$, máy dịch sang phải thêm một lần và dừng trong $h$. Vậy nó dừng sau $n + 1$ bước với mọi ô trống. Đầu ra được đọc từ đầu đọc tới ký hiệu trống đầu tiên, nên nó là từ rỗng: Erase tính hàm hằng $w \mapsto \varepsilon$.
:::

::: solution exr:turm-add-proof
Cho đầu vào là $1^x \sqcup 1^y$ trên các ô $0, \dots, x + y$. Trong $q_0$, máy đi qua $x$ chữ số một trong $x$ bước. Trên ký hiệu trống ở ô $x$, nó viết $1$ và chuyển sang $q_1$, $1$ bước. Lúc này các ô $0, \dots, x + y$ đều chứa $1$. Trong $q_1$, nó đi qua $y$ chữ số một trên các ô $x + 1, \dots, x + y$ trong $y$ bước và quay lại trên ký hiệu trống ở ô $x + y + 1$, $1$ bước. Trong $q_2$, nó xóa số $1$ ở ô $x + y$, $1$ bước. Trong $q_3$, nó đi sang trái qua các ô $x + y - 1, \dots, 0$, các ô này chứa $1$, trong $x + y$ bước, và quay lại trên ký hiệu trống ở ô $-1$, $1$ bước, việc này đặt nó vào $h$ trên ô $0$. Băng chứa $1^{x + y}$ trên các ô $0, \dots, x + y - 1$ và các ký hiệu trống ở chỗ khác. Tổng là $x + 1 + y + 1 + 1 + (x + y) + 1 = 2x + 2y + 4$.

Khi $x = y = 0$, băng trống. Lần chạy là $q_0\,\sqcup$, $1\,q_1\,\sqcup$, $q_2\,1$, $q_3\,\sqcup$, $h\,\sqcup$: số $1$ viết ở ô $0$ lại bị xóa, và máy dừng trên ô $0$ sau $4$ bước với đầu ra rỗng, tức là số $0$. Phép đếm ở trên vẫn đúng với $x + y - 1 = -1$, một lần đi rỗng.
:::

::: solution exr:turm-shift
Mang ký hiệu vừa đọc trong trạng thái. Các hàng là $q_0, a \mapsto \sqcup, \mathrm{R}, c_a$ với $a \in \{ 0, 1 \}$, $q_0, \sqcup \mapsto \sqcup, \mathrm{R}, h$; $c_a, e \mapsto a, \mathrm{R}, c_e$ với $a, e \in \{ 0, 1 \}$; $c_a, \sqcup \mapsto a, \mathrm{L}, b$; và $b, e \mapsto e, \mathrm{L}, b$, $b, \sqcup \mapsto \sqcup, \mathrm{R}, h$. Trong $c_a$, máy viết ký hiệu nó đang mang và nhặt ký hiệu nó đã đọc. Trên một từ độ dài $n \ge 1$, nó mất $n + 1$ bước sang phải và $n$ bước quay lại, tất cả là $2n + 1$; trên từ rỗng nó mất $1$ bước. Khi thêm $\$$ và $\#$ vào bảng chữ cái, cùng các hàng đó là phép dịch của @alg:turm-from-regm.
:::

::: solution exr:turm-copy-count
Cho $w = a_0 \cdots a_{n - 1}$. Khẳng định: trước vòng $j$, với $0 \le j < n$, các ô $0, \dots, n - 1$ chứa $w$ và ô $n$ trống. Các ô $n + 1, \dots, n + j$ chứa bản sao $a_0 \cdots a_{j - 1}$, và máy ở trong $q_0$ trên ô $j$. Vòng $j$ đánh dấu $a_j$ trong $1$ bước, đi qua $n - j - 1$ ô tới ô $n$, qua khoảng trống trong $1$ bước, và qua $j$ ô của bản sao; nó viết $a_j$ lên ô $n + j + 1$ trong $1$ bước. Tổng cộng là $n + 2$ bước. Khi quay lại, $b$ đi qua $j$ ô cũ hơn của bản sao và chuyển thành $a$ trên khoảng trống, $j + 1$ bước; $a$ đi qua $n - j - 1$ ô của $w$ và khôi phục dấu đánh dấu trong $1$ bước. Tổng cộng là $n + 1$ bước, và máy ở trong $q_0$ trên ô $j + 1$, như khẳng định cần cho $j + 1$. Một vòng tốn $2n + 3$ bước.

Sau vòng $n - 1$, máy ở trong $q_0$ trên khoảng trống. Nó chuyển thành $e$, $1$ bước, đi sang trái qua $n$ ô của $w$, và quay lại trên ô $-1$ thành $h$ trên ô $0$, $n + 1$ bước. Tổng là $n(2n + 3) + n + 2 = 2n^2 + 4n + 2 = 2(n + 1)^2$.
:::

::: solution exr:turm-unary-binary
1. Viết $0$ bên trái đầu vào, cách một ký hiệu trống, làm bộ đếm. Rồi lặp lại: đi sang phải tới số $1$ cuối cùng của đầu vào và xóa nó; đi sang trái tới bộ đếm và chạy Succ trên nó, kết thúc trên ký hiệu đầu tiên của nó. Khi lần đi sang phải không tìm thấy số $1$ nào còn lại, xóa khoảng trống và dừng trên bộ đếm. Sau $j$ vòng, bộ đếm chứa chữ số viết của $j$, nên ở cuối nó chứa chữ số viết của $x$. Một vòng tốn $O(x + \log x)$ bước, nên máy mất $O(x^2)$ bước.
2. Lặp lại: nếu chữ số viết là $0$, xóa nó và dừng trên khối các chữ số $1$ ở bên phải nó; nếu không, trừ $1$ từ nó và thêm một số $1$ vào một khối đơn phân ở bên phải nó. Phép trừ là Succ với vai trò của $0$ và $1$ đổi cho nhau. Một chữ số không ở đầu bị xóa khi nó xuất hiện. Sau $x$ vòng, chữ số viết là $0$ và khối là $1^x$.
3. Nếu $M$ tính $f$ trong hệ đơn phân, thì máy đổi hệ nhị phân thành hệ đơn phân, chạy $M$ rồi đổi ngược lại sẽ tính $f$ trong hệ nhị phân, bằng cách chạy ba máy lần lượt cái này sau cái kia. Điều kiện đầu ra của @def:turm-computable, rằng mọi ô khác phải trống, là điều cho phép mỗi máy bắt đầu ở chỗ máy trước dừng. Chiều kia tương tự với các phép đổi theo thứ tự ngược lại.
:::

::: solution exr:turm-anbn
Trong $q_0$, một $a$ bị xóa và máy đi sang phải trong $r$ tới cuối, chuyển thành $t$, và xóa một $b$ ở đó. Rồi $k$ đi ngược lại tới ký hiệu đầu tiên còn lại và chuyển sang $q_0$. Một ký hiệu trống trong $q_0$ có nghĩa là mọi ký hiệu đã được ghép cặp, nên máy viết $1$. Một $b$ trong $q_0$, hoặc một $a$ hay một ký hiệu trống trong $t$, có nghĩa là có chỗ không khớp: máy xóa phần còn lại và viết $0$. Đây là bảng của AnBn trong gói. Mỗi vòng bỏ $a$ ở đầu và $b$ ở cuối, và $w = a\,u\,b$ thuộc tập đúng khi $u$ thuộc tập, điều này cho tính đúng bằng quy nạp theo độ dài. Trên $a^m b^m$, một vòng tốn $1 + (2m - 1) + 1 + 1 + (2m - 2) + 1 = 4m + 1$ bước, và phần cuối tốn $2$. Vậy lần chạy trên $a^n b^n$ mất $\sum_{m = 1}^{n} (4m + 1) + 2 = 2n^2 + 3n + 2$ bước, có cấp $n^2$.
:::

::: solution exr:turm-bounded-space
1. Cho $m = n + 2c + 1$. Mọi ô ngoài $-c, \dots, n + c$ đều trống lúc bắt đầu và không bao giờ được ghé qua, nên nó vẫn trống. Khi đó một cấu hình của lần chạy được xác định bởi trạng thái, vị trí của đầu đọc trong $m$ ô, và nội dung của $m$ ô: có nhiều nhất $N = |Q| \cdot m \cdot |\Gamma|^m$ cấu hình. Nếu lần chạy mất $N$ bước, thì $N + 1$ cấu hình đầu tiên của nó có hai cấu hình bằng nhau, và một lần chạy quay lại một cấu hình thì không bao giờ dừng.
2. Chạy máy trong $N$ bước. Nếu nó đã dừng, câu trả lời là có; nếu nó đã rời khỏi các ô, giả thiết không thỏa mãn; trong trường hợp còn lại, nó không bao giờ dừng. Cận cần biết trước $c$. Một lần chạy không dừng có thể ghé qua ngày càng nhiều ô, và không biết $c$ nào cho nó. Chương 6 chỉ ra rằng không thuật toán nào quyết định được sự dừng trong trường hợp tổng quát.
:::

::: solution exr:turm-regm-input
1. Băng chứa $1, 1, 0, 1$ trên các ô $0, \dots, 3$, nên $R = 1 + 2 + 0 + 8 = 11$ và $L = 0$.
2. Trong $q_0$, đầu đọc đọc $11 \bmod 2 = 1$; máy viết $1$ và dịch sang phải, nên $L = 2 \cdot 0 + 1 = 1$ và $R = \lfloor (11 - 1 + 1)/2 \rfloor = 5$. Tiếp theo nó đọc $5 \bmod 2 = 1$, viết $1$, dịch sang phải: $L = 3$, $R = \lfloor 5/2 \rfloor = 2$. Rồi nó đọc $2 \bmod 2 = 0$, ký hiệu trống, viết $1$ và dịch sang phải vào $q_1$: $L = 2 \cdot 3 + 1 = 7$ và $R = \lfloor 3/2 \rfloor = 1$. Trên băng, cấu hình là $111\,q_1\,1$: ba chữ số $1$ bên trái đầu đọc, số $7$, và một chữ số $1$ từ đầu đọc trở đi, số $1$.
:::

::: solution exr:turm-two-tapes-copy
Trong $c$, chép mỗi ký hiệu của băng $1$ lên băng $2$, dịch cả hai đầu đọc sang phải; trên ký hiệu trống, dịch đầu đọc $1$ sang phải lên ô sau khoảng trống và đầu đọc $2$ sang trái, và chuyển sang $d$. Trong $d$, dịch đầu đọc $2$ sang trái tới ký hiệu trống trước từ của nó và quay lại lên ký hiệu đầu tiên. Trong $e$, chép băng $2$ lên băng $1$, dịch cả hai đầu đọc sang phải; trên ký hiệu trống, đưa đầu đọc $1$ quay lại ô $0$, qua bản sao, khoảng trống và từ, tức $2n + 1$ ô. Mỗi giai đoạn đi qua từ một hoặc hai lần, và máy dừng sau nhiều nhất $5n + 5$ bước. Khi đó phép mô phỏng với $k = 2$ mất nhiều nhất $(5n + 6)(12n + 19) + 2n + 3$ bước theo @eq:turm-square-bound, khoảng $60 n^2$, cộng $O(n)$ cho đầu ra. Copy mất $2(n + 1)^2$, khoảng $2 n^2$. Cả hai đều là bình phương; máy trực tiếp có hằng số nhỏ hơn, vì nó mang một ký hiệu mỗi vòng thay vì quét mọi cột ở mỗi bước.
:::

::: solution exr:turm-beaver-bounds
1. Lấy các trạng thái $A_1, \dots, A_n$ với các hàng $A_i, \sqcup \mapsto 1, \mathrm{R}, A_{i + 1}$ với $i < n$ và $A_n, \sqcup \mapsto 1, \mathrm{R}, H$, các hàng trên $1$ chọn tùy ý. Trên băng trống, đầu đọc chỉ gặp các ký hiệu trống, nên lần chạy mất $n$ bước và để lại $n$ chữ số một. Vậy $\Sigma(n) \ge n$ và $S(n) \ge n$.
2. Cho $M$ dừng sau $S(n)$ bước qua hàng $q, a \mapsto b, D, H$. Gửi hàng đó tới một trạng thái mới $X$ với các hàng $X, \sqcup \mapsto \sqcup, \mathrm{R}, H$ và $X, 1 \mapsto 1, \mathrm{R}, H$. Máy mới có $n + 1$ trạng thái và dừng muộn hơn một bước.
:::

::: solution exr:turm-two-symbols-proof
Theo @thm:turm-equivalence, $f$ được tính bởi một chương trình $P$ với các thanh ghi $R_0, \dots, R_m$. Băng chứa $1^{r_0 + 1} \sqcup 1^{r_1 + 1} \sqcup \cdots \sqcup 1^{r_m + 1}$, và đầu đọc chờ trên ô đầu tiên.

1. Mỗi khối chứa ít nhất một số $1$, nên một ký hiệu trống duy nhất ngăn cách hai khối và hai ký hiệu trống liền nhau đánh dấu điểm cuối. $\mathrm{inc}(r)$ đi qua $r$ ký hiệu trống và viết $1$ lên ô đầu tiên của khối. Nó dịch phần còn lại của băng sang phải một ô cho tới hai ký hiệu trống ở cuối, mang một ký hiệu trong trạng thái. Rồi nó đi ngược lại tới hai ký hiệu trống bên trái khối đầu tiên. $\mathrm{dec}(r, k)$ tìm khối của $R_r$. Nếu ô sau số $1$ đầu tiên của nó trống, thanh ghi bằng $0$ và máy đi tới $I_k$. Nếu không, nó dịch băng từ đầu cho tới số $1$ đầu tiên của khối sang phải một ô, việc này xóa số $1$ đó, và đi tiếp.
2. Số $k$ các đối số là cố định, nên trạng thái có thể đếm tới $k$. Các dấu phân cách của đầu vào là $k - 1$ ký hiệu trống đầu tiên từ ô $0$ trở đi, và đầu vào kết thúc ở ký hiệu trống đầu tiên sau chúng. Lần lượt với $i = 1, \dots, k$, máy thêm một số $1$ ở đầu khối $i$ và dịch phần còn lại của đầu vào sang phải một ô. Trong lúc dịch, nó đếm các dấu phân cách mà nó đi qua, nên nó biết khi nào nó đã đi qua dấu cuối cùng và dừng ở cuối khối cuối cùng. Rồi nó thêm các khối $1$ của $R_{k + 1}, \dots, R_m$ ở cuối và viết khối $1$ của $R_0$ cách bên trái đầu vào hai ô, việc này để lại một ký hiệu trống giữa các khối. Khi $P$ dừng, máy xóa mọi khối trừ khối của $R_0$, xóa một số $1$ của khối đó, và dừng trên số $1$ đầu tiên còn lại, hoặc trên một ký hiệu trống khi $r_0 = 0$.

Vậy máy chỉ dùng $\sqcup$ và $1$, và nó tính $f$ theo chứng minh của @thm:turm-simulates-regm với các khối này thay cho @eq:turm-registers.
:::

::: solution exr:turm-simulates-regm-steps
Băng chứa $\$$, các chữ số $1$ của các thanh ghi và $m + 1$ dấu phân cách. Mỗi thanh ghi bắt đầu với $x_i$ hoặc $0$, và mỗi bước của $P$ thêm nhiều nhất một số $1$, nên sau $t$ bước có nhiều nhất $x_1 + \cdots + x_k + t + m + 2$ ô không trống, và chúng liền nhau. Gọi số này là $s$. Phần chuẩn bị đi qua đầu vào hai lần, $O(s)$ bước. Một lệnh đi từ $\$$ tới khối của nó và quay về $\$$. Nó có thể dịch phần băng ở một phía của khối đi một ô, việc này tốn một lần đi qua và một lần quay lại. Tổng cộng là $O(s)$ bước. Phần dọn dẹp xóa băng trong một hoặc hai lần đi qua, $O(s)$. Vậy $M_P$ mất $O(s) + t \cdot O(s) + O(s) = O((t + 1)\,s)$ bước.
:::

::: solution exr:turm-minsky
1. Gọi các thanh ghi là $A$ và $B$, với $B = 0$ giữa các macro, và dùng $z$ cho goto. Để nhân $A$ với $p$: lặp $\mathrm{dec}(A, k')$, rồi $p$ lần $\mathrm{inc}(B)$, rồi goto vòng lặp; tại $k'$, chuyển $B$ trở lại $A$ bằng $\mathrm{dec}(B, \cdot)$ và $\mathrm{inc}(A)$. Để kiểm tra $p$: mỗi dòng $a_0, \dots, a_{p - 1}$ chạy $\mathrm{dec}(A, r_j)$, rồi đi tới $a_{j + 1}$, trừ $a_{p - 1}$ cộng $1$ vào $B$ và đi tới $a_0$. Khi $A$ hết tại $a_j$, $B = \lfloor N/p \rfloor$ và số dư là $j$, được giữ bởi dòng. Tại $r_0$, chuyển $B$ vào $A$ và đi tiếp: $A = N/p$. Tại $r_j$ với $j > 0$, nhân $B$ với $p$ vào $A$, cộng $j$ vào $A$ bằng $j$ dòng $\mathrm{inc}(A)$, và đi tới $k$: lại có $A = N$.
2. Thay $\mathrm{inc}(i)$ bằng “nhân $A$ với $p_i$”, và $\mathrm{dec}(i, k)$ bằng phép kiểm tra $p_i$ với đích $k$. Gửi $\mathrm{halt}$ và các đích ngoài chương trình tới thủ tục kết thúc của phần 3. Vì $p_i$ chia hết $N$ đúng khi $r_i > 0$, phép kiểm tra đi tiếp khi $\mathrm{dec}$ đi tiếp, và nhảy khi nó nhảy. Chia cho $p_i$ làm giảm $r_i$ đi một và nhân làm tăng nó lên. Vậy bằng quy nạp theo các bước của $P$, $A$ chứa mã $N$ của các thanh ghi của $P$ mỗi khi chương trình tới khối của một dòng của $P$.
3. Đầu vào $2^x$ ở trong $R_1$; lấy $A = R_1$ và $B = R_0$. Lúc bắt đầu, lặp lại: kiểm tra $2$; nếu nó chia hết, nhân với $3$ và lặp lại; nếu không, đi tiếp. Việc này biến $2^x$ thành $3^x$, mã của $r_1 = x$ với các thanh ghi khác bằng $0$. Ở cuối, với $i = 1, \dots, m$, lặp lại phép kiểm tra $p_i$ cho tới khi nó thất bại. Việc này để lại $2^{r_0}$ trong $A$; chuyển nó vào $R_0$.
:::

::: solution exr:turm-turing1937
1. Với các trạng thái $b, c, e, f$ và trạng thái bắt đầu $b$, các hàng là $b, \sqcup \mapsto 0, \mathrm{R}, c$; $c, \sqcup \mapsto \sqcup, \mathrm{R}, e$; $e, \sqcup \mapsto 1, \mathrm{R}, f$; $f, \sqcup \mapsto \sqcup, \mathrm{R}, b$. Bảng của Turing cho phép một hàng không có bước dịch nào hoặc có nhiều bước dịch; ở đây mỗi hàng viết và dịch một lần. Biểu đồ là một đường chéo: ở hàng $t$, đầu đọc ở trên ô $t$, và các ô $0, 2, 4, \dots$ bên trái nó chứa $0, 1, 0, \dots$.
2. Các ô F chứa kết quả, không bao giờ bị xóa, và các ô E chứa các dấu mà máy xóa và viết lại trong lúc làm việc, như Copy làm với $X$ và $Y$. Các rãnh của @alg:turm-multitape dùng cùng ý tưởng đó, với các dấu ở bên cạnh các ký hiệu thay vì ở giữa chúng.
3. Một máy $M$ tính chữ số thứ $n$ từ $1^n$ cho một máy không vòng. Lần lượt với $n = 1, 2, 3, \dots$, nó viết $1^n$ lên một vùng làm việc và chạy $M$. Nó chép chữ số đó lên ô F tiếp theo và xóa vùng làm việc. Mỗi chữ số được in sau hữu hạn bước, nên vô hạn chữ số được in. Ngược lại, từ một máy không vòng và $1^n$, chạy nó cho tới khi nó đã in $n$ chữ số, điều này xảy ra vì nó không vòng, và cho ra chữ số thứ $n$. Vì các máy của Turing không bao giờ xóa một chữ số khi đã in lên một ô F, chữ số thứ $n$ được in là chữ số thứ $n$ của số đó.
:::

::: solution exr:turm-minsky1961
1. Minsky chứng minh rằng mọi máy Turing được mô phỏng bởi một máy với hai bộ đếm. Chứng minh của ông trước hết mã hóa băng bằng các số, như trong @thm:turm-regm-simulates, rồi mã hóa vài bộ đếm bằng một tích các lũy thừa của các số nguyên tố, $2^a 3^b 5^c \cdots$, như trong @prop:turm-two-counters.
2. Một hệ thẻ có một bảng chữ cái hữu hạn, một số $v$, và một từ cho mỗi chữ cái. Một bước nhìn chữ cái đầu tiên của từ, xóa $v$ chữ cái đầu tiên, và nối thêm từ của chữ cái đó vào cuối. Bài toán thẻ hỏi một hệ thẻ, từ một từ cho trước, có bao giờ tới từ rỗng hay không. Một phép quy dẫn từ bài toán dừng phải biến mỗi máy và đầu vào thành một hệ thẻ và một từ, bằng một thuật toán, sao cho máy dừng đúng khi hệ thẻ dừng. Minsky dựng hệ thẻ từ máy hai bộ đếm, đó là lý do hai bộ đếm quan trọng.
:::

::: solution exr:turm-compute
1. Phép thử `TestStatedCounts` kiểm tra các số bước $2n + 2$ và $2n + 3$ của Succ, $2(n + 1)^2$ của Copy và cận $\frac{(n + 1)(n + 2)}{2} + 1$ của Pal trên mọi từ trên $\{ 0, 1 \}$ độ dài nhiều nhất $10$. Nó kiểm tra rằng Pal đạt cận trên các xâu đối xứng, và các số bước của Add với $x, y \le 10$.
2. Phép thử `TestSearch3` tìm được $\Sigma \ge 1, 4, 6$ và $S \ge 1, 6, 21$ với $n = 1, 2, 3$, với $32$, $9784$ và $7\,571\,840$ máy dừng trong vòng $50$ bước trên tổng số $64$, $20\,736$ và $16\,777\,216$. Nó mất vài giây với $n = 3$.
3. `FromRegm(Mult, 2)` có $78$ trạng thái. Trên $2, 3$, nó dừng sau $1277$ bước, so với $49$ của Mult, và trên $3, 4$ sau $3496$, so với $94$. Mỗi lệnh tốn một lần đi qua băng, và băng lớn lên cùng các thanh ghi.
:::

::: solution exr:turm-lean
`Turing.Tape Γ` là một cấu trúc với ký hiệu `head` dưới đầu đọc và hai danh sách `left` và `right` kiểu `Turing.ListBlank Γ` đi ra phía ngoài từ nó, mỗi cái là một danh sách được theo sau bởi các ký hiệu trống mãi mãi. Ký hiệu trống là phần tử mặc định của `Γ`, lý do của giả thiết `[Inhabited Γ]`. Vậy một băng Mathlib là băng của ta sai khác một phép dịch, như các từ $u\,q\,v$: đầu đọc luôn ở gốc, và một bước dịch dịch các danh sách. `Turing.Tape.move_left_right` nói rằng một bước sang trái rồi sang phải cho lại băng, và `Turing.Tape.move_right_left`, một bổ đề simp, nói điều ngược lại.

```lean
import Mathlib

example {Γ : Type} [Inhabited Γ] (T : Turing.Tape Γ) :
    (T.move Turing.Dir.left).move Turing.Dir.right = T :=
  Turing.Tape.move_left_right T

example {Γ : Type} [Inhabited Γ] (T : Turing.Tape Γ) :
    (T.move Turing.Dir.right).move Turing.Dir.left = T := by
  simp
```
:::
