---
title: "Lời giải"
source: content/D7-extremal-combinatorics/07-sunflowers/solutions.md
source_hash: "c4d309b3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sunf-opening
1. Các cạnh $12$, $15$, $13$ có chung điểm 1 và không có điểm chung nào khác. Các cạnh $13$, $23$, $34$ với điểm chung 3 là một câu trả lời khác.
2. Các tập $\{1, 2\}$, $\{1, 3\}$ và $\{1\}$ có mọi giao từng đôi là $\{1\}$. Tập $\{1\}$ chính là lõi, với một cánh hoa rỗng. Tập rỗng rời với mọi tập, nên một cánh hoa rỗng là được phép.
3. Nếu ba tập mới có các giao từng đôi cùng bằng $K$, thì các thành viên cũ có các giao từng đôi là $K \cup \{x\}$. Các tập mới phân biệt và có $w - 1$ điểm, nên có không quá $f_3(w - 1)$ tập như vậy.
:::

::: answer chk:sunf-lower
1. Cách tốt nhất để viết 5 là $2 + 3$, với $6 \cdot 20 = 120$ thành viên. Các cách khác cho nhiều nhất $2 \cdot 2 \cdot 20 = 80$.
2. Nếu hai thành viên của một bản sao rời nhau, thì lõi có thể rỗng, và các thành viên khác của hoa hướng dương có thể nằm trong các bản sao khác. Cho $r = 3$ và $\mathcal{F} = \{12, 34\}$. Họ này chỉ có hai thành viên, nên không chứa hoa hướng dương có ba cánh hoa. Hai bản sao là bốn cặp đôi một rời nhau, và ba cặp trong số đó tạo thành một hoa hướng dương.
3. Có, vì ngay các phần nằm trong tam giác thứ nhất đã có giao khác rỗng. Tích có $9$ thành viên, và hai bản sao của nó có 18 thành viên. Số này nhỏ hơn 36 của @ex:sunf-thirty-six.
:::

::: answer chk:sunf-spread
1. Một điểm nằm trong 9 trên 45 cặp, tức là một tỉ phần $\frac 15$. Một cặp nằm trong một thành viên, tức là một tỉ phần $\frac{1}{45} \le \frac{1}{25}$. Các tập lớn hơn không nằm trong thành viên nào. Vậy họ này là $\tau$-trải khi và chỉ khi $\tau \ge \frac 15$.
2. Với $\kappa = 1$, tập $S$ phải nằm trong cả 9 thành viên. Không có điểm nào như vậy, nên $S = \emptyset$. Họ liên kết là chính họ đó, và nó là 1-trải như mọi họ.
3. Trong Bước 2, cần có $\emptyset \notin \mathcal{U}$ để dùng @eq:sunf-fknp. Trong Bước 4, các thành viên nằm trong các phần rời nhau là phân biệt vì chúng khác rỗng.
:::

::: answer chk:sunf-history
1. Ta có $b_3(2047) = 96 \cdot 11 = 1056$ và $b_3(2048) = 96 \cdot 12 = 1152$. Cận thay đổi từ $1056^{2047}$ thành $1152^{2048}$, tức là được nhân với $1152 \cdot (\frac{12}{11})^{2047}$, khoảng $10^{80}$.
2. Số $(w!)^{1/w}$ là trung bình nhân của $1, \dots, w$. Số tiếp theo $w + 1$ lớn hơn trung bình này, nên trung bình mới lớn hơn.
3. Với $w = 100$, ta có $b_3 = 672 > 2^9$, nên cận mới lớn hơn $2^{900}$, và nó không nói gì. Nhưng $a_3(100) = 75.99 < 2^7$, nên cận của Erdős và Rado nhỏ hơn $2^{700}$, và nó cho một hoa hướng dương.
:::

::: answer chk:sunf-delta-systems
1. Ta có $S = 3! \cdot 3^3 = 162$, nên $n_0(3, 2) = 2 + 1 + 1 \cdot 162 = 165$.
2. Ví dụ, các cặp $\{1, 2\}$, $\{1, 3\}$, $\{1, 4\}$ tạo thành một hoa hướng dương có $k + 1 = 3$ cánh hoa và lõi $\{1\}$. Ta thay chúng bằng $\{1\}$. Từ đây trở đi, cơ sở chứa $\{1\}$, một tập có $t = 1$ điểm, nên chứng minh kết thúc ở Bước 2. (Các hoa hướng dương về sau có thể chứa $\{1\}$ như một thành viên có cánh hoa rỗng, và khi đó $\{1\}$ lại được đưa vào với vai trò là lõi.)
3. Trong Bước 1, @lem:sunf-kernel cần $\lvert C \rvert < k + 1$. Trong Bước 3, tổng theo $j$ dừng ở $k$.
:::

