---
title: "Tập Cantor ánh xạ lên mọi compactum"
source: content/G27-dimension-and-continua/01-peano-curves/03-pean-alexandroff-hausdorff.md
source_hash: "f2211784"
translator: agent
reviewed_by: ""
---

Đường cong Hilbert ánh xạ $I$ lên $I^2$. Một ánh xạ đơn giản hơn làm cùng việc đó từ tập Cantor $C$, và nó không cần cẩn thận ở các chỗ nối, vì $C$ có nhiều khe hở. Mục này chỉ ra rằng $C$ ánh xạ lên mọi compactum khác rỗng. Sau đó Mục 1.5 lấp các khe hở của $C$ bằng các đường đi và nhận được các ánh xạ từ $I$.

## Ánh xạ nhị phân

Theo @prop:cpt-cantor-digits, mỗi $x \in C$ có đúng một khai triển $x = \sum_{k \ge 1} a_k 3^{-k}$ với mọi $a_k \in \{0, 2\}$. Ta gọi các $a_k$ là các chữ số của $x$. Hai điểm $x \ne y$ của $C$ có một vị trí $k$ đầu tiên mà tại đó các chữ số của chúng khác nhau. Chúng trùng nhau ở các vị trí trước $k$, nên chúng nằm trong cùng một đoạn $I_u$ của $C_{k-1}$, có độ dài $3^{1-k}$. Chúng nằm trong hai đoạn khác nhau $I_{u0}$ và $I_{u2}$ của $C_k$, và hai đoạn này cách nhau $3^{-k}$. Vậy

