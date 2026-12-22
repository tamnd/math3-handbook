---
title: Tương đương
source: content/F6-category-theory/03-equivalences/03-eqv-equivalence.md
source_hash: "deaba361"
translator: agent
reviewed_by: ""
---

Một đẳng cấu phạm trù đòi hỏi $G \circ F = 1$ và $F \circ G = 1$. Một tương đương chỉ đòi hỏi các đẳng thức này sai khác một đẳng cấu tự nhiên.

## Định nghĩa

::: definition def:eqv-equivalence (Tương đương phạm trù)
Một **tương đương phạm trù** từ $\mathcal{C}$ đến $\mathcal{D}$ là một hàm tử $F \colon \mathcal{C} \to \mathcal{D}$ cùng với một hàm tử $G \colon \mathcal{D} \to \mathcal{C}$ và các đẳng cấu tự nhiên
$$ \eta \colon 1_{\mathcal{C}} \Rightarrow G \circ F , \qquad \varepsilon \colon F \circ G \Rightarrow 1_{\mathcal{D}} . $$
Khi đó $G$ là một tương đương nghịch đảo của $F$. Khi có các dữ liệu như vậy, $\mathcal{C}$ và $\mathcal{D}$ là **các phạm trù tương đương**, và ta viết $\mathcal{C} \simeq \mathcal{D}$.
:::

::: lean def:eqv-equivalence
:::

Vậy với mỗi vật $X$ của $\mathcal{C}$ có một đẳng cấu $\eta_X \colon X \to G(F(X))$, và với mỗi cấu xạ $f \colon X \to X'$, hình vuông $G(F(f)) \circ \eta_X = \eta_{X'} \circ f$ giao hoán. Tương tự, $\varepsilon_Y \colon F(G(Y)) \to Y$ là một đẳng cấu với mỗi $Y$ của $\mathcal{D}$, tự nhiên theo $Y$. Một đẳng cấu phạm trù là một tương đương có $\eta$ và $\varepsilon$ là các phép biến đổi đồng nhất.

Các grupoit cho ví dụ đầu tiên. Với $n \ge 0$, gọi $\mathcal{B}_n$ là phạm trù có các vật là các tập có $n$ phần tử và có các cấu xạ là các song ánh. Nó là một grupoit (@ex:cat-groupoids). Đặt $[n] = \{1, \dots, n\}$, và gọi $\mathsf{B}S_n$ là phạm trù một vật $\ast$ của nhóm đối xứng. @fig:eqv-equivalence cho thấy trường hợp $n = 2$.

::: example ex:eqv-bijections (Các tập có n phần tử và nhóm đối xứng)
Các phạm trù $\mathcal{B}_n$ và $\mathsf{B}S_n$ tương đương với nhau. Cho $F \colon \mathsf{B}S_n \to \mathcal{B}_n$ biến $\ast$ thành $[n]$ và biến mỗi hoán vị $\sigma$ thành chính nó. Theo chiều ngược lại, với mỗi tập $X$ có $n$ phần tử, ta chọn một song ánh $\varphi_X \colon X \to [n]$, tức một cách đánh số $X$, với $\varphi_{[n]} = 1_{[n]}$. Đặt $G(X) = \ast$ và $G(f) = \varphi_Y \circ f \circ \varphi_X^{-1}$ với $f \colon X \to Y$. Khi đó $G$ giữ nguyên các cấu xạ đồng nhất và các hợp thành, vì các nhân tử $\varphi_Y^{-1} \circ \varphi_Y$ ở giữa triệt tiêu nhau.

Ở đây $G \circ F = 1$, vì $\varphi_{[n]}$ là ánh xạ đồng nhất, nên $\eta$ là phép biến đổi đồng nhất. Tiếp theo, $F(G(X)) = [n]$. Đặt $\varepsilon_X = \varphi_X^{-1} \colon [n] \to X$. Với $f \colon X \to Y$,
$$ \varepsilon_Y \circ F(G(f)) = \varphi_Y^{-1} \circ \varphi_Y \circ f \circ \varphi_X^{-1} = f \circ \varepsilon_X , $$
nên $\varepsilon$ tự nhiên, và mỗi thành phần là một song ánh.
:::

::: figure fig:eqv-equivalence {fig=f6-eqv-equivalence width=0.85}
Tương đương giữa $\mathsf{B}S_2$ và các tập có hai phần tử, trên ba tập $\{1, 2\}$, $\{1, 3\}$ và $\{2, 3\}$. Bên trái: vật duy nhất $\ast$ cùng phép đổi chỗ $s$. Bên phải: ba tập và một số song ánh giữa chúng. Mũi tên nét đứt là $F$, biến $s$ thành phép đổi chỗ $F(s)$ của $\{1, 2\}$. Các mũi tên màu xám là các thành phần $\varepsilon_X$. Chương trình dựng cả $18$ song ánh giữa ba tập, rồi kiểm tra rằng $G$ là một hàm tử và mỗi hình vuông tự nhiên của $\varepsilon$ đều giao hoán.
:::

