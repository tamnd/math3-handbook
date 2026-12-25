---
title: Định thức như các tổng có dấu
source: content/D2-combinatorics/01-involutions/04-invol-determinants.md
source_hash: "0b2aedaa"
translator: agent
reviewed_by: ""
---

Công thức của A1 cho một định thức là một tổng có dấu trên các hoán vị, nên phương pháp của chương này áp dụng được cho nó. Mục này trình bày hai trường hợp. Trong trường hợp thứ nhất, A1 đã dùng một phép đối hợp mà không gọi tên. Trong trường hợp thứ hai, chứng minh của Gessel cho định thức Vandermonde, một tập có dấu gồm các giải đấu triệt tiêu cho tới khi chỉ còn các hoán vị.

## Công thức như một tập có dấu

Theo @thm:det-formula, định thức của một ma trận $n \times n$ $A = (a_{ij})$ là
$$ \det A = \sum_{\sigma} \operatorname{sgn} \sigma \; a_{1\sigma(1)} a_{2\sigma(2)} \cdots a_{n\sigma(n)} , $$
trong đó $\operatorname{sgn} \sigma = (-1)^{N(\sigma)}$ và $N(\sigma)$ là số nghịch thế (@def:permutation-sign). Vậy $\det A$ là tổng có dấu của các hoán vị của $[n]$, mỗi hoán vị có trọng số $a_{1\sigma(1)} \cdots a_{n\sigma(n)}$, một tích các phần tử của ma trận. Chứng minh của @thm:det-formula đã chỉ ra rằng một ma trận có hai hàng $i$ và $k$ bằng nhau có định thức 0. Nó ghép $\sigma$ với $\sigma'$, hoán vị có $\sigma(i)$ và $\sigma(k)$ đổi chỗ cho nhau. Ánh xạ này là một phép đối hợp không có điểm bất động. Nó đổi dấu theo @lem:sign-exchange, và nó giữ nguyên trọng số vì các hàng bằng nhau. Vậy chứng minh đó là một áp dụng của @thm:invol-signed-sum.

## Giải đấu

