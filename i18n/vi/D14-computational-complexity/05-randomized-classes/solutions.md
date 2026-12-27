---
title: "Lời giải"
source: content/D14-computational-complexity/05-randomized-classes/solutions.md
source_hash: "3a19d8cb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bppr-opening
1. Mỗi phần tử của $Dr$ là $r_1 + r_2 + r_3$. Tổng này chỉ bằng $0$ khi $r = (0, 0, 0)$. Vậy có một vectơ không tìm ra lỗi.
2. Với một $r \neq 0$ cố định, có các ma trận $D \neq 0$ với $Dr = 0$. Một đối thủ biết $r$ có thể lấy $C = AB - D$ với một ma trận $D$ như vậy.
3. Nhiều nhất một trong mười giá trị của $r_j$ cho $(Dr)_i = 0$. Vậy phép kiểm tra tìm ra lỗi với xác suất ít nhất là $\frac{9}{10}$.
:::

::: answer chk:bppr-classes
1. Có. Chạy máy $7$ lần và chấp nhận nếu có một lần chạy chấp nhận. Một từ $x \in A$ bị bỏ sót với xác suất không vượt quá $0.9^7 = 0.478\ldots < \frac12$.
2. Với $\mathrm{BPP}$ và $\mathrm{ZPP}$: đổi hai câu trả lời “chấp nhận” và “bác bỏ” cho nhau. Với $\mathrm{RP}$, hai điều kiện là khác nhau. Với $\mathrm{PP}$, giá trị $\frac12$ rơi vào phía không đúng.
3. Xác suất này không vượt quá $\frac{1}{10}$, theo bất đẳng thức Markov.
:::

::: answer chk:bppr-amplify
1. Xác suất sai không vượt quá $\exp(-2k \cdot \frac{1}{16}) = e^{-k/8}$. Giá trị này nhỏ hơn $e^{-10}$ với $k = 81$.
2. Bất đẳng thức Hoeffding cần các biến độc lập. Với cùng các kết quả tung, mọi lần chạy cho cùng một câu trả lời, và việc bỏ phiếu không thay đổi gì.
3. Ta có $Y = A$ và $N = \overline{A}$.
:::

::: answer chk:bppr-identity
1. Các cổng $x$, $x \times x$, bình phương của cổng này, bình phương một lần nữa, và tổng của cổng sau cùng với $x$ cho $x^8 + x$.
2. Mọi đa thức khác $0$ có hệ số tự do bằng $0$, chẳng hạn $x_1$.
3. Giá trị theo modulo $1$ luôn là $0$, nên vòng này không phát hiện được gì. Định lý không bị ảnh hưởng, vì chứng minh chỉ tính những vòng mà $k$ là một số nguyên tố không phải là ước của $v$.
:::

::: answer chk:bppr-sigma-two
1. Nếu $a$ là từ còn thiếu, thì hai tập được tịnh tiến cùng thiếu một từ khi và chỉ khi $a \oplus u_1 = a \oplus u_2$, tức là $u_1 = u_2$. Đó là $16$ trong $256$ cặp.
2. Với các từ thuộc $A$, trong cận $2^m \cdot m^{-m} < 1$. Với các từ không thuộc $A$, trong $m \cdot |S_x| < 2^m$.
3. Định lý cho $\mathrm{NP} \subseteq \mathrm{BPP} \subseteq \Pi_2^p$. Nhưng quan hệ $\mathrm{NP} \subseteq \Pi_2^p$ đúng mà không cần giả thiết nào: đặt ở phía trước một lượng từ $\forall$ mà từ của lượng từ này không được dùng.
:::

::: answer chk:bppr-walks
1. Ma trận có cả bốn phần tử bằng $1$, với các trị riêng $2$ và $0$. Vậy $\lambda(G) = 0$.
2. Ma trận chỉ đối xứng với một đồ thị vô hướng. Chứng minh về khe dùng các vectơ riêng trực chuẩn và các tổng bình phương. Hơn nữa, trong một đồ thị có hướng, hành trình có thể rời khỏi các đỉnh mà từ đó tới được $t$.
3. Một khối bắt đầu tại nơi khối trước đã kết thúc, và đó có thể là bất kỳ đỉnh nào của $C$.
:::

