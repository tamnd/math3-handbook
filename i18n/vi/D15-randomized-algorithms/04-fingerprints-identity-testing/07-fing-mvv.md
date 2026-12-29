---
title: "Tìm cặp ghép song song"
source: content/D15-randomized-algorithms/04-fingerprints-identity-testing/07-fing-mvv.md
source_hash: "b3ea3cea"
translator: agent
reviewed_by: ""
---

Bây giờ ta ráp các mảnh lại với nhau. Thuật toán của Mulmuley, Vazirani và Vazirani [@mulmuley1987] tìm một cặp ghép hoàn hảo trong một đồ thị hai phía $G$ có $n$ đỉnh ở mỗi phía và $m$ cạnh. Kế hoạch của nó có bốn dòng.

1. Gán cho mỗi cạnh một trọng số ngẫu nhiên từ $\{1, \dots, 2m\}$. Theo @thm:fing-isolation, với xác suất ít nhất $\frac{1}{2}$, một cặp ghép hoàn hảo $M$ nhẹ hơn mọi cặp ghép khác.
2. Đặt $2^{w(e)}$ vào ma trận Edmonds ở chỗ của biến của mỗi cạnh $e$. Khi đó trong định thức, số hạng của $M$ là lũy thừa nhỏ nhất của $2$.
3. Tính định thức và mọi định thức con của nó cùng một lúc, song song.
4. Cho mỗi cạnh tự quyết định, từ một định thức con, xem nó có nằm trong $M$ không.

## Định lý

Cho $G$ có các đỉnh trái $u_1, \dots, u_n$, các đỉnh phải $v_1, \dots, v_n$, và một trọng số nguyên dương $w(ij)$ trên mỗi cạnh $u_i v_j$. Trọng số của một cặp ghép hoàn hảo $\sigma$ là $w(\sigma) = \sum_i w(i\sigma(i))$. Cho $B$ là ma trận $n \times n$ với
$$ B_{ij} = 2^{w(ij)} \text{ nếu } u_i v_j \text{ là một cạnh}, \qquad
    B_{ij} = 0 \text{ nếu không} . $$
Cho $B^{(ij)}$ là $B$ bỏ đi hàng $i$ và cột $j$, nên $\det B^{(ij)}$ là một [[minor|định thức con]] của $B$.

::: theorem thm:fing-mvv-matching (Mulmuley, Vazirani và Vazirani) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Giả sử $G$ có đúng một cặp ghép hoàn hảo $M$ có trọng số nhỏ nhất, và gọi $W$ là trọng số của nó. Khi đó:

1. $\det B \ne 0$, và $2^W$ là lũy thừa lớn nhất của $2$ là ước của $\det B$;
2. một cạnh $u_i v_j$ nằm trong $M$ khi và chỉ khi $\bigl|\det B^{(ij)}\bigr| \, 2^{w(ij)} / 2^W$ là một số nguyên lẻ.
:::

::: proof
Phần 1. Theo @eq:det-formula, $\det B = \sum_\sigma \operatorname{sgn}(\sigma) \prod_i B_{i\sigma(i)}$. Như trong chứng minh @prop:fing-edmonds, tích ứng với $\sigma$ là $0$ trừ khi $\sigma$ là một cặp ghép hoàn hảo, và khi đó nó là $2^{w(\sigma)}$. Số hạng của $M$ là $\pm 2^W$. Mọi cặp ghép hoàn hảo khác có trọng số $W + 1$ trở lên, vì các trọng số là số nguyên và $M$ là cặp ghép duy nhất có trọng số $W$. Vậy số hạng của nó là một bội của $2^{W+1}$. Do đó $\det B = 2^W (\pm 1 + 2k)$ với một số nguyên $k$. Số $\pm 1 + 2k$ lẻ, nên nó khác $0$, và ta có phần 1.