[Ma trận Vandermonde]{.idx} của $x_1, \dots, x_n$ có các hàng $(1, x_i, x_i^2, \dots, x_i^{n-1})$. A1 đã yêu cầu bạn chứng minh, bằng các phép biến đổi hàng và quy nạp, rằng
$$ \det \bigl( x_i^{\,j-1} \bigr)_{i,j=1}^{n} = \prod_{1 \le i < j \le n} (x_j - x_i) $$ {#eq:invol-vandermonde}
(@exr:vandermonde). Gessel đã tìm ra một chứng minh bằng một phép đối hợp [@gessel1979]. Cả hai vế của @eq:invol-vandermonde đều là các tổng có dấu, và trước hết ta mô tả vế phải như một tổng như vậy.

Một [giải đấu]{.idx} trên $[n]$ là một kết quả cho mỗi trận trong $\binom{n}{2}$ trận đấu giữa hai người chơi: với mỗi cặp $i < j$, hoặc $i$ thắng $j$ hoặc $j$ thắng $i$. Ta vẽ nó bằng một mũi tên từ người thắng đến người thua. [Điểm số]{.idx} $s_k$ của người chơi $k$ là số trận mà $k$ thắng. Có $2^{\binom{n}{2}}$ giải đấu trên $[n]$. Gán cho một giải đấu $T$ dấu $(-1)^{e(T)}$, trong đó $e(T)$ là số trận mà người chơi nhỏ hơn thắng, và trọng số $x^{s(T)} = x_1^{s_1} x_2^{s_2} \cdots x_n^{s_n}$.

Khai triển tích $\prod_{i < j} (x_j - x_i)$. Mỗi số hạng chọn $x_j$ hay $-x_i$ từ mỗi thừa số. Đọc việc chọn $x_j$ là "$j$ thắng $i$" và việc chọn $-x_i$ là "$i$ thắng $j$". Khi đó mỗi số hạng là một giải đấu. Biến $x_k$ đi vào số hạng một lần cho mỗi trận mà người chơi $k$ thắng, và mỗi trận thắng của người chơi nhỏ hơn mang theo một thừa số $-1$. Vậy
$$ \prod_{1 \le i < j \le n} (x_j - x_i) = \sum_{T} (-1)^{e(T)}\, x^{s(T)} , $$ {#eq:invol-tournament-sum}
tổng lấy trên mọi giải đấu trên $[n]$. Với $n = 3$ tích có $2^3 = 8$ số hạng. Hai trong số đó là $x_1x_2x_3$ và $-x_1x_2x_3$: chúng đến từ hai chu trình độ dài 3, $1 \to 2 \to 3 \to 1$ và $1 \to 3 \to 2 \to 1$, cả hai đều cho mỗi người chơi một trận thắng. Những cặp như vậy chính là thứ mà phép đối hợp triệt tiêu.

Một giải đấu là [bắc cầu]{.idx} nếu các người chơi của nó có thể được xếp hạng sao cho mỗi người chơi thắng mọi người chơi đứng dưới mình trong bảng xếp hạng. Khi đó các điểm số là $0, 1, \dots, n - 1$ theo một thứ tự nào đó. Điều ngược lại cũng đúng.

::: lemma lem:invol-distinct-scores (Các điểm số phân biệt) {lean="none: tournaments are not defined in D2 or Mathlib; the transitivity proof is long"}
Một giải đấu trên $[n]$ có các điểm số đôi một khác nhau là bắc cầu.
:::

::: proof
Các điểm số nằm trong $\{0, 1, \dots, n - 1\}$ và chúng là $n$ số khác nhau, nên chúng đúng là $0, 1, \dots, n - 1$. Người chơi có điểm số $n - 1$ thắng mọi người chơi khác. Bỏ người chơi này đi. Mỗi người chơi khác đã thua trận gặp người chơi này, nên điểm số của những người khác không đổi, và chúng vẫn đôi một khác nhau. Theo quy nạp trên $n$, phần còn lại là bắc cầu, và người chơi bị bỏ đi đứng đầu bảng xếp hạng.
:::

## Phép đối hợp của Gessel

::: theorem thm:invol-vandermonde-tournaments (Định thức Vandermonde bằng các giải đấu) {lean="none: thư viện này chỉ có định thức Vandermonde, chưa có phép đối hợp trên các giải đấu"}
Trên các giải đấu trên $[n]$, định nghĩa $\iota(T)$ như sau. Nếu các điểm số của $T$ đôi một khác nhau, $\iota(T) = T$. Ngược lại, gọi $u < v$ là cặp đầu tiên, theo thứ tự $(1, 2), (1, 3), \dots, (n-1, n)$, có $s_u = s_v$. Khi đó $\iota(T)$ là $T$ với hai tên $u$ và $v$ đổi chỗ cho nhau. Ánh xạ $\iota$ này là một phép đối hợp đổi dấu giữ nguyên trọng số $x^{s(T)}$, và nó chứng minh @eq:invol-vandermonde.
:::

::: proof
Cho $\tau$ đổi chỗ $u$ và $v$. Trong $T' = \iota(T)$, người chơi $\tau(i)$ thắng $\tau(j)$ đúng khi $i$ thắng $j$ trong $T$. Vậy điểm số của $u$ trong $T'$ là điểm số của $v$ trong $T$, và ngược lại, còn mọi điểm số khác giữ nguyên. Vì $s_u = s_v$, các điểm số của $T'$ chính là các điểm số của $T$. Vậy trọng số được giữ nguyên, $u < v$ lại là cặp đầu tiên có điểm số bằng nhau, và $\iota(T') = T$.

Giờ hãy đếm các trận mà người chơi nhỏ hơn thắng. Các trận không có $u$ và $v$ không đổi. Trận giữa $u$ và $v$ đổi người thắng, nên nó thay đổi $e(T)$ đi một. Lấy một người chơi thứ ba $w$. Nếu $w < u$ hoặc $w > v$, hai trận của $w$ gặp $u$ và $v$ đổi kết quả cho nhau, và trong cả hai trận $w$ đứng ở cùng một phía, nên số đếm của chúng không đổi. Nếu $u < w < v$, đặt $p = 1$ nếu $u$ thắng $w$ trong $T$ và $q = 1$ nếu $w$ thắng $v$, và bằng 0 trong các trường hợp còn lại. Các trận này góp $p + q$ vào $e(T)$. Trong $T'$ chúng góp $(1 - q) + (1 - p)$, có cùng tính chẵn lẻ. Vậy $e(T') - e(T)$ lẻ, và $\iota$ đổi dấu.