::: answer chk:bppr-expanders
1. Ta có đúng $e(S, V) = d |S|$, vì căn bậc hai trong cận thứ nhất là $0$. Đây là định nghĩa của một đồ thị $d$-chính quy.
2. Không. Trị riêng thứ hai $2 \cos \frac{2 \pi}{n}$ tiến tới $2$, nên $\lambda / d$ tiến tới $1$.
3. Ta có $n = 3$. Chín đỉnh có các số thứ tự $0, \dots, 8$, và $s_0 = s_1 = s_2 = s_3 = 2$, $s_4 = 1$.
:::

::: answer chk:bppr-gabber-galil
1. Trong hàng: $(0, 1)$, $(2, 1)$, và hai lần $(1, 1)$, vì $2y + 1 = 3 \equiv 0$. Trong cột: $(1, 0)$, $(1, 2)$, và hai lần $(1, 1)$.
2. Ở đẳng thức $F(0, 0) = 0$. Mọi ánh xạ đưa điểm $(0, 0)$ tới chính điểm đó, và không trọng số nào giúp được ở điểm này.
3. Chỉ mục 1 của trường hợp cuối cùng cho giá trị lớn hơn $3.525$. Trong mục đó $K(z) = \frac{3}{\sqrt 2} \cos \alpha + \frac{2}{\sqrt 2} \cos \beta$, nên $\alpha$ và $\beta$ gần $0$. Đó là các điểm mà $|a|$ và $|b|$ nhỏ so với $n$.
:::

::: answer chk:bppr-coins
1. Số đồng xu $L$ không vượt quá $3 \log n$, nên có không quá $n^3$ lần chạy.
2. Có $2^{(\log n)^2} = n^{\log n}$ từ gồm các kết quả tung, và thời gian là khoảng $n^{\log n + 2}$. Thời gian này lớn hơn mọi đa thức.
3. Không suy ra được từ các định lý của chương này. Tập $\mathrm{PIT}$ thuộc $\mathrm{coRP}$, nhưng chưa ai biết tập này có đầy đủ cho $\mathrm{BPP}$ hay không.
:::

::: answer chk:bppr-link-mixing
1. Số này là $1$. Sau một bước, phân phối là đều. Ở thời điểm $0$, khoảng cách là $\frac12 > \frac14$.
2. Không có khuyên thì $G$ có thể là hai phía, như một cạnh hoặc một chu trình có độ dài chẵn. Khi đó hành trình đổi phía ở mỗi bước, và phân phối của hành trình không bao giờ tới gần phân phối đều.
:::

## Bài tập

::: solution exr:bppr-freivalds-error
1. Trong chứng minh của @prop:bppr-freivalds, cố định mọi phần tử trừ $r_j$. Nhiều nhất một trong $2^b$ giá trị của $r_j$ làm cho $(Dr)_i = 0$. Vậy một lần kiểm tra bỏ sót lỗi với xác suất không vượt quá $2^{-b}$.
2. Một lần kiểm tra cần $3n^2$ phép nhân, tức là $3 \cdot 10^6$, và $30$ lần kiểm tra cần $9 \cdot 10^7$ phép nhân. Cả hai cách có xác suất sai không vượt quá $2^{-30}$. Nhưng với $b = 30$, các số trong $Br$ và $A(Br)$ dài thêm $30$ chữ số nhị phân. Trên một máy tính với các từ gồm $64$ bit, một lần kiểm tra với $b$ lớn nhanh hơn, miễn là các số còn nằm gọn trong một từ.
:::

::: solution exr:bppr-rp-closure
Gọi $M_A$ và $M_B$ là các máy. Với hợp, chạy cả hai máy với các đồng xu mới, và chấp nhận nếu một trong hai máy chấp nhận. Một từ $x \in A \cup B$ được một trong hai máy chấp nhận với xác suất ít nhất là $\frac12$. Một từ $x$ nằm ngoài cả hai tập không bao giờ được chấp nhận.

Với giao, chạy $M_A$ hai lần và $M_B$ hai lần. Chấp nhận nếu ít nhất một lần chạy của $M_A$ và ít nhất một lần chạy của $M_B$ chấp nhận. Với $x \in A \cap B$, việc này xảy ra với xác suất ít nhất là $\frac34 \cdot \frac34 = \frac{9}{16} > \frac12$. Nếu $x$ không thuộc một trong hai tập, thì máy cho tập đó không bao giờ chấp nhận.
:::

