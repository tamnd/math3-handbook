---
title: Lời giải
source: content/F6-category-theory/07-adjoint-functor-theorems/solutions.md
source_hash: "7216b264"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:aft-question
1. Một giới hạn trong $\mathsf{Ord}^{\mathrm{op}}$ là một cận trên nhỏ nhất trong $\mathsf{Ord}$, nên giới hạn là $\omega$. Các cạnh của nó là các cấu xạ $\omega \to 2$, $\omega \to 5$ và $\omega \to \omega$ của $\mathsf{Ord}^{\mathrm{op}}$, các cấu xạ này tồn tại vì $2, 5, \omega \le \omega$. Cạnh thứ ba là cấu xạ đồng nhất.
2. Có một cấu xạ $k \to j$ đúng khi $j \le k$. Vậy $n$ có một cấu xạ đến mọi vật và là vật đầu, còn $0$ nhận một cấu xạ từ mọi vật và là vật cuối.
3. Với một họ $(f(a_i))$ trong ảnh, $\bigvee_i f(a_i) = f(\bigvee_i a_i)$, vì $f$ bảo toàn cận trên nhỏ nhất. Vậy cận trên nhỏ nhất nằm trong ảnh.
:::

::: answer chk:aft-initial
1. Tập $\{2, 3\}$ không phải là tập đầu yếu: $1$ không là bội của $2$ cũng không là bội của $3$. Tập $\{1\}$ là tập đầu yếu, và $1$ là vật đầu.
2. Có, vì $(\mathbb{Z}/6, 1)$ là vật đầu. Tập $\{(\mathbb{Z}/2, 1), (\mathbb{Z}/3, 1)\}$ không phải là tập đầu yếu: một đồng cấu $\mathbb{Z}/2 \to \mathbb{Z}/6$ gửi $1$ đến một phần tử có cấp không quá $2$, nên không gửi đến $1$. Tương tự, không có đồng cấu $\mathbb{Z}/3 \to \mathbb{Z}/6$ nào gửi $1$ đến $1$.
3. Biểu đồ có hai vật, cả hai đều là $P$, và các mũi tên của tập $\mathcal{C}(P, P)$. Đây là một tập vì $\mathcal{C}$ nhỏ địa phương.
:::

::: answer chk:aft-general
1. Hai vật là $(\mathbb{Z}, a \mapsto 1)$ và $(\mathbb{Z}/2, a \mapsto 1)$. Phép rút gọn $\mathbb{Z} \to \mathbb{Z}/2$ gửi $1$ đến $1$, nên nó là một cấu xạ giữa chúng.
2. $(0 \downarrow G) = \{0, 1\}$, $(1 \downarrow G) = \{1\}$ và $(2 \downarrow G) = \{1\}$. Các phần tử nhỏ nhất của chúng cho $F(0) = 0$, $F(1) = 1$ và $F(2) = 1$. Quả thật $F(x) \le y$ đúng khi $x \le G(y)$.
3. Theo chứng minh của @lem:aft-comma-complete, một giới hạn trong $(X \downarrow G)$ là một giới hạn trong $\mathcal{D}$ của các vật nền, với cấu xạ từ $X$ cho bởi giới hạn của các $G(A_i)$.
:::

::: answer chk:aft-free-groups
1. Theo @prop:aft-size-bound, $\langle T \rangle$ hữu hạn hoặc vô hạn đếm được. Cả hai trường hợp đều xảy ra: $\langle 1 \rangle = \mathbb{Z}/2$ trong $\mathbb{Z}/2$, và $\langle 1 \rangle = \mathbb{Z}$ trong $\mathbb{Z}$.
2. Các cặp này lập thành một lớp thực sự: với mỗi tập $x$, nhóm $\{x\}$ có một phần tử là một trong số chúng. @thm:aft-general cần một tập, vì chứng minh của nó lấy một tích đánh chỉ số bởi tập nghiệm.
3. Một cặp sinh ra $\mathbb{Z}/2 \times \mathbb{Z}/2$ đúng khi hai giá trị của nó khác nhau và không giá trị nào bằng không. Có $3 \cdot 2 = 6$ ánh xạ như vậy.
:::

