---
title: "Tính hạng và các trường hợp nhỏ"
source: content/D7-extremal-combinatorics/08-linear-algebra-method/09-ldim-computing.md
source_hash: "f78702d2"
translator: agent
reviewed_by: ""
---

## Hạng trên một trường nguyên tố

Phương pháp này biến một câu hỏi về các tập thành một hạng, và một hạng thì dễ tính. Trên $\mathbb{F}_p$ không có sai số làm tròn, và mọi số đều nhỏ hơn $p$. Mã của mục này nằm trong gói `linalg`.

::: algorithm alg:ldim-rank (Hạng modulo một số nguyên tố)
*Đầu vào:* một số nguyên tố $p$ và một ma trận $A$ cỡ $m \times n$ có các phần tử trong $\mathbb{F}_p$.

1. Đặt $r = 0$. Ta đã làm xong $r$ hàng đầu.
2. Với mỗi cột $c = 1, \dots, n$: tìm một hàng $i > r$ có $A_{ic} \ne 0$. Nếu không có hàng nào như vậy, chuyển sang cột tiếp theo.
3. Nếu có, đổi chỗ các hàng $i$ và $r + 1$, rồi tăng $r$ thêm 1. Với mỗi hàng $i > r$, trừ khỏi nó bội $A_{ic} A_{rc}^{-1}$ của hàng $r$.

*Kết quả:* số $r$, tức là hạng của $A$ trên $\mathbb{F}_p$.
:::

*Tại sao điều này đúng.* Các bước không làm thay đổi không gian sinh bởi các hàng. Sau cột $c$, mọi hàng ở dưới hàng $r$ có số 0 ở các cột $1, \dots, c$. Cuối cùng, các hàng này bằng 0. Phần tử khác 0 đầu tiên của $r$ hàng đầu nằm ở các cột khác nhau, nên các hàng này độc lập. Số phép toán trong $\mathbb{F}_p$ không quá một hằng số nhân với $m n \min(m, n)$, và mỗi hàng được làm xong cần một phép nghịch đảo. Theo định lý nhỏ Fermat, nghịch đảo của $x$ là $x^{p-2}$.

```go file=examples/D7/linalg/linalg.go region=rank
r := 0 // the rows a[0], ..., a[r-1] are finished
for c := 0; c < len(a[0]) && r < len(a); c++ {
    i := r
    for i < len(a) && a[i][c] == 0 {
        i++
    }
    if i == len(a) {
        continue // no pivot in column c
    }
    a[r], a[i] = a[i], a[r]
    inv := power(a[r][c], p-2, p)
    for i := r + 1; i < len(a); i++ {
        f := a[i][c] * inv % p
        for j := c; j < len(a[i]); j++ {
            a[i][j] = (a[i][j] + (p-f)*a[r][j]) % p
        }
    }
    r++
}
```

Với $p = 2$, một hàng có không quá 64 phần tử là một từ máy, và trừ đi một hàng là một phép toán `^`. Chương trình giữ một từ cho mỗi giá trị có thể có của bit cao nhất. Một từ mới được rút gọn cho đến khi nó bằng 0 hoặc có bit cao nhất chưa được dùng.

```go file=examples/D7/linalg/linalg.go region=ranktwo
var pivot [64]uint64 // pivot[b] is 0 or a word with highest bit b
r := 0
for _, w := range words {
    for w != 0 {
        b := bits.Len64(w) - 1
        if pivot[b] == 0 {
            pivot[b] = w
            r++
            break
        }
        w ^= pivot[b]
    }
}
```

::: example ex:ldim-rank-j (Một ma trận, nhiều hạng)
Cho $A = J - I$ là ma trận cỡ $n \times n$ có 0 trên đường chéo và 1 ở mọi vị trí khác. Trên $\mathbb{Q}$, định thức của nó là $(-1)^{n-1} (n - 1)$, nên với $n \ge 2$ hạng là $n$. Modulo một số nguyên tố $p$ là ước của $n - 1$, tổng của mọi hàng bằng 0, và hạng là $n - 1$. Vậy trên $\mathbb{F}_2$, hạng là $n$ với $n$ chẵn và là $n - 1$ với $n$ lẻ. Hạng trên $\mathbb{F}_p$ không bao giờ lớn hơn hạng trên $\mathbb{Q}$, vì một định thức nguyên khác 0 modulo $p$ thì khác 0. Vậy một phép tính modulo $p$ cho một cận dưới chắc chắn đúng của hạng trên $\mathbb{Q}$. Chứng minh của @thm:ldim-frankl-wilson cũng làm như thế.
:::

## Các họ lớn nhất với $n$ nhỏ

Để kiểm tra một cận, ta cần chính họ lớn nhất. Hãy lập một đồ thị có các đỉnh là các tập được phép, và nối hai tập nếu luật cho phép chúng xuất hiện cùng nhau. Khi đó một họ là một clique, và ta tìm một clique lớn nhất. Hàm `MaxClique` thử lần lượt từng đỉnh. Hàm dừng sớm nếu số ứng viên còn lại quá ít để vượt clique tốt nhất đã tìm được.