::: solution exr:bppr-bpp-complement
Đổi trạng thái chấp nhận và trạng thái bác bỏ cho nhau. Với $\mathrm{BPP}$, xác suất chấp nhận trở thành $1 - q$, và hai điều kiện $q \geq \frac23$ và $q \leq \frac13$ đổi vai trò cho nhau. Với $\mathrm{ZPP}$, câu trả lời “?” được giữ nguyên, và hai câu trả lời kia vẫn không bao giờ sai.

Với $\mathrm{RP}$, máy mới luôn chấp nhận một từ $x \notin A$, nhưng máy cũng có thể chấp nhận một từ $x \in A$, với xác suất có thể lên tới $\frac12$. Với $\mathrm{PP}$, máy mới chấp nhận $x \notin A$ với xác suất ít nhất là $\frac12$, nhưng định nghĩa đòi hỏi xác suất lớn hơn $\frac12$.
:::

::: solution exr:bppr-runs
Xác suất sai không vượt quá $e^{-2k/36} = e^{-k/18}$. Ta cần $\frac{k}{18} \geq 9 \ln 10 = 20.72\ldots$, nên $k \geq 373.02$. Vậy $374$ lần chạy là đủ.

Hàm `VoteError` cho các giá trị chính xác. Với $k$ lẻ, xác suất sai giảm khi $k$ tăng, và số lẻ $k$ đầu tiên có xác suất sai không vượt quá $10^{-9}$ là $305$. Phép kiểm thử `TestVote` kiểm tra điều này.
:::

::: solution exr:bppr-weak-rp
1. Chạy máy $n$ lần và chấp nhận nếu có một lần chạy chấp nhận. Với $x \in A$, xác suất để mọi lần chạy đều bác bỏ không vượt quá $\bigl( 1 - \frac1n \bigr)^n \leq \frac1e < \frac12$. Một từ $x \notin A$ không bao giờ được chấp nhận.
2. Chạy máy $n^c$ lần. Khi đó $\bigl( 1 - n^{-c} \bigr)^{n^c} \leq \frac1e$.
3. Ta cần khoảng $2^n$ lần chạy, và số này không phải là đa thức. Thật vậy, mỗi tập trong $\mathrm{NP}$ có một máy không bao giờ chấp nhận sai và chấp nhận mỗi từ thuộc tập với xác suất ít nhất là $2^{-q(n)}$ với một đa thức $q$: chọn một chứng chỉ bằng các đồng xu.
:::

::: solution exr:bppr-zpp-root
1. Có $\frac{p - 1}{2}$ số không phải là số chính phương theo modulo $p$, và mọi số này nhỏ hơn $p \leq 2^\tau$. Vì $\tau$ nhỏ nhất và $p$ lẻ, ta có $2^\tau < 2p$. Với $p = 3$, ta có $2^\tau = 4$ và xác suất là $\frac14$. Với $p \geq 5$, xác suất lớn hơn $\frac{p - 1}{4p} \geq \frac15$. Trong mỗi trường hợp, xác suất ít nhất là $\frac16$.
2. Trước hết máy kiểm tra xem $p$ có phải là số nguyên tố hay không, trong thời gian đa thức [@agrawal2004], và xem $a$ có phải là một số chính phương khác $0$ hay không, bằng điều kiện $a^{(p - 1)/2} \equiv 1$. Nếu một trong hai điều kiện không đúng, máy bác bỏ. Sau đó máy chọn $z$ nhiều nhất $4$ lần và kiểm tra mỗi $z$ bằng lũy thừa $z^{(p - 1)/2}$. Nếu không lần chọn nào tốt, máy trả lời “?”. Xác suất của việc này không vượt quá $\bigl( \frac56 \bigr)^4 = 0.482\ldots < \frac12$. Với một $z$ tốt, máy tính một căn bậc hai $b$ bằng thuật toán Tonelli. Hai căn bậc hai là $b$ và $p - b$. Máy lấy số nhỏ hơn và xem chữ số thứ $i$. Câu trả lời này luôn đúng.
3. Số lần chọn cho đến $z$ tốt đầu tiên có trung bình không vượt quá $6$. Vậy thời gian trung bình không vượt quá sáu lần thời gian của một lần chọn cùng với phép kiểm tra, cộng với thời gian cho phần còn lại.
:::

::: solution exr:bppr-np-in-bpp
Quan hệ $\mathrm{RP} \subseteq \mathrm{NP}$ luôn đúng. Lớp $\mathrm{RP}$ đóng với các phép quy dẫn trong thời gian đa thức, nên với quan hệ bao hàm còn lại chỉ cần chứng minh $\mathrm{SAT} \in \mathrm{RP}$ [@ko1982].

