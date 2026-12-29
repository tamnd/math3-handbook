---
title: "Lời giải"
source: content/F10-topos-theory/05-elementary-toposes/solutions.md
source_hash: "a59738bc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:etop-axioms
1. $\chi(1) = \chi(3) = \bot$ và $\chi(2) = \chi(4) = \top$. Tên là $\rho(a) = \{1, 2\}$ và $\rho(b) = \varnothing$.
2. $\aleph_1$ không phải là một bản số giới hạn mạnh, vì $2^{\aleph_0} \geq \aleph_1$. Vật tập lũy thừa của $\mathbb{N}$ không tồn tại. Một vật tập lũy thừa $P$ sẽ là một tập đếm được, nên chỉ có đếm được ánh xạ $1 \to P$. Các ánh xạ này là tên của các vật con của $1 \times \mathbb{N}$. Các đơn cấu là đơn ánh, nên các vật con này là các tập con của $\mathbb{N}$, và số tập con ấy là không đếm được.
3. Đồ thị $\mathsf{y}(V) \times \mathsf{y}(V)$ là một đỉnh, với $2$ đồ thị con. Đồ thị $\mathsf{y}(E) \times \mathsf{y}(V)$ là hai đỉnh không có cạnh, với $4$ đồ thị con. Vậy $P(\mathsf{y}(V))$ có $2$ đỉnh và $4$ cạnh.
:::

::: answer chk:etop-exponentials
1. $\Delta_1$ là toàn bộ $1 \times 1$, nên $\{\}_1$ là tên của vật con lớn nhất của $1 \times 1$. Theo @prop:etop-p1, $\top$ là đơn cấu $\in_1$, nên ảnh ngược của $\in_1$ theo $\top \times 1_1$ cũng là toàn bộ $1 \times 1$. Các tên là duy nhất, nên $\{\}_1 = \top$.
2. $A \times B$ có $6$ phần tử, nên $P(A \times B)$ có $64$ phần tử. Các đồ thị của các hàm là $3^2 = 9$ trong số đó.
3. Ở ba chỗ: ánh xạ $g$ của phép thử là duy nhất, nên $\operatorname{ev}$ là duy nhất, và từ $\{\}_B \operatorname{ev}(v \times 1_A) = \{\}_B g$ suy ra $\operatorname{ev}(v \times 1_A) = g$.
:::

::: answer chk:etop-colimits
1. $\exists_m(S) = S$ và $Pm(T) = T \cap \{1\}$. Vậy $Pm \, \exists_m(S) = S$. Nhưng $\exists_m Pm(\{2\}) = \varnothing$, nên $\exists_m Pm \neq 1$.
2. Cho $X = \{1, 2, 3\}$ và $R = \Delta_X \cup \{(1, 2)\}$, cùng hai phép chiếu $R \to X$. Đường chéo $x \mapsto (x, x)$ là một nghịch đảo phải chung. Bộ đối cân bằng là $X \to \{\{1, 2\}, \{3\}\}$.
3. Chúng là các đơn cấu vì $r f = r g = 1_X$. @lem:etop-beck-chevalley cần một đơn cấu: với đơn cấu $f$, bổ đề cho $Pg \, \exists_f = \exists_e \, Pe$ và $Pf \, \exists_f = 1_{PX}$.
:::

::: answer chk:etop-slices
1. Thớ trên $b$ là $X_b \times Y_b$.
2. $f^* Y = (A \times Y, \pi_1)$, và $\Pi_f(A \times Y, \pi_1) = Y^A$, tích của $A$ bản sao của $Y$.
3. Cho $I = \{0, 1\}$, $X = \{x\}$ và $p(x) = 0$. Thớ trên $1$ là rỗng, nên $p$ không có nghịch đảo phải nào.
:::

