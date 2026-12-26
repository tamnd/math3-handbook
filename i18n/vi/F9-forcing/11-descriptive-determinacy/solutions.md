---
title: "Lời giải"
source: content/F9-forcing/11-descriptive-determinacy/solutions.md
source_hash: "59ef2b28"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dsdt-opening
1. Người chơi I thắng. I viết $1$, rồi đáp lại bit của II bằng bit ngược lại. Khi đó có hai bit $1$.
2. Người chơi II thắng. II đáp lại bằng các bit ngược lại, nên sau bốn bit có hai bit $1$. Sau bit cuối cùng có $2$ hoặc $3$ bit $1$.
3. Người chơi II luôn viết $0$. Khi đó không có hai bit liên tiếp nào cùng bằng $1$.
4. Người chơi II chọn một danh sách của $A$ trước khi chơi và giữ nguyên nó. II không cần nói danh sách này cho I biết. Nhưng danh sách không được thay đổi trong khi chơi. Nếu không, một phần tử của $A$ có thể bị dời về phía sau trong danh sách hết lần này đến lần khác, và II sẽ không bao giờ xử lý nó.
:::

::: answer chk:dsdt-classes
1. Với mỗi $m$ có một $n$ sao cho $x_k \ne m$ với mọi $k > n$. Với $m$ và $n$ cố định, đây là một điều kiện đóng. Vậy tập này là một giao đếm được các tập $\boldsymbol{\Sigma}^0_2$, và tầng của nó là $\boldsymbol{\Pi}^0_3$.
2. Một tập có một điểm là tập đóng, và một tập đếm được là một hợp đếm được các tập như vậy.
3. Với một số thực: có một $p \in \mathcal{N}$ là một hoán vị của $\omega$ sao cho $y_n = x_{p(n)}$ với mọi $n$. Không dùng số thực: với mọi $m$ và $k$, số $m$ xuất hiện ít nhất $k$ lần trong $x$ khi và chỉ khi nó xuất hiện ít nhất $k$ lần trong $y$. “Ít nhất $k$ lần” là một lượng từ trên các tập hữu hạn gồm những vị trí, và các tập này có mã trong $\omega$. Vậy quan hệ này là số học.
4. Tập $D$ là một lát cắt, $D = U_a$ với một $a$ nào đó. Khi đó $a \in D \iff (a, a) \in U \iff a \in U_a$. Điều này chỉ nói rằng $a \in D \iff a \in D$.
:::

::: answer chk:dsdt-trees
1. Các đỉnh là các dãy $0 \cdots 0 1 \cdots 1$. Một đỉnh có độ dài $n$ có $0, 1, \dots, n$ bit $1$, nên tầng $n$ có $n + 1$ đỉnh.
2. Ta có $(0, 2, 7) <_{\mathrm{KB}} (0, 5) <_{\mathrm{KB}} (0) <_{\mathrm{KB}} (1) <_{\mathrm{KB}} \emptyset$.
3. Bước đầu tiên. Một tập đối giải tích không có một cây với các mẩu $A_{s, u}$ nhỏ dần và dẫn đến một nhánh. Vậy ta không thể tìm được các điểm $x$ và $x'$.
4. Ta dùng điều đó cho tập $N$, tức là hợp của mọi mẩu đếm được. Nếu $N$ có thể không đếm được, thì ta sẽ không tìm được các điểm $x, x' \in A_{s, u} \setminus N$.
:::

::: answer chk:dsdt-regularity
1. Tập $O = \mathcal{C}$. Phần bù của $P$ đếm được, và do đó là gầy.
2. Tính chất 2. Với $z \in \mathcal{C}$, cho $B_z$ là tập các $x$ sao cho $x_{2n} = z_n$ với mọi $n$. Mỗi tập này đóng và không đếm được, các tập này đôi một rời nhau, và họ gồm tất cả các tập này cũng không đếm được. Tính chất 1 đúng, vì một tập đếm được là tập Borel.
3. Vì $A^*$ là một tập Borel nhận $A$ làm tập con, tính chất của bao $\hat{A}$ cho $\hat{A} \setminus A^* \in \mathcal{I}$. Tương tự, $A^* \setminus \hat{A} \in \mathcal{I}$.
4. Ở hai chỗ. Hợp của các tập $B_{t^\frown n}$ phải là một tập Borel, và hợp $N$ của các sai số $N_t$ phải thuộc $\mathcal{I}$. Cả hai điều này đều cần việc chỉ có đếm được đỉnh $t$.
:::

::: answer chk:dsdt-absoluteness
1. Có. Phát biểu này nói: có một chương trình mà với mỗi đầu vào $n$ thì dừng sau hữu hạn bước với đầu ra $x(n)$. Đây là một phát biểu số học.
2. Đó là @thm:dsdt-mostowski, dùng một lần cho $M$ và một lần cho $M[G]$. Phát biểu “Tập $B$ rỗng” có nghĩa là mỗi số thực $x$ đều nằm ngoài $B$. Vì $B$ là $\Delta^1_1(a)$ với một mã $a$, phát biểu này là $\Pi^1_1(a)$.
3. Số thứ tự không đếm được nhỏ nhất của $N$ có thể lớn hơn số thứ tự không đếm được nhỏ nhất của $M$, và thậm chí không nhất thiết là một phần tử của $M$. Vậy nếu dùng “$\omega_1$”, ta sẽ có các cây khác nhau trong $M$ và trong $N$. Chứng minh dùng một số thứ tự cố định $\delta \in M$.
4. Không. Giả sử ZFC chứng minh rằng CH tương đương với một câu $\Pi^1_2$ là $\psi$. ZFC cùng với $\mathbf{V} = \mathbf{L}$ chứng minh CH, nên cũng chứng minh $\psi$. Theo @cor:dsdt-arithmetic, ZF chứng minh $\psi$, và do đó ZFC chứng minh CH. Điều này sai nếu ZFC phi mâu thuẫn. Cũng chứng minh đó áp dụng được cho một câu $\Sigma^1_2$ là $\psi$.
:::