::: answer chk:aft-stone-cech
1. Cho $L$ là $[0, 1]$ với điểm $0$ được nhân đôi thành $0'$ và $0''$, trong đó các lân cận của mỗi bản sao của $0$ được lập như trong $[0, 1]$. Nó compact, nhưng $0'$ và $0''$ không tách được. Cho $f, g \colon [0, 1] \to L$ là ánh xạ đồng nhất, với $f(0) = 0'$ và $g(0) = 0''$. Bộ cân bằng của chúng là $(0, 1]$, tập này không đóng và không compact.
2. Với $D = \mathbb{N}$, cận là $|\beta \mathbb{N}| \le 2^{2^{\aleph_0}}$. Cận này đạt được, nhưng chứng minh điều đó cần nhiều công sức hơn.
3. Một ánh xạ liên tục $f$ từ không gian Sierpiński đến một không gian Hausdorff là ánh xạ hằng. Mỗi tập mở chứa $f(0)$ có nghịch ảnh là một tập mở chứa $0$, và tập duy nhất như vậy là toàn bộ không gian. Vậy mỗi tập mở chứa $f(0)$ cũng chứa $f(1)$, và $f(1) = f(0)$, vì một không gian Hausdorff là $T_1$. Vậy $\beta X$ là một điểm.
:::

::: answer chk:aft-special
1. Các nhóm con của $\mathbb{Z}/6$ là $0$, $\langle 3 \rangle$, $\langle 2 \rangle$ và $\mathbb{Z}/6$, nên có $4$ vật con.
2. Không. Mỗi đồng cấu $\mathbb{Z}/2 \to \mathbb{Z}$ đều bằng không, vì $\mathbb{Z}$ không có phần tử cấp $2$. Vậy không có $h \colon \mathbb{Z}/2 \to \mathbb{Z}$ nào tách ánh xạ đồng nhất khỏi ánh xạ không.
3. Vì $\mathcal{A}$ lũy thừa tốt, tập chỉ số $I$ là một tập. Biểu đồ có các vật $A_i$ và $P$ cùng các mũi tên $m_i$, nên nó được đánh chỉ số bởi một phạm trù nhỏ.
:::

::: answer chk:aft-representable
1. Nhóm $\mathbb{Z}/2$, với phần tử phổ dụng $1$: một đồng cấu $\mathbb{Z}/2 \to G$ là một phần tử $a$ với $a^2 = 1$.
2. Có. Một ánh xạ $\{0, 1\} \to X$ là một cặp điểm, nên $X \times X \cong \mathsf{Set}(\{0, 1\}, X)$, tự nhiên theo $X$. Tập $\{0, 1\}$ biểu diễn nó, và nó bảo toàn giới hạn theo @thm:lim-hom-preserves.
3. Nó không bảo toàn tích. Trong $\mathbb{Z}/2 \times \mathbb{Z}/2$, phần tử $(1, 0)$ có cấp $2$, nhưng nó không phải là một cặp phần tử cấp $2$.
:::

## Bài tập

::: solution exr:aft-grp-weakly-initial
Cho $f \colon \{a\} \to H$ với $f(a) = h$. Nhóm con $\langle h \rangle$ là cyclic, nên có một đẳng cấu $\varphi$ từ $\mathbb{Z}/n$ hoặc từ $\mathbb{Z}$ lên $\langle h \rangle$ với $\varphi(1) = h$. Khi đó $f$ phân tích thành $a \mapsto 1$ theo sau bởi $\varphi$ và phép bao hàm vào $H$. Các cặp này lập thành một tập đếm được, nên chúng là một tập nghiệm. Cặp $(\mathbb{Z}, 1)$ là vật đầu: với mỗi $(H, h)$, đồng cấu $k \mapsto h^k$ là đồng cấu duy nhất với $1 \mapsto h$.
:::

::: solution exr:aft-subobjects-count
Các vật con của $\mathbb{Z}/12$ là các nhóm con của nó. Một nhóm cyclic có đúng một nhóm con cho mỗi ước của cấp của nó, nên có $6$ vật con: các nhóm con có cấp $1, 2, 3, 4, 6, 12$.

