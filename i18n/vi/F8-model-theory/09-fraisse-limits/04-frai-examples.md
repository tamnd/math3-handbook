---
title: "Các ví dụ"
source: content/F8-model-theory/09-fraisse-limits/04-frai-examples.md
source_hash: "386cc50b"
translator: agent
reviewed_by: ""
---

Để dùng @thm:frai-fraisse, ta kiểm tra ba tính chất đối với một lớp, rồi nhận ra giới hạn nhờ một tính chất đã có tên. Mục này làm như vậy với sáu lớp. Lớp thứ bảy không có tính chất hợp nhất.

## Thứ tự và đồ thị

::: example ex:frai-orders (Các thứ tự tuyến tính hữu hạn)
Các thứ tự tuyến tính hữu hạn có tính chất di truyền, và hai thứ tự như thế có một cấu trúc hợp nhất trên một thứ tự con chung $A$. Mỗi phần tử mới của bên này hay bên kia nằm trong một khoảng giữa hai phần tử kề nhau của $A$, hoặc nằm dưới hay nằm trên mọi phần tử của $A$. Trong mỗi khoảng, ta đặt các phần tử mới của bên thứ nhất dưới các phần tử mới của bên thứ hai. Đối với tính chất nhúng chung, ta làm y như vậy, chỉ là không có phần tử chung. Gọi $\mathfrak{M}$ là giới hạn. Với $a < b$ trong $M$, tính chất mở rộng, áp dụng cho $\{a, b\} \subseteq \{a, c, b\}$ với $a < c < b$, cho một phần tử nằm giữa $a$ và $b$. Tương tự, $\mathfrak{M}$ không có phần tử nhỏ nhất và không có phần tử lớn nhất. Vậy $\mathfrak{M}$ là một thứ tự trù mật đếm được không có điểm đầu mút, và nó đẳng cấu với $(\mathbb{Q}, <)$, theo @thm:dfn-cantor. Theo chiều ngược lại, @lem:dfn-extension nói rằng $\mathbb{Q}$ có tính chất mở rộng.
:::

Trong một đồ thị, các cấu trúc con là các đồ thị con cảm sinh. Vậy một phép nhúng giữa hai đồ thị bảo toàn các cạnh và cũng bảo toàn các *cặp không kề*: hai đỉnh không được nối với nhau chuyển thành hai đỉnh không được nối với nhau. Điều này quan trọng trong mọi ví dụ dưới đây.

Cho $\mathfrak{A} \subseteq \mathfrak{B}_1$ và $\mathfrak{A} \subseteq \mathfrak{B}_2$ là các đồ thị với $B_1 \cap B_2 = A$. *Cấu trúc hợp nhất tự do* của chúng có tập đỉnh $B_1 \cup B_2$, và các cạnh của nó là các cạnh của $\mathfrak{B}_1$ và của $\mathfrak{B}_2$. Hai đỉnh trong $A$ được nối với nhau trong $\mathfrak{B}_1$ khi và chỉ khi chúng được nối với nhau trong $\mathfrak{B}_2$, nên cả hai đồ thị là các đồ thị con cảm sinh của cấu trúc hợp nhất tự do. Không có cạnh nào giữa $B_1 \setminus A$ và $B_2 \setminus A$.

::: example ex:frai-graphs (Các đồ thị hữu hạn)
Các đồ thị hữu hạn tạo thành một lớp Fraïssé. Một đồ thị con cảm sinh của một đồ thị hữu hạn là một đồ thị hữu hạn, và có đếm được lớp đẳng cấu. Cấu trúc hợp nhất tự do cho tính chất hợp nhất, và hai đồ thị cùng nhúng được vào hợp rời của chúng. Lấy $\mathfrak{A}$ là một cạnh $ab$, cho $\mathfrak{B}_1$ là một tam giác $abc$, và cho $\mathfrak{B}_2$ là đường đi $a b d$, trong đó $d$ chỉ được nối với $b$. @fig:frai-amalgam cho thấy cấu trúc hợp nhất tự do. Các cấu trúc hợp nhất khác có thêm cạnh $cd$. Không cấu trúc hợp nhất nào đồng nhất $c$ với $d$: nếu làm thế, đỉnh ấy được nối với $a$ vì nó là $c$, và không được nối với $a$ vì nó là $d$. Giới hạn là đồ thị ngẫu nhiên, như Mục 9.6 sẽ chứng minh.
:::

::: figure fig:frai-amalgam {fig=f8-frai-amalgam width=0.9}
Bên trái: phần chung là một cạnh $ab$, và hai đồ thị trên phần chung ấy, gồm một tam giác $abc$ và một đường đi $abd$. Bên phải: cấu trúc hợp nhất tự do của chúng, với bốn đỉnh $a$, $b$, $c$, $d$ và không có cạnh giữa $c$ và $d$. Hình vẽ bỏ qua cấu trúc hợp nhất có cạnh $cd$.
:::

