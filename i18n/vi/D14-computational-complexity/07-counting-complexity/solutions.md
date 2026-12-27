---
title: "Lời giải"
source: content/D14-computational-complexity/07-counting-complexity/solutions.md
source_hash: "69fea77a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:shrp-opening
1. Các số hạng mới là các tích có chứa $m_{22}$: $m_{11} m_{22} m_{33} = 0$, và $m_{13} m_{22} m_{31} = 1$ với hoán vị lẻ $3, 2, 1$. Vậy vĩnh thức là $3 + 1 = 4$, và định thức là $1 - 1 = 0$.
2. Các phép hoán vị các hàng, các phép hoán vị các cột, và phép chuyển vị. Nếu ta nhân một hàng với $c$, thì vĩnh thức được nhân với $c$.
3. Một phủ, gồm tất cả các khuyên. Khi có thêm cung từ $n$ tới $1$ và $n \geq 2$, có hai phủ: các khuyên, và chu trình đi qua mọi đỉnh.
:::

::: answer chk:shrp-class
1. Ta phải bỏ đi đúng một chứng chỉ. Máy của $B$ thấy một từ $y$ và không biết đó có phải là chứng chỉ cần bỏ đi hay không, chẳng hạn chứng chỉ nhỏ nhất. Có một chứng chỉ nhỏ hơn hay không là một câu hỏi kiểu $\mathrm{NP}$.
2. Công thức thứ nhất có ba phép gán, công thức thứ hai có bảy: sáu phép gán làm cho $x_1 \vee x_2$ đúng và một phép gán có $x_1 = x_2 = 0$, $z = 1$. Thừa số giữa hai số đếm phụ thuộc vào công thức, nên số đếm bị mất.
3. Ba đỉnh với đủ sáu cung, và một đỉnh thứ tư không có cung nào. Ba chu trình gồm hai cung cho $3 \cdot 2^2 = 12$ chu trình, và hai chu trình gồm ba cung cho $2 \cdot 2^3 = 16$ chu trình. Tổng $28$ lớn hơn $2^4$.
:::

::: answer chk:shrp-valiant
1. Ta có $p = 3$ và $q = 0$, nên đồ thị của biến có ba đỉnh: đỉnh đáy với một khuyên thay cho chu trình sai rỗng, và hai đỉnh nữa trên chu trình đúng. Ma trận có $12 + 4 + 3 = 19$ hàng. Một phép gán thỏa mãn công thức, nên vĩnh thức là $4^3 = 64$.
2. Trong định thức, mỗi phủ có một dấu phụ thuộc vào các chu trình của phủ. Vậy các phủ ứng với các phép gán thỏa mãn sẽ không được tính với cùng một dấu, và sáu điều kiện cho ma trận $X$ cũng sẽ thay đổi. Định thức tính được trong thời gian đa thức.
3. Chỉ hàng thứ hai có phần tử khác $0$ trong cột thứ nhất. Vậy
$$ \operatorname{perm} X = \operatorname{perm} \begin{pmatrix} 1 & -1 & -1 \\ 1 & 1 & 2 \\ 1 & 3 & 0 \end{pmatrix} = 1 \cdot 6 - 1 \cdot (0 + 2) - 1 \cdot (3 + 1) = 0 . $$
:::

::: answer chk:shrp-zero-one
1. Trong hệ nhị phân $5 = 101$, nên $k = 2$ và có năm đỉnh mới $a_2, a_1, a_0, b_2, b_1$. Từ $a_2$ có bốn đường, từ $a_0$ có một đường.
2. Nếu môđun không lớn hơn, các giá trị khác nhau của $s$ có thể cho cùng một số dư. Với $2^{6m} = 4^{3m}$, số dư là $0$ với mỗi công thức.
3. Điểm $t = n + 1$ là $0$ trong $\mathbb{F}_p$. Tại đó $A + tR = A$, không phải là một ma trận ngẫu nhiên, và $\beta$ có thể sai tại $A$.
:::

::: answer chk:shrp-unique
1. Tập nhỏ nhất có $|S| = 1 = 2^{2-2}$, và $k = 2$ phù hợp với tập này. Vậy các số $2, \dots, n + 1$ là đủ cho mọi kích thước, và một danh sách dài hơn sẽ làm cho xác suất của mỗi số nhỏ đi.
2. Nếu $a \cdot 111 = 0$, thì hai từ $000$ và $111$ cùng còn lại hoặc cùng bị loại. Nếu $a \cdot 111 = 1$, thì đúng một từ còn lại. Vậy xác suất là $\frac12$.
3. Từ $0$ luôn còn lại. Phần 1 đúng với hai từ khác nhau $y, z \neq 0$: hai từ này độc lập tuyến tính trên $\mathbb{F}_2$, nên $a \cdot y$ và $a \cdot z$ là hai bit cân đối độc lập.
:::

