---
title: "Thương của topos theo bộ lọc và các mô hình có đủ phần tử toàn cục"
source: content/F10-topos-theory/09-cohen-topos/08-cotp-filterquotient.md
source_hash: "41b9fc85"
translator: agent
reviewed_by: ""
---

Topos Cohen và topos làm sụp không có đủ phần tử toàn cục: các tập giá trị chân lý $\operatorname{Sub}(1)$ của chúng có nhiều phần tử. Một mô hình của lý thuyết tập hợp theo nghĩa của Chương 5 phải là một mô hình của ETCS (@def:etop-etcs), với $\operatorname{Sub}(1) = \{0, 1\}$. Bây giờ ta thu nhỏ một topos theo một siêu lọc các giá trị chân lý. Một giá trị chân lý thuộc siêu lọc trở thành đúng, và một giá trị chân lý nằm ngoài nó trở thành sai.

## Phép dựng

Gọi $\mathcal{E}$ là một topos. Với $U \in \operatorname{Sub}(1)$ và một vật $X$, phép chiếu $U \times X \to X$ là một đơn cấu, và ta viết $U_X$ cho vật con này của $X$. Mỗi ánh xạ vào $U$ là duy nhất, nên các ánh xạ $f \colon U \times X \to Y$ có thể được hạn chế xuống $W \times X$ với $W \le U$ theo đúng một cách. Một bộ lọc của đại số Heyting $\operatorname{Sub}(1)$ được định nghĩa như trong @def:bool-filter.

::: definition def:cotp-filterquotient (Thương của topos theo bộ lọc) {lean="none: chương này không có liên kết với Lean"}
Gọi $\mathcal{F}$ là một bộ lọc của $\operatorname{Sub}(1)$ trong một topos $\mathcal{E}$. Với các vật $X$ và $Y$, gọi $\operatorname{Hom}_{\mathcal{F}}(X, Y)$ là tập các lớp $[U, f]$ của các cặp với $U \in \mathcal{F}$ và $f \colon U \times X \to Y$. Ở đây $[U, f] = [V, g]$ nếu $f$ và $g$ trùng nhau trên $W \times X$ với một $W \in \mathcal{F}$ nào đó thỏa $W \le U \wedge V$. Hợp thành của $[U, f] \colon X \to Y$ và $[V, g] \colon Y \to Z$ là $[U \wedge V, h]$ với $h(w, x) = g(w, f(w, x))$. Phạm trù $\mathcal{E}_{\mathcal{F}}$ có các vật của $\mathcal{E}$ và các ánh xạ này là **thương của topos theo bộ lọc** (filterquotient) của $\mathcal{E}$ theo $\mathcal{F}$. Hàm tử $\Phi \colon \mathcal{E} \to \mathcal{E}_{\mathcal{F}}$ là đồng nhất trên các vật và gửi $f \colon X \to Y$ tới $[1, f \pi_2]$.
:::

Ta viết các ánh xạ bằng các biến, như trong $h(w, x)$; mỗi công thức như vậy là một hợp thành của các phép chiếu, các phép ghép cặp và các ánh xạ đã cho. Bộ lọc $\mathcal{F}$, sắp thứ tự theo $\supseteq$, là một tập sắp thứ tự bộ phận định hướng, vì nó đóng với các phép giao. Theo @prop:lim-filtered-set, $\operatorname{Hom}_{\mathcal{F}}(X, Y)$ là đối giới hạn của các tập $\operatorname{Hom}(U \times X, Y)$ theo $U \in \mathcal{F}$, với các phép hạn chế làm các ánh xạ chuyển tiếp.

::: theorem thm:cotp-filterquotient (Thương của topos theo bộ lọc là một topos) {lean="none: chương này không có liên kết với Lean"}
Gọi $\mathcal{F}$ là một bộ lọc của $\operatorname{Sub}(1)$ trong một topos $\mathcal{E}$.

