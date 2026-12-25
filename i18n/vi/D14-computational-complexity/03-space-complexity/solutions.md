---
title: "Lời giải"
source: content/D14-computational-complexity/03-space-complexity/solutions.md
source_hash: "cbc77a64"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spcx-opening
1. Các số hiệu có $10$ chữ số, vì $2^{10} = 1024$. Vậy $10 \cdot 30 = 300$ bit là đủ, cùng với vài bit nữa.
2. Nếu một lối đi qua một phòng hai lần, ta có thể cắt bỏ phần ở giữa. Vậy có một lối đi vào mỗi phòng nhiều nhất một lần. Lối đi đó có không quá $10^6 - 1$ bước.
3. Khi đã tìm được phòng $w$ ở giữa, phương pháp tự gọi lại mình cho nửa thứ nhất rồi cho nửa thứ hai, và in ra các phòng của mỗi phần. Ở mức thấp nhất, phương pháp in ra một phòng. Ở mỗi mức vẫn chỉ có một câu hỏi đang để ngỏ.
:::

::: answer chk:spcx-classes
1. Theo @lem:spcx-configurations, có không quá $(n + 2) \, 2^{10c}$ cấu hình. Máy dừng, nên trên mỗi nhánh của một máy tất định không có cấu hình nào xuất hiện hai lần, và thời gian là $O(n)$. (Điều tương tự đúng với một máy có đoán, vì một nhánh có sự lặp lại có thể kéo dài mãi mãi.)
2. Máy $M_w$ có thể đi vòng tròn trên các ô được đánh dấu. Khi đó $D$ sẽ không dừng, và $D$ sẽ không quyết định tập nào cả.
3. Cả hai lớp đều là tập con của $\mathrm{PSPACE}$. Định lý cho một tập thuộc $\mathrm{SPACE}(n^2)$ mà không thuộc $\mathrm{SPACE}(n)$. Nhưng tập này có thể thuộc $\mathrm{P}$, vì ta không biết $\mathrm{P} \subseteq \mathrm{SPACE}(n)$ có đúng hay không.
:::

::: answer chk:spcx-log-space
1. Mỗi bước của $G$ mà trong đó đầu đọc trên băng đầu vào của $G$ không ở vị trí $0$ cần một lần, nên tổng cộng không quá $10^4$ lần.
2. Máy dùng hai bộ đếm để đi qua mọi cặp $(u, v)$. Với mỗi cặp, máy đi một lần qua danh sách các cạnh và tìm $(u, v)$.
3. Một nhánh đi vòng tròn trong đồ thị sẽ không dừng. Các nhánh chấp nhận vẫn như cũ.
:::

::: answer chk:spcx-savitch
1. Không gian là $O(n^2)$. Hằng số thay đổi, nhưng lớp $\mathrm{SPACE}(n^2)$ không phụ thuộc vào hằng số đó.
2. Nếu nửa thứ hai đang được hỏi thì câu trả lời cho nửa thứ nhất là “có”. Với mọi từ trước $E$, hai câu trả lời không cùng là “có”. Vậy không cần lưu giữ gì thêm.
3. Mỗi mức cần ba từ ở giữa thay vì một từ, nên cần $5m$ chữ cái và một dấu hiệu. Nhưng chỉ có $\lceil m/2 \rceil$ mức. Vậy không gian là khoảng $2.5 m^2$ thay vì $3 m^2$. Cấp độ lớn không thay đổi.
:::

::: answer chk:spcx-counting
1. Không có đường đi nào với không quá $i$ cạnh kết thúc tại đỉnh này. Vậy nhánh của máy bỏ cuộc ở dòng 4.
2. Danh sách có thể có $2^m$ phần tử, còn bộ nhớ chỉ có chỗ cho một số không đổi các đỉnh. Vậy máy tìm lại các phần tử này hết lần này đến lần khác.
3. Tập $R_1$ là $\{4, 5\}$, rồi $R_2 = \{2, 4, 5\}$, và cạnh duy nhất đi ra từ $2$ dẫn tới $4$. Vậy các số là $1, 2, 3, 3, 3, 3$.
:::

::: answer chk:spcx-tqbf
1. Công thức thứ nhất sai: với $x = 0$ ta cần $y = 1$, và khi đó $z = 0$ làm cho mệnh đề tuyển thứ hai sai. Công thức thứ hai đúng: lấy $y = \neg x$.
2. Công thức luôn đúng. Lấy $(U, W)$ là một cặp khác cả $(C, E)$ và $(E, D)$. Khi đó vế trái của phép kéo theo sai.
3. Mỗi mức trong $m$ mức có $3m$ lượng từ, nên tổng cộng có $3m^2 = 30\,000$ lượng từ.
:::

