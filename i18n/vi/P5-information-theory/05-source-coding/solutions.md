---
title: "Lời giải"
source: content/P5-information-theory/05-source-coding/solutions.md
source_hash: "4e48e751"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:srcd-opening
1. Mã A cho 00 01 00 10 00 110, tức là 13 bit. Mã B cho 0 10 0 110 0 1110, tức là 12 bit.
2. Các từ là 1110, 10, 0, 1111, nên văn bản là $dbae$.
3. Người ấy dùng ba ký hiệu: 0, 1 và dấu phẩy. Một chữ cái cần trung bình $1.4 + 1 = 2.4$ ký hiệu. Số này lớn hơn 2.2 của mã A và mã B, và bây giờ mỗi ký hiệu là một trong ba ký hiệu.
:::

::: answer chk:srcd-codes
1. Một phần dư đầu tiên $r$ là từ không rỗng với $c \, r = c'$. Khi đó $c$ là đoạn đầu của một từ mã khác, đó là $c'$, và điều này không xảy ra trong một mã tiền tố. Không có phần dư đầu tiên thì không có phần dư nào tiếp theo.
2. Phần dư đầu tiên là 10, từ $011 \cdot 10 = 01110$. Sau đó $1 \cdot 0 = 10$ cho 0, và $0 \cdot 11 = 011$ cho 11. Từ $1 \cdot 1 = 11$ ta được phần dư 1, và phần dư này là một từ mã. Văn bản 0111011 có hai cách đọc $011 \cdot 1 \cdot 011$ và $01110 \cdot 1 \cdot 1$.
3. “Không”. Nếu $w$ có một chữ số, thì $w$ bằng một trong ba từ đã có. Nếu $w$ dài hơn, thì các chữ số của nó, đọc từng chữ số một, là một cách đọc thứ hai.
:::

::: answer chk:srcd-kraft
1. Tổng của năm từ là $2 \cdot \frac14 + 3 \cdot \frac18 = \frac78$. Phần còn lại $\frac18$ là $2 \cdot \frac1{16}$, nên có hai từ có độ dài 4.
2. Các độ dài là 1, 1, 2, 2, 2. Giả sử có $n_1$ từ có độ dài 1. Ba từ như vậy có tổng 1 và không để lại chỗ nào, nên $n_1 \le 2$. Còn lại $5 - n_1$ từ khác, và chúng cho nhiều nhất $\frac{5 - n_1}9$. Tổng chỉ có thể đạt 1 khi $n_1 = 2$, và khi đó cả ba từ còn lại có độ dài 2.
3. Bình phương của $x + 2x^2$ là $x^2 + 4x^3 + 4x^4$. Vậy $N_2 = 1$, $N_3 = 4$ và $N_4 = 4$.
:::

::: answer chk:srcd-bounds
1. Chữ cái này nhận $\lceil 0.1 \rceil = 1$ bit. Phần đóng góp của nó vào phần mất thêm là $2^{-0.1} \cdot (1 - 0.1) = 0.840$. Một chữ cái có xác suất lớn có thể gây ra gần như toàn bộ phần mất thêm một bit.
2. Chỉ với phân phối đều, vì đẳng thức cần $p(x) = 2^{-2}$ với mỗi chữ cái.
3. Khi đó $2^{1000}$ tệp sẽ có các từ mã khác nhau với nhiều nhất 999 bit. Nếu mã giải mã được duy nhất, thì tổng Kraft của nó ít nhất là $2^{1000} \cdot 2^{-999} = 2$, và điều này mâu thuẫn với bất đẳng thức McMillan. Ngay cả khi không có điều kiện này, lời khẳng định vẫn sai, vì chỉ có $2^{1000} - 2$ từ không rỗng với nhiều nhất 999 bit.
:::