Với không gian thô $X$ có $2$ điểm, một vật con là một tập con $A$ cùng một tôpô chứa tôpô con, tôpô con ở đây là tôpô thô. Tập rỗng có $1$ tôpô, mỗi tập trong $2$ tập một điểm có $1$, và bản thân $X$ có $4$: tôpô thô, tôpô rời rạc và hai tôpô Sierpiński. Vậy có $7$ vật con.
:::

::: solution exr:aft-interval-coseparator
Cho $h(z) = (1 + \operatorname{Re} z)/2$. Khi đó $h(1) = 1$ và $h(i) = 1/2$. Với phần thứ hai, cho $f, g \colon \{\ast\} \to [0, 1]$ nhận các giá trị $0$ và $1$. Mỗi ánh xạ liên tục $h \colon [0, 1] \to \{0, 1\}$ là ánh xạ hằng, vì $[0, 1]$ liên thông. Vậy $h \circ f = h \circ g$, và $\{0, 1\}$ không phải là một vật đối tách.
:::

::: solution exr:aft-complete-lattice
Ánh xạ $G$ bảo toàn các cận dưới lớn nhất: $G(A \cap B) = 1$ đúng khi $0 \in A$ và $0 \in B$, và cận dưới lớn nhất rỗng $\{0, 1\}$ được gửi đến $1$, phần tử lớn nhất của $P$. Liên hợp trái của nó là $F(0) = \varnothing$ và $F(1) = \{0\}$, các tập nhỏ nhất trong các phạm trù dấu phẩy: $\{0\} \subseteq A$ đúng khi $1 \le G(A)$.

Ánh xạ $G'$ không bảo toàn chúng: $G'(\{0\} \cap \{1\}) = G'(\varnothing) = 0$, nhưng $G'(\{0\}) = G'(\{1\}) = 1$. Trong @alg:aft-poset tại $x = 1$, phạm trù dấu phẩy là tập các tập con khác rỗng. Cận dưới lớn nhất của nó là $\varnothing$, và bước 4 dừng vì $1 \not\le G'(\varnothing)$.
:::

::: solution exr:aft-initial-limit
Một nón $(L, p)$ trên $1_{\mathcal{C}}$ có một cạnh $p_X \colon L \to X$ cho mỗi $X$, với $f \circ p_Y = p_X$ cho mỗi $f \colon Y \to X$.

Cho $I$ là vật đầu, và cho $p_X$ là cấu xạ duy nhất $I \to X$. Điều kiện nón đúng nhờ tính duy nhất. Cho $(T, t)$ là một nón. Điều kiện nón cho $p_X \colon I \to X$ cho ta $p_X \circ t_I = t_X$, nên $t_I$ là một cấu xạ giữa các nón. Nếu $u \colon T \to I$ là một cấu xạ khác như vậy, thì $u = p_I \circ u = t_I$, vì $p_I = 1_I$. Vậy $(I, p)$ là một giới hạn.

Ngược lại, cho $(L, p)$ là một giới hạn. Điều kiện nón cho $f = p_X \colon L \to X$ cho ta $p_X \circ p_L = p_X$ với mọi $X$. Vậy $p_L$ và $1_L$ đều là cấu xạ giữa các nón từ $(L, p)$ đến chính nó, và $p_L = 1_L$. Bây giờ cho $f \colon L \to X$ là một cấu xạ bất kỳ. Điều kiện nón cho $f = f \circ p_L = p_X$. Vậy $p_X$ là cấu xạ duy nhất $L \to X$, và $L$ là vật đầu.
:::

::: solution exr:aft-free-ring
Cho $\kappa = \max(|T|, \aleph_0)$. Mỗi phần tử của vành con sinh bởi $T$ là một tổng hữu hạn các số hạng $\pm t_1 \cdots t_n$ với $t_i \in T$. Như trong @prop:aft-size-bound, có nhiều nhất $\kappa$ số hạng như vậy và nhiều nhất $\kappa$ tổng hữu hạn của chúng, theo @thm:crd-hessenberg và @thm:crd-union-bound.

