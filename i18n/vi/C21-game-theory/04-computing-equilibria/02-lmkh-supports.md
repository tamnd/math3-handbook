---
title: "Giá và các trò chơi không suy biến"
source: content/C21-game-theory/04-computing-equilibria/02-lmkh-supports.md
source_hash: "afa8c407"
translator: agent
reviewed_by: ""
---

Phép đếm của @sec:lmkh-opening cần hai sự kiện: hai giá của một cân bằng có cùng cỡ, và một cặp giá mang nhiều nhất một cân bằng. Cả hai sự kiện đều sai với một số trò chơi, và mục này gọi tên các trò chơi mà với chúng hai sự kiện đúng. Với một chiến lược hỗn hợp $x \in \Delta_m$ của người chơi hàng, cho $\mathrm{BR}_2(x) = \{ j : (B^{\mathsf T} x)_j = \max_l \, (B^{\mathsf T} x)_l \}$ là tập các phản ứng tốt nhất thuần của người chơi cột. Với $y \in \Delta_n$, cho $\mathrm{BR}_1(y) = \{ i : (A y)_i = \max_l \, (A y)_l \}$. Giá của chiến lược $x$ là $\operatorname{supp} x = \{ i : x_i > 0 \}$.

::: definition def:lmkh-nondegenerate (Trò chơi không suy biến) {lean="none: không dự định nối với Lean"}
Một trò chơi hai ma trận $(A, B)$ là một **trò chơi hai ma trận không suy biến**, gọi tắt là không suy biến, nếu $|\mathrm{BR}_2(x)| \le |\operatorname{supp} x|$ với mọi $x \in \Delta_m$ và $|\mathrm{BR}_1(y)| \le |\operatorname{supp} y|$ với mọi $y \in \Delta_n$. Nói cách khác: không chiến lược hỗn hợp nào có giá cỡ $k$ lại có nhiều hơn $k$ phản ứng tốt nhất thuần. Một trò chơi không phải là không suy biến thì là suy biến.
:::

Với một chiến lược thuần, điều kiện nói rằng phản ứng tốt nhất là duy nhất. Vậy một trò chơi là suy biến nếu một hàng nào đó của $B$ có hai phần tử lớn nhất bằng nhau, hoặc một cột nào đó của $A$ có hai phần tử lớn nhất bằng nhau. Trong trò chơi @eq:lmkh-opening-game, các hàng của $B$ có các phần tử lớn nhất $4$, $4$ và $4$, mỗi phần tử xuất hiện một lần, và các cột của $A$ có $3$, $4$ và $4$, mỗi phần tử xuất hiện một lần. Điều kiện cho mọi chiến lược hỗn hợp khó kiểm tra hơn, và @sec:lmkh-polytopes biến nó thành một phép kiểm tra hữu hạn trên các đỉnh của hai đa diện lồi. @exr:lmkh-degenerate cho một trò chơi suy biến có vô hạn cân bằng.

::: proposition prop:lmkh-supports (Các giá trong một trò chơi không suy biến) {lean="none: không dự định nối với Lean"}
Cho $(A, B)$ là một trò chơi hai ma trận $m \times n$ không suy biến.

1. Nếu $(x, y)$ là một cân bằng, thì $|\operatorname{supp} x| = |\operatorname{supp} y|$.
2. Cho $I \subseteq [m]$ và $J \subseteq [n]$ với $|I| = |J|$. Có nhiều nhất một $x \in \Delta_m$ với $\operatorname{supp} x = I$ và $J \subseteq \mathrm{BR}_2(x)$, và có nhiều nhất một $y \in \Delta_n$ với $\operatorname{supp} y = J$ và $I \subseteq \mathrm{BR}_1(y)$.
3. Vậy mỗi cặp $(I, J)$ mang nhiều nhất một cân bằng có các giá này, và trò chơi có nhiều nhất $\sum_{k} \binom{m}{k} \binom{n}{k}$ cân bằng, một số hữu hạn.
:::

::: proof
Phần 1. Theo @prop:sgam-support, mọi cột trong $\operatorname{supp} y$ là một phản ứng tốt nhất với $x$, nên $|\operatorname{supp} y| \le |\mathrm{BR}_2(x)| \le |\operatorname{supp} x|$ theo tính không suy biến. Tương tự, $|\operatorname{supp} x| \le |\mathrm{BR}_1(y)| \le |\operatorname{supp} y|$.

