---
title: "Đếm các bản sao của một đồ thị"
source: content/P5-information-theory/03-entropy-inequalities/05-shea-triangles.md
source_hash: "a4ac68ec"
translator: agent
reviewed_by: ""
---

Một đồ thị có $m$ cạnh. Đồ thị đó có thể có bao nhiêu tam giác? Đồ thị đầy đủ $K_5$ có 10 cạnh và 10 tam giác. Đồ thị $K_{10}$ có 45 cạnh và 120 tam giác.

Một tam giác được xác định bởi ba đỉnh của nó, và ba cặp đỉnh là ba cạnh. Vậy các tam giác là các điểm có ba tọa độ, và các hình chiếu là các tập cạnh, như trong @fig:shea-triangle.

::: figure fig:shea-triangle {fig=p5-shea-triangle width=0.85}
Một tam giác cùng với một thứ tự của các đỉnh là một điểm $(x, y, z)$. Ba hình chiếu $(x, y)$, $(x, z)$ và $(y, z)$ của điểm này là ba cạnh, mỗi cạnh có một hướng. Một đồ thị có $m$ cạnh có $2m$ cặp như vậy, nên mỗi hình chiếu có nhiều nhất $2m$ điểm.
:::

::: proposition prop:shea-triangles (Tam giác và cạnh) {lean="none: chưa có trong Mathlib"}
Một đồ thị có $m$ cạnh có nhiều nhất $\frac{\sqrt2}3 m^{3/2}$ tam giác.
:::

::: proof
Gọi $T$ là số tam giác, và giả sử $T \ge 1$. Gọi $A$ là tập mọi bộ ba đỉnh $(x, y, z)$ sao cho $xy$, $xz$ và $yz$ là các cạnh. Ba đỉnh của một tam giác có 6 thứ tự, nên $|A| = 6T$. Mỗi hình chiếu trong ba hình chiếu của $A$ nằm trong tập các cặp $(x, y)$ mà $xy$ là một cạnh. Tập này có $2m$ phần tử, hai phần tử cho mỗi cạnh. Theo @cor:shea-projections, $(6T)^2 \le (2m)^3$. Vậy $T \le \frac{\sqrt8}6 m^{3/2} = \frac{\sqrt2}3 m^{3/2}$.
:::

Với $K_5$, cận là $14.9$ so với giá trị đúng $10$, và với $K_{10}$, cận là $142.3$ so với $120$. Với $K_n$, số tam giác chia cho cận bằng
$$ \frac{n (n - 1)(n - 2)}{(n (n - 1))^{3/2}} = \frac{n - 2}{\sqrt{n (n - 1)}} , $$
và thương này tiến tới 1. Vậy số mũ $\frac32$ không thể nhỏ hơn, và hệ số $\frac{\sqrt2}3$ cũng không thể nhỏ hơn.

## Ba cách đếm

Khi thay tam giác bằng một đồ thị khác $F$, ta phải nói rõ mình đếm cái gì. Cho $F$ và $G$ là các đồ thị.

::: definition def:shea-homomorphism (Đồng cấu và bản sao) {lean="none: Mathlib có đồng cấu dưới tên SimpleGraph.Hom và bản sao có gán nhãn dưới tên SimpleGraph.Copy"}
Một *đồng cấu* từ $F$ đến $G$ là một ánh xạ $\varphi : V(F) \to V(G)$ sao cho $\varphi(u) \varphi(v)$ là một cạnh của $G$ với mỗi cạnh $uv$ của $F$. Số các đồng cấu là $\hom(F, G)$. Một *bản sao có gán nhãn* của $F$ trong $G$ là một đồng cấu đơn ánh. Một *bản sao* của $F$ trong $G$ là một đồ thị con của $G$ đẳng cấu với $F$.
:::

