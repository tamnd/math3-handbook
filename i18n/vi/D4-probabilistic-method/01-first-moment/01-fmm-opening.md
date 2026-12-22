---
title: Giải đấu không có tập thống trị nhỏ
source: content/D4-probabilistic-method/01-first-moment/01-fmm-opening.md
source_hash: "6a6dafee"
translator: agent
reviewed_by: ""
---

Một [[tournament]] trên $n$ đấu thủ ghi lại kết quả của một cuộc thi đấu vòng tròn: với mọi hai đấu thủ $u \ne v$, đúng một trong hai người thắng người kia (@def:dig-tournament). Trong [[transitive-tournament|giải đấu bắc cầu]], các đấu thủ đứng thành một hàng và mỗi đấu thủ thắng mọi người đứng dưới mình (@def:dig-transitive-tournament). Ở đó, $k$ đấu thủ đứng đầu cùng nhau thắng mọi người còn lại. Ta hỏi điều ngược lại: một giải đấu trong đó không có $k$ đấu thủ nào có thể nhận mình là $k$ người giỏi nhất.

::: definition def:fmm-property-sk (Tính chất $S_k$)
Cho $1 \le k < n$. Một giải đấu $T$ trên $n$ đấu thủ có tính chất $S_k$ nếu với mọi tập $K$ gồm $k$ đấu thủ, có một đấu thủ ngoài $K$ thắng mọi đấu thủ của $K$. Một giải đấu có tính chất $S_k$ là một **giải đấu k-nghịch lý**.
:::

::: lean def:fmm-property-sk
:::

Giải đấu xoay vòng trên ba đấu thủ, trong đó $0$ thắng $1$, $1$ thắng $2$ và $2$ thắng $0$, có tính chất $S_1$: mọi đấu thủ đều thua một trận. Tính chất $S_k$ kéo theo $S_j$ với mỗi $j < k$, vì ta có thể thêm đấu thủ vào một tập $j$ đấu thủ cho tới khi nó có $k$ người.

Gọi một tập $D$ các đấu thủ là thống trị khi mọi đấu thủ ngoài $D$ đều bị một đấu thủ nào đó của $D$ thắng. Vậy một giải đấu có tính chất $S_k$ khi và chỉ khi nó không có tập thống trị nào gồm $k$ đấu thủ hoặc ít hơn.

## Các trường hợp nhỏ bằng máy tính

Với $k = 2$, ta có thể tìm kiếm. Một giải đấu trên $n$ đấu thủ là một cách chọn người thắng trong mỗi trận của $\binom{n}{2}$ trận, nên trên các đấu thủ cố định có $2^{\binom{n}{2}}$ giải đấu. Phép kiểm tra $S_k$ duyệt các tập $k$ phần tử theo thứ tự và giữ lại, dưới dạng một mặt nạ bit, các đấu thủ thắng mọi đấu thủ đã chọn tới lúc đó.

::: algorithm alg:fmm-property-sk (Kiểm tra tính chất $S_k$)
```go file=examples/D4/tournament/tournament.go region=propertysk
// HasSk reports whether every set of k players of t is beaten by one other
// player. If not, it also returns a set of k players with no common winner.
// The mask w holds the players that beat every player chosen so far.
func HasSk(t Tournament, k int) (bool, []int) {
    beatenBy := make([]uint64, t.N)
    for i := 0; i < t.N; i++ {
        for j := 0; j < t.N; j++ {
            if t.Wins(i, j) {
                beatenBy[j] |= 1 << uint(i)
            }
        }
    }
    set := make([]int, 0, k)
    var grow func(from int, w uint64) bool
    grow = func(from int, w uint64) bool {
        if len(set) == k {
            return w != 0
        }
        for v := from; v < t.N; v++ {
            set = append(set, v)
            if !grow(v+1, w&beatenBy[v]) {
                return false
            }
            set = set[:len(set)-1]
        }
        return true
    }
    if grow(0, ^uint64(0)>>uint(64-t.N)) {
        return true, nil
    }
    return false, set
}
```
:::