::: answer chk:spcx-games
1. Người chơi I thắng. Người chơi I đi từ $s$ tới $v$, và II không đi được.
2. Nếu $x_i = 1$, I không thể đi từ $c_j$ tới $t_i$. Nếu $x_i = 0$, I đi tới $t_i$, và II không thể đi tới $b_i$. Vậy I sẽ thắng với một literal sai chứ không phải với một literal đúng.
3. Người chọn mệnh đề tuyển phải là II, vì II thắng nếu có một mệnh đề tuyển sai. Số biến là lẻ và các lượng từ luân phiên nhau, nên II đi ở $c$.
:::

::: answer chk:spcx-tree
1. Tổng là $8 + 27 + 64 + 125 = 224 = 4$ modulo $5$, và $-P(1) = -1 = 4$. Với $x^4$, tổng là $1 + 1 + 1 + 1 = 4$, nhưng $-P(0) = 0$. Bậc $4$ không nhỏ hơn $p - 1$.
2. Ta có $db = 16$, nên $a = 4$, $M = 4$, và cận là $512$.
3. Khối $V$ thuộc về một tính toán ở mức cao hơn, và tính toán đó cần nội dung cũ của khối này. Một bản sao sẽ cần $db$ bit ở mỗi mức, và đó chính là điều mà phương pháp tránh.
:::

::: answer chk:spcx-williams
1. Nhiều nhất là hai khối. Để tới cả hai khối kề với khối của mình, đầu đọc phải đi một quãng dài $2b + 1$ ô, nhưng đầu đọc chỉ có $b$ bước.
2. Đầu vào không thay đổi, nên máy có thể đọc đầu vào vào bất cứ lúc nào. Nhưng máy phải biết chữ cái nào là chữ cái tiếp theo.
3. Bạn được $\sqrt T + \sqrt T \log \sqrt T$, tức là $O(\sqrt T \log T)$. Cận này kém hơn một thừa số cỡ $\sqrt{\log T}$.
:::

## Bài tập

::: solution exr:spcx-palindromes
Máy tìm $\operatorname{bin}(n)$ bằng một bộ đếm. Với mỗi $i = 1, \dots, n$, máy đi tới ô $i$, giữ chữ cái $x_i$ trong trạng thái của mình, đi tới ô $n + 1 - i$, và so sánh. Máy bác bỏ nếu hai chữ cái khác nhau, và chấp nhận khi đã xong tất cả. Máy cần các số $n$, $i$ và một bộ đếm cho đường đi của đầu đọc, mỗi số có không quá $\ell(n + 1)$ chữ số. Với $n = 1000$, đó là ba số có $10$ chữ số, tức là khoảng $30$ ô và thêm vài ô cho các đầu mút.
:::

::: solution exr:spcx-addition
Gọi $x_i$ và $y_i$ là các chữ số ở hàng $2^i$. Số nhớ $c_0$ là $0$, và $c_{i+1} = 1$ khi và chỉ khi $x_i + y_i + c_i \geq 2$. Với $i = n, n - 1, \dots, 0$, máy tính $c_i$ lại từ đầu, bằng một vòng lặp qua các hàng $0, \dots, i - 1$ và một bit cho số nhớ hiện tại. Sau đó máy viết $x_i + y_i + c_i$ modulo $2$, với $x_n = y_n = 0$. Hai bộ đếm và một con trỏ tới đầu vào là đủ, nên không gian là $O(\log n)$. Các số nhớ không được lưu giữ mà được tính lại cho mỗi chữ số.
:::

::: solution exr:spcx-l-complement
Đối với phần bù, hãy đổi chỗ “chấp nhận” và “bác bỏ”. Máy dừng trên mọi đầu vào, nên cách làm này đúng. Đối với hợp và giao, hãy chạy các máy cho $A$ và cho $B$ lần lượt và giữ câu trả lời thứ nhất trong trạng thái. Không gian là tổng của hai cận $O(\log n)$.

Đối với $\mathrm{NL}$, chứng minh thứ nhất thất bại. Nếu một máy không tất định có một nhánh chấp nhận và một nhánh bác bỏ trên $x$ thì máy chấp nhận $x$, và máy vẫn chấp nhận $x$ sau khi đổi chỗ. Kết quả cho $\mathrm{NL}$ là đúng, nhưng cần @thm:spcx-immerman-szelepcsenyi. Hai chứng minh kia vẫn dùng được.
:::

::: solution exr:spcx-tqbf-values
1. Đúng. Người chơi E lấy $y = x$. Với $x = 0$, mệnh đề tuyển thứ nhất có $\neg y$ đúng và mệnh đề tuyển thứ hai có $\neg x$ đúng. Với $x = 1$, mệnh đề tuyển thứ nhất có $x$ đúng và mệnh đề tuyển thứ hai có $y$ đúng.
2. Sai. Người chơi A lấy $x = 0$. Nếu E lấy $y = 0$, A lấy $z = 0$ và mệnh đề tuyển thứ nhất sai. Nếu E lấy $y = 1$, A lấy $z = 1$ và mệnh đề tuyển thứ hai sai.
3. Sai. Nếu $y = 0$, A lấy $x = 1$. Nếu $y = 1$, A lấy $x = z = 0$.
:::