::: answer chk:srcd-huffman
1. Các lần gộp cho 0.3, 0.5 và 1. Các độ dài là 1, 2, 3, 3, nên $L = 0.5 + 0.4 + 0.6 + 0.3 = 1.8$. Tổng các xác suất của các chữ cái mới cũng là $0.3 + 0.5 + 1 = 1.8$.
2. Ta cần $m \equiv 1$ theo môđun 3, và $10 \equiv 1$. Vậy không thêm chữ cái nào. Mỗi lần gộp làm số nút giảm đi ba, nên có 3 lần gộp.
3. “Không”, khi có hai chữ cái trở lên. Mỗi nút trong có đúng hai nút con, nên không chỗ nào của cây là trống và tổng bằng 1. Chỉ mã của một chữ cái, với từ 0, có tổng $\frac12$.
:::

::: answer chk:srcd-elias
1. Các điểm giữa là $\frac14$, $\frac58$ và $\frac78$, và các độ dài là 2, 3, 3. Các từ là 01, 101 và 111. Cả ba từ có thể bỏ chữ số cuối cùng: 0, 10, 11 vẫn là một mã tiền tố.
2. Việc cắt bỏ các chữ số làm cho một số nhỏ đi. Đầu mút trái đã cắt có thể nằm bên trái đoạn, và khi đó khoảng của từ không nằm bên trong đoạn. Khoảng cách từ điểm giữa đến mỗi đầu mút là $\frac12 p(x)$.
:::

::: answer chk:srcd-arithmetic
1. Chữ cái $c$ có đoạn $[0.9, 1)$, và $ca$ có $[0.9, 0.96)$. Độ rộng là 0.06 và $\log(1/0.06) = 4.06$, nên $\ell = 6$. Bây giờ $64 \cdot 0.9 = 57.6$, và 58 có các bit 111010.
2. Khoảng của văn bản là rỗng. Độ rộng của khoảng là 0 và $\log \frac10$ là vô hạn. Không từ mã nào thuộc về khoảng này, nên một mô hình phải cho mỗi chữ cái có thể xuất hiện một xác suất dương.
3. Khoảng của $x^n$ là $J(x^n)$, với độ rộng $2^{-n}$. Vậy $\ell = n + 1$, và đầu mút trái đã là một bội của $2^{-n-1}$. Từ mã là $x^n$ và một chữ số 0 theo sau.
:::

::: answer chk:srcd-precision
1. Độ rộng trở thành 3. Ba lần nhân đôi cho 6, 12 và 24, nên $A = 24$.
2. Với $c_a = 0$ ta được $A_a = 0$, và các lần nhân đôi không bao giờ kết thúc. Điều kiện $T \le 2^{w-2}$ cho $\frac{A c_a}T \ge 2$. Vậy $A_a > 1$, và mỗi chữ cái giữ được một đoạn.
3. Bốn chữ số 1 ở cuối trở thành 0, và chữ số 0 đứng trước chúng trở thành 1. Đầu ra mới là 0110000.
:::

## Bài tập

::: solution exr:srcd-read
Mã A cho 00 110 01 111 110, nên văn bản là $adbed$. Mã B cho 0 110 1110 0 10, nên văn bản là $acdab$. Khi đổi bit đầu tiên, ta đọc 1110 1110 0 10, tức là $ddab$. Hai chữ cái $a$ và $c$ ở đầu trở thành một chữ cái $d$, và sau đó văn bản lại đúng. Nhưng thiếu một chữ cái, nên mọi chữ cái phía sau ở sai vị trí.
:::

::: solution exr:srcd-lists
Theo @thm:srcd-mcmillan và @thm:srcd-kraft, một danh sách thuộc về một mã giải mã được duy nhất khi và chỉ khi tổng Kraft của nó không vượt quá 1.

1. Ta có $\frac12 + \frac48 = 1$. Các từ là 0, 100, 101, 110, 111.
2. Ta có $\frac34 + \frac38 = \frac98 > 1$. Không có mã nào như vậy.
3. Ta có $\frac12 + \frac28 + \frac4{16} = 1$. Các từ là 0, 100, 101, 1100, 1101, 1110, 1111.
:::

