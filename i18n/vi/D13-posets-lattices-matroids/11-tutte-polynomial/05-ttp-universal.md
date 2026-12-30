---
title: "Bất biến phổ dụng"
source: content/D13-posets-lattices-matroids/11-tutte-polynomial/05-ttp-universal.md
source_hash: "e32a6660"
translator: agent
reviewed_by: ""
---

Nhiều hàm của matroid tuân theo một luật xóa và co với các trọng số khác. Đa thức sắc độ là một hàm như vậy, và độ tin cậy của một mạng, xét dưới đây, là một hàm khác. Mục này chứng minh rằng mỗi hàm như vậy là một giá trị của $T$, sau một phép đổi biến và một thừa số. Vậy $T$ là hàm tổng quát nhất có một luật như vậy.

## Các bất biến có một luật

Cho $\mathcal{C}$ là một lớp matroid *đóng dưới phép lấy minor và phép đẳng cấu*. Điều này có nghĩa là mọi minor của một matroid trong $\mathcal{C}$ đều thuộc $\mathcal{C}$, và mọi matroid đẳng cấu với một matroid trong $\mathcal{C}$ đều thuộc $\mathcal{C}$. Các ví dụ là lớp gồm mọi matroid, lớp các matroid chu trình của đa đồ thị (theo @sec:mdm-minors), và lớp các matroid biểu diễn được trên một trường $\mathbb{K}$ (theo phần 3 của @prop:mdm-representable-dual). Cho $\Lambda$ là một vành giao hoán có phần tử đơn vị $1$.

