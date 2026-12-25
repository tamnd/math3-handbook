---
title: "Container cho đồ thị"
source: content/D7-extremal-combinatorics/12-hypergraph-containers/02-hcon-graphs.md
source_hash: "876bd456"
translator: agent
reviewed_by: ""
---

## Một thuật toán của Kleitman và Winston

Ta bắt đầu với trường hợp nhỏ nhất. Các tập con bị cấm có hai phần tử, nên chúng là các cạnh của một đồ thị $G$, và ta xét các [[independent-set|tập độc lập]] của $G$. Năm 1982, D. Kleitman và K. Winston tìm ra cách sau đây để mô tả một tập độc lập $I$ bằng một phần nhỏ của nó [@kleitmanwinston1982].

Cho $V = \{v_1, \dots, v_n\}$ là tập đỉnh của $G$, theo một thứ tự cố định, và cho $R \ge 0$ là một số thực. Thuật toán giữ một tập $A$ các đỉnh *còn mở* và một tập $S \subseteq I$ các đỉnh *được chọn*.

::: algorithm alg:hcon-graph-container (Dấu vân tay của một tập độc lập trong đồ thị)
Đầu vào: một đồ thị $G$ trên tập có thứ tự $V$, một giới hạn $R \ge 0$ và một tập độc lập $I$ của $G$.

1. Bắt đầu với $A = V$ và $S = \emptyset$.
2. Nếu $\lvert A \rvert \le R$, thì dừng lại. Kết quả là $S$ và $A$.
3. Gọi $v \in A$ là một đỉnh có bậc lớn nhất trong $G[A]$. Nếu có nhiều đỉnh như vậy, lấy đỉnh đầu tiên theo thứ tự.
4. Nếu $v \in I$, đưa $v$ vào $S$, rồi bỏ $v$ và mọi đỉnh kề của nó khỏi $A$. Nếu $v \notin I$, chỉ bỏ $v$ khỏi $A$. Quay lại bước 2.
:::

Mỗi lần, bước 4 bỏ đi ít nhất một đỉnh, nên thuật toán dừng. Ta viết $S(I)$ và $A(I)$ cho kết quả của thuật toán. @fig:hcon-graph-algorithm cho thấy một lần chạy.

::: figure fig:hcon-graph-algorithm {fig=d7-hcon-graph-algorithm width=1}
Thuật toán trên chu trình độ dài 8 có các đỉnh $1, \dots, 8$ với giới hạn $R = 4$, cho tập độc lập $I = \{1, 4, 7\}$ (các hình vuông). Các hình vuông lớn tô đặc là các đỉnh được chọn, các dấu chéo là các đỉnh bị loại, và các đỉnh khác còn mở. Bên trái: sau câu hỏi về 1, với câu trả lời “có”. Ở giữa: sau câu hỏi về 4, với câu trả lời “có”. Lúc này còn hai đỉnh mở, và thuật toán dừng. Bên phải: container $\{1, 4\} \cup \{6, 7\}$.
:::

::: lemma lem:hcon-graph-container (Container cho đồ thị)
Cho $G$ là một đồ thị có $n \ge 1$ đỉnh theo một thứ tự cố định, và cho $R \ge 0$.