::: answer chk:shrp-parity
1. Trước phương trình, tính chẵn lẻ cho biết “chẵn”, và ta không phân biệt được $6$ với $0$. Sau phương trình, tính chẵn lẻ cho biết “lẻ”, nên có một phép gán thỏa mãn.
2. Một tích có bao nhiêu thừa số cũng vậy: tích là lẻ khi và chỉ khi mọi thừa số đều lẻ. Nhưng một chứng chỉ cho tích sẽ là một danh sách gồm $2^n$ chứng chỉ, và danh sách này quá dài.
3. Từ $v$ được chọn trước lượng từ theo $y$, và máy của $C$ dùng từ này cho mọi $y$. Với sai số $\frac13$ cho mỗi $y$, cận hợp theo $2^{q(n)}$ từ không cho gì cả, và có thể mỗi $v$ đều sai với một $y$ nào đó.
:::

::: answer chk:shrp-toda
1. Ta có $i = \lceil \log 8 \rceil = 3$ và $K = 8$. Môđun là $2^8 = 256$.
2. Ta có $G(x) \equiv -3 \equiv 13 \pmod{16}$.
3. Nếu $t \equiv 0 \pmod m$, thì $t^2 \equiv 0 \pmod{m^2}$. Nhưng với $t \equiv -1 \pmod m$, giá trị $t^2$ không có một thặng dư cố định theo môđun $m^2$: với $m = 4$ ta có $3^2 = 9$ và $7^2 = 49 \equiv 1 \pmod{16}$.
:::

::: answer chk:shrp-approximate
1. Với $S = \emptyset$, không bao giờ có từ nào còn lại, nên ngay với $k = 1$ câu trả lời “không” đã chiếm đa số, và kết quả sẽ là một số dương. Cận $|T| > \frac{1}{16} \cdot 2^{k^*}$ với $k^* = 1$ dùng $|S| \geq 1$.
2. Ta có $\ell = 12$, $M = 60$ và $t = 4 \cdot 73 = 292$. Có $63$ giá trị của $k$.
3. Với $\ell = 1$, sai khác không quá thừa số $8$, và với $\ell = 3$, sai khác không quá thừa số $8^{1/3} = 2$.
:::

