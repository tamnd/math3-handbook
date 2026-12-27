---
title: "Lời giải"
source: content/C9-cryptography/02-pseudorandomness/solutions.md
source_hash: "194e748e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:owfn-opening
1. Với $z_{k+3} = c_0 z_k + c_1 z_{k+1} + c_2 z_{k+2}$, các bit $001011$ cho $c_2 = 0$, $c_1 = 1$ và $c_0 + c_2 = 1$. Vậy $c = (1, 1, 0)$ và $z_{k+3} = z_k + z_{k+1}$. Hai bit tiếp theo là $z_6 = z_3 + z_4 = 1$ và $z_7 = z_4 + z_5 = 0$.
2. Theo @eq:owfn-far, $\Delta(G(s), u) \ge 1 - 2^{\lambda - \lambda - 10} = 1 - 2^{-10}$.
3. Định nghĩa đòi hỏi mọi bộ phân biệt hiệu quả, còn một trăm phép thử cố định chỉ là một trăm bộ phân biệt. Thanh ghi của @ex:owfn-register vượt qua nhiều phép đếm và thất bại trước một phép thử của đại số tuyến tính.
:::

::: answer chk:owfn-one-way
1. Không. Kẻ tấn công trả về một xâu bất kỳ có độ dài $\lambda$, độ dài mà nó đọc được từ $1^\lambda$. Mỗi xâu như vậy là một nghịch ảnh của $0^\lambda$, nên nó luôn thắng.
2. Các căn là $\pm 2$ modulo 7 và $\pm 2$ modulo 11. Định lý phần dư Trung Hoa cho $2$, $75$, $9$ và $68$. Chỉ có $9 = 3^2$ là một bình phương. Các số còn lại không là bình phương modulo 7 hoặc modulo 11, vì $-2 \equiv 5$ không là bình phương modulo 7 và $2$ không là bình phương modulo 11.
3. Không. Hằng số $2^{-20}$ không phải là không đáng kể, vì nó không nhỏ hơn $\lambda^{-21}$ với $\lambda$ lớn.
:::

::: answer chk:owfn-hard-core
1. Với $x$ phân phối đều, bit $x_\lambda$ độc lập với $f(x) = x_1 \cdots x_{\lambda - 1}$. Vậy mỗi kẻ tấn công trả về $x_\lambda$ với xác suất đúng bằng $\frac12$, và lợi thế của nó là 0. Nhưng $f$ không phải là một chiều: xâu $y\,0$ là một nghịch ảnh của $y$. Một bit lõi cứng không làm cho một hàm trở thành một chiều.
2. $\ell = \lceil \log_2(2 \cdot 256/0.0001 + 1) \rceil = \lceil \log_2 5120001 \rceil = 23$, vì $2^{22} = 4194304$ và $2^{23} = 8388608$. Mỗi bit nhận $2^{23} - 1 = 8388607$ phiếu.
3. Chúng không độc lập: xâu thứ ba được xác định bởi hai xâu đầu. Chúng độc lập từng đôi: mỗi cặp gồm hai xâu phân phối đều độc lập, như chứng minh của @thm:owfn-goldreich-levin cho thấy với $J = \{1\}$, $J' = \{1, 2\}$, và các cặp khác cũng theo cách đó.
:::

::: answer chk:owfn-generators
1. Ở bước nói rằng $f(s) \,\|\, u$ phân phối đều trên $\{0, 1\}^{\lambda + 1}$. Một song ánh gửi phân phối đều tới phân phối đều.
2. Đầu ra có $\ell + \lambda = 3\lambda$ bit, nên chuỗi có $\ell = 2\lambda$ bước. Độ hao hụt là $2\lambda$.
3. Có. Phép lật mọi bit là một song ánh hiệu quả, và nó gửi phân phối đều tới phân phối đều. Quy tắc 2 của @prop:secd-indist-equivalence áp dụng được. Ở dạng chính xác, một bộ phân biệt chống lại hàm mới lật đầu vào của nó và chạy một bộ phân biệt chống lại $G$, với cùng lợi thế.
:::

::: answer chk:owfn-next-bit
1. Bộ dự đoán nêu vị trí $\ell(\lambda)$, và nó trả về phép xor của các bit $z_1, \ldots, z_{\ell - 1}$ mà nó thấy.
2. Theo phần 2 của @thm:owfn-next-bit, nó có lợi thế $2^{-10}/2^{20} = 2^{-30}$.
3. $s_0 = 9$, $s_1 = 81 - 77 = 4$, $s_2 = 16$, $s_3 = 256 - 231 = 25$ và $s_4 = 625 - 616 = 9$. Các bit $z_i = s_i \bmod 2$ với $i = 0, 1, 2, 3$ là $1, 0, 0, 1$. Các trạng thái lặp lại với chu kỳ 4, nên môđun đồ chơi này vô dụng.
:::

::: answer chk:owfn-functions
1. $F_k(0^\lambda) \oplus F_k(1^\lambda) = k \oplus k \oplus 1^\lambda = 1^\lambda$ với mỗi khóa. Kẻ tấn công trả về 1 nếu phép xor của hai câu trả lời là $1^\lambda$. Một hàm ngẫu nhiên cho hai câu trả lời phân phối đều độc lập, và phép xor của chúng là $1^\lambda$ với xác suất $2^{-\lambda}$. Lợi thế là $1 - 2^{-\lambda}$.
2. Đường đi của $011$ đi sang trái tới $\mathtt{68}$, sang phải tới $\mathtt{a9}$ và sang phải tới $\mathtt{8e}$, nên $F_k(011) = \mathtt{8e}$. Đường đi của $110$ đi sang phải tới $\mathtt{48}$, sang phải tới $\mathtt{bd}$ và sang trái tới $\mathtt{68}$, nên $F_k(110) = \mathtt{68}$.
3. Mỗi nút trong cần một lần gọi, lần gọi này cho cả hai con của nó. Có $1 + 2 + \cdots + 2^{n-1} = 2^n - 1$ nút trong.
:::

