---
title: "Các ống"
source: content/G9-differential-topology/05-tubular-neighbourhoods/02-tubn-tubes.md
source_hash: "e73dbc72"
translator: agent
reviewed_by: ""
---

Trong mục này, $M$ là một đa tạp không có biên và $S \subseteq M$ là một đa tạp con không có biên, có đối chiều $k$ và là một tập con đóng. Cả $M$ lẫn $S$ đều không cần compact. Theo @thm:msrd-whitney, ta có thể xem $M$ là một tập con đóng của một $\mathbb{R}^K$ nào đó. Khi đó $\nu_S$ là phân thớ pháp @eq:trnv-normal, với độ dài $|v|$ của $\mathbb{R}^K$ trên các thớ, và ta đồng nhất $z \in S$ với $(z, \mathbf{0})$.

Một *ống* của $S$ trong $M$ là một vi phôi $e$ từ toàn bộ phân thớ $\nu_S$ lên một tập con mở của $M$ sao cho $e(z, \mathbf{0}) = z$ với mọi $z \in S$. Ảnh của nó là một [[tubular-neighbourhood|lân cận ống]] của $S$. Với $c > 0$, *ống đóng* bán kính $c$ là ảnh của $\overline{D}_c\nu_S = \{ (z, v) \in \nu_S : |v| \leq c \}$. @fig:tubn-tube cho thấy một ống của một đường cong trong một mặt.

::: figure fig:tubn-tube {fig=g9-tubn-tube width=0.95}
Một ống của một đường cong trong một mặt. (a) Phân thớ $\nu_S$ trên một đường cong $S$, cùng với các thớ của nó. (b) Mặt $M$ với ảnh của các thớ, tức là các đĩa pháp có số chiều $1$. Chúng rời nhau, và mỗi đĩa gặp $S$ tại một điểm.
:::

## Định lý

@lem:trnv-compact-tube cho một lân cận như thế khi $S$ compact, là ảnh của các vectơ ngắn hơn một hằng số $c$. Định lý sau không đòi hỏi tính compact, và nó dùng toàn bộ phân thớ. Nói chung không thể có một bán kính không đổi: đường cong trong @fig:trnv-retraction có hai phần tiến lại gần nhau ở vô cực.

::: theorem thm:tubn-tubular (Lân cận ống) {lean="none: Mathlib không có lân cận ống"}
Cho $S$ là một đa tạp con của $M$ và là một tập con đóng, cả hai không có biên, và cho $W \subseteq M$ là một tập mở với $S \subseteq W$. Khi đó có một ống $e \colon \nu_S \to M$ của $S$ với $e(\nu_S) \subseteq W$ và có các tính chất sau.

1. Với $(z, v) \in \nu_S$, đạo hàm của $t \mapsto e(z, tv)$ tại $t = 0$ là $v$.
2. Ống đóng $e(\overline{D}_c\nu_S)$ là một tập con đóng của $M$ với mỗi $c > 0$.
:::

::: proof
*Bước 1: một ánh xạ ở gần lát cắt không.* Cho $\rho \colon U \to M$ là phép co rút của @lem:trnv-retraction cho $M \subseteq \mathbb{R}^K$. Tập $P = \{ (z, v) \in \nu_S : z + v \in U \}$ mở và chứa lát cắt không. Trên $P$ ta đặt $E(z, v) = \rho(z + v)$. Như trong chứng minh của @lem:trnv-compact-tube, $dE$ tại $(z, \mathbf{0})$ là ánh xạ đồng nhất trên $T_zS$ và trên các vectơ pháp tuyến, nên nó là một đẳng cấu.