Cho $M$ là một máy cho $\mathrm{SAT} \in \mathrm{BPP}$. Cho $\varphi$ có $m \geq 1$ biến. Bằng cách bỏ phiếu với đủ nhiều lần chạy, một số lần đa thức theo $m$, ta được một máy $M'$ có xác suất sai không vượt quá $\frac{1}{2m}$ trên mỗi câu hỏi dưới đây.

Máy mới gán giá trị cho các biến, lần lượt từng biến một. Khi $x_1, \dots, x_{i - 1}$ đã có giá trị, máy mới hỏi $M'$ xem công thức với các giá trị này và $x_i = 1$ có thỏa được hay không. Nếu câu trả lời là “có”, máy đặt $x_i = 1$, còn nếu câu trả lời là “không”, máy đặt $x_i = 0$. Cuối cùng máy tính giá trị của $\varphi$ với phép gán thu được, và chấp nhận khi và chỉ khi giá trị này là đúng.

Nếu $\varphi$ không thỏa được, máy không bao giờ chấp nhận. Cho $\varphi$ thỏa được. Nếu cả $m$ câu trả lời của $M'$ đều đúng, thì ở mỗi bước công thức vẫn thỏa được, và phép gán cuối cùng là tốt. Xét câu hỏi đầu tiên có câu trả lời sai. Cho đến lúc đó, các câu hỏi là những câu hỏi của lần chạy không có câu trả lời sai, tức là $m$ công thức cố định. Vậy theo cận hợp, xác suất để có một câu trả lời sai không vượt quá $m \cdot \frac{1}{2m} = \frac12$.
:::

::: solution exr:bppr-pp-complement
1. Giả sử có $N$ từ trong $2^m$ từ gồm các kết quả tung dẫn $M$ tới việc chấp nhận. Máy mới chấp nhận với xác suất $q' = \frac{N}{2^m} \bigl( 1 - 2^{-m} \bigr)$. Nếu $x \in A$, thì $N \geq 2^{m - 1} + 1$ và
$$ q' \geq \Bigl( \frac12 + 2^{-m} \Bigr) \bigl( 1 - 2^{-m} \bigr) = \frac12 + 2^{-m - 1} - 2^{-2m} > \frac12 , $$
vì $m + 1 < 2m$. Nếu $x \notin A$, thì $N \leq 2^{m - 1}$ và $q' \leq \frac12 (1 - 2^{-m}) < \frac12$.
2. Đổi hai câu trả lời của máy mới cho nhau. Khi đó máy chấp nhận $x$ với xác suất $1 - q'$. Xác suất này lớn hơn $\frac12$ khi và chỉ khi $x \notin A$. Một máy có ít hơn hai đồng xu có thể tung thêm hai đồng xu mà máy không dùng.
:::

::: solution exr:bppr-promise
1. *Bài toán thuộc $\mathrm{prBPP}$.* Một máy có đồng xu mô phỏng $M$ trên $x$ trong nhiều nhất $t$ bước, và lấy các đồng xu của $M$ từ các đồng xu của chính mình. Máy giữ trạng thái, các đầu đọc và các ô đã đi tới của $M$ dưới dạng một từ. Trong $t$ bước, $M$ đi tới nhiều nhất $t$ ô của mỗi băng, nên từ này có độ dài đa thức theo $|\langle M, x, 1^t \rangle|$. Với mỗi bước, máy tìm trong bảng của $M$ và viết lại từ này, trong thời gian đa thức theo độ dài ấy. Máy chấp nhận nếu $M$ chấp nhận trong thời gian này, và bác bỏ trong mọi trường hợp khác. Xác suất chính là xác suất trong định nghĩa của $Y$ và $N$, và thời gian là đa thức theo độ dài của $\langle M, x, 1^t \rangle$.

*Một phép quy dẫn.* Cho $(Y', N')$ thuộc $\mathrm{prBPP}$ với một máy $M$ dừng trong vòng $p(n)$ bước. Hàm $x \mapsto \langle M, x, 1^{p(|x|)} \rangle$ tính được trong thời gian đa thức, vì $M$ cố định và $p$ là một đa thức. Hàm này đưa $Y'$ vào $Y$ và $N'$ vào $N$.

