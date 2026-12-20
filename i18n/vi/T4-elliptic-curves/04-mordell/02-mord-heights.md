---
title: Độ cao trên $\mathbb{Q}$ và trên $E(\mathbb{Q})$
source: content/T4-elliptic-curves/04-mordell/02-mord-heights.md
source_hash: "159ebabb"
translator: agent
reviewed_by: ""
---

Một độ cao đo số chữ số cần để viết một số ra. Với các số hữu tỉ, thước đo là số lớn hơn trong tử số và mẫu số.

::: definition def:mord-height (Độ cao của một số hữu tỉ)
Viết một số hữu tỉ $x \neq 0$ dưới dạng tối giản $p/q$, với $q > 0$, và viết $0 = 0/1$. Độ cao của nó là
$$ H(x) = \max(|p|, q) , $$
và độ cao logarit của nó là $h(x) = \log H(x)$.
:::

Vậy $H(3) = 3$, $H(-\tfrac{22}{7}) = 22$ và $H(\tfrac{999}{1000}) = 1000$: độ cao bỏ qua độ lớn của $x$ như một số thực. Vì $H(x) \geq 1$ nên $h(x) \geq 0$.

::: proposition prop:mord-finite-height (Hữu hạn số hữu tỉ có độ cao bị chặn)
Với mọi số thực $M \geq 1$, có nhiều nhất $(2M + 1)M$ số hữu tỉ $x$ có $H(x) \leq M$. Nói riêng, với mọi số thực $B$, tập $\{x \in \mathbb{Q} : h(x) \leq B\}$ hữu hạn.
:::

::: proof
Nếu $x = p/q$ ở dạng tối giản có $H(x) \leq M$, thì $p$ là một trong $2\lfloor M \rfloor + 1$ số nguyên thuộc $[-M, M]$, và $q$ là một trong $\lfloor M \rfloor$ số nguyên thuộc $[1, M]$. Các $x$ khác nhau cho các cặp $(p, q)$ khác nhau. Với khẳng định thứ hai, lấy $M = e^B$.
:::

Chặn này thô, và số lượng thật nhỏ hơn. Có ba số hữu tỉ có độ cao không quá 1, đó là $-1$, $0$ và $1$. Có bảy số có độ cao không quá 2, và 127 số có độ cao không quá 10 (@fig:mord-rationals).

::: figure fig:mord-rationals {fig=t4-mord-rationals width=0.95}
127 số hữu tỉ có độ cao không quá 10 trên đoạn $[-10, 10]$, với vạch cao hơn ở các độ cao nhỏ hơn. Chúng dồn lại gần các phân số nhỏ có mẫu số nhỏ và thưa dần về phía $\pm 10$. Mỗi độ cao bị chặn cho một tập hữu hạn.
:::

## Độ cao ngây thơ của một điểm

Một điểm của $E(\mathbb{Q})$ khác $O$ có tọa độ $x$ hữu tỉ. Độ cao của tọa độ đó là độ cao đầu tiên trên $E(\mathbb{Q})$.

::: definition def:mord-naive-height (Độ cao ngây thơ)
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$ cho bởi một phương trình Weierstrass. **Độ cao ngây thơ** của một điểm $P \in E(\mathbb{Q})$ là
$$ h(P) = h(x(P)) = \log H(x(P)) \quad \text{for } P \neq O , \qquad h(O) = 0 . $$
:::

Nó phụ thuộc vào phương trình, không chỉ vào đường cong sai khác một đẳng cấu. @sec:mord-height-lemmas chứng tỏ rằng một phép đổi biến chấp nhận được làm nó thay đổi một lượng bị chặn. Mọi điểm đều có $h(P) \geq 0$.

Tính chất thứ nhất trong kế hoạch của @sec:mord-statement suy ra từ @prop:mord-finite-height. Mỗi $x$ cho nhiều nhất hai điểm $(x, y)$, vì $y$ là nghiệm của một phương trình bậc hai. Vậy với mọi $B$, tập các điểm có $h(P) \leq B$ hữu hạn, với nhiều nhất $2(2e^B + 1)e^B + 1$ phần tử.