$$ 3^{-k} \le \lvert x - y \rvert \le 3^{1-k} \qquad \text{khi chữ số khác nhau đầu tiên ở vị trí } k . $$ {#eq:pean-cantor-distance}

::: definition def:pean-binary-map (Ánh xạ nhị phân) {lean="none: Mathlib has the map on binary sequences as Real.fromBinary; the tie waits for Math3/G27/Ch01Peano.lean"}
Ánh xạ nhị phân $c \colon C \to I$ là
$$ c \Big( \sum_{k \ge 1} a_k 3^{-k} \Big) = \sum_{k \ge 1} \frac{a_k}{2} \, 2^{-k} . $$
Nó thay mỗi chữ số $2$ bằng $1$ và đọc kết quả trong cơ số $2$.
:::

Ánh xạ $c$ là toàn ánh, vì mọi $t \in I$ có một khai triển nhị phân. Nó liên tục: nếu $\lvert x - y \rvert < 3^{-n}$, thì theo @eq:pean-cantor-distance, $n$ chữ số đầu của $x$ và $y$ trùng nhau, nên $\lvert c(x) - c(y) \rvert \le \sum_{k > n} 2^{-k} = 2^{-n}$. Nó không phải là đơn ánh: $c(\tfrac13) = c(0.0222\dots) = 0.0111\dots = \tfrac12$ và $c(\tfrac23) = c(0.2) = 0.1 = \tfrac12$, trong các cơ số $3$ và $2$. Tổng quát, $c$ nhận cùng một giá trị tại hai đầu của mỗi khe hở của $C$. @fig:pean-cantor-map minh họa điều này.

::: figure fig:pean-cantor-map {fig=g27-pean-cantor-map width=0.9}
Ánh xạ nhị phân $c$ trên ba mức đầu tiên. Mỗi đoạn của $C_3$ ở trên được ánh xạ lên đoạn nhị phân có độ dài $\tfrac18$ ở dưới mang cùng một từ, trong đó chữ số $2$ trở thành $1$. Hai đầu của mỗi khe hở của $C$ đi tới cùng một điểm.
:::

Với hai tọa độ, ta tách các chữ số theo các vị trí lẻ và các vị trí chẵn:

$$ \lambda(x) = \Big( \sum_{k \ge 1} \frac{a_{2k-1}}{2} 2^{-k}, \ \sum_{k \ge 1} \frac{a_{2k}}{2} 2^{-k} \Big) . $$ {#eq:pean-lebesgue-map}

Mỗi tọa độ liên tục theo cùng ước lượng đó, và $\lambda$ ánh xạ $C$ lên $I^2$, vì ta có thể chọn tự do các chữ số lẻ và các chữ số chẵn. Đây là ánh xạ mà từ đó Lebesgue dựng đường cong của ông vào năm 1904 [@lebesgue1904, pp. 44-45]. Mục 1.5 hoàn thiện nó. Một cách tách các chữ số thành vô hạn dãy con ánh xạ $C$ lên $Q$ theo cùng cách đó.

## Các co rút của tập Cantor

Trên $C$, ta dùng một mêtric thứ hai. Với $x \ne y$ trong $C$, đặt $\rho(x, y) = 2^{-k}$, với $k$ là vị trí đầu tiên mà tại đó các chữ số khác nhau, và đặt $\rho(x, x) = 0$. Nếu $x$ và $y$ trùng nhau ở $k - 1$ vị trí đầu, và $y$ và $z$ cũng vậy, thì $x$ và $z$ cũng vậy. Vậy

$$ \rho(x, z) \le \max \{ \rho(x, y), \rho(y, z) \} . $$ {#eq:pean-ultrametric}

Do đó $\rho$ là một mêtric. Theo @eq:pean-cantor-distance, $\lvert x - y \rvert < 3^{-n}$ kéo theo $\rho(x, y) < 2^{-n}$, và $\rho(x, y) < 2^{-n}$ kéo theo $\lvert x - y \rvert \le 3^{-n}$. Vậy hai mêtric cho cùng một tôpô. Từ @eq:pean-ultrametric, ta cũng có: nếu $\rho(x, y) < \rho(y, z)$, thì $\rho(x, z) = \rho(y, z)$. Thật vậy, $\rho(x, z) \le \rho(y, z)$, và $\rho(y, z) \le \max \{ \rho(y, x), \rho(x, z) \}$ buộc $\rho(y, z) \le \rho(x, z)$.

::: lemma lem:pean-cantor-retract (Các tập đóng của tập Cantor là các co rút) {lean="none: Mathlib has it for the space of binary sequences as exists_retractionCantorSet; the tie waits for Math3/G27/Ch01Peano.lean"}
Cho $F$ là một tập con đóng khác rỗng của $C$. Có một ánh xạ $r \colon C \to F$ sao cho $r(y) = y$ với mọi $y \in F$.
:::

::: proof
Với $x \in C$, đặt $\delta(x) = \inf \{ \rho(x, y) : y \in F \}$. Cận dưới đúng này đạt được. Nếu nó bằng $0$, thì $x$ là giới hạn của các điểm của $F$, nên $x \in F$, và $\rho(x, x) = 0$. Nếu nó dương, thì mọi giá trị $\rho(x, y)$ với $y \in F$ nằm trong tập hữu hạn các lũy thừa $2^{-k}$ không nhỏ hơn $\delta(x)$, nên giá trị nhỏ nhất trong số đó đạt được. Đặt $N(x) = \{ y \in F : \rho(x, y) = \delta(x) \}$. Đây là giao của $F$ với quả cầu đóng $\{ y : \rho(x, y) \le \delta(x) \}$, nên nó là một tập con đóng khác rỗng của $C \subseteq \mathbb{R}$. Cho $r(x)$ là số thực nhỏ nhất trong $N(x)$. Nếu $x \in F$ thì $\delta(x) = 0$, $N(x) = \{ x \}$ và $r(x) = x$.

Cho $x \notin F$, và cho $\rho(x, x') < \delta(x)$. Với mỗi $y \in F$, ta có $\rho(x, x') < \delta(x) \le \rho(x, y)$, nên $\rho(x', y) = \rho(x, y)$ theo quy tắc sau @eq:pean-ultrametric. Vậy $\delta(x') = \delta(x)$, $N(x') = N(x)$ và $r(x') = r(x)$. Ánh xạ $r$ là hằng ở gần $x$, nên nó liên tục tại $x$.

Cho $x \in F$, và cho $\rho(x, x') < 2^{-n}$. Khi đó $\delta(x') \le \rho(x', x) < 2^{-n}$, và $\rho(x', r(x')) = \delta(x') < 2^{-n}$. Theo @eq:pean-ultrametric, $\rho(x, r(x')) < 2^{-n}$. Vậy $r$ liên tục tại $x$.
:::

Với $F = \{ 0 \} \cup ([\tfrac23, 1] \cap C)$, ánh xạ $r$ gửi $[0, \tfrac13] \cap C$ tới $0$, vì một điểm ở đó gần $0$ hơn các điểm có chữ số đầu là $2$. Bổ đề sai khi thay $C$ bằng $I$: một phép co rút từ $I$ lên $\{ 0, 1 \}$ sẽ ánh xạ không gian liên thông $I$ lên một không gian có hai thành phần.

## Định lý của Alexandroff và Hausdorff

::: theorem thm:pean-alexandroff-hausdorff (Alexandroff và Hausdorff) {lean="none: Mathlib has it as exists_nat_bool_continuous_surjective_of_compact; the tie waits for Math3/G27/Ch01Peano.lean"}
Mọi không gian mêtric compact khác rỗng $X$ là một ảnh liên tục của tập Cantor.
:::

::: proof
*Một cây các tập đóng.* Ta gắn một tập đóng khác rỗng $A_v \subseteq X$ với mỗi nút $v$ của một cây, với gốc ở mức $0$ và $A_{\text{gốc}} = X$. Cho $v$ là một nút ở mức $k$. Các quả cầu mở bán kính $2^{-k-2}$ phủ không gian compact $X$, nên có hữu hạn quả cầu trong số đó phủ $X$. Bao đóng của các quả cầu này có đường kính không quá $2^{-k-1}$. Các tập khác rỗng trong số giao của các bao đóng đó với $A_v$ là các tập của các con $v_0, \dots, v_{m-1}$ của $v$, với $m \ge 1$. Chúng đóng, nằm trong $A_v$, phủ $A_v$, và có đường kính không quá $2^{-k-1}$. Mỗi mức có hữu hạn nút.

*Các mã.* Ta mã hóa con $v_j$ bằng khối chữ số $2 2 \dots 2 0$ với $j$ chữ số hai. Một đường đi từ gốc xuống cây, qua các nút $v^1, v^2, \dots$ với $v^k$ ở mức $k$, cho dãy chữ số trong đó các khối của $v^1, v^2, \dots$ nối tiếp nhau. Dãy này là dãy chữ số của một điểm của $C$, và từ dãy này ta đọc lại được đường đi, vì mỗi khối kết thúc tại chữ số $0$ đầu tiên của nó. Cho $K \subseteq C$ là tập các điểm được mã hóa bởi các đường đi. Tập này khác rỗng, vì mỗi nút có một con.

*$K$ đóng.* Cho $L_k$ là tổng, trên các mức $1, \dots, k$, của độ dài khối dài nhất ở mức đó. Tổng này hữu hạn. Cho $x_n \in K$ hội tụ tới $x \in C$. Với $n$ lớn, $L_k$ chữ số đầu của $x_n$ và của $x$ trùng nhau. Các khối thứ nhất đến thứ $k$ của $x_n$ nằm trong các vị trí này, nên $x$ bắt đầu bằng cùng $k$ khối đó, dọc theo một đường đi của cây. Vì $k$ tùy ý, $x \in K$.

*Ánh xạ.* Với $x \in K$ có đường đi $v^1, v^2, \dots$, các tập $A_{v^k}$ khác rỗng, đóng, lồng nhau, và có đường kính không quá $2^{-k}$. Trong không gian compact $X$, chúng giao nhau tại đúng một điểm, và ta gọi điểm đó là $\varphi(x)$. Nếu $x, x' \in K$ trùng nhau ở $L_k$ chữ số đầu, thì chúng có cùng $k$ khối đầu, và $\varphi(x), \varphi(x') \in A_{v^k}$ cách nhau không quá $2^{-k}$. Vậy $\varphi$ liên tục. Với $p \in X$, ở mỗi mức hãy chọn một con có tập chứa $p$. Mã $x$ của đường đi này có $\varphi(x) = p$. Vậy $\varphi$ ánh xạ $K$ lên $X$.

Cho $r \colon C \to K$ là phép co rút của @lem:pean-cantor-retract. Khi đó $\varphi \circ r$ ánh xạ liên tục $C$ lên $X$.
:::

::: remark rem:pean-cantor-route (Một chứng minh thứ hai)
Theo @thm:metz-urysohn, $X$ nhúng được vào $I^{\mathbb{N}}$, và tôpô tích của $I^{\mathbb{N}}$ là tôpô của mêtric của $Q$. Cho $e \colon X \to Q$ là phép nhúng và $s \colon C \to Q$ là ánh xạ có được từ cách tách các chữ số. Với một phép co rút $r$ từ $C$ lên tập đóng $s^{-1}(e(X))$, ánh xạ $e^{-1} \circ s \circ r$ ánh xạ $C$ lên $X$. Mathlib đi theo con đường này, với các dãy nhị phân thay cho $C$ và `cantorToHilbert` thay cho $s$.
:::

Vậy mọi compactum khác rỗng là một thương của $C$, và các ánh xạ liên tục lên một không gian không nói gì về chiều của nó.

::: check chk:pean-alexandroff-hausdorff
1. Tìm $\lambda(\tfrac14)$, với $\tfrac14 = 0.0202\dots$ trong cơ số $3$.
2. Trong chứng minh của @thm:pean-alexandroff-hausdorff, vì sao các chữ số của một mã chỉ cắt được thành các khối theo một cách duy nhất?
3. Cho $F = \{ 0, 1 \} \subseteq C$. Mô tả phép co rút $r$ của @lem:pean-cantor-retract.
:::