::: answer chk:sunf-cube
1. Họ $\emptyset$, $\{1\}$, $\{1, 2\}$ có các giao từng đôi là $\emptyset$, $\emptyset$ và $\{1\}$. Cả bốn tập con thì chứa $\emptyset$, $\{1\}$, $\{2\}$, và ba tập này tạo thành một hoa hướng dương có lõi $\emptyset$.
2. Ta có $c = \frac{1}{60}$, nên cận là $4 \cdot 2^{59n/60}$. Nó nhỏ hơn $2^n$ nếu $\frac{n}{60} > 2$, tức là với $n > 120$.
3. Bước 1. Với một tập $S$ có $a - w$ điểm, các tập $A \setminus S$ có $w$ điểm chỉ vì mọi $A \in \mathcal{F}_a$ đều có $a$ điểm.
:::

::: answer chk:sunf-entropy
1. Ta có $H(X) = \log_2 6 = 2.585$ và $H(Y) = 1$. Khi biết $Y$, ba giá trị có cùng xác suất, nên $H(X \mid Y) = \log_2 3 = 1.585$. Quy tắc dây chuyền cho $(X, Y)$ đúng, vì $X$ xác định $Y$ và $H(X, Y) = H(X)$.
2. Mọi entropy $H(X \mid Y = y)$ phải bằng 0. Theo quy tắc 1, điều này có nghĩa là $X$ là hằng số khi biết $Y = y$, với mỗi $y$ có xác suất dương. Vậy $X$ là một hàm của $Y$, nếu không kể một biến cố có xác suất 0.
3. Theo @prop:sunf-entropy-count, $h(p_1) + \dots + h(p_n) \ge \frac n2$. Vậy $h(p_i) \ge \frac 12$ với $i$ nào đó. Vì $h$ tăng trên $[0, \frac 12]$ và $h(0.11) < 0.5$, ta có $p_i > 0.11$.
:::

::: answer chk:sunf-union-closed
1. Có. Hợp duy nhất của hai thành viên phân biệt là $\{1, 2, 3, 4\}$. Mỗi điểm nằm trong hai trên ba thành viên, nên mọi tần số đều là $\frac 23$.
2. Chỉ ở cuối, để có $H(U) \le \log_2 \lvert \mathcal{F} \rvert$. Mọi giá trị của $U = A \cup B$ phải là thành viên của $\mathcal{F}$.
3. Nếu có một thành viên khác rỗng thì $p \ge \psi$, và như vậy mọi điểm có tần số ít nhất là $\psi$. Với $\mathcal{F} = \{\emptyset\}$, không có điểm nào trong các thành viên, và $p = 0$.
:::

::: answer chk:sunf-computing
1. Bước 2 lấy $12$. Các cặp khác $13$, $14$ và $25$ đều giao với nó. Vậy $U = \{1, 2\}$. Điểm 1 nằm trong ba thành viên và điểm 2 nằm trong hai thành viên, nên $x = 1$. Họ liên kết $\{2\}$, $\{3\}$, $\{4\}$ có ba thành viên rời nhau, và kết quả là $12$, $13$, $14$.
2. Chương trình còn đếm mọi họ lớn nhất. Nếu hai số bằng nhau, nhánh đó có thể chứa một họ khác có cùng kích thước.
3. Có $2^8 - 1 = 255$ cách chọn một hay nhiều tập trong 8 tập. Với $p = 0.5$, một điểm không nằm trong hợp của $j$ tập trong số đó với xác suất $2^{-j}$. Vậy phần lớn các hợp của nhiều tập bằng $[12]$ hoặc chỉ thiếu một hay hai điểm, và nhiều hợp trong số 255 hợp bằng nhau.
:::

## Bài tập

::: solution exr:sunf-eight-triples
Điểm 2 nằm trong các thành viên $124$, $236$, $257$, $237$. Các điểm còn lại của chúng là $14$, $36$, $57$, $37$, và ba cặp đầu rời nhau. Vậy $124$, $236$, $257$ là một hoa hướng dương có lõi $\{2\}$.

Điểm 3 nằm trong $135$, $236$, $346$, $237$ với các điểm còn lại $15$, $26$, $46$, $27$. Ở đây $15$, $46$, $27$ rời nhau, nên $135$, $346$, $237$ là một hoa hướng dương có lõi $\{3\}$. Đề bài nói rằng chỉ có hai hoa hướng dương, nên đây là tất cả.
:::

::: solution exr:sunf-two-petals
1. Cận trên là $w! \cdot 1^w = w!$, và họ khối có $1^w = 1$ thành viên. Giá trị thật là $f_2(w) = 1$, nên ở đây cận dưới là chính xác.
2. Một. Hai tập phân biệt có kích thước bất kỳ chỉ có một giao, nên chúng tạo thành một hoa hướng dương có hai cánh hoa.
3. Chọn lõi theo $\binom nk$ cách, rồi chọn hai cánh hoa rời nhau, mỗi cánh có $w - k$ điểm, không kể thứ tự. Số cần tìm là $\frac 12 \binom nk \binom{n-k}{w-k} \binom{n-w}{w-k}$. Điều kiện $n \ge 2w - k$ nói rằng có đủ chỗ cho cả hai cánh hoa.
:::

