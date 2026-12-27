---
title: "Mã tuyến tính là đủ tốt"
source: content/P5-information-theory/09-channel-coding/06-ccth-linear.md
source_hash: "848c278a"
translator: agent
reviewed_by: ""
---

Một bảng ngẫu nhiên cần một bộ nhớ gồm $n 2^{nR}$ bit. Một mã tuyến tính chỉ cần một ma trận nhỏ. Mục này chỉ ra rằng đối với kênh nhị phân đối xứng, ta không mất gì nếu mọi từ mã đến từ cùng một ma trận.

Bây giờ một thông điệp là một hàng $u$ gồm $k$ bit, nên $M = 2^k$. Cho $G$ là một ma trận các bit với $k$ hàng và $n$ cột. Từ mã của $u$ là $uG$, trong đó mọi tổng được lấy theo modulo 2. Tập các từ $uG$ là một *mã tuyến tính* (linear code) với *ma trận sinh* (generator matrix) $G$. Với một từ cố định $v$ gồm $n$ bit, các từ $uG + v$ tạo thành một mã tịnh tiến.

Nếu các hàng của $G$ không độc lập tuyến tính thì có một $u \ne 0$ với $uG = 0$. Khi đó mỗi từ mã thuộc về ít nhất hai thông điệp. Với mỗi đầu ra, bộ giải mã chỉ có thể nêu một thông điệp, nên xác suất thành công trung bình không vượt quá $\frac1M \sum_{y^n} \max_u W^n(y^n \mid uG)$. Số này không vượt quá $\frac1M$ nhân với số từ mã khác nhau, nên không vượt quá $\frac12$. Vậy một mã có sai số trung bình nhỏ hơn $\frac12$ có ma trận hạng $k$.

::: lemma lem:ccth-linear-pairs (Hai từ là độc lập) {lean="none: chưa có trong Mathlib"}
Cho mọi bit của $G$ và $v$ độc lập và cân đối. Với hai thông điệp khác nhau $u$ và $u'$, các từ $uG + v$ và $u'G + v$ độc lập, và mỗi từ có phân phối đều trên $\{0, 1\}^n$.
:::

::: proof
Đặt $w = u - u'$. Có một bit $w_j$ bằng 1. Từ $wG$ là hàng $j$ của $G$ cộng với một tổng của các hàng khác. Hàng $j$ có phân phối đều và độc lập với các hàng khác, nên $wG$ có phân phối đều. Từ $v$ có phân phối đều và độc lập với $G$. Vậy $(u'G + v, \, wG)$ là một cặp từ có phân phối đều: khi biết $G$, từ thứ nhất có phân phối đều, và $wG$ chỉ phụ thuộc vào $G$. Từ thứ nhất trong bổ đề là tổng của hai từ này, và $(a, b) \mapsto (a + b, a)$ là một song ánh trên các cặp từ. Vậy hai từ trong bổ đề cũng là một cặp có phân phối đều.
:::

Cứ ba từ bất kỳ trong số đó cũng độc lập, vì hai hiệu khác nhau và khác 0 là độc lập tuyến tính trên các bit. Bốn từ thì không nhất thiết độc lập. Với các thông điệp $0$, $u$, $u'$ và $u + u'$, tổng của bốn từ bằng 0. Nhưng @thm:ccth-one-shot chỉ cần các cặp.

::: theorem thm:ccth-linear (Mã tuyến tính đạt tới dung lượng) {lean="none: chưa có trong Mathlib"}
Lấy kênh nhị phân đối xứng với nhiễu $p$, trong đó $0 < p < \frac12$. Cho $0 < R < 1 - h(p)$ và $k_n = \lceil nR \rceil$. Với mỗi $n \ge 1$, tồn tại một ma trận sinh $G_n$ với $k_n$ hàng và $n$ cột sao cho các sai số lớn nhất của các mã này, với các bộ giải mã tốt nhất, dần tới 0 khi $n \to \infty$. Khi $n$ lớn, ma trận $G_n$ có hạng $k_n$.
:::

::: proof
*Một mã tịnh tiến.* Phân phối đều trên $\{0, 1\}$ là một phân phối đầu vào tốt nhất, nên mật độ $S_n = i(X^n; Y^n)$ có trung bình $nC$ với $C = 1 - h(p)$ và phương sai $nV$. Đặt $\kappa = C - R > 0$ và dùng $M = 2^{k_n}$ và $\gamma = \frac{n \kappa}2$ trong @cor:ccth-simple. Các từ mã $uG + v$ có phân phối đều và độc lập từng đôi theo @lem:ccth-linear-pairs, và chứng minh của @thm:ccth-one-shot không cần gì hơn. Vì $k_n \le nR + 1$, trung bình theo $(G, v)$ của sai số trung bình không vượt quá
$$ \mathbb{P}\Big( S_n \le nC - \frac{n \kappa}2 + 1 \Big) + 2^{-n \kappa / 2} \le \frac{nV}{(\frac{n \kappa}2 - 1)^2} + 2^{-n \kappa / 2} $$
khi $n \kappa > 2$, theo bất đẳng thức Chebyshev. Cận này dần tới 0. Với mỗi $n$, chọn một cặp $(G_n, v_n)$ không tệ hơn trung bình.

