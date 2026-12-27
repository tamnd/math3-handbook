---
title: "1-cây và các giá"
source: content/C7-combinatorial-optimization/12-travelling-salesman/06-trsp-held-karp.md
source_hash: "7474e1f5"
translator: agent
reviewed_by: ""
---

Một bài toán quy hoạch tuyến tính với các lát cắt là một công cụ nặng. Có cận nào chỉ cần các cây khung không? Một lộ trình bỏ đi một cạnh là một cây khung, nên 31 là một cận cho bản đồ. Cách này lãng phí một cạnh. Ta có thể làm tốt hơn với một cây có thêm một cạnh.

## Một cây có thêm một cạnh

Bỏ ra một thị trấn, chẳng hạn A. Bảy thị trấn còn lại nằm trên một đường đi của lộ trình, và đường đi này có chi phí ít nhất bằng một cây khung rẻ nhất trên chúng. Trên bản đồ, cây này có các con đường BE, BH, DE, DG, BC và CF với 26 km. Thị trấn A cần hai cạnh, và hai cạnh rẻ nhất là AB và AH với 10 km. Vậy mỗi lộ trình dài ít nhất 36 km. Cận này tốt bằng các hình tròn không có hào.

::: definition def:trsp-one-tree (1-cây) {lean="none: Mathlib không có 1-cây"}
Cho $V$ là một tập $n \ge 3$ đỉnh, và cho $s \in V$ là một đỉnh được chọn, gọi là *đỉnh đặc biệt*. Một **1-cây** (one-tree) là một tập $n$ cặp của $V$: các cạnh của một cây khung trên $V \setminus \{s\}$, và hai cạnh tại $s$.
:::

Một 1-cây rẻ nhất là một cây khung rẻ nhất trên $V \setminus \{s\}$ cùng với hai cạnh rẻ nhất tại $s$. Tìm nó cần $O(n^2)$ bước. Một lộ trình là một 1-cây có bậc 2 tại mỗi đỉnh, với mọi cách chọn $s$. Vậy chi phí của một 1-cây rẻ nhất nhiều nhất là $\operatorname{opt}$. Trên bản đồ, các thị trấn đặc biệt từ A đến H cho các cận 36, 35, 37, 37, 36, 37, 37 và 35.

## Giá đặt trên các thị trấn