2. Một máy cho tập $Y$ phải bác bỏ *mọi* từ khác với xác suất ít nhất là $\frac23$, kể cả một từ $\langle M, x, 1^t \rangle$ mà $M$ chấp nhận với xác suất $\frac12$ hoặc $0.6$. Máy mô phỏng chấp nhận những từ như vậy với xác suất $\frac12$ hoặc $0.6$.
:::

::: solution exr:bppr-bpp-bpp
Quan hệ $\mathrm{BPP} \subseteq \mathrm{BPP}^A$ đúng, vì một máy không bắt buộc phải hỏi. Cho $M$ là một máy có lời sấm, quyết định $B$ với lời sấm $A$ trong thời gian $p(n)$. Một cuộc bỏ phiếu theo đa số đưa xác suất sai của máy xuống không vượt quá $\frac16$; chứng minh của @thm:bppr-amplification không thay đổi khi có một lời sấm. Vậy ta có thể giả sử $M$ có xác suất sai này, và vẫn viết $p(n)$ cho thời gian.

Cho $M_A$ là một máy cho $A \in \mathrm{BPP}$. Bằng một cuộc bỏ phiếu với số lần chạy đa thức, ta được xác suất sai không vượt quá $\frac{1}{6 p(n)}$ trên mỗi câu hỏi có độ dài không vượt quá $p(n)$. Máy mới mô phỏng $M$ trên $x$. Thay cho mỗi câu hỏi tới lời sấm, máy mới dùng cuộc bỏ phiếu này.

Cố định các kết quả tung của $M$. Với các câu trả lời đúng, $M$ hỏi nhiều nhất $p(n)$ câu hỏi, và các câu hỏi này là những từ cố định. Nếu có một câu trả lời của cuộc bỏ phiếu là sai, thì câu trả lời sai đầu tiên là câu trả lời cho một trong các câu hỏi này. Theo cận hợp, việc này có xác suất không vượt quá $p(n) \cdot \frac{1}{6 p(n)} = \frac16$. Vậy máy mới sai với xác suất không vượt quá $\frac16 + \frac16 = \frac13$, và $B \in \mathrm{BPP}$.
:::

::: solution exr:bppr-mixing-same
1. Trung bình là $\frac{e(S, S)}{|S|}$. Theo @lem:bppr-mixing với $T = S$,
$$ e(S, S) \leq \frac{d |S|^2}{n} + \lambda |S| \Bigl( 1 - \frac{|S|}{n} \Bigr) . $$
Chia cho $|S|$: trung bình không vượt quá $\lambda + (d - \lambda) \frac{|S|}{n}$.
2. Phép đếm cho trung bình $\frac{24}{5} = 4.8$ cạnh tại mỗi đỉnh. Cận là $5.325 + \frac{8 - 5.325}{5} = 5.86$.
3. Gọi $S$ là tập gồm $m$ đỉnh của một đồ thị con đầy đủ. Trung bình là $m - 1$. Vậy $m \bigl( 1 - \frac{d - \lambda}{n} \bigr) \leq \lambda + 1$, và
$$ m \leq \frac{(\lambda + 1) \, n}{n - d + \lambda} . $$
Với $n$ lớn, cận này là khoảng $\lambda + 1$.
:::

::: solution exr:bppr-diameter
1. Theo @lem:bppr-converge, xác suất để hành trình ở tại $v$ sau $t$ bước từ $u$ ít nhất là $\frac1n - \sigma^t > 0$. Vậy có một hành trình gồm $t$ bước.
2. Gọi $t$ là số nguyên nhỏ nhất với $t > \frac{\ln n}{\ln(1/\sigma)}$. Khi đó $\sigma^t < \frac1n$, và $t \leq \frac{\ln n}{\ln(1/\sigma)} + 1$. Khoảng cách không vượt quá độ dài của một hành trình.
3. Theo @thm:bppr-gabber-galil và @lem:bppr-converge, ta có thể dùng $\sigma = \frac{5 \sqrt 2}{8} = 0.88388$. Với $\ln 10^6 = 13.816$ và $\ln \frac1\sigma = 0.12343$, thương là $111.9$. Vậy hai đỉnh bất kỳ trong một triệu đỉnh có khoảng cách không vượt quá $112$.
:::