::: solution exr:srcd-horses
Bốn chữ cái có xác suất $\frac1{64}$ gộp thành hai nút có xác suất $\frac1{32}$, và hai nút này gộp thành $\frac1{16}$. Sau đó các lần gộp cho $\frac18$, $\frac14$, $\frac12$ và 1. Vậy các độ dài là 1, 2, 3, 4, 6, 6, 6, 6. Trung bình là
$$ L = \tfrac12 + \tfrac24 + \tfrac38 + \tfrac4{16} + 4 \cdot \tfrac6{64} = 2 . $$
Entropy cũng bằng 2, vì mỗi xác suất là $2^{-\ell_x}$. Mã Shannon có cùng các độ dài này, vì không lôgarit nào cần làm tròn.
:::

::: solution exr:srcd-equality
1. Lấy các độ dài 1, 1, 2, 2, 2 và các xác suất $3^{-\ell_x}$, tức là $\frac13, \frac13, \frac19, \frac19, \frac19$. Mã là 0, 1, 20, 21, 22. Khi đó $L = \frac23 + \frac69 = \frac43 = H_3(X)$, và $H(X) = \frac43 \log 3 = 2.113$ bit.
2. Đẳng thức cần $\frac1m = 2^{-\ell_x}$, nên $m$ là một lũy thừa của 2, với $m \ge 2$. Khi đó tất cả các từ có độ dài $\log m$ lập thành một mã như vậy. Với $m = 1$ ta có $L \ge 1 > 0 = H(X)$.
:::

::: solution exr:srcd-uniform
1. Cho $y$ là một chữ cái có độ dài lớn nhất trong mã Huffman, và gọi $z$ là nút anh em của nó, cũng là một lá. Giả sử một chữ cái $x$ có $\ell_x \le \ell_y - 2$. Chuyển $x$ và $y$ xuống bên dưới chỗ cũ của $x$, và chuyển $z$ lên nút cha của nó. Độ dài thay đổi $+1$ với $x$, một lượng không vượt quá $-1$ với $y$, và $-1$ với $z$. Mọi xác suất bằng nhau, nên $L$ nhỏ đi. Nhưng mã này là một mã tối ưu. Vậy mọi độ dài là $j$ hoặc $j + 1$ với một $j$ nào đó, và ta lấy $j$ là độ dài nhỏ nhất. Giả sử $u \ge 1$ từ có độ dài $j$ và $v$ từ có độ dài $j + 1$. Khi đó $u + v = m$. Mỗi nút trong có hai nút con, nên tổng Kraft bằng 1 và $2u + v = 2^{j+1}$. Từ đó $u = 2^{j+1} - m$ và $v = 2(m - 2^j)$. Từ $u \ge 1$ và $v \ge 0$ ta được $2^j \le m < 2^{j+1}$, nên $j = k$.
2. Trung bình là $L = k + \frac vm = k + \frac{2m - 2^{k+1}}m = k + 2 - \frac{2^{k+1}}m$. Các trung bình là $\frac53$, $\frac{12}5$ và $\frac83$. Các hiệu $L - \log m$ là 0.082 với $m = 3$, 0.078 với $m = 5$ và 0.082 với $m = 6$.
:::

::: solution exr:srcd-delay
1. Nếu văn bản bắt đầu bằng 1, thì chữ cái đầu tiên là $c$. Nếu văn bản bắt đầu bằng 0, hãy đếm các chữ số 1 đứng tiếp theo, cho đến chữ số 0 tiếp theo hoặc đến cuối. Giả sử có $r$ chữ số 1. Nếu $r$ chẵn, thì chữ cái đầu tiên là $a$ và sau đó là $\frac r2$ chữ cái $c$. Nếu $r$ lẻ, thì chữ cái đầu tiên là $b$ và sau đó là $\frac{r-1}2$ chữ cái $c$. Làm tiếp ở phần sau các chữ cái này. Với $k$ cho trước, các từ $01^{2k}$ và $01^{2k+1}$ trùng nhau ở $k$ bit đầu tiên. Chúng thuộc về $a c^k$ và $b c^k$, với các chữ cái đầu tiên khác nhau. Vậy dù $k$ bằng bao nhiêu, $k$ bit cũng không đủ.
2. Phần dư đầu tiên là 01, từ $0 \cdot 01 = 001$. Không từ mã nào bắt đầu bằng 01, và $0 \cdot 1 = 01$ cho phần dư 1. Từ $1 \cdot 1 = 11$ ta lại được 1. Các phần dư 01 và 1 không phải là từ mã, nên mã giải mã được duy nhất. Thời gian chờ không có cận: từ $001^{2k}$ là $0 \cdot 0 \cdot 11 \cdots 11$, còn từ $001^{2k+1}$ là $001 \cdot 11 \cdots 11$.
:::

