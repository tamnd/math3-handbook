---
title: "Ba vòng là đủ"
source: content/C9-cryptography/02-pseudorandomness/08-owfn-luby-rackoff.md
source_hash: "46b3f89b"
translator: agent
reviewed_by: ""
---

Cần bao nhiêu vòng Feistel để che giấu cấu trúc của mạng, nếu mỗi hàm vòng tốt như một hàm ngẫu nhiên? Mạng một vòng thất bại ngay, vì nó để lộ $R$ một cách công khai. Hai vòng che giấu cả hai nửa. Nhưng hãy xét hai khối có cùng nửa phải. Trong @ex:owfn-feistel, khối $(3, 9)$ đi tới $(7, 3)$. Khối $(5, 9)$ đi tới $(1, 5)$. Các nửa trái của kết quả khác nhau một lượng $7 \oplus 1 = 6$, và $3 \oplus 5 = 6$ cũng vậy. Đây không phải là sự tình cờ.

::: proposition prop:owfn-two-rounds (Một vòng và hai vòng đều thất bại)
Cho $n \ge 1$, và so sánh một mạng Feistel trên các khối $2n$ bit với một hoán vị phân phối đều của các khối.

1. Với một vòng, có một kẻ tấn công với một truy vấn và lợi thế $1 - 2^{-n}$.
2. Với hai vòng, có một kẻ tấn công với hai truy vấn và lợi thế
$$ 1 - \frac{2^n}{2^{2n} - 1} . $$ {#eq:owfn-two-rounds}

Cả hai kẻ tấn công đều dùng được với mọi hàm vòng, kể cả các hàm ngẫu nhiên phân phối đều. Vậy không có cách chọn hàm vòng nào làm cho một mạng như vậy trở thành một hoán vị giả ngẫu nhiên.
:::

Chứng minh là @exr:owfn-two-rounds. Với các khối 8 bit, lợi thế thứ hai là $239/255 = 0.937$. Chương trình `TwoRounds` trong `examples/C9/prng` hỏi hai truy vấn này, và trong 20000 mạng ngẫu nhiên nó lần nào cũng đúng.

Với hai vòng, nửa đầu ra thứ nhất là $L \oplus f_1(R)$, và phép xor của hai giá trị như vậy làm lộ $L \oplus L'$. Một vòng thứ ba đặt thêm một lớp mặt nạ lên nửa này. Như vậy có đủ không? Định lý của Luby và Rackoff nói rằng có.

::: theorem thm:owfn-luby-rackoff (Luby và Rackoff)
Cho $F$ là một hàm giả ngẫu nhiên với $F_k : \{0, 1\}^n \to \{0, 1\}^n$, trong đó $n = n(\lambda)$ là một đa thức và $2^{-n(\lambda)}$ không đáng kể. Khi đó mạng Feistel ba vòng với các hàm vòng $F_{k_1}, F_{k_2}, F_{k_3}$, với các khóa độc lập $k_1, k_2, k_3 \leftarrow \{0, 1\}^\lambda$, là một hoán vị giả ngẫu nhiên của $\{0, 1\}^{2n}$, với khóa $(k_1, k_2, k_3)$.

Ở dạng chính xác: cho $\mathcal{D}$ là một kẻ tấn công hỏi nhiều nhất là $q \ge 1$ truy vấn $(L, R)$ và không hỏi truy vấn ngược nào. Khi đó có một kẻ tấn công $\mathcal{B}$ chống lại $F$ trong trò chơi của @def:owfn-prf, với nhiều nhất là $q$ truy vấn, sao cho
$$ \mathrm{Adv}(\mathcal{D}) \le 3\, \mathrm{Adv}(\mathcal{B}) + \frac{q(q-1)}{2^n} + \frac{q(q-1)}{2^{2n+1}} . $$ {#eq:owfn-luby-rackoff}
$\mathcal{B}$ chạy $\mathcal{D}$ một lần và thực hiện $O(q)$ lần tính $F$ và lần tra trong các bảng xâu ngẫu nhiên.
:::

::: proof
Kế hoạch:

1. thay ba hàm có khóa bằng ba hàm ngẫu nhiên;
2. chỉ ra rằng mạng với các hàm ngẫu nhiên trông như một hàm ngẫu nhiên trên các khối, cho tới khi có một va chạm ở một trong hai giá trị bên trong;
3. chặn xác suất của một va chạm;
4. đi từ một hàm ngẫu nhiên trên các khối tới một hoán vị ngẫu nhiên.

Ta có thể giả thiết rằng mọi truy vấn của $\mathcal{D}$ đều khác nhau. Gọi $W_0$ là thế giới của mạng với các khóa, $W_1$ là mạng với ba hàm ngẫu nhiên độc lập $f_1, f_2, f_3$, $W_2$ là một hàm ngẫu nhiên trên các khối, và $W_3$ là một hoán vị ngẫu nhiên của các khối. Gọi $\pi_i$ là xác suất để $\mathcal{D}$ trả về 1 trong $W_i$.

*Bước 1.* Với $0 \le j \le 3$, gọi $T_j$ là mạng có $j$ hàm vòng đầu tiên là ngẫu nhiên và các hàm vòng còn lại là $F_{k_i}$ với các khóa độc lập. Khi đó $T_0 = W_0$ và $T_3 = W_1$. $\mathcal{B}$ rút $J \in \{1, 2, 3\}$ một cách đều và lấy máy tiên tri của chính nó làm hàm vòng số $J$. Nó mô phỏng các hàm ngẫu nhiên trước $J$ bằng các bảng, rút các khóa cho các vòng sau $J$, và trả về bit của $\mathcal{D}$. Với $F$ làm máy tiên tri, $\mathcal{D}$ chơi trong $T_{J-1}$, và với một hàm ngẫu nhiên thì trong $T_J$. Các hiệu cộng lại như trong @thm:secd-hybrid, nên $\lvert \pi_0 - \pi_1 \rvert = 3\, \mathrm{Adv}(\mathcal{B})$. Mỗi truy vấn của $\mathcal{D}$ gây ra một truy vấn của $\mathcal{B}$.

*Bước 2.* Với truy vấn $(L_i, R_i)$ của $\mathcal{D}$, ba vòng tính
$$ X_i = L_i \oplus f_1(R_i), \qquad Y_i = R_i \oplus f_2(X_i), \qquad Z_i = X_i \oplus f_3(Y_i), $$ {#eq:owfn-three-rounds}
và câu trả lời là $(Y_i, Z_i)$, như trong @fig:owfn-feistel. Ta mô tả $W_1$ và $W_2$ bằng cùng các lựa chọn ngẫu nhiên. Lúc bắt đầu, rút $f_1$. Rút các xâu phân phối đều $u_1, v_1, \ldots, u_q, v_q$ trong $\{0, 1\}^n$, độc lập với nhau và với $f_1$.

- Trong $W_2$, câu trả lời cho truy vấn $i$ là $(u_i, v_i)$. Đây là một hàm ngẫu nhiên trên các khối, vì các truy vấn khác nhau. $f_1$ không được dùng trong các câu trả lời.
- Trong $W_1$, tính $X_i = L_i \oplus f_1(R_i)$. Nếu $X_i$ là mới, tức là khác $X_1, \ldots, X_{i-1}$, đặt $f_2(X_i) = R_i \oplus u_i$. Khi đó $Y_i = u_i$. Nếu $X_i$ là cũ, dùng giá trị cũ của $f_2$. Tương tự, nếu $Y_i$ là mới, đặt $f_3(Y_i) = X_i \oplus v_i$, nên $Z_i = v_i$. Nếu nó là cũ, dùng giá trị cũ của $f_3$. Các xâu $u_i$ và $v_i$ phân phối đều và độc lập với mọi thứ đến trước, nên các giá trị của $f_2$ và $f_3$ tại các vị trí mới phân phối đều và độc lập. Đây là mạng với ba hàm ngẫu nhiên.

Gọi $B$ là biến cố trong $W_2$ rằng $X_i = X_j$ hoặc $u_i = u_j$ với một $i < j$ nào đó, trong đó $X_i = L_i \oplus f_1(R_i)$ được tính từ các truy vấn trong $W_2$. Chừng nào chưa có đẳng thức nào như vậy, cả hai thế giới cho cùng các câu trả lời, nên $\mathcal{D}$ hỏi cùng các truy vấn. Vậy đẳng thức đầu tiên xảy ra trong cả hai thế giới cùng một lúc, hoặc không xảy ra trong thế giới nào, và ngoài $B$ các đầu ra của $\mathcal{D}$ trùng nhau. Theo @lem:secd-difference, $\lvert \pi_1 - \pi_2 \rvert \le \Pr[B]$.

*Bước 3.* Trong $W_2$, các câu trả lời độc lập với $f_1$. Vậy các truy vấn, vốn phụ thuộc vào các câu trả lời và vào các lựa chọn ngẫu nhiên của $\mathcal{D}$, cũng độc lập với $f_1$. Đây là lý do để đếm các va chạm trong $W_2$ chứ không phải trong $W_1$. Cố định mọi truy vấn và một cặp $i < j$. Nếu $R_i = R_j$, thì $L_i \ne L_j$ và $X_i \ne X_j$. Nếu $R_i \ne R_j$, thì $X_i = X_j$ có nghĩa là $f_1(R_i) \oplus f_1(R_j) = L_i \oplus L_j$, việc này có xác suất $2^{-n}$. Và $u_i = u_j$ có xác suất $2^{-n}$. Có $q(q-1)/2$ cặp, nên theo cận hợp
$$ \Pr[B] \le \frac{q(q-1)}{2} \cdot 2 \cdot 2^{-n} = \frac{q(q-1)}{2^n} . $$ {#eq:owfn-lr-bad}

*Bước 4.* Các khối tạo thành một tập có $2^{2n}$ phần tử, nên $\lvert \pi_2 - \pi_3 \rvert \le q(q-1)/2^{2n+1}$ theo @lem:owfn-switching. Cộng ba cận lại ta được @eq:owfn-luby-rackoff.

Nếu $\mathcal{D}$ hiệu quả, $q$ không vượt quá một đa thức, và cả ba số hạng đều không đáng kể. Theo @prop:owfn-feistel, mạng là một song ánh với mỗi khóa, và nghịch đảo của nó được tính trong thời gian đa thức.
:::

::: figure fig:owfn-feistel {fig=c9-owfn-feistel width=0.95}
Ba vòng Feistel không có các phép đổi chỗ hai nửa: hai nửa chạy trên hai nhánh, và mỗi hộp cộng giá trị của nó vào nhánh kia. Chứng minh chỉ thất bại nếu hai truy vấn có cùng $X$, đầu vào của $f_2$, hoặc cùng $Y$, đầu vào của $f_3$.
:::

Cận này đếm các bit của một nửa khối. Với các khối 128 bit, $n = 64$, và số hạng ở giữa là khoảng $2^{-24}$ với $q = 2^{20}$ truy vấn. Với $q = 2^{32}$ nó là khoảng 1, và định lý không nói được gì. Định lý cũng cần các hàm vòng giả ngẫu nhiên. Hệ mã DES là một mạng Feistel 16 vòng, nhưng các hàm vòng của nó đều đến từ một khóa 56 bit và không phải là các hàm giả ngẫu nhiên độc lập, nên định lý không nói gì về DES.

Ba vòng không cho dạng mạnh của @def:owfn-prp: với hai truy vấn và một truy vấn ngược, một kẻ tấn công nhận ra mạng (@exr:owfn-three-rounds). Một vòng thứ tư với một khóa độc lập sửa được điều này. Bốn vòng cho một hoán vị giả ngẫu nhiên mạnh, với một cận cùng bậc $q^2/2^n$. Ta phát biểu điều này mà không chứng minh [@lubyrackoff1988].

Bản đồ của @fig:owfn-map bây giờ gần như đầy đủ, và vẫn còn thiếu một mũi tên. Một hàm giả ngẫu nhiên cho một bộ sinh: đặt $G(k) = F_k(x_1) \,\|\, F_k(x_2) \,\|\, \cdots$ với các đầu vào cố định khác nhau $x_1, x_2, \ldots$, cho tới khi đầu ra dài hơn $k$. Một bộ phân biệt chống lại $G$ là một kẻ tấn công chống lại $F$ hỏi các đầu vào này, với cùng lợi thế, vì một hàm ngẫu nhiên trả lời bằng các xâu phân phối đều. Bảng dưới đây thu thập mọi bước và cái giá chính xác của chúng.

| Từ | Tới | Ở đâu | Cái giá |
| --- | --- | --- | --- |
| hoán vị một chiều | thêm một bit | @thm:owfn-goldreich-levin, @thm:owfn-prg-permutation | lợi thế $\varepsilon$ cho phép nghịch đảo với xác suất $\varepsilon/2$, với cỡ $n^2/\varepsilon^2$ lần chạy kẻ tấn công |
| thêm một bit | thêm $\ell$ bit | @prop:owfn-stretch | độ hao hụt $\ell$ |
| bộ sinh | hàm giả ngẫu nhiên | @thm:owfn-ggm | độ hao hụt $qn$ |
| hàm giả ngẫu nhiên | hoán vị giả ngẫu nhiên | @thm:owfn-luby-rackoff | độ hao hụt 3, cộng thêm khoảng $q^2/2^n$, với các khối $2n$ bit |
| hoán vị giả ngẫu nhiên | hàm giả ngẫu nhiên | @lem:owfn-switching | cộng thêm nhiều nhất là $q^2/2^{n+1}$, với các khối $n$ bit |
| hàm giả ngẫu nhiên | bộ sinh | ở trên | độ hao hụt 1 |
| bộ sinh | hàm một chiều | @exr:owfn-generator-one-way | độ hao hụt 1, cộng thêm $2^{-\lambda}$ |
| hàm một chiều | bộ sinh | @prop:owfn-hill | chỉ phát biểu |

Vậy hàm một chiều, bộ sinh an toàn, hàm giả ngẫu nhiên và hoán vị giả ngẫu nhiên là tương đương với nhau khi làm giả thiết: nếu một trong số chúng tồn tại, thì tất cả đều tồn tại. Chúng là nền móng của toàn bộ mật mã khóa bí mật dùng chung trong các Chương 3 và 4. Chữ ký cũng suy ra từ hàm một chiều: Chương 8 bắt đầu với sơ đồ của Lamport, sơ đồ này chỉ cần một hàm một chiều.

Bản đồ là một khẳng định về sự tồn tại chứ không phải về tốc độ. Không hệ mã nào đang được dùng lại đi xuống một cây GGM. Thực tế lấy một hoán vị nhanh như AES, *giả thiết* rằng nó giả ngẫu nhiên, và dựng phần còn lại bằng các mũi tên ngắn. Khóa công khai không có trên bản đồ. Chưa ai biết cách dựng mã hóa khóa công khai từ một hàm một chiều tùy ý, và Phần II bắt đầu từ các bài toán đặc biệt của lý thuyết số.

::: check chk:owfn-luby-rackoff
1. Trong chứng minh, vì sao chắc chắn $X_i \ne X_j$ khi $R_i = R_j$?
2. Với các khối 256 bit và $q = 2^{40}$, số hạng ở giữa của @eq:owfn-luby-rackoff lớn đến đâu?
3. Có người tìm ra một chứng minh rằng không có hàm một chiều nào. Những ô nào của @fig:owfn-map trở nên trống?
:::