::: answer chk:dsdt-reals-of-l
1. Các điều kiện không còn là cần nữa. Không có tầng $L_\kappa$ nào chứa $x$, nên không có mã $z$ nào. Việc các điều kiện là đủ thì vẫn đúng: nếu có một mã, thì $x \in L_\delta$.
2. Không. Mỗi lớp là đếm được. Nếu $A$ đếm được, thì $\mathcal{C}$ sẽ là một hợp đếm được các tập đếm được.
3. Có. Với $z \in \mathcal{C}$, cho $f(z)$ là dãy $z_0, \ z_0, z_1, \ z_0, z_1, z_2, \ \dots$ gồm mọi đoạn đầu viết nối tiếp nhau. Nếu $z \ne z'$, thì $f(z)$ và $f(z')$ khác nhau ở vô hạn vị trí. Ánh xạ $f$ liên tục và là đơn ánh, nên $f(\mathcal{C})$ là một tập hoàn hảo.
4. Không. Đó là một thứ tự tốt của tập $\mathcal{N} \cap \mathbf{L}^{M[c]} = \mathcal{N} \cap M$. Số thực $c$ không thuộc tập này.
:::

::: answer chk:dsdt-games
1. Người chơi II thắng: II viết một $x_1 \ne x_0 + 1$ bất kỳ. Vậy $\emptyset \notin W$, và thế rỗng không có hạng.
2. Người chơi II thắng $G(\{a\})$. Nước đi đầu tiên của II là $x_1 = a(1) + 1$, còn các nước đi khác là tự do.
3. Ở cuối trường hợp 2: từ $x \in A$ ta được một $n$ với $[x \restriction n] \subseteq A$. Với các dãy có vô hạn bit $1$, không có thế hữu hạn nào bảo đảm chiến thắng. Mọi thế đều nằm ngoài $W$, vậy mà I vẫn có thể thắng.
4. Có. Sau khi một ván kết thúc, cho hai người chơi đi các nước không có ý nghĩa. Tập các ván vô hạn mà I thắng là tập mở, vì chiến thắng đã chắc chắn khi ván thật kết thúc. Tập các nước đi có thể cần có một thứ tự tốt. Khi đó @thm:dsdt-gale-stewart áp dụng được. Với mỗi ván, người thắng được biết sau hữu hạn nước đi, nên tập này cũng là tập đóng.
:::

::: answer chk:dsdt-determinacy
1. Mỗi chiến lược của I đều là một chiến lược thắng, vì mỗi kết quả đều thuộc $\mathcal{C}$.
2. Nếu không có luật này, thì từ một lúc nào đó trở đi cả hai người chơi có thể viết dãy rỗng. Khi đó sẽ không có dãy vô hạn $x$ và không có người thắng.
3. Tập $A$ không có tính chất Baire. Nếu không phải vậy, thì $A \mathbin{\triangle} O$ là gầy với một tập mở $O$. Nếu $O = \emptyset$, thì $A$ là gầy và II thắng. Nếu $O$ khác rỗng, thì $[s] \subseteq O$ với một $s$ nào đó, tập $[s] \setminus A$ là gầy, và I thắng.
4. Không. Cho $X$ gồm mọi số thực và mọi tập số thực khác rỗng. Người chơi I phải đi một tập số thực khác rỗng, và sau đó II phải đi một phần tử của tập đó. Người chơi I không có chiến lược thắng, vì tập mà I đi có một phần tử. Một chiến lược thắng của II là một hàm chọn cho mọi tập số thực khác rỗng. Với hàm này ta có thể sắp thứ tự tốt các số thực. Vậy khi có $\mathsf{AD}$, trò chơi này không là trò chơi xác định.
:::

::: answer chk:dsdt-large-cardinals
1. Bước tìm tập thuần nhất $H$. Với $\omega_1$, các định lý của Mục 10.3 không áp dụng được. Vì $\omega_1 \le 2^{\aleph_0}$, một phép tô màu với $2^{\aleph_0}$ màu có thể cho các tập con hữu hạn khác nhau của $\omega_1$ những màu khác nhau. Khi đó không có tập nào có từ hai phần tử trở lên mà lại thuần nhất.
2. Với mỗi số thứ tự $\kappa$. Một ánh xạ bảo toàn thứ tự từ $T_x$ vào một số thứ tự bất kỳ chứng minh rằng thứ tự của $T_x$ là một thứ tự tốt. Nhưng với $\kappa$ nhỏ, người chơi II thắng $G^*$ ít thường xuyên hơn, và trường hợp 2 xảy ra thường xuyên hơn.
3. Ô “ZFC” ở hàng “Borel” và cột của tính chất tập hoàn hảo. Một tập Borel là tập giải tích, nên @thm:dsdt-perfect-set chứng minh điều đó.
4. Có một chiến lược $\tau$ sao cho với mọi dãy $y$ các nước đi của II, ván thuộc $A$. Các chiến lược được mã hóa bằng số thực, và “ván thuộc $A$” là số học theo $\tau$, $y$ và cây của $A$. Vậy phát biểu này là $\Sigma^1_2$ với một tham số trong $M$. Theo @thm:dsdt-shoenfield, hai mô hình $M$ và $M[G]$ đồng ý với nhau.
:::

## Bài tập

::: solution exr:dsdt-six-moves
Người chơi II thắng. II đáp lại mỗi bit của I bằng bit ngược lại. Khi đó có đúng ba bit $1$, và $3$ không chia hết cho $4$.

Cho II đi trước. II vẫn thắng, nhưng bằng một kế hoạch khác. II viết $0$, và sau đó đáp lại mỗi bit của I bằng bit ngược lại. Sau năm bit có hai bit $1$. I viết bit cuối cùng, nên cuối ván có hai hoặc ba bit $1$.
:::

::: solution exr:dsdt-rationals
Mỗi tập $\{q\}$ là tập đóng, và $\mathbb{Q}$ là một hợp đếm được các tập như vậy. Vậy $\mathbb{Q}$ là $\boldsymbol{\Sigma}^0_2$.

Giả sử $\mathbb{Q}$ là $\boldsymbol{\Pi}^0_2$. Khi đó $\mathbb{R} \setminus \mathbb{Q} = \bigcup_i F_i$ với các tập đóng $F_i$. Không có khoảng nào nằm trong một tập $F_i$, vì mỗi khoảng chứa một số hữu tỉ. Vậy mỗi tập $F_i$ là không đâu trù mật. Cùng với các tập $\{q\}$, các tập $F_i$ phủ $\mathbb{R}$. Vậy $\mathbb{R}$ là một hợp đếm được các tập không đâu trù mật. Điều này mâu thuẫn với @thm:baire-category.
:::

::: solution exr:dsdt-finite-win
Đặt $A = \{a_0, \dots, a_{k - 1}\}$. Chỉ cần một nước đi: II đi một $x_1$ lớn hơn $a_0(1), \dots, a_{k - 1}(1)$. Mọi nước đi khác của II là tự do.

