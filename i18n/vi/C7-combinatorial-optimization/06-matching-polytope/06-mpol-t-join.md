---
title: "Tập đa diện T-nối"
source: content/C7-combinatorial-optimization/06-matching-polytope/06-mpol-t-join.md
source_hash: "5a93aa36"
translator: agent
reviewed_by: ""
---

Một chu trình có các đỉnh $s, a, t, b$ theo thứ tự này. Cho $T = \{s, t\}$. Có hai $T$-nối, là đường đi qua $a$ và đường đi qua $b$. Chúng thỏa những bất đẳng thức nào? Cả hai đều rời $s$, đều đến $t$, và đều rời mỗi tập chứa $s$ mà không chứa $t$. Vậy
$$ x_{sa} + x_{sb} \ge 1, \quad x_{at} + x_{bt} \ge 1, \quad x_{sb} + x_{at} \ge 1, \quad x_{sa} + x_{bt} \ge 1 . $$
Bốn tập là $\{s\}$, $\{s, a, b\}$, $\{s, a\}$ và $\{s, b\}$. Điểm có $x_{sa} = x_{bt} = 1$ và $x_{at} = x_{sb} = 0$ thỏa hai bất đẳng thức đầu, nhưng nó không có đường nào từ $s$ đến $t$. Bất đẳng thức thứ ba loại nó.

## Các lát cắt chia T thành hai phần lẻ