::: answer chk:owfn-permutations
1. Có $4! = 24$ hoán vị và $4^4 = 256$ hàm.
2. $\Phi_0(L, R) = (R, L)$ đổi chỗ hai nửa. Hai vòng như vậy cho ánh xạ đồng nhất.
3. Cận là $q(q-1)/2^{129}$, xấp xỉ $2^{-49}$ khi $q^2 \approx 2^{80}$, tức là khi $q \approx 2^{40}$.
:::

::: answer chk:owfn-luby-rackoff
1. Mọi truy vấn đều khác nhau. Nếu $R_i = R_j$, thì $L_i \ne L_j$, và $X_i \oplus X_j = L_i \oplus L_j \oplus f_1(R_i) \oplus f_1(R_j) = L_i \oplus L_j \ne 0$.
2. Một nửa khối có $n = 128$ bit, và $q(q-1)/2^{128} \approx 2^{80 - 128} = 2^{-48}$.
3. Cả năm ô. Một bộ sinh an toàn cho một hàm một chiều (@exr:owfn-generator-one-way), một hàm giả ngẫu nhiên cho một bộ sinh, và một hoán vị giả ngẫu nhiên cho một hàm giả ngẫu nhiên. Một hoán vị một chiều là một hàm một chiều.
:::

## Bài tập

::: solution exr:owfn-taps
Các bit là $z_0, \ldots, z_7 = 1, 0, 0, 0, 1, 1, 1, 1$. Bốn phương trình của @eq:owfn-recurrence với $k = 0, 1, 2, 3$ là $c_0 = 1$, $c_3 = 1$, $c_2 + c_3 = 1$ và $c_1 + c_2 + c_3 = 1$. Vậy $c = (1, 0, 0, 1)$, và $z_{k+4} = z_k + z_{k+3}$. Đa thức phản hồi là $x^4 + x^3 + 1$.

Các bit tiếp theo là $z_8 = z_4 + z_7 = 0$, $z_9 = z_5 + z_8 = 1$, $z_{10} = z_6 + z_9 = 0$ và $z_{11} = z_7 + z_{10} = 1$, tức là $0101$. Bốn bước nữa cho $z_{12}, \ldots, z_{15} = 1, 0, 0, 1$, và sau đó $z_{15}, \ldots, z_{18} = 1, 0, 0, 0$, lại là trạng thái đầu. Trạng thái $(z_{15}, \ldots, z_{18})$ là trạng thái $(z_0, \ldots, z_3)$, nên chu kỳ chia hết 15. Nó không phải là 1 hay 3, vì $z_3 \ne z_0$, và nó không phải là 5, vì $z_6 \ne z_1$. Vậy chu kỳ là 15.
:::

::: solution exr:owfn-integer-square
Cho $y = x^2$ với $0 \le x < 2^\lambda$. Bộ nghịch đảo tìm các bit của $x$ từ bit cao nhất tới bit thấp nhất. Nó bắt đầu với $a = 0$. Với $i = \lambda - 1, \ldots, 0$, nó đặt $a \gets a + 2^i$ nếu $(a + 2^i)^2 \le y$. Mỗi bước giữ tính chất: $a$ là số lớn nhất có các bit đã tìm được và $a^2 \le y$. Cuối cùng $a$ là căn bậc hai nguyên của $y$, tức là $x$. Việc này cần $\lambda$ phép bình phương các số nhỏ hơn $2^\lambda$.

Bộ nghịch đảo dùng thứ tự của các số nguyên: $x \le z$ đúng khi $x^2 \le z^2$ với $x, z \ge 0$. Phép rút gọn modulo $N$ phá hủy thứ tự này. Độ lớn của $x^2 \bmod N$ không nói gì về độ lớn của $x$, và bốn số trong $\{1, \ldots, N - 1\}$ có cùng bình phương. Căn bậc hai modulo $N$ khó ngang với các thừa số của $N$, như văn bản đã nói.
:::

::: solution exr:owfn-feistel-numbers
$g_1(11) = 34 \equiv 2$, nên vòng thứ nhất cho $(11, 6 \oplus 2) = (11, 4)$. $g_2(4) = 21 \equiv 5$, nên vòng thứ hai cho $(4, 11 \oplus 5) = (4, 14)$.

Theo chiều ngược lại với @eq:owfn-feistel-inverse, $(4, 14)$ đi tới $(14 \oplus g_2(4), 4) = (14 \oplus 5, 4) = (11, 4)$ rồi tới $(4 \oplus g_1(11), 11) = (4 \oplus 2, 11) = (6, 11)$.

Ánh xạ $g_2$ không phải là một song ánh: $g_2(r) = g_2(16 - r)$, chẳng hạn $g_2(1) = g_2(15) = 6$. Mạng vẫn là một song ánh, theo @prop:owfn-feistel.
:::

::: solution exr:owfn-feistel
Với $(A, B) = \Phi_f(L, R) = (R, L \oplus f(R))$, ánh xạ của @eq:owfn-feistel-inverse cho $(B \oplus f(A), A) = (L \oplus f(R) \oplus f(R), R) = (L, R)$. Theo thứ tự kia, với mọi $(A, B)$, khối $(L, R) = (B \oplus f(A), A)$ có $\Phi_f(L, R) = (A, B \oplus f(A) \oplus f(A)) = (A, B)$. Vậy hai ánh xạ là nghịch đảo của nhau, và $\Phi_f$ là một song ánh. Hợp của các song ánh là một song ánh, và $(\Phi_{f_r} \circ \cdots \circ \Phi_{f_1})^{-1} = \Phi_{f_1}^{-1} \circ \cdots \circ \Phi_{f_r}^{-1}$.