::: solution exr:srcd-places
1. Cho $x^n \ne y^n$, và gọi $i$ là vị trí đầu tiên mà hai văn bản này khác nhau. Các từ cho các vị trí trước $i$ là như nhau. Tại vị trí $i$, cả hai dùng cùng một mã tiền tố, vì quá khứ là như nhau. Vậy các từ của $x_i$ và $y_i$ khác nhau ở một chữ số nào đó mà cả hai từ đều có. Khi đó hai từ dài cũng khác nhau tại chỗ này, và không từ nào là đoạn đầu của từ kia.
2. Một từ mã có ít nhất một chữ số, nên độ dài trung bình ít nhất là $n$. Theo phần 1 và @thm:srcd-entropy-bound, độ dài trung bình ít nhất là $H(X^n)$. Đẳng thức xảy ra khi và chỉ khi từ của mỗi $x^n$ có xác suất dương có độ dài $\log(1/p(x^n))$. Điều này đúng nếu mọi xác suất $p(x_i \mid x^{i-1})$ là $2^{-\ell}$, với $\ell$ là độ dài của từ của $x_i$ sau quá khứ này. Không trường hợp nào khác cho đẳng thức. Cận theo entropy đúng với mỗi quá khứ, quy tắc dây chuyền cho thấy $H(X^n)$ là tổng các trung bình của những cận này, và chỉ cần một trong các bất đẳng thức này là ngặt thì bất đẳng thức cho tổng cũng ngặt.
:::

::: solution exr:srcd-near-one
1. Cho hai chữ cái có các xác suất $1 - \delta$ và $\delta$. Mã tối ưu có $L = 1$, và $H = h(\delta)$ dần tới 0 khi $\delta \to 0$. Chọn $\delta$ với $h(\delta) < \varepsilon$.
2. Từ $0.9 \le L - H \le p_1 + 0.0861$ ta được $p_1 \ge 0.8139$. Vậy một phần mất thêm lớn cần một chữ cái có xác suất lớn hơn nhiều so với tất cả các chữ cái khác cộng lại.
:::

::: solution exr:srcd-fibonacci
1. Cho một lần gộp lấy các nút có các số đếm $u \le v$. Mọi nút khác có số đếm ít nhất là $v$, và nút mới cũng vậy, vì $u + v \ge v$. Lần gộp tiếp theo lấy hai trong các nút này, nên số đếm của nó ít nhất là $2v \ge u + v$.
2. Với $i \ge 1$, nút có số đếm $w_i$ sinh ra từ một lần gộp của nút có số đếm $w_{i-1}$. Vào lúc đó, mỗi nút khác có số đếm ít nhất là $w_{i-1}$. Gọi $s$ là số đếm của nút anh em của nút có số đếm $w_i$. Nút anh em này đã có mặt vào lúc đó, hoặc được tạo ra sau đó từ các nút đã có mặt. Vậy $s \ge w_{i-1}$, và $w_{i+1} = w_i + s \ge w_i + w_{i-1}$. Ta có $w_0 \ge 1 = F_2$ và $w_1 \ge 2 = F_3$. Bằng quy nạp $w_i \ge F_{i+2}$, và $N = w_k \ge F_{k+2}$.
3. Lấy các số đếm $1, F_1, F_2, \ldots, F_k$. Tổng của chúng là $F_{k+2}$, theo quy nạp trên $k$. Lần gộp đầu tiên cho $1 + F_1 = F_3$. Nếu nút trên đường đi ở bước $i$ có số đếm $F_{i+1}$, thì các số đếm nhỏ nhất trong số còn lại là $F_i, F_{i+1}, \ldots$. Vậy nút trên đường đi có thể gộp với chữ cái có số đếm $F_i$ và nhận được $F_{i+2}$. Sau $k$ lần gộp, đường đi có độ sâu $k$. Một từ dài hơn 32 bit cần $k \ge 33$, nên $N \ge F_{35}$, và số này là 9227465. Một tệp dài chưa đến $F_{35}$ chữ cái không có từ nào như vậy.
:::

