---
title: "Tiêu chuẩn Kesten"
source: content/G17-geometric-group-theory/07-amenability/06-amen-kesten.md
source_hash: "853f4931"
translator: agent
reviewed_by: ""
---

Hằng số đẳng chu là một cận dưới đúng trên mọi tập hữu hạn. Bây giờ ta tìm lại cùng thông tin đó trong một toán tử duy nhất. Như trong @sec:grow-harmonic, cho $\ell^2(G)$ là không gian Hilbert gồm các hàm $f \colon G \to \mathbb{C}$ với $\sum |f(x)|^2 < \infty$, và đặt
$$ (Af)(x) = \frac{1}{|S|} \sum_{s \in S} f(xs) . $$ {#eq:amen-average}
Vậy $A$ thay giá trị tại $x$ bằng trung bình cộng trên các đỉnh kề. Toán tử $A$ là tự liên hợp vì $S$ đối xứng, và $\|A\| \leq 1$ vì $A$ là trung bình cộng của các toán tử unita. Chuẩn này gần $1$ đến mức nào? Theo @prop:sptr-numerical-norm, nó là cận trên đúng của $|\langle Af, f \rangle|$ trên mọi $f$ với $\|f\| = 1$. Do tính liên tục, chỉ cần xét các $f$ có giá hữu hạn.

Với một tập hữu hạn khác rỗng $F$, đặt $f = |F|^{-1/2} \, 1_F$, nên $\|f\| = 1$. Khi đó $\langle Af, f \rangle$ bằng $\frac{1}{|S| \, |F|}$ nhân với số cặp $(x, s)$ có $x \in F$ và $xs \in F$. Có $|S| \, |F|$ cặp với $x \in F$, và theo @eq:amen-count, đúng $|\partial F|$ cặp trong số đó có $xs \notin F$. Vậy
$$ 1 - \langle Af, f \rangle = \frac{|\partial F|}{|S| \, |F|} . $$ {#eq:amen-indicator}
Đây là một đẳng thức chính xác. Các khuyên do $1 \in S$ và các phần tử cấp $2$ được đếm đúng ở cả hai vế. Đẳng thức này gợi ý ký hiệu
$$ \kappa = \frac{h(G, S)}{|S|} , \qquad 0 \leq \kappa \leq 1 . $$

::: theorem thm:amen-cheeger (Biên và chuẩn)
Với mỗi nhóm hữu hạn sinh $G$ và mỗi tập phần tử sinh hữu hạn đối xứng $S$, ta có
$$ \frac{\kappa^2}{2} \leq 1 - \sqrt{1 - \kappa^2} \leq 1 - \|A\| \leq \kappa . $$ {#eq:amen-cheeger}
:::

Cận trên nói rằng một tập có biên nhỏ cho một hàm mà $A$ hầu như không thay đổi. Với cận dưới, ta phải tìm một tập từ một hàm. Như trong Mục 7.3, ta lấy các tập mức.

::: proof
*Cận trên.* Theo @eq:amen-indicator, $\|A\| \geq 1 - |\partial F| / (|S| \, |F|)$ với mỗi tập hữu hạn khác rỗng $F$. Ở vế phải, lấy cận dưới đúng của tỉ số theo $F$.

*Cận dưới.* Cho $f$ có giá hữu hạn và $\|f\| = 1$. Vì $|\langle Af, f \rangle| \leq \langle A|f|, |f| \rangle$, ta có thể giả sử $f \geq 0$. Đặt $\theta = \langle Af, f \rangle \geq 0$, và xét tổng
$$ I = \sum_{x \in G} \sum_{s \in S} |f(xs)^2 - f(x)^2| . $$

*Tổng $I$ lớn.* Với $t > 0$, đặt $F_t = \{ x : f(x)^2 > t \}$. Với một cặp $(x, s)$, số $|f(xs)^2 - f(x)^2|$ là độ dài của tập các $t > 0$ mà đúng một trong hai điểm $x$ và $xs$ thuộc $F_t$. Với một $t$ cố định, có $2|\partial F_t|$ cặp như vậy, vì mỗi cạnh được nhìn từ cả hai đầu mút. Do đó
$$ I = 2 \int_0^\infty |\partial F_t| \, dt \geq 2h \int_0^\infty |F_t| \, dt = 2h \sum_x f(x)^2 = 2h , \qquad h = h(G, S) . $$

*Tổng $I$ không quá lớn.* Ta có $|f(xs)^2 - f(x)^2| = |f(xs) - f(x)| \cdot (f(xs) + f(x))$. Khai triển các bình phương, và dùng $\sum_x f(xs)^2 = 1$ với mỗi $s$:
$$ \sum_{x, s} (f(xs) - f(x))^2 = 2|S|(1 - \theta) , \qquad \sum_{x, s} (f(xs) + f(x))^2 = 2|S|(1 + \theta) . $$
Theo bất đẳng thức Cauchy-Schwarz, $I \leq 2|S| \sqrt{(1 - \theta)(1 + \theta)}$.

Kết hợp hai ước lượng, ta được $h \leq |S| \sqrt{1 - \theta^2}$, nên $\theta^2 \leq 1 - \kappa^2$. Lấy cận trên đúng theo $f$, ta được $\|A\| \leq \sqrt{1 - \kappa^2}$. Bất đẳng thức thứ nhất trong @eq:amen-cheeger đúng vì $(1 - \frac12\kappa^2)^2 \geq 1 - \kappa^2$.
:::

::: theorem thm:amen-kesten (Tiêu chuẩn Kesten)
Cho $S$ là một tập phần tử sinh hữu hạn đối xứng của $G$, và cho $A$ là toán tử lấy trung bình trên $\ell^2(G)$. Các điều sau tương đương:

1. Nhóm $G$ là amenable;
2. Ta có $\|A\| = 1$;
3. Số $1$ thuộc phổ của $A$.

Đây là **tiêu chuẩn Kesten**.
:::

::: proof
Theo @thm:amen-cheeger, $\|A\| = 1$ khi và chỉ khi $\kappa = 0$, tức là khi và chỉ khi $h(G, S) = 0$. Nếu $1 \in \sigma(A)$, thì $\|A\| \geq 1$. Bây giờ cho $h(G, S) = 0$. Theo @eq:amen-indicator, cận trên đúng của $\langle Af, f \rangle$ trên các vectơ đơn vị ít nhất là $1$, và nó không quá $\|A\| \leq 1$. Cận trên đúng này thuộc phổ của một toán tử tự liên hợp (@thm:sptr-self-adjoint), nên $1 \in \sigma(A)$.
:::

Trong một nhóm amenable vô hạn, số $1$ thuộc phổ nhưng không phải là trị riêng: không hàm nào của $\ell^2(G)$ là điều hòa, trừ hàm $0$ (@lem:grow-laplacian). Trong một nhóm hữu hạn, các hàm hằng là các vectơ riêng.

## Chuẩn đối với nhóm tự do

::: proposition prop:amen-free-norm (Chuẩn đối với $F_2$)
Với $F_2$ và cơ sở $a, b$, trong đó $S = \{ a^{\pm 1}, b^{\pm 1} \}$, ta có $\|A\| = \frac{\sqrt3}{2} = 0.8660\dots$
:::

::: proof
*Cận trên.* Ở đây $h = 2$ và $|S| = 4$, nên $\kappa = \frac12$. Theo @thm:amen-cheeger, $\|A\| \leq \sqrt{1 - \frac14} = \frac{\sqrt3}{2}$.

*Cận dưới.* Với $n \geq 1$, đặt $f_n(x) = 3^{-|x|/2}$ khi $1 \leq |x| \leq n$, và $f_n(x) = 0$ với mọi $x$ khác. Có $4 \cdot 3^{k-1}$ từ có độ dài $k$. Vậy mỗi $k$ từ $1$ đến $n$ đóng góp $\frac43$ vào $\|f_n\|^2$, và $\|f_n\|^2 = \frac43 n$. Để tính $\langle Af_n, f_n \rangle$, ta lấy tổng trên các cạnh nối độ dài $k$ với độ dài $k + 1$, trong đó $1 \leq k < n$. Có $4 \cdot 3^k$ cạnh như vậy, và mỗi cạnh được nhìn từ cả hai đầu mút:
$$ \langle Af_n, f_n \rangle = \frac14 \cdot 2 \sum_{k=1}^{n-1} 4 \cdot 3^k \cdot 3^{-k/2} \cdot 3^{-(k+1)/2} = \frac{2}{\sqrt3}(n - 1) . $$
Vậy $\|A\| \geq \frac{2}{\sqrt3}(n - 1) \cdot \frac{3}{4n} = \frac{\sqrt3}{2} \big( 1 - \frac1n \big)$ với mỗi $n$.
:::

Nhóm tự do cho thấy rằng nói chung cận $\|A\| \leq \sqrt{1 - \kappa^2}$ không thể tốt hơn. Các số trong @eq:amen-cheeger là $0.125 \leq 0.1340 \leq 0.1340 \leq 0.5$.

*Một chứng minh thứ hai của cận trên.* Đặt $q(x) = 3^{-|x|/2}$ trên toàn bộ $F_2$ (@fig:amen-radial). Một đỉnh $x \neq 1$ có một đỉnh kề ngắn hơn và ba đỉnh kề dài hơn, nên
$$ (Aq)(x) = \tfrac14 \big( \sqrt3 + 3 \cdot \tfrac{1}{\sqrt3} \big) q(x) = \tfrac{\sqrt3}{2} \, q(x) . $$
Đỉnh $1$ có bốn đỉnh kề dài hơn, và $(Aq)(1) = \frac{1}{\sqrt3} \leq \frac{\sqrt3}{2}$. Vậy $q$ là một hàm dương với $Aq \leq \frac{\sqrt3}{2} q$ ở mọi nơi. Theo phép thử Schur (@prop:bop-schur), điều này cho $\|A\| \leq \frac{\sqrt3}{2}$. Hàm $q$ không thuộc $\ell^2(F_2)$, và các hàm $f_n$ là những phần hữu hạn của nó.

::: figure fig:amen-radial {fig=g17-amen-radial width=0.8}
Hàm $q(x) = 3^{-|x|/2}$ trên cây. Diện tích của một đĩa tỉ lệ với $q(x)^2 = 3^{-|x|}$. Tất cả các từ có cùng một độ dài $k \geq 1$ có tổng diện tích bằng $\frac43$ diện tích của đĩa tại $1$, nên tổng trên mọi độ dài là vô hạn.
:::

::: check chk:amen-kesten
1. Tính mọi số trong @eq:amen-cheeger cho một nhóm có hai phần tử, một lần với $S = \{ s \}$ và một lần với $S = \{ 1, s \}$. Trong trường hợp thứ nhất, số $-1$ có thuộc phổ không?
2. Cho $F_m$ có một cơ sở gồm $m$ phần tử. Tính $\kappa$ và cận trên của $\|A\|$ mà định lý cho.
3. Vì sao không được dùng $1_G$ làm hàm $f$ khi $G$ vô hạn?
:::