Mặt khác $\tau\, \Phi_f\, \tau (A, B) = \tau\, \Phi_f(B, A) = \tau(A, B \oplus f(A)) = (B \oplus f(A), A) = \Phi_f^{-1}(A, B)$. Vì $\tau \tau$ là ánh xạ đồng nhất,
$$ \Phi_{f_1}^{-1} \circ \cdots \circ \Phi_{f_r}^{-1} = \tau \Phi_{f_1} \tau \circ \tau \Phi_{f_2} \tau \circ \cdots \circ \tau \Phi_{f_r} \tau = \tau\, \Phi_{f_1} \circ \cdots \circ \Phi_{f_r}\, \tau . $$
:::

::: solution exr:owfn-two-rounds
*Phần 1.* Kẻ tấn công hỏi một khối bất kỳ $(L, R)$ và trả về 1 nếu nửa trái của câu trả lời là $R$. Một vòng trả lời $(R, L \oplus f(R))$, nên nó luôn trả về 1. Một hoán vị phân phối đều trả lời bằng một khối phân phối đều, và $2^n$ trong $2^{2n}$ khối có nửa trái là $R$. Vậy nó trả về 1 với xác suất $2^{-n}$, và lợi thế là $1 - 2^{-n}$.

*Phần 2.* Sau hai vòng, khối $(L, R)$ đi tới $(A, B)$ với $A = L \oplus f_1(R)$. Với $(L', R)$, nửa trái là $A' = L' \oplus f_1(R)$, nên $A \oplus A' = L \oplus L'$ với mọi hàm vòng. Kẻ tấn công trả về 1 nếu đẳng thức này đúng, nên với mạng nó luôn trả về 1.

Với một hoán vị phân phối đều $P$, cố định câu trả lời thứ nhất $P(L, R) = (A, B)$. Câu trả lời thứ hai phân phối đều trên $2^{2n} - 1$ khối còn lại. Phép thử được thỏa mãn đúng khi nửa trái của nó là $A \oplus L \oplus L'$. Nửa này khác $A$, nên cả $2^n$ khối có nửa trái đó đều nằm trong các khối còn lại. Phép thử được thỏa mãn với xác suất đúng bằng $2^n/(2^{2n} - 1)$, và ta được @eq:owfn-two-rounds. Với $n = 4$, số này là $16/255$.
:::

::: solution exr:owfn-switching
Một truy vấn lặp lại nhận câu trả lời cũ trong cả hai thế giới. Cho $\mathcal{D}'$ chạy $\mathcal{D}$ và trả lời một truy vấn lặp lại từ bảng của chính nó. Khi đó $\mathcal{D}'$ chỉ hỏi các truy vấn khác nhau, nhiều nhất là $q$ truy vấn, và nó trả về 1 với cùng các xác suất như $\mathcal{D}$ trong cả hai thế giới. Vậy ta có thể giả thiết rằng mọi truy vấn đều khác nhau.

Cả hai trò chơi chạy trên cùng các lựa chọn ngẫu nhiên: các lựa chọn của $\mathcal{D}$, các xâu phân phối đều $y_1, \ldots, y_q \in S$, và các lần rút đều mới khi trò chơi $\mathsf{P}$ cần đến. Truy vấn $i$ được trả lời như sau.

- Trong trò chơi $\mathsf{R}$, câu trả lời là $y_i$.
- Trong trò chơi $\mathsf{P}$, câu trả lời là $y_i$ nếu $y_i$ khác mọi câu trả lời trước đó. Nếu không, câu trả lời là một phần tử phân phối đều mới trong các giá trị chưa là câu trả lời.

Trong trò chơi $\mathsf{R}$, các câu trả lời cho các truy vấn khác nhau là độc lập và phân phối đều, nên đó là thế giới của $R$. Trong trò chơi $\mathsf{P}$, khi đã biết mọi thứ đến trước, câu trả lời $i$ phân phối đều trên $N - i + 1$ giá trị chưa dùng. Nếu $y_i$ chưa được dùng, nó phân phối đều trên các giá trị này, và nếu không thì lần rút mới phân phối đều trên chúng. Đây là các câu trả lời của một hoán vị phân phối đều tại các điểm khác nhau, nên trò chơi $\mathsf{P}$ là thế giới của $P$.

Gọi $F$ là biến cố rằng một $y_i$ nào đó bằng một $y_j$ với $j < i$. Cho tới khi $F$ xảy ra, cả hai trò chơi trả lời bằng các xâu $y_i$, nên $\mathcal{D}$ hỏi cùng các truy vấn trong cả hai. Ngoài $F$, hai trò chơi là cùng một lần chạy, và $\mathcal{D}$ trả về cùng một bit trong cả hai. Theo @lem:secd-difference, hiệu của hai xác suất không quá $\Pr[F]$. Xâu $y_i$ phân phối đều và độc lập với $y_1, \ldots, y_{i-1}$, nên $\Pr[y_i \in \{y_1, \ldots, y_{i-1}\}] \le (i-1)/N$. Cận hợp cho
$$ \Pr[F] \le \sum_{i=1}^{q} \frac{i - 1}{N} = \frac{q(q-1)}{2N} . $$
:::

::: solution exr:owfn-copy-bit
Bộ phân biệt nhận một xâu $w\,c$ với $w$ gồm $\ell(\lambda)$ bit và thêm một bit $c$. Nó trả về 1 nếu $c = w_1$. Trên $G'(s)$, nó luôn trả về 1. Trên một xâu phân phối đều gồm $\ell + 1$ bit, bit $c$ độc lập với $w$, nên nó trả về 1 với xác suất $\frac12$. Lợi thế là $\frac12$.

Với $G'(s) = G(s) \,\|\, \beta(G(s))$, bộ phân biệt trả về 1 nếu $c = \beta(w)$. Nó chạy trong thời gian đa thức, vì $\beta$ cũng vậy. Cùng phép đếm đó cho lợi thế $\frac12$, không phải là không đáng kể. Vậy $G'$ không an toàn, mặc dù $\ell$ bit đầu tiên của nó là giả ngẫu nhiên. Một bit là hàm của các bit nhìn thấy được thì không bao giờ ngẫu nhiên.
:::

::: solution exr:owfn-generator-one-way
$G$ được tính trong thời gian đa thức. Cho $\mathcal{A}$ là một bộ nghịch đảo cho $G$. Bộ phân biệt $\mathcal{D}$ nhận $1^\lambda$ và $w$ gồm $2\lambda$ bit. Nó tính $x' = \mathcal{A}(1^\lambda, w)$ và trả về 1 nếu $G(x') = w$.

