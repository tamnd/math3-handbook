---
title: Ôtômat hữu hạn và mẫu
source: content/D2-combinatorics/06-transfer-matrix/05-tfm-automata.md
source_hash: "854cf54b"
translator: agent
reviewed_by: ""
---

Một đồ thị trạng thái đọc một từ từng chữ cái một là một ôtômat hữu hạn. Mục này định nghĩa các ôtômat và các ngôn ngữ mà chúng chấp nhận, chứng tỏ rằng mỗi ngôn ngữ như vậy có một hàm sinh hữu tỉ, rồi đếm các từ tránh một mẫu cho trước. Với các mẫu, câu trả lời có dạng đóng, do Guibas và Odlyzko tìm ra, và nó giải quyết một trò chơi tung đồng xu.

## Ôtômat và ngôn ngữ chính quy

Cố định một bảng chữ cái hữu hạn $\Sigma$ gồm $q$ chữ cái. Một ngôn ngữ là một tập các từ trên $\Sigma$, và hàm sinh của nó là $\sum_n \ell_n x^n$, trong đó $\ell_n$ là số từ độ dài $n$ của nó.

::: definition def:tfm-automaton (Ôtômat hữu hạn)
Một **ôtômat hữu hạn** trên $\Sigma$ gồm một tập hữu hạn $S$ các trạng thái, một trạng thái đầu $s_0 \in S$, một tập $F \subseteq S$ các trạng thái chấp nhận, và một hàm $\delta : S \times \Sigma \to S$, các phép chuyển. Ôtômat đọc một từ $a_1 a_2 \cdots a_n$ từ trạng thái $s_0$ qua các trạng thái $s_i = \delta(s_{i-1}, a_i)$, và nó chấp nhận từ đó khi $s_n \in F$.
:::

::: lean def:tfm-automaton
:::

Ta vẽ một ôtômat thành một đồ thị có hướng với một cạnh $s \to \delta(s, a)$ mang nhãn $a$ cho mỗi trạng thái $s$ và mỗi chữ cái $a$. Mỗi trạng thái có $q$ cạnh đi ra, mỗi chữ cái một cạnh, nên một từ cũng chính là một hành trình từ $s_0$ có cùng độ dài. Các ôtômat như vậy được gọi là tất định, và chúng là loại duy nhất ta dùng.

::: definition def:tfm-regular-language (Ngôn ngữ chính quy)
Một ngôn ngữ là một **ngôn ngữ chính quy** khi nó là tập các từ được một ôtômat hữu hạn nào đó chấp nhận.
:::

::: lean def:tfm-regular-language
:::

Các từ không có hai số một kề nhau tạo thành một ngôn ngữ chính quy. Ôtômat của nó có các trạng thái 0 và 1 của @fig:tfm-state-graph, tức là chữ cái cuối, cả hai đều là trạng thái chấp nhận, và một trạng thái thứ ba không chấp nhận mà ôtômat đi vào tại lần gặp 11 đầu tiên và không bao giờ rời đi. Trạng thái đầu là 0, như thể từ đó đứng sau một số 0.

::: theorem thm:tfm-automaton-rational (Ngôn ngữ chính quy có hàm sinh hữu tỉ) {lean="none: needs Cramer's rule over power series for the DFA matrix"}
Cho $L$ là ngôn ngữ của một ôtômat hữu hạn với các trạng thái $1, \dots, m$, và gọi $A$ là ma trận $m \times m$ có phần tử $a_{st}$ là số chữ cái $a$ với $\delta(s, a) = t$. Khi đó
$$ \sum_{n \ge 0} \ell_n x^n = \mathbf{e}^{\mathsf T} (I - xA)^{-1} \mathbf{f} , $$
trong đó $\mathbf{e}$ đánh dấu trạng thái đầu và $\mathbf{f}$ đánh dấu các trạng thái chấp nhận. Vậy hàm sinh của $L$ là một thương của các đa thức với mẫu số $\det(I - xA)$.
:::

::: proof
Mỗi từ độ dài $n$ cho một hành trình độ dài $n$ từ $s_0$, và mỗi hành trình như vậy đến từ một từ, vì các cạnh đi ra khỏi một trạng thái mang các chữ cái khác nhau. Từ đó thuộc $L$ khi hành trình kết thúc trong $F$. Vậy $\ell_n = \sum_{t \in F} (A^n)_{s_0 t}$, và @thm:tfm-transfer cho phần còn lại.
:::

