---
title: "Đi qua một giá trị tới hạn"
source: content/G9-differential-topology/06-morse-theory/05-mrse-cells.md
source_hash: "42cde23a"
translator: agent
reviewed_by: ""
---

Tại một điểm tới hạn chỉ số $\lambda$, đa tạp mức dưới thay đổi. Sai khác đồng luân, sự thay đổi này là một ô có số chiều $\lambda$. Trước hết ta chứng tỏ rằng việc thay ánh xạ dán bằng một ánh xạ đồng luân với nó không có ảnh hưởng, sau đó ta tìm ô này, rồi đi lên qua mọi giá trị tới hạn.

## Các ô và các đồng luân

Đặt $D = D^\lambda$ và cho $\varphi \colon S^{\lambda-1} \to X$ là một ánh xạ liên tục. Như trong G5, ta ký hiệu $X \cup_\varphi D$ là không gian $X$ với [[cell-attachment|một ô được dán vào]] bằng $\varphi$. Ta viết các điểm của $D$ dưới dạng $su$ với $0 \leq s \leq 1$ và $u \in S^{\lambda-1}$. Với $\lambda = 0$, mặt cầu này rỗng, và không gian mới gồm $X$ và thêm một điểm.

::: lemma lem:mrse-attach (Thay đổi ánh xạ dán và không gian) {lean="none: Mathlib không có định lý đồng luân cho việc dán một ô với các ánh xạ này"}
1. Nếu $\varphi_0$ và $\varphi_1 \colon S^{\lambda-1} \to X$ đồng luân với nhau thì $X \cup_{\varphi_0} D$ và $X \cup_{\varphi_1} D$ tương đương đồng luân với nhau. Nếu $\varphi_t$ là đồng luân này thì một phép tương đương là ánh xạ $k$ với $k(x) = x$ trên $X$ và
$$ k(su) = \begin{cases} 2su & \text{khi } s \leq \frac12 , \\ \varphi_{2-2s}(u) & \text{khi } s \geq \frac12 . \end{cases} $$ {#eq:mrse-k}
2. Nếu $h \colon X \to Y$ là một [[homotopy-equivalence|tương đương đồng luân]] thì ánh xạ $H \colon X \cup_\varphi D \to Y \cup_{h\varphi} D$, bằng $h$ trên $X$ và là ánh xạ đồng nhất trên ô mở, là một tương đương đồng luân.
:::

::: proof
Với $\lambda = 0$, các không gian mới là $X$ và $Y$, mỗi không gian thêm một điểm, và cả hai phần đều đúng. Giả sử $\lambda \geq 1$. Mọi ánh xạ dưới đây được cho bằng các công thức trên $X$ và trên $D$ trùng nhau trên $S^{\lambda-1}$, nên chúng liên tục trên các không gian thương. Các đồng luân liên tục theo @cor:htpy-quotient-homotopy.

*Phần 1.* Gọi $k'$ là ánh xạ theo chiều ngược lại, được tạo từ đồng luân $\varphi_{1-t}$. Ánh xạ $k'k$ là ánh xạ đồng nhất trên $X$. Trên đĩa, nó là $4su$ khi $s \leq \frac14$. Khi $\frac14 \leq s \leq \frac12$, nó chạy dọc theo đường $t \mapsto \varphi_t(u)$ từ $\varphi_0(u)$ đến $\varphi_1(u)$, và khi $s \geq \frac12$ nó chạy ngược lại trên cùng đường này. Với $\tau \in [0, 1]$, cho ánh xạ $j_\tau$ chỉ chạy đến thời điểm $1 - \tau$ trên đường này rồi quay lại. Đây là một đồng luân giữ cố định mọi điểm của $X$. Nó kết thúc ở một ánh xạ bằng $4su$ khi $s \leq \frac14$ và bằng $\varphi_0(u)$ khi $s \geq \frac14$. Các ánh xạ $su \mapsto \min(\rho s, 1)\, u$ với $1 \leq \rho \leq 4$ nối ánh xạ này với ánh xạ đồng nhất. Vậy $k'k \simeq \operatorname{id}$, và do tính đối xứng $kk' \simeq \operatorname{id}$.

*Phần 2, một nghịch đảo trái.* Cho $g \colon Y \to X$ là một nghịch đảo đồng luân của $h$, và cho $h_t \colon X \to X$ là một đồng luân từ $h_0 = gh$ đến $h_1 = \operatorname{id}$. Gọi $G \colon Y \cup_{h\varphi} D \to X \cup_{gh\varphi} D$ là ánh xạ bằng $g$ trên $Y$ và là ánh xạ đồng nhất trên ô mở. Gọi $k \colon X \cup_{gh\varphi} D \to X \cup_\varphi D$ là ánh xạ của phần 1 ứng với đồng luân $h_t\varphi$ từ $gh\varphi$ đến $\varphi$. Khi đó $kGH$ bằng $gh$ trên $X$, và trên đĩa nó là @eq:mrse-k với $\varphi_t = h_t\varphi$. Với $\tau \in [0, 1]$, đặt $q_\tau(x) = h_\tau(x)$ và
$$ q_\tau(su) = \begin{cases} \frac{2}{1+\tau} \, su & \text{khi } s \leq \frac{1+\tau}{2} , \\ h_{2-2s+\tau}\varphi(u) & \text{khi } s \geq \frac{1+\tau}{2} . \end{cases} $$
Tại $s = \frac{1+\tau}{2}$, cả hai dòng cho $\varphi(u)$, và khi $s = 1$, dòng thứ hai cho $h_\tau\varphi(u) = q_\tau(\varphi(u))$. Vậy đây là một đồng luân từ $q_0 = kGH$ đến $q_1 = \operatorname{id}$, và $kG$ là một nghịch đảo đồng luân trái của $H$.

*Phần 2, kết thúc.* Điều ta vừa chứng minh đúng với mỗi tương đương đồng luân $h$ và mỗi $\varphi$. Vậy nó cũng đúng với $g$ và $h\varphi$: ánh xạ $G$ có một nghịch đảo đồng luân trái. Gọi $k'$ là nghịch đảo đồng luân của $k$. Từ $kGH \simeq \operatorname{id}$ ta được $GH \simeq k'$, nên $G(Hk) \simeq \operatorname{id}$. Vậy $G$ cũng có một nghịch đảo đồng luân phải, nên nó là một tương đương đồng luân. Khi đó $H \simeq G'k'$, trong đó $G'$ là một nghịch đảo đồng luân của $G$, và $H$ là một tương đương đồng luân.
:::

## Một mức tới hạn

::: theorem thm:mrse-cell (Một điểm tới hạn dán thêm một ô) {lean="none: Mathlib không có hàm Morse"}
Cho $f$, $\xi$ và $a < c < b$ như trong @def:mrse-discs, và cho $p_1, \dots, p_m$ là các điểm tới hạn trên mức $c$, với các chỉ số $\lambda_1, \dots, \lambda_m$. Khi đó phép bao hàm
$$ X_a \cup D_-(p_1) \cup \dots \cup D_-(p_m) \ \subseteq \ X_b $$ {#eq:mrse-union}
là một tương đương đồng luân. Vậy $X_b$ tương đương đồng luân với $X_a$ có dán thêm, với mỗi $i$, một ô có số chiều $\lambda_i$ dọc theo mặt cầu $S_-(p_i) \subseteq f^{-1}(a)$.
:::

::: proof
Chọn $\varepsilon > 0$ với $a < c - \varepsilon$ và $c + \varepsilon < b$, và chọn các bản đồ Morse rời nhau tại các điểm $p_i$, chứa các quả cầu $|\mathbf{x}|^2 + |\mathbf{y}|^2 \leq 2\varepsilon$, mà trong đó $\xi = (-\mathbf{x}, \mathbf{y})$. Gọi $e_i$ là đĩa $\{ \mathbf{y} = \mathbf{0}, |\mathbf{x}|^2 \leq \varepsilon \}$ trong bản đồ thứ $i$. Đây là phần của $D_-(p_i)$ có $f \geq c - \varepsilon$. Ta so sánh bốn không gian:
$$ X_a \cup \bigcup D_-(p_i) , \qquad X_{c-\varepsilon} \cup \bigcup e_i , \qquad X_{c+\varepsilon} , \qquad X_b . $$
Mỗi không gian nằm trong không gian kế tiếp, và ta chứng tỏ rằng mỗi phép bao hàm là một tương đương đồng luân.

*Từ không gian thứ hai đến không gian thứ ba: một hàm thứ hai.* Cho $\mu \colon [0, \infty) \to \mathbb{R}$ là một hàm trơn với $\mu(0) > \varepsilon$, với $\mu(r) = 0$ khi $r \geq 2\varepsilon$, và với $-1 < \mu' \leq 0$. Đặt $F = f$ bên ngoài các bản đồ, và trong mỗi bản đồ đặt
$$ F = f - \mu\bigl( |\mathbf{x}|^2 + 2|\mathbf{y}|^2 \bigr) = c - |\mathbf{x}|^2 + |\mathbf{y}|^2 - \mu\bigl( |\mathbf{x}|^2 + 2|\mathbf{y}|^2 \bigr) . $$
Tập mà trên đó $\mu \neq 0$ nằm trong quả cầu bán kính $\sqrt{2\varepsilon}$, nên $F$ trơn trên $X$. Hàm này có các tính chất sau, xem @fig:mrse-attach.

(i) $\{ F \leq c + \varepsilon \} = X_{c+\varepsilon}$. Ta có $F \leq f$. Tại những điểm mà $F \neq f$, ta có $|\mathbf{x}|^2 + 2|\mathbf{y}|^2 < 2\varepsilon$, nên $f \leq c + |\mathbf{y}|^2 < c + \varepsilon$.

(ii) $F$ và $f$ có cùng các điểm tới hạn. Là một hàm của $|\mathbf{x}|^2$ và $|\mathbf{y}|^2$, $F$ có các đạo hàm riêng $-1 - \mu' < 0$ và $1 - 2\mu' \geq 1$. Vậy trong bản đồ, $dF = \mathbf{0}$ chỉ tại điểm mà $\mathbf{x} = \mathbf{0}$ và $\mathbf{y} = \mathbf{0}$.

(iii) $F^{-1}([c - \varepsilon, c + \varepsilon])$ compact và không chứa điểm tới hạn nào. Theo (i) và $F \leq f$, đây là một tập con đóng của $f^{-1}([c - \varepsilon, c + \varepsilon])$. Các điểm tới hạn của $F$ ở đó chỉ có thể là các $p_i$, nhưng $F(p_i) = c - \mu(0) < c - \varepsilon$.

Theo (i), (iii) và @thm:mrse-regular-interval, tập $\{ F \leq c - \varepsilon \}$ là một co rút biến dạng của $X_{c+\varepsilon}$.

*Một phép biến dạng trong bản đồ.* Tập $\{ F \leq c - \varepsilon \}$ là hợp của $X_{c-\varepsilon}$ và các tập đóng $B_i$, trong đó $B_i$ gồm mọi điểm của quả cầu thứ $i$ có $F \leq c - \varepsilon \leq f$. Trên $B_i$, đặt
$$ r_t(\mathbf{x}, \mathbf{y}) = \begin{cases} (\mathbf{x}, t\mathbf{y}) & \text{nếu } |\mathbf{x}|^2 \leq \varepsilon , \\ (\mathbf{x}, s_t\mathbf{y}) & \text{nếu } \varepsilon \leq |\mathbf{x}|^2 , \end{cases} \qquad s_t = t + (1 - t) \sqrt{\frac{|\mathbf{x}|^2 - \varepsilon}{|\mathbf{y}|^2}} , $$
trong đó $t$ chạy từ $1$ đến $0$. Từ $f \geq c - \varepsilon$ ta được $|\mathbf{x}|^2 - \varepsilon \leq |\mathbf{y}|^2$, nên $s_t \in [0, 1]$. Khi $|\mathbf{x}|^2 = \varepsilon$, hai dòng trùng nhau. Tại những điểm có $\mathbf{y} = \mathbf{0}$ và $|\mathbf{x}|^2 = \varepsilon$, ta đặt $s_t\mathbf{y} = \mathbf{0}$, và ánh xạ vẫn liên tục vì $|s_t\mathbf{y}| \leq |\mathbf{y}|$. Theo (ii), $F$ giảm khi $|\mathbf{y}|$ giảm, nên $r_t$ ở lại trong $\{ F \leq c - \varepsilon \}$.

Khi kết thúc, tức là khi $t = 0$, một điểm có $|\mathbf{x}|^2 \leq \varepsilon$ nằm trong $e_i$. Một điểm có $|\mathbf{x}|^2 \geq \varepsilon$ nằm trên mức $f = c - \varepsilon$, vì khi đó $|s_0\mathbf{y}|^2 = |\mathbf{x}|^2 - \varepsilon$. Các điểm của $e_i$ không di chuyển, và các điểm của $B_i$ có $f = c - \varepsilon$ cũng không di chuyển, vì ở đó $s_t = 1$ hoặc $\mathbf{y} = \mathbf{0}$. Vậy $r_t$ và ánh xạ đồng nhất trên $X_{c-\varepsilon}$ trùng nhau tại những nơi mà cả hai được xác định. Hai ánh xạ này cùng nhau cho thấy $X_{c-\varepsilon} \cup \bigcup e_i$ là một co rút biến dạng của $\{ F \leq c - \varepsilon \}$, và do đó của $X_{c+\varepsilon}$.

*Từ không gian thứ ba đến không gian thứ tư.* Theo @thm:mrse-regular-interval, $X_{c+\varepsilon}$ là một co rút biến dạng của $X_b$.

*Từ không gian thứ nhất đến không gian thứ hai.* Cho $\iota \colon X_a \to X_{c-\varepsilon}$ là phép bao hàm, là một tương đương đồng luân theo @thm:mrse-regular-interval. Cho $j_i \colon S^{\lambda_i-1} \to X_a$ là phép nhúng có ảnh $S_-(p_i)$ của @prop:mrse-discs. Dùng @lem:mrse-attach lần lượt cho từng ô. Theo phần 2, $\iota$ mở rộng được thành một tương đương đồng luân giữa $X_a$ có dán thêm các ô bằng các $j_i$ và $X_{c-\varepsilon}$ có dán thêm các ô bằng các $\iota j_i$. Hình vành khăn $D_-(p_i) \cap X_{c-\varepsilon}$ là một đồng luân trong $X_{c-\varepsilon}$ từ $\iota j_i$ đến ánh xạ biên của $e_i$. Vậy phần 1 của bổ đề cho một phép tương đương đến $X_{c-\varepsilon} \cup \bigcup e_i$. Theo @eq:mrse-k, phép tương đương này biến nửa trong của ô thứ $i$ thành $e_i$ và biến nửa ngoài thành hình vành khăn. Vậy trên mỗi ô ánh xạ hợp là một phép đồng phôi $D^{\lambda_i} \to D_-(p_i)$, và trên $X_a$ nó là phép bao hàm. Do đó ánh xạ hợp là phép bao hàm của không gian thứ nhất vào không gian thứ hai. Không gian thứ nhất là $X_a$ có dán thêm các ô bằng các $j_i$, vì $X_a$ đóng và các đĩa đều compact.
:::

::: figure fig:mrse-attach {fig=g9-mrse-attach width=0.9}
Chứng minh của @thm:mrse-cell tại một điểm yên ngựa. (a) Tập $X_{c-\varepsilon}$ và tập $\{ F \leq c - \varepsilon \}$, có thêm một dải nằm giữa hai phần. Cả hai phần cùng với dải là một co rút biến dạng của $X_{c+\varepsilon}$. (b) Dải co lại dọc theo các đoạn thẳng đứng về $X_{c-\varepsilon}$ và đoạn thẳng $e$.
:::

Nếu chỉ dùng chính hàm $f$ thì không được. Tập $X_{c+\varepsilon}$ cũng lớn hơn ở những nơi xa $p$, và ở đó dòng phải đưa nó xuống $X_{c-\varepsilon}$. Hàm $F$ làm cả hai việc cùng một lúc, vì giá trị tới hạn của nó đã nằm dưới $c - \varepsilon$.

## Mọi mức tới hạn

::: theorem thm:mrse-cw (Một ô cho mỗi điểm tới hạn) {lean="none: Mathlib không có hàm Morse"}
Cho $M$ là một đa tạp không có biên, và cho $f \colon M \to \mathbb{R}$ là một hàm Morse [[proper-map|riêng]], bị chặn dưới và có hữu hạn điểm tới hạn. Khi đó $M$ tương đương đồng luân với một phức CW hữu hạn có đúng $c_\lambda$ ô số chiều $\lambda$ với mỗi $\lambda$, trong đó $c_\lambda$ là số điểm tới hạn chỉ số $\lambda$. Nếu $a$ là một giá trị chính quy thì điều tương tự đúng với $M_a$ và các điểm tới hạn trong $M_a$.

Nói riêng, mỗi đa tạp đóng có kiểu đồng luân của một phức CW hữu hạn, với một ô cho mỗi điểm tới hạn của một hàm Morse bất kỳ trên nó.
:::

::: proof
Gọi $v_1 < \dots < v_m$ là các giá trị tới hạn. Chọn các giá trị chính quy $a_0 < v_1 < a_1 < v_2 < \dots < v_m < a_m$, trong đó $a_0$ nhỏ hơn mọi giá trị của $f$. Các tập $f^{-1}([a, b])$ compact, vì $f$ là ánh xạ riêng. Bằng quy nạp ta chứng tỏ rằng có một tương đương đồng luân $h \colon M_{a_j} \to K_j$ đến một phức CW hữu hạn $K_j$ có đúng số ô cần thiết. Với $j = 0$, cả hai không gian đều rỗng.

Theo @thm:mrse-cell, $M_{a_{j+1}}$ tương đương đồng luân với $M_{a_j}$ có dán thêm các ô số chiều $\lambda_i$ bằng các ánh xạ $j_i$. Theo phần 2 của @lem:mrse-attach, nó tương đương đồng luân với $K_j$ có dán thêm các ô bằng các ánh xạ $h j_i \colon S^{\lambda_i-1} \to K_j$. Theo định lý xấp xỉ tế bào (@thm:cell-approximation), $h j_i$ đồng luân với một ánh xạ vào khung $\lambda_i - 1$ chiều của $K_j$. Theo phần 1 của bổ đề, ta có thể dùng ánh xạ này để thay thế. Khi đó không gian mới $K_{j+1}$ là một phức CW: biên của ô mới nằm trong các ô có số chiều thấp hơn.

Bây giờ giả sử $v_m < a \leq b$. Khi đó $M_a$ là một co rút biến dạng của $M_b$, nên $K_m$ ứng với mỗi giá trị chính quy $a > v_m$. Cùng lập luận này giữa hai giá trị tới hạn chứng minh khẳng định về $M_a$. Còn phải so sánh $M_a$ với $M$ khi $a > v_m$. Nếu $M$ compact, lấy $a$ lớn hơn giá trị lớn nhất của $f$. Trong trường hợp tổng quát, đặt $\eta = \xi/(\xi f)$ trên tập mở $\{ f > v_m \}$. Dọc theo một đường cong của $\eta$ xuất phát từ một điểm của mức $a$, $f$ tăng với tốc độ $1$. Nếu đường cong này kết thúc sau một thời gian hữu hạn $T$ thì nó nằm trong tập compact $f^{-1}([a, a + T])$, mâu thuẫn với @prop:vff-escape. Vậy đường cong tồn tại với mọi thời gian dương, và như trong @eq:mrse-phi ta được một vi phôi từ $f^{-1}(a) \times [a, \infty)$ lên $\{ f \geq a \}$ mà theo đó $f$ là tọa độ thứ hai. Do đó $M_a$ là một co rút biến dạng của $M$.
:::

Phức này không cần đến một phép tam giác phân, và số ô của nó là số điểm tới hạn, một số có thể nhỏ. Một phép tam giác phân của mặt xuyến có ít nhất $42$ đơn hình, còn phức dưới đây có $4$ ô.

::: example ex:mrse-torus-cells (Các ô của chiếc vòng)
Với chiếc vòng đứng, phức bắt đầu bằng một điểm. Hai điểm chỉ số $1$ dán thêm hai đoạn thẳng. Mỗi đoạn có cả hai đầu mút trong một không gian liên thông, nên ta được một bó gồm hai đường tròn. Ô cuối cùng là một đĩa có biên được dán vào bó đường tròn này dọc theo một vòng nào đó. Đồng điều của mặt xuyến cho thấy vòng này bằng $0$ trong $H_1$. Định lý không cho biết vòng này là vòng nào, và để tìm nó ta phải theo dõi $S_-(p)$ của điểm cực đại xuống các mức thấp hơn.
:::

::: pitfall pit:mrse-homotopy (Bằng nhau sai khác đồng luân)
$M$ tương đương đồng luân với phức $K$, chứ không đồng phôi với nó. Hàm $|\mathbf{x}|^2$ trên $\mathbb{R}^n$ có một điểm tới hạn, và $K$ là một điểm. Ngay cả khi $M$ đóng, tức là khi các số chiều bằng nhau, số ô trong mỗi số chiều cũng không xác định $M$. Mặt xuyến và chai Klein đều có một hàm Morse với các số $1, 2, 1$.
:::

Một nhận xét về trường hợp có vô hạn điểm tới hạn: một hàm Morse riêng và bị chặn dưới có hữu hạn điểm tới hạn trong mỗi $M_a$. Định lý cho các phức $K_j$ ngày càng lớn, và hợp của chúng là một phức CW tương đương đồng luân với $M$ [@milnor1963, Mục 3]. Ta không dùng điều này.

Cũng có một dạng của định lý cho hàm $f$ của @cor:mrse-cobordism trên một đa tạp với $\partial X = V \sqcup V'$. Phép quy nạp bắt đầu từ $V \times [0, a]$ chứ không từ tập rỗng. Vậy $X$ tương đương đồng luân với $V$ có dán thêm các ô, mỗi ô ứng với một điểm tới hạn.

::: check chk:mrse-cells
1. Một hàm Morse trên một mặt đóng liên thông có đúng một điểm tới hạn chỉ số $0$, ba điểm chỉ số $1$ và một điểm chỉ số $2$. Sai khác đồng luân, $M_a$ là không gian nào khi $a$ nằm trên mọi điểm chỉ số $1$ và nằm dưới điểm cực đại?
2. Trong chứng minh của @thm:mrse-cell, điều kiện $\mu(0) > \varepsilon$ được dùng ở đâu, và điều kiện $\mu' > -1$ được dùng ở đâu?
3. Bốn không gian của chứng minh là gì với $f = x^2$ trên $\mathbb{R}$ và $c = 0$?
:::