::: solution exr:sunf-four-values
Cả bốn giá trị có cùng xác suất, nên $H(A) = \log_2 4 = 2$.

Ta có $\mathbb{P}(A_1 = 1) = \frac 34$, nên $H(A_1) = h(\frac 34) = 0.811$. Nếu $A_1 = 0$ thì $A_2 = 0$. Nếu $A_1 = 1$ thì $A_2 = 1$ với xác suất $\frac 23$. Vậy $H(A_2 \mid A_1) = \frac 34 h(\frac 23) = 0.689$. Nếu $A_2 = 1$, điều này có xác suất $\frac 12$, thì $A_3$ là một đồng xu cân đối. Nếu $A_2 = 0$ thì $A_3 = 0$. Vậy $H(A_3 \mid A_1, A_2) = \frac 12$. Tổng là $0.811 + 0.689 + 0.5 = 2.000$.

Số $H(A_2) = h(\frac 12) = 1$ lớn hơn $H(A_2 \mid A_1)$, như quy tắc 3 nói.
:::

::: solution exr:sunf-one-or-two
Nếu $A$ chứa 1 hoặc 2 thì $A \cup B$ cũng vậy. Vậy họ này đóng với phép hợp. Một tập con của $[n]$ không phải là thành viên khi và chỉ khi nó không chứa 1 và cũng không chứa 2. Vậy có $2^n - 2^{n-2} = 3 \cdot 2^{n-2}$ thành viên. Điểm 1 nằm trong $2^{n-1}$ tập con, và tất cả các tập này đều là thành viên. Tần số của nó là $\frac{2^{n-1}}{3 \cdot 2^{n-2}} = \frac 23$, và điểm 2 cũng như vậy. Một điểm $i \ge 3$ nằm trong một nửa số tập con thuộc mỗi loại, nên nằm trong $3 \cdot 2^{n-3}$ thành viên, và tần số của nó là $\frac 12$.
:::

::: solution exr:sunf-pairs-four
Ta xem một họ các cặp như một đồ thị. Họ này không chứa hoa hướng dương có bốn cánh hoa khi và chỉ khi không có bốn cạnh nào chung một đỉnh và không có bốn cạnh nào đôi một rời nhau.

1. Lấy một chu trình có các đỉnh $1, \dots, 7$ theo thứ tự này và thêm ba cạnh $15$, $26$, $37$. Các bậc đều là 3, trừ đỉnh 4 có bậc 2. Vậy có $\frac{6 \cdot 3 + 2}{2} = 10$ cạnh. Bốn cạnh rời nhau sẽ cần 8 đỉnh. Với họ thứ hai, lấy một đồ thị đầy đủ trên bốn đỉnh và đặt một đỉnh mới vào giữa một cạnh. Đồ thị này có 5 đỉnh, 7 cạnh và bậc lớn nhất là 3. Thêm một tam giác rời với nó. Có không quá $2 + 1 = 3$ cạnh rời nhau, và có 10 cạnh.
2. Gọi $\nu \le 3$ là số lớn nhất các cạnh đôi một rời nhau, và cho $S$ là một tập mà tại đó giá trị nhỏ nhất trong @thm:gmat-tutte-berge đạt được. Gọi các thành phần của $G - S$ là $C_1, \dots, C_q$, và đặt $s_i = \lfloor \frac{\lvert C_i \rvert}{2} \rfloor$. Số đỉnh là $\lvert S \rvert + \sum \lvert C_i \rvert$, và $\lvert C_i \rvert = 2s_i$ hoặc $2s_i + 1$, trong đó $2 s_i + 1$ xảy ra đúng với các thành phần lẻ. Vậy công thức nói rằng
$$ \nu = \lvert S \rvert + s_1 + \dots + s_q . $$
Có không quá $3 \lvert S \rvert$ cạnh chạm vào $S$. Một thành phần có $s_i = 0$ không có cạnh nào. Với $s_i = 1$, nó có không quá 3 đỉnh và 3 cạnh. Với $s_i = 2$, nó có không quá 5 đỉnh, nên có không quá $\lfloor \frac{15}{2} \rfloor = 7$ cạnh. Với $s_i = 3$, nó có không quá 7 đỉnh và không quá $\lfloor \frac{21}{2} \rfloor = 10$ cạnh. Nếu có một $s_i = 3$, thì $S$ rỗng và mọi $s_j$ khác bằng 0, và có không quá 10 cạnh. Nếu có một $s_i = 2$, thì phần còn lại của tổng không quá 1 và cho không quá 3 cạnh, nên có không quá $7 + 3 = 10$ cạnh. Trong các trường hợp còn lại, có không quá $3 \nu \le 9$ cạnh.
:::