*Bước 2: một bán kính cho mỗi điểm.* Với $z \in S$ và $c > 0$, gọi $V_c(z)$ là tập các $(z', v') \in \nu_S$ với $|z' - z| < c$ và $|v'| < c$. Khi $c$ nhỏ, tập này nằm trong $P$, và $E$ là một vi phôi từ tập này lên một tập mở. Gọi $R(z)$ là cận trên đúng của mọi số $c \leq 1$ như thế. Như trong chứng minh của @lem:trnv-retraction, $E$ cũng là một vi phôi trên $V_{R(z)}(z)$, và $|R(z) - R(z')| \leq |z - z'|$. Vậy $R$ liên tục.

*Bước 3: đơn ánh ở gần lát cắt không.* Gọi $D$ là tập các $(z, v) \in \nu_S$ thỏa mãn $|v| < R(z)$, $E(z, v) \in W$ và $|E(z, v) - z| < R(z)/2$. Tập $D$ mở, và nó chứa lát cắt không. Giả sử $E(z, v) = E(z', v')$ với cả hai cặp trong $D$ và $R(z') \leq R(z)$. Khi đó $|z - z'| \leq |z - E(z, v)| + |E(z', v') - z'| < R(z)$, và $|v'| < R(z') \leq R(z)$. Vậy cả hai cặp nằm trong $V_{R(z)}(z)$, nơi $E$ là đơn ánh, nên chúng bằng nhau. Do đó $E$ là một vi phôi từ $D$ lên một tập con mở của $W$.

*Bước 4: toàn bộ phân thớ.* Với mỗi $z_0 \in S$ có một lân cận của $z_0$ trong $S$ và một số $c > 0$ sao cho $(z, v) \in D$ với mọi $z$ trong lân cận này và mọi $v$ có $|v| \leq c$. Vậy @lem:trnv-small-function cho một hàm trơn $\varepsilon \colon S \to (0, \infty)$ sao cho $(z, v) \in D$ mỗi khi $|v| < \varepsilon(z)$. Ánh xạ
$$ \lambda(z, v) = \Bigl( z, \ \frac{v}{\sqrt{1 + |v|^2 / \varepsilon(z)^2}} \Bigr) $$ {#eq:tubn-shrink}
là một vi phôi từ $\nu_S$ lên tập các vectơ với $|v| < \varepsilon(z)$. Ánh xạ ngược của nó là $(z, w) \mapsto (z, w / \sqrt{1 - |w|^2/\varepsilon(z)^2})$. Đạo hàm của $t \mapsto \lambda(z, tv)$ tại $0$ là $v$. Vậy $e = E \circ \lambda$ là một ống có tính chất 1, vì $dE$ là ánh xạ đồng nhất trên các vectơ pháp tuyến tại $(z, \mathbf{0})$.

*Tính chất 2.* Giả sử $e(z_j, v_j) \to p \in M$ với $|v_j| \leq c$. Theo định nghĩa của $D$, ta có $|e(z_j, v_j) - z_j| < 1$, nên các điểm $z_j$ ở lại trong một phần bị chặn của $S$. Vì $S$ đóng trong $\mathbb{R}^K$, một dãy con của $(z_j, v_j)$ hội tụ đến một $(z, v) \in \overline{D}_c\nu_S$ nào đó, và $p = e(z, v)$.
:::

Các bước 1 đến 4 không dùng giả thiết $S$ đóng. Vậy mỗi đa tạp con nhúng đều có một ống. Tính chất 2 cần giả thiết này.

Nếu $k = 0$ thì $S$ là một hợp của các thành phần của $M$ và $\nu_S = S$. Nếu $\dim S = 0$ thì $S$ là một tập đóng gồm các điểm cô lập, và ống gồm các bản sao rời nhau của $\mathbb{R}^n$ quanh các điểm này.

## Các tập mức

Khi nào $S$ là một tập mức? Phân thớ pháp quyết định điều này.

::: proposition prop:tubn-framed (Tập mức có phân thớ pháp tầm thường) {lean="none: Mathlib không có phân thớ pháp của một đa tạp con"}
Cho $M$ là một đa tạp không có biên, và cho $S \subseteq M$ là một đa tạp con compact không có biên, có đối chiều $k \geq 1$. Các khẳng định sau tương đương.

1. Phân thớ pháp $\nu_S$ là tầm thường.
2. Có một tập mở $W \supseteq S$ và $k$ hàm trơn $g_1, \dots, g_k$ trên $W$ sao cho các không điểm chung của chúng là các điểm của $S$, và các vi phân của chúng độc lập tuyến tính tại mỗi điểm của $S$.
3. Có một ánh xạ trơn $f \colon M \to S^k$ với một giá trị chính quy $c$ sao cho $S = f^{-1}(c)$.
:::

::: proof
*3 kéo theo 2.* Lấy một bản đồ của $S^k$ quanh $c$ biến $c$ thành $\mathbf{0}$, và lấy hợp của nó với $f$.

*2 kéo theo 1.* Đặt $g = (g_1, \dots, g_k)$. Với $z \in S$, ánh xạ $dg_z \colon T_zM \to \mathbb{R}^k$ là toàn ánh, và theo @thm:sie-regular-level-set hạt nhân của nó là $T_zS$. Vậy $dg_z$ là một đẳng cấu từ không gian pháp lên $\mathbb{R}^k$. Theo @lem:vbd-fibrewise-iso, $(z, v) \mapsto (z, dg_z(v))$ là một đẳng cấu từ $\nu_S$ lên $S \times \mathbb{R}^k$.

*1 kéo theo 3.* Cho $e$ là một ống của $S$ và cho $\tau \colon \nu_S \to S \times \mathbb{R}^k$ là một đẳng cấu phân thớ. Đặt $W = e(\nu_S)$, và gọi $g \colon W \to \mathbb{R}^k$ là hợp của $e^{-1}$, $\tau$ và phép chiếu lên $\mathbb{R}^k$, theo thứ tự này. Đây là một phép ngập với $g^{-1}(\mathbf{0}) = S$. Tập $C = \{ p \in W : |g(p)| \leq 1 \}$ là ảnh của $S \times \{ |\mathbf{x}| \leq 1 \}$ qua một ánh xạ liên tục, nên nó compact, và nó đóng trong $M$.

Bây giờ ta bọc $\mathbb{R}^k$ quanh mặt cầu sao cho mọi điểm với $|\mathbf{x}| \geq 1$ đi đến cực bắc $N$. Cho $\sigma \colon S^k \setminus \{N\} \to \mathbb{R}^k$ là phép chiếu nổi, và cho $h$ là hàm bậc thang trơn của @lem:pou-step, bằng $0$ khi $t \leq 0$ và bằng $1$ khi $t \geq 1$. Đặt
$$ q(\mathbf{x}) = \sigma^{-1}\Bigl( \frac{\mathbf{x}}{h(2 - 2|\mathbf{x}|^2)} \Bigr) \text{ khi } |\mathbf{x}| < 1 , \qquad q(\mathbf{x}) = N \text{ khi } |\mathbf{x}| \geq 1 . $$ {#eq:tubn-collapse}
Trong bản đồ $\mathbf{y} \mapsto \mathbf{y}/|\mathbf{y}|^2$ quanh $N$, ánh xạ này là $\mathbf{x} \mapsto h(2 - 2|\mathbf{x}|^2) \, \mathbf{x} / |\mathbf{x}|^2$, với mọi $\mathbf{x} \neq \mathbf{0}$. Vậy $q$ trơn, kể cả tại các điểm có $|\mathbf{x}| = 1$. Khi $|\mathbf{x}|^2 \leq \tfrac12$, ánh xạ $q$ là $\sigma^{-1}$, và $\mathbf{0}$ là điểm duy nhất đi đến $c = \sigma^{-1}(\mathbf{0})$. Đặt $f = q \circ g$ trên $W$ và $f = N$ trên $M \setminus C$. Hai quy tắc này trùng nhau trên $W \setminus C$, cả hai tập đều mở, và chúng phủ $M$. Vậy $f$ trơn. Ở gần $S$, ánh xạ $f$ là phép ngập $\sigma^{-1} \circ g$, nên $c$ là một giá trị chính quy và $f^{-1}(c) = S$.
:::

Tập rỗng có cả ba tính chất: một ánh xạ hằng $f$ có các giá trị chính quy với nghịch ảnh rỗng.

Các hàm của khẳng định 2 chỉ tồn tại ở gần $S$, và điều này là cần thiết. Một điểm $p \in S^2$ là một tập mức của ánh xạ đồng nhất $S^2 \to S^2$. Nó không phải là tập mức chính quy của một ánh xạ trơn $f \colon S^2 \to \mathbb{R}^2$ nào. Số điểm của $f^{-1}(c)$ theo modulo $2$ là như nhau với mọi giá trị chính quy $c$ (@thm:pou-mod2-degree). Số này là $0$ với một giá trị ở ngoài tập compact $f(S^2)$, và là $1$ với một tập mức chỉ có một điểm.

::: example ex:tubn-cp2-line (Một đường thẳng trong mặt phẳng xạ ảnh phức)
Cho $L \cong S^2$ là một đường thẳng phức trong $\mathbb{C}P^2$. Theo @ex:oint-projective-plane, $L \cdot L = 1$. Một bản sao nhỏ của phân thớ $\nu_L$ là một lân cận của $L$, nên số Euler của $\nu_L$ là $1$, sai khác một dấu phụ thuộc vào các định hướng. Một phân thớ tầm thường có một lát cắt không có không điểm, và số Euler của nó là $0$. Vậy $\nu_L$ không tầm thường. Theo @prop:tubn-framed, đường thẳng này không phải là tập mức chính quy của một ánh xạ $\mathbb{C}P^2 \to S^2$ nào, và không có hai hàm trơn nào ở gần $L$ với các đạo hàm độc lập mà tập không điểm chung là $L$.

Trong $S^2 \times S^2$, mặt cầu $S^2 \times \{b\}$ là nghịch ảnh của $b$ qua phép chiếu thứ hai. Vậy phân thớ pháp của nó tầm thường. Hai mặt cầu $L$ và $S^2 \times \{b\}$ vi phôi với nhau, nhưng các lân cận của chúng không giống nhau: hai bản sao của $L$ ở gần $L$ luôn gặp nhau, còn hai bản sao của $S^2 \times \{b\}$ thì không nhất thiết gặp nhau.
:::

::: check chk:tubn-tubes
1. Chứng minh của @thm:tubn-tubular dùng điều kiện $|E(z, v) - z| < R(z)/2$ ở chỗ nào? Tại sao một cận cho $|v|$ là chưa đủ?
2. Cho $S = \{ (x, 0) : 0 < x < 1 \} \subset \mathbb{R}^2$. Tập này không đóng. Hãy tìm một ống của $S$ có các ống đóng không phải là tập đóng trong $\mathbb{R}^2$.
3. Ánh xạ $f \colon S^1 \times S^1 \to S^1$ nào có đường tròn $S^1 \times \{1\}$ là một tập mức chính quy?
4. Đường tròn ở giữa một dải Möbius có phải là tập không điểm của một hàm trơn trên dải, với đạo hàm khác không dọc theo đường tròn, hay không?
:::
