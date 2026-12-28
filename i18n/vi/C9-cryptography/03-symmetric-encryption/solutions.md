---
title: "Lời giải"
source: content/C9-cryptography/03-symmetric-encryption/solutions.md
source_hash: "8a0b6321"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:symc-opening
1. Kẻ tấn công biết được dãy đệm $G(k) = c \oplus m$, hoặc phần đầu của dãy đệm. Không có mâu thuẫn nào, vì thông điệp đã được biết từ trước và dãy đệm chỉ được dùng một lần. Mệnh đề không nói gì về một thông điệp thứ hai dùng dãy đệm này.
2. Bốn xâu bằng 0 vẫn bằng 0. Dòng 3 đặt một hằng khác 0 vào mỗi cột.
3. Hai thông điệp trong cùng một giây nhận cùng một số dùng một lần, và do đó cùng một dãy đệm. Điều tương tự xảy ra khi đồng hồ bị chỉnh lùi lại.
:::

::: answer chk:symc-cpa
1. Sau ngày đầu tiên, $r$ cố định và $\mathrm{Enc}$ không thực hiện lựa chọn ngẫu nhiên nào. Vậy một kẻ tấn công với một truy vấn có lợi thế $\frac12$.
2. Phép mã hóa không che giấu độ dài. Với hai độ dài khác nhau, kẻ tấn công sẽ thắng mọi hệ mã có bản mã dài ra theo thông điệp.
3. Số hạng đó bằng $q(q-1)/2^{129} < 2^{80 - 129} = 2^{-49}$.
:::

::: answer chk:symc-aes
1. Nghịch đảo của $\texttt{01}$ là $\texttt{01}$, nên chỉ có $b_0 = 1$. Bit này xuất hiện trong $s_0, s_1, s_2, s_3, s_4$, và điều này cho $\texttt{1f}$. Khi đó $S(\texttt{01}) = \texttt{1f} \oplus \texttt{63} = \texttt{7c}$.
2. Chỉ bốn byte. Khi đó mỗi cột đứng riêng trong mọi vòng.
3. Với MixColumns, bản mã sẽ là $c' = Mx \oplus K_{10}$. Vì $M^{-1}$ công khai, kẻ tấn công có thể tính $M^{-1} c' = x \oplus M^{-1} K_{10}$. Đây là hệ mã không có MixColumns và có một khóa vòng cuối khác. Vậy ma trận ở vòng cuối sẽ không làm kẻ tấn công tốn thêm gì.
:::

::: answer chk:symc-modes
1. Khối $m_2 = E_k^{-1}(c_2) \oplus c_1$ trở thành nhiễu, và $m_3 = E_k^{-1}(c_3) \oplus c_2$ có một bit sai. Mọi khối khác đều đúng.
2. Công thức $m_i = E_k^{-1}(c_i) \oplus c_{i-1}$ chỉ cần các khối của bản mã, và các khối này đều đã biết. Khi mã hóa, $c_{i-1}$ phải được tính trước $c_i$.
3. Số hạng đó bằng $q(q-1)/2^{97} < 2^{64 - 97} = 2^{-33}$.
:::

::: answer chk:symc-cca
1. Chỉ riêng bản mã thách đấu mới cho câu trả lời miễn phí. Một bên nhận thật cũng phản ứng với một bản mã bị sửa, nên một định nghĩa cấm những truy vấn như vậy sẽ bỏ sót các tấn công thật.
2. Bên nhận sẽ không phân biệt được thông điệp với phần đệm của nó. Một thông điệp 32 byte kết thúc bằng $\texttt{01}$ sẽ mất byte cuối.
3. Bên nhận đọc được $m_1 \oplus d$ ở khối đầu tiên và mọi khối khác không thay đổi.
:::

::: answer chk:symc-search
1. Việc tìm kiếm mất $2^{80}/10^{15}$ giây, tức là khoảng 38 năm.
2. Kẻ tấn công cắt $2^\kappa$ khóa cho $k_1$ thành 16 phần. Với mỗi phần, kẻ tấn công điền bảng và chạy qua mọi $k'$. Như vậy có $2^\kappa + 16 \cdot 2^\kappa = 17 \cdot 2^\kappa$ lần gọi thay cho $2 \cdot 2^\kappa$.
3. Khoảng $2^{32} \cdot 2^{-64} = 2^{-32}$, tức là không có ứng viên sai nào.
:::

::: answer chk:symc-differential
1. Ta có $S(\texttt{f}) \oplus S(\texttt{0}) = \texttt{7} \oplus \texttt{e} = \texttt{9}$ và $S(\texttt{e}) \oplus S(\texttt{1}) = \texttt{0} \oplus \texttt{4} = \texttt{4}$.
2. Xác suất là $\frac38 \cdot \frac38 = \frac{9}{64}$, qua hai vòng.
3. Ví dụ 1, 4, 16, 4. Chứng minh cho ta $1 + 4 \ge 5$ và $16 + 4 \ge 5 \cdot 4$.
:::

::: answer chk:symc-link-d5
1. Số nhánh bằng 2, vì ma trận đơn vị biến $u$ thành $u$, nên hai phần có cùng trọng số, và trọng số nhỏ nhất của một $u$ khác 0 là 1.
2. Đó là từ $(\texttt{01}, 0, 0, 0, \texttt{02}, \texttt{01}, \texttt{01}, \texttt{03})$, có trọng số 5.
3. Không. Lấy $u$ có đúng một byte khác 0, nằm ở cột chứa phần tử này. Khi đó ảnh có nhiều nhất là 3 byte khác 0, và tổng không vượt quá 4.
:::