1. $\mathcal{E}_{\mathcal{F}}$ là một phạm trù và $\Phi$ là một hàm tử.
2. Với $U \in \mathcal{F}$, ánh xạ $\Phi(U_X \rightarrowtail X)$ là một đẳng cấu. Vậy mỗi ánh xạ của $\mathcal{E}_{\mathcal{F}}$ là $\Phi(f)$ hợp thành với một đẳng cấu.
3. $\mathcal{E}_{\mathcal{F}}$ có các giới hạn hữu hạn, và $\Phi$ bảo toàn chúng.
4. $\mathcal{E}_{\mathcal{F}}$ là một topos và $\Phi$ là hàm tử logic. Các vật con của $X$ trong nó là các lớp của $\operatorname{Sub}(X)$ theo quan hệ $A \sim A'$ nếu $A \wedge W_X = A' \wedge W_X$ với một $W \in \mathcal{F}$ nào đó.
5. $\Phi$ bảo toàn các toàn cấu và các ảnh. Gọi $\phi$ là một công thức mà các ký hiệu của nó là các ánh xạ và các vật con của $\mathcal{E}$. Nghĩa của $\phi$ trong $\mathcal{E}_{\mathcal{F}}$ là lớp của nghĩa của nó trong $\mathcal{E}$. Một câu hằng đúng trong $\mathcal{E}_{\mathcal{F}}$ khi và chỉ khi nghĩa của nó trong $\mathcal{E}$ thuộc $\mathcal{F}$.
6. Nếu $\mathcal{E}$ thỏa mãn tiên đề chọn ngoại tại, thì $\mathcal{E}_{\mathcal{F}}$ cũng vậy.
:::

::: proof
*1.* Nếu $f, f'$ trùng nhau trên $W \times X$ và $g, g'$ trùng nhau trên $W' \times Y$, thì hai hợp thành trùng nhau trên $(W \wedge W') \times X$. Vậy phép hợp thành được định nghĩa tốt. Tính kết hợp đúng vì cả hai hợp thành đều là $k(w, g(w, f(w, x)))$, và $[1, \pi_2]$ là một đơn vị vì $\pi_2(w, x) = x$. Ngoài ra $\Phi(g) \Phi(f) = [1, g f \pi_2] = \Phi(g f)$.

*2.* Gọi $m \colon U \times X \to X$ là phép chiếu, và đặt $\mu = [U, 1_{U \times X}] \colon X \to U \times X$. Khi đó $\Phi(m) \mu = [U, \pi_2]$, và nó trùng với $[1, \pi_2]$ trên $U \times X$. Còn $\mu \Phi(m)$ gửi $(u, (u', x))$ tới $(u, x)$, và đó là $(u', x)$ vì $U$ là vật dưới cuối. Vậy $\mu$ là nghịch đảo của $\Phi(m)$. Với mỗi ánh xạ, $[U, f] = \Phi(f) \mu$.

*3.* Gọi $D$ là một biểu đồ hữu hạn trong $\mathcal{E}$ có giới hạn $\lim D$. Với mỗi $Z$, phép hợp thành với nón cho
$$ \operatorname{Hom}_{\mathcal{F}}(Z, \lim D) = \operatorname*{colim}_U \lim_k \operatorname{Hom}(U \times Z, D_k) \to \lim_k \operatorname*{colim}_U \operatorname{Hom}(U \times Z, D_k) , $$
và ánh xạ này là một song ánh theo @thm:lim-filtered-commute. Vậy $\Phi$ bảo toàn các giới hạn hữu hạn. Bây giờ gọi $D$ là một biểu đồ hữu hạn trong $\mathcal{E}_{\mathcal{F}}$. Lấy $W \in \mathcal{F}$ nằm dưới các $U$ của mọi mũi tên của nó và sao cho hữu hạn đẳng thức của nó đúng trên $W$. Thay mỗi vật $X$ bằng $W \times X$ và mỗi mũi tên bằng đại diện của nó trên $W$. Ta được một biểu đồ $D'$ trong $\mathcal{E}$, và phần 2 cho $D \cong \Phi(D')$. Vậy $D$ có một giới hạn.