::: solution exr:spcx-two-sat
*Bài toán thuộc $\mathrm{NL}$.* Lấy một công thức có các mệnh đề tuyển gồm không quá hai literal và đồ thị kéo theo của công thức đó. Công thức không thỏa được khi và chỉ khi có một biến $x$ sao cho đồ thị này có một đường đi từ $x$ tới $\neg x$ và một đường đi từ $\neg x$ tới $x$ (@prop:ckl-two-sat). Một máy với không gian lôgarit tìm được các cung của đồ thị này: có một cung từ $a$ tới $b$ nếu một trong các mệnh đề tuyển là $(\neg a \vee b)$, theo thứ tự bất kỳ. Một mệnh đề tuyển $(a)$ được xem là $(a \vee a)$. Một máy không tất định đoán $x$ rồi đoán hai đường đi, từng bước một, như trong chứng minh của @thm:spcx-path-nl-complete. Vậy tập các công thức không thỏa được thuộc $\mathrm{NL}$, và theo @thm:spcx-immerman-szelepcsenyi, tập các công thức thỏa được cũng vậy.

*Bài toán là NL-khó.* Cho $A \in \mathrm{NL}$. Phần bù của $A$ cũng thuộc $\mathrm{NL}$, nên có một phép quy dẫn không gian lôgarit đưa $x$ tới $\langle G, s, t \rangle$ sao cho $x \in A$ khi và chỉ khi *không* có đường đi nào từ $s$ tới $t$. Ta lấy một biến $x_v$ cho mỗi đỉnh $v$, mệnh đề tuyển $(\neg x_u \vee x_v)$ cho mỗi cạnh từ $u$ tới $v$, và các mệnh đề tuyển $(x_s)$ và $(\neg x_t)$. Nếu có một đường đi từ $s$ tới $t$ thì $x_s = 1$ buộc $x_v = 1$ dọc theo đường đi, trái với $(\neg x_t)$. Nếu không có đường đi nào từ $s$ tới $t$, đặt $x_v = 1$ đúng cho các đỉnh mà $s$ đi tới được. Phép gán này thỏa mãn mọi mệnh đề tuyển. Công thức được viết trong không gian lôgarit, và @prop:spcx-log-composition nối hai phép quy dẫn lại.
:::

::: solution exr:spcx-strongly-connected
*Bài toán thuộc $\mathrm{NL}$.* Một máy dùng hai bộ đếm để đi qua mọi cặp $(u, v)$ và đoán một đường đi cho mỗi cặp, như đối với $\mathrm{PATH}$. Máy bác bỏ nếu một phép đoán thất bại.

*Bài toán là NL-khó.* Ta quy dẫn $\mathrm{PATH}$ về bài toán này. Từ $\langle G, s, t \rangle$ ta được $G'$ bằng cách thêm các cạnh $v \to s$ và $t \to v$ với mọi đỉnh $v$. Nếu $G$ có một đường đi từ $s$ tới $t$ thì trong $G'$ có đường đi $u \to s \to \dots \to t \to v$ với mọi $u$ và $v$. Ngược lại, giả sử $G'$ liên thông mạnh. Khi đó $G'$ có một đường đi từ $s$ tới $t$ không lặp lại đỉnh nào. Đường đi này không dùng cạnh mới nào đi vào $s$ và không dùng cạnh mới nào đi ra từ $t$. Vậy đó là một đường đi trong $G$.
:::

::: solution exr:spcx-loglog
*Ít không gian.* Máy kiểm tra rằng cách viết nhị phân đầu tiên là $1$. Sau đó, với $i = 1, 2, \dots$, máy kiểm tra rằng cách viết nhị phân tiếp theo là $\operatorname{bin}(i + 1)$. Để làm việc này, máy đi qua các vị trí $r = 1, 2, \dots$ từ chữ số thấp nhất trở đi. Với mỗi vị trí, máy dùng một bộ đếm để tìm chữ số thứ $r$ tính từ cuối của cả hai cách viết nhị phân, và giữ số nhớ trong trạng thái của mình. Máy dừng ở lỗi đầu tiên. Nếu máy đang làm việc với cách viết nhị phân đứng sau $\operatorname{bin}(i)$ thì đầu vào bắt đầu bằng $w_i$, nên $n \geq i$. Các bộ đếm tăng tới nhiều nhất là $\ell(i) + 2$, và chúng cần $O(\log \ell(i)) = O(\log \log n)$ ô.

