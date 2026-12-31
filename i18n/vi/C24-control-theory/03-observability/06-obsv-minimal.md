---
title: Các thể hiện cực tiểu
source: content/C24-control-theory/03-observability/06-obsv-minimal.md
source_hash: "c0526f98"
translator: agent
reviewed_by: ""
---

Hệ của @ex:obsv-cancel có số chiều trạng thái $2$, nhưng ma trận hữu tỉ $1/(s + 2)$ của nó cũng là ma trận hữu tỉ của hệ $x' = -2x + u$, $y = x$ có số chiều $1$. Cho một ma trận hữu tỉ $G$, những hệ nào có nó, và chúng có thể nhỏ đến mức nào? Mục này chỉ ra rằng mỗi ma trận hữu tỉ hợp thức đều đến từ một hệ, và các hệ nhỏ nhất chính là các hệ điều khiển được và quan sát được. Hai hệ bất kỳ trong số đó chỉ khác nhau bởi một phép đổi tọa độ.

## Mỗi ma trận hữu tỉ hợp thức có một thể hiện

Một hệ $(A, B, C, D)$ là một thể hiện của một ma trận $G$ cỡ $p \times m$ gồm các hàm hữu tỉ nếu $G(s) = C(sI - A)^{-1} B + D$ với mọi $s \in \mathbb{C}$ nằm ngoài một tập hữu hạn. Theo @eq:obsv-g, mỗi thể hiện cho một $G$ hợp thức. Điều ngược lại cũng đúng. Với một hàm hữu tỉ hợp thức, giới hạn tại vô cùng tồn tại, và ta viết $G(\infty)$ cho ma trận của các giới hạn này.