Chiều ngược lại không đúng: một hàm sinh hữu tỉ không nhất thiết đến từ một ngôn ngữ chính quy. Kleene chứng minh năm 1956 rằng các ngôn ngữ chính quy là các ngôn ngữ được mô tả bởi các biểu thức chính quy, dựng từ các chữ cái bằng phép hợp, phép ghép nối và phép lặp. Năm 1959 Rabin và Scott chứng tỏ rằng các ôtômat có thể chọn giữa nhiều phép chuyển không chấp nhận thêm ngôn ngữ nào ngoài các ngôn ngữ của @def:tfm-automaton. Cuốn sách này không chứng minh định lý nào trong hai định lý đó; các bài báo gốc là [@kleene1956] và [@rabinscott1959].

## Ôtômat của một mẫu

Cho $w = w_1 w_2 \cdots w_k$ là một từ, gọi là mẫu. Một từ $u$ chứa $w$ khi $w$ là một khối các chữ cái liên tiếp của $u$, và ngược lại thì $u$ tránh $w$. Để quyết định điều này trong khi đọc $u$, một ôtômat nhớ độ dài của tiền tố dài nhất của $w$ là hậu tố của các chữ cái đã đọc đến lúc đó. Điều này cho các trạng thái $0, 1, \dots, k$, trong đó $k$ nghĩa là $w$ đã xuất hiện.

Từ trạng thái $j < k$, chữ cái $w_{j+1}$ dẫn đến $j + 1$. Mọi chữ cái $a$ khác dẫn đến một trạng thái ngắn hơn, và ta tìm nó từ một trường hợp nhỏ hơn. Gọi $f(j)$ là trạng thái của ôtômat sau khi nó đọc $w_2 \cdots w_j$, tức là tiền tố bỏ đi chữ cái đầu. Tiền tố dài nhất của $w$ kết thúc văn bản $w_1 \cdots w_j a$ ngắn hơn $j + 1$, nên nó là một hậu tố của $w_2 \cdots w_j a$, và $\delta(j, a) = \delta(f(j), a)$. Các trạng thái $f(j)$ là các liên kết thất bại của Knuth, Morris và Pratt, và chúng thỏa mãn $f(j + 1) = \delta(f(j), w_{j+1})$. Ôtômat của mẫu 0110 được vẽ trong @fig:tfm-automaton.

::: figure fig:tfm-automaton {fig=d2-tfm-automaton width=0.95}
Ôtômat của mẫu 0110 trên các chữ cái 0 và 1. Trạng thái $j$ là độ dài của tiền tố dài nhất của 0110 kết thúc văn bản đã đọc. Các cạnh đi tới đọc chữ cái tiếp theo của mẫu, và các cạnh được tô màu là các bước lùi, tìm được từ các liên kết thất bại. Trạng thái 4 không chấp nhận gì thêm và giữ các cạnh của nó quay về chính nó.
:::

::: algorithm alg:tfm-pattern-automaton (Ôtômat của một mẫu)
1. đầu vào: một mẫu $w_1 \cdots w_k$ trên $\Sigma$; đầu ra: các phép chuyển $\delta(j, a)$ với $0 \le j \le k$
2. $f \leftarrow 0$
3. với $j = 0, 1, \dots, k$:
4. | với mỗi chữ cái $a$: nếu $j = k$, $\delta(j, a) \leftarrow k$; ngược lại nếu $a = w_{j+1}$, $\delta(j, a) \leftarrow j + 1$; ngược lại nếu $j = 0$, $\delta(0, a) \leftarrow 0$; ngược lại $\delta(j, a) \leftarrow \delta(f, a)$
5. | nếu $1 \le j < k$: $f \leftarrow \delta(f, w_{j+1})$
6. trả về $\delta$
:::

Hàm `Automaton` của `examples/D2/transfer` là thuật toán này với các chữ cái được đánh chỉ số từ 0:

```go file=examples/D2/transfer/transfer.go region=kmp
fail := 0 // the state of the automaton on w[1:q]
for q := 0; q <= k; q++ {
    delta[q] = make([]int, len(alphabet))
    for a := range alphabet {
        switch {
        case q == k:
            delta[q][a] = k
        case w[q] == alphabet[a]:
            delta[q][a] = q + 1
        case q == 0:
            delta[q][a] = 0
        default:
            delta[q][a] = delta[fail][a]
        }
    }
    if q > 0 && q < k {
        fail = delta[fail][indexOf(alphabet, w[q])]
    }
}
```

Các từ tránh $w$ là các hành trình từ 0 ở lại trong các trạng thái $0, \dots, k - 1$, nên theo @thm:tfm-automaton-rational hàm sinh của chúng là hữu tỉ. Nó có một dạng đóng, phụ thuộc vào cách $w$ chồng lên chính nó.

## Đa thức tương quan

::: definition def:tfm-correlation-polynomial (Đa thức tương quan)
Cho $w$ là một từ độ dài $k$. **Đa thức tương quan** của $w$ là
$$ c_w(x) = \sum_{i=0}^{k-1} c_i x^i , $$
trong đó $c_i = 1$ khi $k - i$ chữ cái cuối của $w$ là $k - i$ chữ cái đầu của nó, và $c_i = 0$ trong trường hợp ngược lại.
:::