::: algorithm alg:fmm-tournament-search (Mọi giải đấu trên $n$ đấu thủ)
```go file=examples/D4/tournament/tournament.go region=search
// Search goes through all 2^(n(n-1)/2) tournaments on the players
// 0, ..., n-1, for n <= 7. Bit g of the number code decides the g-th game
// {i, j}, i < j, in the order (0,1), (0,2), ..., (n-2,n-1): i beats j when the
// bit is 1. It returns how many tournaments have S_k, and the first of them.
func Search(n, k int) (int, *Tournament) {
    games := n * (n - 1) / 2
    count := 0
    var first *Tournament
    for code := uint64(0); code < 1<<uint(games); code++ {
        t := Tournament{N: n, Beats: make([]uint64, n)}
        g := 0
        for i := 0; i < n; i++ {
            for j := i + 1; j < n; j++ {
                if code>>uint(g)&1 == 1 {
                    t.set(i, j)
                } else {
                    t.set(j, i)
                }
                g++
            }
        }
        if ok, _ := HasSk(t, k); ok {
            if first == nil {
                first = &t
            }
            count++
        }
    }
    return count, first
}
```
:::

Phép tìm kiếm qua $2^{15}$ giải đấu trên 6 đấu thủ không tìm thấy giải đấu nào có $S_2$. Trên 7 đấu thủ, nó tìm thấy 240 trong số $2^{21} = 2\,097\,152$ giải đấu. Giải đấu của @fig:fmm-opening có $S_2$, và các tự đẳng cấu của nó là các ánh xạ $x \mapsto ax + b$ với $a \in \{1, 2, 4\}$, nên có 21 tự đẳng cấu. Nó có $7!/21 = 240$ bản sao có nhãn, và đó chính là mọi giải đấu mà phép tìm kiếm tìm thấy. Vậy $S_2$ cần 7 đấu thủ, và một giải đấu làm được việc đó (@fig:fmm-tournament-search). Một phép đếm ngắn trong @exr:fmm-size-sk chỉ ra rằng $S_k$ cần ít nhất $2^{k+1} - 1$ đấu thủ.

::: figure fig:fmm-tournament-search {fig=d4-fmm-tournament-search width=0.95}
Các giải đấu có tính chất $S_2$. (a) Giải đấu đầu tiên trên 7 đấu thủ mà @alg:fmm-tournament-search tìm thấy; nó là giải đấu của @fig:fmm-opening được gán nhãn lại. (b) Tỉ lệ các giải đấu ngẫu nhiên trên $n$ đấu thủ có $S_2$, từ 4000 mẫu cho mỗi $n = 7, \dots, 25$ (hạt giống numpy 1), và cận dưới $1 - \binom{n}{2} (3/4)^{n-2}$ của cận hợp, cận này dương từ $n = 21$ trở đi.
:::

Với $k = 3$, không gian tìm kiếm nằm ngoài tầm với: trên 15 đấu thủ có $2^{105}$ giải đấu.

## Định lý Erdős

Erdős phân định mỗi trận bằng một đồng xu cân đối và chặn xác suất để có một tập $k$ phần tử không có người thắng chung.