Trên $w = G(s)$ với một $s$ phân phối đều, đây là trò chơi nghịch đảo, nên $\mathcal{D}$ trả về 1 với xác suất $\Pr[\mathcal{A} \text{ thắng}]$. Trên một $w$ phân phối đều, nó chỉ trả về 1 nếu $w$ là một giá trị của $G$ trên một xâu $\lambda$ bit. Các xâu có độ dài khác có giá trị với độ dài khác. Có nhiều nhất là $2^\lambda$ giá trị như vậy trong $2^{2\lambda}$ xâu, nên việc này có xác suất không quá $2^{-\lambda}$. Do đó
$$ \mathrm{Adv}(\mathcal{D}) \ge \Pr[\mathcal{A} \text{ thắng}] - 2^{-\lambda} . $$
$\mathcal{D}$ chạy $\mathcal{A}$ một lần và $G$ một lần. Nếu $\mathcal{A}$ hiệu quả thì $\mathcal{D}$ cũng vậy, và lợi thế của nó không đáng kể. Vậy $\Pr[\mathcal{A} \text{ thắng}]$ cũng không đáng kể.
:::

::: solution exr:owfn-prefix
*Phần 1.* Cho $n \ge 2$. Kẻ tấn công hỏi $0$ và $00$ và nhận $a$ và $b$. Nó trả về 1 nếu $b = G_0(a)$. Với $F_k$, đẳng thức này luôn đúng, vì $F_k(00) = G_0(G_0(k)) = G_0(F_k(0))$. Với một hàm ngẫu nhiên, $b$ phân phối đều và độc lập với $a$, nên đẳng thức đúng với xác suất $2^{-\lambda}$. Lợi thế là $1 - 2^{-\lambda}$.

*Phần 2.* Thế giới $K_j$ cho các nút ở độ sâu $j$ các nhãn phân phối đều và chỉ tính các nhãn bên dưới chúng. Một truy vấn $x$ với $\lvert x \rvert < j$ hỏi một nhãn ở trên độ sâu $j$, và $K_j$ không có câu trả lời cho nó. Cho $K_j$ trả lời một truy vấn như vậy bằng một xâu phân phối đều mới. Khi đó $K_n$ là thế giới của một hàm ngẫu nhiên, nhưng $K_{j,0}$ không còn cho các câu trả lời của $K_{j-1}$ nữa. Trong $K_{j-1}$, câu trả lời cho một truy vấn có độ dài $j - 1$ là một nhãn $s$, và các con của nó có các nhãn $G_0(s)$ và $G_1(s)$. Trong $K_{j,0}$, câu trả lời là một xâu mới không có liên hệ gì với chúng. Kẻ tấn công của phần 1 thấy đúng sự khác biệt này. Chứng minh cần mỗi truy vấn là một lá ở độ sâu $n$.

*Phần 3.* Xâu $e(x)$ có đúng $n$ bit và kết thúc bằng một bit 1 theo sau là các số 0. Bỏ các số 0 ở cuối rồi bỏ bit 1 cuối cùng, ta lại được $x$. Vậy $e$ là đơn ánh. Cho $\mathcal{D}$ tấn công $x \mapsto F_k(e(x))$ trên các xâu có ít hơn $n$ bit. Kẻ tấn công $\mathcal{D}'$ chống lại $F$ trên các xâu $n$ bit chạy $\mathcal{D}$ và trả lời mỗi truy vấn $x$ bằng máy tiên tri của chính nó tại $e(x)$. Với $F_k$ làm máy tiên tri, $\mathcal{D}$ thấy $F_k(e(x))$. Với một hàm ngẫu nhiên $R$, nó thấy $R(e(x))$. Các $x$ khác nhau cho các điểm $e(x)$ khác nhau, nên đây là các xâu phân phối đều độc lập: các câu trả lời của một hàm ngẫu nhiên trên các xâu ngắn. Vậy $\mathrm{Adv}(\mathcal{D}') = \mathrm{Adv}(\mathcal{D})$, với cùng số truy vấn, và @thm:owfn-ggm áp dụng được.
:::

::: solution exr:owfn-affine
*Phần 1.* Viết các khối như các vectơ $z = (L, R)$ trong $\mathbb{F}_2^{2n}$. Khi đó $\Phi_{f_i}(z) = A_i z \oplus d_i$ với ánh xạ tuyến tính $A_i(L, R) = (R, L \oplus M_i R)$ và $d_i = (0, c_i)$. Hợp của các ánh xạ affine là affine, nên mạng là $P(z) = B z \oplus d$ với một $B$ tuyến tính và $d = P(0)$. Khi đó
$$ P(x \oplus y) = Bx \oplus By \oplus d = (Bx \oplus d) \oplus (By \oplus d) \oplus d = P(x) \oplus P(y) \oplus P(0) . $$

