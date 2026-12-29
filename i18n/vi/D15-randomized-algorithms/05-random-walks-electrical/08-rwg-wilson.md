---
title: "Thuật toán Wilson"
source: content/D15-randomized-algorithms/05-random-walks-electrical/08-rwg-wilson.md
source_hash: "11a57e4f"
translator: agent
reviewed_by: ""
---

Wilson tìm ra một cách thứ hai để rút một cây khung phân phối đều bằng các bước ngẫu nhiên [@wilson1996]. Thuật toán nuôi cây lớn dần từ một gốc. Mỗi nhánh mới là một bước ngẫu nhiên từ một đỉnh mới tới cây, với các vòng của nó đã bị xóa.

::: definition def:rwg-loop-erased (Bước ngẫu nhiên xóa vòng) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Cho $\gamma = (x_0, x_1, \dots, x_k)$ là một hành trình hữu hạn. Đường xóa vòng $\operatorname{LE}(\gamma)$ của nó là đường đi $(y_0, y_1, \dots, y_j)$ được dựng như sau. Đặt $y_0 = x_0$. Khi đã có $y_s$, gọi $i_s$ là chỉ số cuối cùng $i$ với $x_i = y_s$. Nếu $i_s = k$, dừng với $j = s$. Nếu không, đặt $y_{s+1} = x_{i_s + 1}$. Nếu $\gamma$ là bước ngẫu nhiên từ $x_0$ cho tới khi chạm một tập $A$ thì $\operatorname{LE}(\gamma)$ là **bước ngẫu nhiên xóa vòng** từ $x_0$ tới $A$.
:::

Các chỉ số $i_0 < i_1 < \dots$ tăng dần, nên đường đi dừng lại, và các đỉnh của nó khác nhau. Ta cũng có thể xóa các vòng theo thứ tự thời gian, như trong @fig:rwg-loop-erase: đi theo $\gamma$, và khi hành trình trở lại một đỉnh của đường đi đang được giữ, hãy xóa vòng mới.

Hai quy tắc cho cùng một đường đi. Theo quy nạp theo $k$, hãy thêm bước $x_k$ vào đường đi $(y_0, \dots, y_j)$ mà cả hai quy tắc cho với $(x_0, \dots, x_{k-1})$. Nếu $x_k = y_s$ thì cả hai quy tắc cắt đường đi ngay sau $y_s$, vì chỉ số cuối cùng của $y_s$ trở thành $k$. Nếu không, cả hai quy tắc thêm $x_k$, vì $i_j = k - 1$ và không chỉ số cuối cùng nào khác thay đổi.

::: figure fig:rwg-loop-erase {fig=d15-rwg-loop-erase width=0.7}
Một hành trình có $14$ bước trên lưới $4 \times 4$ từ góc $(0, 0)$ tới góc $(3, 3)$, màu xám, và đường xóa vòng của nó, màu đen. Đường xóa vòng là đường đi có $6$ bước qua $(1, 0)$, $(1, 1)$, $(2, 1)$, $(2, 2)$ và $(2, 3)$.
:::

**Thuật toán Wilson** dựng cây dưới dạng một tập các con trỏ. Mỗi đỉnh $x$ của cây, trừ gốc, trỏ tới cha của nó.

::: algorithm alg:rwg-wilson (Thuật toán Wilson) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Đầu vào: một đồ thị hữu hạn liên thông $G$ và một đỉnh $r$, là gốc. Đầu ra: một cây khung, dưới dạng một con trỏ từ mỗi đỉnh $x \ne r$ tới một đỉnh kề.

1. Bắt đầu với cây chỉ có gốc $r$.
2. Với mỗi đỉnh $x$ theo một thứ tự cố định: nếu $x$ không nằm trong cây, chạy bước ngẫu nhiên từ $x$ cho tới khi nó chạm cây. Thêm đường xóa vòng của bước ngẫu nhiên này vào cây, trong đó mỗi đỉnh của nó trỏ tới đỉnh tiếp theo.
3. Trả về các con trỏ.
:::

::: example ex:rwg-wilson-grid (Thuật toán Wilson trên lưới $3 \times 3$)
Đánh số các đỉnh của lưới $3 \times 3$ theo từng hàng, sao cho đỉnh $3i + j$ ở hàng $i$ và cột $j$, và lấy đỉnh trung tâm $4$ làm gốc. Với bộ sinh `rand.NewPCG(2026, 33)` của Go, thuật toán đi ba bước ngẫu nhiên của @fig:rwg-wilson:

1. Bước ngẫu nhiên $0, 3, 0, 1, 4$ từ $0$. Đường xóa vòng của nó là $0, 1, 4$.
2. Bước ngẫu nhiên $2, 5, 8, 7, 4$ từ $2$, không có vòng nào.
3. Bước ngẫu nhiên $3, 6, 7$ từ $3$, dừng tại $7$, một đỉnh của cây.

Cây có các cạnh $01$, $14$, $25$, $58$, $78$, $47$, $36$ và $67$. Ba bước ngẫu nhiên này có tổng cộng $10$ bước.
:::

::: figure fig:rwg-wilson {fig=d15-rwg-wilson width=0.95}
Thuật toán Wilson trên lưới $3 \times 3$ với gốc $4$ ở trung tâm: ba bước ngẫu nhiên của @ex:rwg-wilson-grid, mỗi ô hình một bước ngẫu nhiên. Các mũi tên màu xám là các bước của bước ngẫu nhiên mới, và các cạnh màu đen là cây.
:::

Chứng minh rằng cây có phân phối đều dùng một cách nhìn thứ hai về cùng các lựa chọn ngẫu nhiên đó [@lyonsperes2016]. Với mỗi đỉnh $x \ne r$, hãy đặt một chồng vô hạn các mũi tên tại $x$: $S_{x,1}, S_{x,2}, \dots$, trong đó các $S_{x,i}$ là các đỉnh kề của $x$ được chọn đều và độc lập. Mũi tên $x \to S_{x,i}$ có màu $i$.

Các mũi tên trên cùng tạo thành đồ thị đang hiện, với một mũi tên đi ra từ mỗi $x \ne r$. Hãy theo các mũi tên từ một đỉnh bất kỳ. Hoặc đường đi tới được $r$, hoặc nó rơi vào một chu trình. Vậy đồ thị đang hiện hoặc là một cây khung có gốc $r$, hoặc có một chu trình. Một chu trình có màu là một chu trình của đồ thị đang hiện, cùng với các màu của các mũi tên của nó. Bóc nó đi nghĩa là bỏ mũi tên trên cùng tại mỗi đỉnh của nó. Việc này làm hiện ra một đồ thị mới.

::: lemma lem:rwg-popping (Thứ tự bóc không quan trọng) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Cố định các chồng. Giả sử một dãy nào đó các lần bóc các chu trình có màu đang hiện kết thúc khi không còn chu trình nào đang hiện, sau khi nó đã bóc tập $\mathcal{C}$ các chu trình có màu và làm hiện ra cây $T$. Khi đó mọi dãy các lần bóc đều bóc đúng các chu trình có màu của $\mathcal{C}$, mỗi chu trình một lần, rồi làm hiện ra $T$.
:::

