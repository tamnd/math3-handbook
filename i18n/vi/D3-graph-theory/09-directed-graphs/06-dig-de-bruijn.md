---
title: "Đồ thị có hướng Euler và dãy de Bruijn"
source: content/D3-graph-theory/09-directed-graphs/06-dig-de-bruijn.md
source_hash: "5ea674cd"
translator: agent
reviewed_by: ""
---

Một ổ khóa cửa mở ra khi bốn chữ số được gõ sau cùng là mã khóa. Một tên trộm gõ lần lượt cả $10^4$ mã cần $40000$ lần bấm phím. Liệu một dãy ngắn hơn có thể chứa mọi mã dưới dạng bốn chữ số liên tiếp không? Câu trả lời đến từ định lý Euler cho đồ thị có hướng.

## Chu trình Euler

Trong mục này, một đồ thị có hướng có thể có [khuyên]{.idx}, tức là các cung $vv$ từ một đỉnh tới chính nó. Một khuyên thêm 1 vào bậc ra và 1 vào bậc vào của đỉnh của nó.

::: definition def:dig-eulerian (Đồ thị có hướng Euler)
Một [chu trình Euler]{.idx} của một đồ thị có hướng $D$ là một hành trình có hướng khép kín dùng mỗi cung của $D$ đúng một lần. Đồ thị $D$ là một **đồ thị có hướng Euler** nếu nó có một chu trình Euler.
:::

::: lean def:dig-eulerian
:::

[Đồ thị nền]{.idx} của $D$ quên đi hướng của các cung và bỏ các khuyên.

::: theorem thm:dig-euler-directed (Định lý Euler cho đồ thị có hướng) {lean="none: the Digraph library of Mathlib has no walks and no Euler circuits"}
Cho $D$ là một đồ thị có hướng có ít nhất một cung, với đồ thị nền liên thông. Khi đó $D$ có một chu trình Euler khi và chỉ khi $\deg^{+}(v) = \deg^{-}(v)$ với mọi đỉnh $v$.
:::

::: proof
Một chu trình Euler đi vào và rời khỏi mỗi đỉnh với số lần bằng nhau, nên điều kiện là cần. Với chiều ngược lại, ta đi theo chứng minh của @thm:euler-trail, với một thay đổi. Bắt đầu một hành trình tại một đỉnh $v$ có cung, và đi theo một cung chưa dùng chừng nào còn cung như vậy. Khi hành trình tới một đỉnh $w \ne v$, nó đã dùng số cung đi vào $w$ nhiều hơn số cung rời khỏi $w$ một đơn vị. Vì $\deg^{+}(w) = \deg^{-}(w)$, có một cung chưa dùng rời khỏi $w$. Vậy hành trình chỉ có thể dừng tại $v$, và nó là một hành trình khép kín $C$. Các cung không nằm trên $C$ lại thỏa mãn $\deg^{+} = \deg^{-}$ tại mọi đỉnh. Mỗi thành phần của phần còn lại có một chu trình Euler theo quy nạp theo số cung, và nó có chung một đỉnh với $C$, vì đồ thị nền liên thông. Ghép các chu trình này vào $C$ như trong D1.
:::

Một $D$ liên thông với $\deg^{+} = \deg^{-}$ ở mọi nơi là mạnh, vì mỗi cung nằm trên chu trình Euler. Chứng minh này là thuật toán Hierholzer. Hàm `EulerCircuit` trong `examples/D3/digraph` chạy nó với một ngăn xếp: nó đi tới theo các cung chưa dùng, và khi bị kẹt nó chuyển đỉnh vào chu trình và lùi lại một bước.

```go file=examples/D3/digraph/digraph.go region=euler
next := make([]int, n) // out[v][next[v]] is the first arc at v not used yet
stack := []int{start}
var circuit []int
for len(stack) > 0 {
    v := stack[len(stack)-1]
    if next[v] < len(out[v]) { // go on along an unused arc
        stack = append(stack, out[v][next[v]])
        next[v]++
    } else { // v is stuck: it is the next vertex of the circuit, read backwards
        circuit = append(circuit, v)
        stack = stack[:len(stack)-1]
    }
}
slices.Reverse(circuit)
```

Chu trình được xuất ra theo thứ tự ngược: một đỉnh được ghi khi không còn cung chưa dùng nào rời khỏi nó, và điều này xảy ra sau cùng với đỉnh đầu tiên.

## Dãy de Bruijn

Cố định một bảng chữ cái gồm $k \ge 2$ chữ $0, 1, \dots, k - 1$, và một độ dài $n \ge 2$.