Phạm trù $\mathsf{CRing}$ đầy đủ: tích được lấy theo từng tọa độ, và bộ cân bằng của $f, g \colon R \to R'$ là vành con $\{ r : f(r) = g(r) \}$. Hàm tử quên bảo toàn các tích và bộ cân bằng này, nên bảo toàn mọi giới hạn. Một ánh xạ $S \to R$ phân tích qua vành con sinh bởi ảnh của nó, và các vành trên các tập con của một tập có cỡ $\max(|S|, \aleph_0)$ cho một tập nghiệm. Vậy hàm tử quên có một liên hợp trái. Nó gửi $S$ đến vành đa thức $\mathbb{Z}[S]$, vành này có cùng tính chất phổ dụng, theo @thm:adj-unique.
:::

::: solution exr:aft-monoid-complete
Một tích của các bản sao của vật $\ast$ đánh chỉ số bởi một tập $I$ là một tập cấu xạ $M$ với các phép chiếu $p_i$, $i \in I$, sao cho $m \mapsto (p_i \circ m)_i$ là một song ánh $M \to M^I$. Với $M$ hữu hạn có $|M| \ge 2$ và $|I| = 2$, điều này sẽ cho $|M| = |M|^2$, điều không thể xảy ra. Với $M$ vô hạn và $|I| = |M|$, nó sẽ cho $|M| = |M|^{|M|} \ge 2^{|M|}$, mâu thuẫn với @thm:cantor-power-set. Trong cả hai trường hợp, $M$ không đầy đủ, như @thm:aft-freyd-preorder dự đoán, vì $M$ nhỏ và không phải là một tiền thứ tự.
:::

::: solution exr:aft-ab-solution-set
Một cặp nào đó trong $\Sigma$ là một bản sao $(H_0, f_0)$ của $(\mathbb{Z}, a \mapsto 1)$, với các phần tử của $\mathbb{Z}$ được chuyển vào $\mathbb{N}$ bằng một song ánh. Thành phần của $p(a)$ tại $(H_0, f_0)$ có cấp vô hạn. Vậy $p(a)$ có cấp vô hạn, và $n \mapsto n \, p(a)$ là một đẳng cấu $\mathbb{Z} \to \langle p(a) \rangle$. Điều này phù hợp với @thm:adj-unique, vì $(\mathbb{Z}, 1)$ là nhóm abel tự do trên một phần tử.
:::

::: solution exr:aft-chaus-epi
Giả sử $f$ không toàn ánh, và cho $y \in L \setminus f(K)$. Tập $f(K)$ compact, nên nó đóng (@thm:tcpt-compact-closed). Vì $L$ chuẩn tắc, bổ đề Urysohn cho $h \colon L \to [0, 1]$ với $h = 0$ trên $f(K)$ và $h(y) = 1$. Cho $k$ là ánh xạ hằng $0$. Khi đó $h \circ f = k \circ f$, nhưng $h \ne k$, mâu thuẫn.
:::

::: solution exr:aft-commuting-pairs
Quan hệ $ab = ba$ đúng trong một tích hoặc một nhóm con đúng khi nó đúng trong mỗi nhân tử hoặc trong toàn bộ nhóm. Vậy $H$ bảo toàn tích và bộ cân bằng, nên bảo toàn mọi giới hạn. Một cặp $(a, b)$ nằm trong nhóm con đếm được $\langle a, b \rangle$, nên các cặp giao hoán trong các nhóm trên các tập con của $\mathbb{N}$ cho tập của @thm:aft-representable. Vậy $H$ biểu diễn được. Nhóm biểu diễn là $\mathbb{Z}^2$ với phần tử phổ dụng $(e_1, e_2)$: với $a$ và $b$ giao hoán, ánh xạ $(m, n) \mapsto a^m b^n$ là đồng cấu duy nhất với $e_1 \mapsto a$ và $e_2 \mapsto b$.
:::

::: solution exr:aft-weakly-terminal
Một tập $W$ là tập cuối yếu trong $\mathcal{C}$ khi nó là tập đầu yếu trong $\mathcal{C}^{\mathrm{op}}$, và $\mathcal{C}$ đối đầy đủ khi $\mathcal{C}^{\mathrm{op}}$ đầy đủ. Vậy @thm:aft-initial cho $\mathcal{C}^{\mathrm{op}}$ cho phát biểu đối ngẫu. Đối ngẫu của @thm:aft-general phát biểu như sau: cho $\mathcal{C}$ đối đầy đủ và $F \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử. Khi đó $F$ có một liên hợp phải đúng khi $F$ bảo toàn đối giới hạn và mỗi vật $Y$ của $\mathcal{D}$ có một tập các cấu xạ $g_i \colon F(A_i) \to Y$ mà mỗi $g \colon F(X) \to Y$ phân tích qua dưới dạng $g = g_i \circ F(h)$.