::: example ex:mord-37a-heights (Độ cao của các bội trên đường cong có chuẩn dẫn 37)
Trên $y^2 + y = x^3 - x$, lấy $P = (0, 0)$. Các bội $nP$ với $n \leq 12$ có các tọa độ $x$ và độ cao ngây thơ sau, các logarit được làm tròn đến bốn chữ số thập phân.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $x(nP)$ | 0 | 1 | $-1$ | 2 | $\tfrac14$ | 6 | $-\tfrac59$ | $\tfrac{21}{25}$ | $-\tfrac{20}{49}$ | $\tfrac{161}{16}$ | $\tfrac{116}{529}$ | $\tfrac{1357}{841}$ |
| $H$ | 1 | 1 | 1 | 2 | 4 | 6 | 9 | 25 | 49 | 161 | 529 | 1357 |
| $h(nP)$ | 0 | 0 | 0 | 0.6931 | 1.3863 | 1.7918 | 2.1972 | 3.2189 | 3.8918 | 5.0814 | 6.2710 | 7.2130 |

Vậy $h(5P) = \log 4$, giá trị mà gói phần mềm dưới đây kiểm tra.
:::

Các độ cao tăng như một bội của $n^2$: $h(13P) = 8.2271$ và $h(20P) = 20.3433$, so với $0.0511 \cdot 20^2 = 20.44$ (@fig:mord-height-growth). Lý do là $x(2P)$ là thương của hai đa thức bậc 4 và bậc 3 theo $x(P)$. Theo tử số và mẫu số của $x(P)$, chúng trở thành hai dạng bậc bốn hai biến, nên phép nhân đôi nhân $h$ với khoảng 4.

::: figure fig:mord-height-growth {fig=t4-mord-height-growth width=0.85}
Các độ cao ngây thơ $h(nP)$ với $P = (0, 0)$ trên $y^2 + y = x^3 - x$ và $1 \le n \le 20$, so với parabol $0.0511\,n^2$ của @sec:mord-canonical. Các điểm phân tán quanh parabol một lượng bị chặn.
:::

## Tính độ cao ngây thơ

Gói `examples/T4/height` tính độ cao bằng số nguyên chính xác. Nó lấy các điểm và các tổng từ gói `ellcurve` của Chương 2 và không tự làm phép tính nào trên đường cong.

::: algorithm alg:mord-naive (Độ cao ngây thơ của một điểm)
Đầu vào: một đường cong eliptic $E$ trên $\mathbb{Q}$ và một điểm $P \in E(\mathbb{Q})$.
1. nếu $P = O$ thì trả về 0
2. viết $x(P) = p/q$ ở dạng tối giản với $q > 0$
3. trả về $\log \max(|p|, q)$
:::

Logarit của một số nguyên lớn được lấy từ 60 bit đầu và độ dài bit của nó, vì một số thực dấu phẩy động không chứa được một số nguyên dài hàng nghìn bit.

```go file=examples/T4/height/height.go region=naive
// Height is h(r) = log max(|p|, q) for r = p/q in lowest terms, q > 0.
func Height(r *big.Rat) float64 {
    p, q := new(big.Int).Abs(r.Num()), r.Denom() // big.Rat keeps p/q reduced
    if p.Cmp(q) > 0 {
        return LogAbs(p)
    }
    return LogAbs(q)
}

// Naive is the naive height h(P) = h(x(P)), with h(O) = 0.
func Naive(P ellcurve.Point[*big.Rat]) float64 {
    if P.Inf {
        return 0
    }
    return Height(P.X)
}
```

::: check chk:mord-heights
1. $H(\tfrac52)$ và $H(-\tfrac{10}{4})$ bằng bao nhiêu?
2. Những số hữu tỉ nào có độ cao 1?
3. Những bội $nP$ nào trong @ex:mord-37a-heights có độ cao ngây thơ bằng 0, và vì sao điều này không mâu thuẫn với tính chất thứ nhất của kế hoạch?
:::
