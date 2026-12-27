---
title: Tính chất mở rộng đồng luân
source: content/G5-algebraic-topology/01-homotopy/06-htpy-extension.md
source_hash: "378bd2a6"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng phép co một cạnh của một đồ thị là một tương đương đồng luân, nhờ một tính chất của cặp (đồ thị, cạnh), rồi co cả các cây cùng một lúc.

## Tính chất

::: definition def:htpy-hep (Tính chất mở rộng đồng luân)
Cho $A \subseteq X$. Cặp $(X, A)$ có **tính chất mở rộng đồng luân** khi với mỗi ánh xạ $f \colon X \to Y$ và mỗi đồng luân $H \colon A \times I \to Y$ với $H_0 = f$ trên $A$, có một đồng luân $F \colon X \times I \to Y$ với $F_0 = f$ và $F = H$ trên $A \times I$.
:::

::: lean def:htpy-hep
:::

Vậy một đồng luân của phần $A$ mở rộng được thành một đồng luân của toàn bộ, nếu điểm xuất phát của nó đã mở rộng được. Khi $A$ đóng, các tập $X \times \{ 0 \}$ và $A \times I$ đóng trong $X \times I$, và $f$ cùng $H$ tạo thành một ánh xạ $h$ trên hợp của chúng, theo bổ đề dán. Khi đó tính chất đòi hỏi một mở rộng của $h$ lên $X \times I$.

::: lemma lem:htpy-hep-retraction (Tính chất qua một phép co rút) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $A$ đóng trong $X$. Khi đó $(X, A)$ có tính chất mở rộng đồng luân khi và chỉ khi $X \times \{ 0 \} \cup A \times I$ là một co rút của $X \times I$.
:::

::: proof
Viết $R = X \times \{ 0 \} \cup A \times I$. Nếu $\rho \colon X \times I \to R$ là một phép co rút, thì $F = h \rho$ mở rộng mỗi ánh xạ $h \colon R \to Y$. Ngược lại, áp dụng tính chất với $Y = R$, cho $f(x) = (x, 0)$ và cho $H(a, t) = (a, t)$. Mở rộng $F \colon X \times I \to R$ giữ cố định mỗi điểm của $R$, nên nó là một phép co rút.
:::

::: theorem thm:htpy-disc-hep (Đĩa và biên của nó) {lean="none: chứng minh cần một phép co rút tường minh của hình trụ trên đĩa lên đáy và mặt bên của nó, và chứng minh này dài"}
Với $n \ge 1$, cặp $(D^n, S^{n-1})$ có tính chất mở rộng đồng luân. Một phép co rút $r$ của $D^n \times I$ lên $D^n \times \{ 0 \} \cup S^{n-1} \times I$ là phép chiếu từ điểm $(0, 2)$ của $\mathbb{R}^n \times \mathbb{R}$:
$$ r(x, t) = \begin{cases} \Bigl( \dfrac{2x}{2 - t}, 0 \Bigr) & |x| \le 1 - t/2 , \\[2ex] \Bigl( \dfrac{x}{|x|}, 2 - \dfrac{2 - t}{|x|} \Bigr) & |x| \ge 1 - t/2 . \end{cases} $$
:::

::: proof
Điểm $r(x, t)$ là nơi tia từ $(0, 2)$ qua $(x, t)$ gặp đáy hoặc mặt bên của hình trụ. @exr:htpy-disc-hep-proof yêu cầu bạn kiểm tra rằng hai công thức trùng nhau tại $|x| = 1 - t/2$, rằng $r$ ánh xạ vào đáy và mặt bên, và rằng $r$ giữ cố định chúng. Khi đó @lem:htpy-hep-retraction cho tính chất.
:::

Với $n = 1$, định lý nói rằng $(I, \{ 0, 1 \})$ có tính chất, sau phép đổi biến $s = (1 + x)/2$. Đây là trường hợp mà các đồ thị cần.

## Co một không gian con co rút được

::: theorem thm:htpy-collapse (Co một không gian con co rút được) {lean="none: chứng minh cần tính chất mở rộng đồng luân của cặp, và chứng minh này dài"}
Cho $(X, A)$ có tính chất mở rộng đồng luân, và cho $A$ co rút được. Khi đó ánh xạ thương $q \colon X \to X/A$ là một tương đương đồng luân.
:::

Chứng minh có bốn bước.

1. Mở rộng một phép co rút điểm của $A$ thành một đồng luân $F$ của $X$ ánh xạ $A$ vào $A$ tại mỗi thời điểm.
2. Chuyển $F$ xuống thương, thành một đồng luân $\bar{F}$ của $X/A$.
3. Định nghĩa một nghịch đảo đồng luân $g$ của $q$ từ $F_1$, ánh xạ này hằng trên $A$.
4. Kiểm tra rằng $g q \simeq \mathrm{id}_X$ nhờ $F$ và $q g \simeq \mathrm{id}_{X/A}$ nhờ $\bar{F}$.