Phần 2. Cố định một cạnh $u_i v_j$. Cho $B'$ là ma trận $B$ với hàng $i$ bị thay đổi: giữ phần tử $B_{ij} = 2^{w(ij)}$, và đặt $0$ vào mọi chỗ khác của hàng $i$. Khai triển theo phần bù đại số dọc theo hàng $i$ (@prop:cofactor-expansion) chỉ có một số hạng khác không, nên
$$ \det B' = (-1)^{i+j} \, 2^{w(ij)} \det B^{(ij)} . $$
Theo @eq:det-formula, một hoán vị $\sigma$ cho một số hạng khác không trong $\det B'$ chỉ khi $\sigma(i) = j$ và $\sigma$ là một cặp ghép hoàn hảo. Số hạng của nó giống như trong $\det B$. Vậy
$$ \det B' = \sum_{\sigma \text{ là cặp ghép hoàn hảo}, \ \sigma(i) = j}
    \operatorname{sgn}(\sigma) \, 2^{w(\sigma)} . $$
Nếu $u_i v_j \in M$, tổng này chứa số hạng $\pm 2^W$ của $M$, và mọi số hạng khác của nó là bội của $2^{W+1}$. Vậy $\det B' = 2^W \cdot (\text{số lẻ})$. Nếu $u_i v_j \notin M$, mọi số hạng là một bội của $2^{W+1}$, nên $\det B' = 2^W \cdot (\text{số chẵn})$, trong đó số chẵn có thể là $0$. Vì $\bigl|\det B^{(ij)}\bigr| \, 2^{w(ij)} = |\det B'|$, ta có phần 2.
:::

Các số vẫn đủ nhỏ. Với các trọng số nhiều nhất $N$, mỗi phần tử của $B$ có nhiều nhất $N + 1$ bit. Mỗi số hạng trong nhiều nhất $n!$ số hạng của $\det B$ nhiều nhất là $2^{nN}$, và $n! \le n^n$. Vậy $|\det B| \le n^n 2^{nN}$, và $\det B$ có nhiều nhất $nN + n \log_2 n + 1$ bit. Các định thức con có ít bit hơn.

## Thuật toán

::: algorithm alg:fing-mvv (Tìm cặp ghép hoàn hảo song song)
1. với mỗi cạnh $e$, song song: chọn $w(e)$ đều từ $\{1, \dots, N\}$, với $N = 2m$
2. lập $B$ với $B_{ij} = 2^{w(ij)}$ cho mỗi cạnh $u_i v_j$, và $B_{ij} = 0$ nếu không
3. tính $\det B$ và mọi định thức con $\det B^{(ij)}$, song song
4. nếu $\det B = 0$, cho đầu ra “thất bại” và dừng; nếu không, gọi $2^W$ là lũy thừa lớn nhất của $2$ là ước của $\det B$
5. với mỗi cạnh $u_i v_j$, song song: cho nó vào $M'$ nếu $\bigl|\det B^{(ij)}\bigr| 2^{w(ij)} / 2^W$ là một số nguyên lẻ
6. nếu $M'$ là một cặp ghép hoàn hảo, cho đầu ra $M'$; nếu không, cho đầu ra “thất bại”
:::

::: proposition prop:fing-mvv-success (Thành công của thuật toán song song) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Cho $G$ là một đồ thị hai phía có $n$ đỉnh ở mỗi phía, $m$ cạnh và một cặp ghép hoàn hảo. Khi đó @alg:fing-mvv cho đầu ra hoặc “thất bại” hoặc một cặp ghép hoàn hảo của $G$, và nó cho đầu ra một cặp ghép hoàn hảo với xác suất ít nhất $\frac{1}{2}$.
:::

::: proof
Dòng 6 cho đầu ra $M'$ chỉ khi nó là một cặp ghép hoàn hảo. Cho $\mathcal{F}$ là họ các cặp ghép hoàn hảo của $G$, xem như các tập cạnh. Đó là một họ không rỗng các tập con của tập $m$ cạnh. Theo @thm:fing-isolation với $N = 2m$, cặp ghép có trọng số nhỏ nhất là duy nhất với xác suất ít nhất $1 - \frac{m}{2m} = \frac{1}{2}$. Trong trường hợp này, @thm:fing-mvv-matching cho thấy dòng 4 tìm được đúng $W$ và dòng 5 cho $M' = M$. Vậy dòng 6 cho đầu ra $M$.
:::