::: proposition prop:frai-henson (Các đồ thị không chứa một phần đầy đủ)
Cho $n \geq 3$. Các đồ thị hữu hạn không chứa đồ thị con đầy đủ có $n$ đỉnh tạo thành một lớp Fraïssé.
:::

::: proof
Một đồ thị con cảm sinh của một đồ thị như thế cũng không có đồ thị con đầy đủ có $n$ đỉnh, và một hợp rời cũng không có, vì một đồ thị con đầy đủ là liên thông. Về tính chất hợp nhất, lấy cấu trúc hợp nhất tự do $\mathfrak{C}$ của $\mathfrak{B}_1$ và $\mathfrak{B}_2$ trên $\mathfrak{A}$. Cho $Q$ là một tập đỉnh của $\mathfrak{C}$ trong đó hai đỉnh khác nhau bất kỳ được nối với nhau. Nếu $Q$ có một đỉnh $x \in B_1 \setminus A$ và một đỉnh $y \in B_2 \setminus A$, thì $x$ và $y$ được nối với nhau, nhưng cấu trúc hợp nhất tự do không có cạnh nào như vậy. Do đó $Q \subseteq B_1$ hoặc $Q \subseteq B_2$, và $Q$ có ít hơn $n$ đỉnh.
:::

Giới hạn của lớp này là **đồ thị Henson** $\mathfrak{H}_n$. Với $n = 3$, đó là đồ thị đếm được siêu thuần nhất không có tam giác trong đó có mặt mọi đồ thị hữu hạn không có tam giác.

## Thứ tự bộ phận

Cấu trúc hợp nhất tự do của hai thứ tự bộ phận không nhất thiết có tính bắc cầu: từ $x <_1 a$ và $a <_2 y$ với $a \in A$, ta cần có $x < y$. Vì vậy ta thêm các cặp này và không thêm gì khác.

::: example ex:frai-partial-orders (Các thứ tự bộ phận hữu hạn)
Cho $\mathfrak{A} \subseteq \mathfrak{B}_1$ và $\mathfrak{A} \subseteq \mathfrak{B}_2$ là các thứ tự bộ phận hữu hạn với $B_1 \cap B_2 = A$. Trên $C = B_1 \cup B_2$, cho $\leq$ là bao đóng bắc cầu của hợp của $\leq_1$ và $\leq_2$. Quan hệ này phản xạ và bắc cầu.

*Các xích ngắn là đủ.* Lấy một xích $x = c_0, c_1, \dots, c_m = y$ trong đó mỗi bước là một bước của $\leq_1$ hoặc của $\leq_2$. Hai bước kề nhau theo cùng một thứ tự gộp lại thành một. Ở chỗ một bước trong $B_1$ gặp một bước trong $B_2$, phần tử chung thuộc $B_1 \cap B_2 = A$. Nếu một bước $a \leq_2 a'$ có cả hai đầu trong $A$, thì $a \leq_1 a'$, vì cả hai thứ tự đều khớp với thứ tự của $\mathfrak{A}$. Vậy ta có thể gộp cho đến khi $x \leq_i y$ hoặc $x \leq_i a \leq_j y$ với $a \in A$ và $i \neq j$.

*Không có gì mới trên các mảnh.* Cho $x, y \in B_1$ với $x \leq y$. Nếu $x \leq_2 y$, thì $x, y \in A$ và $x \leq_1 y$. Nếu $x \leq_1 a \leq_2 y$, thì $y \in B_1 \cap B_2 = A$, nên $a \leq_1 y$ và $x \leq_1 y$. Nếu $x \leq_2 a \leq_1 y$, thì $x \in A$, nên $x \leq_1 a$ và ta lại có $x \leq_1 y$. Điều tương tự đúng với $B_2$.

*Tính phản đối xứng.* Cho $x \leq y \leq x$. Nếu $x$ và $y$ nằm trong cùng một mảnh, thì $x = y$ theo bước trước. Nếu $x$ và $y$ không nằm trong cùng một mảnh, ta có thể cho $x \in B_1 \setminus A$ và $y \in B_2 \setminus A$. Khi đó $x \leq_1 a \leq_2 y$ và $y \leq_2 a' \leq_1 x$ với $a, a' \in A$. Từ $a \leq_2 y \leq_2 a'$ ta được $a \leq_1 a'$, nên $x \leq_1 a \leq_1 a' \leq_1 x$ và $x = a \in A$, mâu thuẫn.

Vậy $(C, \leq)$ là một thứ tự bộ phận, và nó chứa cả hai mảnh như là các cấu trúc con. Khi bỏ $A$ đi, ta được tính chất nhúng chung. Các thứ tự bộ phận hữu hạn tạo thành một lớp Fraïssé.
:::