*Phần 2.* Lấy hai khối khác không và khác nhau $u$ và $v$. Kẻ tấn công hỏi $0$, $u$, $v$ và $u \oplus v$, bốn khối khác nhau, và trả về 1 nếu $P(u \oplus v) = P(u) \oplus P(v) \oplus P(0)$. Với mỗi mạng, nó trả về 1, theo phần 1. Với một hoán vị phân phối đều, các giá trị $P(0)$, $P(u)$ và $P(v)$ khác nhau. Đích $t = P(u) \oplus P(v) \oplus P(0)$ không phải là giá trị nào trong số đó: $t = P(0)$ sẽ cho $P(u) = P(v)$, $t = P(u)$ sẽ cho $P(v) = P(0)$, và $t = P(v)$ cũng tương tự. Khi đã biết ba câu trả lời đầu, $P(u \oplus v)$ phân phối đều trên $2^{2n} - 3$ khối còn lại, nên nó bằng $t$ với xác suất đúng bằng $1/(2^{2n} - 3)$. Lợi thế là $1 - 1/(2^{2n} - 3)$.

*Phần 3.* @thm:owfn-luby-rackoff giả thiết rằng các hàm vòng là giả ngẫu nhiên. Các hàm affine thì không: các truy vấn $0$, $u$, $v$ và $u \oplus v$ tới $f$ làm lộ $f(u \oplus v) = f(u) \oplus f(v) \oplus f(0)$, đẳng thức mà một hàm ngẫu nhiên thỏa mãn với xác suất $2^{-n}$. Nhiều vòng không sửa được một hàm vòng yếu.
:::

::: solution exr:owfn-stretch
Với $0 \le i \le \ell$, gọi $H_i$ là xâu $u_1 \cdots u_i\, z_{i+1} \cdots z_\ell \,\|\, s_\ell$, trong đó $u_1, \ldots, u_i$ là các bit cân đối, $s_i$ là một trạng thái phân phối đều, và $z_{j}$ và $s_j$ với $j > i$ được suy ra từ $s_i$ bằng chuỗi. Tất cả chúng đều độc lập. Khi đó $H_0 = G^\ell(s)$, và $H_\ell$ là một xâu phân phối đều gồm $\ell + \lambda$ bit.

Bộ phân biệt $\mathcal{B}$ nhận một xâu $w = s' \,\|\, c$ gồm $\lambda + 1$ bit. Nó rút $I$ một cách đều từ $\{1, \ldots, \ell\}$ và các bit cân đối $u_1, \ldots, u_{I-1}$. Nó đặt $z_I = c$ và $s_I = s'$, và nó tính $z_{I+1}, \ldots, z_\ell$ và $s_\ell$ từ $s_I$ bằng $\ell - I \le \ell - 1$ lần chạy $G$. Nó trả về bit của $\mathcal{D}$ trên
$$ u_1 \cdots u_{I-1}\, z_I\, z_{I+1} \cdots z_\ell \,\|\, s_\ell . $$

Cố định $I = i$. Nếu $w = G(s)$ với một $s$ phân phối đều, thì $s$ đóng vai một trạng thái phân phối đều $s_{i-1}$, và xâu có phân phối $H_{i-1}$. Nếu $w$ phân phối đều, thì $z_i$ là một bit cân đối và $s_i$ là một trạng thái phân phối đều, độc lập với nhau, và xâu có phân phối $H_i$. Đặt $\pi_i = \Pr[\mathcal{D}(H_i) = 1]$. Khi đó
$$ \Pr[\mathcal{B}(G(s)) = 1] - \Pr[\mathcal{B}(u) = 1] = \frac1\ell \sum_{i=1}^{\ell} (\pi_{i-1} - \pi_i) = \frac{\pi_0 - \pi_\ell}{\ell} . $$
Giá trị tuyệt đối đúng bằng $\mathrm{Adv}(\mathcal{D})/\ell$. Nếu $\mathcal{D}$ hiệu quả thì $\mathcal{B}$ cũng vậy, và $\mathrm{Adv}(\mathcal{D}) = \ell\, \mathrm{Adv}(\mathcal{B})$ là không đáng kể.
:::

::: solution exr:owfn-first-bit
*Phần 1.* Lấy các đầu vào gồm $2m$ bit với hai nửa $x_1, x_2$, mỗi nửa $m$ bit. Các đầu vào có độ dài lẻ có phần đầu ngắn hơn một bit, và lập luận vẫn như vậy. Cho $\mathcal{A}$ nghịch đảo $f$ với xác suất $\delta$. Một bộ nghịch đảo cho $h$ nhận $y = h(x_2)$, rút $x_1$, và chạy $\mathcal{A}$ trên $(x_1, y)$. Đầu vào này có phân phối của $f(x_1, x_2)$. Nếu $\mathcal{A}$ trả về $(x_1', x_2')$ với $f(x_1', x_2') = (x_1, y)$, thì $h(x_2') = y$. Vậy bộ nghịch đảo cho $h$ thắng với xác suất $\delta$, và $\delta$ không đáng kể với mỗi $\mathcal{A}$ hiệu quả. Bit đầu tiên của đầu vào là bit đầu tiên của giá trị, nên một kẻ tấn công trả về nó và luôn thắng, với lợi thế $\frac12$.

*Phần 2.* Cho $\mathcal{A}$ nghịch đảo $f$ với xác suất $\delta$. Một bộ nghịch đảo $\mathcal{B}$ cho $g$ nhận $y = g(x)$, rút $a$ một cách đều từ $\{1, \ldots, n\}$ và một bit cân đối $c$, và chạy $\mathcal{A}$ trên $(y, a, c)$. Nếu $\mathcal{A}$ trả về $(x', a')$ với $f(x', a') = (y, a, c)$, thì $\mathcal{B}$ trả về $x'$, và $g(x') = y$. Bit $c$ bằng $x_a$ với xác suất $\frac12$, độc lập với $x$ và $a$. Khi $c = x_a$, đầu vào của $\mathcal{A}$ có phân phối của $f(x, a)$. Vậy $\Pr[\mathcal{B} \text{ thắng}] \ge \frac12 \delta$, và $f$ là một chiều.

