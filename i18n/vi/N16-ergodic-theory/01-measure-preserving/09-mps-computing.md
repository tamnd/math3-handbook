---
title: "Tính toán với các hệ"
source: content/N16-ergodic-theory/01-measure-preserving/09-mps-computing.md
source_hash: "0322cd18"
translator: agent
reviewed_by: ""
---

Chương trình của @ex:mps-tenth cần các phân số chính xác. Ta lấy một mẫu số lẻ cố định $q$. Vì $2 \cdot \frac aq \bmod 1 = \frac{2a \bmod q}{q}$, quỹ đạo ở lại trong các phân số có mẫu số này, và mỗi bước là chính xác.

::: algorithm alg:mps-exact-orbit (Quỹ đạo chính xác của ánh xạ nhân đôi)
Đầu vào: một điểm $x \in [0, 1)$, một độ dài $N$ và một số lẻ lớn $q < 2^{63}$.

1. Gọi $a$ là số nguyên gần $qx$ nhất, rút gọn modulo $q$.
2. Xuất ra $\frac aq$. Thay $a$ bởi $2a$, và trừ đi $q$ nếu kết quả không nhỏ hơn $q$.
3. Lặp lại bước 2 cho tới khi có $N$ điểm.
:::

```go file=examples/N16/systems/systems.go region=exact-orbit
// ExactOrbit returns n points of the orbit of a/q under x -> 2x mod 1.
// It returns the numerators. It needs a < q < 1<<63.
func ExactOrbit(a, q uint64, n int) []uint64 {
    orbit := make([]uint64, n)
    for i := range orbit {
        orbit[i] = a
        a *= 2
        if a >= q {
            a -= q
        }
    }
    return orbit
}
```

Đầu ra là quỹ đạo chính xác của một điểm cách $x$ nhiều nhất $\frac{1}{2q}$. Sau $n$ bước, khoảng cách tới quỹ đạo của $x$ có thể là $\frac{2^n}{2q}$, nên với $q \approx 2^{62}$ hai quỹ đạo tách ra sau khoảng $60$ bước. Nhưng với $a \ne 0$ quỹ đạo không kết thúc tại $0$. Nó tuần hoàn, và chu kỳ của nó là cấp của $2$ modulo $q$ nếu $a$ và $q$ không có ước chung nào lớn hơn một.

Hãy lấy một số nguyên tố $q = 2p + 1$ với $p$ nguyên tố. Theo @thm:fermat-little cấp này là ước của $2p$, và nó không phải là $1$ hay $2$ nếu $q > 3$. Vậy nó ít nhất là $p$. Số $q = 2^{62} - 10565 = 4611686018427377339$ là một số nguyên tố như vậy, và chu kỳ lớn hơn $2 \cdot 10^{18}$. Với $x = 0.1$, tỉ lệ của $10^6$ điểm đầu tiên trong bốn phần tư của $[0, 1)$ là $0.2504$, $0.2500$, $0.2500$ và $0.2496$.

::: pitfall pit:mps-modulus (Một số nguyên tố lớn có chu kỳ ngắn)
Số $q = 2^{61} - 1$ cũng là một số nguyên tố lớn. Nhưng $2^{61} \equiv 1 \pmod q$, nên mỗi quỹ đạo có một chu kỳ là ước của $61$.
:::

## Phương pháp Ulam

Ta muốn tìm mật độ bất biến của một ánh xạ $T$ của $[0, 1)$ và không giải được $\mathcal{L}\rho = \rho$. Hãy thay $T$ bởi một xích Markov trên các khoảng nhỏ. **Phương pháp Ulam** chia $[0, 1)$ thành $n$ ô $I_1, \dots, I_n$ có độ dài bằng nhau và chuyển khối lượng từ ô này sang ô khác theo các tỉ lệ
$$ P_{ij} = \frac{m(I_i \cap T^{-1}I_j)}{m(I_i)} . $$ {#eq:mps-ulam}

::: algorithm alg:mps-ulam (Phương pháp Ulam)
Đầu vào: ánh xạ $T$, số ô $n$ và số bước.

1. Tính ma trận ngẫu nhiên $P$ của @eq:mps-ulam.
2. Bắt đầu với các khối lượng $p = (\frac1n, \dots, \frac1n)$ và thay $p$ bởi $pP$ trong mỗi bước.
3. Xuất ra mật độ có giá trị $n p_j$ trên $I_j$.
:::

Nếu $g$ là hằng trên mỗi ô với các khối lượng $p_i$, thì $pP$ cho các khối lượng của $\mathcal{L}g$ trong các ô. Vậy một bước áp dụng $\mathcal{L}$ rồi lấy trung bình trên mỗi ô. Với $x \mapsto \beta x \bmod 1$ ô $I_i$ đi tới một khoảng dài $\beta$ ô, và không cần lưu ma trận.

```go file=examples/N16/systems/systems.go region=ulam
// Ulam returns the density of Ulam's method for x -> beta*x mod 1 on n cells.
func Ulam(beta float64, n, steps int) []float64 {
    p := make([]float64, n)
    for i := range p {
        p[i] = 1 / float64(n)
    }
    for ; steps > 0; steps-- {
        next := make([]float64, n)
        for i, mass := range p {
            u, v := beta*float64(i), beta*float64(i+1)
            for j := math.Floor(u); j < v; j++ {
                part := math.Min(v, j+1) - math.Max(u, j)
                next[int(j)%n] += mass * part / beta
            }
        }
        p = next
    }
    for i := range p {
        p[i] *= float64(n)
    }
    return p
}
```

Với ánh xạ vàng, mật độ chính xác là @eq:mps-golden. Sau $200$ bước, kết quả của chương trình cách mật độ này trong $L^1$ các khoảng sau (@fig:mps-ulam):

| Số ô | 16 | 64 | 256 | 1024 |
| --- | --- | --- | --- | --- |
| Sai số | 0.0297 | 0.0247 | 0.0058 | 0.0013 |

::: figure fig:mps-ulam {fig=n16-mps-ulam width=1.0}
Phương pháp Ulam cho ánh xạ vàng với $16$, $64$ và $256$ ô (nét liền) và mật độ chính xác (nét đứt). Các sai số lớn nhất nằm tại bước nhảy $\frac1\varphi$ và tại các ảnh của ô chứa điểm này.
:::

Các sai số nhỏ dần, nhưng không theo một tốc độ đều, vì bước nhảy tại $\frac1\varphi$ mỗi lần lại nằm ở một chỗ khác trong ô của nó. Li chứng minh rằng phương pháp hội tụ với các ánh xạ trơn từng mảnh có $\lvert T' \rvert > 2$ và có một mật độ bất biến duy nhất [@li1976]; @exr:mps-ulam-converges cho chứng minh. Ánh xạ vàng có hệ số góc $1.618\ldots$, nên định lý này ở dạng hiện có không áp dụng được cho nó.

::: check chk:mps-computing
1. Quỹ đạo của $\frac{1}{23}$ là gì, và chu kỳ của nó là bao nhiêu? Ở đây $23 = 2 \cdot 11 + 1$.
2. Tính ma trận $P$ của @eq:mps-ulam với ánh xạ nhân đôi và $n = 4$. Phân phối nào là dừng?
3. Vì sao chương trình tính quỹ đạo chính xác cần $q < 2^{63}$?
:::