Hàm tử $F$ không phải là một đẳng cấu phạm trù khi $n \ge 1$, vì $\mathcal{B}_n$ có nhiều vật. Cùng chứng minh đó chỉ ra rằng một grupoit khác rỗng trong đó mọi vật đều đẳng cấu với nhau được xác định, sai khác tương đương, bởi nhóm tự đẳng cấu của một vật bất kỳ của nó (@exr:eqv-groupoid-connected).

## Ma trận và không gian

::: theorem thm:eqv-mat-vect (Ma trận và không gian tương đương với nhau)
Hàm tử $M \colon \mathrm{Mat}_K \to \mathsf{FinVect}_K$ biến $n$ thành $K^n$ và biến $A$ thành $x \mapsto Ax$ là một tương đương phạm trù. Vậy $\mathrm{Mat}_K \simeq \mathsf{FinVect}_K$.
:::

::: proof
Ta chọn một cơ sở có thứ tự $b^V = (b_1, \dots, b_n)$ cho mỗi không gian hữu hạn chiều $V$, với cơ sở chính tắc cho mỗi $K^n$. Đặt $G(V) = \dim V$. Với một ánh xạ tuyến tính $T \colon V \to W$, gọi $G(T)$ là ma trận của $T$ trong các cơ sở đã chọn: cột thứ $j$ của nó chứa các tọa độ của $T(b^V_j)$ trong cơ sở $b^W$. Ma trận của một hợp thành là tích các ma trận, và ma trận của $1_V$ là ma trận đơn vị (A1, @thm:composition-matrix, chứng minh ở đó đúng với mọi cơ sở trên mọi trường). Vậy $G$ là một hàm tử.

Cơ sở của các không gian $K^n$ là các cơ sở chính tắc, nên $G(M(A)) = A$ và $G \circ M = 1$. Tiếp theo, $M(G(V)) = K^n$ với $n = \dim V$. Gọi $\varepsilon_V \colon K^n \to V$ là ánh xạ $x \mapsto x_1 b^V_1 + \dots + x_n b^V_n$; đây là một đẳng cấu. Với $T \colon V \to W$ có ma trận $A = G(T)$, cả hai ánh xạ $\varepsilon_W \circ M(A)$ và $T \circ \varepsilon_V$ đều biến vectơ cơ sở chính tắc $e_j$ thành $T(b^V_j) = \sum_i A_{ij} b^W_i$. Vậy chúng bằng nhau, $\varepsilon$ tự nhiên, và nó là một đẳng cấu tự nhiên $M \circ G \Rightarrow 1$.
:::

::: lean thm:eqv-mat-vect
:::

Chứng minh chọn cùng lúc một cơ sở cho mọi không gian hữu hạn chiều. Các không gian này tạo thành một lớp thực sự, nên đây là một phép chọn trên một lớp, điều mà ZFC không cung cấp. Như phần lớn các sách về phạm trù, cuốn sách này cho phép điều đó. Một cách là dùng tiên đề chọn toàn cục. Một cách khác là làm việc trong một vũ trụ $U$ (@sec:cat-size), ở đó lớp này trở thành một tập và tiên đề chọn thông thường áp dụng được. Trong thực hành, phép chọn này là phép chọn quen thuộc: để tính toán với một ánh xạ tuyến tính, hãy chọn các cơ sở và làm việc với ma trận.

## Tiền thứ tự và tập sắp thứ tự bộ phận

Một tiền thứ tự $P$ là một phạm trù có nhiều nhất một cấu xạ từ $x$ đến $y$ (@ex:cat-preorder-category). Hai phần tử đẳng cấu với nhau khi $x \le y$ và $y \le x$ (@prop:cat-poset-iso). Ta viết $x \sim y$ cho điều này. Đó là một quan hệ tương đương, và thứ tự chuyển xuống tập thương $P/{\sim}$: đặt $[x] \le [y]$ khi $x \le y$. Thứ tự này được xác định tốt, vì $x' \le x \le y \le y'$ với $x' \sim x$ và $y \sim y'$. Đó là một thứ tự bộ phận, vì $[x] \le [y] \le [x]$ cho $x \sim y$. @fig:eqv-preorder cho thấy một ví dụ.

::: example ex:eqv-preorder (Một tiền thứ tự tương đương với một tập sắp thứ tự bộ phận)
Cho $F \colon P \to P/{\sim}$ là ánh xạ thương $x \mapsto [x]$. Nó đơn điệu, nên nó là một hàm tử. Chọn một đại diện $r(c)$ trong mỗi lớp $c$, và cho $G \colon P/{\sim} \to P$ là $c \mapsto r(c)$. Nó đơn điệu, vì $[x] \le [y]$ cho $r[x] \sim x \le y \sim r[y]$. Khi đó $F \circ G$ là hàm tử đồng nhất của $P/{\sim}$. Và $G(F(x)) = r[x] \sim x$, nên có một đẳng cấu $\eta_x \colon x \to r[x]$. Trong một tiền thứ tự, mọi hình vuông đều giao hoán, vì mỗi tập hom có nhiều nhất một phần tử. Vậy $\eta$ tự nhiên, và $P \simeq P/{\sim}$.
:::