Cho $G = (V, E)$ là một đồ thị không có khuyên, và cho $T \subseteq V$. Một lát cắt $\delta(U)$ là một *$T$-lát cắt* nếu $\lvert U \cap T \rvert$ lẻ. Mỗi $T$-nối $J$ (@def:wmat-t-join) có một cạnh trong mỗi $T$-lát cắt. Thật vậy, hãy cộng các bậc trong $(V, J)$ trên các đỉnh của $U$. Tổng này lẻ, vì các đỉnh có bậc lẻ chính là các đỉnh của $T$. Mỗi cạnh của $J$ bên trong $U$ được đếm hai lần. Vậy
$$ \lvert J \cap \delta(U) \rvert \equiv \lvert U \cap T \rvert \pmod 2 , $$ {#eq:mpol-join-cut}
và số này lẻ, nên ít nhất là 1. @fig:mpol-t-join cho thấy một lát cắt có ba cạnh của $J$.

::: figure fig:mpol-t-join {fig=c7-mpol-t-join width=0.8}
Một $T$-nối trong một lưới, vẽ đậm. Các hình vuông tô kín là các đỉnh của $T$. Đường nét đứt đi vòng quanh một tập $U$ có ba đỉnh của $T$.
:::

Trong các $T$-nối, ta tìm một tập rẻ nhất với các chi phí $c \ge 0$. Một tập cạnh lớn hơn không gây hại gì, nên ta mô tả mọi điểm nằm phía trên các tổ hợp lồi của các $T$-nối. **Tập đa diện T-nối** là tập
$$ \operatorname{conv} \{ \chi^J : J \text{ là một } T\text{-nối} \} + \mathbb{R}^E_{\ge 0} . $$ {#eq:mpol-join-polyhedron}
Nó gồm mọi $x$ mà có một tổ hợp lồi $p$ của các $T$-nối với $p \le x$.

::: theorem thm:mpol-t-join (Edmonds và Johnson) {lean="none: Mathlib không có T-nối"}
Cho $G = (V, E)$ là một đồ thị không có khuyên, và cho $T \subseteq V$. Tập đa diện $T$-nối là tập mọi $x \in \mathbb{R}^E$ thỏa
$$ x \ge 0, \qquad x(\delta(U)) \ge 1 \text{ với mỗi } U \subseteq V \text{ có } \lvert U \cap T \rvert \text{ lẻ} . $$ {#eq:mpol-join-system}
Vậy nếu $x$ thỏa hệ này và $c \ge 0$ thì có một $T$-nối $J$ có chi phí $c(J) \le cx$.
:::

Nếu một thành phần của $G$ có tập đỉnh $K$ và $\lvert K \cap T \rvert$ lẻ thì không có $T$-nối nào. Khi đó hệ cũng không có nghiệm, vì nó chứa $0 = x(\delta(K)) \ge 1$. Nếu $T$ rỗng thì tập rỗng là một $T$-nối, và cả hai tập đều là $\mathbb{R}^E_{\ge 0}$.

::: proof
Gọi $R(G, T)$ là tập nghiệm của @eq:mpol-join-system. Theo @eq:mpol-join-cut, nó chứa tập đa diện $T$-nối. Với bao hàm còn lại, giả sử $R(G, T)$ khác rỗng. Nó là tổng của bao lồi của hữu hạn điểm và một nón trong $\mathbb{R}^E_{\ge 0}$ (@thm:lpsx-minkowski-weyl). Lấy ít điểm nhất có thể. Khi đó mỗi điểm trong số đó là một góc: một điểm ở giữa hai điểm khác của $R(G, T)$ có thể được bỏ đi, vì nón không chứa đường thẳng nào. Vậy với mỗi góc $x$, chỉ cần tìm một tổ hợp lồi $p \le x$ của các $T$-nối. Ta dùng quy nạp theo $\lvert V \rvert + \lvert E \rvert$. Lưu ý rằng $\lvert T \rvert$ chẵn, vì $x(\delta(V)) = 0$.

*Trường hợp 1: có một $x_e = 0$.* Xóa $e$, và dùng giả thiết quy nạp.

*Trường hợp 2: mọi $x_e$ đều dương, và $x(\delta(U)) = 1$ với một $T$-lát cắt nào đó có ít nhất hai đỉnh ở mỗi phía.* Co $V \setminus U$ thành một đỉnh $z$, và đưa $z$ vào tập mới $T_1 = (T \cap U) \cup \{z\}$. Như trong chứng minh của @thm:mpol-edmonds, các giá trị trên $E[U] \cup \delta(U)$ tạo thành một điểm của $R(G_1, T_1)$. Theo giả thiết quy nạp, nó nằm phía trên một tổ hợp lồi $\sum_J \lambda_J \chi^J$ của các $T_1$-nối. Mỗi $J$ có một số lẻ cạnh tại $z$, tức là ít nhất một cạnh, và $1 \le \sum_J \lambda_J \lvert J \cap \delta(U) \rvert \le x(\delta(U)) = 1$. Vậy mỗi $J$ có trọng số dương có đúng một cạnh trong $\delta(U)$, và tổ hợp lồi này có giá trị $x_f$ tại mỗi $f \in \delta(U)$. Điều tương tự đúng ở phía kia với các tập $J'$ và các trọng số $\mu_{J'}$. Nếu $J$ và $J'$ có chung cạnh $f \in \delta(U)$ thì $J \cup J'$ là một $T$-nối của $G$, vì tại mỗi đỉnh nó có bậc của $J$ hoặc của $J'$. Với các trọng số $\lambda_J \mu_{J'} / x_f$, các $T$-nối này tạo thành một tổ hợp lồi nằm phía dưới $x$, như trong @eq:mpol-glue.

*Trường hợp 3: không rơi vào hai trường hợp trên.* Khi đó mỗi $T$-lát cắt chặt là hình sao của một đỉnh của $T$. Vì $x$ là một góc, có $\lvert E \rvert$ hình sao chặt độc lập. Hãy xét một thành phần của $G$ có $k$ đỉnh và $l$ cạnh. Nó chứa $l$ hình sao trong số này, nên $k - 1 \le l \le k$.

Giả sử $l = k$. Khi đó cả $k$ hình sao đều chặt và độc lập, và mọi đỉnh đều nằm trong $T$. Nếu có một đỉnh chỉ có một cạnh $uv$ thì $x_{uv} = 1$, và hình sao của $u$ sẽ không có cạnh nào khác. Thành phần này sẽ là một cạnh duy nhất với $l = k - 1$. Vậy mọi đỉnh có hai cạnh, và thành phần này là một chu trình. Độ dài của nó chẵn, vì nó chứa một số chẵn đỉnh của $T$. Nhưng khi đó các phương trình của nó phụ thuộc nhau, như trong chứng minh của @thm:mpol-edmonds. Vậy $l = k$ là không thể.

Do đó mỗi thành phần là một cây. Gọi $J$ là tập mọi cạnh $e$ mà khi bỏ đi thì cây chứa nó bị chia thành hai phần, mỗi phần có một số lẻ đỉnh của $T$. Lát cắt của một phần như thế là $\{e\}$, nên $x_e \ge 1$. Ta được $\chi^J \le x$. Hơn nữa $J$ là một $T$-nối. Tại một đỉnh $v$, các nhánh gộp lại chứa mọi đỉnh của $T$ trong cây, có thể trừ $v$. Số đỉnh này lẻ khi và chỉ khi $v \in T$. Vậy số nhánh có một số lẻ đỉnh của $T$ là lẻ khi và chỉ khi $v \in T$.

Với khẳng định cuối cùng, $cx \ge cp$ vì $c \ge 0$, và $cp$ là một trung bình của các chi phí $c(J)$. Vậy có một $J$ trong tổ hợp lồi có chi phí nhiều nhất là $cx$.
:::

::: example ex:mpol-join-k4 (Một cận từ các hình sao)
Cho $G = K_4$, $T = V$, và cho mỗi cạnh có chi phí 1. Điểm có $x_e = \frac13$ nằm trong tập đa diện này: các $T$-lát cắt chỉ là bốn hình sao, với giá trị 1. Nó có chi phí 2. Vậy có một $T$-nối có nhiều nhất hai cạnh, và một cặp ghép hoàn hảo là một tập như thế. Để có một cận dưới, hãy cho mỗi hình sao trong bốn hình sao trọng số $\frac12$. Mỗi cạnh nằm trong hai hình sao, nên nó nhận tổng trọng số 1. Mỗi $T$-nối gặp mỗi hình sao, nên nó có ít nhất $4 \cdot \frac12 = 2$ cạnh.
:::

Câu cuối cùng của định lý là dạng mà Chương 12 dùng. Ở đó, một nửa của một điểm $x$ từ một bài toán nới lỏng của bài toán người bán hàng thỏa hệ này. Vậy có một $T$-nối có chi phí nhiều nhất là $\frac12 cx$, và không ai phải viết ra tổ hợp lồi.

::: pitfall pit:mpol-join-hull (Hai tập đa diện)
Tập đa diện $T$-nối không phải là bao lồi của các $T$-nối. Nó còn chứa mọi điểm lớn hơn. Với $c \ge 0$, giá trị nhỏ nhất là như nhau. Nếu có một $c_e$ âm và tập đa diện này khác rỗng, thì trên tập này $cx$ không có cận dưới, nhưng một $T$-nối rẻ nhất vẫn tồn tại. Mục 5.8 cho biết trước hết phải làm thế nào để bỏ các chi phí âm.
:::

::: check chk:mpol-t-join
1. Trong chu trình $s, a, t, b$, lấy $x_{sa} = x_{at} = \frac23$ và $x_{sb} = x_{bt} = \frac13$. Viết $x$ thành một tổ hợp lồi của các $T$-nối.
2. Cho $T = \{s, t\}$. Định lý nói gì về một đường đi rẻ nhất từ $s$ đến $t$?
3. Một cây có $x_e = 1$ trên mỗi cạnh, và $T$ là tập các lá của nó. Khi nào $x$ nằm trong tập đa diện này?
4. Cho $T = V$. Ta được hệ nào nếu còn đòi hỏi $x(\delta(v)) = 1$ tại mỗi đỉnh?
:::