## Bài tập

::: solution exr:symc-two-texts
1. Tổng là $\texttt{04 04 07 10 00 12 07 17 00 19 0e 1d}$. Tổng bằng 0 ở các vị trí 5 và 9, nên hai văn bản trùng nhau ở đó.
2. Từ THE là $\texttt{54 48 45}$. Cộng vào $\texttt{12 07 17}$ ở các vị trí 6 đến 8, ta được $\texttt{46 4f 52}$, tức là FOR.
3. Từ SEND là $\texttt{53 45 4e 44}$. Cộng vào $\texttt{04 04 07 10}$, ta được $\texttt{57 41 49 54}$, tức là WAIT. Các vị trí 5 và 9 trông như dấu cách, nên hai văn bản là SEND THE và WAIT FOR, mỗi văn bản có một từ cuối gồm ba chữ cái. Hai từ này có hiệu $\texttt{19 0e 1d}$. Các từ MAP và TOM khớp, vì $\texttt{4d} \oplus \texttt{54} = \texttt{19}$, $\texttt{41} \oplus \texttt{4f} = \texttt{0e}$ và $\texttt{50} \oplus \texttt{4d} = \texttt{1d}$. Bước cuối là một phỏng đoán hợp lý, không phải một chứng minh.
:::

::: solution exr:symc-field
1. Mỗi tích là tích đứng trước, dịch đi một vị trí, và được cộng thêm $\texttt{1b}$ khi một bit rơi ra ngoài. Các tích với $\texttt{02}, \texttt{04}, \texttt{08}, \texttt{10}, \texttt{20}, \texttt{40}, \texttt{80}$ là $\texttt{ae}, \texttt{47}, \texttt{8e}, \texttt{07}, \texttt{0e}, \texttt{1c}, \texttt{38}$. Vì $\texttt{83} = \texttt{80} \oplus \texttt{02} \oplus \texttt{01}$, kết quả là $\texttt{38} \oplus \texttt{ae} \oplus \texttt{57} = \texttt{c1}$.
2. Với $\texttt{53}$, danh sách là $\texttt{a6}, \texttt{57}, \texttt{ae}, \texttt{47}, \texttt{8e}, \texttt{07}, \texttt{0e}$. Vì $\texttt{ca} = \texttt{80} \oplus \texttt{40} \oplus \texttt{08} \oplus \texttt{02}$, tích là $\texttt{0e} \oplus \texttt{07} \oplus \texttt{ae} \oplus \texttt{a6} = \texttt{01}$.
:::

::: solution exr:symc-ctr-inverse
1. Thuật toán $\mathrm{Dec}$ trả về các khối $c_i \oplus E_k(N \,\|\, \langle i - 1 \rangle)$. Theo @eq:symc-ctr, khối này bằng $m_i$, vì dãy đệm được cộng hai lần. Bên nhận tính cùng các dãy đệm như bên gửi, và các dãy đệm này chỉ dùng $E_k$.
2. Ta có $1000 = 62 \cdot 16 + 8$. Vậy Bob cần đầu ra ứng với đầu vào $N \,\|\, \langle 62 \rangle$, và Bob lấy byte số 8 của đầu ra đó, đếm từ 0.
3. Có. Chứng minh đi từ trò chơi 0 đến trò chơi 2 trong một bước, với $\mathrm{Adv}(\mathcal{D})$ của một bộ phân biệt đối với một hàm giả ngẫu nhiên. Số hạng thứ hai, là cái giá cho bước từ một hoán vị sang một hàm, biến mất.
:::

::: solution exr:symc-deterministic
Cho $m_0 \ne m_1$ có cùng độ dài. Kẻ tấn công yêu cầu bản mã của $m_0$ và nhận $c^*$. Sau đó kẻ tấn công gửi cặp $(m_0, m_1)$ và nhận $c$. Kẻ tấn công trả lời 0 nếu $c = c^*$, và 1 nếu không.

Nếu $b = 0$ thì $c = c^*$, vì $\mathrm{Enc}$ không thực hiện lựa chọn ngẫu nhiên nào. Nếu $b = 1$ thì $\mathrm{Dec}(k, c) = m_1$ và $\mathrm{Dec}(k, c^*) = m_0$, nên $c \ne c^*$. Đây là chỗ dùng đến tính đúng của phép giải mã. Kẻ tấn công luôn thắng, và lợi thế của nó là $\frac12$.

Với phần thứ hai, lấy một hệ mã như vậy và cho $\mathrm{Enc}'(k, m) = r \,\|\, \mathrm{Enc}(k, m)$ với một bit ngẫu nhiên $r$ mà $\mathrm{Dec}'$ bỏ qua. Kẻ tấn công bỏ bit đầu tiên và thắng như trước. Vậy một lựa chọn ngẫu nhiên chỉ có ích nếu lựa chọn đó thay đổi phần phụ thuộc vào thông điệp.
:::

