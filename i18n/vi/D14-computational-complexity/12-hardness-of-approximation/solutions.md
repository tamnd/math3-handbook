---
title: "Lời giải"
source: content/D14-computational-complexity/12-hardness-of-approximation/solutions.md
source_hash: "58b4d92a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:inap-opening
1. Với $k \leq 9$. Thuật toán tìm được ít nhất $\frac{9}{10} k$ cạnh, và số này lớn hơn $k - 1$ khi và chỉ khi $k < 10$. Với $k = 10$, thuật toán có thể trả về $9$.
2. Ít nhất là phần $\frac12$.
3. Số $k$ nhỏ nhất có câu trả lời “có” là độ dài nhỏ nhất. Với phép chia đôi giữa $0$ và tổng của mọi khoảng cách, một số đa thức câu hỏi là đủ.
:::

::: answer chk:inap-ratios
1. Phải có $(1 - \varepsilon) \cdot 1013 > 1012$, nên $\varepsilon < \frac{1}{1013}$.
2. Bước cuối của cận sai số dùng $\mathrm{opt} \geq v_{\max}$. Nếu đồ vật có giá trị $v_{\max}$ không vừa với túi, thì bất đẳng thức này có thể sai. Khi đó sai số $\varepsilon v_{\max}$ có thể lớn hơn toàn bộ giá trị tối ưu.
3. Không. Một đồ thị không có chu trình Hamilton thì không có nghiệm chấp nhận được, nhưng tập các nghiệm chấp nhận được không được rỗng.
:::

::: answer chk:inap-gaps
1. Mọi tỉ số hằng số $\rho \leq \frac34 : \frac23 = \frac98$.
2. Ở câu nói rằng có hơn $|S|$ mệnh đề tuyển mới trở nên được thỏa mãn. Số này lớn hơn $3 \cdot 0.46 |S| > |S|$. Nếu chỉ có hai bản sao của mỗi cặp, thì cận sẽ là $0.92 |S|$, không đủ để bù cho $|S|$ mệnh đề tuyển cũ.
3. Mọi bậc đều là $2$, nên $D = 0$. Với $S = \{u\}$, ta được $2 (1 - 0) = 2$, và với $S = \{u, v\}$, ta được $2 (2 - 1) = 2$. Cả hai trường hợp đều cho hai cạnh tại một đỉnh của tam giác.
:::

::: answer chk:inap-clique
1. Với $t = 0$, bổ đề nói rằng đỉnh đầu tiên thuộc $S$ với xác suất nhiều nhất là $\mu$, và đây là một đẳng thức. Với $\lambda = d$, cận là $\mu$ với mỗi $t$. Cận này đạt được đối với hai bản sao rời nhau của cùng một đồ thị, nếu $S$ là một trong hai bản sao: một hành trình bắt đầu trong $S$ không bao giờ rời $S$.
2. Hai phép gán có cùng các biến. Hai phép gán này khác nhau, nên chúng không trùng nhau trên mọi biến chung. Nếu có những cạnh như vậy, một clique có thể tính một hành trình nhiều lần, và clique đó sẽ không ứng với một phép gán chung.
3. Đồ thị có $8 \cdot 7 = 56$ đỉnh. Clique lớn nhất có $7$ đỉnh, vì một phép gán thỏa mãn nhiều nhất bảy mệnh đề tuyển.
:::

::: answer chk:inap-label-cover
1. Một phép gán thỏa mãn mệnh đề tuyển và trùng với các nhãn tại nhiều biến nhất có thể. Nếu các nhãn thỏa mãn mệnh đề tuyển, thì cả ba cạnh đều được thỏa mãn. Nếu các nhãn vi phạm mệnh đề tuyển, hãy đổi một biến. Khi đó phép gán thỏa mãn mệnh đề tuyển, và hai trong ba cạnh được thỏa mãn.
2. Giá trị là $\frac12$, như trong trò chơi thứ nhất của @ex:inap-label-cover.
3. Cố định một cách gán nhãn của $\Gamma^k$ và các cạnh $e_2, \dots, e_k$. Khi đó các phần tử đầu tiên của các nhãn là một cách gán nhãn của $\Gamma$ chỉ phụ thuộc vào các đầu mút của $e_1$. Cách gán nhãn này thỏa mãn nhiều nhất tỉ lệ $\mathrm{val}(\Gamma)$ các cách chọn $e_1$. Lấy trung bình theo $e_2, \dots, e_k$.
:::