Mỗi dòng là một bước song song. Các dòng 1, 2, 5 và 6 làm việc riêng trên từng phần tử hay từng cạnh, và với số bộ xử lý là đa thức, mỗi dòng mất thời gian $O(\log n)$. Dòng 3 dùng thuật toán của Pan từ @sec:fing-isolation, với các phần tử có $\ell = 2m + 1$ bit: thời gian $O(\log^2 n)$ trên $O(n^{3.5} m)$ bộ xử lý. Vậy ta tìm được một cặp ghép hoàn hảo trong RNC. Đây là **thuật toán RNC tìm cặp ghép**. Câu trả lời của nó, khi có, luôn đúng, và $j$ lần chạy độc lập đều thất bại với xác suất nhiều nhất $2^{-j}$.

Với các đồ thị tổng quát, Mulmuley, Vazirani và Vazirani dùng ma trận Tutte với các phần tử $\pm 2^{w(ij)}$ theo cùng cách đó. Khi đó $2^{2W}$ là lũy thừa lớn nhất của $2$ là ước của định thức [@mulmuley1987]. Ở đây ta chỉ chứng minh trường hợp hai phía. Chúng tôi đã kiểm tra khẳng định tổng quát trên $2000$ đồ thị ngẫu nhiên có $4$ hoặc $6$ đỉnh, mỗi cặp đỉnh được nối với xác suất $0.6$ và các trọng số lấy từ $\{1, \dots, 2m\}$, hạt giống PCG $(2026, 6)$. Trong cả $1577$ đồ thị có một cặp ghép hoàn hảo duy nhất có trọng số nhỏ nhất, $2^{2W}$ là lũy thừa lớn nhất của $2$ là ước của định thức.

Chúng tôi cũng chạy các bước của @alg:fing-mvv trên $1000$ đồ thị hai phía ngẫu nhiên. Mỗi đồ thị có $n$ đỉnh ở mỗi phía, với $n$ phân phối đều trên $\{3, 4, 5, 6\}$, và có mỗi cạnh trong $n^2$ cạnh với xác suất $0.6$. Các trọng số lấy từ $\{1, \dots, 2m\}$, và hạt giống là PCG $(2026, 1000)$. Trong $1000$ đồ thị, $830$ đồ thị có một cặp ghép hoàn hảo. Trong $798$ đồ thị của số đó, cặp ghép có trọng số nhỏ nhất là duy nhất, và thuật toán trả về nó mọi lần. Đó là $96\%$, cao hơn nhiều so với cận $\frac{1}{2}$. Trong $32$ đồ thị còn lại, $\det B$ bằng $0$ ở $6$ trường hợp, và thuật toán không trả về một cặp ghép có trọng số nhỏ nhất ở đồ thị nào trong $32$ đồ thị này. Mã Go dưới đây chạy các dòng từ 2 đến 5.

```go file=examples/D15/fingerprint/fingerprint.go region=mvv
// MVVMatrix returns the matrix B with B_ij = 2^w(ij) on the edges and 0 elsewhere.
func MVVMatrix(adj [][]bool, w [][]int) [][]*big.Int {
    n := len(adj)
    b := make([][]*big.Int, n)
    for i := range b {
        b[i] = make([]*big.Int, n)
        for j := range b[i] {
            b[i][j] = new(big.Int)
            if adj[i][j] {
                b[i][j].Lsh(big.NewInt(1), uint(w[i][j]))
            }
        }
    }
    return b
}

// Minor returns the determinant of B without row i and column j.
func Minor(b [][]*big.Int, i, j int) *big.Int {
    var sub [][]*big.Int
    for r := range b {
        if r == i {
            continue
        }
        var row []*big.Int
        for c := range b[r] {
            if c != j {
                row = append(row, b[r][c])
            }
        }
        sub = append(sub, row)
    }
    return DetBig(sub)
}

// MVV runs the steps of the algorithm of Mulmuley, Vazirani and Vazirani on a bipartite graph with weights. It
// returns W, the exponent of the largest power of 2 that divides det B, and sigma. For each row i, sigma[i] is the
// last j for which |minor_ij| 2^w(ij) / 2^W is an odd integer, or -1 if there is no such j. If the matching of
// minimum weight is unique, the edges i sigma[i] form it. If det B = 0 it returns ok = false. Each edge is tested
// on its own, so on a parallel machine all the tests run at once.
func MVV(adj [][]bool, w [][]int) (W int, sigma []int, ok bool) {
    b := MVVMatrix(adj, w)
    d := DetBig(b)
    if d.Sign() == 0 {
        return 0, nil, false
    }
    W = int(new(big.Int).Abs(d).TrailingZeroBits())
    n := len(adj)
    sigma = make([]int, n)
    for i := range sigma {
        sigma[i] = -1
    }
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            if !adj[i][j] {
                continue
            }
            t := new(big.Int).Abs(Minor(b, i, j))
            t.Lsh(t, uint(w[i][j]))
            if t.Sign() != 0 && t.TrailingZeroBits() == uint(W) {
                sigma[i] = j // the edge ij passes the test
            }
        }
    }
    return W, sigma, true
}
```