Đặt $A = \{a_0, a_1, \dots\}$. Trong nước đi số $n$ của mình, người chơi II đi $x_{2n + 1} = a_n(2n + 1) + 1$. Vậy $x \ne a_n$ với mỗi $n$, và II thắng. Ở đây nói chung mỗi nước đi đều quan trọng. Nếu tập $A$ giao với mỗi $[s]$, thì sau hữu hạn nước đi, việc II thắng không bao giờ là chắc chắn.
:::

::: solution exr:dsdt-singletons
Cho $x \ne a$, và cho $n$ là một vị trí với $x_n \ne a_n$. Khi đó tập mở $[x \restriction (n + 1)]$ chứa $x$ và không chứa $a$. Vậy phần bù của $\{a\}$ là tập mở.

Cây này là $\{a \restriction n : n \in \omega\}$. Nó có đúng một đỉnh ở mỗi độ dài.

Đây cũng là câu trả lời tổng quát: $[T]$ có đúng một phần tử khi và chỉ khi $T$ có đúng một đỉnh ở mỗi độ dài. Nếu $T$ có tính chất này, thì trong hai đỉnh khác nhau bất kỳ, đỉnh dài hơn mở rộng đỉnh ngắn hơn, vì đoạn đầu có độ dài $m$ của một đỉnh là đỉnh duy nhất có độ dài $m$. Vậy hợp của chúng là nhánh duy nhất. Ngược lại, cho $T$ có đúng một nhánh $x$. Mỗi đỉnh là một đoạn đầu của một nhánh, nên nó là một $x \restriction n$ nào đó, và tất cả các đoạn đầu này đều thuộc $T$.
:::