::: answer chk:inap-set-cover
1. Ba tập, mỗi cặp đối nhau một tập. Một họ như vậy bỏ sót đúng một điểm: mỗi tọa độ của điểm này được xác định bởi một tập.
2. Trong trung bình của $X$. Cạnh ngẫu nhiên có đầu mút $u$ với xác suất tỉ lệ thuận với $d_u$. Với $d_u$ bản sao, mỗi danh sách $A_{u,i}$ có cùng xác suất $1/|E|$, nên trung bình là số tập chia cho $|E|$.
3. Mọi bậc đều là $2$, và có bốn cạnh, nên có $4 \cdot 2 \cdot 2 \cdot 2^2 = 64$ điểm.
:::

::: answer chk:inap-hastad
1. Các phép gán $xyz$ vi phạm phương trình là $000$, $011$, $101$ và $110$. Các mệnh đề tuyển là $x \vee y \vee z$, $x \vee \bar y \vee \bar z$, $\bar x \vee y \vee \bar z$ và $\bar x \vee \bar y \vee z$.
2. Khi đó $M = 18m$, và thương dần tới $\frac{17}{18}$. Đây là một kết quả yếu hơn.
3. Đồ thị có các đỉnh là các biến và có một cạnh $xy$ cho mỗi phương trình $x + y = 1$. Một cạnh bị cắt khi và chỉ khi phương trình của cạnh đó được thỏa mãn.
:::

::: answer chk:inap-goemans-williamson
1. Lấy một vectơ đơn vị $v$ cho các đỉnh của một phía và $-v$ cho phía kia. Mỗi cạnh đóng góp toàn bộ trọng số của mình, nên không giá trị nào lớn hơn. Mặt phẳng ngẫu nhiên tách $v$ khỏi $-v$ với xác suất một, nên nó tìm được lát cắt chứa mọi cạnh.
2. Giá trị là $3 \cdot \frac{1 + 1/2}{2} = \frac94$. Lát cắt lớn nhất có $2$ cạnh. Trung bình là $3 \cdot \frac{120}{180} = 2$, nên thuật toán tìm được một lát cắt tốt nhất với xác suất một.
3. Trong phần so sánh: bất đẳng thức cho một cạnh được nhân với $w_{ij}$. Với $w_{ij} < 0$, bất đẳng thức sẽ đổi chiều. Cận $w(E) \leq 2\, \mathrm{maxcut}(G)$ cũng cần điều kiện này.
:::

::: answer chk:inap-unique-games
1. Chỉ trò chơi thứ hai. Trò chơi thứ nhất có các bảng chữ cái với một nhãn và với hai nhãn. Các thể hiện cuối cùng có các bảng chữ cái với bảy nhãn và với hai nhãn.
2. Định lý này có giả thiết rằng giả thuyết trò chơi duy nhất đúng. Từ $\mathrm{P} \neq \mathrm{NP}$, chương này chỉ suy ra giới hạn $\frac{16}{17} + \varepsilon$, và $0.9 < \frac{16}{17}$.
3. Lấy các nhãn bất kỳ ở bên trái và các nhãn ngẫu nhiên có phân phối đều ở bên phải. Mỗi cạnh được thỏa mãn với xác suất $\frac1k$, nên trung bình của tỉ lệ các cạnh được thỏa mãn là $\frac1k$. Có một cách gán nhãn đạt tới trung bình này.
:::

::: answer chk:inap-link-semidefinite
1. Ta có $L = 3I - J$, trong đó mọi phần tử của $J$ đều là $1$. Các trị riêng của $J$ là $3, 0, 0$, nên các trị riêng của $L$ là $0, 3, 3$. Cận là $\frac{3 \cdot 3}{4} = \frac94$.
2. Giả sử cạnh nối các đỉnh $1$ và $2$, và lấy $y = (\frac12, \frac12, 0)$. Trên hai tọa độ đầu, cả bốn phần tử của $\operatorname{diag}(y) - \frac14 L$ đều là $\frac14$, và các phần tử còn lại là $0$. Ma trận này nửa xác định dương. Tổng $1$ là lát cắt lớn nhất. Trị riêng lớn nhất của $L$ là $2$, và $\frac{n \lambda}{4} = \frac32$.
:::

## Bài tập

::: solution exr:inap-half-cut
(a) Mỗi cạnh được tính tại đầu mút đứng sau trong hai đầu mút của nó. Tại đó, ít nhất một nửa số cạnh nối với các đỉnh trước bị cắt. Tổng theo mọi đỉnh ít nhất là một nửa số cạnh của đồ thị.

(b) Lấy chu trình $1, 2, 3, 4$ và thứ tự $1, 3, 2, 4$. Đặt $1$ vào phía thứ nhất. Đỉnh $3$ không có cạnh nối với $1$, nên cả hai phía đều được phép, và ta đặt đỉnh này vào phía thứ hai. Bây giờ mỗi đỉnh trong hai đỉnh $2$ và $4$ có một đỉnh kề ở mỗi phía, và mỗi đỉnh này cắt một cạnh. Kết quả là $2$, trong khi lát cắt $\{1, 3\}$, $\{2, 4\}$ có cả $4$ cạnh.
:::

