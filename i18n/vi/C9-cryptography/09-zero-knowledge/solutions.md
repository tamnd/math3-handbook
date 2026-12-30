---
title: "Lời giải"
source: content/C9-cryptography/09-zero-knowledge/solutions.md
source_hash: "1427781c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:zkpf-opening
1. Bản sao $H$ đẳng cấu với cả hai đồ thị, nên theo bước 2, bên chứng minh trung thực trả lời 0. Khi đó $\mathcal{V}$ chấp nhận khi và chỉ khi $b = 0$, tức là một nửa số lần. Theo @prop:zkpf-non-isomorphism, không có quy tắc nào khác làm tốt hơn.
2. Sai số sau $k$ vòng là $2^{-k}$. Vì $2^{-19} \approx 1.9 \cdot 10^{-6}$ và $2^{-20} \approx 9.5 \cdot 10^{-7}$, cần 20 vòng.
3. Tính đúng đắn. Một bên chứng minh gian lận gửi lại bit mà nó nhận được, và $\mathcal{V}$ chấp nhận mọi cặp đồ thị, dù đẳng cấu hay không.
:::

::: answer chk:zkpf-simulator
1. Nó đoán $c'$ theo phân phối đều và giữ lần thử khi $c' = 0$. Vậy một lần thử được giữ với xác suất $1/2$, và trung bình một vòng cần 2 lần thử.
2. Bộ mô phỏng chọn $H$ sau khi nó biết $c$, vì nó có thể khởi động lại $\mathcal{V}^*$. Một bên chứng minh thật phải gửi $H$ trước, và khi đó câu thách đấu là mới đối với nó.
3. Một vòng thất bại sau 40 lần thử với xác suất $2^{-40}$. Theo cận hợp, 100 vòng khác khung nhìn thật với xác suất không vượt quá $100 \cdot 2^{-40} \approx 9.1 \cdot 10^{-11}$, và số này là một cận của khoảng cách biến phân toàn phần.
:::