::: answer chk:shrp-sampling
1. Ta có $|S_1| = |S_2| = 2$, nên $|U| = 4 = 2^L$. Ngoài ra $s = 3$, và một lần trúng có xác suất $\frac34$.
2. Khi đó $2^L H / t$ xấp xỉ $|U|$, tức là tổng các kích thước của các $S_i$. Tổng này có thể lớn gấp $m$ lần $s$.
3. Không. Sai số cho $\neg \varphi$ là tương đối so với số đếm của $\neg \varphi$, và số đếm này có thể gần bằng $2^n$. Nếu $\varphi$ có ít phép gán thỏa mãn, thì sai số lớn hơn $\mathrm{\#SAT}(\varphi)$.
:::

::: answer chk:shrp-link-chains
1. Đường đi này có $8$ cặp ghép: $5$ cặp ghép không chứa $e_4$, và $3 = 2 + 1$ cặp ghép của hai cạnh đầu tiên cùng với $e_4$. Vậy $\rho_4 = \frac58$.
2. Nếu ta bỏ $e_i$ khỏi một cặp ghép hoàn hảo, phần còn lại không hoàn hảo. Vậy $N_{i-1} \geq \frac12 N_i$ có thể sai. Các số $N_i$ đầu tiên là $0$ nếu đồ thị có đỉnh, và một tỉ số có thể nhỏ đến mức không mẫu nào cho thấy nó.
:::

## Bài tập

::: solution exr:shrp-three-rows
Khai triển theo hàng thứ nhất: vĩnh thức là $1 \cdot (1 \cdot 1 + 1 \cdot 2) + 2 \cdot (3 \cdot 1 + 1 \cdot 0) = 3 + 6 = 9$, và định thức là $1 \cdot (1 - 2) - 2 \cdot (3 - 0) = -7$. Có ba phủ. Phủ gồm ba khuyên có trọng số $1$. Phủ gồm khuyên tại $1$ và chu trình qua $2$ và $3$ có trọng số $1 \cdot 1 \cdot 2 = 2$. Phủ gồm khuyên tại $3$ và chu trình qua $1$ và $2$ có trọng số $1 \cdot 2 \cdot 3 = 6$. Tổng là $9$. Không có cung từ $1$ tới $3$ và cũng không có cung từ $3$ tới $1$, nên không có chu trình nào đi qua cả ba đỉnh.
:::

::: solution exr:shrp-board
Với $b_n$, xét ô thêm vào. Nếu ô này để trống, phần còn lại là một bàn cờ $2 \times n$. Nếu không, một quân domino nằm ngang phủ ô này và ô trên của cột $n$. Phần còn lại là một bàn cờ có $n - 1$ cột và thêm một ô, ở hàng dưới. Theo tính đối xứng, phần này cho $b_{n-1}$.

Với $a_n$, xét cột cuối cùng. Nếu cả hai ô để trống, hoặc nếu một quân domino dọc phủ cả hai ô, thì mỗi trường hợp có $a_{n-1}$ cách. Nếu hai quân domino nằm ngang phủ hai ô này, có $a_{n-2}$ cách. Nếu đúng một trong hai ô được phủ bởi một quân domino nằm ngang, phần còn lại là một bàn cờ có $n - 2$ cột và thêm một ô. Có hai trường hợp như vậy, mỗi trường hợp có $b_{n-2}$ cách.

Vậy $a_1 = 2$ và $b_1 = 2 + 1 = 3$. Khi đó $a_2 = 4 + 1 + 2 = 7$, $b_2 = 10$, $a_3 = 14 + 2 + 6 = 22$ và $a_4 = 44 + 7 + 20 = 71$.
:::

::: solution exr:shrp-sums
Cho $f$ và $g$ ứng với các tập $B_f, B_g \in \mathrm{P}$ và các đa thức $q_f$ và $q_g$. Với tích, một chứng chỉ là một từ $yz$ với $|y| = q_f(|x|)$, $|z| = q_g(|x|)$, $\langle x, y \rangle \in B_f$ và $\langle x, z \rangle \in B_g$. Có $f(x) g(x)$ từ như vậy.

Với tổng, đặt $q = q_f + q_g$. Một chứng chỉ là $0 \, y \, 0^{q_g(|x|)}$ với $\langle x, y \rangle \in B_f$, hoặc $1 \, z \, 0^{q_f(|x|)}$ với $\langle x, z \rangle \in B_g$. Mọi từ này đều có độ dài $1 + q(|x|)$, và chữ cái đầu tiên phân biệt hai loại.
:::

::: solution exr:shrp-fp
Giả sử máy chạy không quá $q(|x|)$ bước với một đa thức $q$. Vậy $f(x)$ có không quá $q(|x|)$ chữ số nhị phân, và $f(x) < 2^{q(|x|)}$. Gọi $B$ là tập tất cả các $\langle x, y \rangle$ với $|y| = q(|x|)$ sao cho $y$, đọc như một số trong hệ nhị phân, nhỏ hơn $f(x)$. Một máy Turing tính $f(x)$ rồi so sánh, nên $B \in \mathrm{P}$. Có đúng $f(x)$ từ $y$ nhỏ hơn $f(x)$.
:::

::: solution exr:shrp-pp-oracle
Cho $A \in \mathrm{PP}$. Khi đó $x \in A$ khi và chỉ khi $f(x) > 2^{q(|x|)-1}$, với một hàm $f \in \mathrm{\#P}$ nào đó có đa thức $q$. Vậy một câu hỏi về $f(x)$ thay thế một câu hỏi về $A$, và $\mathrm{P}^A \subseteq \mathrm{P}^f$.

Cho $g \in \mathrm{\#P}$ với đa thức $q$ và tập $B$, và viết $q = q(|z|)$. Gọi $D$ là tập tất cả các $\langle z, k \rangle$ với $0 \leq k \leq 2^q$ viết trong hệ nhị phân và $g(z) > k$. Một máy tung $q + 1$ đồng xu $c \, y$ với $|y| = q$. Với $c = 0$, máy chấp nhận nếu $\langle z, y \rangle \in B$. Với $c = 1$, máy chấp nhận nếu $y$, xem như một số, nhỏ hơn $2^q - k$. Vậy trong $2^{q+1}$ từ có $g(z) + 2^q - k$ từ dẫn đến “chấp nhận”. Số này lớn hơn một nửa khi và chỉ khi $g(z) > k$. Vậy $D \in \mathrm{PP}$. Bằng tìm kiếm nhị phân, một máy tìm được $g(z) \in \{0, \dots, 2^q\}$ với không quá $q + 1$ câu hỏi đặt cho $D$. Vậy $\mathrm{P}^g \subseteq \mathrm{P}^D$.
:::

::: solution exr:shrp-mod-two
(a) Hai tổng chỉ khác nhau ở các dấu, và $1 \equiv -1 \pmod 2$. Số dư của $\det M$ theo môđun $2$ là định thức của ma trận các số dư trên trường $\mathbb{F}_2$. Phép khử tính định thức này với $O(n^3)$ bước, và mọi số đều là $0$ hoặc $1$.

(b) Vĩnh thức của ma trận ứng với đồ thị hai phía là số cặp ghép hoàn hảo. Nếu hai phía có kích thước khác nhau, số này là $0$.
:::

::: solution exr:shrp-clause-table
Ta viết $\Rightarrow$ cho một cung ngoài. Tại đỉnh $3$, các cung trong duy nhất là cung tới tâm $4$ và cung từ tâm $4$.

| $F$ | phủ |
| --- | --- |
| $\emptyset$ | $1 \to 2 \to 1$ và $3 \to 4 \to 3$ |
| $\{e_1\}$ | $1 \Rightarrow 2 \to 1$ và $3 \to 4 \to 3$ |
| $\{e_2\}$ | $1 \to 2 \Rightarrow 3 \to 4 \to 1$ |
| $\{e_3\}$ | $3 \Rightarrow 1 \to 2 \to 4 \to 3$ |
| $\{e_1, e_2\}$ | $1 \Rightarrow 2 \Rightarrow 3 \to 4 \to 1$ |
| $\{e_2, e_3\}$ | $2 \Rightarrow 3 \Rightarrow 1 \to 4 \to 2$ |
| $\{e_1, e_3\}$ | $3 \Rightarrow 1 \Rightarrow 2 \to 4 \to 3$ |

Nếu $F$ không chứa $e_2$ và cũng không chứa $e_3$, thì $3 \to 4$ và $4 \to 3$ là bắt buộc. Phần còn lại là một phủ của $1$ và $2$, nên $2 \to 1$ là bắt buộc, và từ $1$ tới $2$ có $e_1$ hoặc cung trong. Trường hợp $\{e_2\}$ đã có trong chứng minh của bổ đề. Với $\{e_3\}$, phủ phải vào đỉnh $3$ theo $4 \to 3$. Khi đó phủ vào đỉnh $2$ theo $1 \to 2$, và từ đỉnh $2$ chỉ có thể đi tới $4$, vì đỉnh $1$ đã có cung đi vào. Với $\{e_1, e_2\}$, phủ đi từ đỉnh $3$ tới $4$. Cung vào đỉnh $1$ đi từ $2$ hoặc từ $4$, nhưng đỉnh $2$ dùng $e_2$. Với $\{e_2, e_3\}$, cung vào tâm đi từ $1$, vì các đỉnh $2$ và $3$ dùng các cung ngoài, và còn lại $4 \to 2$. Với $\{e_1, e_3\}$, cung vào đỉnh $3$ là $4 \to 3$, và còn lại $2 \to 4$.
:::

::: solution exr:shrp-ryser
Khai triển tích với một tập $S$ cố định: tích này là tổng của $\prod_i m_{i f(i)}$ theo tất cả các hàm $f \colon \{1, \dots, n\} \to S$. Đặt $P_f = \prod_i m_{i f(i)}$, và gọi $J$ là ảnh của $f$. Trong cả công thức, $P_f$ xuất hiện với mỗi $S \supseteq J$. Vậy hệ số của $P_f$ là
$$ \sum_{J \subseteq S \subseteq \{1, \dots, n\}} (-1)^{n - |S|} = \sum_{i=0}^{n - |J|} \binom{n - |J|}{i} (-1)^i , $$
trong đó $i = n - |S|$. Hệ số này là $1$ với $|J| = n$ và là $(1 - 1)^{n - |J|} = 0$ trong trường hợp còn lại. Các hàm $f$ có $|J| = n$ là các hoán vị, nên tổng là $\operatorname{perm} M$.
:::

::: solution exr:shrp-parity-oracle
Cho $f \in \mathrm{\#P}$ là hàm ứng với $A$. Với một từ $u$ và một bit $b$, đặt $h(u, 1) = f(u)$ và $h(u, 0) = f(u) + 1$. Vậy $h(u, b)$ là lẻ khi và chỉ khi $b$ là câu trả lời đúng cho câu hỏi “có phải $u \in A$ không?”, và $h \in \mathrm{\#P}$.

Giả sử một máy với lời sấm $A$ quyết định $B$ và đặt không quá $T$ câu hỏi, trong đó $T$ là một đa thức theo $|x|$. Với một từ $y$ và các bit $b_1, \dots, b_T$, ta chạy máy trên $\langle x, y \rangle$ và đưa bit $b_i$ làm câu trả lời cho câu hỏi thứ $i$. Gọi $u_1, \dots, u_{T'}$ là các câu hỏi của lần chạy này. Cho $w(y, b)$ là tích $\prod_{i \leq T'} h(u_i, b_i)$ nếu lần chạy chấp nhận và $b_i = 0$ với $i > T'$, và là $0$ trong trường hợp còn lại. Với $y$ cố định, có đúng một $b$ mà mọi câu trả lời đều đúng và $b_i = 0$ sau câu hỏi cuối cùng. Với mọi $b$ khác, số $w(y, b)$ là chẵn. Vậy $\sum_{y, b} w(y, b)$ có cùng tính chẵn lẻ với số các $y$ có $\langle x, y \rangle \in B$. Tổng này thuộc $\mathrm{\#P}$ theo @lem:shrp-closure.
:::

::: solution exr:shrp-two-sat
Hàm này thuộc $\mathrm{\#P}$. Cho $\Gamma$ là một đồ thị. Lấy một biến $x_v$ cho mỗi đỉnh và mệnh đề tuyển $\neg x_u \vee \neg x_v$ cho mỗi cạnh $uv$. Một phép gán thỏa mãn mọi mệnh đề tuyển khi và chỉ khi các đỉnh có $x_v = 1$ tạo thành một tập độc lập. Vậy phép quy dẫn này bảo toàn số nghiệm, và @exr:shrp-independent-sets cho tính khó. Một đồ thị không có cạnh cho công thức rỗng với các biến $x_v$, có $2^n$ phép gán thỏa mãn.
:::

::: solution exr:shrp-naive
(a) Mỗi số hạng có $2^{40}$ phép gán thỏa mãn, và có một phép gán thỏa mãn cả hai số hạng. Vậy $s = 2^{41} - 1 = 2\,199\,023\,255\,551$.

(b) Một lần lấy cho một phép gán tốt với xác suất $s \cdot 2^{-80} < 2^{-39}$. Theo cận hợp, một triệu lần lấy có ít nhất một phép gán tốt với xác suất nhỏ hơn $10^6 \cdot 2^{-39} \approx 1.8 \cdot 10^{-6}$.

(c) Cần $8 \cdot 2 \cdot 10^2 = 1600$ mẫu.
:::

::: solution exr:shrp-boxes
Hợp này gồm các hình lập phương đơn vị $[c_1, c_1 + 1] \times \dots \times [c_d, c_d + 1]$ với các số nguyên $c_j$, và thể tích của hợp là số $s$ các hình lập phương đó. Gọi $S_i$ là tập các hình lập phương đơn vị trong hộp thứ $i$. Số $|S_i| = \prod_j (b_j - a_j)$ có số chữ số không vượt quá một đa thức. Cặp thứ $z$ của tập $U$ gồm các cặp $(i, c)$ với $c \in S_i$ được tìm như trong chứng minh của @thm:shrp-karp-luby. Trừ dần các kích thước để tìm $i$, rồi chia cho $b_1 - a_1$, $b_2 - a_2$ và cứ thế tiếp tục. Các số dư là các số $c_j - a_j$. Mẫu là một lần trúng nếu không hộp nào đứng trước hộp $i$ chứa hình lập phương này. Phần còn lại của chứng minh giữ nguyên, với $8 m e^2$ mẫu.

Hợp có thể là một phần rất nhỏ của hộp lớn. Hai hộp $[0, 1]^d$ và $[1, 2]^d$ có tổng thể tích là $2$, còn hộp $[0, 2]^d$ bao quanh chúng có thể tích $2^d$.
:::

::: solution exr:shrp-sampling
Máy hỏi giá trị $s = \mathrm{\#SAT}(\varphi) \geq 1$. Gọi $2^L$ là lũy thừa nhỏ nhất của $2$ với $2^L \geq s$. Máy tung $L$ đồng xu và nhận được một số $z < 2^L$. Nếu $z \geq s$, máy thử lại, tổng cộng $k$ lần. Mỗi lần thử có $z < s$ với xác suất lớn hơn $\frac12$. Vậy cả $k$ lần thử đều thất bại với xác suất nhỏ hơn $2^{-k}$. Nếu $z < s$, thì $z$ có phân phối đều trên $\{0, \dots, s - 1\}$.

Bây giờ máy tìm phép gán thỏa mãn thứ $z$ theo thứ tự của các từ. Với $i = 1, \dots, n$, máy thêm vào $\varphi$ các mệnh đề tuyển có một literal để cố định $x_1, \dots, x_{i-1}$ ở các giá trị đã chọn và cố định $x_i$ ở $0$. Máy hỏi số đếm $c$ của công thức mới. Nếu $z < c$, máy chọn $x_i = 0$. Trong trường hợp còn lại, máy trừ $c$ khỏi $z$ và chọn $x_i = 1$. Các số $z$ khác nhau dẫn đến các phép gán khác nhau, và cả $s$ phép gán đều xuất hiện.
:::

::: solution exr:shrp-independent-sets
*Phần 1.* Một cặp ghép của đồ thị mới gồm một cặp ghép của $\Gamma$ có $i$ cạnh, và một lựa chọn cho mỗi đỉnh trong $n - i$ đỉnh của phía thứ nhất vẫn còn tự do. Lựa chọn này là một trong $k$ đỉnh kề mới, hoặc không chọn đỉnh nào. Vậy số cặp ghép là $\sum_{i=0}^{n} m_i (k+1)^{n-i}$.

*Phần 2.* Đây là một đa thức theo $k + 1$ có bậc không vượt quá $n$ với các hệ số $m_i$. Các giá trị của đa thức với $k = 0, \dots, n$ xác định đa thức. Một máy giải các phương trình tuyến tính cho các hệ số trong thời gian đa thức, và $m_n$ là số cặp ghép hoàn hảo. Theo @thm:shrp-zero-one, số tất cả các cặp ghép của một đồ thị hai phía là #P-khó.

*Phần 3.* Cho $\Gamma'$ là một đồ thị. Lấy một đồ thị mới có các đỉnh là các cạnh của $\Gamma'$, và nối hai đỉnh nếu hai cạnh tương ứng có chung một đỉnh. Các tập độc lập của đồ thị mới là các cặp ghép của $\Gamma'$. Vậy số tập độc lập là #P-khó. Hàm này thuộc $\mathrm{\#P}$, vì một chứng chỉ là một tập đỉnh.
:::

::: solution exr:shrp-mod-four
Ta tính với các số dư theo môđun $4$. Ta được phép đổi chỗ các hàng. Giả sử hai hàng của $M$ bằng nhau, chẳng hạn các hàng $1$ và $i$, với các phần tử $r_1, \dots, r_n$. Nếu ta phân loại các hoán vị theo hai cột mà hai hàng này dùng, thì mỗi cặp cột xuất hiện theo cả hai thứ tự. Vậy
$$ \operatorname{perm} M = 2 \sum_{j < k} r_j r_k \operatorname{perm} M_{jk} \equiv 2 \sum_{j < k} r_j r_k \det M_{jk} \pmod 4 , $$
trong đó $M_{jk}$ là $M$ sau khi bỏ hai hàng này và bỏ các cột $j$ và $k$. Bước cuối cùng dùng @exr:shrp-mod-two. Vậy với các ma trận có hai hàng bằng nhau, ta cần ít hơn $n^2$ định thức.

*Có một phần tử lẻ trong cột thứ nhất.* Chuyển phần tử này lên hàng $1$ và gọi nó là $u$. Với mỗi hàng $i$ khác, chọn $c$ có $m_{i1} + c u \equiv 0 \pmod 4$, và cộng $c$ lần hàng $1$ vào hàng $i$. Vĩnh thức là tuyến tính theo hàng $i$. Vậy vĩnh thức tăng thêm $c$ lần vĩnh thức của ma trận có hàng $1$ ở vị trí của hàng $i$, và ta biết số này. Sau $n - 1$ bước, cột thứ nhất là $u, 0, \dots, 0$. Khi đó vĩnh thức là $u$ nhân với vĩnh thức của một ma trận có $n - 1$ hàng, và ta tiếp tục với ma trận này.

*Mọi phần tử của cột thứ nhất đều chẵn.* Khai triển theo cột này. Vì $m_{i1}$ là chẵn, ta được phép thay các vĩnh thức của các ma trận nhỏ hơn bằng các định thức. Vậy $\operatorname{perm} M \equiv \sum_i m_{i1} \det M_{i1} \pmod 4$, và ta có kết quả.

Tổng cộng có ít hơn $n^2$ phép biến đổi hàng, với ít hơn $n^2$ định thức cho mỗi phép.
:::

::: solution exr:shrp-average
Cho $A$ có $n$ hàng.

*Một số nguyên tố.* Nếu $R$ có phân phối đều và độc lập với các đồng xu của $M$, thì như trong chứng minh của @thm:shrp-lipton, cả $n + 1$ giá trị đều đúng với xác suất ít nhất là $\frac34$. Một máy có các đồng xu cân đối nhận được các phần tử có phân phối gần đều của $\mathbb{F}_p$: máy đọc $L$ đồng xu như một số rồi lấy số dư theo môđun $p$. Khi đó xác suất của mỗi số dư khác $\frac1p$ một lượng nhỏ hơn $2^{-L}$. Vậy $n^2$ phần tử của $R$ cùng nhau làm thay đổi xác suất của một biến cố một lượng nhỏ hơn $n^2 p \, 2^{-L}$. Với $L = 5 \lceil \log (n+1) \rceil + 9$, lượng này nhỏ hơn $\frac1{12}$, vì $n^2 p \leq 32 n^4$. Vậy @eq:shrp-lipton cho $\operatorname{perm} A$ theo môđun $p$ với xác suất ít nhất là $\frac23$. Lặp lại việc này và lấy câu trả lời xuất hiện nhiều nhất. Theo @thm:hoeffding, sau $O(\log n + 1)$ lần chạy, xác suất sai không vượt quá $\frac{1}{3n}$.

*Đủ số nguyên tố.* Áp dụng @lem:spcx-primes với $16n^2$ thay cho $m$: có ít nhất $16n^2 / \log (32n^2) = 16n^2 / (5 + 2 \log n)$ số nguyên tố không vượt quá $32n^2$. Vì $2 \log n \leq 5(n - 1)$, số này ít nhất là $\frac{16}{5} n$. Trong các số nguyên tố đó, có không quá $n$ số không vượt quá $n + 1$. Vậy có ít nhất $n$ số nguyên tố $p_1, \dots, p_n$ lớn hơn $n + 1$, và ta tìm chúng bằng phép chia thử. Tích của chúng lớn hơn $n! \geq \operatorname{perm} A$.

*Ghép lại.* Máy tìm được $\operatorname{perm} A$ theo môđun mỗi $p_i$, với tổng xác suất sai không vượt quá $n \cdot \frac{1}{3n} = \frac13$. Định lý thặng dư Trung Hoa (@cor:pc-crt-many) cho $\operatorname{perm} A$.
:::

::: solution exr:shrp-third-level
Ta nói rằng $h$ *cô lập* $y \in T$ nếu $h(z) \neq h(y)$ với mọi $z \in T$ có $z \neq y$.

*Phần 1.* Cho $|T| \leq 2^{k-1}$. Với hai từ khác nhau, $h(y) = h(z)$ có xác suất $2^{-k}$, vì với mỗi phương trình, $a \cdot (y + z) = 0$ có xác suất $\frac12$. Vậy một $h$ ngẫu nhiên không cô lập $y$ với xác suất nhỏ hơn $2^{k-1} \cdot 2^{-k} = \frac12$, và $M$ danh sách độc lập đều không cô lập $y$ với xác suất nhỏ hơn $2^{-M}$. Có không quá $2^M$ từ trong $T$. Vậy với xác suất dương, mỗi từ có một danh sách cô lập từ đó.

Bây giờ giả sử $I(k)$ đúng. Các từ mà một danh sách $h$ cô lập có các giá trị $h(y)$ khác nhau, nên có không quá $2^k$ từ như vậy. Tất cả $M$ danh sách gộp lại cô lập không quá $M \cdot 2^k$ từ, và đó là mọi từ của $T$.

*Phần 2.* Mệnh đề $I(k)$ nói rằng: có $h_1, \dots, h_M$ sao cho với mọi $y, z_1, \dots, z_M$, có một $i$ mà điều kiện sau là sai: $y, z_i \in T$, $z_i \neq y$ và $h_i(z_i) = h_i(y)$. Một máy thử cả $M$ số $i$. Lấy $S$, $m$ và $p$ như trong chứng minh của @thm:shrp-stockmeyer, và $T = S^\ell$ với $M = m \ell$. Khi đó đây là những câu hỏi đặt cho một tập trong $\Sigma_2^p$.

Trước hết máy hỏi xem $S$ có rỗng không. Câu hỏi này có thể đặt cho cùng một tập đó: chữ cái đầu tiên cho biết máy hỏi câu nào trong hai câu hỏi. Sau đó máy tìm số $k^* \geq 0$ nhỏ nhất mà $I(k^*)$ đúng. Số này không vượt quá $M + 1$, và
$$ \tfrac14 \cdot 2^{k^*} < |T| \leq M \cdot 2^{k^*} . $$
Cận bên trái đúng với $k^* \geq 1$ vì $I(k^* - 1)$ sai, và đúng với $k^* = 0$ vì $|T| \geq 1$. Lấy $\ell = 16 m p^2$ và $u = mp$. Khi đó $\log M = \log (16 u^2) = 4 + 2 \log u \leq 4u$, nên $\frac{1}{\ell} \log M \leq \frac{4 m p}{16 m p^2} = \frac{1}{4p}$. Ngoài ra $\frac{2}{\ell} \leq \frac{1}{8p}$. Vậy $R = 2^{k^*/\ell}$ thỏa mãn $2^{-1/(4p)} |S| \leq R < 2^{1/(8p)} |S|$. Các cận này ít nhất cũng tốt như các cận của @eq:shrp-root, và phép làm tròn ở cuối chứng minh đó cho $F$.
:::

::: solution exr:shrp-lipton-half
Chọn $R$ và $Q$ theo phân phối đều. Với $t \in \{1, \dots, N\}$, đặt $A_t = A + tR + t^2 Q$ và $v_t = \beta(A_t)$. Vì $p > N$, các $t$ này là các phần tử khác nhau và khác $0$ của $\mathbb{F}_p$. Với $t \neq t'$, ánh xạ $(R, Q) \mapsto (A_t, A_{t'})$ là một song ánh, vì $t t'^2 - t' t^2 = t t' (t' - t) \neq 0$. Vậy mỗi $A_t$ có phân phối đều, và các $A_t$ độc lập từng đôi.

Gọi $X$ là số các $t$ có $v_t = \operatorname{perm} A_t$. Kỳ vọng của $X$ ít nhất là $(\frac12 + \varepsilon) N$, và phương sai của $X$ không vượt quá $\frac{N}{4}$ (@prop:indep-variance-pairwise). Vì $n + \frac12 \leq \frac{\varepsilon N}{2}$, biến cố $X < \frac{N}{2} + n + \frac12$ đòi hỏi một độ lệch lớn hơn $\frac{\varepsilon N}{2}$ so với kỳ vọng. Theo @thm:chebyshev-inequality, xác suất của biến cố này không vượt quá
$$ \frac{N/4}{\varepsilon^2 N^2 / 4} = \frac{1}{\varepsilon^2 N} \leq \frac13 . $$

Trong trường hợp còn lại, có không quá $\frac{N - (2n + 1)}{2}$ giá trị sai. Hàm $h(t) = \operatorname{perm} A_t$ là một đa thức có bậc không vượt quá $2n$. Theo @thm:bwd-welch với $N$ điểm và $k = 2n + 1$ hệ số, các phương trình tuyến tính trên $\mathbb{F}_p$ xác định $h$ từ các $v_t$. Câu trả lời là $h(0) = \operatorname{perm} A$.
:::

::: solution exr:shrp-compute
(a) Mỗi tích trong $n!$ tích là $1$ với xác suất $2^{-n}$. Vậy kỳ vọng là $n! \, 2^{-n}$. Với $n = 18$, kỳ vọng này vào khoảng $2.44 \cdot 10^{10}$.

(b) Vĩnh thức là $40\,661\,590\,272$. Số này bằng $1.66$ lần kỳ vọng.

(c) Định thức là $0$. Ta có $(19 - i) j \equiv - ij \pmod{19}$, nên đúng một trong hai phần tử $m_{ij}$ và $m_{19 - i, j}$ là $1$. Vậy với mỗi $i$, tổng của các hàng $i$ và $19 - i$ là hàng gồm toàn số một. Tổng của các hàng $1$ và $18$ bằng tổng của các hàng $2$ và $17$, nên các hàng phụ thuộc tuyến tính.
:::

::: solution exr:shrp-lean-ryser
Chứng minh đi theo lời giải của @exr:shrp-ryser. Bước `signs` là tổng theo các tập $S$ chứa ảnh của $f$, với $T$ là phần bù của $S$.

```lean
import Mathlib.LinearAlgebra.Matrix.Permanent
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Combinatorics.Enumerative.InclusionExclusion
import Mathlib.Data.Fintype.Perm

open Finset Equiv

theorem ryser {n : ℕ} {R : Type*} [CommRing R] (M : Matrix (Fin n) (Fin n) R) :
    M.permanent = ∑ S : Finset (Fin n), (-1) ^ #Sᶜ * ∏ i, ∑ j ∈ S, M i j := by
  classical
  have expand (S : Finset (Fin n)) : ∏ i, ∑ j ∈ S, M i j
      = ∑ f : Fin n → Fin n, if ∀ i, f i ∈ S then ∏ i, M i (f i) else 0 := by
    rw [prod_univ_sum, ← sum_filter]
    refine sum_congr ?_ fun _ _ => rfl
    ext f; simp [Fintype.mem_piFinset]
  have signs (f : Fin n → Fin n) :
      ∑ S : Finset (Fin n), (if ∀ i, f i ∈ S then (-1 : R) ^ #Sᶜ else 0)
        = if Function.Surjective f then 1 else 0 := by
    have h : ∑ S : Finset (Fin n), (if ∀ i, f i ∈ S then (-1 : R) ^ #Sᶜ else 0)
        = ∑ T ∈ (univ.image f)ᶜ.powerset, (-1 : R) ^ #T := by
      rw [← sum_filter]
      refine sum_nbij' (fun S => Sᶜ) (fun T => Tᶜ) ?_ ?_ ?_ ?_ ?_
      · intro S hS
        simp only [mem_filter, mem_univ, true_and] at hS
        simp only [mem_powerset]
        intro j hj
        simp only [mem_compl, mem_image, mem_univ, true_and, not_exists] at hj ⊢
        exact fun i hi => hj (hi ▸ hS i)
      · intro T hT
        simp only [mem_powerset] at hT
        simp only [mem_filter, mem_univ, true_and, mem_compl]
        intro i hi
        simpa using hT hi
      · simp
      · simp
      · simp
    have z := sum_powerset_neg_one_pow_card (x := (univ.image f)ᶜ)
    rw [h]
    have z' := congrArg (Int.cast : ℤ → R) z
    push_cast at z'
    rw [z']
    congr 1
    rw [eq_iff_iff, compl_eq_empty_iff]
    exact image_univ_eq_univ
  simp_rw [expand, mul_sum]
  rw [sum_comm]
  have pull (f : Fin n → Fin n) :
      ∑ S : Finset (Fin n), (-1 : R) ^ #Sᶜ * (if ∀ i, f i ∈ S then ∏ i, M i (f i) else 0)
        = if Function.Surjective f then ∏ i, M i (f i) else 0 := by
    have := congrArg (· * ∏ i, M i (f i)) (signs f)
    simp only [sum_mul, ite_mul, zero_mul, one_mul] at this
    rw [← this]
    refine sum_congr rfl fun S _ => ?_
    split_ifs <;> simp
  simp_rw [pull]
  rw [← sum_filter, ← Matrix.permanent_transpose, Matrix.permanent]
  symm
  refine sum_bij' (fun f hf => Equiv.ofBijective f
      (Finite.surjective_iff_bijective.1 (mem_filter.1 hf).2)) (fun σ _ => ⇑σ) ?_ ?_ ?_ ?_ ?_
  · simp
  · intro σ _
    simpa using σ.surjective
  · intro f _; rfl
  · intro σ _; ext; rfl
  · intro f _; simp [Matrix.transpose_apply]
```

Trong định nghĩa của `Matrix.permanent`, các tích là $\prod_i m_{\sigma(i) i}$, nên chứng minh dùng tính chất sau: một ma trận và chuyển vị của ma trận đó có cùng vĩnh thức.
:::
