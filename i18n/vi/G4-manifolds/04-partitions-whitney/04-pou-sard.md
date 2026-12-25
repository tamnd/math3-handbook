---
title: Độ đo không và định lý Sard
source: content/G4-manifolds/04-partitions-whitney/04-pou-sard.md
source_hash: "64f7cfa9"
translator: agent
reviewed_by: ""
---

Một ánh xạ trơn $F \colon M \to N$ có các điểm tới hạn, là nơi vi phân của nó không là toàn ánh, và các giá trị tới hạn, là ảnh của các điểm tới hạn (@def:sie-critical-point, @def:sie-regular-value). Chương 3 đã chỉ ra rằng nghịch ảnh của một giá trị chính quy là một đa tạp con. Mục này chỉ ra rằng giá trị chính quy có rất nhiều: các giá trị tới hạn tạo thành một tập có độ đo không. Vậy hầu hết các giá trị của một ánh xạ trơn là chính quy, và ta có thể chọn một giá trị như vậy mỗi khi chứng minh cần đến.

## Độ đo không trong không gian Euclid và trong đa tạp

N2 và N3 đã định nghĩa tập có độ đo không bằng các phủ đếm được gồm các hộp hoặc các khoảng (@rem:mult-measure-zero, @def:leb-measure-zero). Ta nhắc lại định nghĩa trong $\mathbb{R}^n$ và mang nó sang đa tạp.

::: definition def:pou-measure-zero (Độ đo không)
Một tập $A \subseteq \mathbb{R}^n$ có độ đo không khi với mỗi $\varepsilon > 0$ có đếm được các khối lập phương đóng $Q_1, Q_2, \dots$ phủ $A$ với $\sum_j \operatorname{vol}(Q_j) < \varepsilon$. Một tập con $A$ của một đa tạp trơn $n$ chiều $M$ có độ đo không trong $M$ khi $\varphi(A \cap U)$ có độ đo không trong $\mathbb{R}^n$ với mỗi bản đồ trơn $(U, \varphi)$ của $M$. Đây là khái niệm **độ đo không trong đa tạp**.
:::

::: lean def:pou-measure-zero
:::

Hộp và khối lập phương cho cùng các tập có độ đo không, vì một hộp có thể được phủ bởi hữu hạn khối lập phương nhỏ có tổng thể tích gần thể tích của hộp bao nhiêu tùy ý. Khối lập phương mở và khối lập phương đóng cũng cho cùng các tập: chỉ cần phóng to mỗi khối lập phương một chút. Ba sự kiện sau trong $\mathbb{R}^n$ được dùng đi dùng lại.

1. Một tập con của một tập có độ đo không thì có độ đo không.
2. Hợp đếm được của các tập $A_1, A_2, \dots$ có độ đo không thì có độ đo không: phủ $A_j$ bởi các khối lập phương có tổng thể tích $\varepsilon/2^j$.
3. Một tập mở khác rỗng không có độ đo không. Nó chứa một khối lập phương đóng $Q$ có thể tích $v > 0$. Một phủ của $Q$ bởi các khối lập phương mở có tổng thể tích nhỏ hơn $v$ có một phủ con hữu hạn, vì $Q$ compact, và theo lý thuyết thể tích của N2 (@def:content-zero) thì điều này không thể xảy ra.

Vậy phần bù của một tập có độ đo không là trù mật. Một siêu phẳng $\{ x^n = c \}$ có độ đo không, vì nó là hợp đếm được của các mảnh $[-k, k]^{n-1} \times \{ c \}$, mỗi mảnh nằm trong một hộp có thể tích $(2k)^{n-1} \delta$ với mọi $\delta > 0$.

Định nghĩa trên đa tạp đặt một điều kiện trong mọi bản đồ. Mệnh đề tiếp theo chỉ ra rằng chỉ cần một tập bản đồ, vì các ánh xạ chuyển giữ nguyên các tập có độ đo không.

::: proposition prop:pou-measure-zero-invariant (Ánh xạ C¹ giữ nguyên độ đo không)
Cho $U \subseteq \mathbb{R}^n$ là tập mở, $F \colon U \to \mathbb{R}^n$ thuộc lớp $C^1$, và $A \subseteq U$ có độ đo không. Khi đó $F(A)$ có độ đo không.
:::

