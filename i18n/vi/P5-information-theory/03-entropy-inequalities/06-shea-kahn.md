---
title: "Tập độc lập trong đồ thị đều hai phía"
source: content/P5-information-theory/03-entropy-inequalities/06-shea-kahn.md
source_hash: "1e26d314"
translator: agent
reviewed_by: ""
---

Một [[independent-set|tập độc lập]] của một đồ thị là một tập đỉnh mà giữa chúng không có cạnh nào (@def:col-clique-independent). Tập rỗng là một tập độc lập. Một đồ thị có thể có bao nhiêu tập độc lập?

Ta chỉ xét các đồ thị mà mỗi đỉnh có đúng $d$ đỉnh kề. Khối lập phương của @fig:shea-cube có 8 đỉnh và $d = 3$. Một chương trình tìm được 35 tập độc lập. Đồ thị $K_{3,3}$ chỉ có 6 đỉnh. Các tập độc lập của đồ thị này là các tập con của một phía, nên có $8 + 8 - 1 = 15$ tập, vì tập rỗng thuộc cả hai phía. Để so sánh hai đồ thị có số đỉnh khác nhau, ta cần một thước đo chung. Với $N$ đỉnh, ta so sánh các số $i(G)^{1/N}$, trong đó $i(G)$ là số tập độc lập. Số này là $35^{1/8} = 1.560$ với khối lập phương và $15^{1/6} = 1.570$ với $K_{3,3}$.

Số tập độc lập của một hợp rời là tích của các số tập độc lập của các phần: một tập độc lập của hợp là một cách chọn một tập độc lập trong mỗi phần. Vì vậy thước đo $i(G)^{1/N}$ cho cùng một số với một khối $K_{d,d}$ và với hợp của nhiều khối như vậy. Định lý sau đây nói rằng không đồ thị đều hai phía nào vượt được các khối này.