::: solution exr:inap-vertex-cover-two
Khi kết thúc, mỗi cạnh có một đầu mút chung với một cạnh được chọn, nên kết quả là một phủ đỉnh. Giả sử có $r$ cạnh được chọn. Các cạnh này không có đầu mút chung, nên mỗi phủ đỉnh cần ít nhất $r$ đỉnh để phủ chúng. Kết quả có $2r$ đỉnh. Với một đồ thị chỉ gồm $r \geq 1$ cạnh rời nhau, phủ nhỏ nhất có $r$ đỉnh, và thừa số là $2$.
:::

::: solution exr:inap-random-assignment
(a) Một mệnh đề tuyển có ba literal trên các biến khác nhau chỉ sai với đúng một trong tám phép gán của các biến này. Vậy mệnh đề tuyển được thỏa mãn với xác suất $\frac78$. Cộng các trung bình lại.

(b) Cố định lần lượt từng biến. Với mỗi phép gán bộ phận, số trung bình các mệnh đề tuyển được thỏa mãn khi phần còn lại là ngẫu nhiên là một tổng gồm $m$ số dễ tính. Một mệnh đề tuyển có một literal đúng cho số $1$. Một mệnh đề tuyển không có literal đúng và có $r$ literal tự do cho số $1 - 2^{-r}$. Trung bình này là trung bình cộng của hai trung bình ứng với hai giá trị của biến tiếp theo. Chọn giá trị có trung bình lớn hơn. Trung bình không bao giờ giảm, và khi kết thúc nó là số mệnh đề tuyển được thỏa mãn. Đây là phương pháp của @def:drnd-conditional-method.

(c) Có ít nhất $\frac78 m > m - 1$ mệnh đề tuyển được thỏa mãn nếu $m < 8$. Số này là một số nguyên, nên nó bằng $m$.
:::

::: solution exr:inap-subset-sum
(a) Đây là bài toán cái túi với các trọng lượng và giá trị $w_i = v_i = a_i$ và sức chứa $B$. Dùng @prop:inap-knapsack.

(b) Nếu $\varepsilon < \frac1B$, thì sai số nhỏ hơn $\varepsilon \cdot \mathrm{opt} \leq \varepsilon B < 1$, nên câu trả lời là chính xác. Thời gian là đa thức theo $\frac1\varepsilon > B$. Nhưng $B$ chỉ có khoảng $\log_2 B$ chữ số, nên thời gian này không phải là đa thức theo độ dài của đầu vào.
:::

::: solution exr:inap-metric-tsp
Cho $T$ là một cây khung nhỏ nhất và $\ell(T)$ là độ dài của $T$. Bỏ một cạnh của một lộ trình tốt nhất. Phần còn lại là một cây khung, nên $\ell(T) \leq \mathrm{opt}$.

(a) Lấy mỗi cạnh của $T$ hai lần. Đồ thị thu được liên thông và mỗi bậc là số chẵn, nên nó có một hành trình khép kín dùng mỗi cạnh một lần (@thm:euler-trail). Độ dài của hành trình này là $2 \ell(T) \leq 2\, \mathrm{opt}$. Thăm các thành phố theo thứ tự xuất hiện lần đầu trong hành trình này, rồi trở về điểm xuất phát. Mỗi bước của lộ trình này thay một đoạn của hành trình bằng đường đi trực tiếp. Theo bất đẳng thức tam giác, lộ trình không dài hơn hành trình.

(b) Số thành phố trong $D$ là số chẵn (@thm:handshake). Đi theo một lộ trình tốt nhất và bỏ qua mọi thành phố không thuộc $D$. Ta được một đường khép kín qua $D$, và độ dài của đường này nhiều nhất là $\mathrm{opt}$. Các cạnh của đường này, lấy luân phiên, là hai cặp ghép hoàn hảo của $D$ (với $|D| = 2$, đó là một cạnh đi rồi về). Cặp ghép ngắn hơn có độ dài nhiều nhất là $\frac12 \mathrm{opt}$. Vậy một cặp ghép hoàn hảo $M$ có độ dài nhỏ nhất trên $D$ thỏa mãn $\ell(M) \leq \frac12 \mathrm{opt}$. Trong đồ thị gồm các cạnh của $T$ và $M$, với các cạnh song song được phép có mặt, mỗi bậc là số chẵn. Như trong (a), ta được một lộ trình có độ dài nhiều nhất là $\ell(T) + \ell(M) \leq \frac32 \mathrm{opt}$. Đây là thuật toán Christofides [@vazirani2001, Chương 3].
:::

