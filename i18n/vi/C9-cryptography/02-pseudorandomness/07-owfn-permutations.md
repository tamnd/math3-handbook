---
title: "Hoán vị giả ngẫu nhiên"
source: content/C9-cryptography/02-pseudorandomness/07-owfn-permutations.md
source_hash: "384c27e2"
translator: agent
reviewed_by: ""
---

Một hệ mã phải giải ngược được, còn một hàm giả ngẫu nhiên thì không giải ngược được: hai đầu vào có thể có cùng một giá trị. Với một hệ mã trên các khối 128 bit, ta muốn một hàm có khóa là một [[permutation|hoán vị]] của các khối, và không ai tách được nó khỏi một hoán vị ngẫu nhiên.

::: definition def:owfn-prp (Hoán vị giả ngẫu nhiên)
Cho $F$ là một hàm có khóa như trong @def:owfn-prf với $n = m$, sao cho mỗi $F_k$ là một song ánh của $\{0, 1\}^n$ và $F_k^{-1}(y)$ được tính từ $k$ và $y$ trong thời gian đa thức. Kẻ tấn công $\mathcal{D}$ biết $F$, nhận $1^\lambda$ và gửi các truy vấn $x$. Các câu trả lời là $F_k(x)$ với một $k \leftarrow \{0, 1\}^\lambda$ ẩn, hoặc $P(x)$ với một hoán vị phân phối đều $P$ của $\{0, 1\}^n$. $\mathcal{D}$ chỉ thấy các câu trả lời và trả về một bit. Lợi thế của nó là giá trị tuyệt đối của hiệu các xác suất của đầu ra 1 trong hai thế giới. $F$ là một **hoán vị giả ngẫu nhiên** nếu lợi thế này không đáng kể với mỗi $\mathcal{D}$ hiệu quả.

Ở dạng mạnh, $\mathcal{D}$ cũng có thể gửi các truy vấn ngược $y$, được trả lời bằng $F_k^{-1}(y)$ trong thế giới thứ nhất và bằng $P^{-1}(y)$ trong thế giới thứ hai. Hai loại truy vấn có thể xen kẽ nhau. $F$ là một hoán vị giả ngẫu nhiên mạnh nếu lợi thế này không đáng kể với mỗi $\mathcal{D}$ hiệu quả thuộc loại này.
:::

Dạng mạnh là mô hình cho một kẻ tấn công cũng giải mã được. Chương 3 gặp những kẻ tấn công như vậy.

Một hoán vị ngẫu nhiên không phải là một hàm ngẫu nhiên: các giá trị của nó không bao giờ lặp lại. Sau bao nhiêu truy vấn thì điều này lộ ra? Câu trả lời là **bổ đề chuyển đổi cho hoán vị**.