1. Với mỗi tập độc lập $I$ của $G$, ta có $S(I) \subseteq I \subseteq S(I) \cup A(I)$, hai tập $S(I)$ và $A(I)$ rời nhau, và $\lvert A(I) \rvert \le R$.
2. Nếu $I$ và $I'$ là các tập độc lập với $S(I) = S(I')$, thì $A(I) = A(I')$.
3. Cho $0 < \beta \le 1$, cho $R > 0$, và cho $q \ge 0$ là một số nguyên thỏa mãn $n e^{-\beta q} \le R$. Giả sử
$$ e(G[U]) \ge \beta \binom{\lvert U \rvert}{2} \qquad \text{với mỗi } U \subseteq V \text{ thỏa mãn } \lvert U \rvert > R . $$ {#eq:hcon-dense}
Khi đó $\lvert S(I) \rvert \le q$ với mỗi tập độc lập $I$ của $G$.
:::

::: proof
*Phần 1.* Thuật toán chỉ đưa các phần tử của $I$ vào $S$. Một đỉnh $u$ bị bỏ khỏi $A$ trong ba trường hợp. Hoặc $u$ được đưa vào $S$, hoặc $u$ là đỉnh $v$ của bước 3 và $u \notin I$, hoặc $u$ là một đỉnh kề của một đỉnh $v \in I$. Trong trường hợp cuối, $u \notin I$, vì $I$ độc lập. Vậy khi thuật toán kết thúc, mỗi phần tử của $I$ thuộc $S$ hoặc vẫn còn trong $A$. Một đỉnh trong $S$ không còn thuộc $A$, và bước 2 cho cận của $\lvert A \rvert$.

*Phần 2.* Tập $I$ chỉ được dùng trong bước 4, ở câu hỏi “có phải $v \in I$ không?” Nếu câu trả lời là “có”, thì $v \in S(I)$. Nếu câu trả lời là “không”, thì $v \notin S(I)$, vì $S(I) \subseteq I$. Vậy với mỗi đỉnh $v$ của bước 3, câu trả lời trùng với câu trả lời cho câu hỏi “có phải $v \in S(I)$ không?” Bây giờ cho $S(I) = S(I')$, và so sánh hai lần chạy. Hai lần chạy bắt đầu với cùng các tập. Chừng nào hai tập $A$ còn giống nhau, bước 3 còn lấy cùng một đỉnh trong cả hai lần chạy, vì các trường hợp bằng nhau được quyết định theo thứ tự cố định. Khi đó hai câu trả lời giống nhau, nên hai tập $A$ mới giống nhau. Do đó hai lần chạy giống hệt nhau, và các kết quả cũng vậy.

*Phần 3.* Giả sử thuật toán đến bước 3 với một tập $A$. Khi đó $\lvert A \rvert > R$, và theo @eq:hcon-dense, bậc trung bình của $G[A]$ là
$$ \frac{2 e(G[A])}{\lvert A \rvert} \ge \beta \big( \lvert A \rvert - 1 \big) . $$
Vậy $v$ có ít nhất $\beta(\lvert A \rvert - 1)$ đỉnh kề trong $A$. Nếu $v \in I$, bước 4 bỏ đi ít nhất $1 + \beta(\lvert A \rvert - 1) \ge \beta \lvert A \rvert$ đỉnh. Vậy tập mới có không quá $(1 - \beta)\lvert A \rvert \le e^{-\beta} \lvert A \rvert$ phần tử. Các bước với $v \notin I$ cũng làm $A$ nhỏ đi. Sau $q$ câu trả lời “có”, ta có $\lvert A \rvert \le n e^{-\beta q} \le R$, và thuật toán dừng. Vậy không còn câu trả lời “có” nào nữa.
:::

Theo phần 2, ta có thể viết $f(S(I)) = S(I) \cup A(I)$. Tập này được xác định bởi $S(I)$ và chứa $I$. Đây là container của $I$. Trong tình huống của phần 3, cho $I$ là một tập độc lập có $m$ phần tử. Khi đó $S(I)$ có $s \le q$ phần tử, và $m - s$ phần tử còn lại của $I$ nằm trong $A(I)$. Tập $A(I)$ có không quá $R$ phần tử và chỉ phụ thuộc vào $S(I)$. Vậy số tập độc lập của $G$ có $m$ phần tử không vượt quá
$$ \sum_{s=0}^{\min(q, m)} \binom ns \binom{\lfloor R \rfloor}{m - s} . $$ {#eq:hcon-kw-count}

::: example ex:hcon-cycle (Các tập độc lập của chu trình độ dài 8)
Cho $G$ là chu trình có các đỉnh $1, 2, \dots, 8$ theo thứ tự này, và cho $R = 4$. Một tập có nhiều hơn 4 đỉnh của $C_8$ chứa hai đỉnh kề nhau, nên @eq:hcon-dense đúng với một $\beta > 0$ nào đó.

Trong bước đầu tiên, mọi bậc đều bằng 2, nên ta hỏi về 1. Nếu $1 \in I$, thì các đỉnh $1, 2, 8$ bị bỏ đi, và các đỉnh $3, \dots, 7$ còn mở. Đỉnh đầu tiên có hai đỉnh kề còn mở là 4, và cứ tiếp tục như vậy. Các lần chạy cho sáu cặp.

| $S(I)$ | $A(I)$ | số tập độc lập $I$ |
| --- | --- | --- |
| $\emptyset$ | $\{2, 4, 6, 8\}$ | 16 |
| $\{1\}$ | $\{3, 5, 6, 7\}$ | 10 |
| $\{3\}$ | $\{5, 6, 7, 8\}$ | 8 |
| $\{5\}$ | $\{2, 7, 8\}$ | 6 |
| $\{7\}$ | $\{2, 4\}$ | 4 |
| $\{1, 4\}$ | $\{6, 7\}$ | 3 |

Chẳng hạn, mỗi tập có dấu vân tay $\{3\}$ là hợp của $\{3\}$ và một tập con độc lập của đường đi $5, 6, 7, 8$, và có 8 tập con như vậy. Tổng là 47, đúng bằng số tất cả các tập độc lập của $C_8$. Vậy 47 tập nằm trong sáu container, và mỗi container có không quá 5 phần tử.
:::

::: pitfall pit:hcon-order (Cách chọn đỉnh phải biết được từ $S$)
Giả sử trong bước 3, để giữ cho $S$ nhỏ, ta ưu tiên các đỉnh có bậc lớn nhất mà *không* thuộc $I$. Khi đó phần 2 không còn đúng. Cho $G$ có hai đỉnh 1 và 2 và không có cạnh nào, và cho $R = 1$. Khi $I = \{1\}$ thì ta hỏi về 2, còn khi $I = \{2\}$ thì ta hỏi về 1, và cả hai câu trả lời đều là “không”. Cả hai tập có dấu vân tay $\emptyset$, nhưng đỉnh còn mở là 1 trong trường hợp thứ nhất và là 2 trong trường hợp thứ hai.
:::

## Các đồ thị không chứa chu trình độ dài 4

Có bao nhiêu đồ thị trên $[n]$ không chứa chu trình độ dài 4? Theo @thm:tur-c4, ta có $\operatorname{ex}(n, C_4) = \big( \frac12 + o(1) \big) n^{3/2}$. Các đồ thị con của một đồ thị cực trị cho ít nhất $2^{(1/2 + o(1)) n^{3/2}}$ đồ thị như vậy. Ở chiều ngược lại, có không quá
$$ \sum_{m \le \operatorname{ex}(n, C_4)} \binom{\binom n2}{m} \le 2^{C' n^{3/2} \log n} $$
đồ thị như vậy, với một hằng số $C'$, vì mỗi đồ thị có không quá $\operatorname{ex}(n, C_4)$ cạnh. Hai số mũ khác nhau một thừa số $\log n$. Kleitman và Winston nghĩ ra thuật toán của họ để chứng minh một định lý, và định lý ấy bỏ được thừa số này.

::: theorem thm:hcon-c4-free (Kleitman và Winston)
Có một hằng số $C$ sao cho với mỗi $n \ge 1$, có không quá $2^{C n^{3/2}}$ đồ thị trên $[n]$ không chứa chu trình độ dài 4.
:::

Kế hoạch của chứng minh như sau. Ta dựng đồ thị bằng cách thêm từng đỉnh một. Đỉnh mới được nối với một tập $I$ các đỉnh cũ, và không có hai phần tử nào của $I$ được phép có một đỉnh kề chung trong số các đỉnh cũ. Vậy $I$ là một tập độc lập của một đồ thị nào đó. Ta chọn thứ tự các đỉnh sao cho các đỉnh cũ có bậc lớn. Khi đó đồ thị này có nhiều cạnh trong mỗi tập lớn, và @lem:hcon-graph-container cho một cận của số các tập $I$.

::: proof
*Thứ tự.* Cho $F$ là một đồ thị trên $[n]$ không chứa chu trình độ dài 4. Gọi $u_n$ là một đỉnh có bậc nhỏ nhất trong $F$, gọi $u_{n-1}$ là một đỉnh có bậc nhỏ nhất trong $F - u_n$, và cứ tiếp tục như vậy. Ta được một thứ tự $u_1, \dots, u_n$ của các đỉnh, trong đó với mỗi $m < n$, đỉnh $u_{m+1}$ có bậc nhỏ nhất trong $F_{m+1} = F[\{u_1, \dots, u_{m+1}\}]$. Có $n!$ thứ tự. Nếu đã cho thứ tự và đồ thị $F_m$, thì $F_{m+1}$ được cho bởi tập $I$ các đỉnh kề của $u_{m+1}$ trong $F_m$. Với $m \ge 1$, gọi $g(m)$ là số lớn nhất các tập $I$ có thể có đối với một đồ thị $F_m$. Khi đó số đồ thị $F$ không vượt quá
$$ n! \prod_{m=1}^{n-1} g(m) . $$ {#eq:hcon-c4-product}
Ta sẽ chứng minh rằng $g(m) \le e^{c \sqrt m}$ với một hằng số $c$, với mọi $m \ge 1$. Vì $\sum_{m < n} \sqrt m \le n^{3/2}$ và $n! \le n^n = e^{n \log n}$, từ đó suy ra định lý.

*Các tập $I$ là độc lập.* Cho $m \ge 1$, cho trước $F_m$, và đặt $d = \lvert I \rvert$. Bậc của $u_{m+1}$ trong $F_{m+1}$ là $d$, và đây là bậc nhỏ nhất. Vậy mỗi đỉnh của $F_m$ có bậc ít nhất là $d$ trong $F_{m+1}$ và ít nhất là $d - 1$ trong $F_m$. Gọi $G$ là đồ thị trên các đỉnh của $F_m$, trong đó hai đỉnh được nối với nhau nếu chúng có một đỉnh kề chung trong $F_m$. Nếu hai phần tử $x, y$ của $I$ có một đỉnh kề chung $z$ trong $F_m$, thì $u_{m+1}, x, z, y$ sẽ là một chu trình độ dài 4 trong $F$. Vậy $I$ là một tập độc lập của $G$ có $d$ phần tử.

*Bậc $d$ không lớn.* Một đỉnh $x$ của $F_m$ có ít nhất $d - 1$ đỉnh kề trong $F_m$. Nếu $d \ge 2$, mỗi đỉnh kề này có ít nhất $d - 2$ đỉnh kề khác $x$. Tất cả các đỉnh này đôi một khác nhau, vì hai đỉnh kề của $x$ không có đỉnh kề chung nào ngoài $x$. Vậy $m \ge 1 + (d-1)(d-2) \ge (d-2)^2$, và $d \le \sqrt m + 2 \le 3 \sqrt m$.

*Khi $d$ nhỏ.* Nếu $d \le \sqrt m / \log (m+1)$, thì có không quá $(m+1)^d \le e^{\sqrt m}$ tập $I$ có $d$ phần tử.

*Khi $d$ lớn.* Bây giờ cho $d > \sqrt m / \log(m+1)$ và $d \ge 4$. Đặt $D = d - 1$, nên $D \ge \frac34 d$. Với một tập $U$ gồm các đỉnh của $F_m$, gọi $d_U(z)$ là số đỉnh kề của $z$ trong $U$, tính theo các cạnh của $F_m$. Hai đỉnh của $U$ có không quá một đỉnh kề chung trong $F_m$. Vậy các cạnh của $G[U]$ ứng với các cặp trong $U$ có một đỉnh kề chung $z$, và
$$ e(G[U]) = \sum_z \binom{d_U(z)}{2} , \qquad \sum_z d_U(z) = \sum_{u \in U} d_{F_m}(u) \ge D \lvert U \rvert . $$
Giả sử $\lvert U \rvert > R = 2m/D$. Khi đó trung bình $a$ của $m$ số $d_U(z)$ ít nhất là $D \lvert U \rvert / m \ge 2$. Hàm $x(x-1)/2$ là hàm lồi, và hàm này tăng với $x \ge \frac12$. Do đó
$$ e(G[U]) \ge m \cdot \frac{a(a-1)}{2} \ge \frac{m a^2}{4} \ge \frac{D^2 \lvert U \rvert^2}{4m} \ge \frac{D^2}{2m} \binom{\lvert U \rvert}{2} . $$
Vậy @eq:hcon-dense đúng với $\beta = D^2/(2m)$ cho mỗi tập $U$ có nhiều hơn $R$ phần tử. Nếu $R \ge m$, thì $D \le 2$, và đây không phải là trường hợp đang xét. Vậy $U = V(F_m)$ là một tập như thế, và $e(G[U]) \le \binom{\lvert U \rvert}2$ cho $\beta \le 1$. Ta chọn $q = \lceil \beta^{-1} \log(m + 1) \rceil$. Khi đó $m e^{-\beta q} < 1 < R$, vì $D \le m - 1$. Cận @eq:hcon-kw-count nói rằng có không quá
$$ \sum_{s=0}^{q} \binom ms \cdot \max_{x \le d} \binom{\lfloor R \rfloor}{x} \le (m+1)^q \max_{x \le d} \binom{\lfloor R \rfloor}{x} $$
tập $I$ có $d$ phần tử. Bất đẳng thức đúng vì mỗi tập có không quá $q$ phần tử nhận được từ $q$ lần chọn, mỗi lần chọn một trong $m$ phần tử hoặc chọn “không lấy gì”. Ta tìm cận cho hai thừa số.

Thứ nhất, $\beta^{-1} = 2m/D^2 \le 4m/d^2 < 4 \log^2(m+1)$. Vậy $q \le 1 + 4 \log^3(m+1)$, và $(m+1)^q \le e^{\log(m+1) + 4\log^4(m+1)}$. Số mũ này không vượt quá $c_1 \sqrt m$ với một hằng số $c_1$.

Thứ hai, $R = 2m/D \le 3m/d$. Nếu $R \le d$, thì thừa số thứ hai không vượt quá $2^R \le 2^d \le e^{3 \sqrt m}$. Nếu $R > d$, ta dùng $\binom{\lfloor R \rfloor}{x} \le (eR/x)^x$ với $x \ge 1$. Hàm $x \mapsto (eR/x)^x$ tăng với $0 < x \le R$. Vậy thừa số thứ hai không vượt quá
$$ \Big( \frac{eR}{d} \Big)^d \le \Big( \frac{3em}{d^2} \Big)^d = \exp \Big( 2d \log \frac{\sqrt{3em}}{d} \Big) \le \exp \Big( \frac 2e \sqrt{3em} \Big) \le e^{3 \sqrt m} . $$
Ở đây ta đã dùng việc hàm $x \log (b/x)$ có giá trị lớn nhất $b/e$ tại $x = b/e$.

*Lấy tổng.* Vậy với mỗi $d \ge 4$, có không quá $e^{(c_1 + 3) \sqrt m}$ tập $I$ có $d$ phần tử, và với $d \le 3$, có không quá $(m+1)^3$ tập. Số giá trị của $d$ không vượt quá $3\sqrt m + 1$. Vậy $g(m) \le e^{c \sqrt m}$ với một hằng số $c$ và mọi $m \ge 1$.
:::

Bước với $d$ lớn cho thấy tại sao lôgarit biến mất. Dấu vân tay chỉ có $\log^3 m$ phần tử, sai khác một thừa số hằng, nên mỗi phần tử của nó được phép tốn một thừa số $\log m$. Còn $d - s$ phần tử kia được chọn từ một tập có $2m/D$ phần tử, chứ không phải từ tất cả $m$ đỉnh. Khi $d$ gần $\sqrt m$, tập này chỉ có khoảng $2 \sqrt m$ phần tử.

::: check chk:hcon-graphs
1. Trong @ex:hcon-cycle, cặp $S(I)$, $A(I)$ nào ứng với $I = \{5, 8\}$? Hãy theo dõi lần chạy.
2. Cho $G$ là đồ thị đầy đủ có $n$ đỉnh và $R = 1$. Những dấu vân tay nào có thể xuất hiện?
3. Chứng minh của @thm:hcon-c4-free dùng ở chỗ nào giả thiết rằng đỉnh mới có bậc nhỏ nhất?
:::
