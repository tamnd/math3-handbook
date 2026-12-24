---
title: "Tính toán"
source: content/G17-geometric-group-theory/06-bass-serre-theory/09-bsth-computing.md
source_hash: "e293c412"
translator: agent
reviewed_by: ""
---

Bổ đề Britton và dạng chuẩn tắc của một tích hỗn hợp trở thành các chương trình dùng một ngăn xếp.

::: algorithm alg:bsth-reduce (Phép rút gọn Britton trong BS(m, n))
Đầu vào: một từ $a^{k_0}t^{\varepsilon_1}a^{k_1} \cdots t^{\varepsilon_r}a^{k_r}$. Đầu ra: một từ rút gọn cho cùng phần tử của $BS(m, n)$.

1. Bắt đầu với $a^{k_0}$, và thêm lần lượt các cặp $t^{\varepsilon_i}a^{k_i}$.
2. Trước mỗi bước, xét phần cuối $t^{\delta}a^k$ của từ đã có. Nếu $\delta = 1$, $\varepsilon_i = -1$ và $m$ là ước của $k$, thì thay $t^{\delta}a^kt^{\varepsilon_i}$ bằng $a^{kn/m}$. Nếu $\delta = -1$, $\varepsilon_i = 1$ và $n$ là ước của $k$, thì thay nó bằng $a^{km/n}$. Sau đó nhập các lũy thừa của $a$ ở cuối từ lại với nhau.
:::

Sau mỗi bước, từ này là từ rút gọn, vì chỉ phần cuối của nó có thể chứa một chỗ kẹp. Theo @thm:bsth-britton, phần tử là $1$ khi và chỉ khi đầu ra là $a^0$. Từ của @ex:bsth-not-one không thay đổi, và chương trình rút gọn ảnh của nó qua $a \mapsto a^2$ thành $a^0$. Các số mũ có thể tăng theo hàm mũ, vì $t^rat^{-r} = a^{2^r}$ trong $BS(1, 2)$.

```go file=examples/G17/trees/trees.go region=reduce
// Reduce removes all pinches from w.
func (g BS) Reduce(w Word) Word {
    r := Word{A: []int{w.A[0]}}
    for i, e := range w.T {
        k := len(r.T)
        from, to := g.N, g.M // for t^-1 a^from t = a^to
        if e == -1 {
            from, to = g.M, g.N
        }
        if k > 0 && r.T[k-1] == -e && r.A[k]%from == 0 {
            c := r.A[k] / from * to
            r = Word{r.A[:k], r.T[:k-1]}
            r.A[k-1] += c + w.A[i+1]
            continue
        }
        r = Word{append(r.A, w.A[i+1]), append(r.T, e)}
    }
    return r
}
```

::: algorithm alg:bsth-sl2 (Viết một ma trận thành một từ)
Đầu vào: $M \in SL(2, \mathbb{Z})$. Đầu ra: dạng chuẩn tắc của $M$ theo $S$ và $U$.

1. Gọi $c$ là phần tử nằm dưới phần tử $a$ trong cột thứ nhất của $M$. Chừng nào $c \neq 0$, chia $a = qc + r$ với $0 \leq |r| < |c|$, ghi ra $R^qS$, và thay $M$ bằng $S^{-1}R^{-q}M$.
2. Cuối cùng $M = \pm R^q$. Ghi ra nhân tử này.
3. Thay $R$ bằng $-SU$ và $R^{-1}$ bằng $-U^2S$. Nhập các chữ cái kề nhau bằng $S^2 = U^3 = -I$, và gom các dấu lại.
:::

Trong bước 1, cột thứ nhất trở thành $(c, -r)$, nên $|c|$ giảm, và thuật toán dừng. Với ma trận của @ex:bsth-matrix, nó cho từ mà ta đã tìm thấy ở đó.

::: check chk:bsth-computing
1. Thực hiện @alg:bsth-reduce bằng tay cho $t^{-1}a^3ta^2t^{-1}$ trong $BS(2, 3)$.
2. Hai người viết cùng một ma trận thành một từ theo hai cách khác nhau, rồi đưa các từ của họ về dạng chuẩn tắc. Họ được gì?
:::