::: solution exr:inap-small-values
Chạy sơ đồ với $\varepsilon = \frac{1}{p(|x|) + 1}$. Thời gian là đa thức theo $|x|$ và $p(|x|) + 1$, nên là đa thức theo $|x|$. Giá trị tìm được ít nhất là $\mathrm{opt} - \varepsilon\, \mathrm{opt} > \mathrm{opt} - 1$. Giá trị này là một số nguyên, nên nó là giá trị tối ưu.

Kích thước của một tập độc lập nhiều nhất là số $n$ các đỉnh. Việc tìm tập độc lập lớn nhất là $\mathrm{NP}$-khó, nên nếu $\mathrm{P} \neq \mathrm{NP}$, thì không có sơ đồ nào thuộc loại này. Kết quả này suy ra từ tính $\mathrm{NP}$-đầy đủ, không cần định lý PCP. Kết quả này không loại trừ một thời gian như $n^{1/\varepsilon}$. Với bài toán cái túi, giá trị tối ưu có thể lớn tới $2^{|x|}$, sai khác một hằng số trong số mũ, vì các giá trị được viết trong hệ nhị phân. Vậy không tồn tại đa thức $p$ nào như thế.
:::

::: solution exr:inap-compose
Gọi các hàm là $(f_1, g_1)$ và $(f_2, g_2)$. Đặt $f = f_2 \circ f_1$ và $g(x, y) = g_1(x, g_2(f_1(x), y))$. Hai hàm này tính được trong thời gian đa thức. Đối với các giá trị tối ưu, ta có
$$
\mathrm{opt}_R(f(x)) \leq \alpha_2\, \mathrm{opt}_Q(f_1(x)) \leq \alpha_1 \alpha_2\, \mathrm{opt}_P(x) .
$$
Cho $y$ là một nghiệm chấp nhận được của $f(x)$ có độ lệch $r$ so với giá trị tối ưu. Khi đó $g_2(f_1(x), y)$ là một nghiệm chấp nhận được của $f_1(x)$ có độ lệch nhiều nhất là $\beta_2 r$, và $g(x, y)$ là một nghiệm chấp nhận được của $x$ có độ lệch nhiều nhất là $\beta_1 \beta_2 r$.
:::

::: solution exr:inap-clique-product
(a) Nếu $C$ là một clique của $G$, thì tất cả các danh sách có các phần tử thuộc $C$ tạo thành một clique. Vậy $\omega(G^{(k)}) \geq \omega(G)^k$. Ngược lại, cho $K$ là một clique của $G^{(k)}$, và gọi $K_i$ là tập các phần tử ở vị trí $i$. Hai phần tử khác nhau của $K_i$ xuất phát từ hai danh sách được nối với nhau, nên hai phần tử này được nối trong $G$. Do đó $K_i$ là một clique, và $|K| \leq |K_1| \cdots |K_k| \leq \omega(G)^k$.

(b) Cho trước $\varepsilon \in (0, 1)$, và chọn $k$ sao cho $\rho^{1/k} \geq 1 - \varepsilon$. Số $k$ này là một hằng số khi $\varepsilon$ cố định. Đồ thị $G^{(k)}$ có $n^k$ đỉnh và tính được trong thời gian đa thức. Thuật toán tìm được trong đồ thị này một clique $K$ với $|K| \geq \rho\, \omega(G)^k$. Một trong $k$ clique $K_i$ có ít nhất $|K|^{1/k} \geq \rho^{1/k} \omega(G) \geq (1 - \varepsilon) \omega(G)$ đỉnh. Đưa ra clique này. Một tập độc lập của một đồ thị là một clique của đồ thị bù, nên một tỉ số hằng số sẽ cho ta một sơ đồ cho tập độc lập. Nếu $\mathrm{P} \neq \mathrm{NP}$, thì @thm:inap-apx-hard và @lem:inap-l-reduction loại trừ điều này.
:::

::: solution exr:inap-sqrt-colours
Đặt $s = \lceil \sqrt n \, \rceil$. Chừng nào còn một đỉnh $u$ có ít nhất $s$ đỉnh kề chưa có màu, hãy lấy hai màu mới và tô các đỉnh kề này bằng hai màu đó. Có thể làm được như vậy: trong một phép tô màu hợp lệ với ba màu, các đỉnh kề của $u$ không có màu của $u$, nên đồ thị trên các đỉnh kề này là hai phía. Một phép tìm kiếm qua từng thành phần liên thông tìm được hai phía. Mỗi vòng cho ít nhất $s$ đỉnh có màu, nên có nhiều nhất $n/s \leq s$ vòng và nhiều nhất $2s$ màu.