::: solution exr:symc-malleable
Dãy đệm của $N \,\|\, y$ là một hàm chỉ phụ thuộc vào $k$ và $N$. Gọi dãy đệm này là $w$, nên $y = w \oplus m$. Xâu $N \,\|\, (y \oplus d)$ có cùng số dùng một lần, và được giải mã thành $w \oplus y \oplus d = m \oplus d$.

Kẻ tấn công gửi $m_0 = 0^n$ và $m_1 = 1^n$ và nhận $N \,\|\, y$. Kẻ tấn công lấy $d = 1 0^{n-1}$ và yêu cầu giải mã $N \,\|\, (y \oplus d)$. Xâu này không phải là bản mã thách đấu, nên truy vấn được phép. Câu trả lời là $m_b \oplus d$. Kẻ tấn công cộng thêm $d$ và đọc được $m_b$. Kẻ tấn công luôn thắng, và lợi thế là $\frac12$.

Trong chế độ CBC, kẻ tấn công gửi cùng hai khối đó và nhận $c_0 \,\|\, c_1$. Kẻ tấn công yêu cầu giải mã $(c_0 \oplus d) \,\|\, c_1$. Câu trả lời là $E_k^{-1}(c_1) \oplus c_0 \oplus d = m_b \oplus d$, và một lần nữa kẻ tấn công đọc được $b$.
:::