*Không chính quy.* Gọi $n_m$ là độ dài của $w_m$ tính theo bit. Khi đó $n_{m+1} - n_m = 2 (\ell(m + 1) + 1)$, và hiệu này tăng không bị chặn. Giả sử một ôtômat hữu hạn có $q$ trạng thái quyết định tập này. Trên một từ $w_m$ với $n_m \geq q$, ôtômat lặp lại một trạng thái, nên có một phần có độ dài $k$ với $1 \leq k \leq q$ có thể được lặp lại bao nhiêu lần tùy ý. Vậy tập này có các từ với các độ dài $n_m, n_m + k, n_m + 2k, \dots$, và các độ dài kề nhau hơn kém nhau không quá $q$. Mâu thuẫn.
:::

::: solution exr:spcx-complete-sets
1. Một máy phổ dụng (@cor:tihi-universal) mô phỏng $t$ bước của $M_\alpha$ trên $x$ trong thời gian đa thức theo $|\alpha| + |x| + t$, nên $K_{\mathrm{P}} \in \mathrm{P}$. Giả sử $M_\alpha$ quyết định $A$ trong không quá $n^k + k$ bước. Hàm $x \mapsto \langle \langle \alpha, x \rangle, 1^{n^k + k} \rangle$ là một phép quy dẫn. Từ $\alpha$ là cố định, và một bộ đếm có $O(\log n)$ chữ số kiểm soát số các chữ số một.

2. Nếu $\mathrm{L} = \mathrm{P}$ thì $K_{\mathrm{P}} \in \mathrm{L}$. Nếu $K_{\mathrm{P}} \in \mathrm{L}$ thì mỗi $A \in \mathrm{P}$ thuộc $\mathrm{L}$ theo @prop:spcx-log-composition.

3. Gọi $K_{\mathrm{NL}}$ là tập mọi $\langle \langle \alpha, x \rangle, 1^s \rangle$ mà $N_\alpha$ chấp nhận $x$ trên một nhánh mà mọi cấu hình, khi được viết thành từ trên $\{0, 1\}$ theo một mã cố định, có độ dài không vượt quá $\ell(s)$. Một máy không tất định giữ một từ như vậy, đoán các lựa chọn của $N_\alpha$, và tìm các bước trong bảng của $\alpha$ trên băng đầu vào. Có ít hơn $4s$ từ như vậy, nên máy dừng sau $4s$ bước. Tất cả những việc này cần $O(\log n)$ ô. Bây giờ giả sử $N_\alpha$ quyết định $A$ trong không gian $O(\log n)$. Các cấu hình của $N_\alpha$ là các từ có độ dài không vượt quá $k \, \ell(n) + k$ với một hằng số $k$. Vậy ta lấy $s = (2n + 2)^{2k}$, vì $\ell(s)$ ít nhất bằng số này với $n \geq 1$.

Một cận cho số ô của $N_\alpha$ là chưa đủ, vì bảng chữ cái của $N_\alpha$ có thể lớn. Một ô của $N_\alpha$ có thể cần khoảng $\log |\alpha|$ ô của máy mô phỏng. Tích $\log |\alpha| \cdot \log s$ có thể có cỡ $\log^2 n$, và đại lượng này không phải là $O(\log n)$.
:::

::: solution exr:spcx-nspace-hierarchy
Gọi $U$ là máy không tất định sau đây. Trên một đầu vào $w$ có độ dài $n$, máy đánh dấu $g(n)$ ô. Trên các ô này, máy mô phỏng máy không tất định $N_w$ trên $w$, với cách mã hóa trong chứng minh của @thm:spcx-hierarchy, và máy đoán các lựa chọn. Máy bác bỏ nếu cần nhiều ô hơn hoặc nếu một bộ đếm đạt tới $(n + 2) \, 2^{g(n)}$. Gọi $B'$ là tập mà $U$ quyết định. Khi đó $B' \in \mathrm{NSPACE}(g)$. Theo @thm:spcx-immerman-szelepcsenyi, phần bù $B$ của tập này cũng thuộc $\mathrm{NSPACE}(g)$.

Giả sử $N$ quyết định $B$ trong không gian $c_0 f(n)$, và gọi $u$ là mô tả của máy này. Lấy $w = u10^j$. Như trong chứng minh của @thm:spcx-hierarchy, với $j$ đủ lớn, các nhánh của $N$ trên $w$ nằm gọn trong $g(n)$ ô. Nếu $N$ chấp nhận $w$ thì theo @lem:spcx-configurations, có một nhánh chấp nhận với ít hơn $(n + 2) \, 2^{g(n)}$ bước. Vậy $U$ chấp nhận $w$ khi và chỉ khi $N$ chấp nhận $w$. Điều này nói rằng $w \in B'$ khi và chỉ khi $w \in B$, mâu thuẫn. Quan hệ bao hàm đúng vì $f(n) = O(g(n))$.
:::