Bây giờ mỗi đỉnh có nhiều nhất $s - 1$ đỉnh kề chưa có màu. Tô lần lượt từng đỉnh còn lại bằng $s$ màu mới. Tại mỗi đỉnh, có một trong các màu này chưa bị dùng ở các đỉnh kề. Tổng cộng có nhiều nhất $3s$ màu.
:::

::: solution exr:inap-greedy-cover
Hai hàng phủ mọi điểm. Một khối có $2^j$ cột thì có $2^{j+1}$ điểm. Giả sử trước vòng $i$, với $i = 1, \dots, k$, các khối có $2^{k-1}, \dots, 2^{k-i+1}$ cột đã được lấy. Khi đó mỗi hàng còn $1 + 2 + \dots + 2^{k-i} = 2^{k-i+1} - 1$ điểm, và khối lớn nhất còn lại có $2^{k-i+1}$ điểm. Vậy quy tắc tham lam lấy khối này. Sau $k$ vòng, mọi điểm đều được phủ.

Số điểm là $n = 2(2^k - 1) < 2^{k+1}$, nên $k > \log_2 n - 1$. Tỉ số là $\frac k2 > \frac{\log_2 n - 1}{2} = \frac{\ln n}{2 \ln 2} - \frac12$, và $\frac{1}{2 \ln 2} = 0.721\dots$
:::

::: solution exr:inap-label-trivial
Cho mỗi đỉnh bên trái cùng một chữ cái $a$. Bây giờ một cạnh $e$ tại đỉnh bên phải $v$ đòi hỏi nhãn $\pi_e(a)$. Cho $v$ nhãn mà nhiều cạnh của $v$ đòi hỏi nhất. Có ít nhất tỉ lệ $1/|\Sigma_V|$ các cạnh của $v$ đòi hỏi nhãn này. Cộng theo mọi $v$.

Vậy luôn có $\mathrm{val}(\Gamma) \geq 1/|\Sigma_V|$. Trong @cor:inap-label-cover, trường hợp $\mathrm{val}(\Gamma) \leq \eta$ chỉ có thể xảy ra nếu $|\Sigma_V| \geq 1/\eta$. Một $\eta$ nhỏ hơn cần một bảng chữ cái lớn hơn.
:::

::: solution exr:inap-full-program
(a) Nếu có một lát cắt chứa mọi cạnh, thì các vectơ $v$ và $-v$ cho giá trị $w(E)$, và không cạnh nào có thể đóng góp nhiều hơn trọng số của mình. Ngược lại, giả sử có các vectơ cho giá trị $w(E)$. Giá trị tốt nhất đạt được, vì các vectơ đơn vị tạo thành một tập compact. Mọi trọng số đều dương, nên $\langle v_i, v_j \rangle = -1$ với mỗi cạnh, và do đó $v_j = -v_i$. Trong mỗi thành phần liên thông của đồ thị, mọi vectơ đều là $v$ hoặc $-v$ với một vectơ $v$ chung. Đặt các đỉnh có vectơ $v$ vào một phía và các đỉnh có vectơ $-v$ vào phía kia. Khi đó mọi cạnh đều bị cắt.

(b) Với cạnh $ij$ có góc $\theta$, gọi $r_{ij} = \frac{1 + \cos\theta}{2} = \cos^2 \frac\theta2 = \sin^2 \frac{\pi - \theta}{2}$ là phần trọng số của cạnh còn thiếu trong bài toán quy hoạch. Theo gợi ý, $r_{ij} \geq \bigl( \frac{\pi - \theta}{\pi} \bigr)^2$. Vậy cạnh này không bị cắt với xác suất $1 - \frac\theta\pi \leq \sqrt{r_{ij}}$. Ta biết $\sum w_{ij} r_{ij} \leq \varepsilon w(E)$. Theo @thm:orth-cauchy-schwarz,
$$
\sum_{ij} w_{ij} \sqrt{r_{ij}} \leq \sqrt{w(E)} \cdot \sqrt{\textstyle\sum_{ij} w_{ij} r_{ij}} \leq \sqrt\varepsilon\, w(E) .
$$
Đây là một cận của trọng số trung bình của các cạnh không bị cắt.
:::

::: solution exr:inap-unique-perfect
Lấy một thành phần liên thông của đồ thị và một đỉnh $u$ trong đó. Với mỗi nhãn $a$ của $u$, hãy làm như sau. Đi qua thành phần này từ $u$. Nếu một đỉnh đã có nhãn và một cạnh dẫn tới một đỉnh mới, thì song ánh của cạnh hoặc ánh xạ ngược của song ánh đó cho nhãn duy nhất của đỉnh mới thỏa mãn cạnh này. Khi mọi đỉnh đều có nhãn, hãy kiểm tra mọi cạnh của thành phần. Nếu mọi cạnh đều được thỏa mãn, hãy giữ lại cách gán nhãn này. Nếu một cách gán nhãn thỏa mãn mọi cạnh, thì ta tìm được nó khi $a$ là nhãn của nó tại $u$, vì khi đó mọi nhãn khác đều được xác định.

