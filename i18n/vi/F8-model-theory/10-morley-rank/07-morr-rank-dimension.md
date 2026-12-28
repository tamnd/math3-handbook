---
title: "Hạng là số chiều"
source: content/F8-model-theory/10-morley-rank/07-morr-rank-dimension.md
source_hash: "6dbe69f2"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng trên một tập cực tiểu mạnh, hạng Morley chính là số chiều, và rằng hạng này tính được trong các họ.

::: lemma lem:morr-algebraic-rank (Các thành phần đại số)
Cho $b$ và $c$ là hai bộ trong $\mathfrak{M}$ với $c \in \operatorname{acl}(A \cup b)$. Khi đó $\operatorname{MR}(b, c / A) = \operatorname{MR}(b / A)$.
:::

::: proof
Cho $\theta(x, y)$ là một công thức trên $A$ đúng tại $(b, c)$ và nói rằng có nhiều nhất $m$ bộ $y'$ thỏa mãn $\theta(x, y')$. Với mỗi công thức $\varphi(x) \in \operatorname{tp}(b/A)$, tập của $\varphi(x) \wedge \theta(x, y)$ có các thớ hữu hạn trên một tập con của tập của $\varphi$. Vậy hạng của nó không vượt quá $\operatorname{MR}(\varphi)$ theo phần 6 của @prop:morr-rank-rules, và ta được “$\leq$”. Với mỗi $\psi(x, y) \in \operatorname{tp}(b, c / A)$, công thức $\exists y \, \psi(x, y)$ thuộc $\operatorname{tp}(b/A)$, và hạng của công thức này không vượt quá $\operatorname{MR}(\psi)$ theo phần 5. Vậy ta được “$\geq$”.
:::

::: theorem thm:morr-rank-dimension (Hạng là số chiều)
Cho $D$ là một tập cực tiểu mạnh trong $\mathfrak{M}$, định nghĩa được trên $A \subseteq M$, và cho $a \in D^n$. Khi đó
$$ \operatorname{MR}(a / A) = \dim(a / A) . $$
Nói riêng, $\operatorname{MR}(D^n) = n$ và $\operatorname{MD}(D^n) = 1$. Nếu một tập định nghĩa được $X \subseteq D^n$ khác rỗng và định nghĩa được trên $A$, thì $\operatorname{MR}(X)$ là giá trị lớn nhất của $\dim(a/A)$ với $a$ là một bộ thuộc $X$, lấy trong một mở rộng sơ cấp.
:::

::: proof
Cả hai vế đều không thay đổi khi ta chuyển sang một mở rộng sơ cấp. Vậy ta giả sử rằng $\mathfrak{M}$ là $\kappa$-bão hòa với một $\kappa > \lvert A \rvert$ vô hạn nào đó (@cor:mtyp-saturated-size). Khi đó trong $D$ tồn tại các bộ $k$ phần tử độc lập trên $A \cup F$ với mỗi $k$ và mỗi tập hữu hạn $F \subseteq M$.

*Bước 1: $\operatorname{MR}(a/A) \geq \dim(a/A)$.* Đặt $k = \dim(a/A)$. Ta quy nạp theo $k$, đồng thời cho mọi $A$ và $n$. Trường hợp $k = 0$ đúng. Cho $k \geq 1$. Sau khi đổi thứ tự, ta có $a_1 \notin \operatorname{acl}(A)$, và khi đó $\dim(a / A \cup a_1) = k - 1$. Cho $X$ là một tập trên $A$ chứa $a$. Với $c \in D$, đặt $X_c = \{x \in X : x_1 = c\}$. Theo giả thiết quy nạp, $\operatorname{MR}(X_{a_1}) \geq k - 1$. Theo @lem:morr-independent-type, mỗi $c \in D \setminus \operatorname{acl}(A)$ có cùng kiểu trên $A$ với $a_1$. Vậy $\operatorname{MR}(X_c) \geq k - 1$ theo @prop:morr-rank-invariant. Có vô hạn $c$ như vậy, và các tập $X_c$ đôi một rời nhau. Vậy $\operatorname{MR}(X) \geq k$.