::: solution exr:srcd-order
Giả sử $c(b)$ có một chữ số. Nếu $c(b) = 0$, thì $c(a)$ phải đứng trước 0 trong thứ tự từ điển, nhưng không từ khác rỗng nào đứng trước 0. Nếu $c(b) = 1$, thì $c(c)$ đứng sau 1, nên $c(c)$ bắt đầu bằng 1. Khi đó $c(b)$ là đoạn đầu của $c(c)$, và mã không phải là mã tiền tố. Vậy $\ell_b \ge 2$, và
$$ L \ge 2 (1 - 2 \varepsilon) + \varepsilon + \varepsilon = 2 - 2 \varepsilon . $$
Entropy dần tới 0 khi $\varepsilon \to 0$. Vậy với mỗi $C < 2$ có một $\varepsilon$ với $H + C < 2 - 2 \varepsilon \le L$, và hằng số $C$ này không dùng được. Theo @thm:srcd-elias, hằng số 2 dùng được.
:::

::: solution exr:srcd-inner
Một lá $x$ ở độ sâu $\ell_x$ nằm dưới $\ell_x$ nút trong: đó là các nút trên đường đi từ gốc đến $x$, kể cả gốc và không kể $x$. Trong tổng các xác suất của mọi nút trong, $p(x)$ xuất hiện một lần cho mỗi nút này. Vậy tổng là $\sum_x p(x) \, \ell_x = L$.

Các nút trong của mã B, từ dưới lên trên, có các xác suất 0.2, 0.4, 0.6 và 1. Tổng là 2.2.
:::

::: solution exr:srcd-markov
1. Chữ cái $a$ có khoảng $[0, 0.8)$. Sau $a$, chữ cái $b$ nhận một phần mười cuối cùng, $[0.72, 0.8)$. Sau $b$, chữ cái $b$ nhận phần cuối có tỉ lệ 0.6 của khoảng này, $[0.752, 0.8)$. Độ rộng là $0.8 \cdot 0.1 \cdot 0.6 = 0.048$, và $\log(1/0.048) = 4.38$, nên $\ell = 6$. Bây giờ $64 \cdot 0.752 = 48.1$, và 49 có các bit 110001. Khoảng của từ này là $[0.7656, 0.78125)$, nằm bên trong $[0.752, 0.8)$.
2. Phân phối $(0.8, 0.2)$ là phân phối dừng, vì $0.8 \cdot 0.9 + 0.2 \cdot 0.4 = 0.8$. Vậy mỗi bước có entropy $0.8 \, h(0.1) + 0.2 \, h(0.4) = 0.5694$. Với $h(0.2) = 0.7219$ ta được $H(X^{1000}) = 0.7219 + 999 \cdot 0.5694 = 569.5$. Theo @thm:srcd-arithmetic, độ dài trung bình nằm giữa 569.5 và 571.6 bit. Một mã với ít nhất một bit cho mỗi chữ cái cần 1000 bit.
:::