::: definition def:dig-de-bruijn-graph (Đồ thị de Bruijn và dãy de Bruijn)
Một **dãy de Bruijn** cho $k$ và $n$ là một dãy vòng gồm $k^n$ chữ trong đó mỗi từ độ dài $n$ xuất hiện đúng một lần dưới dạng $n$ chữ liên tiếp, khi đọc vòng qua điểm cuối. **Đồ thị de Bruijn** $B(k, n)$ có các đỉnh là $k^{n-1}$ từ độ dài $n - 1$. Với mỗi từ $a_1 a_2 \dots a_n$ độ dài $n$, nó có cung từ $a_1 \dots a_{n-1}$ tới $a_2 \dots a_n$.
:::

::: lean def:dig-de-bruijn-graph
:::

Vậy một cung bỏ chữ đầu tiên của đuôi của nó và thêm một chữ vào cuối. Mỗi đỉnh có bậc ra $k$, một cung cho mỗi chữ được thêm, và bậc vào $k$, một cung cho mỗi chữ bị bỏ. Đồ thị có $k^n$ cung, một cung cho mỗi từ độ dài $n$. Các từ $0 \dots 0$ và $(k-1) \dots (k-1)$ mang khuyên. @fig:dig-de-bruijn cho $B(2, 3)$.

::: theorem thm:dig-de-bruijn (Dãy de Bruijn tồn tại) {lean="none: rests on Euler's theorem for directed graphs"}
Với mọi $k \ge 2$ và $n \ge 2$ có một dãy de Bruijn cho $k$ và $n$.
:::

::: proof
Đồ thị nền của $B(k, n)$ liên thông: từ một từ $x$ ta tới được một từ $y$ sau $n - 1$ bước, bằng cách thêm lần lượt từng chữ của $y$. Mọi đỉnh có $\deg^{+} = \deg^{-} = k$. Vậy theo @thm:dig-euler-directed, $B(k, n)$ có một chu trình Euler $e_1, e_2, \dots, e_N$ với $N = k^n$. Cho $x_i$ là chữ cuối cùng của từ của $e_i$. Đầu của $e_i$ là đuôi của $e_{i+1}$, nên từ của $e_{i+1}$ là từ của $e_i$ bỏ chữ đầu tiên, rồi nối thêm $x_{i+1}$. Theo quy nạp, từ của $e_i$ là $x_{i-n+1} \dots x_{i-1} x_i$, với chỉ số lấy theo modulo $N$. Mỗi từ độ dài $n$ là từ của đúng một cung, nên nó xuất hiện đúng một lần trong dãy vòng $x_1, \dots, x_N$.
:::

Năm 1946, N. G. de Bruijn đã đếm các dãy này [@debruijn1946]. Với $k = 2$ có $2^{2^{n-1} - n}$ dãy như vậy, sai khác một phép quay. Chương 10 đếm các chu trình Euler của một đồ thị có hướng bằng định lý BEST, và được số $(k!)^{k^{n-1}} / k^n$ với mọi $k$. Hàm `DeBruijn` đọc dãy từ chu trình:

```go file=examples/D3/digraph/digraph.go region=debruijn
circuit := EulerCircuit(DeBruijnGraph(k, n), 0)
seq := make([]int, 0, len(circuit)-1)
for _, v := range circuit[1:] {
    seq = append(seq, v%k) // the letter that the arc into v adds
}
```

Với ổ khóa, một dãy de Bruijn cho $k = 10$ và $n = 4$ có $10^4$ chữ số. Gõ dãy đó cùng ba chữ số đầu lặp lại ở cuối, ta thử mọi mã với $10003$ lần bấm phím. Không dãy nào làm tốt hơn, vì mỗi lần bấm phím sau lần thứ ba kết thúc nhiều nhất một mã mới.

::: figure fig:dig-de-bruijn {fig=d3-dig-de-bruijn width=0.62}
Đồ thị de Bruijn $B(2, 3)$. Các đỉnh của nó là bốn từ độ dài 2, và tám cung của nó là các từ độ dài 3, với khuyên tại $00$ và $11$. Các số trên các cung cho một chu trình Euler từ $00$. Các chữ cuối của các cung, theo thứ tự này, cho dãy de Bruijn $0\,1\,0\,1\,1\,1\,0\,0$, chính là kết quả mà `DeBruijn(2, 3)` trả về.
:::

::: check chk:dig-de-bruijn
1. Kiểm tra rằng mọi từ nhị phân độ dài 3 xuất hiện một lần trong dãy vòng $0\,0\,0\,1\,0\,1\,1\,1$.
2. $B(3, 2)$ có bao nhiêu đỉnh và bao nhiêu cung?
3. Một đồ thị có hướng có các cung $12$, $23$, $31$, $14$ và $41$. Nó có chu trình Euler không?
:::