Với $U \colon \mathsf{Top} \to \mathsf{Set}$, $\mathsf{Top}$ đối đầy đủ và $U$ bảo toàn đối giới hạn, theo @thm:lim-top. Cho $g \colon U(X) \to S$. Trang bị cho $g(X)$ tôpô cuối của $g$. Khi đó $g$ là một ánh xạ liên tục $X \to g(X)$ theo sau bởi phép bao hàm $g(X) \to S$. Vậy các không gian trên các tập con của $S$, cùng với các phép bao hàm của chúng, lập thành tập nghiệm đối ngẫu. Liên hợp phải gửi $S$ đến $S$ với tôpô thô, vì mỗi ánh xạ vào một không gian thô đều liên tục.
:::

::: solution exr:aft-small-cocomplete
Nếu $\mathcal{C}$ nhỏ và đối đầy đủ, thì $\mathcal{C}^{\mathrm{op}}$ nhỏ và đầy đủ, nên là một tiền thứ tự theo @thm:aft-freyd-preorder. Khi đó $\mathcal{C}$ là một tiền thứ tự.

Một phạm trù nhỏ đầy đủ hoặc đối đầy đủ là một tiền thứ tự. Trong một tiền thứ tự, giới hạn là cận dưới lớn nhất và đối giới hạn là cận trên nhỏ nhất. Nếu mỗi tập con có một cận dưới lớn nhất, thì cận dưới lớn nhất của các cận trên của $S$ là một cận trên nhỏ nhất của $S$, và ngược lại. Vậy đầy đủ và đối đầy đủ trùng nhau. Đồng nhất các vật đẳng cấu để được một tập sắp thứ tự bộ phận tương đương, tập này là một dàn đầy đủ theo @prop:lim-complete-lattice.
:::

::: solution exr:aft-haus-reflective
Một tích của các không gian Hausdorff là Hausdorff, như trong chứng minh của @prop:aft-compact-complete, và một không gian con của một không gian Hausdorff là Hausdorff. Vậy các tích và các bộ cân bằng trong $\mathsf{Top}$ của các không gian Hausdorff nằm trong $\mathsf{Haus}$. Theo @thm:lim-products-equalizers, $\mathsf{Haus}$ đầy đủ, và phép bao hàm bảo toàn giới hạn. Một ánh xạ $f \colon X \to Y$ vào một không gian Hausdorff phân tích qua $f(X)$ với tôpô con, một không gian Hausdorff có nhiều nhất $|X|$ điểm. Vậy các không gian Hausdorff trên các tập con của $X$ cho một tập nghiệm, và @thm:aft-general áp dụng được.

Với đường thẳng $L$ có hai gốc $0'$ và $0''$, cho $q \colon L \to \mathbb{R}$ đồng nhất chúng. Cho $f \colon L \to Y$ với $Y$ Hausdorff. Dãy $1/n$ hội tụ về cả $0'$ lẫn $0''$, nên $f(1/n)$ hội tụ về $f(0')$ và về $f(0'')$. Giới hạn là duy nhất trong một không gian Hausdorff, nên $f(0') = f(0'')$, và $f = \bar f \circ q$ với đúng một ánh xạ $\bar f$. Ánh xạ $q$ là một ánh xạ thương, nên $\bar f$ liên tục. Vậy phản xạ của $L$ là $\mathbb{R}$.
:::

::: solution exr:aft-ab-coseparator
Nếu $a$ có cấp $n$, gửi $a$ đến $1/n$; nếu $a$ có cấp vô hạn, gửi $a$ đến $1/2$. Điều này cho $\varphi \colon \langle a \rangle \to \mathbb{Q}/\mathbb{Z}$ với $\varphi(a) \ne 0$. Xét các cặp $(B, \psi)$ gồm một nhóm con $B \supseteq \langle a \rangle$ và một mở rộng $\psi$ của $\varphi$, sắp thứ tự theo quan hệ mở rộng. Mỗi xích có hợp của nó là một cận trên, nên bổ đề Zorn cho một cặp tối đại $(B, \psi)$.

