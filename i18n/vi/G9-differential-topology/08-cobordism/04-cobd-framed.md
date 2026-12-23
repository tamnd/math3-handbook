---
title: "Các đa tạp có khung pháp"
source: content/G9-differential-topology/08-cobordism/04-cobd-framed.md
source_hash: "d86bba7e"
translator: agent
reviewed_by: ""
---

Trong Chương 4, một ánh xạ $M \to S^n$ trên một $n$-đa tạp có định hướng trở thành một tập hữu hạn các điểm mang dấu. Dấu cho biết ánh xạ xoay một quả cầu nhỏ quanh điểm đó như thế nào. Với một ánh xạ vào một mặt cầu có số chiều nhỏ hơn, nghịch ảnh của một điểm là một đa tạp con, và dấu trở thành một khung pháp. Trong mục này, $M$ là một đa tạp đóng có số chiều $m$, và $k \geq 1$.

## Khung pháp và ánh xạ vào một mặt cầu

::: definition def:cobd-framed (Đa tạp con có khung pháp và cobordism có khung pháp) {lean="none: Mathlib không có phân thớ pháp của một đa tạp con"}
Một **đa tạp con có khung pháp** với đối chiều $k$ của $M$ là một cặp $(S, v)$. Ở đây $S \subseteq M$ là một đa tạp con đóng có số chiều $m - k$, có thể rỗng, và $v = (v_1, \dots, v_k)$ là các trường trơn gồm các vectơ $v_i(x) \in T_xM$ dọc theo $S$ mà các lớp của chúng tạo thành một cơ sở của $T_xM / T_xS$ tại mỗi $x \in S$.

Một **cobordism có khung pháp** từ $(S_0, v)$ đến $(S_1, v')$ là một cặp $(W, w)$. Ở đây $W \subseteq [0, 1] \times M$ là một đa tạp con compact có đối chiều $k$, và $w = (w_1, \dots, w_k)$ là một khung pháp như trên, bây giờ là của $T([0, 1] \times M)/TW$. Với một $\varepsilon > 0$ nào đó, cặp này là $([0, \varepsilon] \times S_0, v)$ khi $t \leq \varepsilon$ và là $([1 - \varepsilon, 1] \times S_1, v')$ khi $t \geq 1 - \varepsilon$. Biên của $W$ là $W \cap (\{0, 1\} \times M)$.
:::

Nếu có một cobordism có khung pháp từ $S$ đến $S'$ và một từ $S'$ đến $S''$, hãy đặt cái này lên trên cái kia và co khoảng lại. Các tích ở hai đầu khớp với nhau. Phép phản xạ $t \mapsto 1 - t$ cho một cobordism từ $S'$ đến $S$. Vậy cobordism có khung pháp là một quan hệ tương đương. Chỉ các lớp của $v_i(x)$ modulo $T_xS$ là quan trọng. Để thấy điều đó, cho $u_i(x) \in T_xS$. Từ $v$ đến $v + u$ có cobordism có khung pháp $[0, 1] \times S$ với khung pháp $v + \eta(t) u$, trong đó $\eta$ trơn, bằng $0$ ở gần $0$ và bằng $1$ ở gần $1$. Theo cùng cách đó, một phép đồng luân của các khung pháp là một cobordism có khung pháp, sau khi ta làm cho nó trơn và là hằng ở gần hai đầu.

*Từ ánh xạ đến khung pháp.* Ta dùng mặt cầu $S^k \subset \mathbb{R}^{k+1}$ với điểm $p = (1, 0, \dots, 0)$. Cơ sở $b = (\mathbf{e}_2, \dots, \mathbf{e}_{k+1})$ của $T_pS^k$ là dương, vì vectơ hướng ra ngoài $\mathbf{e}_1$ đứng đầu. Cho $f \colon M \to S^k$ là một ánh xạ trơn, cho $y$ là một giá trị chính quy, và cho $b'$ là một cơ sở dương của $T_yS^k$. Khi đó $S = f^{-1}(y)$ nhận khung pháp $v$ với $df(v_i) = b_i'$. Nếu $M$ có định hướng thì $S$ mang định hướng nghịch ảnh của Chương 4: một cơ sở dương của $T_xM$ gồm $v_1, \dots, v_k$ trước, rồi đến một cơ sở dương của $T_xS$. Theo quy tắc này, mỗi đa tạp con có khung pháp của một đa tạp có định hướng đều có định hướng.