## Đại số Boole

Ta dùng ngôn ngữ có $0$, $1$, $\wedge$, $\vee$ và $'$. Các đại số Boole của F2 có $0 \neq 1$ (@def:bool-algebra), nên đại số có một phần tử bị loại ra. Một đại số con của một đại số Boole thỏa mãn cùng các đẳng thức ấy, và nó lại là một đại số với $0 \neq 1$.

Một đại số con sinh bởi $n$ phần tử là hữu hạn. Các phần tử của nó là các hợp của các giao, mỗi giao lấy trên các phần tử sinh và các phần bù của chúng, và mỗi giao như thế được xác định bởi một cách chọn dấu cho từng phần tử sinh. Có nhiều nhất $2^n$ giao có dạng này, và do đó có nhiều nhất $2^{2^n}$ hợp. Theo @thm:bool-finite-representation, mỗi đại số Boole hữu hạn đẳng cấu với đại số $\mathcal{P}(X)$ gồm mọi tập con của tập $X$ các nguyên tử của nó, với $X$ khác rỗng.

Các phép nhúng giữa các đại số này chính là các toàn ánh theo chiều ngược lại. Mỗi toàn ánh $s \colon X \to Y$ cho ta phép nhúng $S \mapsto s^{-1}(S)$ của $\mathcal{P}(Y)$ vào $\mathcal{P}(X)$; phép nhúng này là đơn ánh vì $s$ là toàn ánh. Ngược lại, cho $e \colon \mathcal{P}(Y) \to \mathcal{P}(X)$ là một phép nhúng. Các tập $e(\{y\})$ với $y \in Y$ khác rỗng, chúng đôi một rời nhau, và hợp của chúng là $e(Y) = X$. Cho $s(x)$ là phần tử $y$ sao cho $x \in e(\{y\})$. Khi đó $s$ là toàn ánh, và $e(S) = s^{-1}(S)$, vì $e$ bảo toàn các hợp hữu hạn. @fig:frai-boolean cho thấy hai trong số các phép nhúng này.

::: example ex:frai-boolean (Các đại số Boole hữu hạn)
Các đại số Boole hữu hạn tạo thành một lớp Fraïssé. Tính chất di truyền đúng, theo các nhận xét ở trên. Về tính chất hợp nhất, lấy $\mathcal{P}(Z) \to \mathcal{P}(X_1)$ và $\mathcal{P}(Z) \to \mathcal{P}(X_2)$, cho bởi các toàn ánh $s_1 \colon X_1 \to Z$ và $s_2 \colon X_2 \to Z$. Cho $X$ là tập các cặp $(x_1, x_2)$ thỏa mãn $s_1(x_1) = s_2(x_2)$, và cho $p_1$ và $p_2$ là hai phép chiếu. Mỗi $p_i$ là toàn ánh: với $x_1 \in X_1$, chọn $x_2$ sao cho $s_2(x_2) = s_1(x_1)$. Từ $s_1 \circ p_1 = s_2 \circ p_2$ ta được $p_1^{-1} \circ s_1^{-1} = p_2^{-1} \circ s_2^{-1}$, nên $\mathcal{P}(X)$ là một cấu trúc hợp nhất. Tính chất nhúng chung là phép hợp nhất trên đại số con $\{0, 1\}$, đại số con này nằm trong mỗi đại số.
:::

::: figure fig:frai-boolean {fig=f8-frai-boolean width=0.8}
Các đại số Boole có $2$, $4$ và $8$ phần tử, xem như các tập con của những tập có $1$, $2$ và $3$ điểm, mỗi đại số nằm trong đại số tiếp theo. Mỗi phép nhúng tách một nguyên tử thành hai, và toàn ánh giữa các nguyên tử được vẽ bên dưới các đại số. Hình vẽ bỏ qua các phép nhúng khác của đại số có $4$ phần tử vào đại số có $8$ phần tử.
:::