::: lean def:tfm-correlation-polynomial
:::

Vậy $c_i = 1$ khi $w$ khớp với bản sao của chính nó dịch sang phải $i$ vị trí, trên phần chúng chồng lên nhau. Luôn có $c_0 = 1$. Với 0110, bản sao dịch 3 vị trí chồng lên ở chữ cái 0, nên $c_{0110}(x) = 1 + x^3$. Với 0101, bản sao dịch 2 vị trí chồng lên ở 01, nên $c_{0101}(x) = 1 + x^2$. Với 0000 mọi độ dịch đều được và $c(x) = 1 + x + x^2 + x^3$.

::: theorem thm:tfm-pattern-avoid (Guibas và Odlyzko) {lean="none: the Guibas-Odlyzko equations, long"}
Cho $w$ là một từ độ dài $k$ trên một bảng chữ cái gồm $q$ chữ cái. Hàm sinh của các từ tránh $w$ là
$$ f(x) = \frac{c_w(x)}{x^k + (1 - qx) \, c_w(x)} . $$ {#eq:tfm-pattern-avoid}
:::

::: proof
Gọi $g(x)$ là hàm sinh của các từ kết thúc bằng $w$ và không chứa nó ở chỗ nào khác. Một từ tránh $w$ theo sau bởi một chữ cái hoặc lại tránh $w$, hoặc chỉ có $w$ ở cuối, và mỗi từ khác rỗng thuộc một trong hai loại đó xuất hiện đúng một lần theo cách này. Vậy
$$ f(x) + g(x) = 1 + q x f(x) . $$
Giờ lấy một từ $u$ tránh $w$ và nối thêm $w$. Trong từ $uw$, lần xuất hiện đầu tiên của $w$ kết thúc tại vị trí $\lvert u \rvert + k - i$ với một $i$ nào đó thỏa $0 \le i < k$, vì nó không thể kết thúc bên trong $u$. Khi đó $k - i$ chữ cái cuối của lần xuất hiện đó là $k - i$ chữ cái đầu của $w$, nên $c_i = 1$, và $uw$ là một từ được đếm bởi $g$ theo sau bởi $i$ chữ cái cuối của $w$. Mỗi từ được đếm bởi $g$ và mỗi $i$ với $c_i = 1$ cho một $u$ theo cách này. Vậy
$$ x^k f(x) = g(x) \, c_w(x) . $$
Thế $g = x^k f / c_w$ vào phương trình thứ nhất và giải tìm $f$.
:::

Với $w = 11$, đa thức tương quan là $1 + x$, và @eq:tfm-pattern-avoid cho $(1 + x)/(1 - x - x^2)$, lại là các số Fibonacci $1, 2, 3, 5, \dots$. Với 0110 và 0101 các mẫu số là $1 - 2x + x^3 - x^4$ và $1 - 2x + x^2 - 2x^3 + x^4$, nên hai mẫu này được tránh bởi các số từ khác nhau, dù chúng có cùng độ dài. Các phép kiểm thử so sánh @eq:tfm-pattern-avoid với ôtômat và với phép đếm tất cả các từ, cho các mẫu độ dài đến 5.

## Chờ một mẫu

Tung một đồng xu cân đối, và viết 0 cho mặt ngửa và 1 cho mặt sấp. Gọi $T$ là số lần tung cho đến khi mẫu $w$ xuất hiện lần đầu. Các từ độ dài $n$ có khả năng như nhau, nên $P(T > n) = a_n / 2^n$, trong đó $a_n$ là số từ độ dài $n$ tránh $w$. Trung bình của $T$ là $\sum_{n \ge 1} n P(T = n)$, bằng $\sum_{n \ge 0} P(T > n)$, bằng cách cộng các số hạng $P(T = n)$ theo các hàng $j = 0, \dots, n - 1$.

::: proposition prop:tfm-waiting-time (Thời gian chờ một mẫu) {lean="none: needs probability on words; rests on thm:tfm-pattern-avoid"}
Với một mẫu $w$ độ dài $k$ trên một bảng chữ cái gồm $q$ chữ cái, được rút ngẫu nhiên, số chữ cái trung bình cho đến khi $w$ xuất hiện lần đầu là
$$ q^k c_w(1/q) = \sum_{i \,:\, c_i = 1} q^{k - i} . $$ {#eq:tfm-waiting-time}
:::

::: proof
Trung bình là $\sum_n a_n q^{-n} = f(1/q)$. Chuỗi hội tụ, vì trong mỗi khối $k$ chữ cái mẫu xuất hiện với xác suất $q^{-k}$, nên $P(T > jk) \le (1 - q^{-k})^j$. Tại $x = 1/q$ thừa số $1 - qx$ bằng 0, nên @eq:tfm-pattern-avoid cho $f(1/q) = c_w(1/q) / q^{-k}$.
:::

Với một đồng xu cân đối, mẫu 0110 cần trung bình $16 + 2 = 18$ lần tung, và 0101 cần $16 + 4 = 20$, trong khi 0011 chỉ cần 16. Một mẫu chồng lên chính nó thì xuất hiện chậm hơn. Các lần xuất hiện của nó đến thành cụm, như trong 01010, và trong một chuỗi tung dài mỗi mẫu độ dài 4 xuất hiện trung bình một lần trong 16 vị trí, nên các cụm phải cách xa nhau hơn.

## Trò chơi Penney

Hai người chơi, mỗi người chọn một mẫu độ dài 3, và một đồng xu được tung cho đến khi một trong hai mẫu xuất hiện. Người có mẫu xuất hiện trước thắng. Penney đặt ra trò chơi này năm 1969, và điều bất ngờ là người chơi thứ hai luôn có thể chọn một mẫu có cơ hội tốt hơn. Với hai từ $u$ và $v$ độ dài $k$, số Conway là
$$ uv = \sum_{m=1}^{k} 2^{m-1} \, [\text{} m \text{ chữ cái cuối của } u \text{ là } m \text{ chữ cái đầu của } v] . $$

::: corollary cor:tfm-penney (Quy tắc Conway) {lean="none: rests on the waiting time"}
Cho $A$ và $B$ là hai mẫu khác nhau độ dài $k$. Khi tung một đồng xu cân đối, tỉ lệ cược để $B$ xuất hiện trước $A$ là $(AA - AB) : (BB - BA)$.
:::

::: proof
Gọi $f$ đếm các từ tránh cả hai mẫu, và gọi $g_A$ và $g_B$ đếm các từ kết thúc bằng $A$ hay bằng $B$ và không chứa mẫu nào trước đó. Nối $A$ vào một từ $u$ được đếm bởi $f$. Như trong chứng minh của @thm:tfm-pattern-avoid, lần xuất hiện đầu tiên của một trong hai mẫu trong $uA$ là một $A$ hay một $B$ có $k - i$ chữ cái cuối là $k - i$ chữ cái đầu của $A$. Vậy
$$ x^k f = g_A \, c_{AA} + g_B \, c_{BA} , \qquad x^k f = g_A \, c_{AB} + g_B \, c_{BB} , $$
đẳng thức thứ hai có được bằng cách nối $B$, trong đó $c_{UV}(x)$ là tổng các $x^i$ trên các $i$ mà $k - i$ chữ cái cuối của $U$ là $k - i$ chữ cái đầu của $V$. Tại $x = 1/2$, $2^k c_{UV}(1/2) = 2 \, UV$, và $g_A(1/2)$ và $g_B(1/2)$ là các xác suất $p_A$ và $p_B$ để $A$ hay $B$ xuất hiện trước. Vậy $p_A \, AA + p_B \, BA = p_A \, AB + p_B \, BB$, và điều này cho $p_B (BB - BA) = p_A (AA - AB)$.
:::

Chống lại $A = 111$, nước đáp $B = 011$ có $AA = 7$, $AB = 0$, $BB = 4$ và $BA = 3$, nên $B$ xuất hiện trước với tỉ lệ cược $7 : 1$. Thực ra 111 xuất hiện trước chỉ khi ba lần tung đầu là 111, vì bất kỳ số 0 nào trước đó theo sau bởi 11 đều làm 011 xuất hiện trước. @fig:tfm-penney liệt kê nước đáp tốt nhất cho mỗi mẫu. Các nước đáp đi vòng thành một chu trình, 001 bị 100 thắng, 100 bị 110 thắng, 110 bị 011 thắng, 011 bị 001 thắng, nên không có mẫu nào tốt nhất.

::: figure fig:tfm-penney {fig=d2-tfm-penney width=0.9}
Tám mẫu độ dài 3 và nước đáp tốt nhất cho mỗi mẫu trong trò chơi Penney, với tỉ lệ cược nghiêng về nước đáp. Nước đáp cho $a b c$ là $\bar b a b$, trong đó $\bar b$ là chữ cái còn lại. Các mũi tên được tô màu tạo thành chu trình $001 \to 100 \to 110 \to 011 \to 001$, trong đó mỗi mẫu bị mẫu tiếp theo thắng.
:::

::: check chk:tfm-automata
1. Tìm đa thức tương quan của 0010, và hàm sinh của các từ nhị phân tránh nó.
2. Số lần tung đồng xu cân đối trung bình cho đến khi 111 xuất hiện là bao nhiêu? Cho đến khi 101 xuất hiện?
3. Dùng quy tắc Conway để tìm tỉ lệ cược để 100 xuất hiện trước 000.
:::