::: theorem thm:shea-kahn (Tập độc lập trong đồ thị đều hai phía) {lean="none: chưa có trong Mathlib"}
Cho $d \ge 1$, và cho $G$ là một đồ thị hai phía có $N$ đỉnh, trong đó mỗi đỉnh có bậc $d$. Khi đó
$$ i(G) \le \left( 2^{d+1} - 1 \right)^{N/(2d)} . $$ {#eq:shea-kahn}
Dấu bằng xảy ra nếu $G$ là hợp rời của các đồ thị $K_{d,d}$.
:::

Đây là **cận Kahn cho tập độc lập**. Ý tưởng của chứng minh là làm lộ dần một tập độc lập ngẫu nhiên $I$ trong hai bước, trước hết là một phía rồi đến phía kia.

::: proof
Gọi $A$ và $B$ là hai phía. Đếm các cạnh từ cả hai phía, ta được $d |A| = d |B|$, nên $|A| = |B| = \frac N2$. Cho $I$ là một tập độc lập ngẫu nhiên có phân phối đều. Ta xem $I \cap A$ là danh sách các bit cho biết với mỗi $a \in A$ liệu $a \in I$ hay không, và với $B$ cũng vậy. Tập $I$ được xác định bởi $I \cap A$ và $I \cap B$. Vậy
$$ \log i(G) = H(I) = H(I \cap A) + H(I \cap B \mid I \cap A) . $$ {#eq:shea-two-sides}

*Phía $A$.* Với $v \in B$, lân cận $N(v)$ là một tập con của $A$ có $d$ phần tử. Mỗi $a \in A$ nằm trong đúng $d$ tập trong số này, mỗi đỉnh kề của $a$ cho một tập. Bất đẳng thức Shearer cho
$$ H(I \cap A) \le \frac1d \sum_{v \in B} H(I \cap N(v)) . $$
Đặt $q_v = \mathbb{P}(I \cap N(v) = \emptyset)$, và gọi $E$ là bit cho biết $I \cap N(v)$ có rỗng hay không. Bit $E$ là một hàm của $I \cap N(v)$, nên quy tắc dây chuyền cho $H(I \cap N(v)) = H(E) + H(I \cap N(v) \mid E)$. Nếu tập này rỗng, thì không còn gì để biết. Nếu tập này khác rỗng, thì đó là một trong $2^d - 1$ tập. Vậy
$$ H(I \cap N(v)) \le h(q_v) + (1 - q_v) \log(2^d - 1) . $$
Bất đẳng thức này cũng đúng với $q_v = 0$ và với $q_v = 1$. Với $d = 1$, lôgarit cuối cùng bằng 0.

*Phía $B$.* Theo tính cộng tính dưới có điều kiện, $H(I \cap B \mid I \cap A)$ không vượt quá tổng theo $v \in B$ của entropy của bit “$v \in I$” khi biết $I \cap A$. Entropy này là một trung bình trên các giá trị $J$ của $I \cap A$. Nếu $J$ chứa một đỉnh kề của $v$, thì chắc chắn $v \notin I$, và entropy bằng 0. Nếu $J \cap N(v) = \emptyset$, thì entropy của một bit không vượt quá 1. Trường hợp thứ hai có xác suất $q_v$. Vậy $H(I \cap B \mid I \cap A) \le \sum_{v \in B} q_v$.

*Cả hai phía.* Thay các cận vào @eq:shea-two-sides, và viết $q_v = \frac1d \, q_v \log 2^d$:
$$ \log i(G) \le \frac1d \sum_{v \in B} \left( h(q_v) + q_v \log 2^d + (1 - q_v) \log(2^d - 1) \right) . $$ {#eq:shea-kahn-sum}
Đặt $M = 2^d + (2^d - 1) = 2^{d+1} - 1$. Bất đẳng thức Gibbs (@lem:entr-gibbs) cho phân phối $(q_v, 1 - q_v)$ và niềm tin $(\frac{2^d}M, \frac{2^d - 1}M)$ nói rằng
$$ h(q_v) \le q_v \log \frac M{2^d} + (1 - q_v) \log \frac M{2^d - 1} . $$
Vậy mỗi biểu thức trong ngoặc ở @eq:shea-kahn-sum không vượt quá $\log M$. Tổng có $\frac N2$ số hạng, và $\log i(G) \le \frac N{2d} \log(2^{d+1} - 1)$.

*Dấu bằng.* Các tập độc lập của $K_{d,d}$ là các tập con của một phía, và có $2^d + 2^d - 1$ tập như vậy. Hợp rời của $k$ đồ thị này có $N = 2dk$ đỉnh và $(2^{d+1} - 1)^k$ tập độc lập, và $k = \frac N{2d}$.
:::

@fig:shea-kahn cho thấy hai trường hợp tại một đỉnh. Một đỉnh $v \in B$ chỉ đóng góp cho entropy của bước thứ hai nếu lân cận của $v$ không có đỉnh nào thuộc $I$, và khi đó bước thứ nhất đã mất entropy tại $v$. Số $q_v$ cho biết hai bước chia nhau entropy như thế nào, và bất đẳng thức Gibbs tìm ra cách chia tốt nhất.

::: figure fig:shea-kahn {fig=p5-shea-kahn width=1.0 panels=2}
Một đỉnh $v \in B$ với $d = 3$ đỉnh kề của nó trong $A$. Bên trái: không đỉnh kề nào thuộc $I$, với xác suất $q_v$. Khi đó $v$ tự do, và có nhiều nhất một bit entropy. Bên phải: ít nhất một đỉnh kề thuộc $I$. Khi đó $v$ không thuộc $I$, và phần của $I$ trong lân cận có nhiều nhất $2^3 - 1 = 7$ giá trị.
:::

::: example ex:shea-kahn-numbers (Hai đồ thị)
Chu trình có 6 đỉnh có $d = 2$ và $N = 6$. Cận là $7^{3/2} = 18.52$, và chương trình đếm được 18 tập độc lập. Khối lập phương có $d = 3$ và $N = 8$, và cận là $15^{4/3} = 36.99$ so với 35.

Khối lập phương mất phần nào ở đâu? Nếu $I \cap N(v)$ rỗng, thì đỉnh $v$ tự do, và phần còn lại của $I$ là một tập độc lập bất kỳ của một hình sao với ba cánh. Có $2^3 + 1 = 9$ tập như vậy. Trường hợp này cho $2 \cdot (2^3 + 1) = 18$ trong 35 tập. Vậy $q_v = \frac{18}{35} = 0.514$, gần giá trị tốt nhất $\frac8{15} = 0.533$. Hai bước có $H(I \cap A) = 3.072$ và $H(I \cap B \mid I \cap A) = 2.057$, với tổng là $\log 35 = 5.129$. Bước thứ hai bằng đúng $4 q_v$, vì mỗi đỉnh tự do là một bit cân đối. Bất đẳng thức Shearer cho bước thứ nhất cận 3.131. Cận $\log 7$ cho một tập $I \cap N(v)$ khác rỗng nâng số này lên 3.151. Vậy gần như toàn bộ phần mất mát nằm ở bước thứ nhất.
:::

Hàm `IndependentSets` đếm bằng cách chọn tại một đỉnh $v$: hoặc $v$ không thuộc tập, hoặc $v$ thuộc tập và khi đó các đỉnh kề của $v$ không thuộc tập. Số `free` có một bit cho mỗi đỉnh mà ta chưa quyết định gì.

```go file=examples/P5/shearer/shearer.go region=independent
// IndependentSets counts the independent subsets of the set free, where
// near[v] is the neighbourhood of the vertex v. The empty set counts.
func IndependentSets(near []uint32, free uint32) int {
    if free == 0 {
        return 1
    }
    v := bits.TrailingZeros32(free)
    free &^= 1 << v
    return IndependentSets(near, free) + IndependentSets(near, free&^near[v])
}
```

## Đồ thị đều có chu trình lẻ

Cận này có đúng với một đồ thị đều không phải là đồ thị hai phía không? Chứng minh đã dùng hai phía ngay ở bước đầu tiên. Với $K_4$, ta có $d = 3$, số tập độc lập là $5$ và cận là $15^{2/3} = 6.08$. Với $C_5$, hai số này là 11 và $7^{5/4} = 11.39$. Noga Alon và Jeff Kahn nêu câu hỏi này, và năm 2010 Yufei Zhao chứng minh rằng câu trả lời là có.

::: theorem thm:shea-zhao (Tập độc lập trong đồ thị đều, được phát biểu mà không chứng minh) {lean="none: chưa có trong Mathlib"}
Cho $d \ge 1$, và cho $G$ là một đồ thị có $N$ đỉnh, trong đó mỗi đỉnh có bậc $d$. Khi đó $i(G) \le (2^{d+1} - 1)^{N/(2d)}$.
:::

Chứng minh của Zhao [@zhao2010] không lặp lại lập luận bằng entropy. Chứng minh này so sánh $G$ với một đồ thị hai phía có hai bản sao của mỗi đỉnh của $G$. @exr:shea-zhao dẫn bạn đi qua chứng minh đó.

::: check chk:shea-kahn
1. Kiểm tra trực tiếp trường hợp $d = 1$ của @thm:shea-kahn.
2. Với $G = K_{d,d}$, số $q_v$ bằng bao nhiêu, và vì sao mỗi bước của chứng minh là một đẳng thức?
3. Chứng minh dùng bất đẳng thức Shearer cho các tập $N(v)$ với $v \in B$. Tính cộng tính dưới sẽ cho cận nào cho $H(I \cap A)$, và từ đó suy ra cận nào cho $i(G)$?
:::