Theo @thm:invol-signed-sum và @eq:invol-tournament-sum, tích là tổng có dấu trên các điểm bất động, tức là các giải đấu có các điểm số phân biệt. Theo @lem:invol-distinct-scores, đó là các giải đấu bắc cầu. Một giải đấu bắc cầu có các điểm số $s_k = \sigma(k) - 1$ với một hoán vị $\sigma$ của $[n]$, và mỗi $\sigma$ cho một giải đấu như vậy. Người chơi $i$ thắng $j$ đúng khi $\sigma(i) > \sigma(j)$. Vậy với $i < j$, người chơi nhỏ hơn thắng đúng khi $(i, j)$ là một nghịch thế của $\sigma$, và $(-1)^{e(T)} = \operatorname{sgn} \sigma$. Tổng trên các điểm bất động là
$$ \sum_{\sigma} \operatorname{sgn} \sigma \; x_1^{\sigma(1) - 1} \cdots x_n^{\sigma(n) - 1} = \det \bigl( x_i^{\,j-1} \bigr) $$
theo @thm:det-formula.
:::

@fig:invol-tournament cho thấy một cặp của phép đối hợp với $n = 4$. Trong $2^6 = 64$ giải đấu trên $[4]$, $4! = 24$ giải đấu bắc cầu còn lại, và 40 giải đấu kia triệt tiêu thành 20 cặp.

::: figure fig:invol-tournament {fig=d2-invol-tournament width=0.8}
Một giải đấu bốn người chơi với các điểm số $1, 2, 1, 2$ (bên trái), và đối tác của nó (bên phải). Cặp đầu tiên có điểm số bằng nhau là $u = 1$, $v = 3$, và đối tác đổi chỗ hai tên này. Ba trận tô màu giữa 1, 2 và 3 đổi chiều. Các trọng số bằng nhau và các dấu ngược nhau.
:::

Cách chọn cặp $u < v$ không phải là cách duy nhất dùng được. Mọi quy tắc chọn một cặp có điểm số bằng nhau chỉ dựa vào các điểm số đều cho một phép đối hợp, vì các điểm số không đổi. Điều quan trọng là khuôn mẫu: vị trí mà ta thay đổi $T$ chỉ phụ thuộc vào dữ liệu mà sự thay đổi giữ nguyên.

Hàm `Swap` trong `examples/D2/involution` cài đặt phép đối hợp này. Phép thử chạy nó trên mọi giải đấu với $n \le 6$ và kiểm tra bằng `Check` rằng nó là một phép đối hợp đổi dấu giữ nguyên các điểm số. Phép thử cũng so sánh tổng có dấu trên các giải đấu bắc cầu với tích đã khai triển $\prod_{i<j}(x_j - x_i)$.

```go file=examples/D2/involution/tournament.go region=swap
for u := 0; u < t.N; u++ {
    for v := u + 1; v < t.N; v++ {
        if s[u] != s[v] {
            continue
        }
        name := func(i int) int { // the transposition (u v)
            switch i {
            case u:
                return v
            case v:
                return u
            }
            return i
        }
        w := Tournament{N: t.N, Beats: make([][]bool, t.N)}
        for i := range w.Beats {
            w.Beats[i] = make([]bool, t.N)
        }
        for i := 0; i < t.N; i++ {
            for j := 0; j < t.N; j++ {
                w.Beats[name(i)][name(j)] = t.Beats[i][j]
            }
        }
        return w
    }
}
```

::: check chk:invol-determinants
1. Liệt kê 8 giải đấu trên $[3]$ cùng với dấu và trọng số của chúng, rồi cộng lại. $\iota$ ghép hai cặp nào?
2. Một giải đấu trên $[4]$ có các điểm số $(2, 1, 2, 1)$. $\iota$ đổi chỗ những tên nào?
:::