Phần 2. Cho $k = |I| = |J|$, và giả sử $x \ne x'$ cùng có giá $I$ và cùng có mọi cột của $J$ trong các phản ứng tốt nhất của chúng. Cho $v$ và $v'$ là các lợi ích tốt nhất của người chơi cột đối với $x$ và $x'$. Với một số thực $t$, đặt
$$ x(t) = x + t (x' - x) , \qquad w(t) = v + t (v' - v) . $$
Với mỗi $j \in J$, lợi ích $(B^{\mathsf T} x(t))_j$ là affine theo $t$, bằng $v$ tại $t = 0$ và bằng $v'$ tại $t = 1$, nên nó bằng $w(t)$ với mọi $t$. Cho $T$ là tập các $t \ge 1$ sao cho $x(t) \ge 0$ và $(B^{\mathsf T} x(t))_l \le w(t)$ với mọi $l \in [n]$. Mỗi điều kiện này là affine theo $t$, nên $T$ là một khoảng đóng, và $1 \in T$. Vectơ $x' - x$ khác $0$ và các tọa độ của nó có tổng bằng $0$, nên nó có một tọa độ âm, và $x(t) \ge 0$ sai khi $t$ lớn. Vậy $T$ có một điểm lớn nhất $t^*$. Với $t \in T$, vectơ $x(t)$ có các tọa độ không âm với tổng bằng $1$, nên nó là một chiến lược hỗn hợp, giá của nó nằm trong $I$, và các cột của $J$ cho nó lợi ích tốt nhất $w(t)$.

Tại $t^*$, một điều kiện nào đó xảy ra dấu bằng và sai với mọi $t$ lớn hơn. Các điều kiện $x_i(t) \ge 0$ với $i \notin I$, khi đó $x_i(t) = 0$, và các điều kiện với $l \in J$ đúng với mọi $t$, nên chúng không phải là điều kiện này. Vậy một trong hai trường hợp xảy ra. Hoặc $x_i(t^*) = 0$ với một $i \in I$ nào đó. Khi đó $x(t^*)$ có giá cỡ nhiều nhất $k - 1$ và có ít nhất $k$ phản ứng tốt nhất, là các cột của $J$. Hoặc $(B^{\mathsf T} x(t^*))_l = w(t^*)$ với một $l \notin J$ nào đó. Khi đó $x(t^*)$ có giá cỡ nhiều nhất $k$ và có ít nhất $k + 1$ phản ứng tốt nhất. Cả hai trường hợp đều mâu thuẫn với tính không suy biến, nên $x = x'$. Chứng minh cho $y$ là như vậy, với vai trò của hai người chơi đổi cho nhau.

Phần 3. Cho $(x, y)$ và $(x', y')$ là các cân bằng có các giá $I$ và $J$. Theo @prop:sgam-support, $J \subseteq \mathrm{BR}_2(x) \cap \mathrm{BR}_2(x')$ và $I \subseteq \mathrm{BR}_1(y) \cap \mathrm{BR}_1(y')$, và $|I| = |J|$ theo phần 1. Theo phần 2, $x = x'$ và $y = y'$. Có $\binom{m}{k} \binom{n}{k}$ cặp với $|I| = |J| = k$.
:::