```go file=examples/D7/linalg/linalg.go region=clique
var grow func(clique, cand uint64)
grow = func(clique, cand uint64) {
    if bits.OnesCount64(clique) > bits.OnesCount64(best) {
        best = clique
    }
    // each round takes one vertex v: first all cliques with v, then v leaves cand
    for cand != 0 && bits.OnesCount64(clique)+bits.OnesCount64(cand) > bits.OnesCount64(best) {
        v := bits.TrailingZeros64(cand)
        grow(clique|1<<v, cand&adj[v])
        cand &^= 1 << v
    }
}
```

Các luật về tính chẵn lẻ có bốn dạng. Bảng sau cho số lớn nhất các câu lạc bộ khác nhau với $n \le 6$, do chương trình tìm ra.

| kích thước | giao | $n = 1$ | 2 | 3 | 4 | 5 | 6 | giá trị |
|---|---|---|---|---|---|---|---|---|
| lẻ | chẵn | 1 | 2 | 3 | 4 | 5 | 6 | $n$ |
| chẵn | chẵn | 1 | 2 | 2 | 4 | 4 | 8 | $2^{\lfloor n/2 \rfloor}$ |
| lẻ | lẻ | 1 | 1 | 2 | 2 | 4 | 4 | $2^{\lfloor (n-1)/2 \rfloor}$ |
| chẵn | lẻ | 1 | 1 | 3 | 3 | 5 | 5 | $2 \lceil n/2 \rceil - 1$ |

Hai hàng đầu là @thm:ldim-oddtown và @thm:ldim-eventown. Hàng thứ ba là @exr:ldim-odd-odd. Với hàng cuối, hãy thêm một người mới vào mỗi câu lạc bộ có kích thước chẵn. Ta được các câu lạc bộ theo luật lẻ với $n + 1$ người, nên có không quá $n + 1$ câu lạc bộ. Bảng cho thấy cận đơn giản này không phải là giá trị chính xác. Giá trị ở hàng cuối được phát biểu ở đây mà không chứng minh.

## Các con số của chương

Đồ thị $G_2$ của @thm:ldim-ramsey có 56 đỉnh, nên mỗi tập đỉnh kề là một từ máy. Trong chưa đầy một giây, chương trình tìm được một clique lớn nhất có 7 đỉnh và một tập độc lập lớn nhất có 8 đỉnh. Với $p = 3$, có $2\,220\,075$ đỉnh, và không thể hy vọng tìm một clique lớn nhất bằng phương pháp này. Định lý cho cận 351 mà không cần tìm kiếm gì.

Từ $p = 19$ trở đi, số $\binom{4p-1}{2p-1}$ trong @eq:ldim-parts có hơn 64 bit. Gói `math/big` của Go tính các số này một cách chính xác, nên không có phép làm tròn nào làm thay đổi được phép so sánh 1562 với 1326.

```go file=examples/D7/linalg/linalg.go region=parts
all := new(big.Int).Binomial(4*p-1, 2*p-1)
part := new(big.Int).Binomial(4*p-1, p-1)
m, rest := new(big.Int).DivMod(all, part, new(big.Int))
if rest.Sign() > 0 {
    m.Add(m, big.NewInt(1))
}
```

Hàm cuối cùng kiểm tra tính bão hòa yếu. Hàm này thêm mỗi cạnh hoàn thành một $K_r$, cho đến khi không còn gì thay đổi. Thứ tự của các bước không quan trọng: một cạnh được phép bây giờ thì về sau cũng được phép, vì đồ thị chỉ lớn lên. Vậy đồ thị cuối cùng là như nhau với mọi thứ tự.

```go file=examples/D7/linalg/linalg.go region=close
for again := true; again; {
    again = false
    for u := range g {
        for v := range u {
            if g[u]>>v&1 == 0 && hasClique(g, g[u]&g[v], r-2) {
                g[u] |= 1 << v
                g[v] |= 1 << u
                again = true
            }
        }
    }
}
```

Sau đó, một vòng lặp qua mọi đồ thị có số cạnh cho trước xác nhận @cor:ldim-weak-saturation với $r = 3, 4, 5$ và $n \le 6$. Với $r = 4$ và $n = 7$, chương trình cũng tìm được 11 cạnh, sau khi đã thử cả $2^{20}$ đồ thị có không quá 10 cạnh.

::: check chk:ldim-computing
1. Hạng của $J - I$ với $n = 7$ là bao nhiêu trên $\mathbb{F}_2$, trên $\mathbb{F}_3$ và trên $\mathbb{F}_5$?
2. Tại sao một hạng modulo $p$ có thể chứng minh rằng các vectơ nguyên là độc lập, nhưng không thể chứng minh rằng chúng phụ thuộc?
3. Trong hàm mở rộng đồ thị đến khi không thêm được cạnh nào nữa, tại sao một tập gồm $r - 2$ đỉnh kề chung, đôi một kề nhau, đúng là thứ ta cần?
:::