::: solution exr:sunf-disjoint-spread
1. Một tập khác rỗng $T$ nằm trong không quá một thành viên, và nó nằm trong một thành viên khi và chỉ khi nó là tập con của một thành viên. Vậy điều kiện là $\frac 1m \le \tau^j$ với $j = 1, \dots, w$. Nếu $\tau \le 1$, điều kiện mạnh nhất là điều kiện ứng với $j = w$. Vậy $\tau$ nhỏ nhất là $m^{-1/w}$.
2. Chọn lần lượt các thành viên đôi một rời nhau của $\mathcal{H}$ chừng nào còn có thể, và giả sử việc này kết thúc với $s \le r - 1$ thành viên. Hợp $U$ của chúng có không quá $(r-1)w$ điểm, và mỗi thành viên của $\mathcal{H}$ giao với $U$. Nhưng mỗi điểm nằm trong một tỉ phần không quá $\frac 1\kappa$ các thành viên. Vậy tỉ phần các thành viên giao với $U$ không quá $\frac{(r-1)w}{\kappa} < 1$, mâu thuẫn.
3. Giả sử một họ $w$-đều có nhiều hơn $((r-1)w)^w$ thành viên. Ta có thể coi họ này là hữu hạn. Vì đây là bất đẳng thức ngặt, họ này cũng có nhiều hơn $\kappa^w$ thành viên với một $\kappa > (r-1)w$ nào đó. Theo @lem:sunf-spread-link, nó có một họ liên kết $\frac 1\kappa$-trải $\mathcal{F}_S$ gồm các tập có kích thước $w' = w - \lvert S \rvert \ge 1$. Vì $\kappa > (r-1)w \ge (r-1)w'$, phần 2 cho $r$ thành viên rời nhau của họ liên kết. Khi thêm $S$, chúng tạo thành một hoa hướng dương. Cận $(r-1)^w w^w$ lớn hơn $(r-1)^w w!$ một số lần nhỏ hơn $e^w$. Lý do là các họ liên kết của một điểm có các tập nhỏ hơn, và chứng minh của Erdős và Rado dùng điều này.
:::

::: solution exr:sunf-threshold-two
1. Với $r = 2$, các căn là $a_2(w) = (w!)^{1/w} > \frac we$ và $b_2(w) = 64 (\lfloor \log_2 w \rfloor + 1)$. Với $1024 \le w \le 2047$, ta có $b_2(w) = 704$, và $\frac we > 704$ với $w \ge 1914$, vì $704 e = 1913.6\ldots$ Với $2048 \le w \le 4095$, ta có $b_2(w) = 768$, và $768 e = 2087.6\ldots$ Vậy trong khoảng này cận mới nhỏ hơn với $w \ge 2088$. Với $2^j \le w < 2^{j+1}$ và $j \ge 12$, ta có
$$ \frac{a_2(w)}{b_2(w)} > \frac{2^j}{64 \, e \, (j + 1)} \ge \frac{4096}{64 \cdot 13 \, e} > 1.8 , $$
vì $\frac{2^j}{j+1}$ tăng theo $j$.
2. Hàm `Crossings(2, 4096)` cho 1909, 2048 và 2083. Vậy cận mới nhỏ hơn với $1909 \le w \le 2047$ và với $w \ge 2083$.
3. Ta có $f_2(w) = 1$ với mọi $w$. Cả hai cận đều xa giá trị thật. Việc một cận trên tốt hơn một cận khác không nói gì về việc nó gần giá trị thật đến đâu.
:::

::: solution exr:sunf-lower-twelve
1. Các khối cho $2^{12} = 4096$ tập. Sáu thừa số, mỗi thừa số có 6 cặp, cho $6^6 = 46656$, và bốn thừa số, mỗi thừa số có 20 bộ ba, cho $20^4 = 160000$. Cận trên là $12! \cdot 2^{12} = 1.96 \cdot 10^{12}$.
2. Viết $w = 3q + s$ với $s \in \{0, 1, 2\}$. Theo @eq:sunf-product, $f_3(w) \ge 20^q f_3(s) = 20^{w/3} \cdot \frac{f_3(s)}{20^{s/3}}$. Thừa số cuối bằng 1 với $s = 0$, bằng $\frac{2}{2.7144\ldots} = 0.736\ldots$ với $s = 1$, và bằng $\frac{6}{7.368\ldots} = 0.814\ldots$ với $s = 2$.
3. Với $w$ chẵn, ta được $f_4(w) \ge 10^{w/2} = (\sqrt{10})^w$, và $\sqrt{10} = 3.162\ldots > 3$.
:::