Chứng minh cho thêm một chút. Nếu $(I, J)$ mang một cân bằng $(x, y)$ với $|I| = |J| = k$, thì $k + 1$ phương trình tuyến tính
$$ \sum_{i \in I} B_{ij} x_i = v \ \ (j \in J) , \qquad \sum_{i \in I} x_i = 1 $$ {#eq:lmkh-indifference}
theo $k + 1$ ẩn $x_i$ ($i \in I$) và $v$ có đúng một nghiệm. Nếu không, các nghiệm tạo thành một đường thẳng hoặc một tập lớn hơn, và các cột của $J$ cho lợi ích bằng nhau tại mỗi điểm của nó. Theo tính không suy biến, $\mathrm{BR}_2(x) = J$, nên các cột nằm ngoài $J$ kém hơn thực sự tại $x$. Các điểm của đường thẳng gần $x$ có giá $I$ và, theo tính liên tục, không có phản ứng tốt nhất nào nằm ngoài $J$. Chúng mâu thuẫn với phần 2. Điều tương tự đúng với các phương trình của người chơi cột. Vậy một thuật toán có thể bỏ qua một cặp mà các phương trình của nó không có nghiệm duy nhất.

::: algorithm alg:lmkh-support-enumeration (Liệt kê giá) {lean="none: thuật toán không được hình thức hóa"}
Đầu vào: một trò chơi hai ma trận $m \times n$ không suy biến $(A, B)$ với các phần tử hữu tỉ.
1. với $k = 1, \dots, \min(m, n)$, và với mỗi $I \subseteq [m]$ và $J \subseteq [n]$ với $|I| = |J| = k$:
2. | giải @eq:lmkh-indifference để tìm $x$ và $v$, và giải cùng các phương trình với $A$ để tìm $y$ và $u$
3. | nếu cả hai nghiệm là duy nhất, $x_i > 0$ trên $I$, $y_j > 0$ trên $J$, $\max_l (A y)_l = u$ và $\max_l (B^{\mathsf T} x)_l = v$:
4. | | xuất $(x, y)$
:::

Theo @prop:sgam-support, mỗi kết quả xuất ra là một cân bằng, và theo @prop:lmkh-supports, mỗi cân bằng được xuất ra đúng một lần. Vậy @alg:lmkh-support-enumeration liệt kê mọi cân bằng của một trò chơi không suy biến, và nó cho thấy một lần nữa rằng số cân bằng là hữu hạn. Ta gọi phương pháp này là **liệt kê giá**. Chương trình của chương này có phương pháp này trong số học hữu tỉ chính xác, và thân vòng lặp của nó ngắn.

```go file=examples/C21/lemke/lemke.go region=support
xI, ok1 := mix(I, J, func(i, j int) *big.Rat { return g.B[i][j] })
yJ, ok2 := mix(J, I, func(j, i int) *big.Rat { return g.A[i][j] })
if !ok1 || !ok2 {
    continue
}
e := Equilibrium{make([]*big.Rat, m), make([]*big.Rat, n)}
for i := range e.X {
    e.X[i] = new(big.Rat)
}
for j := range e.Y {
    e.Y[j] = new(big.Rat)
}
for c, i := range I {
    e.X[i].Set(xI[c])
}
for c, j := range J {
    e.Y[j].Set(yJ[c])
}
if IsEquilibrium(g, e) { // no strategy outside the supports does better
    out = append(out, e)
}
```

Chi phí phụ thuộc vào mô hình. Lấy một trò chơi $n \times n$ với các phần tử nguyên, và đếm các phép tính số học trên các số hữu tỉ. Một cặp cỡ $k$ tốn hai hệ gồm $k + 1$ phương trình, mà phép khử Gauss giải bằng $O(k^3)$ phép tính, và phép kiểm tra ở bước 3 tốn thêm $O(n^2)$. Theo @sec:lmkh-opening, có $\binom{2n}{n} - 1 \ge 4^n / (2n + 1) - 1$ cặp, và thuật toán thử từng cặp. Một dạng dừng lại ở cân bằng đầu tiên cũng thử mọi cặp nếu cân bằng duy nhất có các giá cuối cùng của vòng lặp, và @exr:lmkh-late-support yêu cầu tìm một trò chơi như vậy. Vậy trong trường hợp xấu nhất, chi phí có bậc $4^n$ hệ tuyến tính, sai khác một thừa số đa thức theo $n$. Các số trong các hệ vẫn nhỏ: theo quy tắc Cramer, mỗi nghiệm là một tỉ số của các định thức của các phần tử, với một số bit đa thức.

::: check chk:lmkh-supports
1. Trò chơi với $A = B = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}$ có không suy biến không?
2. Trong một trò chơi $2 \times 3$ không suy biến, những cặp giá nào có thể mang một cân bằng, và có bao nhiêu cặp như vậy?
3. Vì sao một cân bằng của một trò chơi không suy biến không thể có các giá $\{ 1, 2 \}$ và $\{ 3 \}$?
:::