::: answer chk:zkpf-commitments
1. Vì $m' = 5$ chính là thông điệp, $r' = 77$ mở được chiếc hộp. Phần tử $h$ có cấp $q$, nên $h^{r'} = c g^{-5}$ xác định $r'$ modulo $q$, và không có $r'$ nào khác dùng được.
2. Tính che giấu không còn. Hộp là $g^m h^r = g^m$, và hộp này không phụ thuộc vào $r$. Một kẻ tấn công tính $g^{m_0}$, so sánh nó với hộp, và tìm ra $b$ với xác suất 1.
3. Hai giá trị mở của cùng một cam kết thành hai bit khác nhau buộc $\rho = G(s) \oplus G(s')$. Có nhiều nhất là $2^{2n}$ xâu như vậy. Trong $2^{3n}$ giá trị của $\rho$, chúng có xác suất không vượt quá $2^{-n}$. Với $2n$ bit, cận sẽ là $2^{2n}/2^{2n} = 1$, và cận này không cho biết gì.
:::

::: answer chk:zkpf-coloring
1. Với một $\tau$ cố định, mỗi cạnh được mở cho thấy các màu $\tau(\chi(u))$ và $\tau(\chi(v))$. Sau đủ nhiều vòng, bên kiểm chứng đã thấy mọi đỉnh, và bản thân $\tau \circ \chi$ là một cách tô 3 màu. Vậy nó biết được một nhân chứng. Một $\tau$ mới làm cho mỗi cặp được mở là một cặp màu khác nhau phân phối đều.
2. Một vòng không bắt được một cạnh xấu với xác suất không vượt quá $2/3$. Vì $(2/3)^{17} \approx 1.01 \cdot 10^{-3} > 2^{-10} \approx 9.77 \cdot 10^{-4}$ và $(2/3)^{18} \approx 6.8 \cdot 10^{-4}$, cần 18 vòng.
3. Một kẻ gian lận cam kết một ánh xạ không phải là một cách tô màu. Khi bên kiểm chứng hỏi một cạnh có hai màu bằng nhau, nó mở một trong hai hộp ra một màu khác. Chứng minh tính đúng đắn đọc một cách tô màu $\chi'$ từ các hộp, và việc này cần mỗi hộp chỉ mở được thành một màu.
:::

::: answer chk:zkpf-sigma
1. Ta có $a = 4^{10} \cdot 572^{-2} \bmod 2039 = 74$. Thật vậy, $4^{10} \bmod 2039 = 530 = 74 \cdot 572^2 \bmod 2039$. Số dùng một lần là $k = \log_4 74 = 783$, vì $783 + 2 \cdot 123 = 1029 \equiv 10 \pmod{1019}$.
2. Theo @eq:zkpf-rewind, xác suất này ít nhất là $\varepsilon(\varepsilon - 1/N) = \frac12 \cdot \frac38 = \frac{3}{16}$.
3. Nó chạy cả hai bộ mô phỏng, với các câu thách đấu $e_0$ và $e_1$ do nó tự chọn. Cả hai bản ghi đều được chấp nhận, và nó không bao giờ cần một nhân chứng.
:::

::: answer chk:zkpf-fiat-shamir
1. Theo @thm:zkpf-fiat-shamir, xác suất không vượt quá $(2^{60} + 1)/2^{128}$, khoảng $2^{-68}$.
2. Khi đó mệnh đề sai được cố định trước khi băm. Theo tính đúng đắn đặc biệt, mỗi cặp $(a_1, a_2)$ có câu trả lời cho nhiều nhất là một câu thách đấu. Mỗi truy vấn $H(a_1, a_2)$ trúng câu thách đấu đó với xác suất $1/1019$, như trong chứng minh của @thm:zkpf-fiat-shamir. Cuộc tấn công chỉ thành công vì $A$ và $B$ đến sau $e$.
3. “Có”. Đầu vào của hàm băm chỉ chứa $h$, hộp và các thông điệp đầu, nên bản sao là một lá phiếu hợp lệ. Nếu tên của người bỏ phiếu là một phần của đầu vào hàm băm, thì chứng minh bị sao chép không qua được với người bỏ phiếu thứ hai. Một chứng minh mới cho hộp bị sao chép cần $r$, và người bỏ phiếu thứ hai không biết giá trị này.
:::

::: answer chk:zkpf-short
1. Theo @lem:zkpf-schwartz-zippel, xác suất không vượt quá $10/101$.
2. Khi biết $x$, bên chứng minh chọn $\mathbf{a}', \mathbf{b}'$ bất kỳ và tính $P' = \mathbf{g}'^{\mathbf{a}'} \mathbf{h}'^{\mathbf{b}'} u^{\langle \mathbf{a}', \mathbf{b}' \rangle}$. Nó chọn một $R$ bất kỳ và giải phương trình $L^{x^2} P R^{x^{-2}} = P'$ để tìm $L$. Sau đó nó đi qua phần còn lại một cách trung thực, với mọi $P$. Khi $L$ và $R$ đến trước, chứng minh của @thm:zkpf-inner-product áp dụng được.
3. Có $2 \log_2 1024 = 20$ phần tử nhóm và 2 số, so với $2 \cdot 1024 = 2048$ số.
:::

::: answer chk:zkpf-kzg
1. Ta có $y = f(1) = 6$, và $f - 6 = X^2 + 3X - 4 = (X - 1)(X + 4)$, nên $q = X + 4$ và $\pi = q(6)P = 10P$. Số mũ bên trái là $5 - 6 \equiv 16$, và số mũ bên phải là $10 \cdot (6 - 1) = 50 \equiv 16 \pmod{17}$.
2. Bên chứng minh gửi $\pi' = \frac{f(s) - 0}{s - 4} P = 5 \cdot 2^{-1} P = 5 \cdot 9 P = 11P$. Khi đó số mũ bên trái là $5 - 0 = 5$, và số mũ bên phải là $11 \cdot 2 = 22 \equiv 5 \pmod{17}$.
3. Một phần tử nhóm cho cam kết và một phần tử cho chứng minh, cùng với giá trị $y$, so với 1001 hệ số.
:::

## Bài tập

::: solution exr:zkpf-hand-run
Các cạnh của $G_0$ là $01, 12, 23$, nên $G_1$ có các cạnh $\{2, 0\}, \{0, 3\}, \{3, 1\}$. Bản sao $H = \pi(G_0)$ có các cạnh $\{3, 1\}, \{1, 0\}, \{0, 2\}$. Với $c = 0$, bên chứng minh gửi $\pi$, và theo cách dựng thì $\pi(G_0) = H$. Với $c = 1$, nó gửi $\psi = \pi \circ \sigma^{-1}$. Ở đây $\sigma^{-1}$ đưa $0, 1, 2, 3$ tới $1, 3, 0, 2$, nên $\psi = (\pi(1), \pi(3), \pi(0), \pi(2)) = (1, 2, 3, 0)$. Khi đó $\psi$ đưa các cạnh của $G_1$ tới $\{3, 1\}, \{1, 0\}, \{0, 2\}$, và đây là các cạnh của $H$.
:::

::: solution exr:zkpf-pedersen-open
Theo modulo 2039, ta có $\mathrm{Com}(3; 10) = 4^3 \cdot 9^{10} = 107$, $\mathrm{Com}(4; 20) = 843$ và $\mathrm{Com}(7; 30) = 485$. Và $107 \cdot 843 \equiv 485$. Tổng quát, $g^m h^r \cdot g^{m'} h^{r'} = g^{m + m'} h^{r + r'}$, nên tích của hai hộp là một hộp của tổng, với tổng của các số ngẫu nhiên.
:::

::: solution exr:zkpf-rounds
Ta cần $(14/15)^k < 2^{-20}$, tức là $k > 20 / \log_2(15/14) \approx 200.9$. Vậy cần 201 vòng. Với $2^{-40}$, cận là khoảng 401.9, và cần 402 vòng; số vòng này gấp đôi số vòng trên, sai khác chỉ do làm tròn.
:::

::: solution exr:zkpf-leak
1. Bên chứng minh trung thực trả lời bằng $b'$ sao cho $H$ đẳng cấu với $G_{b'}$. Vậy $\mathcal{V}^*$ biết được $H$ đẳng cấu với đồ thị nào trong hai đồ thị.
2. Khung nhìn thật chứa câu trả lời này, và câu trả lời đúng với xác suất 1. Cho $\mathcal{S}$ là bộ mô phỏng, với khoảng cách biến phân toàn phần tới khung nhìn thật không vượt quá $\nu(\lvert x \rvert)$. Thuật toán chạy $\mathcal{S}(x, H)$ và trả về câu trả lời trong khung nhìn mô phỏng. Câu trả lời của nó sai với xác suất không vượt quá $\nu(\lvert x \rvert)$, vì biến cố “câu trả lời sai” có xác suất 0 đối với khung nhìn thật. Nó chạy trong thời gian kỳ vọng đa thức, như $\mathcal{S}$.
:::

::: solution exr:zkpf-parallel
Cho $G_0$ và $G_1$ không đẳng cấu, và cố định các bản sao $H_1, \dots, H_k$ mà một bên chứng minh gửi. Mỗi $H_i$ đẳng cấu với nhiều nhất là một trong hai đồ thị $G_0$ và $G_1$. Vậy với mỗi $i$, nhiều nhất là một giá trị $c_i$ có câu trả lời đúng, và nhiều nhất là một $c \in \{0, 1\}^k$ có câu trả lời đúng trong mọi bản sao. Câu thách đấu có phân phối đều và độc lập với các bản sao, nên bên chứng minh qua được với xác suất không vượt quá $2^{-k}$.
:::

::: solution exr:zkpf-not-both
Cố định $pk$. Giả sử tính che giấu là hoàn hảo, cho $c = \mathrm{Com}_{pk}(m; r)$, và cho $m'$ là một thông điệp bất kỳ. Phân phối của $\mathrm{Com}_{pk}(m'; r')$ với $r'$ phân phối đều bằng phân phối của $\mathrm{Com}_{pk}(m; r)$, và $c$ có xác suất dương trong phân phối thứ hai. Vậy $c = \mathrm{Com}_{pk}(m'; r')$ với một $r'$ nào đó. Kẻ tấn công chọn $m \ne m'$ và $r$, rồi tìm $r'$ trong $R_{pk}$. Nó trả về $(m, r, m', r')$ và thắng với xác suất 1.

Giả sử tính ràng buộc là hoàn hảo. Kẻ tấn công nêu $m_0 \ne m_1$ và nhận $c$. Nó tìm trong mọi cặp $(m, r)$ một giá trị mở của $c$. Có đúng một thông điệp $m$ mở được $c$, và thông điệp đó là $m_b$. Vậy nó trả về bit $b$ đúng với xác suất 1, và lợi thế của nó là $1/2$, giá trị lớn nhất có thể.
:::

::: solution exr:zkpf-elgamal-commitment
1. Một hộp $(A, B)$ cho ta $r$ qua $A = g^r$, vì $g$ có cấp $q$, và sau đó $g^m = B h^{-r}$ cho ta $m$ modulo $q$. Vậy mỗi hộp chỉ mở được thành một thông điệp.
2. Bộ phân biệt $\mathcal{D}$ nhận $(X, Y, Z)$. Nó đưa $h = X$ cho $\mathcal{A}$, nhận $m_0, m_1$, rút $b$, và gửi hộp $(Y, g^{m_b} Z)$. Nó trả về 1 nếu $\mathcal{A}$ trả về $b$. Nếu $Z = g^{uv}$ với $X = g^u$, $Y = g^v$, thì đây là trò chơi che giấu với $r = v$. Vậy $\Pr[\mathcal{D} = 1] = \Pr[b' = b]$. Nếu $Z$ phân phối đều, thì $g^{m_b} Z$ phân phối đều và độc lập với $b$, nên $\Pr[\mathcal{D} = 1] = 1/2$. Lợi thế của $\mathcal{D}$ là $\lvert \Pr[b' = b] - \frac12 \rvert = \delta$.
:::

::: solution exr:zkpf-dleq
Tính đầy đủ: $g^z = g^{k + ew} = a_1 A^e$, và $h^z = h^{k + ew} = a_2 B^e$.

Tính đúng đắn đặc biệt: từ $(a, e, z)$ và $(a, e', z')$ với $e \ne e'$, chia hai đẳng thức kiểm tra vế theo vế: $g^{z - z'} = A^{e - e'}$ và $h^{z - z'} = B^{e - e'}$. Đặt $w = (z - z')(e - e')^{-1} \bmod q$. Khi đó $A = g^w$ và $B = h^w$.

Bộ mô phỏng: khi cho $e$, rút một $z$ phân phối đều và đặt $a_1 = g^z A^{-e}$ và $a_2 = h^z B^{-e}$. Trong một lần chạy trung thực với câu thách đấu $e$, giá trị $z = k + ew$ phân phối đều vì $k$ phân phối đều, và theo các phép kiểm tra, $a$ là cùng một hàm của $(e, z)$. Vậy hai phân phối bằng nhau. Cách chọn $a_1$ và $a_2$ làm cả hai đẳng thức kiểm tra đúng, nên bộ ba được chấp nhận với mọi $(h, A, B)$, kể cả khi hai lôgarit khác nhau.
:::

::: solution exr:zkpf-or
Tính đầy đủ: phía được mô phỏng được chấp nhận theo tính chất 3 của @def:zkpf-sigma, kể cả khi mệnh đề của phía đó sai. Phía trung thực được chấp nhận với câu thách đấu $e_b$, và theo cách dựng thì $e_0 + e_1 = e$.

Tính đúng đắn đặc biệt: giả sử $(a_0, a_1)$ có hai câu trả lời được chấp nhận cho các câu thách đấu $e \ne e'$, với các phần $e_0, e_1$ và $e_0', e_1'$. Vì $e_0 + e_1 \ne e_0' + e_1'$, có một phía $i$ với $e_i \ne e_i'$. Ở phía đó có hai bản ghi được chấp nhận với cùng một thông điệp đầu, và bộ trích xuất của phía $i$ cho một nhân chứng của $x_i$.

Bộ mô phỏng: khi cho $e$, rút một $e_0$ phân phối đều, đặt $e_1 = e - e_0$, và chạy các bộ mô phỏng của hai phía trên $e_0$ và $e_1$. Theo tính chất 3 ở mỗi phía, cả hai phần đều được chấp nhận với mọi $(x_0, x_1)$, và $e_0 + e_1 = e$. Vậy đầu ra luôn được chấp nhận.

Cùng một phân phối với cả hai giá trị của $b$: cố định $e$. Trong một lần chạy trung thực với phía $b$, câu thách đấu $e_{1-b}$ phân phối đều, nên $e_b = e - e_{1-b}$ cũng phân phối đều. Phía $1 - b$ đến từ bộ mô phỏng của nó trên $e_{1-b}$. Phía $b$ là một lần chạy trung thực với câu thách đấu $e_b$, và nó có phân phối của bộ mô phỏng của phía $b$ trên $e_b$. Vậy bản ghi có phân phối của bộ mô phỏng ở trên, và phân phối này không phụ thuộc vào $b$.
:::

::: solution exr:zkpf-schwartz-zippel
Với $m = 1$, một đa thức khác $0$ có bậc không vượt quá $d$ có nhiều nhất là $d$ nghiệm (@prop:idom-roots), nên một $r \in S$ phân phối đều là nghiệm với xác suất không vượt quá $d / \lvert S \rvert$. Cho $m > 1$, và viết $f = \sum_{i=0}^{k} f_i X_m^i$, với $f_i$ theo $m - 1$ biến đầu và $f_k \ne 0$. Khi đó $f_k$ có bậc không vượt quá $d - k$. Cho $r = (r', r_m)$ phân phối đều. Theo quy nạp, $f_k(r') = 0$ với xác suất không vượt quá $(d - k)/\lvert S \rvert$. Nếu $f_k(r') \ne 0$, thì $f(r', X_m)$ là một đa thức một biến khác $0$ có bậc $k$, và $r_m$ độc lập với $r'$. Vậy trong trường hợp này, $f(r) = 0$ với xác suất không vượt quá $k / \lvert S \rvert$. Gộp lại, $\Pr[f(r) = 0] \le (d - k)/\lvert S \rvert + k/\lvert S \rvert = d/\lvert S \rvert$.
:::

::: solution exr:zkpf-compute
Mỗi lần thử đoán $c'$ theo phân phối đều và độc lập với $H$, nên nó được giữ với xác suất $1/2$, dù $\mathcal{V}^*$ hỏi gì. Số lần thử trong một vòng có phân phối hình học với trung bình 2 và phương sai 2. Vậy 10000 vòng cần khoảng 20000 lần thử, sai lệch khoảng $\sqrt{20000} \approx 141$. Đường đi có 12 bản sao, và bản sao $H$ được giữ lại có phân phối đều trên 12 bản sao này. Mỗi bản sao xuất hiện khoảng $10000/12 \approx 833$ lần, sai lệch khoảng $\sqrt{10000 \cdot \frac{1}{12} \cdot \frac{11}{12}} \approx 28$. Sáu trong 12 bản sao chứa cạnh $01$, nên bên kiểm chứng hỏi $c = 1$ trong khoảng một nửa số vòng.
:::

::: solution exr:zkpf-squares
1. Ở đây $x = 100 \bmod 77 = 23$ và $a = 16$. Câu trả lời là $z = 4 \cdot 10 = 40$. Phép kiểm tra: $40^2 = 1600 \equiv 60$ và $16 \cdot 23 = 368 \equiv 60 \pmod{77}$.
2. Bên kiểm chứng bác bỏ mọi thông điệp đầu $a$ không khả nghịch. Từ $(a, 0, z_0)$ và $(a, 1, z_1)$, ta có $z_0^2 = a$ và $z_1^2 = a x$. Khi đó $z_0$ khả nghịch, và $(z_1 z_0^{-1})^2 = x$. Bộ mô phỏng đoán $c'$, rút một phần tử khả nghịch $z$ phân phối đều, và đặt $a = z^2 x^{-c'}$. Nó chạy $\mathcal{V}^*$ trên $a$, và giữ lần thử nếu câu thách đấu là $c'$. Phép bình phương ánh xạ các phần tử khả nghịch lên các số chính phương, bốn phần tử tới một, nên $z^2$ là một số chính phương phân phối đều. Phép nhân với số chính phương $x^{-c'}$ hoán vị các số chính phương, nên $a$ là một số chính phương phân phối đều, dù $c'$ là gì. Vậy một lần thử được giữ với xác suất $1/2$. Khi cho $a$ và $c$, giá trị trung thực $z = k w^c$ phân phối đều trên bốn căn bậc hai của $a x^c$, vì $k$ phân phối đều trên các căn của $a$. Giá trị $z$ mô phỏng có cùng phân phối.
3. Nếu $x$ không khả nghịch, bên kiểm chứng bác bỏ. Nếu $x$ khả nghịch và không là số chính phương, thì theo phần 2, mỗi $a$ có câu trả lời cho nhiều nhất là một $c$. Vậy một vòng qua được với xác suất không vượt quá $1/2$, và cả $k$ vòng qua được với xác suất không vượt quá $2^{-k}$, như trong Mục 9.1. Tính không tiết lộ tri thức được suy ra theo từng vòng, như trong chứng minh của @thm:zkpf-graph-isomorphism.
:::

::: solution exr:zkpf-weak-fs
1. Đặt $A = (g^z a_1^{-1})^{e^{-1}} = g^{(z - k_1)/e}$ và $B = (h^z a_2^{-1})^{e^{-1}} = h^{(z - k_2)/e}$. Khi đó $a_1 A^e = g^{k_1} g^{z - k_1} = g^z$, và tương tự $a_2 B^e = h^z$. Vậy phép kiểm tra qua được. Hai lôgarit $(z - k_1)/e$ và $(z - k_2)/e$ khác nhau modulo $q$, vì $k_1 \ne k_2$. Với $h \ne 1$, mệnh đề $\log_g A = \log_h B$ là sai.
2. Chứng minh dùng điều sau: với một $x$ sai cố định và một $a$ cố định, một giá trị $H(x, a)$ phân phối đều và phải trúng một câu thách đấu tốt. Với $e = H(a)$, một giá trị của máy tiên tri dùng được cho mọi mệnh đề. Theo phần 1, mỗi $e \ne 0$ đều là câu thách đấu tốt cho một mệnh đề sai nào đó, và mệnh đề này được chọn sau khi biết $e$. Vậy cận hợp theo các truy vấn không còn áp dụng được.
:::

::: solution exr:zkpf-vote
1. Lấy modulo 2039, các hộp là $(522, 701)$, $(1458, 1734)$ và $(1297, 1020)$. Tích của chúng là $(1009, 145)$. Đây là hộp của $v = 2$ với $r = 300 + 17 + 600 = 917$.
2. Ta có $D = 1009^{456} \bmod 2039 = 1156$, và $C_2 D^{-1} = 145 \cdot 1156^{-1} \bmod 2039 = 16 = 4^2$. Việc tìm qua $4^0, 4^1, 4^2, 4^3$ cho tổng bằng 2.
3. Cơ quan kiểm phiếu chứng minh $\log_g h = \log_{C_1} D$, một mệnh đề về các lôgarit bằng nhau với các phần tử sinh $g$ và $C_1$ và nhân chứng $x$. Giao thức @eq:zkpf-dleq cùng với phép biến đổi ở Mục 9.6 cho một chứng minh gồm một thông điệp. Theo @thm:zkpf-fiat-shamir, chứng minh này có thể được mô phỏng từ mệnh đề, nên nó không cho thấy gì về $x$ ngoài mệnh đề. Nếu nó qua được, thì $D = C_1^x$, và $C_2 D^{-1} = g^{\text{tổng}}$ là phép giải mã đúng.
:::

::: solution exr:zkpf-naor
Tính ràng buộc: một cam kết mở được thành cả hai bit có nghĩa là $G(s) = G(s') \oplus \rho$ với một cặp hạt giống $s, s'$ nào đó, tức là $\rho \in \{G(s) \oplus G(s') : s, s'\}$. Tập này có nhiều nhất là $2^{2n}$ phần tử. Một $\rho$ phân phối đều gồm $3n$ bit nằm trong tập này với xác suất không vượt quá $2^{2n} / 2^{3n} = 2^{-n}$.

Tính che giấu: giả sử $\mathcal{A}$ có lợi thế $\delta$ trong trò chơi che giấu. Bộ phân biệt $\mathcal{D}$ nhận $y \in \{0, 1\}^{3n}$. Nó rút $\rho$ và đưa giá trị này cho $\mathcal{A}$. Nó nhận $m_0, m_1$, rút $b$, và gửi $y$ nếu $m_b = 0$ và $y \oplus \rho$ nếu $m_b = 1$. Nó trả về 1 nếu $\mathcal{A}$ trả về $b$. Nếu $y = G(s)$ với $s$ phân phối đều, thì đây là trò chơi che giấu, và $\Pr[\mathcal{D} = 1] = \Pr[b' = b]$. Nếu $y$ phân phối đều, thì cam kết phân phối đều và độc lập với $b$, nên $\Pr[\mathcal{D} = 1] = 1/2$. Vậy $\mathcal{D}$ có lợi thế $\delta$, và $\delta$ không đáng kể khi $G$ an toàn.
:::

::: solution exr:zkpf-gmw-parallel
1. Các hộp ràng buộc hoàn hảo với mọi khóa mà bên kiểm chứng chấp nhận, nên bản sao $i$ xác định một ánh xạ $\chi_i'$ từ các đỉnh tới các màu, như trong chứng minh của @thm:zkpf-coloring. Nếu đồ thị không tô được bằng 3 màu, thì mỗi $\chi_i'$ có một cạnh xấu. Các cạnh của bên kiểm chứng, gồm $k$ cạnh, phân phối đều và độc lập với các hộp. Vậy cả $k$ bản sao qua được với xác suất không vượt quá $(1 - 1/\lvert E \rvert)^k$.
2. Bộ mô phỏng cho bên kiểm chứng trung thực rút $k$ cạnh trước. Trong bản sao $i$, nó rút một khóa mới, cho hai đầu của cạnh $i$ hai màu khác nhau phân phối đều, và tô mọi đỉnh còn lại bằng màu 1. Sau đó nó làm các hộp và mở các đầu được hỏi. Trong một lần chạy thật, cặp được mở trong mỗi bản sao cũng là một cặp màu khác nhau phân phối đều, vì $\tau$ mới. Hai khung nhìn chỉ khác nhau ở các hộp không được mở, và có $k(n - 2)$ hộp như vậy. Một lập luận lai theo các hộp này, như trong chứng minh của @thm:zkpf-coloring, biến một bộ phân biệt có lợi thế $\Delta$ thành một kẻ tấn công trong trò chơi che giấu cho một hộp. Kẻ tấn công này có lời khuyên $(x, w)$ và lợi thế ít nhất là $\Delta / (2k(n - 2))$.
3. Một bên kiểm chứng tính các cạnh của nó từ các hộp sẽ hỏi những cạnh mà bộ mô phỏng không thể biết trước khi làm các hộp. Bộ mô phỏng phải đoán cả $k$ cạnh cùng lúc. Theo tính che giấu, các hộp của nó không cho thấy các lần đoán của nó, nên cả $k$ lần đoán đều đúng với xác suất khoảng $\lvert E \rvert^{-k}$. Vậy nó cần khoảng $\lvert E \rvert^k$ lần thử, và số này không phải là đa thức khi $k$ tăng theo $\lvert x \rvert$.
:::

::: solution exr:zkpf-bulletproofs
1. Với $v = \sum_{i=0}^{n-1} a_i 2^i$ có các chữ số $a_i \in \{0, 1\}$, ta có $v = \langle \mathbf{a}, \mathbf{2}^n \rangle$, và $a_i(a_i - 1) = 0$ vì $a_i$ bằng 0 hoặc 1. Ngược lại, nếu mỗi $a_i (a_i - 1) = 0$ trong $\mathbb{Z}/q\mathbb{Z}$, thì mỗi $a_i$ bằng 0 hoặc 1, và $v < 2^n$ khi $2^n < q$.
2. Đặt $c_i = a_i (a_i - 1)$. Khi đó $p(Y) = \sum_{i=0}^{n-1} c_i Y^i$ là một đa thức khác $0$ có bậc không vượt quá $n - 1$. Theo @prop:idom-roots, đa thức này có nhiều nhất là $n - 1$ nghiệm, nên với $y$ phân phối đều, $p(y) = 0$ với xác suất không vượt quá $(n - 1)/q < n/q$. Vậy $n$ điều kiện trở thành một điều kiện, và một tích trong duy nhất có thể biểu diễn điều kiện này.
3. Lập luận trên các vectơ độ dài $n$ gửi $L$ và $R$ trong mỗi vòng của $\log_2 n$ vòng, nên chứng minh khoảng gửi $2 \log_2 n$ phần tử nhóm và thêm một số lượng cố định các phần tử. Với các hộp Pedersen, $n$ chứng minh theo @alg:zkpf-or gửi, cho mỗi chữ số, hộp $C_i$ của chữ số đó và một thông điệp đầu gồm hai phần tử, cho các lôgarit của $C_i$ và $C_i g^{-1}$ theo cơ số $h$. Tổng cộng là $3n$ phần tử nhóm. Với $n = 64$, số này là 192, so với 12 cộng thêm một hằng số.
:::

::: solution exr:zkpf-lean
```lean
example {F : Type*} [Field F] [Fintype F] [DecidableEq F]
    (p : Polynomial F) (hp : p ≠ 0) :
    (Finset.univ.filter (fun x => p.eval x = 0)).card ≤ p.natDegree := by
  calc (Finset.univ.filter (fun x => p.eval x = 0)).card
      ≤ p.roots.toFinset.card := by
        apply Finset.card_le_card
        intro x hx
        rw [Finset.mem_filter] at hx
        rw [Multiset.mem_toFinset, Polynomial.mem_roots hp]
        exact hx.2
    _ ≤ Multiset.card p.roots := Multiset.toFinset_card_le _
    _ ≤ p.natDegree := Polynomial.card_roots' p
```
Mỗi không điểm của $p$ là một nghiệm, nên tập các không điểm nằm trong tập các nghiệm, và tập này là đa tập các nghiệm khi bỏ các phần tử lặp. Tập đó có số phần tử không vượt quá số phần tử của đa tập, và `Polynomial.card_roots'` cho biết số phần tử của đa tập không vượt quá bậc. Giả thiết $p \ne 0$ cần cho `Polynomial.mem_roots`: trong Mathlib, đa thức $0$ có đa tập nghiệm rỗng, nhưng mọi điểm đều là không điểm của nó.
:::