::: example ex:fing-mvv-k33 (Các định thức con của đồ thị ba nhân ba)
Lấy $K_{3,3}$ với các trọng số của @ex:fing-isolation-k33. Cặp ghép $123$ có trọng số $W = 10$ là cặp ghép duy nhất có trọng số nhỏ nhất. Các cặp ghép khác có các trọng số $16, 18, 27, 21, 24$. Vậy
$$ \det B = 2^{10} - 2^{16} - 2^{18} + 2^{27} + 2^{21} - 2^{24}
    = 119211008 = 2^{10} \cdot 116417 , $$
với dấu $+1$ cho $123$, $231$, $312$ và $-1$ cho $132$, $213$, $321$. Số $116417$ lẻ, đúng như phần 1 của @thm:fing-mvv-matching nói. Chín định thức con $\det B^{(ij)}$, theo từng hàng, là
$$ \begin{matrix} -8064 & -1046528 & -3584 \\
    -57344 & -8388096 & -262016 \\
    57344 & -126976 & -4080 \end{matrix} $$
Chẳng hạn $\det B^{(11)} = 2^1 \cdot 2^6 - 2^9 \cdot 2^4 = -8064 = -2^7 \cdot 63$. Vậy $\bigl|\det B^{(11)}\bigr| \, 2^3 = 2^{10} \cdot 63$, và thương khi chia cho $2^{10}$ là số lẻ $63$: cạnh $u_1 v_1$ qua được phép kiểm tra. Các số mũ của $2$ trong $\bigl|\det B^{(ij)}\bigr| \, 2^{w(ij)}$ là
$$ \begin{matrix} 10 & 18 & 21 \\ 18 & 10 & 16 \\
    24 & 16 & 10 \end{matrix} $$
Đúng ba ô trên đường chéo có số mũ $W = 10$. Vậy thuật toán trả về $M' = \{u_1 v_1, u_2 v_2, u_3 v_3\}$. @fig:fing-mvv cho thấy các trọng số và các số mũ.
:::

::: figure fig:fing-mvv {fig=d15-fing-mvv width=0.85}
Bên trái: $K_{3,3}$ với các trọng số của @ex:fing-mvv-k33 trên các cạnh; ba cạnh của cặp ghép có trọng số nhỏ nhất $10$ được vẽ đậm. Bên phải: với mỗi ô $(i, j)$, số mũ của $2$ trong $\left|\det B^{(ij)}\right| 2^{w(ij)}$. Ba ô có số mũ $W = 10$ được tô màu, và chúng là ba cạnh đậm.
:::

::: pitfall pit:fing-equal-weights (Các trọng số bằng nhau)
Không có các trọng số ngẫu nhiên thì kế hoạch hỏng. Với $K_{2,2}$ và mọi trọng số là $1$, cả hai cặp ghép hoàn hảo có trọng số $2$, và $B = \begin{pmatrix} 2 & 2 \\ 2 & 2 \end{pmatrix}$ có $\det B = 0$. Hai số hạng triệt tiêu nhau, và dòng 4 cho đầu ra “thất bại”. Các trường hợp hòa không phải lúc nào cũng cho $\det B = 0$. Khi đó tập của dòng 5 không nhất thiết là một cặp ghép hoàn hảo, nên dòng 6 kiểm tra nó.
:::

::: check chk:fing-mvv

1. Với $K_{2,2}$ có $w(11) = 1$, $w(12) = 2$, $w(21) = 2$ và $w(22) = 1$, tính $\det B$, $W$ và bốn số $\bigl|\det B^{(ij)}\bigr| 2^{w(ij)}/2^W$.
2. $\det B$ có thể có bao nhiêu bit với $n = 100$ và $m = 5000$?
3. Vì sao phần 2 của @thm:fing-mvv-matching đòi hỏi một số nguyên lẻ, chứ không chỉ một số nguyên?
:::