::: solution exr:sunf-small-member
1. Ánh xạ $A \mapsto A \cup \{a\}$ đưa các thành viên không chứa $a$ đến các thành viên chứa $a$, và nó là đơn ánh trên các thành viên loại đầu. Vậy ít nhất một nửa số thành viên chứa $a$.
2. Gọi $N_0$, $N_a$, $N_b$, $N_{ab}$ là số các thành viên $A$ mà $A \cap \{a, b\}$ lần lượt là $\emptyset$, $\{a\}$, $\{b\}$, $\{a, b\}$. Ánh xạ $A \mapsto A \cup \{a, b\}$ là một đơn ánh từ các thành viên loại đầu vào các thành viên loại cuối, nên $N_0 \le N_{ab}$. Số thành viên chứa $a$ cộng với số thành viên chứa $b$ là
$$ (N_a + N_{ab}) + (N_b + N_{ab}) \ge N_a + N_b + N_{ab} + N_0 = \lvert \mathcal{F} \rvert . $$
Vậy một trong hai số này ít nhất là $\frac 12 \lvert \mathcal{F} \rvert$.
:::

::: solution exr:sunf-union-entropy
Các biến $A_1, \dots, A_n$ độc lập. Theo quy tắc dây chuyền và trường hợp đẳng thức của quy tắc 3, $H(A) = n \, h(p)$. Một điểm không nằm trong $A \cup B$ với xác suất $(1-p)^2$, độc lập đối với các điểm khác nhau. Vậy $H(A \cup B) = n \, h((1-p)^2)$.

Hàm $h$ đối xứng qua $\frac 12$ và tăng trên $[0, \frac 12]$. Vậy $h(u) > h(p)$ khi và chỉ khi $u$ nằm thực sự giữa $p$ và $1 - p$. Đặt $u = (1-p)^2$. Khi đó $u < 1 - p$. Nếu $p \ge \frac 12$ thì $u < 1 - p \le p$, và điều kiện không đúng. Nếu $p < \frac 12$, điều kiện là $(1-p)^2 > p$, tức là $p^2 - 3p + 1 > 0$. Không điểm nhỏ hơn của đa thức này là $\frac{3 - \sqrt 5}{2} = \psi$, và không điểm lớn hơn thì lớn hơn 1. Vậy với $0 < p < 1$, điều kiện là $p < \psi$. Vì $\psi < \frac 12$, kết quả đúng trong cả hai trường hợp.
:::

::: solution exr:sunf-small-n
Hình sao của một tập $(k-1)$ phần tử $D$ có $n - k + 1$ thành viên. Lấy một tập cố định có $k + 1$ điểm. Họ gồm tất cả các tập con $k$ phần tử của nó có $k + 1$ thành viên, và hai thành viên bất kỳ có chung $k - 1$ điểm. Vậy cả hai số đều xảy ra.

Cho $\mathcal{F}$ là một họ $(k-1)$-giao nhau không nằm trong một hình sao. Khi đó nó có hai thành viên phân biệt $A$ và $B$. Đặt $D = A \cap B$, một tập có $k - 1$ điểm, và viết $A = D \cup \{a\}$, $B = D \cup \{b\}$. Cho $C$ là một thành viên không chứa $D$. Nó thiếu một điểm $z \in D$. Vì $\lvert C \cap A \rvert \ge k - 1$, tập $C$ chứa mọi điểm khác của $A$, và cũng chứa mọi điểm khác của $B$. Vậy $C = (D \setminus \{z\}) \cup \{a, b\}$, và đây là một tập con của tập $(k+1)$ phần tử $A \cup B$.

Có ít nhất một thành viên $C$ như vậy. Bây giờ cho $E$ là một thành viên chứa $D$, $E = D \cup \{e\}$. Khi đó $E \cap C$ có ít nhất $k - 1$ điểm. Tập $D \cap C$ chỉ có $k - 2$ điểm, nên $e \in C$, và $e \in \{a, b\}$. Vậy $E$ là $A$ hoặc $B$. Do đó mọi thành viên nằm trong $A \cup B$, và có không quá $k + 1$ thành viên.

Hình sao không phải là họ lớn nhất khi và chỉ khi $n - k + 1 < k + 1$, tức là với $n < 2k$. Điều này phù hợp với số $(t+1)(k-t+1) = 2k$ khi $t = k - 1$.
:::

::: solution exr:sunf-intersections
Cho $\mathcal{F} = \{[n] \setminus A : A \in \mathcal{G}\}$ là họ các phần bù. Phần bù của $A \cap B$ là hợp của các phần bù. Vậy $\mathcal{F}$ đóng với phép hợp khi và chỉ khi $\mathcal{G}$ đóng với phép giao. Hai họ có cùng kích thước, và $\mathcal{F}$ có một thành viên khác rỗng khi và chỉ khi $\mathcal{G}$ có một thành viên khác $[n]$. Một điểm có tần số $p$ trong $\mathcal{F}$ thì có tần số $1 - p$ trong $\mathcal{G}$.