Giả sử $x \in A \setminus B$. Nếu không có bội $k x$ nào với $k \ge 1$ nằm trong $B$, ta mở rộng $\psi$ bằng $\psi(b + kx) = \psi(b)$. Nếu ngược lại, cho $n \ge 1$ là số nhỏ nhất với $n x \in B$, chọn $c$ với $n c = \psi(n x)$, và đặt $\psi(b + kx) = \psi(b) + k c$. Nếu $b + kx = b' + k'x$, thì $(k - k') x \in B$, nên $n$ chia hết $k - k'$. Khi đó $\psi(b' - b) = \psi((k - k') x) = ((k - k')/n) \, n c = (k - k') c$, nên phép mở rộng được xác định tốt. Cả hai trường hợp đều mâu thuẫn với tính tối đại, nên $B = A$.

Bây giờ cho $f \ne g \colon X \to A$, với $a = f(y) - g(y) \ne 0$. Mở rộng $\psi$ của $\varphi$ thỏa mãn $\psi(f(y)) - \psi(g(y)) = \psi(a) \ne 0$. Vậy $\mathbb{Q}/\mathbb{Z}$ là một vật đối tách. Phạm trù $\mathsf{Ab}$ đầy đủ, nó lũy thừa tốt vì các vật con của nó là các nhóm con, và hàm tử quên của nó bảo toàn giới hạn. Vậy @thm:aft-special cho một liên hợp trái.
:::

::: solution exr:aft-cocomplete
Các giới hạn của $\mathcal{A}^J$ được tính tại từng vật của $J$, vì một nón trên một biểu đồ các hàm tử là một họ các nón, mỗi nón tại một $j$. Vậy $\mathcal{A}^J$ đầy đủ. Vì $\Delta(L)(j) = L$ với mỗi $j$, $\Delta$ gửi một giới hạn đến một họ các giới hạn, nên nó bảo toàn giới hạn. Theo @thm:aft-special, $\Delta$ có một liên hợp trái $\operatorname{colim}$. Song ánh $\mathcal{A}(\operatorname{colim} D, X) \cong \mathcal{A}^J(D, \Delta X)$ nói rằng $\operatorname{colim} D$ là một đối giới hạn của $D$. Vậy $\mathcal{A}$ đối đầy đủ.

Trong $\mathsf{CHaus}$, với vật đối tách $[0, 1]$, mọi đối giới hạn đều tồn tại. Một đối tích của các điểm đánh chỉ số bởi một tập $I$ là một vật $K$ với $\mathsf{CHaus}(K, Y) \cong Y^I$. Các ánh xạ $I \to Y$ là các ánh xạ liên tục từ không gian rời rạc $I$, nên $K = \beta I$. Với $I$ vô hạn, đây không phải là đối tích $I$ trong $\mathsf{Top}$, đối tích này không compact.
:::

::: solution exr:aft-regular-open
Cho $C_n = \{x : x_n = 1\}$. Một tập mở cơ sở cố định hữu hạn tọa độ, nên nó là một giao hữu hạn của các tập $C_n$ và phần bù của chúng. Mỗi tập này vừa đóng vừa mở, nên là tập mở chính quy. Trong $\operatorname{RO}(C)$, cận dưới lớn nhất của hai tập mở chính quy là giao của chúng, và phần bù của một tập vừa đóng vừa mở là phần bù tập hợp của nó. Vậy mỗi tập mở cơ sở nằm trong đại số con đầy đủ sinh bởi các $C_n$. Một tập mở chính quy $V$ là hợp của các tập mở cơ sở nằm trong nó, nên nó là cận trên nhỏ nhất của chúng, tức là phần trong của bao đóng của hợp này. Vậy các $C_n$ là một hệ sinh.

Chỉ có đếm được tập mở cơ sở, và mỗi tập mở chính quy được xác định bởi các tập mở cơ sở nằm trong nó. Vậy $|\operatorname{RO}(C)| \le 2^{\aleph_0}$. Với cận kia, cho $D_n$ là tập mở cơ sở gồm các $x$ với $x_0 = \dots = x_{n-1} = 0$ và $x_n = 1$. Các tập này vừa đóng vừa mở và rời nhau từng đôi. Với $A \subseteq \mathbb{N}$, cho $V_A$ là cận trên nhỏ nhất của các $D_n$ với $n \in A$. Vì $D_m$ vừa đóng vừa mở và rời với các $D_n$ khác, $V_A \cap D_m$ là $D_m$ khi $m \in A$ và là tập rỗng trong trường hợp ngược lại. Vậy $A \mapsto V_A$ là đơn ánh, và $|\operatorname{RO}(C)| = 2^{\aleph_0}$.

Một đại số Boole đầy đủ tự do trên $\mathbb{N}$ sẽ có một ánh xạ lên $\operatorname{RO}(C)$, như trong @sec:aft-question, nên nó sẽ có ít nhất $2^{\aleph_0}$ phần tử. Điều này không phải là mâu thuẫn. @thm:aft-gaifman-hales cho các đại số Boole đầy đủ có hệ sinh đếm được với mọi cỡ, và một đại số tự do sẽ có ánh xạ lên tất cả chúng.
:::

::: solution exr:aft-compute
1. Các ước là $1, 2, 3, 4, 6, 12$ cho $Q$ và $1, 2, 3, 6$ cho $P$. Ánh xạ là $G = (1, 2, 3, 2, 6, 6)$. Cận dưới lớn nhất theo quan hệ chia hết là ước chung lớn nhất, và $\gcd(\gcd(a, b), 6) = \gcd(\gcd(a, 6), \gcd(b, 6))$. Cận dưới lớn nhất rỗng $12$ được gửi đến $6$, phần tử lớn nhất của $P$. Vậy `PreservesMeets` trả về true. Các chương trình lưu các phần tử của một tập sắp thứ tự bộ phận bằng các chỉ số $0, 1, \dots$ của chúng trong danh sách này, nên chúng lưu $G$ dưới dạng $(0, 1, 2, 1, 3, 3)$.
2. Với $x \mid 6$, $x$ chia hết $\gcd(y, 6)$ đúng khi $x$ chia hết $y$. Vậy phạm trù dấu phẩy của $x$ là tập các bội của $x$ trong $Q$, và cận dưới lớn nhất của nó là $x$. Do đó $F(x) = x$, phép bao hàm của $P$ vào $Q$. Theo các chỉ số của các chương trình, cả `LeftAdjoint` lẫn `galois.LeftAdjoint` đều trả về $(0, 1, 2, 4)$.
3. Danh sách thứ nhất có $17$ nhóm con cyclic của $S_4$: nhóm tầm thường, $9$ nhóm cấp $2$, $4$ nhóm cấp $3$ và $3$ nhóm cấp $4$. Danh sách thứ hai có toàn bộ $30$ nhóm con của $S_4$, vì mỗi nhóm con đều sinh bởi hai phần tử. Trong $576$ ánh xạ, có $216$ ánh xạ sinh ra $S_4$.
:::

::: solution exr:aft-lean
Phát biểu thứ nhất là định lý hàm tử liên hợp tổng quát. Phát biểu thứ hai là điều ngược lại của nó, lấy đơn vị làm một tập nghiệm có một phần tử:

```lean
import Mathlib.CategoryTheory.Adjunction.AdjointFunctorTheorems
open CategoryTheory Limits

universe v u u'

example {C : Type u} [Category.{v} C] {D : Type u'} [Category.{v} D]
    [HasLimits D] (G : D ⥤ C) [PreservesLimits G]
    (hG : SolutionSetCondition.{v} G) : G.IsRightAdjoint :=
  isRightAdjoint_of_preservesLimits_of_solutionSetCondition G hG

example {C : Type u} [Category.{v} C] {D : Type u'} [Category.{v} D]
    (G : D ⥤ C) [G.IsRightAdjoint] : SolutionSetCondition.{v} G :=
  solutionSetCondition_of_isRightAdjoint G
```

Định lý này còn cần `LocallySmall.{v} D`, mà Lean tìm được dưới dạng thể hiện `locallySmall_self`, vì các cấu xạ của `D` nằm trong `Type v`.
:::