::: lemma lem:owfn-switching (Bổ đề chuyển đổi)
Cho $S$ là một tập có $N$ phần tử, $R$ là một hàm phân phối đều $S \to S$ và $P$ là một hoán vị phân phối đều của $S$. Với mỗi kẻ tấn công $\mathcal{D}$ hỏi nhiều nhất là $q \le N$ truy vấn, không giới hạn thời gian của nó,
$$ \bigl\lvert \Pr[\mathcal{D}^{R} = 1] - \Pr[\mathcal{D}^{P} = 1] \bigr\rvert \le \frac{q(q-1)}{2N} . $$ {#eq:owfn-switching}
:::

Chứng minh là @exr:owfn-switching. Hai thế giới cho cùng các câu trả lời cho tới khi hai giá trị của hàm ngẫu nhiên trùng nhau, và vế phải chặn xác suất của biến cố này.

Cận này gần như là sắc. Kẻ tấn công hỏi $q$ truy vấn khác nhau và trả về 1 nếu hai câu trả lời trùng nhau có lợi thế $1 - \prod_{i=1}^{q-1}(1 - i/N) \ge 1 - e^{-q(q-1)/(2N)}$, theo @prop:birthday. @fig:owfn-switching cho thấy điều đó. Với các khối 128 bit, $N = 2^{128}$, và cận là khoảng $2^{-65}$ với $q = 2^{32}$ và $2^{-33}$ với $q = 2^{48}$. Với các khối 64 bit và $q = 2^{32}$, nó đã là $\frac12$. Vậy các khối 64 bit là quá ngắn cho những lượng dữ liệu lớn dưới một khóa, dù hệ mã có tốt đến đâu.

::: figure fig:owfn-switching {fig=c9-owfn-switching width=0.86}
Lợi thế của việc tìm hai câu trả lời bằng nhau theo số truy vấn $q$, cả hai đều lấy lôgarit cơ số 2, với các khối 64 bit và 128 bit. Độ dốc là 2 cho tới khi lợi thế gần bằng 1, tại $q \approx \sqrt N$.
:::

Nếu $2^{-n(\lambda)}$ không đáng kể, thì cận này không đáng kể với mỗi đa thức $q$. Khi đó mỗi hoán vị giả ngẫu nhiên là một hàm giả ngẫu nhiên, với cùng khóa và độ hao hụt là một số hạng cộng thêm. Chiều ngược lại cần một cách dựng: làm sao một hàm không có nghịch đảo lại cho ra một song ánh? Câu trả lời của Feistel giữ nguyên một nửa khối và thay đổi nửa kia bằng một phép xor.

::: definition def:owfn-feistel (Mạng Feistel)
Cho $f$ là một hàm bất kỳ $\{0, 1\}^n \to \{0, 1\}^n$. Vòng Feistel với hàm vòng $f$ là ánh xạ trên các khối $2n$ bit, viết thành hai nửa $(L, R)$,
$$ \Phi_f(L, R) = (R,\ L \oplus f(R)) . $$ {#eq:owfn-feistel}
**Mạng Feistel** với các hàm vòng $f_1, \ldots, f_r$ là ánh xạ $\Phi_{f_r} \circ \cdots \circ \Phi_{f_1}$, ánh xạ này áp dụng $f_1$ trước tiên.
:::

::: proposition prop:owfn-feistel (Mỗi vòng là một hoán vị)
Với mỗi hàm $f : \{0, 1\}^n \to \{0, 1\}^n$, vòng $\Phi_f$ là một song ánh, với nghịch đảo
$$ \Phi_f^{-1}(A, B) = (B \oplus f(A),\ A) . $$ {#eq:owfn-feistel-inverse}
Vậy mỗi mạng Feistel là một song ánh, và nghịch đảo của nó áp dụng các vòng nghịch đảo từ vòng cuối tới vòng đầu. Với phép đổi chỗ $\tau(A, B) = (B, A)$ ta có $\Phi_f^{-1} = \tau\, \Phi_f\, \tau$, nên cùng một mạch vừa mã hóa vừa giải mã.
:::

Hàm $f$ không cần phải đơn ánh, và không ai phải tính nghịch đảo của nó. Chứng minh là @exr:owfn-feistel, và @exr:owfn-lean kiểm tra nó bằng Lean.

::: algorithm alg:owfn-feistel (Một mạng Feistel và nghịch đảo của nó)
Đầu vào: các hàm vòng $f_1, \ldots, f_r$ và một khối $(L, R)$.

1. để mã hóa, với $i = 1, \ldots, r$: $(L, R) \gets (R,\ L \oplus f_i(R))$
2. để giải mã, với $i = r, \ldots, 1$: $(L, R) \gets (R \oplus f_i(L),\ L)$
3. trả về $(L, R)$
:::

```go file=examples/C9/prng/prng.go region=feistel
// Round is a function on half blocks. It need not be a bijection.
type Round func(uint64) uint64

// Feistel sends the block (l, r) through the rounds in order.
func Feistel(f []Round, l, r uint64) (uint64, uint64) {
    for _, g := range f {
        l, r = r, l^g(r)
    }
    return l, r
}

// Unfeistel undoes Feistel: the same rounds, from the last to the first.
func Unfeistel(f []Round, l, r uint64) (uint64, uint64) {
    for i := len(f) - 1; i >= 0; i-- {
        l, r = r^f[i](l), l
    }
    return l, r
}
```

::: example ex:owfn-feistel (Hai vòng trên 8 bit)
Lấy các khối 8 bit, viết thành hai số từ 0 tới 15, và các hàm vòng $f_1(r) = r^2 + 3$ và $f_2(r) = 5r + 7$ modulo 16. Khối $(3, 9)$ có $f_1(9) = 84 \equiv 4$, nên vòng thứ nhất cho $(9, 3 \oplus 4) = (9, 7)$. Rồi $f_2(7) = 42 \equiv 10$, và vòng thứ hai cho $(7, 9 \oplus 10) = (7, 3)$. Theo chiều ngược lại, $(7, 3)$ đi tới $(3 \oplus f_2(7), 7) = (9, 7)$ và tới $(7 \oplus f_1(9), 9) = (3, 9)$.
:::

::: check chk:owfn-permutations
1. Có bao nhiêu hoán vị của $\{0, 1\}^2$, và bao nhiêu hàm $\{0, 1\}^2 \to \{0, 1\}^2$?
2. Vòng $\Phi_f$ với $f = 0$ là gì? Hai vòng như vậy là gì?
3. Một hệ mã có các khối 128 bit. Với $q$ nào thì cận @eq:owfn-switching vào khoảng $2^{-49}$?
:::