1. Theo @thm:sunf-gilmer, có một điểm có tần số ít nhất là $\psi$ trong $\mathcal{F}$. Tần số của nó trong $\mathcal{G}$ không quá $1 - \psi = 0.61803\ldots < 0.6181$.
2. Giả thuyết là như sau. Cho một họ các tập con của $[n]$ đóng với phép giao và có một thành viên khác $[n]$. Khi đó có một điểm của $[n]$ nằm trong không quá một nửa số thành viên. Theo đoạn đầu, đây là giả thuyết của Frankl cho các họ gồm các tập con của $[n]$. Mỗi họ hữu hạn đóng với phép hợp và gồm các tập hữu hạn trở thành một họ như vậy nếu ta đặt tên cho các điểm của hợp của nó là $1, \dots, n$.
:::

::: solution exr:sunf-equality
Nếu $x = 0$ hoặc $y = 0$ thì cả hai vế bằng 0, nên có đẳng thức. Cho $x, y > 0$, $x = e^{-s}$, $y = e^{-t}$ và $u = \frac{s+t}{2}$. Chứng minh của bổ đề có hai bước, $f(2u) \ge \varphi f(u)$ và $f(u) \ge \frac 12 (f(s) + f(t))$. Đẳng thức trong bổ đề xảy ra khi và chỉ khi cả hai bước là đẳng thức.

Bước thứ nhất là một đẳng thức khi và chỉ khi $e^{-u}$ bằng $\lambda$ hoặc 1, theo @lem:sunf-entropy-inequality. Trong bước thứ hai, $f$ lõm ngặt, vì số hạng $-\frac 12 e^{-t}$ trong chuỗi lõm ngặt và mọi số hạng khác đều lõm. Vậy đẳng thức xảy ra khi và chỉ khi $s = t$, tức là $x = y$. Khi đó $x = y = e^{-u}$. Vậy các cặp cần tìm là mọi cặp $(x, y)$ có $xy = 0$, cùng với hai cặp $(\lambda, \lambda)$ và $(1, 1)$.
:::

::: solution exr:sunf-log-frequency
Gọi $N$ là số thành viên khác rỗng, nên $N \ge m - 1 \ge 1$. Hợp của mọi thành viên là một tập hữu hạn giao với mỗi thành viên khác rỗng. Vậy có một tập nhỏ nhất $T$ có tính chất này. Cho $t \in T$. Vì $T \setminus \{t\}$ bỏ sót ít nhất một thành viên khác rỗng, có một thành viên $A_t$ với $A_t \cap T = \{t\}$. Với mỗi tập khác rỗng $R \subseteq T$, hợp của các tập $A_t$ với $t \in R$ là một thành viên của $\mathcal{F}$, và giao của nó với $T$ đúng bằng $R$. Vậy có ít nhất $2^{\lvert T \rvert} - 1$ thành viên khác rỗng, và $\lvert T \rvert \le \log_2(N + 1)$.

Mỗi thành viên khác rỗng chứa một điểm của $T$. Vậy có một điểm của $T$ nằm trong ít nhất $\frac{N}{\lvert T \rvert} \ge \frac{N}{\log_2(N+1)}$ thành viên. Hàm $\frac{z}{\log_2(z+1)}$ tăng với $z > 0$, vì $\log_2(z + 1)$ lõm và bằng 0 tại $z = 0$. Với $N \ge m - 1$, ta được cận $\frac{m-1}{\log_2 m}$.
:::

::: solution exr:sunf-kernel-size
Với một tập $S \subseteq [n]$, gọi $d(S)$ là số thành viên chứa $S$. Cho $\lvert S \rvert = i \le l$ và $d(S) > 0$. Họ liên kết $\mathcal{F}_S$ không có $r$ thành viên đôi một rời nhau. Thật vậy, các thành viên đó sẽ phân biệt, vì $k - i \ge 1$, và khi thêm $S$, chúng sẽ là một hoa hướng dương có lõi $S$, mà lõi này có không quá $l$ điểm. Chọn các thành viên đôi một rời nhau của họ liên kết chừng nào còn có thể. Có không quá $r - 1$ thành viên được chọn, và hợp $U$ của chúng có không quá $(r-1)(k-i)$ điểm. Mỗi thành viên của họ liên kết giao với $U$. Vậy
$$ d(S) \le \sum_{x \in U} d(S \cup \{x\}) \le (r-1)(k-i) \, \max_{x \notin S} d(S \cup \{x\}) . $$
Bắt đầu với $S = \emptyset$ và dùng điều này với $i = 0, 1, \dots, l$. Khi đó
$$ \lvert \mathcal{F} \rvert = d(\emptyset) \le (r-1)^{l+1} \, k(k-1) \cdots (k-l) \, \max_{\lvert S \rvert = l+1} d(S) . $$
Một tập có $l + 1$ điểm nằm trong $\binom{n-l-1}{k-l-1}$ tập $k$ phần tử, và $k (k-1) \cdots (k-l) = \frac{k!}{(k-l-1)!}$.