*Không tịnh tiến.* Gọi $g$ là bộ giải mã cho mã tịnh tiến. Kênh cộng vào một từ ngẫu nhiên $Z^n$ gồm các lần lật, và từ này không phụ thuộc vào đầu vào. Vậy $uG_n + v_n + Z^n$ là đầu ra của mã tịnh tiến, và $uG_n + Z^n$ là đầu ra của mã tuyến tính. Trao cho mã tuyến tính bộ giải mã $y \mapsto g(y + v_n)$. Khi đó, với cùng các lần lật, hai mã mắc cùng các sai số, và các sai số trung bình bằng nhau.

*Sai số lớn nhất.* Khi $n$ lớn, sai số trung bình nhỏ hơn $\frac12$, nên $G_n$ có hạng $k_n$. Gọi $L$ là tập các từ mã. Các từ $y + L = \{y + c : c \in L\}$ tạo thành một *lớp kề* (coset), và các lớp kề chia $\{0, 1\}^n$ thành các phần rời nhau. Trong mỗi lớp kề, chọn một từ $e$ có ít số một nhất, gọi là *đại diện* (leader) của lớp kề. Bộ giải mã lấy đại diện $e$ của lớp kề của $y$ và trả lời thông điệp $u$ với $uG_n = y - e$. Từ mã này gần $y$ nhất có thể, nên theo @prop:cnvs-ml, không có bộ giải mã nào có sai số trung bình nhỏ hơn. Câu trả lời đúng khi và chỉ khi từ các lần lật $Z^n$ là một đại diện. Biến cố này không phụ thuộc vào $u$. Vậy mọi thông điệp có cùng sai số, và sai số lớn nhất bằng sai số trung bình.
:::

Với nhiễu $p > \frac12$, trước hết bên nhận lật tất cả các bit, và khi đó nhiễu là $1 - p$. Với $p = 0$, chọn $G_n$ sao cho $k_n$ cột đầu tạo thành ma trận đơn vị.

Vậy đối với kênh này, ta có thể giới hạn việc tìm kiếm trong các ma trận. Với $n = 1000$ và $k = 500$, một ma trận có 500000 bit thay vì $1000 \cdot 2^{500}$. Bộ mã hóa cộng các hàng. Nhưng nói chung bộ giải mã vẫn chậm, vì bộ giải mã cần một đại diện cho mỗi lớp kề trong $2^{n - k}$ lớp kề.

Với $n$ nhỏ, một ma trận được thiết kế có chủ ý tốt hơn hẳn một bảng ngẫu nhiên.

::: example ex:ccth-hamming (Mười sáu từ có độ dài 7)
Mã Hamming có $k = 4$, $n = 7$ và ma trận
$$ G = \begin{pmatrix} 1 & 0 & 0 & 0 & 0 & 1 & 1 \\ 0 & 1 & 0 & 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1 & 1 & 1 & 1 \end{pmatrix} . $$
Hai từ mã khác nhau thì khác nhau ở ít nhất 3 vị trí. Có $2^{7 - 4} = 8$ đại diện, đó là từ không và 7 từ có đúng một số một. Vậy với nhiễu 0.05, sai số của mỗi thông điệp là
$$ 1 - 0.95^7 - 7 \cdot 0.05 \cdot 0.95^6 = 0.0444 . $$

Bây giờ lấy ngẫu nhiên 16 từ, mỗi từ gồm 7 bit cân đối. Có thể tính chính xác trung bình của sai số trung bình trên tất cả $2^{112}$ bảng, và với bộ giải mã tốt nhất, trung bình này là 0.181. Số này lớn gấp bốn lần. Dễ thấy một lý do: 16 từ ngẫu nhiên đôi một khác nhau với xác suất chỉ là 0.376. Ở đây cận của @thm:ccth-one-shot là 0.360.

Các mã ngẫu nhiên dài hơn với cùng tốc độ $\frac47$ thì tốt hơn. Trung bình là 0.145 với $n = 14$ và 0.103 với $n = 28$, và trung bình này dần tới 0, vì $\frac47 < C = 0.714$. Mã Hamming chỉ có một độ dài. Để dùng mã này cho một trang dài hơn, ta phải dùng mã nhiều lần, và khi đó có nhiều trang bị sai hơn.
:::

Trung bình đối với bảng ngẫu nhiên có được từ một tổng theo số $t$ các lần lật. Gọi $a = \binom7t 2^{-7}$ là xác suất để một từ ngẫu nhiên có khoảng cách $t$ đến đầu ra, và $b$ là xác suất để có khoảng cách lớn hơn. Nếu bộ giải mã tung một đồng xu cân đối để chọn giữa các từ cùng gần đầu ra nhất, thì từ được gửi thắng với xác suất $\frac{(a + b)^{16} - b^{16}}{16 a}$. Trung bình của số này theo $t$ là xác suất thành công. @exr:ccth-nearest-word hỏi lý do.

::: check chk:ccth-linear
1. Cho $k = 2$ và $n = 3$. Một ma trận ngẫu nhiên $G$ có hạng 2 với xác suất bao nhiêu?
2. Chỉ ra rằng đối với một mã tuyến tính có hạng $k$, khoảng cách nhỏ nhất giữa hai từ mã bằng số lượng nhỏ nhất các số một trong một từ mã khác 0.
3. Chứng minh dùng ở đâu sự kiện là kênh cộng vào một từ các lần lật độc lập với đầu vào?
:::