::: theorem thm:fmm-erdos-tournament (Erdős)
Cho $1 \le k < n$. Nếu
$$
\binom{n}{k} \left(1 - 2^{-k}\right)^{n-k} < 1,
$$ {#eq:fmm-tournament-bound}
thì có một giải đấu trên $n$ đấu thủ có tính chất $S_k$. Với $k \ge 2$, điều này đúng khi $n \ge 2k^2 2^k$.
:::

::: proof
Chọn một giải đấu ngẫu nhiên trên các đấu thủ $1, \dots, n$: mỗi trận do một trong hai đấu thủ thắng với xác suất $1/2$, một cách độc lập. Với một tập $K$ gồm $k$ đấu thủ, gọi $A_K$ là biến cố không có đấu thủ nào ngoài $K$ thắng mọi đấu thủ của $K$.

Cố định $K$ và một đấu thủ $v \notin K$. Đấu thủ $v$ thắng cả $K$ với xác suất $2^{-k}$, vì biến cố này phụ thuộc vào $k$ trận giữa $v$ và $K$. Với các đấu thủ phân biệt $v, w \notin K$, các tập trận này rời nhau, nên các biến cố là độc lập. Do đó
$$
\mathbb{P}(A_K) = \prod_{v \notin K} \left(1 - 2^{-k}\right) = \left(1 - 2^{-k}\right)^{n-k}.
$$
Có $\binom{n}{k}$ tập $K$. Theo cận hợp (@thm:union-bound),
$$
\mathbb{P}\Big(\bigcup_K A_K\Big) \le \sum_K \mathbb{P}(A_K) = \binom{n}{k} \left(1 - 2^{-k}\right)^{n-k} < 1.
$$
Vậy với xác suất dương, không biến cố $A_K$ nào xảy ra, và có một kết quả tung đồng xu là một giải đấu có tính chất $S_k$.

Với phần thứ hai, ta dùng $\binom{n}{k} \le n^k/k!$ và $\ln(1 - x) \le -x$. Lôgarit tự nhiên của vế trái của @eq:fmm-tournament-bound không vượt quá
$$
g(n) = k \ln n - \ln k! - (n - k) 2^{-k}.
$$
Đạo hàm $k/n - 2^{-k}$ âm với $n > k 2^k$, nên $g$ giảm với $n \ge n_0 = 2k^2 2^k$. Tại $n_0$, ta có $k \ln n_0 = k^2 \ln 2 + 2k \ln k + k \ln 2$ và $n_0 2^{-k} = 2k^2$, nên
$$
g(n_0) = -(2 - \ln 2) k^2 + 2k \ln k + k \ln 2 + k 2^{-k} - \ln k!.
$$
Ta có $\ln k \le k/e$, $\ln 2 < 0.694$, $2 - \ln 2 > 1.306$, và $k 2^{-k} \le 1/2$. Do đó $g(n_0) \le -0.570 k^2 + 0.694 k + 0.5 - \ln k!$. Phần bậc hai giảm với $k \ge 1$ và bằng $-0.392$ tại $k = 2$, nên $g(n_0) < 0$ với mọi $k \ge 2$. Khi đó $g(n) < 0$ với mọi $n \ge n_0$, và ta được @eq:fmm-tournament-bound.
:::

::: lean thm:fmm-erdos-tournament
:::

Vậy $n = O(k^2 2^k)$ đấu thủ là đủ cho tính chất $S_k$. @fig:fmm-union cho thấy cận này với $k = 2, 3, 4$.

::: figure fig:fmm-union {fig=d4-fmm-union width=0.95}
Cận $\binom{n}{k} (1 - 2^{-k})^{n-k}$ của @eq:fmm-tournament-bound theo $n$, trên thang lôgarit cơ số 10, với $k = 2, 3, 4$. Đường nét đứt là mức 1. Lúc đầu cận này tăng, vì $\binom{n}{k}$ tăng nhanh hơn ở đoạn đầu, rồi nó giảm xuống dưới 1 tại $n = 21$, $91$ và $311$.
:::

Với $k = 2$, cận này cần 21 đấu thủ, trong khi 7 đấu thủ là đủ: cận hợp đếm hai lần một giải đấu có hai cặp thất bại.

## Các giải đấu tường minh

Với một số nguyên tố $p$ thỏa $p \equiv 3 \pmod 4$, số $-1$ không phải là số chính phương modulo $p$ (@exr:srg-minus-one). Vậy với $i \ne j$, đúng một trong hai số $j - i$ và $i - j$ là một số chính phương khác không. Giải đấu thặng dư bậc hai $Q_p$ trên các thặng dư modulo $p$ cho $i$ thắng $j$ khi $j - i$ là một số chính phương khác không. Giải đấu của @fig:fmm-opening là $Q_7$. Phép kiểm tra của @alg:fmm-property-sk cho thấy $Q_{11}$ không có $S_3$ còn $Q_{19}$ thì có.

::: remark rem:fmm-paley
Graham và Spencer đã chứng minh rằng $Q_p$ có tính chất $S_k$ với mọi số nguyên tố $p \equiv 3 \pmod 4$ thỏa $p > k^2 4^{k-1}$ [@grahamspencer1971]. Chứng minh của họ dùng chặn Weil cho tổng đặc trưng, điều mà cuốn sách này không chứng minh. Cận tường minh $k^2 4^{k-1}$ này gấp $2^{k-3}$ lần cận $2k^2 2^k$ của @thm:fmm-erdos-tournament. Hai cận bằng nhau tại $k = 3$, và cận ngẫu nhiên nhỏ hơn với mọi $k \ge 4$.
:::

::: check chk:fmm-opening
1. Giải đấu bắc cầu trên $n \ge 2$ đấu thủ có tính chất $S_1$ không?
2. Trong một giải đấu ngẫu nhiên trên 7 đấu thủ, xác suất để một cặp cố định không có người thắng chung là bao nhiêu?
3. Vì sao các biến cố “$v$ thắng cả $K$” với các $v \notin K$ phân biệt là độc lập?
:::