Nếu mỗi thành phần có một cách gán nhãn thỏa mãn mọi cạnh của thành phần đó, thì các cách gán nhãn này kết hợp lại thỏa mãn mọi cạnh của $\Gamma$. Nếu có một thành phần không có cách gán nhãn như vậy, thì $\mathrm{val}(\Gamma) < 1$. Với mỗi thành phần, ta thử $k$ nhãn, nên thời gian là đa thức. Các thành phần độc lập với nhau. Với $k$ nhãn và $r$ thành phần, ta thử $rk$ cách chọn chứ không phải $k^r$.
:::

::: solution exr:inap-max-two-sat
*Khối ghép.* Cố định các giá trị của $a, b, c$, và giả sử có $j$ giá trị trong đó là đúng. Ba mệnh đề tuyển đầu cho số $j$. Các mệnh đề tuyển $\bar a \vee \bar b$, $\bar b \vee \bar c$, $\bar c \vee \bar a$ cho số $3 - \binom j2$. Bốn mệnh đề tuyển chứa $w$ cho số $1 + j$ với $w = 1$ và số $3$ với $w = 0$. Vậy số lớn nhất các mệnh đề tuyển được thỏa mãn là $j + 3 - \binom j2 + \max(1 + j, 3)$.

| $j$ | $0$ | $1$ | $2$ | $3$ |
|---|---|---|---|---|
| sáu mệnh đề tuyển đầu | $3$ | $4$ | $4$ | $3$ |
| các mệnh đề tuyển chứa $w$ | $3$ | $3$ | $3$ | $4$ |
| tổng | $6$ | $7$ | $7$ | $7$ |

*Phép quy dẫn.* Cho $\varphi$ là một thể hiện của MAX-3SAT có $m$ mệnh đề tuyển, trong đó $m_3$ mệnh đề tuyển có ba literal. Thay mỗi mệnh đề tuyển có ba literal bằng mười mệnh đề tuyển tương ứng, mỗi lần với một $w$ mới. Giữ nguyên các mệnh đề tuyển khác. Với một phép gán $y$ của các biến cũ, cách chọn tốt nhất cho các biến mới thỏa mãn $6 m_3 + c(y)$ mệnh đề tuyển, trong đó $c(y)$ là số mệnh đề tuyển của $\varphi$ được thỏa mãn. Vậy $\mathrm{opt}' = 6 m_3 + \mathrm{opt}$. Vì $m_3 \leq m \leq 2\, \mathrm{opt}$, ta được $\mathrm{opt}' \leq 13\, \mathrm{opt}$, và $\alpha = 13$. Để đi ngược lại, hãy hạn chế một phép gán $y'$ xuống các biến cũ và gọi hạn chế này là $y$. Khi đó $c'(y') \leq 6 m_3 + c(y)$, nên $\mathrm{opt} - c(y) \leq \mathrm{opt}' - c'(y')$, và $\beta = 1$.
:::

::: solution exr:inap-steiner
Ta đưa ra một phép L-quy dẫn từ bài toán phủ đỉnh của @thm:inap-apx-hard với cận $d = 194$ của các bậc. Theo @exr:inap-compose, như vậy là đủ. Cho $G = (V, E)$ có $m$ cạnh, và gọi $\tau$ là kích thước nhỏ nhất của một phủ đỉnh.

Nếu $m \leq 1$, hãy đưa ra một đồ thị chỉ có một đỉnh, đỉnh này là đỉnh đầu cuối, với giá trị tối ưu $0$, và cho $g$ trả về một phủ tốt nhất của $G$: tập rỗng hoặc một đầu mút của cạnh. Bây giờ giả sử $m \geq 2$. Đồ thị mới có các đỉnh $V \cup E$. Mọi cặp đỉnh của $V$ đều được nối, và mỗi $e \in E$ được nối với hai đầu mút của $e$. Mọi độ dài đều bằng $1$, và các đỉnh đầu cuối là các phần tử của $E$.

*Từ phủ tới cây.* Cho $C$ là một phủ đỉnh. Nối các đỉnh của $C$ bằng một đường đi có $|C| - 1$ cạnh, và nối mỗi $e \in E$ với một trong các đầu mút của $e$ thuộc $C$. Cây này có $m + |C| - 1$ cạnh.

*Từ cây tới phủ.* Cho $T$ là một cây chứa mọi đỉnh đầu cuối, và gọi $C$ là tập các đỉnh của $T$ thuộc $V$. Vì $m \geq 2$, mỗi đỉnh đầu cuối $e$ có một đỉnh kề trong $T$. Các đỉnh kề duy nhất có thể có của $e$ là hai đầu mút của $e$, nên $C$ chứa một đầu mút của $e$. Do đó $C$ là một phủ đỉnh. Cây này có $m + |C|$ đỉnh, nên có đúng $m + |C| - 1$ cạnh.