::: figure fig:eqv-preorder {fig=f6-eqv-preorder width=0.8}
Tiền thứ tự trên $\{-2, -1, 0, 1, 2\}$ với $x \le y$ khi $|x| \le |y|$. Bên trái: các lớp phần tử đẳng cấu của nó, $\{0\}$, $\{-1, 1\}$ và $\{-2, 2\}$, với các mũi tên theo cả hai chiều bên trong mỗi lớp. Bên phải: tập sắp thứ tự bộ phận của các lớp, tức xích $0 < 1 < 2$. Chương trình kiểm tra rằng quan hệ này là một tiền thứ tự, tính các lớp, rồi kiểm tra rằng thứ tự trên các lớp được xác định tốt và là một xích.
:::

## Tương đương là một quan hệ tương đương

::: proposition prop:eqv-inverse (Tương đương nghịch đảo)
Nếu $(F, G, \eta, \varepsilon)$ là một tương đương từ $\mathcal{C}$ đến $\mathcal{D}$ thì $(G, F, \varepsilon^{-1}, \eta^{-1})$ là một tương đương từ $\mathcal{D}$ đến $\mathcal{C}$. Mỗi hàm tử đồng nhất là một tương đương.
:::

::: proof
Nghịch đảo của một đẳng cấu tự nhiên là tự nhiên (@thm:fnt-componentwise-iso). Vậy $\varepsilon^{-1} \colon 1_{\mathcal{D}} \Rightarrow F \circ G$ và $\eta^{-1} \colon G \circ F \Rightarrow 1_{\mathcal{C}}$ là các đẳng cấu tự nhiên, đúng như định nghĩa đòi hỏi khi vai trò của $F$ và $G$ được hoán đổi. Với hàm tử đồng nhất, lấy $G = 1$ và lấy các phép biến đổi đồng nhất làm $\eta$ và $\varepsilon$.
:::

::: lean prop:eqv-inverse
:::

::: proposition prop:eqv-compose (Hợp thành của các tương đương)
Cho $(F, G, \eta, \varepsilon)$ là một tương đương từ $\mathcal{C}$ đến $\mathcal{D}$ và $(F', G', \eta', \varepsilon')$ là một tương đương từ $\mathcal{D}$ đến $\mathcal{E}$. Khi đó $F' \circ F$ là một tương đương từ $\mathcal{C}$ đến $\mathcal{E}$, với tương đương nghịch đảo $G \circ G'$.
:::

::: proof
Với $X$ trong $\mathcal{C}$, đặt $\theta_X = G(\eta'_{F(X)}) \circ \eta_X \colon X \to G G' F' F (X)$. Đây là một hợp thành của các đẳng cấu, vì $G$ giữ nguyên các đẳng cấu (@prop:fnt-preserves-iso). Với $f \colon X \to Y$, tính tự nhiên của $\eta'$ tại $F(f)$ và của $\eta$ tại $f$ cho
$$ G G' F' F(f) \circ G(\eta'_{F(X)}) \circ \eta_X = G(\eta'_{F(Y)}) \circ G F(f) \circ \eta_X = G(\eta'_{F(Y)}) \circ \eta_Y \circ f . $$
Vậy $\theta$ là một đẳng cấu tự nhiên $1_{\mathcal{C}} \Rightarrow (G \circ G') \circ (F' \circ F)$. Tương tự, $\varepsilon'_Z \circ F'(\varepsilon_{G'(Z)})$ là một đẳng cấu tự nhiên $(F' \circ F) \circ (G \circ G') \Rightarrow 1_{\mathcal{E}}$.
:::

::: lean prop:eqv-compose
:::

Vậy $\simeq$ có tính phản xạ, đối xứng và bắc cầu. Mệnh đề này cũng nói rằng tương đương $\mathrm{Mat}_K \simeq \mathsf{FinVect}_K$ và tương đương giữa một tiền thứ tự với tập sắp thứ tự bộ phận các lớp của nó có thể được kết hợp với bất kỳ tương đương nào khác.

::: check chk:eqv-equivalence
1. Trong @ex:eqv-preorder, cho $P$ là tập các số nguyên với $x \le y$ khi $|x| \le |y|$. $P/{\sim}$ là gì? Hai cách chọn có thể có của $G$ trên lớp của $5$ là gì?
2. Trong chứng minh của @thm:eqv-mat-vect, cho $V$ là không gian các đa thức bậc nhỏ hơn $2$ trên $\mathbb{R}$ với cơ sở $(1, t)$, và $T$ là phép lấy đạo hàm $V \to V$. $G(T)$ là gì?
3. Chứng minh rằng một phạm trù tương đương với một grupoit là một grupoit.
:::