*4.* Trước hết là các đơn cấu. Gọi $\Phi(a) \colon \Phi A \to \Phi X$ là một đơn cấu, với $a$ trong $\mathcal{E}$; theo phần 2, sai khác đẳng cấu, mỗi đơn cấu có dạng này. Cặp hạt nhân của nó là ảnh qua $\Phi$ của cặp hạt nhân $p_1, p_2 \colon K \to A$ của $a$, theo phần 3. Vậy $p_1, p_2$ trùng nhau trên $W \times K$ với một $W \in \mathcal{F}$ nào đó. Khi đó $a$ hạn chế xuống $W \times A$ có cặp hạt nhân $W \times K$ với hai phép chiếu bằng nhau, nên nó là một đơn cấu. Theo phần 2, nó cho cùng vật con như $\Phi(a)$. Vậy mỗi vật con trong $\mathcal{E}_{\mathcal{F}}$ là $\Phi(A)$ với một vật con $A$ của $X$ trong $\mathcal{E}$. Tiếp theo, $\Phi(A) \le \Phi(A')$ đúng khi và chỉ khi có một $[U, h] \colon A \to A'$ thỏa $a' h = a \pi_2$ trên $W \times A$, tức là khi $A \wedge W_X \le A'$ với một $W \in \mathcal{F}$ nào đó. Điều này cho mô tả của các vật con.

Bây giờ là các vật tập lũy thừa. Với $Z$ và $X$ ta so sánh
$$ \operatorname{Hom}_{\mathcal{F}}(Z, PX) = \operatorname*{colim}_U \operatorname{Sub}(U \times Z \times X) \quad \text{và} \quad \operatorname{Sub}(Z \times X) / {\sim} . $$
Ở đây $\operatorname{Hom}(U \times Z, PX) \cong \operatorname{Sub}(U \times Z \times X)$ gửi $\rho$ tới vật con mà nó là tên. Một vật con của $U \times Z \times X$ là một vật con của $Z \times X$, và ta gửi nó tới lớp của nó. Phép hạn chế từ $U$ xuống $W$ thay $B$ bằng $B \wedge W_{Z \times X}$, và vật con này có cùng lớp, nên ánh xạ được định nghĩa tốt. Nó là toàn ánh, khi dùng $U = 1$. Nó là đơn ánh, vì $B \sim B'$ nghĩa là $B \wedge W_{Z \times X} = B' \wedge W_{Z \times X}$, một đẳng thức trong đối giới hạn. Qua phần 2, ánh xạ này là kéo lùi của $\Phi(\in_X)$ dọc theo $[U, \rho] \times 1_X$, vì $\Phi$ bảo toàn các kéo lùi và các tên. Vậy $\Phi(PX)$ cùng với $\Phi(\in_X)$ là một vật tập lũy thừa của $X$ (@def:etop-topos), và $\Phi$ là hàm tử logic (@def:etop-logical).

*5.* Gọi $e \colon X \to Y$ là một toàn cấu của $\mathcal{E}$, và lấy $a, b \colon U \times Y \to Z$ với $[U, a] \Phi(e) = [U, b] \Phi(e)$. Khi đó $a (1 \times e)$ và $b (1 \times e)$ trùng nhau trên $W \times X$. Ánh xạ $1_W \times e$ là một toàn cấu theo phần 1 của @lem:etop-epi-stable, nên $a$ và $b$ trùng nhau trên $W \times Y$. Vậy $\Phi(e)$ là một toàn cấu. Khi đó $\Phi$ đưa phân tích của @thm:etop-image thành một toàn cấu theo sau là một đơn cấu, và theo phần 2 của @thm:etop-image điều này cho ảnh.

Theo phần 4, $\operatorname{Sub}_{\mathcal{F}}(X)$ là tập sắp thứ tự bộ phận thương của $\operatorname{Sub}(X)$ theo $\sim$. Quan hệ này tương thích với $\wedge$, $\vee$ và $\Rightarrow$: với $\Rightarrow$, dùng đẳng thức Heyting
$$ c \wedge (x \Rightarrow y) = c \wedge \bigl( (c \wedge x) \Rightarrow (c \wedge y) \bigr) . $$
Đẳng thức này đúng vì $(c \wedge x) \Rightarrow (c \wedge y) = (c \wedge x) \Rightarrow y = c \Rightarrow (x \Rightarrow y)$ và $c \wedge (c \Rightarrow z) = c \wedge z$. Vậy ánh xạ thương là một đồng cấu đại số Heyting. Nó giao hoán với các ảnh ngược, vốn là các kéo lùi, và với $\exists$, vốn là một ảnh. Với $\forall$ dọc theo $\pi \colon Z \times X \to Z$, chú ý rằng $\forall_\pi A$ là bộ cân bằng của chuyển vị $Z \to \Omega^X$ của $\chi_A$ và chuyển vị của $\top \pi_X$. Một ánh xạ $z \colon T \to Z$ phân tích qua $\forall_\pi A$ khi và chỉ khi $\pi^{-1}(\operatorname{im} z) \le A$, theo liên hợp $\pi^{-1} \dashv \forall_\pi$. Tức là khi $(z \times 1)^{-1} A$ là toàn bộ $T \times X$, theo phần 3 của @lem:etop-epi-stable. Một hàm tử logic bảo toàn $\Omega^X$, các chuyển vị và các bộ cân bằng, nên $\Phi$ giao hoán với $\forall$. Bằng quy nạp theo $\phi$, dùng @def:intl-interpretation, nghĩa trong $\mathcal{E}_{\mathcal{F}}$ là lớp của nghĩa trong $\mathcal{E}$. Một câu có nghĩa là một $U \in \operatorname{Sub}(1)$, và lớp của nó là phần tử lớn nhất khi và chỉ khi $W \le U$ với một $W \in \mathcal{F}$ nào đó, tức là khi $U \in \mathcal{F}$.

*6.* Theo phần 2, chỉ cần tìm một nghịch đảo phải cho một toàn cấu $\Phi(e)$ với $e \colon X \to Y$ trong $\mathcal{E}$. Theo phần 5, $\Phi(\operatorname{im} e)$ là ảnh của $\Phi(e)$, và ảnh này là toàn bộ $Y$. Vậy $W_Y \le \operatorname{im} e$ với một $W \in \mathcal{F}$ nào đó. Ánh xạ $1_W \times e \colon W \times X \to W \times Y$ là kéo lùi của toàn cấu $X \to \operatorname{im} e$ dọc theo $W_Y \rightarrowtail \operatorname{im} e$, nên nó là một toàn cấu và có một nghịch đảo phải $t$. Theo phần 2, $\Phi(1_W \times e)$ và $\Phi(e)$ sai khác nhau các đẳng cấu, nên $\Phi(t)$ cho một nghịch đảo phải của $\Phi(e)$.
:::

Một giá trị chân lý $U \in \mathcal{F}$ trở thành đúng trong $\mathcal{E}_{\mathcal{F}}$, và các giá trị chân lý của $\mathcal{E}_{\mathcal{F}}$ là các lớp $\operatorname{Sub}(1) / \mathcal{F}$. @fig:cotp-quotient cho thấy trường hợp đáng chú ý nhỏ nhất.

::: figure fig:cotp-quotient {fig=f10-cotp-quotient width=0.7}
Các giá trị chân lý của $\mathsf{Set}^{\{1, 2, 3\}}$ tạo thành hình lập phương của các tập con của $\{1, 2, 3\}$. Siêu lọc $\mathcal{F}$ gồm các tập chứa $1$ là mặt có bốn chấm tô đặc, ở phía trên bên trái. Hai giá trị chân lý thuộc cùng một lớp khi chúng trùng nhau bên trong một phần tử của $\mathcal{F}$. Có hai lớp: $\mathcal{F}$, lớp của phần tử lớn nhất, và phần bù của nó, lớp của phần tử nhỏ nhất. Thương là $\{0, 1\}$, và $\mathcal{E}_{\mathcal{F}}$ tương đương với $\mathsf{Set}$ qua tọa độ thứ nhất.
:::

## Các siêu lọc cho các mô hình của ETCS

::: theorem thm:cotp-well-pointed (Các thương có đủ phần tử toàn cục) {lean="none: chương này không có liên kết với Lean"}
Gọi $\mathcal{E}$ là một topos có vật số tự nhiên và thỏa mãn tiên đề chọn ngoại tại, và gọi $\mathcal{F}$ là một siêu lọc của $\operatorname{Sub}(1)$. Khi đó $\mathcal{E}_{\mathcal{F}}$ thỏa mãn bốn điều kiện của @def:etop-etcs.
:::

::: proof
Theo @thm:intl-diaconescu, $\mathcal{E}$ là Boole, nên $\operatorname{Sub}(1)$ là một đại số Boole và @def:bool-ultrafilter áp dụng được.

*Không suy biến.* $\operatorname{Hom}_{\mathcal{F}}(0, Y)$ có một phần tử, vì $U \times 0 \cong 0$ trong một phạm trù đóng Descartes. Vậy $0$ là vật đầu trong $\mathcal{E}_{\mathcal{F}}$. Nếu ở đó $0 \cong 1$, thì vật con $\Phi(0 \rightarrowtail 1)$ là phần tử lớn nhất của $\operatorname{Sub}_{\mathcal{F}}(1)$, và $0 \in \mathcal{F}$ theo phần 5 của @thm:cotp-filterquotient. Nhưng một siêu lọc là thực sự.

*Vật $1$ là vật sinh.* Theo phần 2 của @thm:cotp-filterquotient, có thể lấy hai ánh xạ khác nhau của $\mathcal{E}_{\mathcal{F}}$ dưới dạng $\Phi(f) \neq \Phi(g)$ với $f, g \colon X \to Y$. Gọi $E \rightarrowtail X$ là bộ cân bằng của chúng, $C = \neg E$, và $V \in \operatorname{Sub}(1)$ là ảnh của $C \to 1$. Nếu $V \notin \mathcal{F}$, thì $\neg V \in \mathcal{F}$ theo @prop:bool-ultrafilter-char. Vì $C \le V_X$, ta có $(\neg V)_X \le E$, nên $f$ và $g$ trùng nhau trên $(\neg V) \times X$, và $\Phi(f) = \Phi(g)$. Vậy $V \in \mathcal{F}$. Tiên đề chọn cho một nghịch đảo phải $t \colon V \to C$ của toàn cấu $C \to V$, và $x = [V, c t]$ là một phần tử toàn cục, với $c \colon C \rightarrowtail X$. Nếu $\Phi(f) x = \Phi(g) x$, thì $c t$ hạn chế xuống một $W \in \mathcal{F}$ nào đó phân tích qua $E$ và qua $C$, nên qua $E \wedge C = 0$. Khi đó $W \le 0$ trong $\operatorname{Sub}(1)$, và $0 \in \mathcal{F}$, điều này sai.

*Các số tự nhiên.* Gọi $(N, 0, s)$ là vật số tự nhiên của $\mathcal{E}$. Trong $\mathcal{E}_{\mathcal{F}}$, lấy $x = [U, x'] \colon 1 \to X$ và $f = [U, f'] \colon X \to X$, với cùng một $U$ cho cả hai. Áp dụng @prop:etop-recursion với $A = U$, $g = x'$ và ánh xạ $(y, u) \mapsto f'(u, y)$. Ta được $h$ với $h(0, u) = x'(u)$ và $h(s n, u) = f'(u, h(n, u))$. Đặt $k = [U, (u, n) \mapsto h(n, u)]$. Khi đó $k \Phi(0) = x$ và $k \Phi(s) = f k$. Nếu $k'$ cũng có cả hai tính chất, thì cả hai đẳng thức đúng với $k'$ trên một $W \in \mathcal{F}$ nào đó. Theo tính duy nhất trong @prop:etop-recursion với $A = W$, $k$ và $k'$ trùng nhau trên $W \times N$. Vậy $\Phi(N)$ là một vật số tự nhiên.

*Tiên đề chọn.* Đây là phần 6 của @thm:cotp-filterquotient.
:::

Theo @prop:etop-well-pointed, $\mathcal{E}_{\mathcal{F}}$ là Boole và các phần tử toàn cục của nó quyết định đẳng thức. Mô hình vẫn có thể kỳ lạ, như ví dụ sau cho thấy.

::: example ex:cotp-ultrapower (Siêu lũy thừa)
Đặt $\mathcal{E} = \mathsf{Set}^{\mathbb{N}}$, các dãy tập hợp. Khi đó $\operatorname{Sub}(1) = \mathcal{P}(\mathbb{N})$, và vật dưới cuối $U$ có giá trị $1$ tại $n \in U$ và $\varnothing$ ở các chỗ khác. Lấy một siêu lọc $\mathcal{F}$ chứa các tập đối hữu hạn, theo @thm:bool-ultrafilter-lemma. Một ánh xạ $U \to X$ là một họ $(x_n)_{n \in U}$ với $x_n \in X_n$. Vậy các phần tử toàn cục của $X$ trong $\mathcal{E}_{\mathcal{F}}$ là các họ $(x_n)$, với hai họ bằng nhau khi chúng trùng nhau trên một phần tử của $\mathcal{F}$. Đây là siêu tích của các tập $X_n$. Vật số tự nhiên của $\mathcal{E}$ là dãy hằng $\mathbb{N}$, nên các phần tử toàn cục của $\Phi(N)$ tạo thành siêu lũy thừa $\mathbb{N}^{\mathbb{N}} / \mathcal{F}$. Lớp của $(n)_{n}$ trùng với hạng thức số $s^k 0$ chỉ tại $n = k$, nên nó không là hạng thức số nào trong số đó. Topos $\mathcal{E}$ thỏa mãn tiên đề chọn, từng tọa độ một, nên $\mathcal{E}_{\mathcal{F}}$ là một mô hình của ETCS theo @thm:cotp-well-pointed.
:::

::: example ex:cotp-new-set (Một tập mới và một số mới)
Gọi $\mathcal{E}$ là topos Cohen của $B$, gọi $\mathcal{F}$ là một siêu lọc của $\operatorname{Sub}(1)$, và cố định $b \in B$. Tập $\gamma = g(\hat{b})$ có một lớp trong $\mathcal{E}_{\mathcal{F}}$, là một phần tử toàn cục của vật tập lũy thừa của $\Phi(\hat{\mathbb{N}})$. Theo phần 3 của @thm:cotp-generic, nghĩa của $\gamma = j(\hat{A})$ là $0$ với mỗi $A \subseteq \mathbb{N}$. Vậy $\gamma$ cũng khác mỗi tập cũ trong $\mathcal{E}_{\mathcal{F}}$, theo phần 5 của @thm:cotp-filterquotient.

Nhìn từ bên ngoài, có một tập cũ rất gần với $\gamma$. Đặt $A = \{ n : U_{b, n} \in \mathcal{F} \}$. Giá trị chân lý của $\hat{n} \in \gamma$ là $U_{b, n}$, nên với mỗi $n \in \mathbb{N}$, mô hình nói $\hat{n} \in \gamma$ khi và chỉ khi nó nói $\hat{n} \in j(\hat{A})$. Nhưng $\gamma$ và $j(\hat{A})$ khác nhau, và $\mathcal{E}_{\mathcal{F}}$ có đủ phần tử toàn cục theo @thm:cotp-choice và @thm:cotp-well-pointed. Vậy có một phần tử toàn cục $x$ của $\Phi(\hat{\mathbb{N}})$ thuộc đúng một trong hai tập đó, và $x$ không là $\hat{n}$ nào. Mô hình có các số mà không hạng thức số nào gọi tên, như trong @ex:cotp-ultrapower.
:::

Phép dựng của mục này giữ lại mỗi câu có nghĩa thuộc $\mathcal{F}$. Với một câu hằng đúng trong $\mathcal{E}$, nghĩa của câu là $1$, và $1$ thuộc mọi bộ lọc.

::: check chk:cotp-filterquotient
Đặt $\mathcal{F} = \{1\}$. Hãy mô tả $\mathcal{E}_{\mathcal{F}}$ và $\Phi$. Sau đó đặt $\mathcal{F} = \operatorname{Sub}(1)$, và mô tả $\mathcal{E}_{\mathcal{F}}$.
:::