Để có ví dụ, lấy mọi tập $k$ phần tử chứa một tập cố định có $l + 1$ điểm. Mọi giao từng đôi có ít nhất $l + 1$ điểm, nên không có hoa hướng dương nào có lõi nhỏ hơn. Họ này có $\binom{n-l-1}{k-l-1}$ thành viên, và số này có cấp $n^{k-l-1}$ với $k$ và $l$ cố định.
:::

::: solution exr:sunf-infinite
1. Ta quy nạp theo $w$. Nếu họ chứa vô hạn thành viên đôi một rời nhau, thì chúng là một hoa hướng dương vô hạn có lõi rỗng. Với $w = 1$ thì luôn như vậy. Nếu không, chọn lần lượt các thành viên đôi một rời nhau. Việc này dừng sau hữu hạn bước với một hợp hữu hạn $U$, và mỗi thành viên giao với $U$. (Nếu nó không bao giờ dừng thì sẽ có vô hạn thành viên rời nhau.) Vì $U$ hữu hạn và họ vô hạn, có một điểm $x \in U$ nằm trong vô hạn thành viên. Họ liên kết của $\{x\}$ là một họ vô hạn gồm các tập $(w-1)$ phần tử. Theo giả thiết quy nạp, nó chứa một hoa hướng dương vô hạn, và ta thêm $x$ vào mỗi thành viên của hoa hướng dương này.
2. Lấy các tập $[k] = \{1, \dots, k\}$ với $k \ge 1$. Với $i < j < l$, ta có $[i] \cap [j] = [i]$ và $[j] \cap [l] = [j]$, và hai giao này khác nhau. Vậy không có ba thành viên nào tạo thành một hoa hướng dương.
:::

::: solution exr:sunf-nearly-closed
Ta viết $\rho = \frac mn$. Với $n$ lớn, ta có $\psi + n^{-1/3} \le \rho \le \psi + 2n^{-1/3} < \frac 12$.