::: proof
Quy nạp theo số $k$ các chu trình trong $\mathcal{C}$. Nếu $k = 0$ thì không có chu trình nào đang hiện, và mọi dãy đều rỗng. Cho $k \ge 1$, cho $C_1, \dots, C_k$ là dãy kết thúc nói trên, và cho $C'$ là lần bóc đầu tiên của một dãy khác. Hai chu trình đang hiện thì trùng nhau hoặc không có đỉnh chung, vì mỗi đỉnh có một mũi tên đi ra. Chừng nào $C'$ chưa bị bóc, các mũi tên trên cùng của nó vẫn ở đó, nên $C'$ vẫn đang hiện với các màu của nó. Vậy mỗi $C_i$ đứng trước $C'$ đều không có đỉnh chung với chu trình này. Vì dãy kết thúc khi không còn chu trình nào đang hiện, $C' = C_j$ với một $j$ nào đó, với cùng các màu. Bây giờ hãy bóc $C'$ trước, rồi $C_1, \dots, C_{j-1}$, các chu trình này không đụng tới các đỉnh của $C'$, rồi $C_{j+1}, \dots, C_k$. Đây là một dãy hợp lệ, và sau $j$ lần bóc đầu tiên của nó, các chồng giống như sau $C_1, \dots, C_j$. Vậy sau khi bóc $C'$, các chồng có một dãy gồm $k - 1$ lần bóc kết thúc với $T$. Theo giả thiết quy nạp, mọi cách đi tiếp đều bóc $\mathcal{C} \setminus \{C'\}$ và làm hiện ra $T$.
:::

Thuật toán Wilson bóc các chu trình. Tại một đỉnh $x$, bước ngẫu nhiên đi theo mũi tên trên cùng tại $x$, và nó không bỏ mũi tên đó. Khi bước ngẫu nhiên trở lại một đỉnh của đường đi hiện tại của nó, các mũi tên của vòng mà nó vừa khép là các mũi tên trên cùng. Vậy vòng đó là một chu trình có màu đang hiện, và xóa vòng là bóc nó. Một lần thăm sau đó tới một đỉnh của một vòng đã bị xóa đọc một mũi tên mới, còn một lần thăm tới một đỉnh của đường đi thì khép một vòng. Vậy mỗi bước đọc một mũi tên mà chưa bước nào trước đó đọc, và bước ngẫu nhiên có đúng phân phối thường lệ của nó. Khi bước ngẫu nhiên chạm cây, các mũi tên của đường xóa vòng của nó vẫn hiện cho tới hết lần chạy. Vậy thuật toán là một dãy các lần bóc. Nó kết thúc với xác suất $1$, vì mỗi bước ngẫu nhiên chạm cây với xác suất $1$, và khi đó cây của nó hiện ra. Theo @lem:rwg-popping, cây chỉ phụ thuộc vào các chồng, không phụ thuộc vào thứ tự của các đỉnh.

::: theorem thm:rwg-wilson (Wilson) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Cho $G$ là một đồ thị đơn hữu hạn liên thông có $n \ge 2$ đỉnh và $m$ cạnh, và cho $r$ là một đỉnh. Với mọi thứ tự của các đỉnh, thuật toán Wilson trả về mỗi cây khung của $G$ với xác suất $1/\tau(G)$. Số bước trung bình của các bước ngẫu nhiên của nó là
$$ \sum_{x \ne r} d(x)R(x, r) = \sum_{x}\pi(x)C(x, r) . $$ {#eq:rwg-wilson-time}
:::

Chứng minh có bốn bước.

1. Các chồng mũi tên cho các bước ngẫu nhiên của thuật toán.
2. Theo @lem:rwg-popping, cây là một hàm của các chồng.
3. Xác suất để các chồng bóc một tập chu trình cho trước và làm hiện ra một cây cho trước là một thừa số ứng với các chu trình nhân với một thừa số không phụ thuộc vào cây.
4. Vậy cây độc lập với các chu trình đã bóc và có phân phối đều, và @prop:rwg-green cho thời gian.

::: proof
Cho $\mathcal{C}$ là một tập hữu hạn các chu trình có màu, và cho $T$ là một cây khung, với các mũi tên của nó hướng về $r$. Gọi $c_x$ là số chu trình trong $\mathcal{C}$ đi qua $x$. Giả sử các chồng bóc $\mathcal{C}$ và làm hiện ra $T$. Khi đó các mũi tên của các chu trình trong $\mathcal{C}$ là các phần tử của các chồng ở các mức $i \le c_x$, và mũi tên của $T$ tại $x$ là $S_{x, c_x + 1}$. Nếu ta đổi các phần tử $S_{x, c_x + 1}$ thành các mũi tên của một cây khác $T'$ thì cùng dãy các lần bóc đó vẫn hợp lệ, vì nó chỉ đọc các mức $i \le c_x$. Khi đó nó làm hiện ra $T'$, cây này không có chu trình. Vậy, theo @lem:rwg-popping, nếu có các chồng nào đó bóc $\mathcal{C}$ thì với mọi $T$, các chồng bóc $\mathcal{C}$ và làm hiện ra $T$ khi và chỉ khi hai điều sau đúng. Các mức $i \le c_x$ chứa các mũi tên của $\mathcal{C}$, với các màu của chúng, và các mức $c_x + 1$ chứa các mũi tên của $T$. Các phần tử của các chồng là độc lập, nên biến cố này có xác suất $\prod_{(x \to y) \in \mathcal{C}} d(x)^{-1} \cdot \prod_{x \ne r} d(x)^{-1}$, không phụ thuộc vào $T$. Lấy tổng theo $\mathcal{C}$: xác suất của $T$ như nhau với mọi $T$, nên nó là $1/\tau(G)$. Mỗi cây khung có đúng một cách định hướng về phía $r$, nên cây có phân phối đều.

Về thời gian, mỗi bước của một bước ngẫu nhiên đọc một mũi tên. Tại $x \ne r$, thuật toán đọc $c_x + 1$ mũi tên, và $c_x$ không phụ thuộc vào thứ tự, theo @lem:rwg-popping. Vậy hãy lấy một thứ tự bắt đầu với $x$. Khi đó bước ngẫu nhiên đầu tiên đi từ $x$ tới $r$, và không bước ngẫu nhiên nào sau đó đọc mũi tên tại $x$, vì đỉnh này khi đó đã nằm trong cây. Các mũi tên được đọc tại $x$ ứng với các lần thăm $x$ của bước ngẫu nhiên đầu tiên này trước $\tau_r$. Trung bình của chúng là $G_r(x, x) = d(x)R(x, r)$ theo @prop:rwg-green. Lấy tổng theo $x \ne r$. Theo @thm:rwg-commute-time, $d(x)R(x, r) = 2m\pi(x)R(x, r) = \pi(x)C(x, r)$, và số hạng $x = r$ là $0$.
:::

Wilson phát biểu thời gian ở dạng thứ hai, là thời gian khứ hồi trung bình giữa gốc và một đỉnh được rút từ $\pi$ [@wilson1996]. Trên lưới $3 \times 3$ với gốc $4$, bốn góc có $R = \frac{7}{8}$ và bốn đỉnh còn lại có $R = \frac{7}{12}$, nên trung bình là $4 \cdot 2 \cdot \frac{7}{8} + 4 \cdot 3 \cdot \frac{7}{12} = 14$. Với gốc ở một góc, trung bình là $23$.

Thuật toán cũng cho khả năng để một cạnh nằm trong cây.

::: corollary cor:rwg-edge-resistance (Cạnh và điện trở) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Cho $T$ là một cây khung phân phối đều của một đồ thị đơn hữu hạn liên thông $G$, và cho $uv$ là một cạnh. Khi đó $\mathbb{P}(uv \in T) = R(u, v)$.
:::

::: proof
Chạy thuật toán Wilson với gốc $v$, và bắt đầu với $u$. Đường đi từ $u$ tới $v$ trong $T$ là đường xóa vòng của bước ngẫu nhiên từ $u$ tới $v$. Nó là một cạnh duy nhất $uv$ khi và chỉ khi $uv \in T$, vì đường đi trong một cây giữa hai đỉnh là duy nhất. Theo định nghĩa của $\operatorname{LE}$, điều này đúng khi và chỉ khi bước ngẫu nhiên rời $u$ lần cuối theo cạnh tới $v$. Tại mỗi lần thăm $u$, bước ngẫu nhiên bước tới $v$, và dừng, với xác suất $1/d(u)$. Gọi $N$ là số lần thăm $u$ trước $\tau_v$. Bước ngẫu nhiên vào $v$ từ $u$ khi và chỉ khi có một lần thăm, tất yếu là lần cuối, bước tới $v$. Vậy
$$ \mathbb{P}(uv \in T) = \sum_{i \ge 1}\mathbb{P}(N \ge i)\cdot\frac{1}{d(u)} = \frac{\mathbb{E}N}{d(u)} = \frac{G_v(u, u)}{d(u)} = R(u, v) , $$
trong đó bước tại lần thăm thứ $i$ độc lập với $\{N \ge i\}$ theo tính Markov mạnh, và đẳng thức cuối cùng là @prop:rwg-green.
:::

Trên $K_n$, $R(u, v) = \frac{2}{n}$ theo @ex:rwg-complete-resistance. Do đối xứng và theo công thức Cayley (@thm:cayley-formula), mỗi cạnh nằm trong $(n - 1)n^{n-2}/\binom{n}{2} = 2n^{n-3}$ cây trong số $n^{n-2}$ cây, một tỷ lệ $\frac{2}{n}$. Khi lấy tổng trên các cạnh, hệ quả này cho định lý Foster, $\sum_{uv \in E}R(u, v) = n - 1$; @exr:rwg-foster chứng minh định lý này mà không dùng cây.

::: check chk:rwg-wilson

1. Hãy tìm đường xóa vòng của hành trình $0, 1, 2, 1, 0, 3, 4$.
:::