::: proof
Tập mở $U$ là hợp đếm được của các khối lập phương đóng $K$ sao cho một khối lập phương đóng $K'$ cùng tâm và lớn hơn một chút cũng nằm trong $U$. Theo sự kiện 2, chỉ cần chứng minh $F(A \cap K)$ có độ đo không với một khối $K$ như vậy. Khối lập phương $K'$ compact và lồi, và đạo hàm $DF$ liên tục trên nó, nên $\lVert DF \rVert \le L$ trên $K'$ với một $L$ nào đó. Theo bất đẳng thức giá trị trung bình (@thm:mean-value-inequality), $\lVert F(\mathbf{x}) - F(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ với $\mathbf{x}, \mathbf{y} \in K'$.

Cho $\varepsilon > 0$, và phủ $A \cap K$ bởi các khối lập phương đóng $Q_j$ có tổng thể tích nhỏ hơn $\varepsilon$. Ta có thể lấy mỗi cạnh nhỏ hơn khoảng cách giữa $K$ và biên của $K'$, và bỏ đi các khối không gặp $K$. Khi đó mỗi $Q_j$ nằm trong $K'$. Một khối lập phương cạnh $s$ có đường kính $\sqrt{n} \, s$, nên ảnh của nó nằm trong một quả cầu bán kính $L \sqrt{n} \, s$, và do đó nằm trong một khối lập phương cạnh $2L\sqrt{n} \, s$. Vậy $F(A \cap K)$ được phủ bởi các khối lập phương có tổng thể tích nhỏ hơn $(2L\sqrt{n})^n \varepsilon$. Vì $\varepsilon$ tùy ý, $F(A \cap K)$ có độ đo không.
:::

::: lean prop:pou-measure-zero-invariant
:::

Cho $\mathcal{A}$ là một tập bản đồ trơn của $M$, và giả sử $\varphi(A \cap U)$ có độ đo không với mỗi bản đồ của $\mathcal{A}$. Cho $(V, \psi)$ là một bản đồ trơn bất kỳ. Theo tiên đề đếm được thứ hai, có đếm được các bản đồ $(U_i, \varphi_i)$ của $\mathcal{A}$ phủ $M$, và
$$ \psi(A \cap V) = \bigcup_i (\psi \circ \varphi_i^{-1}) \big( \varphi_i(A \cap U_i \cap V) \big) . $$
Mỗi mảnh là ảnh của một tập có độ đo không qua một ánh xạ chuyển trơn, nên nó có độ đo không, và hợp của chúng cũng vậy. Vậy độ đo không trong $M$ có thể kiểm tra trong một tập bản đồ, và một vi phôi giữ nguyên các tập có độ đo không. Ba sự kiện trên cũng đúng trong $M$: đặc biệt, một tập có độ đo không trong $M$ có phần bù trù mật.

## Ảnh của một đa tạp có số chiều nhỏ hơn

::: proposition prop:pou-mini-sard (Ảnh của đa tạp có số chiều nhỏ hơn) {lean="none: thư viện này có các tập có độ đo không, nhưng không có kết quả này"}
Cho $M$ là một đa tạp trơn $m$ chiều và $N$ là một đa tạp trơn $n$ chiều với $m < n$, và cho $F \colon M \to N$ là ánh xạ trơn. Khi đó $F(M)$ có độ đo không trong $N$.
:::

::: proof
Trước hết cho $M = U$ là tập mở trong $\mathbb{R}^m$ và $N = \mathbb{R}^n$. Định nghĩa $G \colon U \times \mathbb{R}^{n - m} \to \mathbb{R}^n$ bởi $G(\mathbf{x}, \mathbf{y}) = F(\mathbf{x})$. Ánh xạ này trơn trên một tập mở của $\mathbb{R}^n$, và $F(U) = G(U \times \{ \mathbf{0} \})$. Tập $U \times \{ \mathbf{0} \}$ nằm trong một siêu phẳng, nên nó có độ đo không, và @prop:pou-measure-zero-invariant cho thấy $F(U)$ có độ đo không.

Trong trường hợp tổng quát, phủ $M$ bởi đếm được các bản đồ $(U_i, \varphi_i)$ sao cho $F(U_i)$ nằm trong miền xác định của một bản đồ $(V_i, \psi_i)$ của $N$. Khi đó $\psi_i(F(U_i))$ là ảnh của $\varphi_i(U_i)$ qua biểu diễn địa phương $\psi_i \circ F \circ \varphi_i^{-1}$, nên nó có độ đo không theo trường hợp thứ nhất. Vì chỉ cần một tập bản đồ, $F(M)$ là hợp đếm được của các tập có độ đo không trong $N$.
:::