::: proof
Bước 1. Vì $A$ co rút được, có một đồng luân $H \colon A \times I \to A$ từ $\mathrm{id}_A$ đến một ánh xạ hằng. Áp dụng tính chất mở rộng đồng luân cho $f = \mathrm{id}_X$ và cho $H$, xem như một đồng luân vào $X$. Điều này cho $F \colon X \times I \to X$ với $F_0 = \mathrm{id}_X$ và $F = H$ trên $A \times I$. Vậy $F_t(A) \subseteq A$ với mỗi $t$, và $F_1(A)$ là một điểm.

Bước 2. Với mỗi $t$, ánh xạ $q F_t$ hằng trên $A$, vì $F_t(A) \subseteq A$. Vậy @cor:htpy-quotient-homotopy, áp dụng cho $q \circ F$, cho một đồng luân $\bar{F}$ của $X/A$ với $\bar{F}_t q = q F_t$. Khi đó $\bar{F}_0 = \mathrm{id}_{X/A}$.

Bước 3. Ánh xạ $F_1$ hằng trên $A$, nên theo @thm:spq-quotient-universal có một ánh xạ $g \colon X/A \to X$ với $g q = F_1$.

Bước 4. Ta có $g q = F_1 \simeq F_0 = \mathrm{id}_X$ nhờ $F$. Tiếp theo, $q g q = q F_1 = \bar{F}_1 q$, và $q$ là toàn ánh, nên $q g = \bar{F}_1 \simeq \bar{F}_0 = \mathrm{id}_{X/A}$ nhờ $\bar{F}$.
:::

## Đồ thị

Một đồ thị hữu hạn là một không gian được tạo từ một tập hữu hạn các đỉnh và hữu hạn bản sao của $I$, các cạnh của nó, bằng cách dán mỗi đầu của mỗi cạnh vào một đỉnh. Một đồ thị con là một hợp của các đỉnh và các cạnh cùng các đầu của chúng. Một cây là một đồ thị liên thông trong đó không có hành trình đóng nào có độ dài dương dùng mỗi cạnh của nó một lần, và một cây tối đại của $G$ là một cây chứa mọi đỉnh của $G$. Chương 3 xét đồ thị một cách chi tiết; ở đây ta cần ba sự kiện.

::: lemma lem:htpy-graph-hep (Đồ thị và đồ thị con) {lean="none: thư viện này chưa có đồ thị xem như các không gian"}
Cho $G$ là một đồ thị hữu hạn và $T$ là một đồ thị con chứa mọi đỉnh của $G$. Khi đó $(G, T)$ có tính chất mở rộng đồng luân.
:::

::: proof
Ta dựng một phép co rút $\rho$ của $G \times I$ lên $R = G \times \{ 0 \} \cup T \times I$, từng cạnh một. Trên $e \times I$ với một cạnh $e$ của $T$, và trên $v \times I$ với một đỉnh $v$, cho $\rho$ là ánh xạ đồng nhất. Trên $e \times I$ với một cạnh $e$ không thuộc $T$, cho $\rho$ là phép co rút của @thm:htpy-disc-hep với $n = 1$, với $e$ đóng vai $D^1$ và các đầu của nó đóng vai $S^0$. Các đầu của nó là các đỉnh, nên chúng nằm trong $T$, và $\rho$ ánh xạ $e \times I$ vào $R$. Hai mảnh chỉ gặp nhau trong các tập $v \times I$, nơi cả hai đều là ánh xạ đồng nhất. Không gian $G \times I$ là một thương của hợp rời của các mảnh theo @lem:htpy-quotient-product, nên $\rho$ liên tục theo @thm:spq-quotient-universal. Khi đó @lem:htpy-hep-retraction áp dụng được.
:::

::: lemma lem:htpy-tree (Cây là co rút được) {lean="none: thư viện này chưa có đồ thị xem như các không gian"}
Một cây hữu hạn là co rút được.
:::

::: proof
Quy nạp theo số cạnh. Một cây không có cạnh nào là một đỉnh, vì nó liên thông. Cho $T$ có một cạnh. Lấy một hành trình $v_0, v_1, \dots, v_k$ trong $T$ qua các cạnh phân biệt với $k$ lớn nhất có thể. Khi đó $v_k$ chỉ nằm trên một cạnh: một cạnh khác tại $v_k$ sẽ làm hành trình dài hơn, hoặc sẽ cho một hành trình đóng có độ dài dương qua các cạnh phân biệt. Cho $e$ là cạnh từ $u = v_{k-1}$ đến $v_k$, với $e(0) = u$, và cho $T'$ là $T$ bỏ đi $v_k$ và phần trong của $e$. Đồng luân $H(e(s), t) = e((1 - t) s)$, với $H$ cố định trên $T'$, là một phép co rút biến dạng của $T$ lên $T'$. Vậy $T \simeq T'$, và $T'$ là một cây có ít hơn một cạnh.
:::