::: answer chk:etop-images
1. Đối tích thớ là $C = \{1, 2, 2'\}$, với $u(2) = 2$, $v(2) = 2'$ và $u(1) = v(1) = 1$. Bộ cân bằng của $u$ và $v$ là $\{1\}$.
2. Nó không phải là một toàn cấu. Cho $A \leq \mathsf{y}(E)$ là đồ thị con gồm hai đỉnh. Các ánh xạ $\chi_A$ và $\top \, !$ từ $\mathsf{y}(E)$ đến đồ thị hữu hạn $\Omega$ khác nhau tại cạnh, và chúng trùng nhau sau phép bao hàm của hai đỉnh. Nó là một đơn cấu, nên theo phần 2 của @thm:etop-image, ảnh của nó là chính nó: hai đỉnh không có cạnh.
3. Theo phần 1, ánh xạ $1 \to 0$ là một đẳng cấu. Khi đó mỗi $X$ có một ánh xạ $X \to 1 \cong 0$, nên $X \cong 0$, lại theo phần 1.
:::

::: answer chk:etop-omega
1. $\leq_\Omega = \{(\bot, \bot), (\bot, \top), (\top, \top)\}$. Các giá trị là $\top \Rightarrow \top = \top$, $\top \Rightarrow \bot = \bot$, $\bot \Rightarrow \top = \top$ và $\bot \Rightarrow \bot = \top$.
2. $\neg s = s \Rightarrow 0 = t$, nên $s \vee \neg s = st \neq 1$.
3. $\neg \top = \Rightarrow (\top, \bot)$ phân loại ảnh ngược của $\leq_\Omega$ theo $(\top, \bot)$. Một ánh xạ $T \to 1$ phân tích qua ảnh ngược ấy khi $\wedge(\top \, !_T, \bot \, !_T) = \top \, !_T$. Vế trái phân loại tích thớ của $(\top, \top)$ kéo lùi theo $(\top \, !_T, \bot \, !_T)$. Đây là tích thớ của $0 \rightarrowtail 1$ kéo lùi theo $!_T$, tức là $T \times 0$, và vật này là vật đầu (@prop:etop-exactness). Vậy đẳng thức chỉ đúng với $T$ là vật đầu. Do đó ảnh ngược là $0$, và $\neg \top = \bot$.
:::

::: answer chk:etop-numbers
1. $h(n) = 0$ với $n$ chẵn và $h(n) = 1$ với $n$ lẻ.
2. Lấy $A = 1$, $X = N$, $g = s \, 0$ và $f = \mathrm{add} \, (\pi_N, \pi_N) \colon N \times 1 \to N$. Viết tắt, $h(0) = s \, 0$ và $h(s k) = \mathrm{add}(h(k), h(k))$.
3. $[0, s] \colon 1 + \{0, 1, 2\} \to \{0, 1, 2\}$ đi từ $4$ phần tử đến $3$ phần tử, nên nó không phải là một đẳng cấu.
:::

::: answer chk:etop-etcs
1. Không. Một ánh xạ $1 \to G$ là một điểm bất động, và $G$ tác động lên chính nó không có điểm bất động nào. Vậy $G$ không phải là vật đầu và không có phần tử toàn cục nào, trái với phần 1 của @prop:etop-well-pointed.
2. Theo phần 3 của @prop:etop-well-pointed, $f$ là một đơn cấu và một toàn cấu. Một topos là cân bằng, nên $f$ là một đẳng cấu.
3. Vật số tự nhiên là $\mathbb{N}$, và nó nằm trong $\mathsf{Set}_{<\beth_\omega}$ vì $\aleph_0 = \beth_0 < \beth_\omega$. Với $\mathsf{Set}_{<\aleph_0} = \mathsf{FinSet}$, điều kiện 3 không đúng (@sec:etop-numbers).
:::

## Bài tập

::: solution exr:etop-perm-classifier
Các vật con là các tập con bất biến. Vậy $\Omega = P1 = \{\varnothing, 1\}$, với hoán vị đồng nhất, và $\top = 1$. Ánh xạ phân loại gửi điểm của $C_1$ đến $\top$ và hai điểm của $C_2$ đến $\bot$. Ánh xạ ấy tôn trọng các hoán vị, vì cả hai phần đều bất biến.
:::

::: solution exr:etop-posets
Các ánh xạ đơn điệu đơn ánh là các đơn cấu. Cho $D = \{a, b\}$ không có thứ tự và $C = \{a < b\}$, và cho $e \colon D \to C$ là ánh xạ đồng nhất trên các điểm. Nó là một đơn cấu. Nó là một toàn cấu, vì một ánh xạ đơn điệu đi ra từ $C$ được xác định bởi các giá trị của nó trên các điểm. Nó không phải là một đẳng cấu, vì nghịch đảo của nó không đơn điệu. Vậy phạm trù không cân bằng, và theo @prop:etop-balanced, nó không có bộ phân loại vật con.
:::

::: solution exr:etop-composite-graph
Một ánh xạ $(x, y, z) \colon T \to A \times B \times C$ phân tích qua $R$ khi và chỉ khi $y = f x$ và $z = g y$. Vậy $(1, f, g f) \colon A \to R$ là một đẳng cấu, và hợp $A \to R \to A \times C$ là $(1_A, g f) = \Gamma_{g f}$. Đây là một đơn cấu, nên theo phần 2 của @thm:etop-image, ảnh của nó là chính nó.
:::

::: solution exr:etop-nno-slice
Vật cuối là $(I, 1_I)$. Cho $(X, q)$ là một vật trên $I$, cùng một nghịch đảo phải $x$ của $q$ và một ánh xạ $f \colon X \to X$ trên $I$. Đặt $h(i, n) = f^n(x(i))$. Khi đó $q h(i, n) = i$, nên $h$ là một ánh xạ trên $I$, và $h 0 = x$, $h s = f h$. Nếu $h'$ là một ánh xạ thứ hai như vậy, thì $h'(i, n) = h(i, n)$ theo quy nạp trên $n$.
:::

::: solution exr:etop-poset-topos
Trong một tập sắp thứ tự bộ phận, mỗi ánh xạ là một đơn cấu và một toàn cấu. Một topos là cân bằng, nên mỗi ánh xạ là một đẳng cấu, và từ $x \leq y$ suy ra $x = y$. Một topos có một vật đầu $0$ (@cor:etop-finite-colimits), và với mỗi $x$, từ $0 \leq x$ suy ra $0 = x$. Vậy $P = \{0\}$.
:::

::: solution exr:etop-monoids
Một đồng cấu đơn ánh là một đơn cấu. Cho $u, v \colon \mathbb{Z} \to M$ trùng nhau trên $\mathbb{N}$. Khi đó $u(-1) = u(-1) \, v(1) \, v(-1) = u(-1) \, u(1) \, v(-1) = v(-1)$. Mỗi số âm là một lũy thừa của $-1$, nên $u = v$. Vậy phép bao hàm là một toàn cấu. Nó không phải là một đẳng cấu. Phạm trù các vị nhóm có các giới hạn hữu hạn, được lấy trong các tập hợp, nên theo @prop:etop-balanced nó không có bộ phân loại vật con.
:::

::: solution exr:etop-omega-injective
Cho $\phi$ phân loại $U \rightarrowtail A$, và cho $\psi$ phân loại hợp $m(U) \rightarrowtail X$. Khi đó $\psi m$ phân loại $m^{-1}(m(U))$, và vật con này là $U$, vì $m$ là một đơn cấu. Vậy $\psi m = \phi$. Với $PB$, cho $\phi \colon A \to PB$ là tên của $R \rightarrowtail A \times B$, và cho $\psi$ là tên của $(m \times 1_B)(R)$. Theo tính tự nhiên của các tên, $\psi m$ là tên của $(m \times 1_B)^{-1}((m \times 1_B)(R)) = R$, vì $m \times 1_B$ là một đơn cấu. Vậy $\psi m = \phi$.
:::

::: solution exr:etop-embed-injective
Ánh xạ tập một phần tử $\{\}_X \colon X \to PX$ là một đơn cấu theo @lem:etop-singleton, và $PX$ là nội xạ theo @exr:etop-omega-injective.
:::

::: solution exr:etop-degenerate
Mỗi vật $X$ có một ánh xạ $X \to 1 \cong 0$, nên $X$ là vật đầu, vì $0$ là vật đầu ngặt (@prop:etop-exactness). Vậy mỗi tập các ánh xạ có đúng một phần tử. Khi đó hàm tử đến phạm trù có một vật và một mũi tên là đầy đủ và trung thành, và toàn ánh trên các vật, nên nó là một phép tương đương.
:::

::: solution exr:etop-vertex-logical
Hàm tử $V$ là phép lấy giá trị tại $V$, nên nó bảo toàn các giới hạn hữu hạn (@thm:lim-pointwise). Theo @prop:pshf-power, $V(PX) = \operatorname{Sub}(\mathsf{y}(V) \times X)$. Đồ thị $\mathsf{y}(V) \times X$ là tập $V(X)$ không có cạnh, nên các đồ thị con của nó là các tập con của $V(X)$. Qua song ánh này, $V(\in_X)$ là tập các cặp $(S, x)$ với $x \in S$. Vậy $V(PX)$ cùng $V(\in_X)$ là vật tập lũy thừa của $V(X)$ trong $\mathsf{FinSet}$.
:::

::: solution exr:etop-subtraction
Theo @def:etop-nno với $X = N \times N$, $x = (0, 0)$ và $f = (\pi_2, s \pi_2)$, ánh xạ $q$ tồn tại. Khi đó $\pi_2 q 0 = 0$ và $\pi_2 q s = s \pi_2 q$, nên $\pi_2 q = 1_N$ theo tính duy nhất. Đặt $p = \pi_1 q$. Khi đó $p 0 = 0$ và $p s = \pi_1 (\pi_2, s \pi_2) q = \pi_2 q = 1_N$. Ánh xạ $\mathrm{sub}$ có được từ @prop:etop-recursion với $A = N$, $g = 1_N$ và $f = p \pi_1$. Trong các tập hợp, $p(n) = \max(n - 1, 0)$ và $\mathrm{sub}(k, a) = \max(a - k, 0)$.
:::

::: solution exr:etop-sub-one
Cho $G$ có hai phần tử. $G$-tập cuối là một điểm, nên các vật con của nó là $\varnothing$ và $1$. $G$-tập $G$ không phải là vật đầu và không có điểm bất động nào, nên nó không có phần tử toàn cục nào. Theo phần 1 của @prop:etop-well-pointed, topos này không có đủ phần tử toàn cục.
:::

::: solution exr:etop-finset-etcs
$\varnothing \neq 1$. Hai hàm khác nhau thì khác nhau tại một điểm. Một toàn ánh giữa các tập hữu hạn có một nghịch đảo phải: chọn một tạo ảnh của mỗi điểm trong hữu hạn điểm, không cần tiên đề chọn. Điều kiện 3 không đúng theo @sec:etop-numbers.
:::

::: solution exr:etop-partial-maps
Với $u \colon Y \to PB$, cho $R_u \rightarrowtail Y \times B$ là quan hệ có tên là $u$. Khi đó $(u \times 1 \times 1)^{-1}(K)$ chứa các $(y, b, c)$ với $(y, b), (y, c) \in R_u$. Như trong phép thử ở chứng minh của @thm:etop-ccc, cùng với phần 3 của @prop:etop-internal-heyting, $u$ phân tích qua $\tilde{B}$ khi và chỉ khi vật con này nằm trong $Y \times \Delta_B$. Tức là, $R_u$ là *đơn trị*: hai ánh xạ $(t, b), (t, c)$ qua $R_u$ có $b = c$.

Cho $m \colon U \rightarrowtail X$ và $g \colon U \to B$. Ánh xạ $(m, g)$ là một đơn cấu, và vật con $R$ của nó là đơn trị, vì từ $m a = m a'$ suy ra $a = a'$. Vậy tên của nó phân tích qua $\tilde{B}$. Ngược lại, cho $R = R_u$ là đơn trị với $u \colon X \to \tilde{B}$. Khi đó $\pi_1 \colon R \to X$ là một đơn cấu: các ánh xạ có cùng tọa độ thứ nhất thì có cùng tọa độ thứ hai. Vậy $R$ là một vật con $U$ của $X$ với $g = \pi_2$. Hai phép chuyển này là nghịch đảo của nhau. Cả hai đều tự nhiên theo $X$, theo tính tự nhiên của các tên. Trong các tập hợp, $\tilde{B}$ là tập các tập con của $B$ có nhiều nhất một phần tử, tức là $B$ thêm một điểm $\varnothing$.
:::

::: solution exr:etop-infinity
Tập $N_0$ đóng với $f$. Cho $Y$, $y_0 \in Y$ và $g \colon Y \to Y$. Cho $H$ là tập con nhỏ nhất của $N_0 \times Y$ chứa $(x_0, y_0)$ và đóng với $F(n, z) = (f n, g z)$. Cho $M$ là tập các $n$ sao cho có đúng một $z$ với $(n, z) \in H$.

Gọi $z$ là một phần tử tương ứng của $n$ nếu $(n, z) \in H$. Mỗi $n \in N_0$ có một phần tử tương ứng, vì tập các $n$ có phần tử tương ứng chứa $x_0$ và đóng với $f$. Nếu $(x_0, z) \in H$ với $z \neq y_0$, thì $H$ bỏ đi $(x_0, z)$ vẫn đóng, vì $x_0$ không phải là một giá trị của $f$. Vậy $x_0 \in M$. Cho $n \in M$ với phần tử tương ứng $z$, và cho $(f n, w) \in H$ với $w \neq g z$. Khi đó $H$ bỏ đi $(f n, w)$ vẫn đóng. Thật vậy, từ $F(m, u) = (f n, w)$ sẽ suy ra $m = n$, vì $f$ là đơn ánh, rồi $u = z$ và $w = g z$. Vậy $f n \in M$, và $M = N_0$.

Do đó $H$ là đồ thị của một hàm $h$ với $h(x_0) = y_0$ và $h(f n) = g(h(n))$. Nếu $h'$ là một hàm thứ hai như vậy, thì đồ thị của nó chứa $(x_0, y_0)$ và đóng với $F$, nên nó chứa $H$, và $h' = h$.
:::

::: solution exr:etop-filtered-union
Một phép bao hàm logic bảo toàn các giới hạn hữu hạn và các đơn cấu. Cho $D$ là một sơ đồ hữu hạn trong $\mathcal{E}$. Hữu hạn vật của nó nằm trong một $\mathcal{E}_k$, vì $I$ khác rỗng và hai phạm trù con bất kỳ nằm trong một phạm trù con thứ ba. Các ánh xạ của nó cũng nằm ở đó, vì $\mathcal{E}_k$ là đầy đủ. Cho $L$ là giới hạn của nó trong $\mathcal{E}_k$. Một nón từ $Z \in \mathcal{E}_j$ nằm trong một $\mathcal{E}_m$ nào đó chứa $\mathcal{E}_j$ và $\mathcal{E}_k$. Ở đó $L$ vẫn là một giới hạn, nên nón phân tích qua $L$ theo đúng một cách. Vậy $L$ là một giới hạn trong $\mathcal{E}$. Tương tự, một ánh xạ của $\mathcal{E}_k$ là một đơn cấu trong $\mathcal{E}$ khi và chỉ khi nó là một đơn cấu trong $\mathcal{E}_k$. Cho $X \in \mathcal{E}_k$ với vật tập lũy thừa $PX$ trong $\mathcal{E}_k$. Một vật con $R \rightarrowtail Y \times X$ trong $\mathcal{E}$ nằm trong một $\mathcal{E}_m$ nào đó chứa $\mathcal{E}_k$. Ở đó $PX$ là một vật tập lũy thừa, nên $R$ có đúng một tên. Vậy $PX$ là một vật tập lũy thừa trong $\mathcal{E}$.
:::

::: solution exr:etop-pi-partial
*1.* Các ánh xạ $Y \to \tilde{X}^A$ là các ánh xạ $Y \times A \to \tilde{X}$ (@def:mcc-cartesian-closed), và theo @exr:etop-partial-maps, đó là các ánh xạ bộ phận. Hợp với $h \colon Y' \to Y$ kéo lùi ánh xạ bộ phận theo $h \times 1_A$.

*2.* Như trong chứng minh của @thm:etop-ccc, $y$ phân tích qua $\forall(S)$ khi và chỉ khi $\chi_S (y \times 1_A) = \top \, !_{Y \times A}$. Tức là, $(y \times 1_A)^{-1}(S)$ là toàn bộ $Y \times A$.

*4.* Cho $y = (q, v)$, và cho $(D_v, g_v)$ là ánh xạ bộ phận của $v$. Theo bước 1, $(y \times 1_A)^{-1}$ mang $(D, g)$ đến $(D_v, g_v)$ và mang $Q$ đến bộ cân bằng $Q_v$ của $p g_v$ và $\pi_A$. Nó mang $E$ đến $Y \times_B A$, vật của $f^*(Y, q)$. Các ảnh ngược bảo toàn $\wedge$ và $\Rightarrow$ (@prop:etop-internal-heyting). Vậy theo bước 2, $y$ phân tích qua $W$ khi và chỉ khi $D_v = Y \times_B A$ và $D_v \leq Q_v$, tức là khi $g_v$ là một ánh xạ $f^*(Y, q) \to (X, p)$ trên $A$. Các ánh xạ trên $B$ vào $(W, \pi_B)$ là các $y$ như vậy, và song ánh là tự nhiên theo $(Y, q)$. Theo dạng đối ngẫu của @thm:adj-universal-arrows, $f^*$ có liên hợp phải $\Pi_f$ với $\Pi_f(X, p) = (W, \pi_B)$.
:::

::: solution exr:etop-lean-balanced
Mỗi đơn cấu là chính quy, theo thể hiện `HasSubobjectClassifier.isRegularMonoCategory`, và một đơn cấu chính quy đồng thời là toàn cấu thì là một đẳng cấu. Hàm `regularMonoOfMono` cho dữ liệu của một đơn cấu chính quy với mỗi đơn cấu.

```lean
import Mathlib.CategoryTheory.Subobject.Classifier.Defs

open CategoryTheory Limits

example {C : Type*} [Category C] [HasSubobjectClassifier C] : Balanced C where
  isIso_of_mono_of_epi f _ _ := isIso_of_regularMono_of_epi f (regularMonoOfMono f)
```
:::