*Từ khung pháp đến ánh xạ.* Cho $s \colon [0, \infty) \to [0, 1]$ là một hàm trơn với $s(r) = r$ ở gần $0$, $s' > 0$ trên $[0, 1)$ và $s = 1$ trên $[1, \infty)$. Ánh xạ
$$ c \colon \mathbb{R}^k \to S^k , \qquad c(\mathbf{x}) = \Bigl( \cos(\pi s(|\mathbf{x}|)) , \ \sin(\pi s(|\mathbf{x}|)) \, \frac{\mathbf{x}}{|\mathbf{x}|} \Bigr) $$ {#eq:cobd-collapse}
giống như ánh xạ trong @eq:oint-collapse, bây giờ có tâm tại $p$. Nó là một vi phôi từ quả cầu đơn vị mở lên $S^k \setminus \{-p\}$, và nó biến mọi điểm khác thành $-p$. Ngoài ra $c(\mathbf{0}) = p$, và $dc_{\mathbf{0}}$ biến cơ sở chính tắc thành $\pi b$. Bây giờ cho $(S, v)$ là một đa tạp con có khung pháp. Theo @thm:tubn-tubular và nhờ khung pháp, có một vi phôi $e$ từ $S \times \mathbb{R}^k$ lên một lân cận của $S$ với $e(x, \mathbf{0}) = x$ và $\partial e / \partial u_i = v_i$ modulo $TS$ tại $(x, \mathbf{0})$. Đặt
$$ f_{S, v}(e(x, \mathbf{u})) = c(\mathbf{u}) , \qquad f_{S, v} = -p \ \text{ ở ngoài ống} . $$ {#eq:cobd-collapse-map}
Ánh xạ này trơn, vì tập $e(S \times \{ |\mathbf{u}| \leq 1 \})$ compact. Nó co phần bù của một ống thành một điểm. Ta có $f_{S,v}^{-1}(p) = S$, và khung pháp là $v$, sai khác nhân tử $\pi$. @fig:cobd-framed cho thấy trường hợp các điểm trong một mặt.

::: figure fig:cobd-framed {fig=g9-cobd-framed width=0.95}
Ba điểm có khung pháp trong một mặt và ánh xạ $f$ vào $S^2$. Mỗi đĩa phủ mặt cầu một lần, với tâm nằm trên $p$ và biên nằm trên $-p$. Phần còn lại, được tô màu, đi vào $-p$. Các khung pháp tại $x_1$ và $x_2$ là dương, khung pháp tại $x_3$ là âm, và bậc bằng $1$.
:::

::: theorem thm:cobd-pontryagin (Định lý Pontryagin) {lean="none: Mathlib không có giá trị chính quy của các ánh xạ giữa các đa tạp và không có đa tạp con có khung pháp"}
Cho $M$ là một đa tạp đóng và $k \geq 1$. Với một ánh xạ liên tục $M \to S^k$, hãy chọn một ánh xạ trơn $f$ trong lớp đồng luân của nó, một giá trị chính quy $y$ của $f$ và một cơ sở dương của $T_yS^k$. Lớp của $f^{-1}(y)$ với khung pháp của nó không phụ thuộc vào các cách chọn, và điều này cho một song ánh giữa

- các lớp đồng luân của các ánh xạ $M \to S^k$, và
- các lớp cobordism có khung pháp của các đa tạp con có khung pháp với đối chiều $k$ của $M$.
:::

Đa tạp $M$ không cần có định hướng. Phần cốt lõi của chứng minh là bổ đề sau. Bổ đề này nói rằng một ánh xạ được xác định, sai khác một đồng luân, bởi dáng điệu bậc nhất của nó tại một thớ.

::: lemma lem:cobd-same-frame (Một thớ có khung pháp xác định ánh xạ) {lean="none: Mathlib không có giá trị chính quy của các ánh xạ giữa các đa tạp"}
Cho $f, g \colon M \to S^k$ là các ánh xạ trơn có giá trị chính quy $p$ và có cùng một thớ $S = f^{-1}(p) = g^{-1}(p)$. Nếu $df_x = dg_x$ với mọi $x \in S$ thì $f$ và $g$ đồng luân với nhau.
:::

::: proof
*Ở gần $S$.* Cho $\zeta \colon S^k \setminus \{-p\} \to \mathbb{R}^k$ là phép chiếu nổi từ $-p$, sao cho $\zeta(p) = \mathbf{0}$. Chọn một ống $e \colon S \times \mathbb{R}^k \to M$ cho khung pháp mà $f$ và $\zeta$ xác định, sao cho đạo hàm của $\mathbf{u} \mapsto \zeta(f(e(x, \mathbf{u})))$ tại $\mathbf{0}$ là ánh xạ đồng nhất. Nếu số $\varepsilon > 0$ nhỏ thì $f(e(x, \mathbf{u})) \neq -p$ khi $|\mathbf{u}| \leq \varepsilon$, vì $S$ compact. Với các $\mathbf{u}$ này và với $0 < t \leq 1$, đặt
$$ F_t(x, \mathbf{u}) = \tfrac{1}{t} \, \zeta\bigl( f(e(x, t\mathbf{u})) \bigr) , \qquad F_0(x, \mathbf{u}) = \mathbf{u} . $$ {#eq:cobd-blow-up}
Ánh xạ $F$ trơn theo $(t, x, \mathbf{u})$, vì $\zeta(f(e(x, \mathbf{u}))) = A(x, \mathbf{u}) \mathbf{u}$ với một ma trận trơn $A$ và $A(x, \mathbf{0}) = I$. Với $\mathbf{u} \neq \mathbf{0}$ và mọi $t$, giá trị của $F$ khác $\mathbf{0}$, vì $f^{-1}(p) = S$. Cho $\eta \colon [0, \varepsilon] \to [0, 1]$ là một hàm liên tục, bằng $0$ trên $[0, \varepsilon/2]$ và bằng $1$ tại $\varepsilon$. Hãy đổi $f$ trong ống $|\mathbf{u}| \leq \varepsilon$ thành $\zeta^{-1}(F_{\eta(|\mathbf{u}|)}(x, \mathbf{u}))$. Các ánh xạ nhận được khi thay $\eta$ bằng $(1 - s) + s\eta$, với $0 \leq s \leq 1$, là một phép đồng luân từ $f$ đến ánh xạ mới $f'$. Phép đồng luân này là hằng ở ngoài ống, và $f'^{-1}(p) = S$. Khi $|\mathbf{u}| \leq \varepsilon/2$, ta có $f'(e(x, \mathbf{u})) = \zeta^{-1}(\mathbf{u})$. Hãy làm như vậy với $g$, với cùng ống đó và một $\varepsilon$ chung. Điều này làm được vì $dg = df$ trên $S$. Bây giờ $f' = g'$ trên ống có bán kính $\varepsilon/2$.

*Ở xa $S$.* Trên phần còn lại $M_0$ của $M$, cả hai ánh xạ không nhận giá trị $p$. Tập $S^k \setminus \{p\}$ vi phôi với $\mathbb{R}^k$. Trong $\mathbb{R}^k$, các đoạn thẳng nối các giá trị của $f'$ và $g'$ cho một phép đồng luân, và phép đồng luân này là hằng trên $\partial M_0$, nơi hai ánh xạ trùng nhau. Vậy $f' \simeq g'$.
:::

::: proof (Chứng minh của định lý)
*Bước 1. Lớp được xác định tốt.* Cho $f$ và $g$ là hai ánh xạ trơn đồng luân với nhau, cả hai có giá trị chính quy $y$, và lấy cùng một cơ sở tại $y$. Theo @cor:trnv-smooth-homotopy, có một phép đồng luân trơn $F \colon [0, 1] \times M \to S^k$, và ta có thể chọn nó là hằng theo $t$ ở gần $t = 0$ và ở gần $t = 1$. Ở đó $F$ hoành với $y$. Theo @thm:trnv-extension, ta thay đổi $F$ ở xa hai đầu sao cho $F$ và $\partial F$ hoành với $y$ ở mọi nơi. Theo @thm:trnv-preimage-boundary, $W = F^{-1}(y)$ là một đa tạp con compact với $\partial W = W \cap (\{0,1\} \times M)$. Với khung pháp mà $F$ biến thành cơ sở đã chọn, $W$ là một cobordism có khung pháp.

Hai cơ sở dương tại $y$ được nối với nhau bằng một đường gồm các cơ sở. Dọc theo $[0, 1] \times f^{-1}(y)$, đường này cho một phép đồng luân của các khung pháp. Cuối cùng, cho $y'$ là một giá trị chính quy khác. Có một đường trơn $R_t$ trong $SO(k+1)$ từ ánh xạ đồng nhất đến một phép quay với $R_1(y) = y'$. Các ánh xạ $f$ và $R_1 \circ f$ đồng luân với nhau, và $(R_1 \circ f)^{-1}(y') = f^{-1}(y)$, với cùng khung pháp đối với cơ sở $dR_1(b')$. Vậy tại $y'$, ánh xạ $f$ cho cùng lớp với $R_1 \circ f$, và đó là lớp mà $f$ cho tại $y$.

*Bước 2. Toàn ánh.* Lớp của $(S, v)$ nhận được từ ánh xạ $f_{S,v}$.

*Bước 3. Đơn ánh.* Cho $f$ và $g$ là các ánh xạ trơn có các thớ có khung pháp cobordant với nhau. Nhờ một phép quay như trong Bước 1, ta có thể lấy cả hai thớ tại $p$ với cơ sở $b$. Gọi hai thớ này là $(S_0, v)$ và $(S_1, v')$, và cho $(W, w)$ là một cobordism có khung pháp. Hãy thêm các tích $(-\infty, 0] \times S_0$ và $[1, \infty) \times S_1$ vào $W$. Kết quả $W^+$ là một đa tạp con có khung pháp của $\mathbb{R} \times M$, không có biên. Nó không compact, nhưng nó là một tập con đóng. Ta xem $\mathbb{R} \times M$ như một tập con của một $\mathbb{R} \times \mathbb{R}^K$ nào đó. Cho $e_0 \colon \nu_{W^+} \to \mathbb{R} \times M$ là một ống có hai tính chất của @thm:tubn-tubular, gọi $\bar{w}_i(x)$ là phần của $w_i(x)$ vuông góc với $W^+$, và đặt
$$ e \colon W^+ \times \mathbb{R}^k \to \mathbb{R} \times M , \qquad e(x, \mathbf{u}) = e_0 \Bigl( x , \ \pi \sum_{i=1}^{k} u_i \bar{w}_i(x) \Bigr) . $$
Ở ngoài một tập compact, $W^+$ là một tích, và ở đó các trường $\bar{w}_i$ không phụ thuộc vào $t$. Vậy các độ dài của chúng bị chặn, và $e$ biến $\{ |\mathbf{u}| \leq 1 \}$ thành một tập con đóng của một ống đóng. Theo tính chất 2, ảnh này đóng trong $\mathbb{R} \times M$. Do đó @eq:cobd-collapse-map cho một ánh xạ trơn $G \colon \mathbb{R} \times M \to S^k$ với $G^{-1}(p) = W^+$. Theo tính chất 1, đạo hàm của $e$ theo $u_i$ tại $(x, \mathbf{0})$ là $\pi \bar{w}_i(x)$, và $dc_{\mathbf{0}}$ biến cơ sở chính tắc thành $\pi b$. Vậy $dG(w_i) = dG(\bar{w}_i) = b_i$.

Các hạn chế $G_0$ và $G_1$ của $G$ lên $\{0\} \times M$ và $\{1\} \times M$ đồng luân với nhau. Các vectơ $w_i = v_i$ tại $t = 0$ tiếp xúc với $\{0\} \times M$. Vậy $G_0$ có giá trị chính quy $p$ với thớ có khung pháp $(S_0, v)$, giống như $f$. Vì $df$ và $dG_0$ bằng $0$ trên $TS_0$, hai đạo hàm này bằng nhau tại các điểm của $S_0$. Theo @lem:cobd-same-frame, $f \simeq G_0$, và theo cùng cách đó, $g \simeq G_1$. Vậy $f \simeq g$.
:::

Khi $k > m$, cả hai tập có đúng một phần tử. Khi $k = m$, các đa tạp con có khung pháp là các tập hữu hạn các điểm mang một dấu, nếu $M$ liên thông và có định hướng. Theo @thm:oint-hopf-degree, lớp là tổng các dấu, tức là bậc. Nếu $M$ liên thông và không định hướng được, một điểm có thể đi dọc theo một vòng làm đảo ngược khung pháp của nó. Khi đó chỉ còn lại số điểm modulo $2$. @exr:cobd-points chứng minh cả hai điều này từ định lý của mục này, với $m \geq 2$.

::: pitfall pit:cobd-frame (Khung pháp là một phần của dữ liệu)
Tập rỗng và một đường tròn trong $S^3$ có thể có một cobordism có khung pháp giữa chúng, hoặc không có. Điều này phụ thuộc vào khung pháp của đường tròn, và một hình vẽ của đường tròn không cho thấy khung pháp đó. Ngoài ra, một đa tạp compact $W$ với $\partial W = S$ chưa đủ để có $[S, v] = 0$. Đa tạp $W$ phải nằm trong $[0, 1] \times M$, và khung pháp phải mở rộng được lên $W$.
:::

## Bất biến Hopf là một số móc nối

Giả sử $n \geq 2$ và cho $f \colon S^{2n-1} \to S^n$. Các thớ của hai giá trị chính quy là hai đa tạp con có khung pháp rời nhau có số chiều $n - 1$ trong một mặt cầu có số chiều $2(n-1) + 1$. Đây là số chiều mà ở đó hai đa tạp móc vào nhau được. G5 có một số khác cho $f$: trong không gian $C_f = S^n \cup_f D^{2n}$, phần tử sinh $a \in H^n(C_f)$ có bình phương $a \smile a = H(f) \, b$ (@def:cup-hopf-invariant). Hai số này bằng nhau.

*Sự móc nối trong một mặt cầu.* Cho $K, L \subset S^{2n-1}$ là hai đa tạp con đóng có định hướng rời nhau có số chiều $n - 1$. Chọn một điểm $z$ ở ngoài cả hai và một vi phôi bảo toàn định hướng $S^{2n-1} \setminus \{z\} \to \mathbb{R}^{2n-1}$, tức là một phép chiếu nổi từ $z$, kèm theo một phép phản xạ nếu cần. Gọi $\operatorname{lk}(K, L)$ là số móc nối của hai ảnh (@def:oint-linking-number). Một điểm $z'$ khác cho cùng số đó. Thật vậy, $K \cup L$ có đối chiều $n \geq 2$, nên theo @prop:trnv-complement có một đường trong phần bù của nó dẫn từ $z$ đến $z'$. Các phép quay mang các phép chiếu đi dọc theo đường này, và bậc trong định nghĩa không thay đổi. Vì cùng lý do đó, $\operatorname{lk}(K, L)$ không thay đổi nếu $K$ và $L$ di chuyển mà vẫn rời nhau.

*Phần tử sinh $b$.* Dấu của $b$ là một lựa chọn. Ta định hướng $D^{2n}$ như một tập con của $\mathbb{R}^{2n}$, và định hướng $S^{2n-1}$ như biên của nó. Ta lấy phần tử sinh $b \in H^{2n}(C_f) \cong \mathbb{Z}$ nhận giá trị $1$ trên ô $D^{2n}$ với định hướng này.

::: proposition prop:cobd-hopf-linking (Bất biến Hopf đếm số lần móc nối) {lean="none: Mathlib không có bất biến Hopf và không có số móc nối"}
Giả sử $n \geq 2$, cho $f \colon S^{2n-1} \to S^n$ là một ánh xạ trơn, và cho $y \neq y'$ là các giá trị chính quy. Với các định hướng nghịch ảnh và phần tử sinh $b$ ở trên,
$$ H(f) = \operatorname{lk}\bigl( f^{-1}(y), f^{-1}(y') \bigr) . $$ {#eq:cobd-hopf-linking}
:::

Vậy số móc nối này là một bất biến đồng luân. Để chứng minh, cho $\omega$ và $\omega'$ là các $n$-dạng trên $S^n$ có tích phân bằng $1$. Vì $H^n(S^{2n-1}) = 0$, có một $(n-1)$-dạng $\alpha$ trên $S^{2n-1}$ với $d\alpha = f^*\omega$. Đặt
$$ J(\omega, \omega') = \int_{S^{2n-1}} \alpha \wedge f^*\omega' . $$ {#eq:cobd-hopf-integral}
Một cách chọn $\alpha$ khác sai khác một dạng đóng, và dạng này khớp vì $H^{n-1}(S^{2n-1}) = 0$. Theo định lý Stokes, tích phân không thay đổi.

::: proof (Bước 1. Tích phân là $H(f)$)
*Một đa tạp thay cho $C_f$.* Ta cần các dạng vi phân, mà $C_f$ không phải là một đa tạp. Với một số $N$ lớn, cho $S^{2n-1} \subset S^{N-1}$ là mặt cầu chuẩn, và nhúng $S^{2n-1}$ vào $S^n \times S^{N-1}$ bằng $x \mapsto (f(x), x)$. Phân thớ pháp của ảnh là $f^*TS^n$ cộng với một phân thớ tầm thường có hạng $N - 2n \geq 1$. Phân thớ $TS^n$ cộng với một phân thớ đường thẳng tầm thường là tầm thường, nên phân thớ pháp này tầm thường. Do đó ta có thể gắn một quai chỉ số $2n$ vào $S^n \times D^N$ dọc theo mặt cầu này. Theo @lem:hndl-core, kết quả $X$ tương đương đồng luân với $S^n \times D^N$ có gắn thêm lõi. Hãy co $D^N$ về tâm của nó: ta được một tương đương đồng luân $C_f \simeq X$, và trên $S^n$ nó là $i(y) = (y, \mathbf{0})$. Trên $D^{2n}$, nó là một ánh xạ $\Psi$ với $\Psi|_{S^{2n-1}} = i \circ f$. Theo @thm:trnv-whitney-approximation, ta chọn $\Psi$ trơn mà không thay đổi nó ở gần biên, nơi nó là $(f(x/|x|), r(|x|) \, x)$ với một hàm $r$ bằng $0$ ở gần $1$.

*Bình phương.* Cho $A$ là một $n$-dạng đóng trên phần trong của $X$ có lớp tương ứng với $a$. Thu hẹp $\omega = i^*A$ của nó có tích phân bằng $1$, và $\beta = \Psi^*A$ là một dạng đóng trên $D^{2n}$ với $\beta = f^*\omega$ trên biên. Định lý de Rham (@thm:drc-de-rham) biến $a \smile a$ thành $A \wedge A$. Phần tử sinh của $H_{2n}(C_f)$ mà trên đó $b$ bằng $1$ là lớp của một chu trình gồm ô $D^{2n}$ và một $2n$-xích trong $S^n$. Một dạng bậc $2n$ bằng $0$ trên $S^n$. Vậy $H(f) = \int_{D^{2n}} \beta \wedge \beta$. Vì $D^{2n}$ co rút được, $\beta = d\hat\alpha$. Khi đó $\beta \wedge \beta = d(\hat\alpha \wedge \beta)$, và định lý Stokes cho $H(f) = J(\omega, \omega)$.

*Các dạng khác.* Đặt $\omega_1 = \omega + d\xi$. Khi đó $\alpha + f^*\xi$ ứng với $\omega_1$, và $\int f^*\xi \wedge f^*\omega' = \int f^*(\xi \wedge \omega') = 0$, vì bậc $2n - 1$ lớn hơn $n$. Vậy $J$ không phụ thuộc vào dạng thứ nhất. Theo định lý Stokes, $J(\omega, \omega') = (-1)^n \int f^*\omega \wedge \alpha'$ với $d\alpha' = f^*\omega'$, và đại lượng này là $J(\omega', \omega)$, sai khác một dấu chỉ phụ thuộc vào $n$. Vậy $J$ cũng không phụ thuộc vào dạng thứ hai, và $J(\omega, \omega') = H(f)$ với mọi $\omega$, $\omega'$ có tích phân bằng $1$.
:::

::: proof (Bước 2. Tích phân là một số móc nối)
Đặt $K = f^{-1}(y)$ và $K' = f^{-1}(y')$. Nếu một trong hai tập này rỗng thì một dạng bằng $0$ ở ngoài một đĩa nhỏ quanh điểm tương ứng có dạng kéo về bằng $0$, và cả hai vế bằng $0$. Giả sử cả hai khác rỗng. Chọn các đĩa nhỏ rời nhau $B$ và $B'$ quanh $y$ và $y'$, và các dạng $\omega$ và $\omega'$ lần lượt bằng $0$ ở ngoài $B$ và $B'$. Nếu $B'$ nhỏ thì $f^{-1}(B')$ là một ống của $K'$ mà trên đó $f$ là phép chiếu lên $B'$ (@thm:tubn-ehresmann). Vậy $f^*\omega'$ là một dạng đối ngẫu của $K'$, theo nghĩa của Mục 4.6. Trên ống này, $d\alpha = f^*\omega = 0$. Áp dụng @prop:oint-dual-form cho ống này, cùng với $\alpha \wedge f^*\omega' = (-1)^{n(n-1)} f^*\omega' \wedge \alpha = f^*\omega' \wedge \alpha$, ta được
$$ J(\omega, \omega') = \int_{K'} \alpha . $$ {#eq:cobd-period}

*Hai đồng cấu.* Đặt $E = S^{2n-1} \setminus f^{-1}(\operatorname{int} B)$, trong đó $f^{-1}(B)$ là một ống đóng của $K$. Trên $E$, dạng $\alpha$ đóng, nên $z \mapsto \int_z \alpha$ là một đồng cấu $H_{n-1}(E) \to \mathbb{R}$. Số móc nối với $K$ là một đồng cấu thứ hai. Để thấy điều này, hãy bỏ đi một điểm, việc này không làm thay đổi $H_{n-1}(E)$, và cho $\mu$ là một dạng có tích phân bằng $1$ trên $S^{2n-2}$. Số móc nối là bậc của một ánh xạ $\psi \colon K \times L \to S^{2n-2}$ (@def:oint-linking-number), nên nó bằng $\int_{K \times L} \psi^*\mu$ theo @lem:oint-degree-homology trên mỗi thành phần liên thông của $K \times L$. Nếu lấy tích phân trên $K$ trước, ta còn lại một $(n-1)$-dạng đóng trên phần bù của $K$, và dạng này không phụ thuộc vào $L$. Vậy $\operatorname{lk}(K, L)$ là tích phân của dạng này trên $L$.

*Chỉ cần thử trên các mặt cầu nhỏ.* Nhóm $H_{n-1}(E)$ được sinh bởi các biên $\partial D_j$ của các đĩa pháp, mỗi thành phần liên thông của $K$ có một đĩa. Để thấy điều đó, hãy xét dãy khớp của $(S^{2n-1}, E)$. Vì $H_{n-1}(S^{2n-1}) = 0$, ánh xạ $H_n(S^{2n-1}, E) \to H_{n-1}(E)$ là toàn ánh. Theo định lý cắt bỏ (@thm:exc-excision), nhóm thứ nhất là $H_n(K \times (D^n, S^{n-1})) \cong H_0(K)$, với một cơ sở gồm các lớp của các đĩa pháp.

*Phép thử.* Cho $D_j$ là một đĩa pháp của $K$, với định hướng mà theo đó $f \colon D_j \to B$ bảo toàn định hướng. Khi đó $\int_{\partial D_j} \alpha = \int_{D_j} f^*\omega = 1$. Đĩa $D_j$ gặp $K$ tại một điểm $x$, và theo quy tắc nghịch ảnh, $T_xD_j$ trước rồi đến $T_xK$ là định hướng của mặt cầu. Vậy @prop:oint-linking-bound cho $\operatorname{lk}(\partial D_j, K) = (-1)^n$. Theo @eq:oint-linking-swap, $\operatorname{lk}(K, \partial D_j) = (-1)^{n \cdot n} (-1)^n = 1$. Hai đồng cấu trùng nhau trên các phần tử sinh, nên chúng bằng nhau. Với $K'$, điều này nói rằng $\int_{K'} \alpha = \operatorname{lk}(K, K')$.
:::

Khi $n$ lẻ, cả hai vế bằng $0$. Bình phương của $a$ bằng số đối của chính nó, và $\operatorname{lk}(K', K) = -\operatorname{lk}(K, K')$, trong khi một phép quay của $S^n$ đổi chỗ $y$ và $y'$.

::: example ex:cobd-hopf (Ánh xạ Hopf)
Cho $h \colon S^3 \to S^2 = \mathbb{C}P^1$, $h(z_1, z_2) = [z_1 : z_2]$, là ánh xạ trong @eq:cup-hopf-map. Các thớ là các đường tròn $\{ e^{i\theta} (z_1, z_2) \}$. Gọi $\nu$ là vectơ hướng ra ngoài tại một điểm $x \in S^3$. Đường thẳng phức của $x$ có cơ sở dương $(\nu, i\nu)$. Đạo hàm $dh$ biến phần bù vuông góc của đường thẳng này trong $\mathbb{C}^2$ thành $T\mathbb{C}P^1$, và đạo hàm này bảo toàn định hướng phức. Vậy thứ tự không gian pháp trước, rồi đến thớ, cho hướng $i\nu$ trên thớ: thớ chạy theo chiều $\theta$ tăng.

Lấy $K = \{ z_2 = 0 \}$ và $K' = \{ z_1 = 0 \}$. Đặt $z_1 = x_1 + ix_2$ và $z_2 = x_3 + ix_4$. Phép chiếu $(x_1, x_2, x_3)/(1 - x_4)$ từ điểm $\mathbf{e}_4$ bảo toàn định hướng. Nó biến $K$ thành đường tròn đơn vị của mặt phẳng, đi ngược chiều kim đồng hồ. Thớ $K'$ trở thành trục thứ ba, hướng lên trên, và điểm $\mathbf{e}_4$ nằm trên $K'$. Hãy di chuyển $K'$ đến một thớ gần nó. Ảnh là một đường tròn lớn đi lên qua đĩa đơn vị một lần. Vậy $\operatorname{lk}(K, K') = 1$. Đây là vòng móc của @ex:oint-hopf-link với một đường tròn mang chiều ngược lại, và @fig:cobd-hopf cho thấy vòng móc này. Do đó $H(h) = 1$, phù hợp với @thm:cup-hopf-map: ô này là một phần của $\mathbb{C}P^2$ với định hướng phức, và ở đó $a \smile a$ là phần tử sinh dương.
:::

::: figure fig:cobd-hopf {fig=g9-cobd-hopf width=0.8}
Hai thớ của ánh xạ Hopf sau một phép chiếu nổi. Thớ $K$ là đường tròn đơn vị và là biên của đĩa phẳng $D$. Thớ $K'$ đi qua $D$ một lần, theo chiều đi lên. Vậy số móc nối bằng $1$.
:::

## Ánh xạ từ một mặt cầu vào mặt cầu thấp hơn một chiều

Bây giờ ta tìm tất cả các lớp đồng luân của các ánh xạ $S^{n+1} \to S^n$ với $n \geq 2$. Theo @thm:cobd-pontryagin, chúng là các lớp của các vòng móc có khung pháp: các hợp rời của các đường tròn trong $S^{n+1}$ với một khung pháp gồm $n$ vectơ. G10 định nghĩa nhóm $\pi_m(S^k)$ và chứng tỏ rằng với $k \geq 2$, các phần tử của nhóm này là các lớp đồng luân của các ánh xạ $S^m \to S^k$. Tổng của hai vòng móc có khung pháp trong nhóm này là hợp của chúng, sau khi ta đã chuyển chúng vào hai quả cầu rời nhau. Ta dùng ký hiệu $\pi_{n+1}(S^n)$ cho tập các lớp với phép cộng này.

*Các vòng quay của một khung pháp.* Cho $K$ là một đường tròn với một khung pháp dương $v$, tức là $(v, \text{vectơ tiếp xúc})$ dương. Một vòng $g \colon K \to SO(n)$ cho một khung pháp mới $v \cdot g$. Lớp của $v \cdot g$, sai khác một đồng luân, phụ thuộc vào lớp của $g$ trong $\pi_1(SO(n))$. Ta cần nhóm này.

::: lemma lem:cobd-rotations (Các vòng gồm các phép quay) {lean="none: Mathlib không có nhóm cơ bản của các nhóm quay"}
Ta có $\pi_1(SO(2)) = \mathbb{Z}$, và $\pi_1(SO(n)) = \mathbb{Z}/2$ với $n \geq 3$. Trên $\pi_1$, phép bao hàm $SO(n) \to SO(n+1)$ là toàn ánh với $n \geq 2$ và là đẳng cấu với $n \geq 3$. Vậy một vòng quay trọn vẹn trong một mặt phẳng sinh ra mỗi nhóm này.
:::

::: proof
Nhóm $SO(2)$ là một đường tròn. Theo @prop:covr-so3, $\pi_1(SO(3)) = \mathbb{Z}/2$, và lớp không tầm thường là một vòng quay trọn vẹn quanh một trục. Do đó $\pi_1(SO(2)) \to \pi_1(SO(3))$ là toàn ánh.

Giả sử $n \geq 3$, và cho $q \colon SO(n+1) \to S^n$ biến $A$ thành $A\mathbf{e}_{n+1}$. Đây là một phép ngập, và $q^{-1}(\mathbf{e}_{n+1}) = SO(n)$. Trên $S^n \setminus \{-\mathbf{e}_{n+1}\}$ có một lát cắt trơn $\sigma$: lấy $\sigma(y)$ là phép quay trong mặt phẳng của $\mathbf{e}_{n+1}$ và $y$ biến $\mathbf{e}_{n+1}$ thành $y$, và $\sigma(\mathbf{e}_{n+1}) = I$. Vậy $(y, B) \mapsto \sigma(y)B$ là một vi phôi từ $(S^n \setminus \{-\mathbf{e}_{n+1}\}) \times SO(n)$ lên $SO(n+1) \setminus Z$ với $Z = q^{-1}(-\mathbf{e}_{n+1})$. Nhân tử thứ nhất co rút được, nên $SO(n) \to SO(n+1) \setminus Z$ là một đẳng cấu trên $\pi_1$. Đối chiều của $Z$ là $n \geq 3$. Theo @prop:trnv-complement, $SO(n+1) \setminus Z \to SO(n+1)$ cũng là một đẳng cấu trên $\pi_1$.
:::

*Khung pháp mở rộng được từ mọi đường tròn trừ một.* Cho $P \subset [0, 1] \times S^{n+1}$ là một mặt compact có định hướng từ vòng móc $K$ đến vòng móc $K'$, là một tích ở gần hai đầu. Giả sử mỗi thành phần liên thông của $P$ đều gặp $K'$. Khi đó *mỗi khung pháp dương của $K$ mở rộng được thành một khung pháp của $P$*. Vì $P$ có định hướng, ta nói được về các khung dương của phân thớ pháp của $P$. Nếu một thành phần của $P$ không gặp $K$, hãy bỏ khỏi nó một đĩa nhỏ, với một khung pháp bất kỳ trên đĩa đó. Theo @prop:hndl-one-zero-handle, phần còn lại nhận được từ một vành cổ của $K$ và của các đường tròn của các đĩa nhỏ này bằng cách gắn các quai chỉ số $1$. Một đĩa có một khung pháp. Trên một quai $D^1 \times D^1$, khung pháp được cho trước ở hai đầu, và nó mở rộng được vì $SO(n)$ liên thông. Vậy dễ dựng các cobordism có khung pháp. Ta dùng *đường tròn tầm thường* $U$, tức là một đường tròn theo nghĩa hình học trong $S^{n+1}$.

::: lemma lem:cobd-one-circle (Một đường tròn là đủ) {lean="none: Mathlib không có đa tạp con có khung pháp"}
Giả sử $n \geq 2$. Mỗi vòng móc có khung pháp trong $S^{n+1}$ có một cobordism có khung pháp đến đường tròn tầm thường $U$ với một khung pháp dương nào đó.
:::

::: proof
Từ vòng móc rỗng đến $U$ có một cobordism là một đĩa trong $[0, 1] \times S^{n+1}$. Vậy giả sử $K \neq \emptyset$. Theo nhận xét về các khung pháp, ta cần một mặt có định hướng $P$ từ $K$ đến $U$ sao cho mỗi thành phần liên thông của nó gặp $U$.

Giả sử $n \geq 3$. Cho $P$ là một mặt cầu bỏ đi các đĩa mở, với một đường tròn biên cho mỗi thành phần liên thông của $K$ và một đường tròn biên cho $U$. Vì $S^{n+1}$ đơn liên, các phép bao hàm của các đường tròn mở rộng được thành một ánh xạ $P \to S^{n+1}$. Cùng với một hàm vào $[0, 1]$, nhận giá trị trong $(0, 1)$ ở ngoài $\partial P$, ta được một ánh xạ vào $[0, 1] \times S^{n+1}$. Ta làm cho nó trở thành một tích được nhúng ở gần hai đầu. Gọi $P_0$ là $P$ bỏ đi hai vành cổ mỏng. Ánh xạ này biến $P_0$ vào $(0, 1) \times S^{n+1}$, một đa tạp không có biên có số chiều $n + 2 \geq 5$. Theo @prop:trnv-discs, với phần thứ hai của nó dùng cho hai vành cổ, một thay đổi nhỏ của ánh xạ trên $P_0$, ở xa $\partial P_0$, làm cho nó trở thành một phép nhúng không gặp các vành cổ.

Giả sử $n = 2$. Trước hết ta nối hai thành phần $K_1$ và $K_2$ bằng một dải. Lấy một cung được nhúng trong $S^3$ từ $K_1$ đến $K_2$ và không gặp lại $K$, và lấy một dải hẹp dọc theo cung đó. Ở hai đầu, dải nằm dọc theo $K_1$ và $K_2$, ngược chiều với $K_1$ và ngược chiều với $K_2$. Ta có thể xoay dải quanh cung để điều này đúng ở cả hai đầu. Hãy thêm dải này vào $[0, \tfrac12] \times K$ ở mức $\tfrac12$. Biên trên mới là một vòng móc bớt đi một thành phần. Sau khi thêm hữu hạn dải, $K$ là một nút. Theo @lem:hndl-seifert, nút này là biên của một mặt compact có định hướng trong $S^3$. Gọi $F$ là thành phần liên thông của mặt đó có biên này, và bỏ khỏi $F$ một đĩa nhỏ. Biên của đĩa là một đường tròn nhỏ, và ta có thể di chuyển nó đến $U$. Cho $t$ là một hàm trên phần còn lại của $F$ tăng từ $0$ trên $K$ đến $1$ trên đường tròn nhỏ, không có điểm tới hạn ở gần hai đường này. Các điểm $(t(x), x)$ tạo thành mặt $P$, sau một thay đổi ở gần hai đầu để nó là một tích ở đó.
:::

Cố định một khung pháp dương $u_0$ của $U$ mở rộng được lên một đĩa trong $[0, 1] \times S^{n+1}$ có biên $\{0\} \times U$. Vậy $(U, u_0)$ ứng với ánh xạ hằng. Theo bổ đề, mỗi vòng móc có khung pháp có một cobordism có khung pháp đến $(U, u_0 \cdot g)$ với một vòng $g$, và lớp của nó chỉ phụ thuộc vào $[g] \in \pi_1(SO(n))$. @fig:cobd-twist cho thấy hai khung pháp đầu tiên.

::: figure fig:cobd-twist {fig=g9-cobd-twist width=0.95}
Hai khung pháp của một đường tròn tầm thường trong không gian. Ta chỉ vẽ vectơ thứ nhất $v_1$ và đường cong song song $U^+$ gồm các đầu mút của nó. (a) Đường cong $U^+$ không móc vào $U$, và đường tròn này ứng với ánh xạ hằng. (b) Khung pháp quay một vòng, $\operatorname{lk}(U, U^+) = 1$, và đường tròn này ứng với ánh xạ Hopf.
:::

::: theorem thm:cobd-hopf-classes (Ánh xạ từ mặt cầu cao hơn một chiều) {lean="none: Mathlib không có các nhóm đồng luân bậc cao của các mặt cầu"}
1. $\pi_3(S^2) \cong \mathbb{Z}$ theo bất biến Hopf. Lớp của một vòng móc có khung pháp $K$ là số móc nối $\operatorname{lk}(K, K^+)$, trong đó $K^+$ là $K$ được đẩy đi một ít dọc theo $v_1$. Ánh xạ Hopf là một phần tử sinh.
2. $\pi_{n+1}(S^n) \cong \mathbb{Z}/2$ với $n \geq 3$. Lớp khác không là đường tròn $U$ có khung pháp quay một vòng.
:::

::: proof (Phần 1)
Cho $f \colon S^3 \to S^2$ là một ánh xạ trơn, và $K = f^{-1}(y)$ với khung pháp $v$ của nó. Với $y'$ ở gần $y$ theo hướng $b_1'$, thớ $f^{-1}(y')$ là $K^+$, sai khác một chuyển động nhỏ trong phần bù của $K$, vì ở gần $K$, ánh xạ $f$ là phép chiếu của một ống $K \times D^2$. Vậy $H(f) = \operatorname{lk}(K, K^+)$ theo @prop:cobd-hopf-linking. Số này chỉ phụ thuộc vào lớp đồng luân của $f$, tức là chỉ phụ thuộc vào lớp cobordism có khung pháp của $K$.

Theo @lem:cobd-one-circle, chỉ cần tìm số này cho $(U, u_0 \cdot g_d)$, trong đó $g_d$ quay $d$ vòng. Với $d = 0$, số này bằng $0$, vì ánh xạ hằng có $H = 0$. Nếu $v_1$ quay thêm $d$ vòng thì đường cong song song $U^+$ đi thêm $d$ lần quanh $U$ trong mặt xuyến nhỏ quanh $U$. Lớp của $U^+$ trong $H_1(S^3 \setminus U)$ thay đổi một lượng bằng $d$ lần lớp của đường tròn nhỏ quanh $U$. Trong chứng minh của @prop:cobd-hopf-linking, ta đã thấy rằng $\operatorname{lk}(U, \cdot)$ là một đồng cấu nhận giá trị $\pm 1$ trên đường tròn này. Vậy số cần tìm là $\pm d$, và với cách đếm vòng quay thích hợp, số đó là $d$. Do đó $H$ là đơn ánh, và nó nhận mọi giá trị nguyên. Với hai vòng móc trong các quả cầu rời nhau, các số cộng lại với nhau, vì các đường cong trong các quả cầu rời nhau có số móc nối bằng $0$. Ánh xạ Hopf có $H = 1$.
:::

Với $n \geq 3$, bổ đề chỉ để lại nhiều nhất hai lớp. Để thấy hai lớp này khác nhau, ta cần một bất biến. Cho $K$ là một vòng móc có khung pháp trong $S^{n+1}$. Lấy một điểm $\infty$ của mặt cầu không nằm trên $K$, và xem $K$ như một tập con của $\mathbb{R}^{n+1} = S^{n+1} \setminus \{\infty\}$. Tại mỗi điểm của một thành phần $K_j$, khung pháp $v$ và vectơ tiếp xúc cùng nhau là một cơ sở dương của $\mathbb{R}^{n+1}$. Bằng phương pháp Gram-Schmidt, cơ sở này trở thành một ma trận trong $SO(n+1)$. Gọi $\delta_j \in \pi_1(SO(n+1)) = \mathbb{Z}/2$ là lớp của vòng này, và đặt
$$ \delta(K, v) = \sum_j (\delta_j + 1) \in \mathbb{Z}/2 . $$ {#eq:cobd-delta}
Phần bù của $K$ liên thông theo @prop:trnv-complement, nên việc chọn điểm $\infty$ không có vai trò gì. Tại sao có số $1$ cho mỗi đường tròn? Vectơ tiếp xúc của một đường tròn trong một mặt phẳng tự nó quay một vòng, và vòng quay này không liên quan gì đến khung pháp.

::: proof (Phần 2)
*Số $\delta$ là một bất biến.* Cho $(P, w)$ là một cobordism có khung pháp từ $(K, v)$ đến $(K', v')$. Số chiều của $P$ là $2 < n + 1$, nên theo @cor:msrd-dense, áp dụng cho phần trong của $P$ và cho $\partial P$, có một điểm của $S^{n+1}$ không nằm trong ảnh của $P$. Ta lấy điểm này làm điểm $\infty$. Vậy $P \subset [0, 1] \times \mathbb{R}^{n+1}$. Các thành phần đóng của $P$ không có vai trò gì. Hãy định hướng phần còn lại theo khung pháp. Gọi $r$ là số đường tròn biên. Mặt $P$ với biên khác rỗng có một cơ sở dương $(a_1, a_2)$ của $TP$, tức là một khung của phân thớ tiếp xúc: nó là một đĩa có gắn các 1-quai, và $SO(2)$ liên thông. Cơ sở $(w, a_1, a_2)$ cho một ánh xạ $P \to SO(n+2)$. Trên biên có định hướng $\partial P$, tổng các lớp của các vòng của ánh xạ này bằng $0$. Thật vậy, $\pi_1(SO(n+2))$ giao hoán, nên nó là $H_1(SO(n+2))$, và $[\partial P]$ bằng $0$ trong $H_1(P)$.

Trên một đường tròn biên, hãy so sánh $(a_1, a_2)$ với $(o, \tau)$, tức là vectơ hướng ra ngoài và vectơ tiếp xúc. Gọi $\rho_j$ là số vòng quay của $(o, \tau)$ so với $(a_1, a_2)$. Cơ sở $(w, o, \tau)$ khác $(w, a_1, a_2)$ bởi $\rho_j$ vòng quay trong một mặt phẳng. Ở hai đầu, $o = \pm \partial_t$ là hằng. Vậy vòng của $(w, o, \tau)$ trong $SO(n+2)$ là ảnh của vòng của $(v, \tau)$ trong $SO(n+1)$, sai khác một phép đổi cơ sở hằng. Theo @lem:cobd-rotations, vòng này có lớp $\delta_j$, và chiều của $\tau$ không có vai trò gì trong $\mathbb{Z}/2$. Do đó $\sum_j \delta_j = \sum_j \rho_j$ modulo $2$.

*Các vòng quay.* Hãy dán một đĩa vào mỗi đường tròn biên của $P$. Ta được một mặt đóng có định hướng $\hat P$. Trường $o$ trên $\partial P$ mở rộng được thành một trường trên $\hat P$ với các không điểm cô lập: vào mỗi đĩa bằng trường $-\mathbf{x}$, và vào $P$ nhờ $(a_1, a_2)$ và @thm:trnv-extension. Trong mỗi đĩa, chỉ số bằng $1$. Trong $P$, theo @thm:oint-boundary, tổng các chỉ số là bậc của $o$ trên $\partial P$, viết trong cơ sở $(a_1, a_2)$. Bậc này là $\sum_j \rho_j$. Theo @thm:oint-poincare-hopf, $r + \sum_j \rho_j = \chi(\hat P)$, và số này chẵn với một mặt đóng có định hướng. Vậy $\sum_j (\delta_j + 1) = 0$. Các đường tròn của $K$ và $K'$ cùng nhau cho $\delta(K, v) + \delta(K', v') = 0$ trong $\mathbb{Z}/2$.

*Hai lớp.* Ánh xạ hằng có $\delta = 0$, nên $\delta(U, u_0) = 0$. Nếu khung pháp quay thêm một vòng thì $\delta_j$ thay đổi bởi phần tử sinh, theo @lem:cobd-rotations. Vậy $\delta(U, u_0 \cdot g_1) = 1$. Với các vòng móc trong các quả cầu rời nhau, $\delta$ có tính cộng.
:::

::: example ex:cobd-two-turns (Có thể gỡ hai vòng quay)
Trong $S^4$, lấy đường tròn $U$ với một khung pháp gồm ba vectơ quay hai vòng. Theo định lý, nó là biên: có một mặt có khung pháp trong $[0, 1] \times S^4$ có biên là đường tròn này. Trong $S^3$, điều này sai, vì ở đó số vòng quay là $\operatorname{lk}(U, U^+) = 2$. Vectơ pháp thứ ba cho đủ chỗ để gỡ hai vòng quay. Dự án của chương này kiểm tra điều đó bằng một chiếc thắt lưng.
:::

Nhóm tiếp theo khó hơn. Một ánh xạ $S^{n+2} \to S^n$ là một mặt có khung pháp, và với $n \geq 4$, @exr:cobd-arf tìm ra bất biến quyết định mặt này có phải là biên hay không.

::: check chk:cobd-framed
1. Đa tạp con có khung pháp nào của $S^3$ với đối chiều $2$ ứng với ánh xạ hằng? Hãy nêu một đa tạp con rỗng và một đa tạp con khác rỗng.
2. Ánh xạ $f \colon S^3 \to S^2$ có một thớ gồm hai thành phần $K_1$, $K_2$ với $\operatorname{lk}(K_1, K_2) = 1$. Khung pháp cho $\operatorname{lk}(K_i, K_i^+) = -1$ với cả hai thành phần. Ánh xạ $f$ có đồng luân với một ánh xạ hằng không?
3. Một đường tròn theo nghĩa hình học trong mặt phẳng $\mathbb{R}^2 \subset \mathbb{R}^4$ có khung pháp $(\mathbf{x}, \mathbf{e}_3, \mathbf{e}_4)$. Hãy tìm $\delta_1$ và $\delta$ của nó. Đĩa nào giải thích số thứ hai?
:::