::: solution exr:spcx-padding
Giả sử $N$ quyết định $A \in \mathrm{NSPACE}(n)$. Gọi $A'$ là tập các từ $x' = \langle x, 1^{2^{|x|}} \rangle$ với $x \in A$. Các phần tử của tập này có độ dài $n' > 2^{|x|}$, nên $|x| < \log n'$. Một máy không tất định kiểm tra dạng của đầu vào bằng các bộ đếm có $O(\log n')$ chữ số. Trước hết máy kiểm tra rằng $|x| \leq \log n'$, sau đó máy chạy $N$ trên $x$ trong $O(|x|)$ ô. Vậy $A' \in \mathrm{NL}$.

Theo giả thiết, một máy tất định $V$ quyết định $A'$ trong không gian $O(\log n')$. Để quyết định $A$ từ $x$ với $n = |x|$, hãy mô phỏng $V$ trên $x'$ mà không viết $x'$ ra. Vị trí $i$ của đầu đọc trên băng đầu vào của $V$ là một số có $O(n)$ chữ số, và chữ cái ở vị trí $i$ được suy ra từ $i$, $n$ và $x$. Các băng làm việc của $V$ cần $O(\log n') = O(n)$ ô. Vậy $A \in \mathrm{SPACE}(n)$.
:::

::: solution exr:spcx-mod-three-game
Với thứ tự $\forall \exists$: E có chiến lược thắng khi và chỉ khi $3$ chia hết $m$. Gọi $W_j$ là tập các tổng modulo $3$ mà từ đó E có thể thắng nếu còn $j$ cặp chưa chơi. Khi đó $W_0 = \{0\}$. Nếu A chọn $0$, E có thể cộng $0$ hoặc $1$. Nếu A chọn $1$ thì tổng tăng thêm $1$ hoặc $2$, tùy theo E. Vậy $r \in W_{j+1}$ khi và chỉ khi một trong hai số $r, r + 1$ thuộc $W_j$ và một trong hai số $r + 1, r + 2$ thuộc $W_j$. Nếu $W_j$ có đúng một phần tử $w$ thì điều này chỉ đúng khi $r + 1 = w$. Bằng quy nạp, $W_j = \{-j\}$. Trò chơi bắt đầu với $r = 0$, nên E thắng khi và chỉ khi $m$ chia hết cho $3$. Chiến lược là đáp lại bằng $x_{2i} = 1 - x_{2i-1}$, để mỗi cặp cộng thêm $1$.

Với thứ tự $\exists \forall$: bây giờ $r \in W_{j+1}$ khi và chỉ khi cả hai số $r, r + 1$ thuộc $W_j$ hoặc cả hai số $r + 1, r + 2$ thuộc $W_j$. Vì $W_0$ có đúng một phần tử nên $W_1$ rỗng, và mọi tập sau đó cũng rỗng. Vậy A có chiến lược thắng với mỗi $m \geq 1$.
:::

::: solution exr:spcx-power-sums
Nếu $i = 0$ thì tổng là $p \cdot 1 = 0$. Cho $i \geq 1$. Khi đó số hạng ứng với $\lambda = 0$ là $0$. Nếu $p - 1$ chia hết $i$ thì mỗi số hạng khác là $1$ theo định lý Fermat, nên tổng là $p - 1 = -1$. Nếu $p - 1$ không chia hết $i$, ta viết $i = k(p - 1) + r$ với $1 \leq r \leq p - 2$. Khi đó $\lambda^i = \lambda^r$ với $\lambda \neq 0$, và tổng là $S_r = 0$ theo chứng minh của @lem:spcx-dirty-sum. Vậy tổng là $-1$ nếu $i \geq 1$ và $p - 1$ chia hết $i$, và là $0$ trong các trường hợp còn lại.

Với $P(x) = x^{p-1}$, ta viết $P(\lambda \tau + v) = \sum_i c_i \lambda^i$ với $c_0 = v^{p-1}$ và $c_{p-1} = \tau^{p-1}$. Tổng lấy trên $\lambda \neq 0$ là $-c_0 - c_{p-1} = -P(v) - P(\tau)$. Vậy với bậc $p - 1$, công thức trong bổ đề sai lệch đúng một số hạng $-P(\tau)$.
:::

::: solution exr:spcx-squaring
1. Khi thay mỗi bình phương bằng $EE$, một biểu thức có độ dài $n$ trở thành một biểu thức có độ dài không vượt quá $2^n$ và cho một ôtômat không tất định có $2^{O(n)}$ trạng thái. Một máy không tất định chỉ ra rằng hai biểu thức khác nhau: máy đoán một từ, lần lượt từng chữ cái, và giữ cho cả hai ôtômat tập các trạng thái có thể đi tới. Máy chấp nhận nếu tại một thời điểm nào đó, đúng một trong hai tập có một trạng thái chấp nhận. Một bộ đếm dừng máy sau số bước bằng số các cặp tập như vậy. Không gian là $2^{O(n)}$, và theo @thm:spcx-savitch, điều này vẫn đúng khi không có phép đoán.

2. Đặt $S = 2^N$, số này ít nhất bằng $n + 2$ với $c \geq 1$. Một cấu hình là một từ có $S$ ký hiệu, trong đó ô có đầu đọc mang một ký hiệu cho cặp (trạng thái, chữ cái). Các ký hiệu này và $\#$ tạo thành $\Delta$. Lần chạy của $M$ trên $x$ cho từ $\#C_0\#C_1\#\dots$, và sau khi máy dừng, cấu hình lặp lại. Ký hiệu đứng sau một ký hiệu $b$ đúng $S + 1$ vị trí, trong đó $b$ có hai ký hiệu kề là $a$ và $c$, là $\varphi(a, b, c)$ với một hàm cố định $\varphi$, và $\varphi(a, \#, c) = \#$. Vậy $x \notin A$ khi và chỉ khi có một từ bắt đầu bằng $\#C_0\#$, tuân theo quy tắc $\varphi$, và có một ký hiệu mang trạng thái bác bỏ. Biểu thức $E_x$ là hợp của các biểu thức cho những từ vi phạm một trong các điều kiện này. Nhờ các bình phương, $E^K$ có độ dài $O(|E| \log K)$, theo các chữ số nhị phân của $K$.

- *Quá ngắn:* $(\Delta \cup \varepsilon)^{S+1}$.
- *Bắt đầu sai:* ở đây $n \geq 1$. Lấy $\Delta^i (\Delta \setminus \{c_i\}) \Delta^*$ cho $n + 1$ ký hiệu đầu tiên $c_0 = \#, c_1, \dots, c_n$ của $\#C_0$. Sau đó là $\Delta^{n+1} (\Delta \cup \varepsilon)^{S - n - 1} (\Delta \setminus \{\text{ký hiệu trống}\}) \Delta^*$ và $\Delta^{S+1} (\Delta \setminus \{\#\}) \Delta^*$.
- *Bước sai:* $\Delta^* \, a b c \, \Delta^{S-1} \, d \, \Delta^*$ với mọi $a, b, c, d$ thỏa mãn $d \neq \varphi(a, b, c)$.
- *Không bác bỏ:* $(\Delta \setminus R)^*$, trong đó $R$ là tập các ký hiệu mang trạng thái bác bỏ.

Mục thứ hai có $n + 1$ biểu thức có độ dài $O(n)$, và các biểu thức khác có độ dài $O(N)$. Vậy $E_x$ có độ dài $O(n^2)$ và được viết trong thời gian đa thức. Biểu thức này mô tả $\Delta^*$ khi và chỉ khi không có từ nào thỏa mãn mọi điều kiện, tức là khi và chỉ khi $x \in A$.

3. Theo @thm:spcx-hierarchy, có một tập $A \in \mathrm{SPACE}(2^n)$ không thuộc $\mathrm{SPACE}(2^{n/2})$, với các cận được làm tròn. Một máy một băng quyết định tập này với $2^{n+c}$ ô: đầu vào và các băng làm việc là các rãnh của băng đó. Ta cố định $A$, máy này, và bảng chữ cái $\Delta$ của máy theo phần 2. Nếu $\mathrm{EQ}_\Delta \in \mathrm{SPACE}(2^{n^{1/3}})$ thì ta quyết định $A$ bằng cách viết $E_x$ và so sánh biểu thức này với $\Delta^*$. Vì $|E_x| = O(n^2)$, việc này cần không gian $2^{O(n^{2/3})} = o(2^{n/2})$, mâu thuẫn. Mỗi đa thức không vượt quá $2^{n^{1/3}}$ với $n$ đủ lớn, nên $\mathrm{EQ}_\Delta \notin \mathrm{PSPACE}$ với $\Delta$ này. Kết quả này lấy từ [@meyerstockmeyer1972].
:::

::: solution exr:spcx-three-registers
Ta dùng quy nạp theo độ sâu. Nếu $f$ là một biến hoặc là $1$ thì một lệnh $R_i \leftarrow R_i + R_j \cdot f$ là đủ. Với $g \oplus h$, ta chạy các chương trình cho $g$ và cho $h$, với không quá $2 \cdot 4^{d-1}$ lệnh. Với $\neg g = g \oplus 1$, ta chạy chương trình cho $g$ và thêm lệnh $R_i \leftarrow R_i + R_j$.

Với $g \wedge h$, gọi $k$ là chỉ số thứ ba. Ta chạy lần lượt bốn chương trình sau đây, các chương trình này tồn tại theo giả thiết quy nạp:
$$ R_k \mathrel{+}= R_j g , \qquad R_i \mathrel{+}= R_k h , \qquad R_k \mathrel{+}= R_j g , \qquad R_i \mathrel{+}= R_k h . $$
Gọi $r_i, r_j, r_k$ là các nội dung lúc đầu. Sau hai chương trình đầu, $R_k = r_k + r_j g$ và $R_i = r_i + r_k h + r_j g h$. Chương trình thứ ba trả lại $R_k = r_k$, vì $2 r_j g = 0$. Chương trình cuối cùng cho $R_i = r_i + r_j g h$. Tổng cộng có không quá $4 \cdot 4^{d-1} = 4^d$ lệnh. Các thanh ghi $R_j$ và $R_k$ chứa các giá trị cũ của chúng.

Để tính giá trị của $f$, bắt đầu với $R_1 = 0$ và $R_2 = 1$ rồi chạy chương trình cho $i = 1$, $j = 2$. Cuối cùng $R_1 = f(x)$. Bộ nhớ chứa ba bit và số thứ tự của lệnh hiện tại, số này có không quá $2d + 1$ chữ số. Từ số này và công thức, ta tìm được lệnh. Vậy với độ sâu $O(\log n)$, không gian là $O(\log n)$. Cách dựng này lấy từ [@benorcleve1992], và là một cách làm cùng loại, có trước phương pháp trong @sec:spcx-tree.
:::

::: solution exr:spcx-one-tape-tree
1. Các khối của băng không trống lúc đầu, nhưng máy mô phỏng đọc nội dung ban đầu của chúng trên băng đầu vào của mình. Gọi $q(i)$ là khối lúc bắt đầu khoảng $i$. Khoảng $i$ cần trạng thái và vị trí từ $i - 1$, và cần các khối $q(i) - 1$, $q(i)$, $q(i) + 1$. Bản ghi của $i - 1$ có các khối $q(i-1) - 1$, $q(i-1)$, $q(i-1) + 1$, và $|q(i) - q(i-1)| \leq 1$. Vậy trong ba khối cần có, bản ghi này thiếu nhiều nhất một khối. Khối đó lấy từ khoảng cuối cùng trước đó có khối này, hoặc lấy từ đầu vào. Vậy mỗi khoảng có không quá hai con. Bằng cách tương tự, với một máy có $k$ băng làm việc, mỗi khoảng có không quá $k + 1$ con.

2. Đặt $b_0 = \sqrt{T \log T}$, khi đó $b_0 \geq 8$. Nếu $b \geq b_0$ thì số hạng thứ nhất đủ lớn. Cho $2 \leq b < b_0$. Hàm $\frac{\log b}b$ tăng cho đến $b = e$ rồi giảm, nên trên miền này giá trị nhỏ nhất của hàm đạt tại một đầu mút. Giá trị của hàm là $\frac12$ tại $2$ và cũng là $\frac12$ tại $4$, và nhỏ hơn tại $b_0 \geq 8$. Vậy
$$ \frac Tb \log b \geq T \, \frac{\log b_0}{b_0} \geq \frac{T \cdot \frac12 \log T}{\sqrt{T \log T}} = \tfrac12 \sqrt{T \log T} . $$
:::

::: solution exr:spcx-one-tape-root
Đặt $t = c \, T(n)$ là một cận cho số bước của $M$, và đặt $b = \lceil \sqrt t \, \rceil$.

*Ít lần vượt qua.* Với $0 \leq r < b$, lấy các ranh giới ở bên trái các ô $r + qb$, với mọi số nguyên $q$. Một bước vượt qua không quá một ranh giới của băng. Vậy tổng số lần vượt qua ứng với $b$ giá trị của $r$ không vượt quá $t$, và có một $r$ ứng với không quá $t / b \leq \sqrt t$ lần vượt qua. Với $r$ này, *danh sách* $\Lambda$ chứa, cho mỗi ranh giới có lần vượt qua, từ trái sang phải, các trạng thái của $M$ tại các lần vượt qua theo thứ tự thời gian. Danh sách này cũng đánh dấu mảnh có đầu đọc lúc xuất phát. Danh sách có $O(\sqrt t)$ ký hiệu của một bảng chữ cái cố định.

*Kiểm tra một mảnh.* Một mảnh là phần băng nằm giữa hai ranh giới kề nhau, gồm $b$ ô. Với một danh sách cho trước, máy mô phỏng $M$ trên một mảnh, với nội dung ban đầu lấy từ đầu vào. Trong mảnh xuất phát, máy bắt đầu với bước đầu tiên của $M$. Trong một mảnh ở bên phải mảnh xuất phát, lần đầu tiên đầu đọc đi vào qua ranh giới bên trái, với trạng thái đầu tiên được ghi tại ranh giới đó. Phía bên kia là đối xứng. Khi đầu đọc rời mảnh qua một ranh giới, trạng thái của máy phải là trạng thái tiếp theo được ghi tại ranh giới đó, và đầu đọc trở lại qua cùng ranh giới đó với trạng thái tiếp sau nữa. Vậy thứ tự của các lần vượt qua tại hai ranh giới được xác định. Phép kiểm tra thất bại nếu một trạng thái sai hoặc thiếu, nếu cuối cùng còn thừa mục trong danh sách, hoặc nếu có nhiều hơn $t$ bước. Ta nói một mảnh *dừng* nếu $M$ dừng trong mảnh đó. Khi đó cũng không được còn thừa mục nào.

*Mọi danh sách.* Máy đi qua mọi $r$ và mọi danh sách có không quá $\sqrt t$ trạng thái, cho đến khi mọi mảnh đều qua được phép kiểm tra và đúng một mảnh dừng. Máy đưa ra câu trả lời của $M$ trong mảnh này. Máy tìm được một danh sách như vậy, vì danh sách thật ứng với $r$ tốt nói trên qua được phép kiểm tra.

*Câu trả lời đúng.* Một danh sách qua được phép kiểm tra có thể không phải là danh sách thật. Nhưng bằng quy nạp, trong khi đầu đọc thật ở trong một mảnh, phép mô phỏng của mảnh này thực hiện cùng những bước đó. Lúc đầu, khẳng định này đúng. Khi đầu đọc thật rời một mảnh với một trạng thái $q$, phép kiểm tra đã thấy $q$ là mục tiếp theo cho ranh giới này. Mảnh kề bên đang chờ ở cùng mục đó, nên phép mô phỏng của mảnh này tiếp tục với trạng thái $q$, và với nội dung mà lần chạy thật đã để lại ở mảnh đó. Vậy mảnh mà $M$ dừng trong đó cũng là một mảnh dừng theo phép kiểm tra. Chỉ có một mảnh như vậy, nên câu trả lời là câu trả lời thật.

*Không gian.* Danh sách, một mảnh và các bộ đếm cần $O(\sqrt t)$ ô. Vậy $A \in \mathrm{SPACE}(\sqrt T)$. Một bản thảo chưa bình duyệt ngày 25 tháng 9 năm 2026 khẳng định đạt được không gian $T^{2/5}$ cho một băng, sai khác các lũy thừa của $\log T$ [@openai2026onetape]. Vào ngày 24 tháng 12 năm 2026, khẳng định này vẫn chưa qua phản biện.
:::

::: solution exr:spcx-count-calls
Các số là $1, 17, 273, 4369, 69\,905$. Một lần gọi ở một đỉnh trong tạo ra $2 \cdot 2 \cdot (p - 1) = 16$ lần gọi cho hai con của đỉnh đó. Vậy số $N_h$ thỏa mãn $N_0 = 1$ và $N_{h+1} = 1 + 16 N_h$, và từ đó $N_h = \frac{16^{h+1} - 1}{15}$. Phép kiểm thử `TestRegisters` kiểm tra điều này cho các cây ngẫu nhiên và các nội dung ngẫu nhiên của các thanh ghi. Một cây có chiều cao $h$ có $2^{h+1} - 1$ đỉnh, nên thời gian vào khoảng lũy thừa bậc bốn của kích thước cây.

Với $p = 3$, lấy hàm $f(x, y) = xy$, hai lá có các bit $0$ và $0$, và $X = Y = 1$, $Z = 0$. Với $\lambda = 1$ và $\lambda = 2$, tích $XY$ là $1$ và $4 = 1$. Vậy $Z$ trở thành $-2 = 1$, nhưng giá trị của đỉnh là $0$. Bậc $2$ không nhỏ hơn $p - 1 = 2$.
:::

::: solution exr:spcx-lean-sum
Tổng lấy trên mọi $x$, kể cả $x = 0$, là $0$: đổi thứ tự của hai tổng và dùng các tổng của các lũy thừa. Sau đó chuyển số hạng ứng với $x = 0$ sang vế kia.

```lean
import Mathlib.Algebra.Polynomial.Eval.Degree
import Mathlib.FieldTheory.Finite.Basic

open Polynomial

theorem sum_eval (p : ℕ) [Fact p.Prime] (P : (ZMod p)[X]) (h : P.natDegree < p - 1) :
    ∑ x ∈ Finset.univ.erase 0, P.eval x = -P.eval 0 := by
  have all : ∑ x : ZMod p, P.eval x = 0 := by
    simp_rw [eval_eq_sum_range]
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun i hi => ?_
    have hi' := Finset.mem_range.mp hi
    rw [← Finset.mul_sum, FiniteField.sum_pow_lt_card_sub_one, mul_zero]
    rw [ZMod.card]
    omega
  rw [← Finset.sum_erase_add _ _ (Finset.mem_univ 0)] at all
  exact eq_neg_of_add_eq_zero_left all
```
:::