::: solution exr:srcd-two-fifths
1. Với hai chữ cái, mọi từ có độ dài 1, và với một chữ cái cũng vậy. Giả sử có ít nhất ba chữ cái, và giả sử mọi chữ cái có xác suất $p_1$ đều có từ dài hơn 1. Cho $x$ là một chữ cái có xác suất $p_1$. Thuật toán gộp $x$ với một nút $y$ trong khi còn các nút khác. Mỗi nút khác này có xác suất ít nhất là $p_1 > \frac25$, vì nó không được chọn. Hai nút như vậy cùng với $x$ sẽ có tổng lớn hơn 1. Vậy chỉ có đúng một nút khác $z$, và $y$ có xác suất nhỏ hơn $1 - \frac45 = \frac15$. Nếu $z$ là một lá, thì xác suất của nó là $p_1$. Lần gộp tiếp theo là lần cuối cùng, nên $z$ có một từ có độ dài 1, trái với giả thiết. Nếu $z$ là một nút trong, thì nó sinh ra từ hai nút, và nút lớn hơn có xác suất lớn hơn $\frac15$. Vào lúc diễn ra lần gộp này, có mặt một nút là $y$ hoặc là một phần của $y$. Nút này có xác suất nhỏ hơn $\frac15$, và nó không được chọn, mặc dù nó nhỏ hơn một nút được chọn. Đây là một mâu thuẫn.
2. Các chữ cái ở phần mở đầu có $p_1 = \frac25$. Mã A thu được từ thuật toán Huffman, và mọi từ của mã này có ít nhất hai chữ số. Vậy với mỗi số $c < \frac25$, điều kiện $p_1 > c$ là không đủ.
3. Giả sử $x$ có một từ có độ dài 1. Khi đó lần gộp cuối cùng lấy $x$ và một nút $z$ có xác suất lớn hơn $\frac23$. Vì $p_1 < \frac13$, nút $z$ này không phải là lá. Nút $z$ sinh ra từ hai nút $u$ và $v$, và nút lớn hơn có xác suất lớn hơn $\frac13$. Vào lúc đó $x$ có mặt với xác suất nhỏ hơn $\frac13$. Vậy hai nút nhỏ nhất không phải là $u$ và $v$, một mâu thuẫn.
:::

::: solution exr:srcd-rare
Đặt $H_n = n h(p)$, entropy của khối. Với $0 < p < 1$, các cận là $\max(1, H_n) \le L_n(p) < H_n + 1$.

1. Với $n$ cố định ta có $H_n \to 0$, nên $L_n(p) \to 1$. Thương ít nhất là $\frac1{H_n}$, và số này dần tới vô cùng.
2. Nếu $H_n \to \infty$, thì $1 \le \frac{L_n}{H_n} < 1 + \frac1{H_n} \to 1$. Bây giờ giả sử $H_n$ không dần tới vô cùng. Khi đó có một dãy $p \to 0$ với $H_n \le C$, trong đó $C$ là một số nào đó. Từ $n p \log \frac1p \le H_n \le C$ ta được $np \to 0$. Vậy khối gồm $n$ chữ số 0 có xác suất $q \ge 1 - np$ dần tới 1. Gọi $\ell \ge 1$ là độ dài của từ của khối này. Các từ khác có tổng Kraft không vượt quá 1. Ta lấy tổng trên các từ khác bằng @lem:mutu-log-sum:
$$ L_n - H_n = \sum_x p(x) \log \frac{p(x)}{2^{-\ell_x}} \ge q \log \frac q{2^{-\ell}} + (1 - q) \log (1 - q) \ge q - h(q) . $$
Vế phải dần tới 1. Vậy $\frac{L_n}{H_n} \ge 1 + \frac{q - h(q)}C$ không dần tới 1 dọc theo dãy này.
3. Chi phí thêm không vượt quá $\frac1{H_n}$, nên $H_n \ge 100$ là đủ. Với $h(0.001) = 0.011408$, điều này có nghĩa là $n \ge 8766$. Một danh sách gồm $2^{8766}$ khối nằm ngoài khả năng, nhưng một bộ mã hóa số học không gặp khó khăn gì với các khối như vậy.
:::