Trong 1-cây của A, các thị trấn từ A đến H có các bậc 2, 4, 2, 2, 2, 1, 1, 2. Thị trấn B được chuộng quá mức, còn F và G thì chưa được chuộng đủ mức. Ta hãy làm cho B đắt hơn, F và G rẻ hơn. Cho mỗi đỉnh $v$ một giá $p_v$ có dấu tùy ý, và dùng các chi phí mới
$$ c^p(uv) = c(uv) + p_u + p_v . $$
Điều gì xảy ra với một lộ trình? Nó có hai cạnh tại mỗi đỉnh, nên chi phí của nó tăng thêm $2 \sum_v p_v$. Số này như nhau với mọi lộ trình. *Các lộ trình tốt nhất vẫn là các lộ trình tốt nhất.* Nhưng chi phí của một 1-cây có bậc $\deg(v)$ tại $v$ thay đổi một lượng $\sum_v p_v \deg(v)$, nên một 1-cây khác có thể trở thành rẻ nhất. Chi phí của nó, trừ đi phần ta đã cộng vào các lộ trình, là một cận mới:
$$ L(p) = \min_{B} \Bigl( c(B) + \sum_{v} p_v \bigl( \deg_B(v) - 2 \bigr) \Bigr) \ \le \ \operatorname{opt} \qquad \text{với mọi } p \in \mathbb{R}^V . $$ {#eq:trsp-one-tree-bound}
Ở đây $B$ chạy qua mọi 1-cây có đỉnh đặc biệt $s$. Bất đẳng thức đúng vì mỗi lộ trình là một trong các $B$, và với nó mọi hiệu $\deg_B(v) - 2$ bằng 0.

::: example ex:trsp-six-towns (Ba vòng cho sáu thị trấn)
Chỉ lấy các thị trấn C, D, E, F, G, H, với các khoảng cách của chúng từ Mục 12.1, và thị trấn đặc biệt G. Vòng đầu và vòng cuối ở trong @fig:trsp-one-tree.

*Vòng 1.* Mọi giá bằng 0. Cây rẻ nhất trên C, D, E, F, H có các cạnh DE, EH, CD, CF với $4 + 4 + 5 + 5 = 18$. Các cạnh rẻ nhất tại G là GD và GF với $4 + 6 = 10$. Cận là 28. Các bậc của C đến H là 2, 3, 2, 2, 2, 1.

*Vòng 2.* Thị trấn D nhận giá 1 và H nhận giá $-1$. Bây giờ DE có chi phí 5, CD có chi phí 6, GD có chi phí 5 và EH có chi phí 3. Vẫn 1-cây đó là một 1-cây rẻ nhất, và nó có chi phí $5 + 3 + 6 + 5 + 5 + 6 = 30$. Tổng các giá bằng 0, nên cận là 30.

*Vòng 3.* Các bậc vẫn như cũ, nên D nhận giá 2 và H nhận giá $-2$. Bây giờ CD có chi phí $5 + 2 = 7$, và CH cũng có chi phí $9 - 2 = 7$. Có hai 1-cây rẻ nhất, và cả hai có chi phí 32. Một trong hai có các cạnh EH, CF, DE, CH, GD, GF. Đó là lộ trình C, F, G, D, E, H. Độ dài của nó là $5 + 6 + 4 + 4 + 4 + 9 = 32$, đúng bằng cận. Vậy nó là một lộ trình tốt nhất.
:::

::: figure fig:trsp-one-tree {fig=c7-trsp-one-tree width=0.95}
Sáu thị trấn với thị trấn đặc biệt G. Số ở mỗi thị trấn là giá của nó. (a) Khi không có giá, 1-cây rẻ nhất dài 28 km. Thị trấn D có ba cạnh, và H có một cạnh. (b) Với giá 2 ở D và $-2$ ở H, cạnh CH có chi phí bằng CD. Bây giờ có một 1-cây rẻ nhất là một lộ trình dài 32 km.
:::

## Các giá tốt nhất

Cận này có thể tốt đến mức nào? Giá trị lớn nhất của $L$ là **cận Held-Karp**. Held và Karp cũng là hai cái tên gắn với một cái bảng cho lời giải chính xác (@thm:dyp-held-karp). Đó là hai thứ khác nhau. Cái bảng là quy hoạch động trên các tập con, và nó cần thời gian mũ. Cận ở đây cần các cây khung và các giá. Cái bảng có từ năm 1962 [@held1962], còn cận đến từ hai bài báo năm 1970 và 1971 [@heldkarp1970; @heldkarp1971].

::: theorem thm:trsp-held-karp (Held và Karp) {lean="none: cần đa diện cây khung và định lý đối ngẫu cho bao nguyên"}
Cho $n \ge 3$, cho $s$ là một đỉnh đặc biệt bất kỳ, và cho $c$ là các chi phí bất kỳ. Khi đó
$$ \max_{p \in \mathbb{R}^V} L(p) = \operatorname{sub} . $$
Vậy cận Held-Karp bằng giá trị của bài toán nới lỏng theo lộ trình con, và nó không phụ thuộc vào $s$.
:::

::: proof
*Các 1-cây là các điểm nguyên của một đa diện lồi.* Gọi $Q$ là tập mọi $x \in \mathbb{R}^E$ sao cho

- $x(\delta(s)) = 2$, và $0 \le x_e \le 1$ với mỗi cạnh $e$ tại $s$;
- các tọa độ của $x$ trên các cặp của $V \setminus \{s\}$ lập thành một điểm của đa diện cây khung của đồ thị đầy đủ trên $V \setminus \{s\}$.

Hai điều kiện nói về các tọa độ khác nhau, nên $x$ là một góc của $Q$ khi và chỉ khi cả hai phần đều là góc. Phần thứ hai có các góc với tọa độ 0 và 1 theo @thm:spst-tree-polytope. Trong phần thứ nhất, giả sử có một tọa độ không nguyên. Tổng là 2, nên có hai tọa độ nằm hẳn giữa 0 và 1. Tăng một tọa độ và giảm tọa độ kia cùng một lượng nhỏ, và cũng làm theo chiều ngược lại. Khi đó điểm này là trung điểm của hai điểm khác nên không phải là góc. Vậy mọi góc của $Q$ là nguyên, và tập đa diện bị chặn $Q$ là nguyên. Các điểm nguyên của nó có các tọa độ 0 và 1. Trong phần thứ hai, một điểm như vậy là một tổ hợp lồi của các cây, và một vectơ gồm các số 0 và 1 chỉ có thể là tổ hợp lồi của những vectơ như vậy nếu tất cả chúng đều bằng nó. Vậy các điểm nguyên của $Q$ chính là các 1-cây.

*Các giá cho các bậc còn lại.* Ta áp dụng @thm:tuni-geoffrion với giá trị lớn nhất của $-cx$, với tập $Q$ này, và với các phương trình $x(\delta(v)) = 2$ cho $v \neq s$. Một lộ trình thỏa mãn tất cả, nên giả thiết của định lý được thỏa mãn, và các giá trị là hữu hạn. Các ràng buộc là phương trình, nên các giá là tự do. Hàm của định lý là
$$ \max_{B} \Bigl( - c(B) + \sum_{v \neq s} p_v \bigl( 2 - \deg_B(v) \bigr) \Bigr) = - L(p) . $$
Giá của $s$ không có mặt ở đây, và nó cũng không có vai trò gì trong $L$, vì $\deg_B(s) = 2$ với mỗi 1-cây. Định lý nói rằng giá trị nhỏ nhất của $-L$ đạt được. Vì $Q$ nguyên, nó bằng giá trị của bài toán quy hoạch tuyến tính. Khi đổi dấu:
$$ \max_p L(p) = \min \{cx : x \in Q, \ x(\delta(v)) = 2 \text{ với mỗi } v \in V\} . $$ {#eq:trsp-held-karp-program}

*Cùng một đa diện.* Còn phải chứng minh rằng tập $R$ ở vế phải của @eq:trsp-held-karp-program là đa diện lộ trình con. Cả hai tập thỏa mãn mọi phương trình bậc, nên @eq:trsp-inside đúng trong cả hai, $2 x(E[U]) + x(\delta(U)) = 2 \lvert U \rvert$.

Cho $x$ nằm trong đa diện lộ trình con. Với $\emptyset \neq U \subsetneq V$, ta được $x(E[U]) \le \lvert U \rvert - 1$ từ $x(\delta(U)) \ge 2$. Với $U = \{u, v\}$, đây là $x_{uv} \le 1$, điều này cần tại $s$. Với mọi tập khác rỗng $U \subseteq V \setminus \{s\}$, đây là các bất đẳng thức của đa diện cây khung trên $V \setminus \{s\}$. Với $U = V \setminus \{s\}$, ta có $x(\delta(U)) = x(\delta(s)) = 2$, nên $x(E[U]) = \lvert U \rvert - 1$, đúng như ta cần. Vậy $x \in R$.

Cho $x \in R$. Khi đó $x \ge 0$. Cho $\emptyset \neq U \subsetneq V$. Các tập $U$ và $V \setminus U$ có cùng một lát cắt, nên ta có thể giả sử $s \notin U$. Khi đó $x(E[U]) \le \lvert U \rvert - 1$, nên $x(\delta(U)) = 2 \lvert U \rvert - 2 x(E[U]) \ge 2$. Vậy $x$ nằm trong đa diện lộ trình con.
:::

Định lý cũng nói rằng các cây khung cùng với các giá không làm được nhiều hơn bài toán quy hoạch tuyến tính. Đây là quy tắc chung của Mục 7.8: các giá chỉ cho nhiều hơn một bài toán quy hoạch tuyến tính nếu bài toán dễ có các góc phân số. Và nó giải thích các hình tròn. Một giá $p_v$ trong mục này là một bán kính với dấu ngược lại. Một thị trấn được chuộng nhận một hình tròn nhỏ hơn.

## Leo lên bằng các cây khung

Hãy xét thêm một hệ quả của @eq:trsp-one-tree-bound. Cho $B$ là một 1-cây rẻ nhất với các giá $p$. Với mọi bộ giá khác $q$, ta có
$$ L(q) \ \le \ c(B) + \sum_v q_v \bigl( \deg_B(v) - 2 \bigr) = L(p) + \sum_v (q_v - p_v) \bigl( \deg_B(v) - 2 \bigr) . $$ {#eq:trsp-ascent-direction}
Vậy vectơ $\deg_B - 2$ là một hướng mà theo đó $L$ có thể tăng. Nếu mọi bậc là 2, thì tổng bằng 0 với mọi $q$, và $p$ là tối ưu. Đây là [[subgradient-method|phương pháp dưới gradient]] cho hàm lõm $L$, và nó làm đúng điều ta đã làm bằng tay: quá nhiều cạnh làm cho một thị trấn đắt hơn.

::: algorithm alg:trsp-ascent (Phép leo với các 1-cây) {lean="none: phát biểu nói về một thuật toán; được kiểm tra bằng các phép thử Go"}
Đầu vào: các chi phí $c$ cho $n \ge 3$ đỉnh, một đỉnh đặc biệt $s$, một số vòng $N$, và các độ dài bước $\alpha_1, \dots, \alpha_N > 0$.

1. đặt $p = 0$ và $\ell = -\infty$
2. với $j = 1, \dots, N$:
3. | tìm một 1-cây rẻ nhất $B$ với các chi phí $c^p$, và đặt $\ell = \max \bigl( \ell, \ c^p(B) - 2 \sum_v p_v \bigr)$
4. | nếu mọi bậc trong $B$ là 2, trả về $\ell$ và lộ trình $B$
5. | cộng $\alpha_j (\deg_B(v) - 2)$ vào $p_v$ với mỗi đỉnh $v$
6. trả về $\ell$
:::

::: proposition prop:trsp-ascent (Phép leo là đúng) {lean="none: Mathlib không có cây khung với chi phí, nên cận theo 1-cây không có dạng Lean"}
1. Với mọi độ dài bước, giá trị $\ell$ được trả về thỏa mãn $\ell \le \operatorname{sub} \le \operatorname{opt}$. Nếu thuật toán trả về một lộ trình ở bước 4, thì lộ trình này là tốt nhất, và $\ell = \operatorname{opt}$.
2. Thuật toán cần $O(n^2)$ bước cho mỗi vòng.
3. Cho $p^*$ là các giá với $L(p^*) = \operatorname{sub}$. Khi đó
$$ \operatorname{sub} - \ell \ \le \ \frac{\lVert p^* \rVert^2 + 4 n^2 \sum_{j \le N} \alpha_j^2}{2 \sum_{j \le N} \alpha_j} . $$
Vậy $\ell$ tiến tới $\operatorname{sub}$ nếu các bước tiến tới 0 và tổng của chúng là vô hạn, chẳng hạn với $\alpha_j = 1/j$.
:::

::: proof
*Phần 1.* Mỗi số trong bước 3 là một giá trị $L(p)$ nào đó, và $L(p) \le \operatorname{sub}$ theo @thm:trsp-held-karp. Nếu $B$ là một lộ trình, thì $L(p) = c(B)$ theo @eq:trsp-one-tree-bound, nên $\operatorname{opt} \le c(B) = L(p) \le \operatorname{opt}$.

*Phần 2.* Thuật toán Prim tìm cây với $O(n^2)$ bước, và phần còn lại cần $O(n)$ bước.

*Phần 3.* Hàm $-L$ là giá trị lớn nhất của hữu hạn hàm afin, nên nó lồi. Theo @eq:trsp-ascent-direction, vectơ $g$ với $g_v = 2 - \deg_B(v)$ là một dưới gradient của $-L$ tại $p$, và bước 5 thay $p$ bằng $p - \alpha_j g$. Ta cần một cận cho $g$. Các bậc ít nhất là 1 và có tổng $2n$, nên các tọa độ dương của $g$ là 1 và số tọa độ như vậy nhỏ hơn $n$. Tổng mọi tọa độ bằng 0. Vậy $\sum_v \lvert g_v \rvert \le 2n$, và độ dài của $g$ nhiều nhất là $2n$. Các giá $p^*$ tồn tại theo @thm:trsp-held-karp.

Nếu thuật toán dừng ở bước 4, thì $\ell = \operatorname{opt} = \operatorname{sub}$. Nếu không, ta lập luận như với @thm:prox-subgradient-rate trong C4. Gọi $p_j$ là các giá trong vòng $j$ và $g_j$ là dưới gradient ở đó. Theo @eq:trsp-ascent-direction với $q = p^*$, ta có $g_j \cdot (p_j - p^*) \ge \operatorname{sub} - L(p_j) \ge \operatorname{sub} - \ell$, nên
$$ \lVert p_{j+1} - p^* \rVert^2 = \lVert p_j - p^* \rVert^2 - 2 \alpha_j \, g_j \cdot (p_j - p^*) + \alpha_j^2 \lVert g_j \rVert^2 \le \lVert p_j - p^* \rVert^2 - 2 \alpha_j (\operatorname{sub} - \ell) + 4 n^2 \alpha_j^2 . $$
Cộng bất đẳng thức này với $j = 1, \dots, N$. Điểm đầu là $p_1 = 0$ với $\lVert p_1 - p^* \rVert^2 = \lVert p^* \rVert^2$, và bình phương cuối cùng ít nhất là 0. Từ đó ta được cận.

Cho $\alpha_j \to 0$ với tổng vô hạn. Thương $\sum \alpha_j^2 / \sum \alpha_j$ là một trung bình của các $\alpha_j$ với các trọng số $\alpha_j$, và tổng trọng số tiến tới vô hạn. Vậy nó tiến tới 0 cùng với các $\alpha_j$.
:::

```go file=examples/C7/tour/onetree.go region=ascent
p := Zero(len(d))
for k := 1; k <= rounds; k++ {
    t := FindOneTree(d, p, s)
    log = append(log, AscentRound{p, t})
    if best == nil || t.Bound.Cmp(best) > 0 {
        best = t.Bound // each bound is true, so the largest one stays
    }
    a, q, done := step(k, t), make([]*big.Rat, len(p)), true
    for v := range p {
        q[v] = new(big.Rat).Mul(a, big.NewRat(int64(t.Degree[v]-2), 1))
        q[v].Add(q[v], p[v])
        done = done && t.Degree[v] == 2
    }
    if done {
        break
    }
    p = q
}
return log, best
```

Các giá là các phân số, nên mỗi cận là chính xác. Chọn các bước tốt là cả một nghệ thuật. Các phép thử bắt đầu với các bước dài 16 và nhân chúng với $\frac45$ sau mỗi mười vòng. Tổng các bước này hữu hạn, nên phần 3 không bảo đảm gì, nhưng kết quả thì tốt. Với 40 thị trấn ngẫu nhiên của Mục 12.9, ta được 5075.14 sau 150 vòng, và $\operatorname{sub} = 5075.5$.

::: check chk:trsp-held-karp
1. Tìm một 1-cây rẻ nhất của tám thị trấn với thị trấn đặc biệt G. Chi phí của nó là bao nhiêu?
2. Cộng 10 vào mọi giá. $L(p)$ thay đổi thế nào?
3. Trong vòng 2 của @ex:trsp-six-towns, độ dài bước 3 thay cho 1 sẽ cho gì? Cận tốt hơn hay kém hơn 28?
4. $L(p)$ có thể âm không?
:::