Một đường cong trơn trong mặt phẳng là một tập có độ đo không, và một mặt trơn trong $\mathbb{R}^3$ cũng vậy. @fig:pou-mini-sard cho thấy các phủ trong chứng minh cho trường hợp một đường cong. Chứng minh cần một ánh xạ khả vi. Một đường cong liên tục có thể lấp đầy một hình vuông, như đường cong Peano, và ảnh của nó không có độ đo không.

::: figure fig:pou-mini-sard {fig=g4-pou-mini-sard width=1.0}
Một đường cong trơn đóng trong mặt phẳng, ảnh của $S^1$, được phủ bởi các hình vuông. (a) Các hình vuông cạnh $1/4$ của một lưới gặp đường cong. (b) Các hình vuông cạnh $1/16$. Tổng diện tích của các hình vuông được ghi dưới mỗi hình. Nó gần như tỉ lệ với cạnh, nên dần tới $0$ khi cạnh co lại.
:::

## Định lý Sard

Chứng minh định lý Sard dùng một dạng của định lý Fubini cho các tập có độ đo không. Ta chỉ cần nó cho các tập compact, và trong trường hợp này nó có một chứng minh ngắn.

::: lemma lem:pou-fubini (Các lát cắt có độ đo không)
Cho $K \subseteq \mathbb{R} \times \mathbb{R}^{n-1}$ là tập compact, và giả sử mỗi lát cắt $K_t = \{ \mathbf{y} : (t, \mathbf{y}) \in K \}$ có độ đo không trong $\mathbb{R}^{n-1}$. Khi đó $K$ có độ đo không trong $\mathbb{R}^n$.
:::

::: proof
Cho $K \subseteq [a, b] \times \mathbb{R}^{n-1}$ và $\varepsilon > 0$. Mỗi lát cắt $K_t$ compact, nên nó được phủ bởi hữu hạn khối lập phương mở có tổng thể tích nhỏ hơn $\varepsilon$; gọi $O_t$ là hợp của chúng. Tập compact $K$ không gặp tập đóng $\{ t \} \times (\mathbb{R}^{n-1} \setminus O_t)$, nên nó cách tập này một khoảng dương. Do đó có một khoảng mở $I_t \ni t$ với $K \cap (I_t \times \mathbb{R}^{n-1}) \subseteq I_t \times O_t$. Hữu hạn khoảng $I_t$ phủ $[a, b]$, và ta có thể bỏ bớt các khoảng cho đến khi mỗi điểm của $[a, b]$ nằm trong nhiều nhất hai khoảng. Khi đó tổng độ dài của chúng không vượt quá $2(b - a + 2)$ nếu mỗi khoảng có độ dài không quá $1$. Các hộp $I_t \times O_t$ phủ $K$ với tổng thể tích nhỏ hơn $2(b - a + 2)\varepsilon$.
:::

::: lean lem:pou-fubini
:::

::: theorem thm:pou-sard (Định lý Sard) {lean="none: Mathlib chỉ có định lý Sard cho các ánh xạ từ một không gian vectơ vào chính nó"}
Cho $M$ và $N$ là các đa tạp trơn, và cho $F \colon M \to N$ là ánh xạ trơn. Khi đó tập các giá trị tới hạn của $F$ có độ đo không trong $N$.
:::

Đây là **định lý Sard**. Theo sự kiện 3, các giá trị chính quy của $F$ trù mật trong $N$. Một điểm của $N$ nằm ngoài $F(M)$ là một giá trị chính quy, với nghịch ảnh rỗng. Nếu $\dim M < \dim N$ thì mọi điểm của $M$ là điểm tới hạn, và định lý nói rằng $F(M)$ có độ đo không, tức là lại được @prop:pou-mini-sard.

Chứng minh dưới đây là chứng minh của Milnor [@milnor1965]. Các bản đồ đưa nó về $\mathbb{R}^m$ và $\mathbb{R}^n$, như trong chứng minh của @prop:pou-mini-sard. Vậy cho $U \subseteq \mathbb{R}^m$ là tập mở, $F \colon U \to \mathbb{R}^n$ là ánh xạ trơn, và $C$ là tập các điểm tới hạn của $F$. Ta chứng minh $F(C)$ có độ đo không bằng quy nạp theo $m$. Với $m = 0$, tập $U$ có nhiều nhất một điểm, và ảnh của nó có độ đo không khi $n \ge 1$. Khi $n = 0$ thì không có điểm tới hạn nào. Vậy cho $m \ge 1$.