::: solution exr:bppr-independent
1. Cận thứ nhất của @lem:bppr-mixing với $T = S$ và $e(S, S) = 0$ cho $\frac{d |S|^2}{n} \leq \lambda |S| \bigl( 1 - \frac{|S|}{n} \bigr)$. Với $S \neq \emptyset$, chia cho $|S|$: $(d + \lambda) \frac{|S|}{n} \leq \lambda$.
2. Với $\lambda = 5.3254$, cận là $25 \cdot \frac{5.3254}{13.3254} = 9.99$, nên $|S| \leq 9$. Một đỉnh $(x, y)$ của $G_5$ có một khuyên khi và chỉ khi một trong các số $2y$, $2y + 1$, $2x$ và $2x + 1$ là $0$ theo modulo $5$, tức là khi $x$ hoặc $y$ là $0$ hoặc $2$. Vậy chỉ chín đỉnh có $x, y \in \{1, 3, 4\}$ có thể thuộc $S$. Việc tìm qua các tập con của chín đỉnh này cho thấy giá trị lớn nhất là $4$, chẳng hạn với $(1, 3)$, $(1, 4)$, $(3, 1)$, $(4, 1)$.
:::

::: solution exr:bppr-matching
1. Gọi $x_1, \dots, x_m$ là các trị riêng, và đặt $E(t) = \prod_j (1 + x_j t) = \sum_k e_k t^k$. Dưới dạng các chuỗi lũy thừa hình thức theo $t$,
$$ \frac{E'(t)}{E(t)} = \sum_j \frac{x_j}{1 + x_j t} = \sum_{i \geq 1} (-1)^{i - 1} p_i \, t^{i - 1} , \qquad p_i = \sum_j x_j^i , $$
và $\sum_j x_j^i$ là vết của $X^i$. So sánh các hệ số của $t^{k - 1}$ trong $E'(t) = E(t) \cdot \sum_i (-1)^{i-1} p_i t^{i-1}$.
2. Đặt $E_k = k! \, e_k$. Nhân đẳng thức trên với $(k - 1)!$:
$$ E_k = \sum_{i = 1}^k (-1)^{i - 1} \frac{(k - 1)!}{(k - i)!} \, E_{k - i} \, p_i , \qquad E_0 = 1 . $$
Mọi thừa số đều là số nguyên. Mạch tính $X^2, \dots, X^m$ với $O(m^4)$ cổng, rồi tính các vết $p_i$, rồi tính $E_1, \dots, E_m$ với $O(m^2)$ tích. Các thừa số nguyên không vượt quá $m^m$ và có $O(m \log m)$ chữ số nhị phân. Mỗi thừa số được tính từ hằng số $1$ với $O(m \log m)$ cổng bằng cách nhân đôi và cộng. Vậy kích thước là đa thức theo $m$, và $E_m = m! \, e_m = m! \det X$.
3. Cho $G$ có $m$ đỉnh. Đặt các phần tử của ma trận Tutte của $G$, là $0$ hoặc $\pm x_{ij}$, vào mạch. Kết quả là $m! \det T(G)$. Theo @thm:gmx-tutte-matrix, đa thức này khác $0$ khi và chỉ khi $G$ có một cặp ghép hoàn hảo. Vậy $G \mapsto C_G$ là một phép quy dẫn, tính được trong thời gian đa thức, từ tập các đồ thị không có cặp ghép hoàn hảo về $\mathrm{PIT}$. Theo @thm:bppr-pit, tập các đồ thị này thuộc $\mathrm{coRP}$, và tập các đồ thị có một cặp ghép hoàn hảo thuộc $\mathrm{RP}$.

Thuật toán của @alg:gmx-tutte-test tính hạng bằng phép khử theo modulo một số nguyên tố, nơi có thể chia được. Cách này nhanh hơn nhiều. Phép kiểm tra đồng nhất thức không cần phép chia và không cần biết trước một số nguyên tố nào, và không dùng gì về định thức ngoài mạch nhỏ này.
:::

::: solution exr:bppr-gap-diameter
1. Trong chứng minh của @lem:bppr-walk-gap cho đầu trên, lấy một đường đi ngắn nhất từ $a$ tới $b$. Đường đi này có $l \leq \Delta$ cạnh, và $\frac1n \leq l (d - \mu)$. Vậy $d - \mu \geq \frac{1}{n \Delta}$. Phần này không cần khuyên nào.
2. Với một vectơ riêng đơn vị $f$, công thức cho đầu dưới cho $d + \mu \geq 2 \sum_v \ell_v f_v^2 \geq 2$. Vậy
$$ \lambda(G) \leq d - \min \Bigl( 2, \frac{1}{n \Delta} \Bigr) = d - \frac{1}{n \Delta} . $$
3. Đồ thị là $(m - 1)$-chính quy với $2m$ đỉnh. *Các khoảng cách.* Gọi $w$ và $w'$ là các đỉnh khác của hai phần. Trong một phần, cặp đỉnh duy nhất không có cạnh là $u, v$ hoặc $u', v'$, với khoảng cách $2$. Đường đi $w, u, u', w'$ có độ dài $3$, và các đường đi $u, u', w', v'$ và $v, v', w', u'$ cũng vậy. Các cặp khác ở gần nhau hơn. Khoảng cách từ $w$ tới $w'$ là $3$, vì mỗi đường đi phải dùng $uu'$ hoặc $vv'$. Vậy $\Delta = 3$.

*Khe.* Đặt $f = 1$ trên phần thứ nhất và $f = -1$ trên phần thứ hai. Vectơ này trực giao với $\mathbf{1}$, và $\|f\|^2 = 2m$. Trong @eq:bppr-dirichlet chỉ có các cạnh $uu'$ và $vv'$ đóng góp, mỗi cạnh đóng góp $4$. Vậy $\langle (d I - A) f, f \rangle = 8$. Viết $f$ trong cơ sở gồm các vectơ riêng khác với vectơ riêng thứ nhất. Khi đó $\frac{8}{2m}$ là một trung bình có trọng số của các số $d - \mu$, nên có một số $d - \mu$ không vượt quá $\frac4m$.
:::

::: solution exr:bppr-lower-bound
A. Nilli [@nilli1991] chứng minh một cận chặt hơn cho trị riêng lớn thứ hai. Phép đếm sau đây là đủ cho $\lambda$, giá trị tuyệt đối lớn nhất.

*Các hành trình đóng.* Cố định một đỉnh $v$ và $k \geq 1$. Phần tử của $A^{2k}$ tại $(v, v)$ là số hành trình có độ dài $2k$ từ $v$ tới $v$, trong đó một hành trình là một dãy cạnh. Ta tìm nhiều hành trình như vậy. Lấy một dãy gồm $2k$ dấu, $k$ lần “tiến” và $k$ lần “lùi”, trong đó không đoạn đầu nào có nhiều dấu “lùi” hơn dấu “tiến”. Số dãy như vậy là số Catalan $C_k = \frac{1}{k + 1} \binom{2k}{k}$. Hành trình giữ một ngăn xếp gồm các cạnh đã dùng để tiến mà chưa dùng để lùi. Ở dấu “lùi”, hành trình dùng lại cạnh trên cùng của ngăn xếp và lấy cạnh đó ra. Ở dấu “tiến”, hành trình dùng một cạnh tại đỉnh hiện tại mà không phải là cạnh trên cùng của ngăn xếp, và đặt cạnh đó lên ngăn xếp. Có ít nhất $d - 1$ lựa chọn. Cuối cùng ngăn xếp rỗng và hành trình ở tại $v$. Cách này cũng dùng được với các khuyên và các cạnh song song.

Từ dãy cạnh ta tìm lại được các dấu: một bước là “lùi” khi và chỉ khi bước đó dùng cạnh trên cùng của ngăn xếp. Vậy các lựa chọn khác nhau cho các hành trình khác nhau, và phần tử nói trên ít nhất là $C_k (d - 1)^k$.

*Vết.* Vết của $A^{2k}$ là tổng của các số $\mu^{2k}$ trên mọi trị riêng. Vậy
$$ d^{2k} + (n - 1) \lambda^{2k} \geq n \, C_k (d - 1)^k . $$
Gọi $k$ là số nguyên lớn nhất với $d^{2k} \leq n$. Với $n \geq d^2$ ta có $k \geq 1$. Khi đó $C_k (d - 1)^k \geq 2$, vì $d \geq 3$, và
$$ \lambda^{2k} \geq C_k (d - 1)^k - \frac{d^{2k}}{n} \geq C_k (d - 1)^k - 1 \geq \frac12 C_k (d - 1)^k . $$
Số $\binom{2k}{k}$ là số lớn nhất trong $2k + 1$ số $\binom{2k}{i}$, và các số này có tổng là $4^k$. Vậy $C_k \geq \frac{4^k}{(k + 1)(2k + 1)}$, và
$$ \lambda \geq 2 \sqrt{d - 1} \; \bigl( 2 (k + 1)(2k + 1) \bigr)^{-1/(2k)} . $$
Khi $n$ tăng, $k$ tăng ra vô hạn, và thừa số cuối cùng tiến tới $1$. Thừa số này chỉ phụ thuộc vào $n$ và $d$, và ta gọi thừa số này là $1 - \varepsilon_n$. Với $n < d^2$, đặt $\varepsilon_n = 1$.
:::

::: solution exr:bppr-eigenvalues
Hàm `OtherEigenvalue` của `examples/D14/random` cho các giá trị của @fig:bppr-eigenvalues. Một số giá trị là:

| $n$ | $2$ | $4$ | $6$ | $7$ | $8$ | $9$ | $10$ | $16$ | $20$ | $40$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $\lambda(G_n)$ | $4$ | $4.828$ | $5.545$ | $5.777$ | $5.623$ | $5.850$ | $5.894$ | $6.054$ | $6.145$ | $6.356$ |

Các giá trị không phải lúc nào cũng tăng: giá trị với $n = 8$ nhỏ hơn giá trị với $n = 7$. Giá trị lớn nhất cho đến $40$ là $6.358$, với $n = 39$, và cận $5 \sqrt 2$ là $7.071$.
:::

::: solution exr:bppr-lean
Các biến $X_i - \mathbb{E}[X_i]$ độc lập. Mỗi biến nằm trong một đoạn có độ dài $1$, nên bổ đề Hoeffding áp dụng được với hằng số $\frac14$. Nếu tổng của các $X_i$ ít nhất là $\frac k2$, thì tổng của các biến mới ít nhất là $k(\frac12 - p)$.

```lean
import Mathlib.Probability.Moments.SubGaussian

open MeasureTheory ProbabilityTheory

theorem vote_error {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
    (X : ℕ → Ω → ℝ) (hind : iIndepFun X μ) (hm : ∀ i, Measurable (X i))
    (h01 : ∀ i ω, X i ω ∈ Set.Icc (0 : ℝ) 1) (p : ℝ) (hp : p ≤ 1 / 2)
    (hX : ∀ i, μ[X i] ≤ p) (k : ℕ) :
    μ.real {ω | (k : ℝ) / 2 ≤ ∑ i ∈ Finset.range k, X i ω} ≤
      Real.exp (-2 * k * (1 / 2 - p) ^ 2) := by
  have hshift (c : ℕ → ℝ) : iIndepFun (fun i ω => X i ω - c i) μ :=
    hind.comp (fun i x => x - c i) (fun i => measurable_id.sub_const (c i))
  have hind' : iIndepFun (fun i ω => X i ω - μ[X i]) μ := hshift fun i => μ[X i]
  have hsub : ∀ i < k,
      HasSubgaussianMGF (fun ω => X i ω - μ[X i]) ((‖(1 : ℝ) - 0‖₊ / 2) ^ 2) μ :=
    fun i _ => hasSubgaussianMGF_of_mem_Icc (hm i).aemeasurable (.of_forall (h01 i))
  have hε : 0 ≤ (k : ℝ) * (1 / 2 - p) := mul_nonneg k.cast_nonneg (by linarith)
  have key := HasSubgaussianMGF.measure_sum_range_ge_le_of_iIndepFun hind' hsub hε
  have hc : (((‖(1 : ℝ) - 0‖₊ / 2) ^ 2 : NNReal) : ℝ) = 1 / 4 := by
    push_cast
    norm_num
  rw [hc] at key
  have hset : {ω | (k : ℝ) / 2 ≤ ∑ i ∈ Finset.range k, X i ω} ⊆
      {ω | (k : ℝ) * (1 / 2 - p) ≤ ∑ i ∈ Finset.range k, (X i ω - μ[X i])} := by
    intro ω hω
    have hsum : ∑ i ∈ Finset.range k, μ[X i] ≤ k * p := by
      simpa using Finset.sum_le_card_nsmul (Finset.range k) (fun i => μ[X i]) p (fun i _ => hX i)
    simp only [Set.mem_ofPred_eq, Finset.sum_sub_distrib] at hω ⊢
    linarith
  refine (measureReal_mono hset).trans (key.trans (le_of_eq ?_))
  congr 1
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · simp
  · have hk' : (0 : ℝ) < k := Nat.cast_pos.mpr hk
    rw [div_eq_iff (by positivity)]
    ring
```
:::