Vậy độ dài nhỏ nhất là $m + \tau - 1$, và $|C| - \tau$ là độ lệch của $T$ so với giá trị tối ưu, nên $\beta = 1$. Một đỉnh phủ nhiều nhất $d$ cạnh, nên $m \leq d \tau$. Giá trị tối ưu nhỏ hơn $(d + 1) \tau$, và $\alpha = d + 1 = 195$.
:::

::: solution exr:inap-two-sat-vectors
*Bài toán quy hoạch.* Viết các dấu $x_0, x_1, \dots, x_n$, trong đó biến $i$ là đúng nếu $x_i = x_0$. Một literal $a$ có dấu $x_a = x_i$ hoặc $x_a = -x_i$, và literal này đúng nếu $x_0 x_a = 1$. Một mệnh đề tuyển có một literal có giá trị $\frac{1 + x_0 x_a}{2}$. Một mệnh đề tuyển $a \vee b$ sai chỉ khi $x_0 x_a = x_0 x_b = -1$. Giá trị của mệnh đề tuyển này là
$$
1 - \frac{(1 - x_0 x_a)(1 - x_0 x_b)}{4} = \frac12 \Bigl( \frac{1 + x_0 x_a}{2} + \frac{1 + x_0 x_b}{2} + \frac{1 - x_a x_b}{2} \Bigr) ,
$$
vì $x_0^2 = 1$. Mọi hệ số đều dương. Thay các dấu bằng các vectơ đơn vị $v_0, \dots, v_n$, với $v_a = \pm v_i$. Giá trị lớn nhất $\mathrm{sdp}$ của tổng theo mọi mệnh đề tuyển ít nhất là $\mathrm{opt}$. Tổng này là hàm tuyến tính của các tích trong, nên đây là một bài toán quy hoạch nửa xác định.