Chứng minh cũng chỉ ra rằng một cây có $V$ đỉnh thì có $V - 1$ cạnh, vì mỗi bước bỏ đi một đỉnh và một cạnh. Một đồ thị hữu hạn liên thông có một cây tối đại: bắt đầu với một đỉnh, và thêm một cạnh từ cây đến một đỉnh mới chừng nào còn có một cạnh như vậy. Tính liên thông làm cho quá trình đi tới mọi đỉnh.

::: proposition prop:htpy-graph-wedge (Một đồ thị là một tổng nêm các đường tròn) {lean="none: thư viện này chưa có đồ thị xem như các không gian"}
Cho $G$ là một đồ thị hữu hạn liên thông có $V$ đỉnh và $E$ cạnh. Khi đó $G$ có kiểu đồng luân của một tổng nêm $E - V + 1$ đường tròn.
:::

::: proof
Cho $T$ là một cây tối đại của $G$. Theo @lem:htpy-graph-hep, @lem:htpy-tree và @thm:htpy-collapse, $G \simeq G/T$. Cây có $V - 1$ cạnh, nên $E - V + 1$ cạnh không thuộc $T$. Trong $G/T$ mọi đỉnh là một điểm, nên $G/T$ là $E - V + 1$ bản sao của $I$ với mọi đầu của chúng được dán vào một điểm. Mỗi bản sao trở thành một đường tròn (@prop:spq-circle), và các đường tròn chỉ gặp nhau tại điểm đó.
:::

Trong đồ thị theta, cạnh $c$ là một đồ thị con chứa mọi đỉnh, và nó co rút được. Thương $\Theta / c$ là hình số tám, nên @lem:htpy-graph-hep và @thm:htpy-collapse chứng minh @prop:htpy-theta. Điều này cũng suy ra từ $V = 2$ và $E = 3$. Chữ B, vẽ với các đỉnh ở đỉnh trên, ở giữa và ở chân của nét dọc, có $V = 3$ và $E = 4$, và chữ A có $V = 5$ và $E = 5$, phù hợp với @ex:htpy-letters. Các cạnh của một tứ diện tạo thành một đồ thị với $V = 4$ và $E = 6$, nên nó có kiểu đồng luân của một tổng nêm ba đường tròn.

## Các cặp CW, chỉ phát biểu

Các đồ thị là trường hợp đầu tiên của các phức CW của Chương 5, được dán từ các đĩa ở mỗi số chiều dọc theo các mặt cầu biên của chúng. Chương 5 chứng minh rằng một phức CW $X$ và một phức con $A$ tạo thành một cặp $(X, A)$ có tính chất mở rộng đồng luân, nhờ @thm:htpy-disc-hep cho từng ô, như trong @lem:htpy-graph-hep. Hai sự kiện nữa, mà ta phát biểu không kèm chứng minh, giải thích vai trò của tính chất này. Hatcher chứng minh cả hai [@hatcher2002].

::: proposition prop:htpy-hep-retract (Khi nào một phép nhúng là một tương đương đồng luân) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $(X, A)$ có tính chất mở rộng đồng luân, và cho phép nhúng $A \to X$ là một tương đương đồng luân. Khi đó $A$ là một co rút biến dạng của $X$.
:::

Ta cũng phát biểu không kèm chứng minh rằng với mỗi ánh xạ $f \colon X \to Y$, đáy $X \times \{ 0 \}$ của trụ ánh xạ là một bản sao đóng của $X$ trong $M_f$. Cặp $(M_f, X)$ có tính chất mở rộng đồng luân, điều này ta cũng phát biểu không kèm chứng minh [@hatcher2002, Chapter 0]. Nếu $f$ là một tương đương đồng luân, thì ánh xạ $j$ từ $X$ vào $M_f$ cũng vậy, vì $f = r j$ với $r$ là tương đương đồng luân của @thm:htpy-mapping-cylinder. Vậy @prop:htpy-hep-retract làm cho $X$ là một co rút biến dạng của $M_f$, và $Y$ cũng là một co rút biến dạng của $M_f$. Điều này cho chiều đảo của @prop:htpy-common-retract.

::: proposition prop:htpy-retract-converse (Kiểu đồng luân qua các co rút biến dạng) {lean="none: chứng minh cần trụ ánh xạ, mà Mathlib không có"}
Hai không gian $X$ và $Y$ có cùng kiểu đồng luân khi và chỉ khi có một không gian $Z$ chứa các bản sao của cả hai làm co rút biến dạng.
:::

::: check chk:htpy-extension
1. Hãy tính $r(x, t)$ của @thm:htpy-disc-hep với $n = 1$ tại $(x, t) = (0, 1)$, $(\tfrac12, 1)$ và $(1, \tfrac12)$.
2. @prop:htpy-graph-wedge cho bao nhiêu đường tròn với đồ thị đầy đủ trên $5$ đỉnh? Với một chu trình có $n$ đỉnh?
3. Cho $A$ là một cung đóng của $S^1$ không phải là toàn bộ $S^1$. $S^1/A$ là không gian nào, và @thm:htpy-collapse nói gì về ánh xạ thương?
:::