::: solution exr:dsdt-countable-operations
Với $y \in \mathcal{N}$, đặt $y' = (y_1, y_2, y_3, \dots)$. Đặt
$$ F = \{(x, y) : (x, y') \in F_{y_0}\} , \qquad K = \{(x, y) : (x, (y)_i) \in F_i \text{ với mọi } i \in \omega\} . $$
*Hợp.* Tập $F$ là tập đóng. Nếu $(x, y) \notin F$, thì mọi điểm $(\tilde{x}, \tilde{y})$ ở gần $(x, y)$ có cùng số hạng đầu tiên $\tilde{y}_0 = y_0$, và $(\tilde{x}, \tilde{y}')$ thuộc phần bù của $F_{y_0}$, là một tập mở. Một số thực $x$ thuộc hình chiếu của $F$ khi và chỉ khi có một $i$ và một $z$ với $(x, z) \in F_i$. Vậy hình chiếu là $\bigcup_i A_i$.

*Giao.* Các ánh xạ $(x, y) \mapsto (x, (y)_i)$ là liên tục. Vậy $K$ là một giao các tập đóng. Nếu $x$ thuộc hình chiếu của tập này, thì $x \in A_i$ với mọi $i$. Ngược lại, cho $x \in A_i$ với mọi $i$. Với mỗi $i$ ta chọn một $y^i$ với $(x, y^i) \in F_i$. Đây là chỗ ta cần tiên đề chọn đếm được. Số thực $y$ thỏa mãn $(y)_i = y^i$ với mọi $i$ là một nhân chứng cho $x$. (Nếu chỉ cho trước các tập $A_i$, thì ta cũng cần tiên đề chọn đếm được để có các tập $F_i$, trong cả hai phần.)
:::

::: solution exr:dsdt-no-universal-borel
Giả sử $U$ là một tập như vậy. Ánh xạ $x \mapsto (x, x)$ liên tục, nên $\{x : (x, x) \in U\}$ là một tập Borel. Phần bù $E$ của tập này cũng là tập Borel, nên $E = U_a$ với một $a$ nào đó. Khi đó $a \in E \iff (a, a) \in U \iff a \notin E$, và đây là một mâu thuẫn.

@prop:dsdt-borel-strict cho một tập phổ dụng $U^\alpha$ với mỗi tầng riêng lẻ. Không có tầng đếm được nào chứa mọi tập Borel. Để gộp tất cả các $U^\alpha$ lại với nhau, ta sẽ cần $\omega_1$ bước, và bài tập này chỉ ra rằng không có tập Borel nào làm được điều đó.
:::

::: solution exr:dsdt-borel-continuum
Tập $B$ là tập giải tích theo @prop:dsdt-closure. Theo @thm:dsdt-perfect-set, tập này có một tập con hoàn hảo, và trong tập con đó có ảnh của một đơn ánh $\mathcal{C} \to \mathcal{N}$. Vậy có một đơn ánh từ $\mathcal{C}$ vào $B$. Có một đơn ánh từ $\mathcal{N}$ vào $\mathcal{C}$: viết $x$ thành $x_0$ bit $1$, một bit $0$, $x_1$ bit $1$, một bit $0$, và cứ thế tiếp tục. Vậy có một đơn ánh từ $\mathcal{N}$ vào $B$, và $B \subseteq \mathcal{N}$. Theo định lý Cantor, Schröder và Bernstein, có một song ánh.

*Số các tập Borel.* Mỗi tập giải tích là hình chiếu của $[T]$ với một cây $T$ trên $\omega \times \omega$. Một cây như vậy là một tập con của một tập đếm được, nên có nhiều nhất $2^{\aleph_0}$ tập giải tích, và số tập Borel cũng nhiều nhất là như vậy. Các tập có một phần tử cho thấy rằng có ít nhất $2^{\aleph_0}$ tập Borel. Số các tập số thực là $2^{|\mathcal{N}|} = 2^{2^{\aleph_0}}$. Theo định lý Cantor, số này lớn hơn. Vậy hầu hết các tập số thực không là tập Borel.
:::

::: solution exr:dsdt-cantor-bendixson
1. Ta có $S' \subseteq S$, nên các cây $T_\alpha$ giảm dần. Giả sử $T_\alpha \ne T_{\alpha + 1}$ với mọi $\alpha < \omega_1$. Cho $s_\alpha$ là đỉnh đầu tiên, trong một danh sách cố định của $\omega^{<\omega}$, thuộc $T_\alpha \setminus T_{\alpha + 1}$. Với $\alpha < \beta$ ta có $s_\beta \in T_\beta \subseteq T_{\alpha + 1}$, nên $s_\alpha \ne s_\beta$. Vậy $\alpha \mapsto s_\alpha$ là một đơn ánh từ $\omega_1$ vào một tập đếm được, và đây là một mâu thuẫn.

2. Cho $x \in [T_\alpha] \setminus [T_{\alpha + 1}]$. Khi đó có một đỉnh $s = x \restriction n$ thuộc $T_\alpha \setminus T_{\alpha + 1}$. Vậy hai mở rộng bất kỳ của $s$ trong $T_\alpha$ so sánh được với nhau, và $x$ là nhánh duy nhất của $T_\alpha$ mở rộng $s$. Vậy $s$ cho biết hoàn toàn $x$, và chỉ có đếm được đỉnh $s$ như vậy.

3. Vì $F$ là tập đóng, ta có $F = [T]$. Cho $\gamma < \omega_1$ sao cho $T_\gamma = T_\infty$.

   *Trường hợp $T_\infty = \emptyset$.* Cho $x \in [T]$, và cho $\alpha$ là số thứ tự nhỏ nhất với $x \notin [T_\alpha]$. Khi đó $\alpha \ne 0$. Với một số thứ tự giới hạn $\lambda$ ta có $[T_\lambda] = \bigcap_{\alpha < \lambda} [T_\alpha]$, nên $\alpha$ không phải là số thứ tự giới hạn. Vậy $\alpha = \beta + 1$ và $x \in [T_\beta] \setminus [T_{\beta + 1}]$. Vậy $F$ là hợp của đếm được tập đếm được.

   *Trường hợp $T_\infty \ne \emptyset$.* Ta có $(T_\infty)' = T_\infty$, nên mỗi đỉnh $s \in T_\infty$ có hai mở rộng trong $T_\infty$ mà không cái nào là mở rộng của cái kia. Vậy mỗi đỉnh có một mở rộng thực sự và là một đoạn đầu của một nhánh. Tập $[T_\infty] \subseteq F$ đóng và khác rỗng. Cho $x \in [T_\infty]$ và $n \in \omega$. Một trong hai mở rộng của $x \restriction n$ không phải là một đoạn đầu của $x$. Một nhánh đi qua mở rộng đó là một điểm $y \ne x$ của $[T_\infty]$ với $y \restriction n = x \restriction n$. Vậy $x$ không cô lập.

   *Ví dụ.* Các đỉnh của $T$ là $0^n$ (tức là $n$ số $0$) và $0^n 1 0^k$. Đỉnh $0^n$ có các mở rộng $0^n 1$ và $0^{n + 1}$, nên nó thuộc $T_1$. Mọi mở rộng của $0^n 1 0^k$ đều so sánh được với nhau, nên đỉnh này không thuộc $T_1$. Vậy $T_1 = \{0^n : n \in \omega\}$, và $T_2 = \emptyset$. Tập này đếm được: nó gồm dãy toàn số $0$ và các dãy có đúng một số $1$.
:::

::: solution exr:dsdt-codes-of-omega
Một thứ tự tuyến tính của tập vô hạn $\omega$ có kiểu $\omega$ khi và chỉ khi trước mỗi phần tử chỉ có hữu hạn phần tử. Vậy $x \in W$ khi và chỉ khi $<_x$ là một thứ tự tuyến tính của $\omega$ và
$$ \text{với mọi } n \text{ có một } m \text{ sao cho với mọi } k : \ \text{nếu } k <_x n, \text{ thì } k \le m . $$
“Quan hệ $<_x$ là một thứ tự tuyến tính” nói một điều về mọi cặp và mọi bộ ba số, và với mỗi cặp hay bộ ba đó, nó chỉ xét hữu hạn số hạng của $x$. Vậy đây là một tập đóng. Với $n$ và $m$ cố định, điều kiện “với mọi $k$” cũng là đóng. Lấy hợp theo $m$, ta được $\boldsymbol{\Sigma}^0_2$, và lấy giao theo $n$, ta được $\boldsymbol{\Pi}^0_3$. Vậy $W$ là một tập $\boldsymbol{\Pi}^0_3$.

Tập $\mathrm{WO}$ không là tập Borel. Để nhận ra một kiểu cố định, các số là đủ. Để nhận ra rằng $<_x$ là một thứ tự tốt thuộc *một* kiểu *nào đó*, cần một lượng từ trên các số thực.
:::

::: solution exr:dsdt-other-first
Trong $G(A^+)$, nước đi đầu tiên $x_0$ của I không có ý nghĩa gì. Đặt $y = (x_1, x_2, x_3, \dots)$. Trong phần còn lại của ván, II viết $y_0, y_2, \dots$, và I viết $y_1, y_3, \dots$. Người chơi II thắng nếu $y \in A$. Vậy sau nước đi đầu tiên, II đóng vai người đi trước của $G(A)$.

- Nếu $\tau$ là một chiến lược thắng của I trong $G(A)$, thì II thắng $G(A^+)$: II bỏ qua $x_0$ và đi $y_{2k} = \tau(y \restriction 2k)$.
- Nếu $\rho$ là một chiến lược thắng của II trong $G(A)$, thì I thắng $G(A^+)$: I đi $x_0 = 0$ và sau đó đi $y_{2k + 1} = \rho(y \restriction (2k + 1))$.
- Nếu $\rho^+$ là một chiến lược thắng của II trong $G(A^+)$, thì I thắng $G(A)$ bằng $\tau(p) = \rho^+(0^\frown p)$.
- Nếu $\tau^+$ là một chiến lược thắng của I trong $G(A^+)$ với nước đi đầu tiên $c$, thì II thắng $G(A)$ bằng $\rho(p) = \tau^+(c^\frown p)$.

Vậy trò chơi này là trò chơi xác định khi và chỉ khi trò chơi kia cũng vậy, và hai người chơi khác nhau thắng chúng.

Với câu hỏi cuối, đặt $A = \{x : x_0 = 0\}$. Người chơi I thắng $G(A)$ với $x_0 = 0$, và thắng $G(\mathcal{N} \setminus A)$ với $x_0 = 1$. Vậy chỉ lấy phần bù thì chưa đủ. Hai người chơi còn phải đổi vai cho nhau.
:::

::: solution exr:dsdt-ad-no-wellorder
Giả sử các số thực có một thứ tự tốt, và cho $\kappa$ là số thứ tự nhỏ nhất có cùng lực lượng với $\mathcal{C}$. Một tập hoàn hảo $P \subseteq \mathcal{C}$ có dạng $[T]$, và cây $T$ có thể được mã hóa bằng một số thực. Vậy có một danh sách $(P_\alpha)_{\alpha < \kappa}$ của mọi tập con hoàn hảo của $\mathcal{C}$. Trong mỗi $P_\alpha$ có ảnh của $\mathcal{C}$ qua một đơn ánh, nên nó có cùng lực lượng với $\kappa$.

Bằng đệ quy theo $\alpha < \kappa$, cho $a_\alpha$ là phần tử nhỏ nhất của $P_\alpha$, theo thứ tự tốt đã cho, khác mọi $a_\beta$ và $b_\beta$ với $\beta < \alpha$. Cho $b_\alpha$ là phần tử nhỏ nhất của $P_\alpha$ khác $a_\alpha$ và khác mọi $a_\beta$ và $b_\beta$ với $\beta < \alpha$. Điều này làm được, vì ta chỉ tránh ít hơn $\kappa$ điểm. Đặt $A = \{a_\alpha : \alpha < \kappa\}$. Không có $b_\alpha$ nào thuộc $A$.

Mỗi tập hoàn hảo $P_\alpha$ chứa điểm $b_\alpha \notin A$ và điểm $a_\alpha \in A$. Vậy cả $A$ lẫn $\mathcal{C} \setminus A$ đều không có tập con hoàn hảo nào. Theo phần 1 của @thm:dsdt-perfect-set-game, I không có chiến lược thắng trong trò chơi tập hoàn hảo cho $A$ và cũng không có trong trò chơi cho $\mathcal{C} \setminus A$. Theo $\mathsf{AD}$, II có chiến lược thắng trong cả hai trò chơi. Theo phần 2, cả hai tập đều đếm được. Vậy $\mathcal{C}$ đếm được, và đây là một mâu thuẫn.
:::

::: solution exr:dsdt-ad-choice
Trong nước đi đầu tiên, I đi một số $n = x_0$. Các nước đi sau của I không có ý nghĩa gì. Người chơi II thắng nếu số thực $(x_1, x_3, x_5, \dots)$ gồm các nước đi của II thuộc $A_n$.

Người chơi I không có chiến lược thắng. Giả sử $\tau$ là một chiến lược thắng của I, và cho $n$ là nước đi đầu tiên của nó. Tập $A_n$ có một phần tử $y$. Nếu II đi các số hạng của $y$, thì II thắng $\tau$, và đây là một mâu thuẫn. Theo $\mathsf{AD}$, II có một chiến lược thắng $\rho$. Cho $f(n)$ là số thực gồm các nước đi của II mà $\rho$ cho khi I đi $n, 0, 0, 0, \dots$. Khi đó $f(n) \in A_n$. Như vậy ta định nghĩa được $f$ mà không cần thêm phép chọn nào.

Với một họ có chỉ số là các số thực, I phải đi số thực $x$ bằng vô hạn nước đi, lần lượt từng nước một. Khi đó II phải đưa ra những số hạng đầu tiên của câu trả lời khi II chỉ biết hữu hạn số hạng của $x$. Và I có thể điều chỉnh những số hạng sau của $x$ theo các câu trả lời của II. Vậy bước “I không có chiến lược thắng” không còn đúng: một chiến lược của I không cố định $x$ trước khi II đi. Nếu các tập $A_n$ không gồm các số thực, thì II không thể nêu một phần tử của $A_n$ bằng đếm được số.
:::

::: solution exr:dsdt-real-in-l
Theo @thm:dsdt-l-wellorder, tập $\mathcal{N} \cap \mathbf{L}$ là $\Sigma^1_2$. Vậy “$x \notin \mathbf{L}$” là một phát biểu $\Pi^1_2$ về $x$, và “có một số thực $x$ với $x \notin \mathbf{L}$” là $\Sigma^1_3$. Câu “mỗi số thực thuộc $\mathbf{L}$” là phủ định của phát biểu này, nên nó là $\Pi^1_3$.

Giả sử ZFC chứng minh rằng câu $\varphi$ này tương đương với một câu $\psi$ là $\Sigma^1_2$ hoặc $\Pi^1_2$. Giả sử thêm rằng ZFC có một mô hình bắc cầu đếm được $N$. Khi đó $M = \mathbf{L}^N$ là một mô hình bắc cầu đếm được của ZFC và $\mathbf{V} = \mathbf{L}$ (@thm:cstr-minimal, @thm:gchl-choice). Cho $M[G]$ là mở rộng trong @ex:dsdt-changes. Đó là một mô hình của ZFC. Vậy $\varphi$ và $\psi$ tương đương trong $M$ và trong $M[G]$. Theo @ex:dsdt-changes, câu $\varphi$ đúng trong $M$ và sai trong $M[G]$. Nhưng $M$ và $M[G]$ có cùng các số thứ tự, nên theo @thm:dsdt-shoenfield, chúng đồng ý với nhau về $\psi$. Đây là một mâu thuẫn.
:::

::: solution exr:dsdt-coanalytic-thin
1. Giả sử $t_\delta = t_\varepsilon$. Vậy trong $L_\delta$ và trong $L_\varepsilon$ có cùng những câu đúng. Ta ánh xạ phần tử của $L_\delta$ mà công thức $\varphi$ định nghĩa vào phần tử của $L_\varepsilon$ mà $\varphi$ định nghĩa. “Có đúng một $v$ với $\varphi(v)$”, “$\varphi$ và $\psi$ định nghĩa cùng một phần tử” và “phần tử do $\varphi$ định nghĩa thuộc phần tử do $\psi$ định nghĩa” đều là các câu. Vậy ánh xạ này được định nghĩa tốt và là một đẳng cấu từ $(L_\delta, \in)$ lên $(L_\varepsilon, \in)$. Các tập bắc cầu đẳng cấu thì bằng nhau. Vậy $L_\delta = L_\varepsilon$ và $\delta = \varepsilon$.

2. Giả sử $D$ bị chặn trong $\omega_1$, và cho $\gamma < \omega_1$ là số thứ tự nhỏ nhất lớn hơn mọi phần tử của $D$. Tầng $L_{\omega_2}$ thỏa mãn $\sigma^+$ và các tiên đề của ZF, trừ tiên đề tập lũy thừa, và nó chứa mọi tầng đếm được, mọi số thực và $\omega_1$. Vậy nó định nghĩa đúng tập $D$. Số thứ tự $\gamma$ định nghĩa được trong $L_{\omega_2}$ mà không cần tham số.

   Cho $K$ là tập mọi phần tử của $L_{\omega_2}$ định nghĩa được trong đó mà không cần tham số. Nếu “có một $v$ với $\varphi(v, a_1, \dots, a_n)$” đúng trong $L_{\omega_2}$ với $a_1, \dots, a_n \in K$, thì phần tử $v$ nhỏ nhất như vậy theo $<_{\mathbf{L}}$ định nghĩa được, vì các $a_i$ định nghĩa được. Vậy nó thuộc $K$. Theo tiêu chuẩn Tarski-Vaught, $K$ là một mô hình con sơ cấp. Nó đếm được, vì chỉ có đếm được công thức. Theo @thm:gchl-condensation, phép co $\pi$ của nó ánh xạ nó lên một $L_\eta$ nào đó với $\eta < \omega_1$. Câu $\sigma^+$ đúng trong $L_\eta$. Phần tử mà $\varphi$ định nghĩa trong $L_{\omega_2}$ được chuyển thành phần tử mà $\varphi$ định nghĩa trong $L_\eta$. Vậy mỗi phần tử của $L_\eta$ định nghĩa được trong $L_\eta$, và $\eta \in D$.

   Ta có $\gamma \in K$. Toàn ánh nhỏ nhất từ $\omega$ lên $\gamma$ (nếu $\gamma > 0$) và mỗi số đều thuộc $K$, nên $\gamma \subseteq K$. Vậy $\pi(\gamma) = \gamma$, và $\gamma < \eta$. Nhưng $\eta \in D$ kéo theo $\eta < \gamma$, và đây là một mâu thuẫn.

3. Cho $t \in \mathcal{C}$. Ta gọi một câu là *$t$-đúng* nếu $t$ có giá trị $1$ tại số hiệu của câu đó. Xét các điều kiện sau:

   - (a) dãy $t$ có giá trị $0$ tại mỗi số không phải là số hiệu của một câu. Tập các câu $t$-đúng đóng với phép chứng minh và chứa đúng một trong hai câu $\varphi$ và $\neg \varphi$ với mỗi câu $\varphi$. Tập này chứa $\sigma^+$ và tiên đề ngoại diên;
   - (b) với mỗi công thức $\varphi(v)$, câu “nếu có một $v$ với $\varphi(v)$, thì có đúng một $v$ nhỏ nhất theo $\vartheta$ với $\varphi(v)$” là $t$-đúng.

   Cho $t$ thỏa mãn các điều kiện này. Lấy các công thức $\varphi(v)$ mà “có đúng một $v$ với $\varphi(v)$” là $t$-đúng. Ta coi hai công thức như vậy là bằng nhau nếu câu “chúng định nghĩa cùng một phần tử” là $t$-đúng, và từ mỗi lớp ta lấy công thức có số hiệu nhỏ nhất. Đặt $\varphi \mathrel{E} \psi$ nếu câu “phần tử do $\varphi$ định nghĩa thuộc phần tử do $\psi$ định nghĩa” là $t$-đúng. Như vậy ta được một cấu trúc $H_t$. Miền của nó vô hạn, vì mỗi số tự nhiên định nghĩa được. Ta đánh số miền này và được một cấu trúc trên $\omega$ là số học theo $t$. Bằng quy nạp theo công thức, một phát biểu về một vài phần tử là đúng trong $H_t$ khi và chỉ khi câu nói về các định nghĩa của những phần tử này là $t$-đúng. Trong bước quy nạp cho lượng từ “có một”, điều kiện (b) cho một ví dụ định nghĩa được. Vậy các câu đúng trong $H_t$ chính là các câu $t$-đúng, và mỗi phần tử của $H_t$ định nghĩa được trong $H_t$.

   Ta khẳng định: $t \in A$ khi và chỉ khi có (a), (b) và
   - (c) cấu trúc $H_t$ bị chặn dưới tốt.

   Cho $t = t_\delta$ với $\delta \in D$. Khi đó (a) đúng. Điều kiện (b) đúng, vì $<_{\mathbf{L}}$ sắp thứ tự tốt $L_\delta$ và $\vartheta$ định nghĩa thứ tự này ở đó. Và $H_t$ đẳng cấu với $L_\delta$, nên nó bị chặn dưới tốt. Ngược lại, nếu (a), (b) và (c) đúng, thì phép co của $H_t$ cho một tập bắc cầu mà trong đó $\sigma$ đúng. Theo @thm:cstr-recognition, tập này là $L_\delta$ với một $\delta$ nào đó. Nó đếm được, nên $\delta < \omega_1$. Mỗi phần tử của nó định nghĩa được, và $\sigma^+$ đúng trong nó. Vậy $\delta \in D$ và $t = t_\delta$.

   Các điều kiện (a) và (b) là số học. Điều kiện (c) nói rằng với mỗi số thực $w$ có một $n$ sao cho $w(n + 1) \mathrel{E} w(n)$ là sai. Vậy $A$ là $\Pi^1_1$.

4. Một tập hoàn hảo thì không đếm được. Với mỗi $\beta < \omega_1$ chỉ có đếm được $t_\delta$ với $\delta < \beta$. Vậy các số thứ tự $\delta$ với $t_\delta \in P$ không bị chặn trong $\omega_1$. Cho $x$ là một số thực mà $<_x$ là một thứ tự tuyến tính của $\omega$. Ta khẳng định: $x \in \mathrm{WO}$ khi và chỉ khi có một $t \in P$ và một số thực $h$ với tính chất sau: $h$ ánh xạ $\omega$ vào các số thứ tự của $H_t$, và $m <_x n$ kéo theo $h(m) \mathrel{E} h(n)$.

   Giả sử có $t$ và $h$ như vậy. Vì $t \in A$, cấu trúc $H_t$ bị chặn dưới tốt. Vậy $<_x$ không có dãy vô hạn giảm nào. Ngược lại, cho $x \in \mathrm{WO}$, và cho $\varepsilon < \omega_1$ là kiểu của $<_x$. Có một $t_\delta \in P$ với $\delta > \varepsilon$. Các số thứ tự của $L_\delta$ là các $\xi < \delta$. Vậy đẳng cấu từ $<_x$ lên $\varepsilon$ cho một ánh xạ $h$ vào các số thứ tự của $H_t$.

   Tập $P$ là tập đóng, và các điều kiện khác là số học theo $x$, $t$ và $h$. Vậy $\mathrm{WO}$ sẽ là tập giải tích. Điều này mâu thuẫn với @prop:dsdt-wo. Vậy $A$ không có tập con hoàn hảo nào, và $A$ không đếm được theo các phần 1 và 2.
:::

::: solution exr:dsdt-covering-game
1. Ta đánh số các hợp hữu hạn của các tập cơ sở. Người chơi I đi một số bất kỳ, và tính chẵn lẻ của số đó là bit. Người chơi II đi số hiệu của $O_n$. II thua nếu tập có số hiệu này lớn hơn mức được phép. Vậy I thắng trên một tập $B \subseteq \mathcal{N}$ nhất định, và đây là một trò chơi $G(B)$.

2. Cho $\rho$ là một chiến lược thắng của II. Với một dãy $s$ gồm $n + 1$ bit, cho $O_s$ là câu trả lời của $\rho$ trong nước đi số $n$ sau khi I đã đi các bit của $s$. Cho $O$ là hợp của mọi $O_s$ với $s \ne \emptyset$. Đây là một tập mở, và có $2^{n + 1}$ dãy có độ dài $n + 1$. Vậy
   $$ \mu(O) \le \sum_{n = 0}^{\infty} 2^{n + 1} \cdot \frac{\varepsilon}{4^{n + 1}} = \sum_{n = 0}^{\infty} \frac{\varepsilon}{2^{n + 1}} = \varepsilon . $$
   Cho $x \in A$. Nếu I đi các bit của $x$, thì II thắng bằng $\rho$. Vậy $x \in O_{x \restriction (n + 1)}$ với một $n$ nào đó. Vậy $A \subseteq O$ và $\mu^*(A) \le \varepsilon$.

3. Cho $\tau$ là một chiến lược thắng của I. Cho $Z$ là tập mọi kết quả $x \in \mathcal{C}$ của những ván đi theo $\tau$ mà trong đó mọi nước đi của II đều được phép. Khi đó $Z \subseteq A$. Ta có $x \in Z$ nếu có một số thực $y$, tức là danh sách các nước đi của II, sao cho mọi nước đi này đều được phép và $\tau$ trả lời chúng bằng các bit của $x$. Tập các nước đi được phép có thể được mã hóa bằng một số thực. Vậy theo @prop:dsdt-closure, $Z$ là tập giải tích.

   Giả sử $Z$ là tập có độ đo không. Khi đó $Z$ nằm trong một tập mở $V$ với $\mu(V) \le \varepsilon / 4$. Viết $V$ thành hợp của các tập cơ sở đôi một rời nhau $[s_0], [s_1], \dots$. Tổng các độ đo của chúng là $\mu(V)$. Với mỗi $n \ge 0$ có một $k_n$ sao cho các tập có chỉ số từ $k_n$ trở lên có tổng độ đo không vượt quá $\varepsilon / 4^{n + 1}$, trong đó $k_0 = 0$ và $k_n < k_{n + 1}$. Trong nước đi số $n$ của mình, cho II đi hợp $O_n$ của các $[s_i]$ với $k_n \le i < k_{n + 1}$. Nước đi này được phép, và $V = \bigcup_n O_n$. Cho I đi theo $\tau$. Kết quả $x$ thuộc $Z \subseteq V$, nên II thắng. Đây là một mâu thuẫn. (Nếu $V$ là hợp của chỉ hữu hạn tập cơ sở, thì đầu tiên II đi tất cả các tập đó và về sau đi tập rỗng.)

4. Với mỗi $n \ge 1$, chọn một tập mở $V_n \supseteq A$ với $\mu(V_n) \le \mu^*(A) + 1/n$. Các tập mở được mã hóa bằng số thực, nên @exr:dsdt-ad-choice cho phép các phép chọn này. Đặt $B = \bigcap_n V_n$. Khi đó $B \supseteq A$ là một tập Borel với $\mu(B) = \mu^*(A)$.

   Mỗi tập Borel $B' \supseteq A$ thỏa mãn $\mu(B') \ge \mu^*(A)$, vì ta có thể phủ $B'$ bằng các tập mở có độ đo gần như bằng độ đo của nó. Vậy $B$ là một bao của $A$ đối với các tập có độ đo không, như trong @lem:dsdt-envelope. Ta tìm được bao này mà không dùng bổ đề Zorn. Vậy khi có $\mathsf{AD}$, chứng minh của @thm:dsdt-baire-property áp dụng được cho độ đo, và các tập giải tích là đo được.

   Giả sử $Z \subseteq B \setminus A$ là tập giải tích và không phải là tập có độ đo không. Khi đó $Z$ đo được, và có một tập Borel $C$ nằm trong $Z$ với $\mu(C) > 0$. Tập Borel $B \setminus C$ nhận $A$ làm tập con, nhưng độ đo của nó nhỏ hơn $\mu^*(A)$. Đây là một mâu thuẫn.

   Bây giờ xét trò chơi phủ cho tập $B \setminus A$ và một số hữu tỉ $\varepsilon > 0$ bất kỳ. Theo phần 3, I không có chiến lược thắng. Theo $\mathsf{AD}$, II có chiến lược thắng, và $\mu^*(B \setminus A) \le \varepsilon$ theo phần 2. Vậy $B \setminus A$ là tập có độ đo không, và $A$ là đo được.
:::

::: solution exr:dsdt-delta-two
1. Thế rỗng thuộc $S$, vì $G(A)$ không là trò chơi xác định. Mỗi đoạn đầu của một phần tử của $S$ đều thuộc $S$. Cho $p \in S$, và giả sử đến lượt I đi. Nếu I có chiến lược thắng trong $G(A, p^\frown m)$ với một $m$ nào đó, thì I sẽ có chiến lược thắng trong $G(A, p)$. Nếu II có chiến lược thắng trong $G(A, p^\frown m)$ với mọi $m$, thì II sẽ có chiến lược thắng trong $G(A, p)$. Cả hai điều này đều sai. Vậy với một $m$ nào đó, trò chơi $G(A, p^\frown m)$ không là trò chơi xác định, và $p^\frown m \in S$. Nếu $p^\frown m \notin S$, thì trò chơi tại $p^\frown m$ là trò chơi xác định, và I không thắng nó. Vậy II thắng nó. Tương tự, nếu đến lượt II đi trong $p \in S$ và $p^\frown m \notin S$, thì I thắng tại $p^\frown m$.

2. Tập $[S]$ đóng trong $\mathcal{N}$ và khác rỗng, do đó nó là một không gian mêtric đầy đủ. Vì $A$ là $\boldsymbol{\Delta}^0_2$, cả $A$ lẫn phần bù của $A$ đều là hợp đếm được các tập đóng. Vậy $[S]$ là một hợp đếm được các tập đóng, mỗi tập nằm trong $A$ hoặc nằm trong phần bù của $A$. Theo @thm:baire-category, có một tập con mở khác rỗng của $[S]$ nằm trong một trong các tập này. Với một $p \in S$ nào đó, $[S] \cap [p]$ nằm trong tập con mở này.

3. Khi thế còn thuộc $S$ và đến lượt I đi, I đi số $m$ nhỏ nhất với $p'^\frown m \in S$. Nếu ván ở lại trong $S$ mãi mãi, thì kết quả thuộc $[S] \cap [p] \subseteq A$, và I thắng. Nếu II đi một nước rời khỏi $S$, thì I có chiến lược thắng tại thế mới $q$ theo bước 1. Từ đó trở đi I dùng chiến lược này. (Chỉ có đếm được thế $q$. Ta chọn một chiến lược thắng cho mỗi thế đó trước khi chơi.) Vậy I thắng $G(A, p)$. Nhưng $p \in S$ nói rằng trò chơi này không là trò chơi xác định.

4. Nếu $[S] \cap [p] \cap A = \emptyset$, thì II thắng $G(A, p)$ theo cùng lập luận đó với hai vai đổi cho nhau. Vậy cả hai trường hợp của bước 2 đều không thể xảy ra, và $G(A)$ là trò chơi xác định.

   Khi $A$ là một tập $\boldsymbol{\Sigma}^0_2$, phần bù chỉ là một giao đếm được các tập mở, và bước 2 không còn đúng. Ví dụ, $[S]$ có thể là $\mathcal{C}$ và $A \cap [S]$ có thể là tập các dãy có hữu hạn bit $1$. Khi đó không có $[S] \cap [p]$ nào nằm trong $A$ hoặc nằm trong phần bù của $A$. Chứng minh cho các tập $\boldsymbol{\Sigma}^0_2$ loại thêm các thế khỏi cây, trong một phép đệ quy có độ dài siêu hạn.
:::

::: solution exr:dsdt-ones-program
Hàm `OnesWinner(n, m, 0)` cho biết người thắng. Đây là các độ dài $n$ với $1 \le n \le 20$ mà I thắng:

| $m$ | $n$ |
| --- | --- |
| $1$ | mọi $n$ |
| $2$ | mọi $n$ lẻ |
| $3$ | $1, 5, 7, 11, 13, 17, 19$ |
| $4$ | $1, 7, 9, 15, 17$ |
| $5$ | $1, 9, 11, 19$ |
| $6$ | $1, 11, 13$ |
| $7$ | $1, 13, 15$ |
| $8$ | $1, 15, 17$ |

*Quy tắc.* Cho $m \ge 2$. Người chơi I thắng khi và chỉ khi $n = 2k + 1$ là số lẻ và $m$ là ước của $k$ hoặc của $k + 1$.

*Độ dài lẻ.* Cho $n = 2k + 1$. Nếu $m$ là ước của $k + b$ với $b \in \{0, 1\}$, thì I viết $b$ trước rồi đáp lại bằng các bit ngược lại. Khi đó có $k + b$ bit $1$, và I thắng. Nếu $m$ không là ước của $k$ và cũng không là ước của $k + 1$, thì II đáp lại bằng các bit ngược lại. Sau $2k$ bit có $k$ bit $1$, và cuối ván có $k$ hoặc $k + 1$ bit $1$. Vậy II thắng.

*Độ dài chẵn.* Cho $n = 2k \ge 2$. Nếu $m$ không là ước của $k$, thì II luôn đáp lại bằng bit ngược lại, và có $k$ bit $1$. Nếu $m$ là ước của $k$, thì II đáp lại bằng các bit ngược lại trong $k - 1$ cặp đầu tiên, và chép lại bit cuối cùng của I. Khi đó có $k - 1$ hoặc $k + 1$ bit $1$. Vì $m \ge 2$, không số nào trong hai số này chia hết cho $m$. Vậy II thắng.

Phép thử của gói chương trình so sánh quy tắc này với chương trình cho mọi $m \le 8$, mọi $n \le 20$ và mọi số dư.
:::

::: solution exr:dsdt-lean
```lean
import Mathlib

/-- A finite game tree. At a leaf, `true` means that player I wins. -/
inductive GameTree
  | leaf (win : Bool)
  | node (n : Nat) (next : Fin (n + 1) → GameTree)

namespace GameTree

/-- Player I can force a win. The first argument says if I is to move. -/
def WinsI : Bool → GameTree → Prop
  | _, leaf w => w = true
  | true, node _ next => ∃ m, WinsI false (next m)
  | false, node _ next => ∀ m, WinsI true (next m)

/-- Player II can force a win. -/
def WinsII : Bool → GameTree → Prop
  | _, leaf w => w = false
  | true, node _ next => ∀ m, WinsII false (next m)
  | false, node _ next => ∃ m, WinsII true (next m)

theorem not_winsI (t : GameTree) : ∀ b, ¬ WinsI b t ↔ WinsII b t := by
  induction t with
  | leaf w => intro b; cases b <;> simp [WinsI, WinsII]
  | node n next ih => intro b; cases b <;> simp [WinsI, WinsII, ih]

/-- Exactly one of the two players can force a win. -/
theorem determined (b : Bool) (t : GameTree) :
    (WinsI b t ∨ WinsII b t) ∧ ¬ (WinsI b t ∧ WinsII b t) := by
  rw [← not_winsI t b]
  exact ⟨Classical.em _, fun h => h.2 h.1⟩

end GameTree
```

Kiểu `Fin (n + 1)` có ít nhất một phần tử, nên mỗi đỉnh có một cây tiếp theo. Đối số đầu tiên của `WinsI` và `WinsII` cho biết có phải đến lượt người chơi I đi hay không. Bằng quy nạp trên cây, “I không có cách chơi để chắc chắn thắng” là cùng một phát biểu với “II có cách chơi để chắc chắn thắng”. Phủ định của “với một nước đi nào đó” là “với mọi nước đi thì không”, và giả thiết quy nạp xử lý các cây tiếp theo. Khi đó luật bài trung cho khẳng định cần chứng minh.

Xét một trò chơi vô hạn mà người thắng được biết khi ván rời khỏi một cây hữu hạn. Tập các ván mà I thắng vừa đóng vừa mở. Khi đó trong chứng minh của @thm:dsdt-gale-stewart, mọi hạng đều hữu hạn, và phép đệ quy cho các tập $W_\alpha$ chính là phép đệ quy trên cây.
:::