*Bước 2: $\operatorname{MR}(a/A) \leq \dim(a/A)$, và $D^k$ có hạng $k$ và bậc $1$.* Ta quy nạp theo $k$. Với $k = 0$, tập $D^0$ là một điểm. Giả sử $\operatorname{MR}(D^j) \leq j$ với mọi $j < k$. Cho $\dim(c/B) = j$ với một bộ $c$ trong $D$ và một tập $B \supseteq A$, cùng với một cơ sở $c'$ lấy trong các thành phần của $c$. Theo @lem:morr-algebraic-rank, ta được $\operatorname{MR}(c / B) = \operatorname{MR}(c' / B) \leq \operatorname{MR}(D^j) \leq j$ nếu $j < k$. Cho $X_0, X_1 \subseteq D^k$ là hai tập định nghĩa được rời nhau, định nghĩa được trên $B = A \cup F$ với $F$ hữu hạn. Mọi bộ $k$ phần tử độc lập trên $B$ có cùng kiểu trên $B$, nên một trong hai tập, chẳng hạn $X_0$, không chứa bộ nào như vậy. Vậy mỗi bộ trong $X_0$ có kiểu trên $B$ với hạng không vượt quá $k - 1$, và thuộc một tập trên $B$ có hạng không vượt quá $k - 1$. Hữu hạn tập trong số này phủ $X_0$: nếu không, công thức của $X_0$ và các phủ định của tất cả các công thức này tạo thành một kiểu bộ phận trên $B$, và một bộ trong $\mathfrak{M}$ sẽ thực hiện kiểu này. Vậy $\operatorname{MR}(X_0) \leq k - 1$. Do đó $D^k$ không chứa hai tập định nghĩa được rời nhau có hạng ít nhất là $k$. Từ đó $\operatorname{MR}(D^k) \leq k$, và cùng với bước 1 ta được hạng $k$ và bậc $1$. Bây giờ bất đẳng thức $\operatorname{MR}(c/B) \leq j$ cũng đúng với $j = k$.

*Khẳng định cuối.* Theo phần 2 của @prop:morr-type-formula, trong một mở rộng, $X$ chứa một bộ $a$ với $\operatorname{MR}(a/A) = \operatorname{MR}(X)$, và không có bộ nào trong $X$ có hạng trên $A$ lớn hơn.
:::

::: proposition prop:morr-rank-definable (Hạng trong các họ)
Cho $D$ là một tập cực tiểu mạnh trên $A \subseteq M$, và cho $\psi(x, y)$ là một công thức trên $A$ với $x = (x_1, \dots, x_n)$ trong $D^n$. Với mỗi $k \in \mathbb{N}$, có một công thức $\delta_k(y)$ trên $A$ sao cho trong mỗi mở rộng sơ cấp $\mathfrak{N}$ của $\mathfrak{M}$ và với mỗi $b$ trong $N$, ta có
$$ \mathfrak{N} \models \delta_k(b) \iff \operatorname{MR}(\psi(x, b)) \geq k . $$
:::

::: proof
Ta quy nạp theo $n$. Với $k = 0$, lấy $\exists x \, \psi$. Cho $n = 1$. Với $k = 1$, điều kiện nói rằng $\psi(x, b)$ có vô hạn nghiệm. Theo phần 3 của @prop:morr-sm-tests, điều này tương đương với việc có nhiều hơn $m$ nghiệm, với một số $m$ chỉ phụ thuộc vào $\psi$. Với $k \geq 2$, lấy một công thức sai.