Cố định $i$. Kẻ tấn công thấy $(y, a, c)$. Nếu $a = i$, nó trả về $c = x_i$, và trong trường hợp ngược lại nó trả về một bit cân đối. Nó đúng với xác suất $\frac1n \cdot 1 + (1 - \frac1n) \cdot \frac12 = \frac12 + \frac{1}{2n}$. Vậy không bit cố định $x_i$ nào là lõi cứng của $f$, khi $n$ là một đa thức theo $\lambda$.
:::

::: solution exr:owfn-inner-loop
*Phần 1.* Các xâu $r$ và $r \oplus e_i$ đều phân phối đều. Mỗi câu trả lời sai với xác suất không quá $0.1$, nên theo cận hợp, cả hai đều đúng với xác suất ít nhất là $0.8$. Khi đó phép xor là $\langle x, r \rangle \oplus \langle x, r \oplus e_i \rangle = x_i$ theo @eq:owfn-linear.

*Phần 2.* Một phiếu rút một $r$ mới và hỏi hai câu hỏi. Các phiếu khác nhau là độc lập, và mỗi phiếu đúng với xác suất ít nhất là $\frac12 + 0.3$. Theo @thm:secd-amplify, đa số của $k$ phiếu sai với xác suất không quá $e^{-2 \cdot 0.09\, k} = e^{-0.18k}$. Theo cận hợp, cả $n$ bit đều đúng với xác suất ít nhất là $1 - n e^{-0.18k}$. Số này ít nhất là $0.9$ khi $k \ge \ln(10n)/0.18$. Với $n = 128$, $\ln 1280/0.18 = 39.75$, nên $k = 40$, với $128\, e^{-7.2} = 0.096$. Vòng lặp hỏi $2kn = 10240$ câu hỏi.

*Phần 3.* Cả hai câu trả lời đều đúng với xác suất ít nhất là $1 - 2(\frac12 - \varepsilon) = 2\varepsilon$, và $2\varepsilon \le \frac12$. Cận này không làm cho lá phiếu đúng thường xuyên hơn sai, và có những máy tiên tri đạt đúng cận đó. Chẳng hạn, cho máy tiên tri trả lời $\langle x, r \rangle$ khi $r_i = 0$, và cả với một tập các xâu có $r_i = 1$ chiếm tỉ lệ $\varepsilon$ của mọi xâu. Với các xâu còn lại, nó trả lời sai. Nó đúng với $\frac12 + \varepsilon$ các xâu. Một lá phiếu dùng cặp $r$ và $r \oplus e_i$, một xâu có $r_i = 0$ và một xâu có $r_i = 1$. Phép xor đúng đúng khi xâu thứ hai nằm trong tập đó, tức là với xác suất $2\varepsilon$. Với $\varepsilon < \frac14$, đa số nghiêng về bit sai, và với $\varepsilon = \frac14$ nó không nói lên điều gì.
:::