Với $k \ge 1$, gọi $C_k$ là tập các điểm của $U$ tại đó mọi đạo hàm riêng cấp $1$ đến $k$ của $F$ đều bằng không. Các tập này đóng, và $C \supseteq C_1 \supseteq C_2 \supseteq \cdots$. Chứng minh gồm ba bước.

1. **$F(C \setminus C_1)$ có độ đo không.** Nếu $n = 1$ thì $C = C_1$ và không có gì phải chứng minh. Cho $n \ge 2$ và $\mathbf{p} \in C \setminus C_1$. Có một đạo hàm riêng cấp một khác $0$ tại $\mathbf{p}$; đánh số lại để $\partial F^1/\partial x^1(\mathbf{p}) \ne 0$. Ánh xạ $\mathbf{x} \mapsto \big( F^1(\mathbf{x}), x^2, \dots, x^m \big)$ có đạo hàm khả nghịch tại $\mathbf{p}$, nên theo định lý hàm ngược nó là một vi phôi $\eta$ từ một lân cận $V$ của $\mathbf{p}$ lên một tập mở $V'$. Ánh xạ $G = F \circ \eta^{-1}$ có dạng $G(t, \mathbf{y}) = \big( t, G_t(\mathbf{y}) \big)$, nên nó biến mỗi siêu phẳng $\{ t \} \times \mathbb{R}^{m-1}$ vào $\{ t \} \times \mathbb{R}^{n-1}$. Đạo hàm của nó có dạng khối
$$ DG(t, \mathbf{y}) = \begin{pmatrix} 1 & 0 \\ * & DG_t(\mathbf{y}) \end{pmatrix} , $$
nên $(t, \mathbf{y})$ là điểm tới hạn của $G$ khi và chỉ khi $\mathbf{y}$ là điểm tới hạn của $G_t$. Theo giả thiết quy nạp theo $m$, các giá trị tới hạn của mỗi $G_t$ có độ đo không trong $\mathbb{R}^{n-1}$. Các điểm tới hạn của $G$ trong $V'$ là $\eta(C \cap V)$, và $F(C \cap V)$ là tập các ảnh của chúng. Một tập đóng trong $V'$ là hợp đếm được của các tập compact, nên $F(C \cap V)$ là hợp đếm được của các tập compact có các lát cắt có độ đo không. Theo @lem:pou-fubini, mỗi tập này có độ đo không. Có đếm được các tập $V$ như vậy phủ $C \setminus C_1$.
2. **$F(C_k \setminus C_{k+1})$ có độ đo không với $k \ge 1$.** Cho $\mathbf{p} \in C_k \setminus C_{k+1}$. Có một đạo hàm riêng $w$ cấp $k$ của một $F^i$ nào đó triệt tiêu trên $C_k$ và có một đạo hàm cấp một khác $0$ tại $\mathbf{p}$, chẳng hạn $\partial w/\partial x^1(\mathbf{p}) \ne 0$. Như trong bước 1, $\eta(\mathbf{x}) = \big( w(\mathbf{x}), x^2, \dots, x^m \big)$ là một vi phôi trên một lân cận $V$ của $\mathbf{p}$, và nó biến $C_k \cap V$ vào siêu phẳng $\{ 0 \} \times \mathbb{R}^{m-1}$. Gọi $g$ là thu hẹp của $F \circ \eta^{-1}$ lên siêu phẳng này, một ánh xạ trơn trên một tập mở của $\mathbb{R}^{m-1}$. Mọi đạo hàm riêng cấp một của $F \circ \eta^{-1}$ triệt tiêu trên $\eta(C_k \cap V)$, nên các điểm này là điểm tới hạn của $g$. Theo giả thiết quy nạp, $g$ biến chúng thành một tập có độ đo không, và tập này là $F(C_k \cap V)$. Có đếm được các tập $V$ như vậy phủ $C_k \setminus C_{k+1}$.
3. **$F(C_k)$ có độ đo không khi $kn \ge m$.** Cho $Q \subseteq U$ là một khối lập phương đóng cạnh $\delta$. Theo công thức Taylor (@thm:taylor-higher-order-rn), có một hằng số $c$ sao cho $\lVert F(\mathbf{x} + \mathbf{h}) - F(\mathbf{x}) \rVert \le c \lVert \mathbf{h} \rVert^{k+1}$ với $\mathbf{x} \in C_k \cap Q$ và $\mathbf{x} + \mathbf{h} \in Q$. Chia $Q$ thành $r^m$ khối lập phương cạnh $\delta/r$. Một khối lập phương nhỏ chứa một điểm $\mathbf{x}$ của $C_k$ có các điểm $\mathbf{x} + \mathbf{h}$ với $\lVert \mathbf{h} \rVert \le \sqrt{m} \, \delta/r$, nên ảnh của nó nằm trong một khối lập phương cạnh $a/r^{k+1}$, với $a = 2c(\sqrt{m} \, \delta)^{k+1}$. Có nhiều nhất $r^m$ khối như vậy, nên $F(C_k \cap Q)$ được phủ bởi các khối lập phương có tổng thể tích không quá $r^m a^n r^{-(k+1)n}$. Số này dần tới $0$ khi $r \to \infty$, vì $(k + 1)n > m$.