Giả sử khẳng định đúng với $n$, và cho $\psi$ có các biến $x_1, x'$ với $x' = (x_2, \dots, x_{n+1})$. Gọi $X$ là tập của $\psi(x_1, x', b)$ và $X_c$ là phần của nó với $x_1 = c$. Với $k \geq 1$, ta khẳng định rằng $\operatorname{MR}(X) \geq k$ khi và chỉ khi

1. có một $c$ với $\operatorname{MR}(X_c) \geq k$, hoặc
2. có vô hạn $c$ với $\operatorname{MR}(X_c) \geq k - 1$.

Mỗi điều kiện trong hai điều kiện này đều cho $\operatorname{MR}(X) \geq k$, điều kiện thứ hai là do các tập $X_c$ đôi một rời nhau. Ngược lại, giả sử $\operatorname{MR}(X) \geq k$. Theo @thm:morr-rank-dimension, có một $a \in X$ trong một mở rộng với $\dim(a / A \cup b) \geq k$. Nếu $a_1 \in \operatorname{acl}(A \cup b)$, thì $\dim(a / A \cup b \cup a_1) \geq k$, và $c = a_1$ thỏa mãn điều kiện 1. Nếu không, số chiều này ít nhất là $k - 1$. Theo giả thiết quy nạp, tập $\{c : \operatorname{MR}(X_c) \geq k - 1\}$ định nghĩa được trên $A \cup b$, và nó chứa $a_1$. Vậy tập này vô hạn, và đó là điều kiện 2.

Theo giả thiết quy nạp, có các công thức $\delta'_k(x_1, y)$ và $\delta'_{k-1}(x_1, y)$ diễn đạt $\operatorname{MR}(X_c) \geq k$ và $\operatorname{MR}(X_c) \geq k - 1$. Trường hợp $n = 1$ diễn đạt “có vô hạn $c$”. Vậy hai điều kiện được cho bởi một công thức theo $b$.
:::

Chứng minh này cũng là một cách tính: cắt tập theo tọa độ thứ nhất, tìm hạng của các thớ, và đếm các thớ của mỗi hạng. Trong các lý thuyết khác, tập các $b$ với $\operatorname{MR}(\psi(x, b)) \geq k$ không nhất thiết định nghĩa được. Trong @ex:morr-minimal-not-strongly, “lớp của $b$ là vô hạn” không phải là một điều kiện bậc nhất.

::: corollary cor:morr-transcendence-degree (Hạng là bậc siêu việt)
Cho $K$ là một trường đóng đại số, $k \subseteq K$ là một trường con và $a \in K^n$. Khi đó
$$ \operatorname{MR}(a / k) = \operatorname{trdeg}_k k(a_1, \dots, a_n) . $$
:::

::: proof
Trường $K$ là cực tiểu mạnh (@ex:morr-sm-examples). Theo @thm:acfm-closure, tập $\operatorname{acl}(k \cup B)$ gồm các phần tử đại số trên trường $k(B)$. Vậy độc lập trên $k$ có nghĩa là độc lập đại số trên $k$, và một cơ sở của $\{a_1, \dots, a_n\}$ là một cơ sở siêu việt của $k(a_1, \dots, a_n)$ trên $k$. Bây giờ ta dùng @thm:morr-rank-dimension.
:::

::: example ex:morr-cubic (Một đường cong trên một đường thẳng)
Đặt $X = \{(x, y) \in \mathbb{C}^2 : y^2 = x^3 - x\}$. Phép chiếu xuống $x$ là toàn ánh lên $\mathbb{C}$. Thớ trên $x$ có hai điểm, trừ các thớ trên $x = 0, 1, -1$, mỗi thớ này có một điểm (@fig:morr-fibers). Vậy $\operatorname{MR}(X) = \operatorname{MR}(\mathbb{C}) = 1$ theo phần 6 của @prop:morr-rank-rules. Cách thứ hai dùng các trường: nếu $(x, y) \in X$ và $x$ siêu việt trên $\mathbb{Q}$, thì $y$ đại số trên $\mathbb{Q}(x)$, và bậc siêu việt của $\mathbb{Q}(x, y)$ là $1$.
:::

::: figure fig:morr-fibers {fig=f8-morr-fibers width=0.72}
Các điểm thực của $y^2 = x^3 - x$ trên đường thẳng thực. Trong $\mathbb{C}$, trên mỗi $x$ có một hoặc hai điểm của đường cong. Hình vẽ các điểm thực có các thớ rỗng, chẳng hạn trên $x = \frac{1}{2}$, nơi hai giá trị của $y$ không phải là số thực.
:::

Với một tập đóng bất khả quy $V$ trên $k$, bậc siêu việt lớn nhất của một điểm là số chiều của $V$ trong hình học đại số.

::: check chk:morr-rank-dimension

1. Cho $D$ là một tập cực tiểu mạnh. Tìm hạng của $\{(x, y, z) \in D^3 : x = y \text{ hoặc } y = z\}$ và bậc của nó.
2. Tính $\operatorname{MR}(a/\mathbb{Q})$ với $a = (\pi, \pi^2, \sqrt{2}) \in \mathbb{C}^3$.
3. Đặt $X_b = \{(x, y) \in \mathbb{C}^2 : b x = b y^2\}$. Với những $b$ nào thì $\operatorname{MR}(X_b) \geq 2$? Hãy làm theo hai điều kiện trong chứng minh của @prop:morr-rank-definable.
:::