Một đại số Boole là *không có nguyên tử* nếu nó không chứa nguyên tử nào. Gọi $\mathfrak{B}$ là giới hạn. Nếu $a \in B$ là một nguyên tử, thì $a \neq 1$, vì $\mathfrak{B}$ vô hạn. Đại số $\{0, a, a', 1\}$ nhúng được vào $\mathcal{P}(\{1, 2, 3\})$ bằng cách cho $a \mapsto \{1, 2\}$, nên theo tính chất mở rộng, $a$ là hợp của hai phần tử rời nhau khác $0$. Vậy $\mathfrak{B}$ không có nguyên tử.

Ngược lại, cho $\mathfrak{M}$ là một đại số Boole đếm được không có nguyên tử. Lấy các đại số hữu hạn $\mathcal{P}(Z) \subseteq \mathcal{P}(X)$ với toàn ánh $s \colon X \to Z$, và một phép nhúng $f$ của $\mathcal{P}(Z)$ vào $\mathfrak{M}$. Mỗi phần tử $f(\{z\})$ khác $0$. Vì $\mathfrak{M}$ không có nguyên tử, ta có thể chia $f(\{z\})$ thành $\lvert s^{-1}(z) \rvert$ phần tử rời nhau khác $0$, sao cho mỗi $x \in s^{-1}(z)$ ứng với một phần tử $c_x$ và hợp của các phần tử này là $f(\{z\})$. Ánh xạ $S \mapsto \bigvee_{x \in S} c_x$ bảo toàn $0$, $1$, các hợp và các giao, và bảo toàn cả các phần bù, vì các $c_x$ rời nhau và có hợp là $1$. Ánh xạ này là đơn ánh, vì các $c_x$ khác $0$, và nó mở rộng $f$. Vậy $\mathfrak{M}$ có tính chất mở rộng, và nhờ $\{0, 1\} \subseteq \mathcal{P}(X)$, tuổi của nó chứa mọi đại số hữu hạn. Theo phần 3 của @lem:frai-extension-homogeneous, hai đại số Boole đếm được không có nguyên tử bất kỳ thì đẳng cấu với nhau, và giới hạn là một trong số đó.

## Không gian vectơ và rừng

::: example ex:frai-vector-spaces (Các không gian vectơ trên một trường hữu hạn)
Dùng ngôn ngữ có $+$, $0$ và một hàm một ngôi cho mỗi phần tử của $\mathbb{F}_q$. Các cấu trúc con của một không gian vectơ là các không gian con của nó, và các cấu trúc con hữu hạn sinh là các không gian con hữu hạn chiều. Các không gian hữu hạn chiều, kể cả không gian không, có tính chất di truyền. Nếu $\mathfrak{A} \subseteq \mathfrak{B}_1, \mathfrak{B}_2$, viết $B_i = A \oplus W_i$; khi đó $A \oplus W_1 \oplus W_2$ là một cấu trúc hợp nhất, và tính chất nhúng chung là phép hợp nhất trên không gian không. Giới hạn đếm được và chứa các không gian có mọi số chiều hữu hạn, nên nó có số chiều $\aleph_0$.
:::

Một *rừng* là một đồ thị không có chu trình. Các rừng hữu hạn có tính chất di truyền, và hợp rời cho tính chất nhúng chung.

::: proposition prop:frai-forests (Lớp các rừng không có tính chất hợp nhất)
Lớp các rừng hữu hạn, với các cấu trúc con là các đồ thị con cảm sinh, không có tính chất hợp nhất.
:::

::: proof
Cho $\mathfrak{A}$ có hai đỉnh $a$ và $b$ và không có cạnh. Cho $\mathfrak{B}_1$ là đường đi $a x b$, và $\mathfrak{B}_2$ là đường đi $a y w b$, như trong @fig:frai-forest. Giả sử $g_1$ và $g_2$ là các phép nhúng của hai rừng này vào một đồ thị $\mathfrak{C}$ và trùng nhau trên $A$. Ta vẫn viết $a$ và $b$ cho các ảnh. Đỉnh $g_1(x)$ được nối với $b$. Trong $\mathfrak{B}_2$, đỉnh $y$ không được nối với $b$, và các phép nhúng bảo toàn các cặp không kề, nên $g_2(y)$ không được nối với $b$. Do đó $g_1(x) \neq g_2(y)$, và tương tự $g_1(x) \neq g_2(w)$. Vậy $a$, $g_1(x)$, $b$, $g_2(w)$, $g_2(y)$ là năm đỉnh khác nhau, mỗi đỉnh được nối với đỉnh tiếp theo và đỉnh cuối được nối với đỉnh đầu. Đây là một chu trình có độ dài $5$, và $\mathfrak{C}$ không phải là một rừng.
:::

::: figure fig:frai-forest {fig=f8-frai-forest width=0.85}
Hai rừng trên phần chung $\{a, b\}$: một đường đi có độ dài $2$ và một đường đi có độ dài $3$ từ $a$ đến $b$. Mỗi đồ thị chứa cả hai rừng ấy trên $\{a, b\}$ đều chứa một chu trình có độ dài $5$, được vẽ ở bên phải bằng các cạnh nét đứt. Hình vẽ bỏ qua các cách thử đồng nhất các đỉnh, vì chứng minh đã loại trừ chúng.
:::

::: check chk:frai-examples

1. Vì sao cấu trúc hợp nhất tự do không dùng được cho các thứ tự bộ phận hữu hạn?
2. Toàn ánh nào giữa các nguyên tử ứng với phép nhúng của $\{0, 1\}$ vào $\mathcal{P}(X)$?
3. Giới hạn của lớp trong @prop:frai-henson là gì khi $n = 2$?

:::