::: definition def:ttp-invariant (Bất biến Tutte-Grothendieck) {lean="none: Mathlib has `Matroid.delete` and `Matroid.contract` but no invariants defined by a recursion; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Cho $a, b, x_0, y_0 \in \Lambda$. Một **bất biến Tutte-Grothendieck** trên $\mathcal{C}$ với các *tham số* này là một ánh xạ $f$ từ $\mathcal{C}$ vào $\Lambda$ nhận cùng một giá trị trên các matroid đẳng cấu và tuân theo các luật dưới đây. Các luật đúng với mọi $M$ trong $\mathcal{C}$ và mọi phần tử $e$ của $M$:

1. $f(M) = 1$ nếu $M$ là matroid rỗng;
2. $f(M) = y_0 \, f(M \setminus e)$ nếu $e$ là một phần tử khuyên;
3. $f(M) = x_0 \, f(M / e)$ nếu $e$ là một phần tử đối khuyên;
4. $f(M) = a \, f(M \setminus e) + b \, f(M / e)$ nếu $e$ không là phần tử khuyên và cũng không là phần tử đối khuyên.
:::

Theo @thm:ttp-recursion, $T$ là một bất biến như vậy với $\Lambda = \mathbb{Z}[x, y]$, $a = b = 1$, $x_0 = x$ và $y_0 = y$. Luật 4 đòi hỏi cùng một cặp $a$ và $b$ cho mọi phần tử. Nếu $a$ hoặc $b$ bằng $0$, hoặc không là phần tử khả nghịch của $\Lambda$, thì ta không thể chia cho nó, nên định lý dưới đây cho một công thức không dùng phép chia.

::: theorem thm:ttp-universal (Tính chất phổ dụng) {lean="none: Mathlib has no Tutte polynomial and no invariants defined by a recursion; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Cho $a, b, x_0, y_0 \in \Lambda$. Trên mỗi lớp $\mathcal{C}$ đóng dưới phép lấy minor và phép đẳng cấu, có chính xác một bất biến Tutte-Grothendieck $f$ với các tham số này. Với $M$ trong $\mathcal{C}$ trên $E$, có hàm hạng $r$, ta có
$$ f(M) = \sum_{A \subseteq E} a^{\lvert E \setminus A \rvert - r(E) + r(A)} \, b^{r(A)} \, (x_0 - b)^{r(E) - r(A)} \, (y_0 - a)^{\lvert A \rvert - r(A)} . $$ {#eq:ttp-universal}
Nếu $a$ và $b$ là các phần tử khả nghịch của $\Lambda$, thì $f(M) = a^{\lvert E \rvert - r(E)} \, b^{r(E)} \, T(M; x_0 / b, y_0 / a)$.
:::

::: proof
Tính duy nhất. Cho $f$ và $g$ là hai bất biến như vậy. Ta chứng minh $f(M) = g(M)$ bằng quy nạp theo $\lvert E \rvert$. Nếu $E$ rỗng, cả hai đều bằng $1$. Trong trường hợp còn lại, chọn $e \in E$. Các minor $M \setminus e$ và $M / e$ thuộc $\mathcal{C}$ và có ít phần tử hơn, nên $f$ và $g$ trùng nhau trên chúng. Một trong các luật 2, 3 và 4 áp dụng được cho $e$, và luật đó cho $f(M) = g(M)$.

Sự tồn tại. Định nghĩa $f(M)$ bởi @eq:ttp-universal, với $0^0 = 1$ như trong @def:ttp-tutte. Số mũ của $a$ là $\ge 0$, vì $r(E) \le r(A) + r(E \setminus A) \le r(A) + \lvert E \setminus A \rvert$ theo (R1) và (R3) của @thm:mtd-rank. Tổng chỉ dùng hàm hạng, nên các matroid đẳng cấu nhận cùng một giá trị. Matroid rỗng có một hạng tử duy nhất là $1$. Bây giờ cho $e \in E$, đặt $E' = E \setminus \{e\}$, và tách tổng thành phần của các tập $A \subseteq E'$ và phần của các tập $A \cup \{e\}$. Chứng minh của @thm:ttp-recursion đã tìm ra các hạng mà ta cần.

Cho $e$ là một phần tử khuyên. Khi đó $r(E') = r(E)$ và $r(A \cup \{e\}) = r(A)$. Một tập $A \subseteq E'$ có số phần tử nằm ngoài nó trong $E$ nhiều hơn một so với trong $E'$, nên hạng tử của nó bằng $a$ nhân với hạng tử của nó trong $f(M \setminus e)$. Tập $A \cup \{e\}$ có các số mũ của $a$, $b$ và $x_0 - b$ giống như của $A$ trong $M \setminus e$, và có thêm một thừa số $y_0 - a$. Vậy $f(M) = (a + (y_0 - a)) \, f(M \setminus e) = y_0 \, f(M \setminus e)$.

Cho $e$ là một phần tử đối khuyên. Khi đó $r(E') = r(E) - 1$, $r(A \cup \{e\}) = r(A) + 1$, và $M / e = M \setminus e$. Với $A \subseteq E'$, số mũ của $a$ là $(\lvert E' \setminus A \rvert + 1) - (r(E') + 1) + r(A)$, giống như trong $M \setminus e$, và số mũ của $x_0 - b$ lớn hơn một đơn vị. Tập $A \cup \{e\}$ có các số mũ của $a$, $x_0 - b$ và $y_0 - a$ giống như của $A$ trong $M / e$, và có thêm một thừa số $b$. Vậy $f(M) = ((x_0 - b) + b) \, f(M / e) = x_0 \, f(M / e)$.

Cho $e$ không là phần tử khuyên và cũng không là phần tử đối khuyên. Khi đó $r(E') = r(E)$, nên hạng tử của $A \subseteq E'$ bằng $a$ nhân với hạng tử của nó trong $f(M \setminus e)$. Phép co có hàm hạng $r''(A) = r(A \cup \{e\}) - 1$, với $r''(E') = r(E) - 1$. Vậy tập $A \cup \{e\}$ có $r(E) - r(A \cup \{e\}) = r''(E') - r''(A)$ và $\lvert A \rvert + 1 - r(A \cup \{e\}) = \lvert A \rvert - r''(A)$, số mũ của $a$ là $\lvert E' \setminus A \rvert - r''(E') + r''(A)$, và $b^{r(A \cup \{e\})} = b \cdot b^{r''(A)}$. Vậy hạng tử của nó bằng $b$ nhân với hạng tử của $A$ trong $f(M / e)$, và $f(M) = a \, f(M \setminus e) + b \, f(M / e)$.

Các phần tử khả nghịch. Nếu $a$ và $b$ khả nghịch, ta viết $a^{\lvert E \setminus A \rvert - r(E) + r(A)} = a^{\lvert E \rvert - r(E)} \, a^{-(\lvert A \rvert - r(A))}$ và $b^{r(A)} = b^{r(E)} \, b^{-(r(E) - r(A))}$. Khi đó @eq:ttp-universal trở thành $a^{\lvert E \rvert - r(E)} b^{r(E)}$ nhân với tổng @eq:ttp-tutte tại $x - 1 = (x_0 - b)/b$ và $y - 1 = (y_0 - a)/a$.
:::

Theo @prop:ttp-characteristic và @thm:ttp-recursion, đa thức đặc trưng tuân theo các luật với $a = 1$, $b = -1$, $x_0 = t - 1$ và $y_0 = 0$ trong $\mathbb{Z}[t]$. Chẳng hạn, luật 4 có dạng $\chi(M, t) = \chi(M \setminus e, t) - \chi(M / e, t)$, vì $M / e$ có hạng $r - 1$. Chương trình của @sec:ttp-recursion kiểm tra @eq:ttp-universal so với các luật trên mọi matroid có nhiều nhất năm phần tử, sai khác một phép đẳng cấu, và trên 200 đa đồ thị ngẫu nhiên, với các tham số được rút từ $\{-2, \dots, 2\}$, để giá trị $0$ cũng xuất hiện.

## Độ tin cậy

Cho $G$ là một đa đồ thị liên thông, một mạng trong đó mỗi cạnh *còn tốt* với xác suất $p$ và bị hỏng với xác suất $q = 1 - p$, các cạnh độc lập với nhau. *Độ tin cậy* $\operatorname{Rel}(G; p)$ là xác suất để các cạnh còn tốt nối liền mọi đỉnh. Theo @eq:mtd-graph-rank, một tập cạnh $A$ nối liền mọi đỉnh khi và chỉ khi $r(A) = r(E)$. Vậy với mọi matroid $M$, ta đặt
$$ \operatorname{Rel}(M; p) = \sum_{A \text{ là tập sinh}} p^{\lvert A \rvert} q^{\lvert E \setminus A \rvert} . $$
@fig:ttp-reliability cho thấy xác suất này với ba mạng nhỏ.

::: figure fig:ttp-reliability {fig=d13-ttp-reliability width=0.9}
Ba mạng trong đó mỗi cạnh còn tốt với xác suất $p$ và bị hỏng với xác suất $q = 1 - p$. Hai cạnh nối tiếp cho $p^2$. Hai cạnh song song cho $1 - q^2 = 2p - p^2$. Tam giác cho $p^3 + 3p^2 q = 3p^2 - 2p^3$. Bên phải là ba đường cong với $0 \le p \le 1$: hai cạnh song song ở trên cùng, tam giác (nét chấm) ở giữa, và hai cạnh nối tiếp (nét đứt) ở dưới cùng.
:::

::: proposition prop:ttp-reliability (Độ tin cậy) {lean="none: Mathlib has no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Hàm $\operatorname{Rel}$ là bất biến Tutte-Grothendieck trên lớp gồm mọi matroid với $\Lambda = \mathbb{Z}[p]$, $a = q$, $b = p$, $x_0 = p$ và $y_0 = 1$. Khi $0 < p < 1$, với mọi đa đồ thị liên thông $G$ có $m$ cạnh và $n$ đỉnh, ta có
$$ \operatorname{Rel}(G; p) = q^{m - n + 1} \, p^{n - 1} \, T(G; 1, 1/q) . $$
:::

::: proof
Thay các tham số vào @eq:ttp-universal. Thừa số $(x_0 - b)^{r(E) - r(A)} = 0^{r(E) - r(A)}$ giữ lại chính xác các tập sinh $A$. Với một tập như vậy, hạng tử là $q^{\lvert E \setminus A \rvert} p^{r(A)} (1 - q)^{\lvert A \rvert - r(A)} = p^{\lvert A \rvert} q^{\lvert E \setminus A \rvert}$. Vậy @eq:ttp-universal là $\operatorname{Rel}(M; p)$, và @thm:ttp-universal chỉ ra rằng hàm này tuân theo các luật. Khi $0 < p < 1$, các số $p$ và $q$ là các phần tử khả nghịch của $\mathbb{R}$, và phần cuối của định lý với $r(E) = n - 1$ cho công thức.
:::

Đây là phép kiểm tra tại hai đầu mút. Tại $p = 1$, mọi cạnh đều còn tốt, tổng chỉ có hạng tử của $A = E$, và $\operatorname{Rel} = 1$. Tại $p = 0$, chỉ $A = \emptyset$ có hạng tử khác $0$, và $\emptyset$ là tập sinh chỉ khi $G$ có một đỉnh. Vậy $\operatorname{Rel}(G; 0) = 0$ khi $G$ có ít nhất hai đỉnh. Với $K_4$, vì $T(K_4; 1, y) = 6 + 6y + 3y^2 + y^3$, mệnh đề cho
$$ \operatorname{Rel}(K_4; p) = p^3 (6q^3 + 6q^2 + 3q + 1) = 16p^3 - 33p^4 + 24p^5 - 6p^6 , $$
và giá trị này bằng $1$ tại $p = 1$, đúng như phải thế.

::: check chk:ttp-universal

1. Những tham số nào cho số cơ sở của $M$ dưới dạng một bất biến Tutte-Grothendieck? Kiểm tra chúng bằng luật 4 cho tam giác.
2. Tìm $\operatorname{Rel}(C_n; p)$ của chu trình $C_n$ bằng @prop:ttp-reliability, và giải thích đáp án bằng lời.
3. Cho $f$ là một bất biến Tutte-Grothendieck với $a = 0$. Những tập $A$ nào có hạng tử trong @eq:ttp-universal?
:::