Hai đỉnh của $F$ có thể có cùng một ảnh qua một đồng cấu nếu chúng không kề nhau. Mỗi bản sao có gán nhãn có ảnh là một bản sao. Mỗi bản sao là ảnh của đúng $\operatorname{aut}(F)$ bản sao có gán nhãn, trong đó $\operatorname{aut}(F)$ là số phép đẳng cấu từ $F$ đến chính nó. Do đó
$$ \operatorname{aut}(F) \cdot (\text{số bản sao}) = (\text{số bản sao có gán nhãn}) \le \hom(F, G) . $$ {#eq:shea-copies}
Với tam giác, mọi đỉnh đều kề nhau, nên ba số đếm chỉ khác nhau ở thừa số 6. Với chu trình $C_4$, thừa số là 8, và phần lớn các đồng cấu vào một đồ thị thưa không phải là đơn ánh. Hành trình khép kín $x, y, x, z, x$ là một trong số đó.

## Các phủ có trọng số

Với tam giác, mỗi cạnh có trọng số $\frac12$ trong bất đẳng thức Shearer. Với $F$, ta cần các trọng số trên các cạnh sao cho mỗi đỉnh nhận được ít nhất 1.

::: definition def:shea-cover (Phủ cạnh phân số) {lean="none: chưa có trong Mathlib"}
Cho $F$ là một đồ thị mà mỗi đỉnh đều nằm trên ít nhất một cạnh. Một **phủ cạnh phân số** của $F$ là một hàm $w$ cho mỗi cạnh một số $w(e) \ge 0$ sao cho $\sum_{e \ni v} w(e) \ge 1$ với mỗi đỉnh $v$. Ký hiệu $\rho(F)$ là tổng trọng số nhỏ nhất $\sum_e w(e)$ của một phủ cạnh phân số.
:::

Có một phủ đạt được tổng trọng số nhỏ nhất này. Nếu một phủ $w$ có một trọng số lớn hơn 1, ta có thể hạ trọng số đó xuống 1: tại các đầu mút của cạnh này tổng vẫn ít nhất là 1, và tổng trọng số giảm. Vì vậy ta có thể chỉ xét các phủ trong $[0, 1]^{E(F)}$. Chúng tạo thành một tập đóng và bị chặn, vì mỗi điều kiện là một bất đẳng thức không ngặt giữa các hàm liên tục. Tập này khác rỗng: trọng số 1 trên mỗi cạnh cho một phủ, vì mỗi đỉnh đều nằm trên một cạnh. Tổng trọng số là một hàm liên tục, nên có giá trị nhỏ nhất trên tập này (@thm:cpt-heine-borel, @thm:mcont-extreme-value).

::: example ex:shea-covers (Một vài giá trị)
Cộng các điều kiện của một phủ theo mọi đỉnh. Mỗi cạnh được đếm hai lần, nên $2 \sum_e w(e) \ge |V(F)|$ và $\rho(F) \ge \frac12 |V(F)|$. Nếu mọi đỉnh của $F$ có cùng bậc $r \ge 1$, thì các trọng số $\frac1r$ cho đẳng thức. Vậy $\rho(C_k) = \frac k2$ với các chu trình, và $\rho(K_k) = \frac k2$ với các đồ thị đầy đủ có $k \ge 2$.

Một hình sao với $r$ cánh có giá trị khác. Mỗi đỉnh ngoài chỉ nằm trên một cạnh, nên mỗi cạnh có trọng số ít nhất 1, và $\rho = r$. Với đường đi có ba cạnh, hai cạnh ngoài cần trọng số 1 còn cạnh giữa có thể có trọng số 0. Vậy $\rho = 2$.
:::

::: theorem thm:shea-friedgut-kahn (Đồng cấu và cạnh) {lean="none: chưa có trong Mathlib"}
Cho $F$ là một đồ thị mà mỗi đỉnh đều nằm trên ít nhất một cạnh, và cho $G$ là một đồ thị có $m \ge 1$ cạnh. Khi đó
$$ \hom(F, G) \le (2m)^{\rho(F)} . $$
Vậy $G$ có nhiều nhất $(2m)^{\rho(F)}/\operatorname{aut}(F)$ bản sao của $F$.
:::

::: proof
Giả sử $V(F) = [n]$, và viết một đồng cấu $\varphi$ thành vectơ $(\varphi(1), \ldots, \varphi(n))$. Gọi $A$ là tập các vectơ này, nên $|A| = \hom(F, G)$. Nếu $A$ rỗng thì không có gì phải chứng minh. Cho $w$ là một phủ cạnh phân số của $F$ có tổng trọng số $\rho(F)$.

Lấy các cạnh $e = \{i, j\}$ của $F$ làm các tập $S_e$. Hình chiếu $A_{S_e}$ chỉ chứa các cặp $(\varphi(i), \varphi(j))$ gồm hai đỉnh kề nhau của $G$, nên có nhiều nhất $2m$ phần tử. Điều kiện của phủ chính là điều kiện trong phần 2 của @cor:shea-projections. Do đó
$$ \hom(F, G) \le \prod_{e} |A_{S_e}|^{w(e)} \le (2m)^{\sum_e w(e)} = (2m)^{\rho(F)} . $$
Khẳng định cuối cùng được suy ra từ @eq:shea-copies.
:::

::: example ex:shea-five-cycle (Các chu trình trong đồ thị đầy đủ)
Một đồng cấu từ $C_5$ đến $K_5$ là một cách tô màu chu trình có 5 đỉnh bằng 5 màu sao cho hai đỉnh kề nhau có màu khác nhau. Có $4^5 - 4 = 1020$ cách như vậy, và cận là $20^{5/2} = 1789$. Chương trình tìm ra số 1020 bằng cách thử cả $5^5$ ánh xạ. Với chu trình có 4 đỉnh, cận là $\hom(C_4, G) \le (2m)^2$.
:::

Số mũ $\rho(F)$ có phải là số mũ tốt nhất với mỗi $F$ không? Friedgut và Kahn đã chứng minh rằng đúng như vậy [@friedgutkahn1998]. Với mỗi $F$, có $c > 0$ và $m_0$ sao cho với mỗi $m \ge m_0$, một đồ thị nào đó có không quá $m$ cạnh chứa ít nhất $c \, m^{\rho(F)}$ bản sao của $F$. Một chứng minh có trong bài giảng của Galvin [@galvin2014, Mục 4]. Với $F$ là đồ thị đều, các đồ thị đầy đủ $K_n$ cho thấy điều đó: chúng có $m \approx \frac{n^2}2$ cạnh và khoảng $n^k = n^{2 \rho(F)}$ bản sao có gán nhãn, trong đó $k = |V(F)|$. Với hình sao có $r$ cánh, hãy lấy một hình sao lớn: hình sao lớn này có khoảng $m^r$ bản sao có gán nhãn.

::: check chk:shea-triangles
1. Tìm $\rho$ và cận của @thm:shea-friedgut-kahn cho một tam giác có thêm một cạnh tại một đỉnh của nó.
2. Vì sao định lý cần giả thiết rằng mỗi đỉnh của $F$ nằm trên một cạnh?
3. Có bao nhiêu đồng cấu từ $C_4$ đến một đồ thị có một cạnh? So sánh với cận.
:::