::: solution exr:symc-double
1. Bước 2 gọi $E_k$ một lần với mỗi khóa trong $2^\kappa$ khóa và mỗi lần lưu một mục. Bước 3 gọi $E_{k'}^{-1}$ một lần với mỗi khóa. Như vậy có $2^{\kappa + 1}$ lần gọi. Một cặp $(k, k')$ là một ứng viên khi và chỉ khi $E_k(m) = E_{k'}^{-1}(c)$. Ta áp dụng hoán vị $E_{k'}$ cho cả hai vế và được $E_{k'}(E_k(m)) = c$, và mỗi bước đều đảo ngược được. Cặp đúng thỏa mãn phương trình này. Có $2^{2\kappa} - 1$ cặp sai, và mỗi cặp sai là một ứng viên với xác suất $2^{-n}$. Theo tính tuyến tính, kỳ vọng của số ứng viên sai là $(2^{2\kappa} - 1)\, 2^{-n} < 2^{2\kappa - n}$.
2. Với $s$ cặp, còn lại khoảng $2^{112 - 64 s}$ khóa sai. Với $s = 1$, số này là $2^{48}$, và với $s = 2$, số này là $2^{-16}$. Vậy hai cặp là đủ.
3. Từ $c = E_{k_3}(E_{k_2}^{-1}(E_{k_1}(m)))$ suy ra $E_{k_1}(m) = E_{k_2}(E_{k_3}^{-1}(c))$. Hãy lưu $k_1$ ở mục $E_{k_1}(m)$ với mọi $k_1$. Với mỗi $k_3$, tính $z = E_{k_3}^{-1}(c)$, và với mỗi $k_2$, tìm $E_{k_2}(z)$ trong bảng. Số lần gọi là $2^\kappa + 2^\kappa + 2^{2\kappa}$, tức là khoảng $2^{2\kappa}$. Còn lại khoảng $2^{3\kappa - n}$ ứng viên để kiểm tra bằng những cặp khác.
:::

::: solution exr:symc-cbc-iv
Gọi $\langle j \rangle$ là khối của số $j$.

1. Kẻ tấn công yêu cầu bản mã của khối $m = 0$. Giá trị khởi đầu là $\langle 1 \rangle$, nên kẻ tấn công nhận $c_1 = E_k(\langle 1 \rangle)$. Kẻ tấn công biết rằng giá trị khởi đầu tiếp theo là $\langle 2 \rangle$. Kẻ tấn công gửi $m_0 = \langle 1 \rangle \oplus \langle 2 \rangle$ và $m_1 = 0$. Với $b = 0$, đầu vào của $E_k$ là $\langle 1 \rangle$, và khối mới bằng $c_1$. Với $b = 1$, đầu vào là $\langle 2 \rangle$, và khối mới khác $c_1$, vì $E_k$ là một hoán vị. Vậy kẻ tấn công luôn thắng.
2. Có, với một thay đổi nhỏ. Sau câu trả lời đầu tiên $c_0 \,\|\, c_1$, kẻ tấn công biết rằng giá trị khởi đầu tiếp theo là $c_1$. Kẻ tấn công gửi $m_0 = c_0 \oplus c_1$ và một khối bất kỳ khác làm $m_1$. Với $b = 0$, đầu vào của $E_k$ là $c_0$, như trong truy vấn.
3. Gọi $q$ là số thông điệp. Trước hết, hãy thay $E_{k'}$ bằng một hoán vị phân phối đều. Một bộ phân biệt $\mathcal{D}'$ tự chọn $k$ và $b$ và hỏi máy tiên tri của mình để lấy nhiều nhất là $q$ giá trị khởi đầu, nên bước này tốn $\mathrm{Adv}(\mathcal{D}')$. Sau đó, hãy thay hoán vị bằng một hàm phân phối đều, và bước này tốn không quá $q(q-1)/2^{n+1}$. Các số dùng một lần đều khác nhau, nên lúc này các giá trị khởi đầu là những khối phân phối đều và độc lập, và đây là chế độ CBC như trong @def:symc-cbc. Theo @thm:symc-cbc,
$$ \mathrm{Adv}(\mathcal{A}) \le \mathrm{Adv}(\mathcal{D}) + \mathrm{Adv}(\mathcal{D}') + \frac{\sigma(\sigma-1)}{2^n} + \frac{q(q-1)}{2^{n+1}} . $$
Với một kẻ tấn công hiệu quả, cả bốn số hạng đều không đáng kể.
:::

::: solution exr:symc-ctr-repeat
1. Các dãy đệm bằng nhau, nên
$$ c \oplus c' = m \oplus m' = \texttt{00 0a 13 11 00 15 1b 00 00 00 00 00 00 0d} . $$
Hai thông điệp trùng nhau ở các vị trí 1, 5 và 8 đến 13.
2. Ta có $m' = m \oplus c \oplus c'$. Các chữ cái E, E, T ở các vị trí 2 đến 4 trở thành $\texttt{45} \oplus \texttt{0a} = \texttt{4f}$, $\texttt{45} \oplus \texttt{13} = \texttt{56}$ và $\texttt{54} \oplus \texttt{11} = \texttt{45}$, tức là O, V, E. Từ AT trở thành TO, và chữ số $\texttt{39}$ trở thành $\texttt{34}$. Thông điệp là MOVE TO PIER 4.
3. Lấy hai thông điệp có các đầu vào đầu tiên là $r$ và $r'$. Hai thông điệp này có một đầu vào chung chỉ khi $r - r'$ là một trong $2\ell - 1$ số $-(\ell - 1), \ldots, \ell - 1$ modulo $2^n$. Vì $r$ và $r'$ phân phối đều và độc lập, điều này có xác suất không vượt quá $(2\ell - 1)/2^n$. Bên trong một thông điệp, không có đầu vào nào lặp lại khi $\ell \le 2^n$. Khi $\ell > 2^n$, cận cần chứng minh lớn hơn 1. Có $q(q-1)/2$ cặp thông điệp, nên xác suất không vượt quá
$$ \frac{q(q-1)}{2} \cdot \frac{2\ell - 1}{2^n} < \frac{q^2 \ell}{2^n} . $$
:::

::: solution exr:symc-ctr-loss
1. Với $b = 0$, các khối của bản mã là $E_k(N \,\|\, \langle i \rangle)$ với $\ell$ đầu vào khác nhau. Các khối này khác nhau, vì $E_k$ là một hoán vị. Vậy kẻ tấn công luôn trả lời 0. Với $b = 1$, thông điệp phân phối đều và độc lập với dãy đệm, nên bản mã gồm $\ell$ khối phân phối đều và độc lập. Kẻ tấn công trả lời 1 với xác suất $\rho$. Theo @prop:secd-two-forms, lợi thế của kẻ tấn công là $\frac12 \lvert \rho - 0 \rvert$.
2. Theo @prop:birthday, với $n = 64$ ta có $\rho \approx 1 - e^{-\ell^2/2^{n+1}} = 1 - e^{-1/2} = 0.393$, và lợi thế khoảng $0.197$. Với $n = 128$, ta có $\rho \le \ell(\ell - 1)/2^{129} < 2^{-33}$, nên lợi thế nhỏ hơn $2^{-34}$.
3. Các giá trị của một hàm phân phối đều tại những điểm khác nhau là những khối phân phối đều và độc lập, và các giá trị này lặp lại với cùng tần suất như các khối của một văn bản ngẫu nhiên. Vậy các phần thứ hai trông như nhau với cả hai thông điệp, trừ khi hai trong số các xâu $r$ bằng nhau.
:::

::: solution exr:symc-small-trail
1. Tám cặp $\{x, x \oplus 4\}$ với $x = \texttt{0}, \texttt{1}, \texttt{2}, \texttt{3}, \texttt{8}, \texttt{9}, \texttt{a}, \texttt{b}$ có các hiệu đầu ra $\texttt{c}, \texttt{b}, \texttt{6}, \texttt{9}, \texttt{6}, \texttt{3}, \texttt{6}, \texttt{b}$. Giá trị $\texttt{6}$ xuất hiện ở ba cặp, nên $D_S(\texttt{4}, \texttt{6}) = 6$.
2. Ở vòng 1, $\texttt{0b00}$ trở thành $\texttt{0200}$. Bit 1 của chữ số 2 đi đến bit 2 của chữ số 1, nên hiệu tiếp theo là $\texttt{0040}$. Ở vòng 2, hiệu này trở thành $\texttt{0060}$. Các bit 1 và 2 của chữ số 1 đi đến bit 1 của các chữ số 1 và 2, và điều này cho $\texttt{0220}$. Ở vòng 3, cả hai hộp S hoạt động đều biến $\texttt{2}$ thành $\texttt{5}$, nên ta có $\texttt{0550}$. Các bit 0 và 2 của các chữ số 1 và 2 đi đến các bit 1 và 2 của các chữ số 0 và 2. Hiệu trước vòng 4 là $\texttt{0606}$.
3. Xác suất là $\frac12 \cdot \frac38 \cdot \frac38 \cdot \frac38 = \frac{27}{1024} \approx 0.026$. Trong 400 cặp, khoảng 10.5 cặp đi theo vết này, so với 14 cặp cho vết có xác suất $\frac{9}{256} = \frac{36}{1024}$.
:::

::: solution exr:symc-many
Gọi $h_i$ là xác suất để $\mathcal{A}$ trả lời 1 trong $H_i$. Trò chơi với $q$ cặp là $H_0$ khi $b = 0$ và là $H_q$ khi $b = 1$. Vậy theo @prop:secd-two-forms, $\mathrm{Adv}(\mathcal{A}) = \frac12 \lvert h_q - h_0 \rvert$.

Kẻ tấn công $\mathcal{B}$ chọn $i \leftarrow \{1, \ldots, q\}$ và chạy $\mathcal{A}$. Khi $\mathcal{A}$ gửi cặp số $j$, kẻ tấn công $\mathcal{B}$ làm như sau.

- Với $j < i$, kẻ tấn công $\mathcal{B}$ yêu cầu người thách đấu của mình mã hóa $m_1^j$ và chuyển bản mã đi tiếp.
- Với $j = i$, kẻ tấn công $\mathcal{B}$ gửi cặp này làm cặp của chính mình và chuyển bản mã thách đấu đi tiếp.
- Với $j > i$, kẻ tấn công $\mathcal{B}$ yêu cầu bản mã của $m_0^j$ và chuyển bản mã đi tiếp.

Cuối cùng, $\mathcal{B}$ trả về câu trả lời của $\mathcal{A}$. Nếu $\mathcal{A}$ dừng trước cặp số $i$, thì $\mathcal{B}$ gửi một cặp gồm hai thông điệp bằng nhau và bỏ qua bản mã thách đấu. Trong trường hợp này, $H_{i-1}$ và $H_i$ như nhau đối với $\mathcal{A}$. Vậy $\mathcal{B}$ gửi một cặp và nhiều nhất là $q - 1$ thông điệp.

Cố định $i$. Nếu bit của người thách đấu là 0 thì $\mathcal{A}$ thấy trò chơi $H_{i-1}$, và nếu bit đó là 1 thì $\mathcal{A}$ thấy trò chơi $H_i$. Vì $i$ phân phối đều, các xác suất để $\mathcal{B}$ trả lời 1 trong hai thế giới của nó có hiệu
$$ \frac1q \sum_{i=1}^{q} (h_i - h_{i-1}) = \frac{h_q - h_0}{q} . $$
Một nửa giá trị tuyệt đối của hiệu này là $\mathrm{Adv}(\mathcal{B}) = \mathrm{Adv}(\mathcal{A})/q$.

Nếu $\mathcal{A}$ hiệu quả thì $q$ không vượt quá một đa thức, và $\mathcal{B}$ hiệu quả. Vậy $\mathrm{Adv}(\mathcal{A}) = q\, \mathrm{Adv}(\mathcal{B})$ là không đáng kể.
:::

::: solution exr:symc-sbox
1. Theo @eq:symc-sbox, phần tuyến tính là $s_i = b_i + b_{i-1} + b_{i-2} + b_{i-3} + b_{i-4}$ trên $\mathbb{F}_2$, với các chỉ số lấy modulo 8. Nếu đọc byte $b$ là $\sum b_i z^i$ modulo $z^8 + 1$, thì $L$ là phép nhân với $e = 1 + z + z^2 + z^3 + z^4$. Ta có $z^8 + 1 = (z + 1)^8$, và $e(1) = 1 \ne 0$. Vậy $e$ nguyên tố cùng nhau với $z^8 + 1$ và có nghịch đảo modulo $z^8 + 1$. Do đó $L$ là song ánh.

2. Phương trình $S(x \oplus a) \oplus S(x) = b$ có nghĩa là $(x + a)^{-1} + x^{-1} = c$ với $c = L^{-1}(b)$, trong đó $0^{-1} = 0$. Với $x \ne 0, a$, ta nhân với $x(x + a)$ và được $a = c\, x (x + a)$, tức là $x^2 + ax + a/c = 0$. Các bước này đảo ngược được. Các số $0$ và $a$ không phải là nghiệm, vì $a/c \ne 0$. Với $x = 0$ và với $x = a$, vế trái của phương trình bằng $a^{-1}$, nên hai số này là nghiệm khi và chỉ khi $c = a^{-1}$.

3. Đặt $x = ay$. Đa thức trở thành $y^2 + y = 1/(ac)$. Ánh xạ $y \mapsto y^2 + y$ cộng tính với hạt nhân $\{0, 1\}$. Vậy ánh xạ này nhận 128 giá trị, mỗi giá trị hai lần, và một trong các giá trị đó là 0. Nhóm nhân của $\mathbb{F}_{256}$ là nhóm cyclic cấp $255 = 3 \cdot 85$, nên nhóm này có một phần tử $y$ cấp 3. Với phần tử này, $y^2 + y + 1 = 0$, và do đó giá trị 1 đạt được.

Cố định $a \ne 0$. Với $c = 0$, không có nghiệm, vì $S$ là đơn ánh. Khi $c$ chạy qua 255 giá trị còn lại, $1/(ac)$ chạy qua mọi phần tử khác 0. Với 127 phần tử trong số đó, đa thức có hai nghiệm, và với 128 phần tử còn lại, đa thức không có nghiệm. Giá trị $c = a^{-1}$ ứng với $1/(ac) = 1$, nên giá trị này là một trong 127 giá trị đó. Giá trị này có hai nghiệm của đa thức và thêm các nghiệm $0$ và $a$, nên tổng cộng có 4 nghiệm. 126 giá trị còn lại có 2 nghiệm. Vì $b = L(c)$ là một song ánh, các số đếm này cũng đúng với $b$.
:::

::: solution exr:symc-mixcolumns
1. Cho $\operatorname{wt}(u) = j \ge 1$ và giả sử $\operatorname{wt}(Au) \le r - j$. Khi đó $Au$ có ít nhất là $j$ phần tử bằng 0. Hãy chọn $j$ hàng của $A$ ở những chỗ đó và $j$ cột ở những chỗ $u$ khác 0. Ma trận con vuông này biến phần khác 0 của $u$ thành 0, nên ma trận con đó không khả nghịch, và đây là một mâu thuẫn. Do đó $\operatorname{wt}(Au) \ge r + 1 - j$.

2. Cho $P$ có phần tử 1 tại các vị trí $(i, i + 1)$ modulo 4. Khi đó $P^4 = I$ và $M = \texttt{02}\, I + \texttt{03}\, P + P^2 + P^3$. Trong đặc số 2, bình phương được lấy theo từng số hạng, và $\texttt{02}^2 = \texttt{04}$, $\texttt{03}^2 = \texttt{05}$. Vậy
$$ M^2 = \texttt{04}\, I + \texttt{05}\, P^2 + P^4 + P^6 = \texttt{05}\, I + \texttt{04}\, P^2, \qquad M^4 = \texttt{11}\, I + \texttt{10}\, P^4 = I . $$
Do đó $(\det M)^4 = 1$. Trong đặc số 2, đẳng thức này là $(\det M - 1)^4 = 0$, nên $\det M = 1$. Ngoài ra $M^{-1} = M^3$.

3. Các phần tử $\texttt{01}, \texttt{02}, \texttt{03}$ khác 0, và $\det M = 1$. Điều này giải quyết 16 ma trận con cỡ 1 và chính ma trận $M$.

Sai khác thứ tự, và sai khác những dấu không quan trọng ở đây, các định thức cỡ 3 là các phần tử của $\det M \cdot M^{-1} = M^3$. Ta nhân $M^2$ với $M$. Các hệ số của $I, P, P^2, P^3$ là
$$ \texttt{05} \cdot \texttt{02} + \texttt{04} = \texttt{0e}, \quad \texttt{05} \cdot \texttt{03} + \texttt{04} = \texttt{0b}, \quad \texttt{05} + \texttt{04} \cdot \texttt{02} = \texttt{0d}, \quad \texttt{05} + \texttt{04} \cdot \texttt{03} = \texttt{09} . $$
Không hệ số nào bằng 0. Điều này giải quyết thêm 16 ma trận.

Với cỡ 2, một phép dịch vòng đồng thời các hàng và các cột giữ nguyên $M$. Vậy chỉ cần lấy hàng thứ nhất với hàng thứ hai, và hàng thứ nhất với hàng thứ ba. Mọi cặp hàng khác đều có được từ hai cặp này bằng các phép dịch. Với các cột 12, 13, 14, 23, 24, 34, các định thức là
$$ \begin{aligned} \text{hàng 1 và 2:} \quad & \texttt{07}, \texttt{07}, \texttt{03}, \texttt{07}, \texttt{01}, \texttt{02}, \\ \text{hàng 1 và 3:} \quad & \texttt{01}, \texttt{05}, \texttt{07}, \texttt{07}, \texttt{04}, \texttt{01} . \end{aligned} $$
Chẳng hạn, định thức đầu tiên là $\texttt{02} \cdot \texttt{02} + \texttt{03} \cdot \texttt{01} = \texttt{07}$. Không định thức nào bằng 0, và điều này giải quyết 36 ma trận cuối cùng.

4. Theo các phần 1 và 3, số nhánh ít nhất là 5. Cột có các byte $\texttt{01}, 0, 0, 0$ được biến thành $\texttt{02}, \texttt{01}, \texttt{01}, \texttt{03}$, nên số nhánh bằng 5. Với hai cột có hiệu $u \ne 0$ có trọng số $j$, các ảnh có hiệu $Mu$, và trọng số của hiệu này ít nhất là $5 - j$.
:::

::: solution exr:symc-key-leak
1. Hệ mã mới giải mã đúng. Cho $\mathcal{A}'$ chơi trò chơi chọn bản rõ với hệ mã mới. Khi đó $\mathcal{A}$ chạy $\mathcal{A}'$, chuyển mọi thông điệp và cặp thông điệp đến người thách đấu của chính mình, và đặt một số 0 trước mỗi bản mã nhận về. Đây đúng là trò chơi của $\mathcal{A}'$, nên cả hai có cùng lợi thế. Trò chơi không bao giờ dùng $\mathrm{Dec}'$, và do đó dòng xấu $\mathrm{Dec}'(k, 1 \,\|\, w) = k$ không gây hại gì.
2. Kẻ tấn công gửi hai thông điệp khác nhau $m_0$ và $m_1$ và nhận bản mã thách đấu $0 \,\|\, c$. Kẻ tấn công yêu cầu giải mã xâu $1$ và nhận $k$. Truy vấn này được phép. Sau đó kẻ tấn công tính $\mathrm{Dec}(k, c) = m_b$. Kẻ tấn công luôn thắng, và lợi thế của nó là $\frac12$.
3. Với $1 \le i \le \kappa$, cho $\mathrm{Dec}'(k, 1 \,\|\, \langle i \rangle)$ là thông điệp $0^\kappa$ nếu bit số $i$ của $k$ bằng 1, và là $\bot$ nếu bit đó bằng 0. Mọi xâu khác bắt đầu bằng 1 đều cho $\bot$. Truy vấn với $i$ cho biết bit số $i$, nên $\kappa$ truy vấn cho khóa. Như trong tấn công dùng máy kiểm tra phần đệm, một bit cho mỗi câu trả lời là đủ.
:::

::: solution exr:symc-vaudenay
1. Xâu $x \oplus r$ phân phối đều. Xâu này kết thúc bằng một phần đệm độ dài $p$ khi và chỉ khi $p$ byte cuối của nó đều có giá trị $p$, và điều này có xác suất $W^{-p}$. Các biến cố ứng với các $p$ khác nhau loại trừ nhau, vì byte cuối bằng $p$. Vậy tổng là đúng. Sau một câu trả lời “có”, phần đệm có độ dài 1 với xác suất
$$ \frac{W^{-1}}{W^{-1} + \cdots + W^{-b}} > \frac{W^{-1}}{W^{-1}/(1 - W^{-1})} = 1 - \frac1W , $$
vì tổng hữu hạn nhỏ hơn tổng của cả chuỗi cấp số nhân.

2. Giả sử phần đệm có độ dài $p$. Phần đệm chiếm các byte $b - p + 1, \ldots, b$. Chừng nào chỉ những byte đứng trước phần đệm bị thay đổi, $p$ byte cuối vẫn giữ nguyên và câu trả lời là “có”. Nếu $p \ge 2$ thì việc thay đổi byte $i = b - p + 1 \le b - 1$ cho byte này một giá trị khác $p$. Byte cuối vẫn bằng $p$, nên câu trả lời là “không”. Do đó câu trả lời “không” đầu tiên ở byte $i$ cho $p = b + 1 - i$. Nếu cả $b - 1$ câu trả lời đều là “có” thì $p = 1$. Với $r$ ban đầu, ta có $x_j = r_j \oplus p$ tại $p$ vị trí cuối $j$.

3. Bắt đầu với $r = 0$ và thử $r_b = 0, 1, 2, \ldots$ cho đến câu trả lời “có” đầu tiên. Sau đó tìm $p$ như trong phần 2, với nhiều nhất là $b - 1$ truy vấn, và do đó tìm được $p$ byte cuối của $x$. Với mỗi byte còn lại $j = b - p, \ldots, 1$, đặt $p' = b + 1 - j \ge 2$. Cho $r_i = x_i \oplus p'$ với $i > j$ và $r_i = 0$ với $i < j$. Khi đó $p' - 1$ byte cuối của $x \oplus r$ bằng $p'$, nên câu trả lời là “có” khi và chỉ khi $x_j \oplus r_j = p'$. Thử $r_j = 0, 1, 2, \ldots$ cho đến khi điều này xảy ra.

Gọi $T_j$ là 1 cộng với số $x_j \oplus (b + 1 - j)$. Việc tìm một byte $j < b$ tốn $T_j$ truy vấn. Lần tìm đầu tiên tốn nhiều nhất là $T_b$ truy vấn, vì $r_b = x_b \oplus 1$ luôn cho câu trả lời “có”. Vậy số truy vấn không vượt quá $T_1 + \cdots + T_b + b - 1$. Với $x$ phân phối đều, mỗi $T_j$ phân phối đều trên $1, \ldots, W$ với trung bình $(W + 1)/2$. Theo tính tuyến tính, trung bình của tổng là $b(W+1)/2 + b - 1$. Với $b = 16$ và $W = 256$, số này bằng $2056 + 15 = 2071$. Việc tìm khóa không xuất hiện trong số này.

4. Câu trả lời là “có” khi và chỉ khi $x_b \oplus r_b$ nằm trong $Q = \{1, \ldots, 16\}$. Câu trả lời không phụ thuộc vào các byte khác của $x$, nên không có thông tin gì về các byte đó lộ ra. Kẻ tấn công thử cả 256 giá trị của $r_b$ và nhận được tập $x_b \oplus Q$. Ta chứng minh rằng tập này xác định $x_b$. Giả sử $x_b \oplus Q = x_b' \oplus Q$ và $s = x_b \oplus x_b' \ne 0$. Khi đó $s \oplus Q = Q$. Nếu $s \in Q$ thì $s \oplus s = 0$ thuộc $Q$, và điều này sai. Vậy $s > 16$. Nhưng $s \oplus 1$ thuộc $Q$, và số này khác $s$ một đơn vị, nên $s = 17$. Khi đó $17 \oplus 2 = 19$ thuộc $Q$, và điều này cũng sai. Vậy loại phần đệm này làm lộ một byte của mỗi khối, còn phần đệm của @sec:symc-cca làm lộ tất cả.
:::

::: solution exr:symc-wide-trail
Gọi $A_j$ là mẫu của các byte khác 0 trước vòng $j$, và $B_j$ là mẫu sau $\pi$ ở vòng $j$. Như trong @prop:symc-active-boxes, cho $\lvert \cdot \rvert$ đếm các byte khác 0 và $c(\cdot)$ đếm các cột khác 0. Khi đó $\lvert A_j \rvert = \lvert B_j \rvert$ và $c(B_j) = c(A_{j+1})$.

1. Các byte của một cột, gồm $r$ byte, đi đến $r$ cột khác nhau, nên phải có ít nhất là $r$ cột. Giả sử hai byte của một cột sau $\pi$ đến từ cùng một cột trước $\pi$. Khi đó $\pi$ đã đưa hai byte của một cột đến cùng một cột, và điều này bị loại trừ.

2. Một cột khác 0 của $B_j$ và ảnh của nó trong $A_{j+1}$ có tổng cộng ít nhất là $B$ byte khác 0. Vậy $\lvert A_j \rvert + \lvert A_{j+1} \rvert \ge B\, c(B_j)$. Với $j = 1$ và $j = 3$, điều này cho ít nhất là $B\,(c(A_2) + c(B_3))$ hộp S hoạt động. Lấy một cột khác 0 của $B_2$ có $u$ byte khác 0, và ảnh của cột này có $v$ byte khác 0, nên $u + v \ge B$. Theo phần 1, $u$ byte này đến từ $u$ cột khác nhau của $A_2$, và $v$ byte đi đến $v$ cột khác nhau của $B_3$. Vậy $c(A_2) + c(B_3) \ge u + v \ge B$, và tổng số ít nhất là $B^2$.

3. Trước hết là một nhận xét về hộp S. Với mỗi hiệu đầu ra $\beta \ne 0$, có một hiệu đầu vào $\alpha \ne 0$ với $D_S(\alpha, \beta) > 0$. Hãy lấy một $y$ bất kỳ và đặt $\alpha = S^{-1}(y) \oplus S^{-1}(y \oplus \beta)$. Tương tự, mỗi $\alpha \ne 0$ có một $\beta \ne 0$ khả dĩ.

   Giả sử một cột có trọng số $u$ có ảnh với trọng số $v = r + 1 - u$. Hãy đặt cột này vào $B_2$ và đặt 0 vào các cột khác. Khi đó $A_3$ có $v$ byte khác 0 trong một cột. Đi ngược qua $\pi$, $u$ byte nằm trong $u$ cột khác nhau, và ta chọn các hiệu khả dĩ trước các hộp S. Vậy $A_2$ có $u$ cột, mỗi cột có một byte khác 0. Tạo ảnh của các cột này qua $A$ có trọng số ít nhất là $(r + 1) - 1 = r$, nên đúng bằng $r$. Do đó $\lvert A_1 \rvert = \lvert B_1 \rvert = ur$, một lần nữa với các hiệu khả dĩ trước các hộp S. Đi xuôi, ta chọn các hiệu khả dĩ sau các hộp S của vòng 3. Các byte này, gồm $v$ byte, đi đến $v$ cột khác nhau của $B_3$, và mỗi cột này có ảnh với trọng số $r$. Vậy $\lvert A_4 \rvert = vr$. Tổng là
$$ ur + u + v + vr = (u + v)(r + 1) = (r + 1)^2 . $$
   Mỗi bước có xác suất dương, và vết cũng vậy. ShiftRows có tính chất của $\pi$, và $M$ có số nhánh 5. Vậy với AES, giá trị 25 đạt được.

4. Bắt đầu với một hiệu chỉ nằm trong một cột. Không có $\pi$, hiệu này ở lại trong cột đó qua mọi vòng. Vậy mỗi vòng có nhiều nhất là $r$ hộp S hoạt động, và bốn vòng có nhiều nhất là $4r$. Với $r = 4$, số này là 16 thay cho 25. Khi đó hệ mã còn tệ hơn con số này cho thấy, vì hệ mã là $C$ hệ mã riêng rẽ với các khối gồm một cột. Với AES, một khối như vậy có 32 bit.
:::

::: solution exr:symc-compute
Lời gọi `MeetMiddle(0x00000002, 0x8ab0000b)` trả về hai ứng viên, $(\texttt{002e}, \texttt{afd9})$ và $(\texttt{7a31}, \texttt{c4e8})$. Ta tính `Toy(k2, Toy(k1, 3))` cho cả hai. Chỉ ứng viên thứ hai cho $\texttt{45e7076f}$. Vậy $k_1 = \texttt{7a31}$ và $k_2 = \texttt{c4e8}$. Hai danh sách tốn $2 \cdot 2^{16} = 131072$ lần gọi hệ mã, và phép thử tốn thêm 4 lần. Tìm vét cạn mọi cặp khóa sẽ phải thử tới $2^{32}$ cặp.
:::

::: solution exr:symc-lean
```lean
example {n : ℕ} (m pad : Fin n → Bool) :
    (fun i => xor (xor (m i) (pad i)) (pad i)) = m := by
  funext i
  rw [Bool.xor_assoc, Bool.xor_self, Bool.xor_false]
```
Hai hàm bằng nhau nếu chúng trùng nhau tại mỗi vị trí $i$. Tại đó, khẳng định là $(a \oplus p) \oplus p = a \oplus (p \oplus p) = a \oplus 0 = a$. Dãy đệm có thể là một xâu bất kỳ, nên cùng chứng minh này bao hàm đệm dùng một lần, mã dòng và chế độ bộ đếm.
:::