::: proposition prop:obsv-realization (Thể hiện của một ma trận hữu tỉ hợp thức) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $G$ là một ma trận cỡ $p \times m$ có các phần tử là những hàm hữu tỉ hợp thức với hệ số thực. Khi đó $G$ có một thể hiện với các ma trận thực. Một thể hiện được xây dựng như sau. Cho $D = G(\infty)$. Nếu $G = D$, lấy $n = 0$. Trong trường hợp ngược lại, cho $d(s) = s^r + a_{r-1} s^{r-1} + \dots + a_0$ là một mẫu số chung monic với hệ số thực của các phần tử của $G - D$, và viết
$$ G(s) - D = \frac{N_0 + N_1 s + \dots + N_{r-1} s^{r-1}}{d(s)} $$ {#eq:obsv-numerator}
với các ma trận thực $N_j$ cỡ $p \times m$. Đặt $n = rm$ và, với các khối cỡ $m \times m$,
$$ A = \begin{bmatrix} 0 & I & & \\ & \ddots & \ddots & \\ & & 0 & I \\ -a_0 I & -a_1 I & \cdots & -a_{r-1} I \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ \vdots \\ 0 \\ I \end{bmatrix} , $$ {#eq:obsv-block-companion}
và $C = \begin{bmatrix} N_0 & N_1 & \cdots & N_{r-1} \end{bmatrix}$.
:::

::: proof
Mỗi phần tử của $G$ có dạng $q/e$ với các đa thức thực và $\deg q \le \deg e$. Vậy giới hạn của nó tại vô cùng là thương của các hệ số cao nhất nếu hai bậc bằng nhau, và bằng $0$ trong trường hợp ngược lại. Vậy $D$ là thực. Khi đó mỗi phần tử của $G - D$ là một thương $q'/e$ của các đa thức thực với $\deg q' < \deg e$, và ta lấy nó ở dạng tối giản với $e$ monic. Một mẫu số chung $d$ như trong phát biểu tồn tại, chẳng hạn tích của tất cả các $e$ này. Với mọi $d$ như vậy và mỗi phần tử, $e$ chia hết $d$, nên phần tử đó là $q' (d/e) / d$. Tử số $q' (d/e)$ là một đa thức thực có bậc nhỏ hơn $\deg e + (r - \deg e) = r$. Gom các hệ số của $s^j$ vào ma trận $N_j$. Điều này cho @eq:obsv-numerator.

Cho $X(s)$ là ma trận cỡ $rm \times m$ với các khối $I, sI, \dots, s^{r-1} I$. Với mỗi hàng khối $i < r$ của $(sI - A) X(s)$, ta được $s \cdot s^{i-1} I - s^i I = 0$. Hàng khối cuối cùng là
$$ s \cdot s^{r-1} I + a_0 I + a_1 s I + \dots + a_{r-1} s^{r-1} I = d(s) I . $$
Vậy $(sI - A) X(s) = d(s) B$. Nếu $s$ không là trị riêng của $A$ và $d(s) \ne 0$, thì $(sI - A)^{-1} B = X(s) / d(s)$, và
$$ C (sI - A)^{-1} B = \frac{N_0 + N_1 s + \dots + N_{r-1} s^{r-1}}{d(s)} = G(s) - D . $$
Chỉ có hữu hạn giá trị $s$ bị loại ra, nên $(A, B, C, D)$ là một thể hiện của $G$.
:::

Với $m = p = 1$, ma trận $A$ là ma trận đồng hành của $d$, và $(A, B)$ là dạng điều khiển được của @thm:ctrb-companion. Với $m > 1$, thể hiện này có số chiều $rm$, và nó thường quá lớn, như @ex:obsv-two-entries cho thấy.

## Số chiều nhỏ nhất

Một thể hiện của $G$ là một **thể hiện cực tiểu** nếu không có thể hiện nào của $G$ có số chiều nhỏ hơn. Với một thể hiện có số chiều $n$ và một số nguyên $K \ge 1$, số này đếm các khối và không phải là một độ lợi, cho $\mathcal{O}_K$ là ma trận với các khối $C, CA, \dots, CA^{K-1}$, và cho $\mathcal{C}_K = [B, AB, \dots, A^{K-1} B]$. Theo @prop:obsv-external, các tham số Markov $h_k = CA^{k-1} B$ chỉ phụ thuộc vào $G$, và ma trận cỡ $Kp \times Km$ sau đây cũng vậy:
$$ H_{K,K} = \mathcal{O}_K \mathcal{C}_K , $$ {#eq:obsv-factor}
khối tại vị trí $(i, j)$ của nó là $C A^{i + j - 2} B = h_{i + j - 1}$.

::: theorem thm:obsv-minimal (Các thể hiện cực tiểu) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $(A, B, C, D)$ là một thể hiện của $G$ có số chiều $n$.

1. Nó cực tiểu khi và chỉ khi $(A, B)$ điều khiển được và $(C, A)$ quan sát được.
2. Cho $(\tilde A, \tilde B, \tilde C, \tilde D)$ là một thể hiện cực tiểu thứ hai của $G$. Khi đó $\tilde D = D$, và có đúng một ma trận khả nghịch $T$, ngay cả trong số các ma trận phức, với
$$ \tilde A = T A T^{-1} , \qquad \tilde B = T B , \qquad \tilde C = C T^{-1} . $$ {#eq:obsv-similar}
Ma trận $T$ này là thực.
:::

Chứng minh có bốn bước.

1. Nếu thể hiện không điều khiển được hoặc không quan sát được, thì phần tới được và thấy được của @thm:obsv-four-parts là một thể hiện của $G$ với số chiều nhỏ hơn.
2. Nếu nó điều khiển được và quan sát được, thì $H_{n,n}$ có hạng $n$, và $H_{n,n}$ chỉ phụ thuộc vào $G$, nên không có thể hiện nào của $G$ nhỏ hơn.
3. Với hai thể hiện điều khiển được và quan sát được, $T = (\tilde{\mathcal{O}}_n^{\mathsf T} \tilde{\mathcal{O}}_n)^{-1} \tilde{\mathcal{O}}_n^{\mathsf T} \mathcal{O}_n$ thỏa $T \mathcal{C}_n = \tilde{\mathcal{C}}_n$, và các tích dịch đi một bước cho @eq:obsv-similar.
4. Vì $\mathcal{C}_n$ có hạng $n$, phương trình $T \mathcal{C}_n = \tilde{\mathcal{C}}_n$ xác định $T$.

::: proof
*Bước 1.* Cho $(A, B)$ không điều khiển được hoặc $(C, A)$ không quan sát được. Khi đó $R \ne \mathbb{R}^n$ hoặc $N \ne 0$. Trong @thm:obsv-four-parts, cỡ của $A_{22}$ là $n_2 = \dim R - \dim (R \cap N)$. Nếu $R \ne \mathbb{R}^n$, thì $n_2 \le \dim R < n$. Nếu $R = \mathbb{R}^n$ và $N \ne 0$, thì $R \cap N = N$ và $n_2 = n - \dim N < n$. Theo @prop:obsv-external, hệ $(A_{22}, B_2, C_2, D)$ có số chiều $n_2$ có cùng ma trận hữu tỉ. Vậy thể hiện này không cực tiểu.

*Bước 2.* Cho $(A, B)$ điều khiển được và $(C, A)$ quan sát được, và cho $(\tilde A, \tilde B, \tilde C, \tilde D)$ là một thể hiện bất kỳ của $G$, có số chiều $\tilde n$. Nếu $n = 0$ thì không có gì phải chứng minh. Theo @prop:obsv-external, $CA^k B = \tilde C \tilde A^k \tilde B$ với mọi $k$, nên $\mathcal{O}_n \mathcal{C}_n = \tilde{\mathcal{O}}_n \tilde{\mathcal{C}}_n$, vì cả hai vế đều có các khối $h_{i + j - 1}$. Ở đây $\mathcal{O}_n = \mathcal{O}(C, A)$ có hạng $n$, nên nó là đơn ánh. Ngoài ra $\mathcal{C}_n = \mathcal{C}(A, B)$ có hạng $n$, nên ảnh của nó là $\mathbb{R}^n$. Do đó ảnh của $\mathcal{O}_n \mathcal{C}_n$ là $\mathcal{O}_n (\mathbb{R}^n)$, có số chiều $n$. Ma trận $\tilde{\mathcal{O}}_n \tilde{\mathcal{C}}_n$ phân tích qua $\mathbb{R}^{\tilde n}$, nên hạng của nó không quá $\tilde n$, và $n \le \tilde n$. Cùng với Bước 1, điều này chứng minh phần 1.

*Bước 3.* Cho cả hai thể hiện đều cực tiểu. Theo phần 1, cả hai đều điều khiển được và quan sát được, và chúng có cùng số chiều $n$. Theo @prop:obsv-external, $\tilde D = D$. Nếu $n = 0$, thì không còn gì phải chỉ ra, nên cho $n \ge 1$. Viết $\mathcal{O} = \mathcal{O}_n$, $\mathcal{C} = \mathcal{C}_n$, và tương tự với dấu ngã. Như trong Bước 2, $\mathcal{O} \mathcal{C} = \tilde{\mathcal{O}} \tilde{\mathcal{C}}$. Ma trận $\tilde{\mathcal{O}}^{\mathsf T} \tilde{\mathcal{O}}$ khả nghịch: nếu $\tilde{\mathcal{O}}^{\mathsf T} \tilde{\mathcal{O}} x = 0$, thì $|\tilde{\mathcal{O}} x|^2 = 0$ và $x = 0$. Vậy $L = (\tilde{\mathcal{O}}^{\mathsf T} \tilde{\mathcal{O}})^{-1} \tilde{\mathcal{O}}^{\mathsf T}$ thỏa $L \tilde{\mathcal{O}} = I$. Theo cùng cách đó, $Q = \mathcal{C}^{\mathsf T} (\mathcal{C} \mathcal{C}^{\mathsf T})^{-1}$ thỏa $\mathcal{C} Q = I$. Đặt $T = L \mathcal{O}$, một ma trận thực cỡ $n \times n$. Khi đó
$$ T \mathcal{C} = L \mathcal{O} \mathcal{C} = L \tilde{\mathcal{O}} \tilde{\mathcal{C}} = \tilde{\mathcal{C}} . $$
Tiếp theo, $\mathcal{O} \mathcal{C} = \tilde{\mathcal{O}} \tilde{\mathcal{C}} = \tilde{\mathcal{O}} T \mathcal{C}$, và nhân bên phải với $Q$ ta được $\mathcal{O} = \tilde{\mathcal{O}} T$. Vì $\mathcal{O}$ có hạng $n$, $T$ cũng vậy, và $T$ khả nghịch.

Khối tại vị trí $(i, j)$ của $\mathcal{O} A \mathcal{C}$ là $CA^{i + j - 1} B = h_{i + j}$, nên cũng có $\mathcal{O} A \mathcal{C} = \tilde{\mathcal{O}} \tilde A \tilde{\mathcal{C}}$. Thay $\mathcal{O} = \tilde{\mathcal{O}} T$ và $\tilde{\mathcal{C}} = T \mathcal{C}$ vào:
$$ \tilde{\mathcal{O}} \, T A \, \mathcal{C} = \tilde{\mathcal{O}} \, \tilde A T \, \mathcal{C} . $$
Nhân bên trái với $L$ và bên phải với $Q$: $TA = \tilde A T$. Cột khối đầu tiên của $T \mathcal{C} = \tilde{\mathcal{C}}$ nói rằng $TB = \tilde B$, và hàng khối đầu tiên của $\mathcal{O} = \tilde{\mathcal{O}} T$ nói rằng $C = \tilde C T$. Đây là @eq:obsv-similar.

*Bước 4.* Cho một ma trận phức khả nghịch $T'$ thỏa @eq:obsv-similar. Khi đó $T' A^k B = \tilde A^k T' B = \tilde A^k \tilde B$ với mỗi $k$, nên $T' \mathcal{C} = \tilde{\mathcal{C}} = T \mathcal{C}$. Nhân bên phải với $Q$: $T' = T$.
:::

::: example ex:obsv-two-entries (Hai phần tử với hai mẫu số)
Lấy $G(s) = \begin{bmatrix} 1/(s + 1) & 1/(s + 2) \end{bmatrix}$, với $p = 1$ và $m = 2$. Ở đây $D = 0$, $d(s) = (s + 1)(s + 2) = s^2 + 3s + 2$, và tử số là $\begin{bmatrix} s + 2 & s + 1 \end{bmatrix} = N_0 + N_1 s$ với $N_0 = \begin{bmatrix} 2 & 1 \end{bmatrix}$ và $N_1 = \begin{bmatrix} 1 & 1 \end{bmatrix}$. @prop:obsv-realization cho thể hiện có số chiều $4$
$$ A = \begin{bmatrix} 0 & I \\ -2I & -3I \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ I \end{bmatrix} , \qquad C = \begin{bmatrix} 2 & 1 & 1 & 1 \end{bmatrix} , $$
với các khối cỡ $2 \times 2$. Hệ với $A' = \operatorname{diag}(-1, -2)$, $B' = I$ và $C' = \begin{bmatrix} 1 & 1 \end{bmatrix}$ có cùng $G$. Nó điều khiển được vì $B' = I$, và quan sát được vì $\mathcal{O}(C', A')$ có các hàng $(1, 1)$ và $(-1, -2)$ và định thức $-1$. Theo @thm:obsv-minimal nó cực tiểu, nên số chiều nhỏ nhất là $2$. Thể hiện có số chiều $4$ điều khiển được, nên nó phải không quan sát được: ma trận của tính quan sát được của nó có hạng $2$.
:::

::: example ex:obsv-two-forms (Hai thể hiện cực tiểu và ma trận nối chúng)
Hàm $1/((s + 1)(s + 2))$ có thể hiện $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$, $b = e_2$, $c = \begin{bmatrix} 1 & 0 \end{bmatrix}$ theo @prop:obsv-realization, và thể hiện $\tilde A = \operatorname{diag}(-1, -2)$, $\tilde b = (1, 1)$, $\tilde c = \begin{bmatrix} 1 & -1 \end{bmatrix}$, vì $1/(s + 1) - 1/(s + 2) = 1/((s + 1)(s + 2))$. Cả hai đều có số chiều $2$, và cả hai đều điều khiển được và quan sát được. Ở đây $\mathcal{O}(c, A) = I$, và $\mathcal{O}(\tilde c, \tilde A)$ có các hàng $(1, -1)$ và $(-1, 2)$. Chứng minh cho $T = \tilde{\mathcal{O}}^{-1} \mathcal{O}$, nên
$$ T = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix} , \qquad T^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix} . $$
Kiểm tra: $T b = (1, 1) = \tilde b$, $c T^{-1} = \begin{bmatrix} 1 & -1 \end{bmatrix} = \tilde c$, và $T A T^{-1} = \operatorname{diag}(-1, -2) = \tilde A$. Các cột của $T^{-1}$ là các vectơ riêng của $A$ ứng với $-1$ và $-2$.
:::

Không có tính cực tiểu thì cả hai kết luận của phần 2 đều sai.

::: example ex:obsv-not-similar (Các thể hiện không cực tiểu)
Các hệ $\bigl( \operatorname{diag}(-2, -1), e_1, \begin{bmatrix} 1 & 0 \end{bmatrix} \bigr)$ và $\bigl( \operatorname{diag}(-2, 5), (1, 1), \begin{bmatrix} 1 & 0 \end{bmatrix} \bigr)$ đều có hàm hữu tỉ $1/(s + 2)$ và số chiều $2$. Hệ thứ nhất không điều khiển được, và hệ thứ hai không quan sát được. Các ma trận $A$ của chúng có các trị riêng khác nhau, nên không có $T$ nào nối chúng. Ngoài ra, với hệ thứ nhất và chính nó, mỗi $T = \operatorname{diag}(1, \tau)$ với $\tau \ne 0$ đều thỏa @eq:obsv-similar, nên $T$ không duy nhất.
:::

::: check chk:obsv-minimal
1. Các hệ $(1, 1, 3, 0)$ và $(1, 3, 1, 0)$ có số chiều $1$ đều là thể hiện của $3/(s - 1)$. Tìm ma trận $T$ của @thm:obsv-minimal.
2. Viết thể hiện của @prop:obsv-realization cho $G(s) = (2s + 3)/(s^2 + 3s + 2) + 1$. Nó có cực tiểu không?
3. Cho $(A, B, C, D)$ là một thể hiện cực tiểu. Những ma trận khả nghịch $T$ nào thỏa $TAT^{-1} = A$, $TB = B$ và $CT^{-1} = C$?
:::