*Độ chính xác.* Như trong chứng minh của @thm:inap-goemans-williamson, ta tìm một ma trận $X'$ với sai số nhiều nhất là $\eta m$, và dùng $X = (X' + 2\eta I)/(1 + 2\eta)$. Một số hạng $\frac{1 \pm X'_{ij}}{2}$ trở thành ít nhất $\frac{1}{1 + 2\eta}$ lần giá trị cũ của nó. Một phép gán hoặc phép gán đối của nó thỏa mãn một nửa số mệnh đề tuyển, nên $m \leq 2\, \mathrm{opt} \leq 2\, \mathrm{sdp}$. Với $\eta = \varepsilon/4$, các vectơ có giá trị ít nhất là $(1 - \varepsilon)\, \mathrm{sdp}$.

*Phép làm tròn.* Lấy một mặt phẳng ngẫu nhiên qua gốc tọa độ. Biến $i$ là đúng nếu $v_i$ và $v_0$ ở cùng một phía. Gọi $\theta$ là góc giữa hai trong các vectơ $v_0, v_a, v_b$. Hai vectơ này bị tách với xác suất $\frac\theta\pi \geq \alpha \frac{1 - \cos\theta}{2}$. Hai vectơ này ở cùng một phía với xác suất $1 - \frac\theta\pi$. Dùng bất đẳng thức cho góc $\pi - \theta$:
$$
1 - \frac\theta\pi = \frac{\pi - \theta}{\pi} \geq \alpha \frac{1 - \cos(\pi - \theta)}{2} = \alpha \frac{1 + \cos\theta}{2} .
$$
Sau khi làm tròn, các dấu lại là $1$ và $-1$, nên công thức cho giá trị của một mệnh đề tuyển đúng với chúng. Trung bình của giá trị này là một tổng các xác suất với các hệ số dương. Mỗi xác suất ít nhất là $\alpha$ lần số hạng tương ứng trong bài toán quy hoạch. Vậy số trung bình các mệnh đề tuyển được thỏa mãn ít nhất là $\alpha (1 - \varepsilon)\, \mathrm{sdp} \geq (\alpha - \varepsilon)\, \mathrm{opt}$. Với $\varepsilon = 0.0005$, số này lớn hơn $0.878\, \mathrm{opt}$. Việc chỉ dùng hữu hạn chữ số làm mất một phần nhỏ, như trong định lý, và khoảng dư vẫn đủ cho phần này.
:::

::: solution exr:inap-descent
Phép kiểm thử `TestVectors` trong `examples/D14/approx` bắt đầu với các vectơ trong $\mathbb{R}^n$, chạy $5000$ lượt và dùng bộ sinh PCG với hạt giống $(12, 8)$. Trong cả tám trường hợp, giá trị của các vectơ trùng với $\frac{n\lambda}{4}$, sai khác nhiều nhất $10^{-6}$. Với chu trình có $n$ đỉnh, $n$ lẻ, giá trị này là $\frac n2 (1 + \cos\frac\pi n)$.

| Đồ thị | Các vectơ | Lát cắt lớn nhất | Thương | Trung bình của các mặt phẳng |
|---|---|---|---|---|
| chu trình, $3$ | $2.2500$ | $2$ | $0.8889$ | $2.000$ |
| chu trình, $5$ | $4.5225$ | $4$ | $0.8845$ | $4.000$ |
| chu trình, $7$ | $6.6534$ | $6$ | $0.9018$ | $6.000$ |
| chu trình, $9$ | $8.7286$ | $8$ | $0.9165$ | $8.000$ |
| đầy đủ, $4$ | $4.0000$ | $4$ | $1$ | $3.903$ |
| đầy đủ, $5$ | $6.2500$ | $6$ | $0.9600$ | $5.870$ |
| đầy đủ, $6$ | $9.0000$ | $9$ | $1$ | $8.555$ |
| Petersen | $12.5000$ | $12$ | $0.9600$ | $10.971$ |

Với các chu trình lẻ, hai đỉnh kề có góc $\pi - \frac\pi n$, nên trung bình đúng bằng $n - 1$. Với các đồ thị đầy đủ có $4$ và $6$ đỉnh, giá trị của các vectơ bằng lát cắt lớn nhất, nhưng trung bình nhỏ hơn. Mọi hệ vectơ có tổng $0$ đều là tốt nhất, và cách cải thiện dần không tìm được các dấu. Với đồ thị Petersen, thương của trung bình và giá trị của các vectơ là $0.8777$ trong mẫu này. Trung bình tính từ các góc là $10.984$, và $10.984/12.5 = 0.8787$ lớn hơn hằng số $0.878567$.
:::

::: solution exr:inap-lean-cut
Với một cạnh cố định $uv$ có $u \neq v$, đúng một nửa số hàm $s$ tách $u$ khỏi $v$: việc đổi $s(u)$ là một song ánh giữa hai nửa. Nếu mỗi lát cắt có ít hơn một nửa số cạnh, thì tổng theo mọi $s$ sẽ quá nhỏ.

```lean
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic

open Finset

/-- For two different vertices, exactly half of the choices separate them. -/
theorem separated {n : ℕ} {u v : Fin n} (huv : u ≠ v) :
    2 * (univ.filter fun s : Fin n → Bool => s u ≠ s v).card = 2 ^ n := by
  have flip : (univ.filter fun s : Fin n → Bool => s u ≠ s v).card
      = (univ.filter fun s : Fin n → Bool => ¬ s u ≠ s v).card := by
    refine card_bij' (fun s _ => Function.update s u (!s u))
      (fun s _ => Function.update s u (!s u)) ?_ ?_ ?_ ?_
    · intro s hs
      simp only [mem_filter, mem_univ, true_and] at hs ⊢
      rw [Function.update_self, Function.update_of_ne huv.symm]
      revert hs
      cases s u <;> cases s v <;> simp
    · intro s hs
      simp only [mem_filter, mem_univ, true_and] at hs ⊢
      rw [Function.update_self, Function.update_of_ne huv.symm]
      revert hs
      cases s u <;> cases s v <;> simp
    · intro s _
      simp
    · intro s _
      simp
  have all := card_filter_add_card_filter_not (s := (univ : Finset (Fin n → Bool)))
    (fun s => s u ≠ s v)
  have total : (univ : Finset (Fin n → Bool)).card = 2 ^ n := by simp
  omega

theorem exists_large_cut {n : ℕ} (E : Finset (Fin n × Fin n)) (h : ∀ e ∈ E, e.1 ≠ e.2) :
    ∃ s : Fin n → Bool, E.card ≤ 2 * (E.filter fun e => s e.1 ≠ s e.2).card := by
  by_contra none
  push Not at none
  have small : ∑ s : Fin n → Bool, 2 * (E.filter fun e => s e.1 ≠ s e.2).card
      < ∑ _s : Fin n → Bool, E.card :=
    sum_lt_sum_of_nonempty univ_nonempty fun s _ => none s
  have swap : ∑ s : Fin n → Bool, 2 * (E.filter fun e => s e.1 ≠ s e.2).card
      = ∑ e ∈ E, 2 * (univ.filter fun s : Fin n → Bool => s e.1 ≠ s e.2).card := by
    simp only [card_filter, mul_sum]
    exact sum_comm
  rw [swap, sum_congr rfl fun e he => separated (h e he)] at small
  simp [mul_comm] at small
```
:::