::: solution exr:srcd-carry
1. Viết $S = (m + U) 2^{-s}$ với một số nguyên $m$ và $0 \le U < 1$. Các chữ số của $m$ và số $U$ là độc lập, các chữ số là các bit cân đối, và $U$ có phân phối đều. Một số nhớ đi tới vị trí $s$ khi và chỉ khi $U + \theta \ge 1$, và biến cố này có xác suất $\theta$. Cả $k$ chữ số cuối cùng của $m$ là 1 với xác suất $2^{-k}$. Tích là $\theta \, 2^{-k}$.
2. Khi biết có một số nhớ, gọi $K$ là số các chữ số 1 mà số nhớ gặp. Số nhớ thay đổi $K$ chữ số này và chữ số 0 đứng trước chúng. Theo phần 1, xác suất của $K \ge k$ là $2^{-k}$, nên với $s$ lớn, trung bình của $K$ là khoảng $\sum_{k \ge 1} 2^{-k} = 1$. Tính trung bình, số nhớ thay đổi hai chữ số.
3. Chữ cái $b$ có đoạn $[\frac13, \frac23)$ ở giữa. Vậy khoảng của $b^k$ có độ rộng $3^{-k}$ và điểm giữa $\frac12$. Đầu mút trái của khoảng này là $\frac12 - \frac12 3^{-k}$. Chữ cái $c$ cộng thêm $\frac23 \cdot 3^{-k}$, và đầu mút trái mới là $\frac12 + \frac16 3^{-k}$. Số cũ bắt đầu bằng $0.011 \ldots 1$, trong đó các chữ số 1 kéo dài đến vị trí cuối cùng $j$ có $2^{-j} \ge \frac12 3^{-k}$. Vậy $j = 1 + \lfloor k \log 3 \rfloor$, và có $\lfloor k \log 3 \rfloor$ chữ số 1. Số mới bắt đầu bằng $0.10$. Số nhớ đã đổi tất cả các chữ số 1 này thành 0.
:::

::: solution exr:srcd-morse
1. Gán khoảng $[0, 1)$ cho từ rỗng. Nếu $u$ có khoảng $[z, z + \delta)$, hãy gán khoảng $[z, z + r \delta)$ cho từ gồm $u$ và một dấu chấm, và gán khoảng $[z + r \delta, z + \delta)$ cho từ gồm $u$ và một dấu gạch. Khoảng thứ hai có độ dài $(1 - r) \delta = r^2 \delta$. Vậy khoảng của $u$ có độ dài $r^{t(u)}$. Như trong @lem:srcd-intervals, hai khoảng chỉ có điểm chung nếu một từ là đoạn đầu của từ kia. Các khoảng của một mã tiền tố nằm cạnh nhau trong $[0, 1)$, và tổng các độ dài của chúng không vượt quá 1.
2. Đặt $q(x) = r^{t(c(x))}$. Tổng của các số này không vượt quá 1, nên bất đẳng thức Gibbs cho
$$ H(X) \le \sum_x p(x) \log \frac1{q(x)} = \mathbb{E}[t(c(X))] \, \log \frac1r . $$
Ở đây $\log \frac1r = 0.6942$ và $1/0.6942 = 1.440$.
3. Lấy các đoạn $I(x)$ của khoảng đơn vị như trong @sec:srcd-elias, và gọi $m_x$ là điểm giữa của $I(x)$. Bắt đầu với từ rỗng. Thêm một dấu chấm hoặc một dấu gạch, sao cho $m_x$ vẫn nằm trong khoảng, cho đến khi độ dài của khoảng không vượt quá $\frac12 p(x)$. Khoảng này chứa $m_x$, nên nằm trong $I(x)$. Các đoạn không có điểm chung, nên mã là mã tiền tố. Trước ký hiệu cuối cùng, độ dài lớn hơn $\frac12 p(x)$, và ký hiệu cuối cùng nhân độ dài với $r$ hoặc $r^2$. Vậy $r^{t(c(x))} > \frac12 r^2 p(x)$. Lấy lôgarit và chia cho $\log \frac1r$:
$$ t(c(x)) < 2 + \frac{\log \frac1{p(x)} + 1}{\log \frac1r} . $$
Lấy trung bình theo $p$, ta được điều phải chứng minh. Shannon nghiên cứu các ký hiệu như vậy, có thời gian khác nhau, trong phần đầu của bài báo của ông. Số $\log \frac1r$ là số bit lớn nhất mà các dấu chấm và dấu gạch có thể mang trong một giây.
:::

::: solution exr:srcd-file
Ta lấy “Alice's Adventures in Wonderland” của Lewis Carroll, tệp số 11 của Project Gutenberg, không kể các dòng của nhà xuất bản. Tệp này có 154483 byte. Hàm `ContextEntropy` trong `examples/P5/coding/` tính các entropy, và `Compress` là bộ mã hóa. Sau mỗi chữ cái, bộ mã hóa tăng số đếm của chữ cái này thêm một bước cố định. Nếu khi đó tổng các số đếm của khối lớn hơn $2^{16}$, thì bộ mã hóa chia đôi mỗi số đếm và làm tròn lên. Vậy trước mỗi chữ cái, mỗi số đếm ít nhất là 1 và tổng không vượt quá $2^{16}$, nhỏ hơn nhiều so với cận $2^{30}$ của @thm:srcd-finite-precision với $w = 32$. Bảng ghi số bit cho mỗi byte.