1. Cho $Z$ là biến nhị thức với các tham số $n$ và $\rho$. Thương $\frac{\mathbb{P}(Z = a+1)}{\mathbb{P}(Z = a)} = \frac{(n-a) \rho}{(a+1)(1-\rho)}$ ít nhất là 1 khi và chỉ khi $a + 1 \le (n+1) \rho = m + \rho$, tức là với $a \le m - 1$. Vậy $m$ là giá trị có xác suất lớn nhất trong $n + 1$ giá trị, và
$$ \frac{1}{n+1} \le \mathbb{P}(Z = m) = \binom nm \rho^m (1-\rho)^{n-m} = \binom nm 2^{-h(\rho) n} . $$
2. Phần bù của các thành viên của $\mathcal{F}_2$ có không quá $\psi n$ điểm. Theo @ex:sunf-binomial-sum, $\lvert \mathcal{F}_2 \rvert \le 2^{h(\psi) n}$. Cho $\gamma$ là một số với $\psi < \gamma < \frac 12$. Hàm $h$ lõm và tăng trên $[\psi, \gamma]$, nên $h(\rho) - h(\psi) \ge h'(\gamma) (\rho - \psi) \ge h'(\gamma) \, n^{-1/3}$ với mọi $n$ đủ lớn, trong đó $h'(\gamma) > 0$. Cùng với phần 1, ta được
$$ \frac{\lvert \mathcal{F}_2 \rvert}{\lvert \mathcal{F}_1 \rvert} \le (n+1) \, 2^{-h'(\gamma) \, n^{2/3}} \to 0 . $$
3. Theo phần 2, xác suất để $A$ và $B$ đều nằm trong $\mathcal{F}_1$ tiến đến 1. Vậy cho $A$ và $B$ là các tập $m$ phần tử ngẫu nhiên độc lập, có phân phối đều. Khi đó $\lvert A \cap B \rvert$ là tổng của $n$ biến chỉ thị, mỗi điểm một biến, và mỗi biến có kỳ vọng $\rho^2$. Với hai điểm khác nhau, tích của hai biến chỉ thị có kỳ vọng $\big( \frac{m(m-1)}{n(n-1)} \big)^2 \le \rho^4$, nên mọi hiệp phương sai không quá 0. Vậy phương sai của $\lvert A \cap B \rvert$, và của $\lvert A \cup B \rvert = 2m - \lvert A \cap B \rvert$, không quá $n \rho^2 (1 - \rho^2) \le \frac n4$. Kỳ vọng của $\lvert A \cup B \rvert$ là $n (2\rho - \rho^2) = n \big( 1 - (1-\rho)^2 \big)$. Đặt $\delta = \rho - \psi \ge n^{-1/3}$. Theo @eq:sunf-golden, $1 - \rho = \lambda - \delta$ và $1 - \lambda^2 = 1 - \psi$, nên
$$ 1 - (1-\rho)^2 = 1 - \psi + 2 \lambda \delta - \delta^2 \ge 1 - \psi + \delta , $$
vì $2\lambda - 1 > 0.2 \ge \delta$ với $n$ lớn. Vậy kỳ vọng này ít nhất là $(1 - \psi) n + n^{2/3}$. Theo bất đẳng thức Chebyshev, xác suất để $\lvert A \cup B \rvert < (1 - \psi) n$ không quá $\frac{n/4}{n^{4/3}} \to 0$. Trong trường hợp còn lại, $A \cup B \in \mathcal{F}_2$.
4. Mọi hoán vị của $[n]$ biến $\mathcal{F}$ thành chính nó, nên mọi tần số bằng nhau. Trong $\mathcal{F}_1$, tần số của một điểm là $\frac mn = \rho \to \psi$. Các thành viên của $\mathcal{F} \setminus \mathcal{F}_1$ chiếm một tỉ phần không quá $\frac{\lvert \mathcal{F}_2 \rvert}{\lvert \mathcal{F}_1 \rvert} \to 0$ của họ, nên tần số trong $\mathcal{F}$ có cùng giới hạn.
:::

::: solution exr:sunf-six-points
1. Ba thành viên chứa cùng một cặp tạo thành một hoa hướng dương có lõi là cặp này. Vậy mỗi cặp trong 15 cặp nằm trong không quá hai thành viên. Mỗi thành viên chứa ba cặp. Vậy $3 \lvert \mathcal{F} \rvert \le 2 \cdot 15$.
2. Lời gọi `Largest(Subsets(6, 3), 3)` cho một họ có 10 thành viên, và cho số 12 là số các họ như vậy. Một trong các họ đó là
$$ 123, \; 124, \; 135, \; 146, \; 156, \; 236, \; 245, \; 256, \; 345, \; 346 . $$
Hai bộ ba trong $[6]$ rời nhau chỉ khi chúng là phần bù của nhau. Phần bù của mười thành viên là $456$, $356$, $246$, $235$, $234$, $145$, $136$, $134$, $126$, $125$, và không bộ ba nào trong số này là thành viên.
3. Theo phần 2, hai thành viên bất kỳ có giao khác rỗng, nên hai bản sao trên các tập nền rời nhau không chứa hoa hướng dương có ba cánh hoa. Chúng có 20 thành viên.
:::

::: solution exr:sunf-lean
Trong phần 2, ánh xạ bỏ `a` là một song ánh từ các thành viên chứa `a` đến các thành viên không chứa `a`. Ánh xạ ngược của nó thêm `a` vào.

```lean
/-- The family of all subsets of a finite set is closed under unions. -/
theorem union_mem_powerset {α : Type*} [DecidableEq α] (X : Finset α) :
    ∀ s ∈ X.powerset, ∀ t ∈ X.powerset, s ∪ t ∈ X.powerset := by
  intro s hs t ht
  exact Finset.mem_powerset.mpr
    (Finset.union_subset (Finset.mem_powerset.mp hs) (Finset.mem_powerset.mp ht))

/-- Each point lies in exactly half of the subsets. -/
theorem two_mul_card_containing {α : Type*} [DecidableEq α] (X : Finset α) (a : α)
    (ha : a ∈ X) : 2 * (X.powerset.filter (a ∈ ·)).card = X.powerset.card := by
  have h : (X.powerset.filter (a ∈ ·)).card = (X.powerset.filter (a ∉ ·)).card := by
    refine Finset.card_bij' (fun s _ => s.erase a) (fun s _ => insert a s) ?_ ?_ ?_ ?_
    · intro s hs
      rw [Finset.mem_filter, Finset.mem_powerset] at hs ⊢
      exact ⟨(Finset.erase_subset a s).trans hs.1, Finset.notMem_erase a s⟩
    · intro s hs
      rw [Finset.mem_filter, Finset.mem_powerset] at hs ⊢
      exact ⟨Finset.insert_subset ha hs.1, Finset.mem_insert_self a s⟩
    · intro s hs
      exact Finset.insert_erase (Finset.mem_filter.mp hs).2
    · intro s hs
      exact Finset.erase_insert (Finset.mem_filter.mp hs).2
  have := Finset.card_filter_add_card_filter_not (s := X.powerset) (a ∈ ·)
  omega
```
:::