::: solution exr:owfn-three-rounds
*Phần 1.* Theo @eq:owfn-three-rounds, $X_1 = L_1 \oplus f_1(R)$ và $X_2 = L_2 \oplus f_1(R)$, nên $X_1 \oplus X_2 = L_1 \oplus L_2$. Nghịch đảo của ba vòng đưa $(Y', Z')$ tới $X' = Z' \oplus f_3(Y')$, $R' = Y' \oplus f_2(X')$ và $L' = X' \oplus f_1(R')$, và trả về $(L', R')$. Với $(Y', Z') = (Y_2, Z_2 \oplus L_1 \oplus L_2)$ ta được
$$ X' = Z_2 \oplus f_3(Y_2) \oplus L_1 \oplus L_2 = X_2 \oplus L_1 \oplus L_2 = X_1 , $$
và sau đó $R' = Y_2 \oplus f_2(X_1) = Y_2 \oplus Y_1 \oplus R$, vì $Y_1 = R \oplus f_2(X_1)$.

*Phần 2.* Kẻ tấn công trả về 1 nếu nửa phải của câu trả lời thứ ba là $R \oplus Y_1 \oplus Y_2$. Cho $P$ là một hoán vị phân phối đều, và đặt $c = (Y_2, Z_2 \oplus L_1 \oplus L_2)$. Vì $L_1 \ne L_2$, $c$ không phải là câu trả lời thứ hai. Nó là câu trả lời thứ nhất với xác suất không quá $1/(2^{2n} - 1)$, vì câu trả lời thứ nhất phân phối đều trên các khối khác câu trả lời thứ hai. Trong trường hợp ngược lại, $P^{-1}(c)$ phân phối đều trên $2^{2n} - 2$ khối khác hai truy vấn, và nhiều nhất là $2^n$ khối trong số đó có nửa phải là $R \oplus Y_1 \oplus Y_2$. Vậy phép thử được thỏa mãn với xác suất không quá
$$ \frac{1}{2^{2n} - 1} + \frac{2^n}{2^{2n} - 2} \le 2^{-n} + \frac{2^n}{2^{2n-1}} = 3 \cdot 2^{-n} , $$
vì $2^{2n} - 1 \ge 2^n$ và $2^{2n} - 2 \ge 2^{2n-1}$ với $n \ge 1$. Mạng luôn vượt qua phép thử. Lợi thế ít nhất là $1 - 3 \cdot 2^{-n}$, không phải là không đáng kể. Vậy ba vòng với các hàm vòng bất kỳ không phải là một hoán vị giả ngẫu nhiên mạnh.

*Phần 3.* Với bốn vòng, một truy vấn ngược $(Z', W')$ trước hết tính $Y' = W' \oplus f_4(Z')$. Phép tấn công cần $Y' = Y_2$ cùng với một thay đổi đã biết của đầu vào thứ ba. Nếu $Z' = Z_2$, thì mỗi thay đổi của $W'$ làm thay đổi $Y'$, và $f_3(Y')$ là một giá trị ngẫu nhiên mới, nên $X'$ không biết được. Nếu $Z' \ne Z_2$, thì $f_4(Z')$ là một giá trị ngẫu nhiên mới, và $Y'$ không biết được. Trong cả hai trường hợp, không có hiệu đã biết nào tới được $X'$.
:::

::: solution exr:owfn-discrete-log
*Phần 1.* Theo @thm:qres-euler-criterion, $y$ là một bình phương modulo $p$ đúng khi $y^{(p-1)/2} \equiv 1$. Ở đây $g^{(p-1)/2} \equiv -1$, vì $g$ có cấp $p - 1$ và bình phương của số này là 1. Vậy $y^{(p-1)/2} = (g^{(p-1)/2})^x \equiv (-1)^x$. Bit cuối của $x$ là 0 đúng khi $y^{(p-1)/2} \equiv 1$, và một phép lũy thừa tính được nó.

*Phần 2.* $(g^t)^2 = g^{2t} = y$, và $g^{t + (p-1)/2} = -g^t$ có cùng bình phương. Hai số này khác nhau, vì $g^{(p-1)/2} \ne 1$, và modulo một số nguyên tố, $y$ có nhiều nhất là hai căn bậc hai. Các số mũ là $t < (p-1)/2$ và $t + (p-1)/2 \le p - 2$, cả hai đều nằm trong miền giá trị của $x$. Vậy $h$ bằng 0 trên căn thứ nhất và bằng 1 trên căn thứ hai.

*Phần 3.* Cho $y = g^x$. Lặp lại các bước sau cho tới khi $y = 1$.

1. Tìm bit cuối $b$ của số mũ theo phần 1, và ghi lại nó. Nếu $b = 1$, thay $y$ bằng $y g^{-1}$. Bây giờ số mũ là $x - b = 2t$ với $t = \lfloor x/2 \rfloor < (p-1)/2$.
2. Tính một căn bậc hai $r$ của $y$ bằng @alg:qres-sqrt, với $g$ làm phi thặng dư. Căn kia là $p - r$.
3. Hỏi máy tiên tri giá trị của $h$ tại $r$. Nếu câu trả lời là 0, số mũ của $r$ là $t$; nếu không thì số mũ của $p - r$ là $t$. Thay $y$ bằng căn có số mũ $t$.

Mỗi vòng bỏ đi bit cuối của số mũ, và các bit được ghi lại là các bit của $x$ từ bit thấp nhất tới bit cao nhất. Sau nhiều nhất là $\lceil \log_2(p - 1) \rceil$ vòng, số mũ là 0. Vậy thuật toán hỏi khoảng $\log_2 p$ câu hỏi, và mỗi vòng tốn vài phép lũy thừa modulo $p$.

*Phần 4.* Một máy tiên tri đúng với $\frac12 + \varepsilon$ các phần tử khả nghịch có thể sai trên mọi căn mà phần 3 hỏi tới. Câu hỏi $y g^c$ với một $c$ phân phối đều có số mũ $x + c$ modulo $p - 1$, số mũ này phân phối đều và độc lập với $x$. Vậy mỗi câu hỏi như vậy nhận một câu trả lời đúng với xác suất ít nhất là $\frac12 + \varepsilon$, bất kể $x$ là gì, và các giá trị mới của $c$ cho các câu hỏi độc lập. Khi đó một lần bỏ phiếu theo đa số như trong @thm:secd-amplify có sai số nhỏ. Khó khăn là máy tiên tri cho biết $h(x + c \bmod (p - 1))$ chứ không phải $h(x)$: hai giá trị này khác nhau khi $x + c$ vượt qua $(p - 1)/2$ hoặc $p - 1$. Blum và Micali kiểm soát những lần vượt qua này, và họ thu được một thuật toán cho lôgarit rời rạc trong thời gian đa thức theo $\log p$ và $1/\varepsilon$ [@blummicali1984].
:::

::: solution exr:owfn-weak-strong
Với $x \in \{0, 1\}^\lambda$ và một vị trí $i$, gọi $s_i(x)$ là xác suất để $\mathcal{A}$ nghịch đảo bộ có $f(x)$ ở vị trí $i$ và $f(x_j)$ với các $x_j$ phân phối đều ở các vị trí $j \ne i$. Đặt $\alpha = 1/(2t\,q(\lambda))$. Một xâu $x$ là tốt nếu $s_i(x) \ge \alpha$ với một $i$ nào đó, và là xấu trong trường hợp ngược lại.

*Phần 1.* Bộ nghịch đảo $\mathcal{I}$ nhận $y = f(x)$. Với mỗi vị trí $i$, nó thử $T = \lceil 2t\,q(\lambda)\,\lambda \rceil$ lần. Trong một lần thử, nó rút các xâu mới $x_j$ với $j \ne i$, chạy $\mathcal{A}$ trên bộ có $y$ ở vị trí $i$, và dừng với phần $x_i'$ của câu trả lời nếu $f(x_i') = y$. Nó chạy $\mathcal{A}$ nhiều nhất là $tT$ lần, một số lượng đa thức. Nếu $x$ tốt với vị trí $i$, thì mỗi lần thử tại $i$ thắng với xác suất ít nhất là $\alpha$, một cách độc lập. Mọi lần thử đều thất bại với xác suất không quá $(1 - \alpha)^T \le e^{-\alpha T} \le e^{-\lambda}$.

*Phần 2.* Khi $x_i = x$, các phần còn lại của đầu vào của $\mathcal{A}$ phân phối đều, nên $\Pr[\mathcal{A} \text{ thắng} \mid x_i = x] = s_i(x)$. Gọi $B$ là tập các xâu xấu. Khi đó
$$ \Pr[\mathcal{A} \text{ thắng}] \le \sum_{i=1}^{t} \Pr[\mathcal{A} \text{ thắng và } x_i \in B] + \Pr[\text{mọi } x_i \notin B] \le t \alpha + (1 - \Pr[B])^t , $$
vì $\Pr[\mathcal{A} \text{ thắng và } x_i \in B] = 2^{-\lambda} \sum_{x \in B} s_i(x) \le \alpha$. Ở đây $t \alpha = 1/(2q(\lambda))$. Giả sử $\Pr[B] > 1/(2p(\lambda))$ với một trong các $\lambda$ có $\delta \ge 1/q(\lambda)$. Khi đó
$$ \frac{1}{q(\lambda)} \le \delta \le \frac{1}{2q(\lambda)} + \Bigl(1 - \frac{1}{2p(\lambda)}\Bigr)^{\lambda p(\lambda)} \le \frac{1}{2q(\lambda)} + e^{-\lambda/2} , $$
nên $1/(2q(\lambda)) \le e^{-\lambda/2}$. Điều này sai với mọi $\lambda$ lớn, vì $q$ là một đa thức. Vậy với các $\lambda$ lớn trong số này, $\Pr[B] \le 1/(2p(\lambda))$.

*Phần 3.* Với các $\lambda$ này, bộ nghịch đảo của phần 1 thành công với xác suất ít nhất là
$$ \Bigl(1 - \frac{1}{2p(\lambda)}\Bigr)(1 - e^{-\lambda}) \ge 1 - \frac{1}{2p(\lambda)} - e^{-\lambda} > 1 - \frac{1}{p(\lambda)} , $$
ngay khi $e^{-\lambda} < 1/(2p(\lambda))$. Việc này xảy ra với vô số $\lambda$, và $\mathcal{I}$ hiệu quả. Điều đó mâu thuẫn với giả thiết về $f$. Vậy mỗi $\mathcal{A}$ hiệu quả nghịch đảo $g$ với xác suất không đáng kể, và $g$, vốn được tính trong thời gian đa thức, là một chiều.
:::

::: solution exr:owfn-compute
Một chương trình ngắn với `StatePeriod` và `BitPeriod` cho kết quả sau.

| Hạt giống | Chu kỳ của các trạng thái | Chu kỳ của các bit | Số bit 1 trong một chu kỳ |
| --- | --- | --- | --- |
| 2024 | 25908 | 25908 | 12948 |

Với các hạt giống từ 2 tới 1000, có 991 hạt giống cho chu kỳ 25908 và 8 hạt giống cho chu kỳ 508. Tám hạt giống đó là 264, 371, 412, 513, 518, 619, 660 và 767. Phép thử `TestBBSSeeds` trong `examples/C9/prng` kiểm tra các con số này.

Theo @prop:owfn-squares, trạng thái $s_0$ nằm trong $Q_N$. Các bình phương modulo $1019$ tạo thành một nhóm cyclic cấp $509$, và các bình phương modulo $1031$ tạo thành một nhóm cyclic cấp $515 = 5 \cdot 103$. Vậy cấp $d$ của $s_0$ chia hết $509 \cdot 515 = 262135 = 5 \cdot 103 \cdot 509$. Như trong @ex:owfn-bbs, chu kỳ là cấp của 2 modulo $d$. Với $d$ là tích của các số nguyên tố khác nhau, cấp này là bội chung nhỏ nhất của các cấp của 2 modulo các số nguyên tố đó. Chúng là 4, 51 và 508 với 5, 103 và 509. Vậy mỗi chu kỳ chia hết $\mathrm{lcm}(4, 51, 508) = 25908$, và chu kỳ bằng 25908 đúng khi $103 \cdot 509$ chia hết $d$.

Với 8 hạt giống kia, cấp của $s_0$ là $5 \cdot 509 = 2545$: thiếu thừa số 103, và chu kỳ là $\mathrm{lcm}(4, 508) = 508$. Thừa số 103 chỉ phụ thuộc vào $s_0$ modulo $1031$. Vậy các hạt giống $x$ và $1031 - x$, vốn có cùng bình phương modulo 1031, hoặc cùng có thừa số đó hoặc cùng thiếu nó. Tám hạt giống tạo thành các cặp $264 + 767$, $371 + 660$, $412 + 619$ và $513 + 518$, mỗi cặp có tổng 1031. Một bình phương phân phối đều thiếu thừa số 103 với xác suất $1/103$, và số hạt giống như vậy được chờ đợi vào khoảng $999/103 \approx 9.7$.
:::

::: solution exr:owfn-lean
```lean
example {n : ℕ} (f : (Fin n → Bool) → (Fin n → Bool)) :
    Function.Involutive (fun p : (Fin n → Bool) × (Fin n → Bool) =>
      ((fun i => xor (p.1 i) (f p.2 i)), p.2)) := by
  intro p
  ext i <;> simp

example {n : ℕ} (f : (Fin n → Bool) → (Fin n → Bool)) :
    Function.Bijective (fun p : (Fin n → Bool) × (Fin n → Bool) =>
      (p.2, (fun i => xor (p.1 i) (f p.2 i)))) := by
  have h : Function.Involutive (fun p : (Fin n → Bool) × (Fin n → Bool) =>
      ((fun i => xor (p.1 i) (f p.2 i)), p.2)) := by
    intro p
    ext i <;> simp
  exact Prod.swap_bijective.comp h.bijective
```
Với phép đối hợp, `ext i` tách đẳng thức của các cặp thành hai nửa và mỗi nửa thành các bit của nó. Nửa trái cần $(a \oplus b) \oplus b = a$, và `simp` chứng minh điều này bằng các bổ đề của nó về `xor`. Nửa phải là $R = R$. Một phép đối hợp là nghịch đảo của chính nó, nên nó là một song ánh. Vòng là phép đổi chỗ `Prod.swap` sau ánh xạ này, và hợp của các song ánh là một song ánh. Chứng minh không dùng tính chất nào của `f`.
:::