| $k$ | Số khối xuất hiện | Entropy | Bộ mã hóa, bước 1 | Bộ mã hóa, bước 32 |
| --- | --- | --- | --- | --- |
| 0 | 1 | 4.717 | 4.731 | 4.719 |
| 1 | 79 | 3.288 | 3.624 | 3.350 |
| 2 | 1197 | 2.471 | 3.875 | 2.853 |
| 3 | 6249 | 1.772 | 4.691 | 2.911 |

1. Các entropy giảm khi $k$ tăng, vì một quá khứ dài hơn làm cho chữ cái tiếp theo ít bất định hơn.
2. Entropy chỉ tính chi phí với các tần suất cuối cùng, nhưng bên đọc không biết các tần suất này. Bộ mã hóa phải trả giá cho việc học chúng. Mỗi khối gồm $k$ byte có 256 số đếm riêng, và lúc bắt đầu các số đếm này khác xa các tần suất thật. Với $k = 0$, chi phí này nhỏ, 0.014 bit cho mỗi byte. Với $k = 2$ có 1197 danh sách số đếm, và với bước 1 thì các giá trị ban đầu bằng 1 có ảnh hưởng quá lớn. Bước 32 làm cho các giá trị ban đầu kém quan trọng hơn. Kết quả tốt nhất là 55098 byte, với $k = 2$.
3. Với $k = 3$, entropy lại giảm, nhưng bộ mã hóa kém đi. Nhiều khối chỉ xuất hiện vài lần, nên các số đếm của chúng không bao giờ trở nên tốt. Với $k$ đủ lớn, mỗi khối xuất hiện một lần và entropy bằng 0, mặc dù văn bản vẫn mang thông tin. Chương 6 đo chi phí này của việc học.
:::

::: solution exr:srcd-lean-kraft
Định lý trong Mathlib là `InformationTheory.IsPrefixFree.finsetSum_one_div_card_pow_length_le_one`. Định lý này nói về một tập từ hữu hạn. Điều kiện `hc` nói rằng không từ nào là đoạn đầu của từ của một chữ cái khác. Vậy ánh xạ $c$ là đơn ánh, và tổng trên các chữ cái là tổng trên tập các từ.

```lean
import Mathlib.InformationTheory.Coding.Kraft
import Mathlib.Tactic

theorem kraft_lengths {ι : Type*} [Fintype ι] {D : ℕ} (hD : 0 < D)
    (c : ι → List (Fin D)) (hc : ∀ i j, c i <+: c j → i = j) :
    ∑ i, (1 / (D : ℝ)) ^ (c i).length ≤ 1 := by
  classical
  have : Nonempty (Fin D) := ⟨⟨0, hD⟩⟩
  have hinj : Function.Injective c := fun i j h => hc i j (h ▸ List.prefix_rfl)
  let S : Finset (List (Fin D)) := Finset.univ.image c
  have hS : InformationTheory.IsPrefixFree (S : Set (List (Fin D))) := by
    intro x hx y hy hxy
    obtain ⟨i, -, rfl⟩ := Finset.mem_image.mp (Finset.mem_coe.mp hx)
    obtain ⟨j, -, rfl⟩ := Finset.mem_image.mp (Finset.mem_coe.mp hy)
    rw [hc i j hxy]
  have h := hS.finsetSum_one_div_card_pow_length_le_one
  rw [Fintype.card_fin] at h
  calc ∑ i, (1 / (D : ℝ)) ^ (c i).length
      = ∑ w ∈ S, (1 / (D : ℝ)) ^ w.length :=
        (Finset.sum_image (f := fun w : List (Fin D) => (1 / (D : ℝ)) ^ w.length)
          fun _ _ _ _ hij => hinj hij).symm
    _ ≤ 1 := h
```
:::