Bây giờ $C$ là hợp của $C \setminus C_1$, các tập $C_j \setminus C_{j+1}$ với $1 \le j < k$, và $C_k$, với $k \ge m/n$. Ảnh của mỗi phần có độ đo không, nên $F(C)$ có độ đo không. Điều này chứng minh @thm:pou-sard.

Bước 3 là chỗ duy nhất cần nhiều đạo hàm. Sard đã chứng minh định lý cho các ánh xạ lớp $C^r$ với $r \ge \max(1, m - n + 1)$, bằng một chứng minh tinh tế hơn, và cận này không thể cải thiện [@sard1942]. Whitney đã tìm ra một hàm $f \colon \mathbb{R}^2 \to \mathbb{R}$ lớp $C^1$ và một cung gồm các điểm tới hạn của $f$ mà trên đó $f$ không hằng [@whitney1935b]. Các giá trị tới hạn của nó lấp đầy một khoảng, và khoảng này không có độ đo không.

## Độ cao trên mặt xuyến

Cho $T$ là mặt xuyến tròn xoay
$$ \mathbf{x}(u, v) = \big( (a + b \cos v) \cos u, \ (a + b \cos v) \sin u, \ b \sin v \big) , \qquad a > b > 0 , $$
được dựng đứng lên, và cho $f(\mathbf{x}) = x^1$ là độ cao của nó. Các góc $(u, v)$ gần mỗi điểm là tọa độ của một bản đồ trơn của $T$ (@ex:smf-torus), và trong các tọa độ này $f = (a + b \cos v) \cos u$. Các đạo hàm riêng của nó là
$$ \frac{\partial f}{\partial u} = -(a + b \cos v) \sin u , \qquad \frac{\partial f}{\partial v} = -b \sin v \cos u . $$
Cả hai cùng triệt tiêu chỉ khi $\sin u = 0$ và $\sin v = 0$. Vậy $f$ có bốn điểm tới hạn, với $u, v \in \{ 0, \pi \}$, và bốn giá trị tới hạn
$$ a + b , \qquad a - b , \qquad -(a - b) , \qquad -(a + b) . $$
Mỗi giá trị $c$ khác là chính quy, và $f^{-1}(c)$ là một đa tạp compact $1$ chiều: rỗng khi $\lvert c \rvert > a + b$, một đường tròn khi $a - b < \lvert c \rvert < a + b$, và hai đường tròn khi $\lvert c \rvert < a - b$. @fig:pou-sard vẽ các tập mức này. Các giá trị tới hạn là các độ cao tại đó hình dạng của tập mức thay đổi.

::: figure fig:pou-sard {fig=g4-pou-sard width=1.0}
(a) Mặt xuyến với $a = 2$ và $b = 0.75$ được dựng đứng, cùng các tập mức của độ cao $f(\mathbf{x}) = x^1$. Bốn điểm tới hạn được đánh dấu. (b) Trục độ cao với bốn giá trị tới hạn $\pm 2.75$ và $\pm 1.25$, và số đường tròn trong tập mức giữa chúng. Các giá trị tới hạn tạo thành một tập hữu hạn, có độ đo không, đúng như @thm:pou-sard khẳng định.
:::

::: check chk:pou-sard
1. Chứng tỏ rằng một tập đếm được trong $\mathbb{R}^n$ có độ đo không.
2. Tìm các điểm tới hạn và các giá trị tới hạn của $f(x) = x^3 - 3x$ trên $\mathbb{R}$.
3. Cho $f \colon \mathbb{R} \to \mathbb{R}$ là hàm hằng. Những điểm nào là điểm tới hạn, và những giá trị nào là giá trị tới hạn? Điều này có phù hợp với @thm:pou-sard không?
:::
