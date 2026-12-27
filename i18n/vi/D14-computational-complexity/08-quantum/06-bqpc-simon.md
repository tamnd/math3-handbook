---
title: "Bài toán Simon"
source: content/D14-computational-complexity/08-quantum/06-bqpc-simon.md
source_hash: "f9c4f35b"
translator: agent
reviewed_by: ""
---

Bây giờ ta đưa ra một bài toán mà ở đó các dấu thắng. Đầu vào là một hàm mà ta chỉ có thể hỏi. Ta đếm các câu hỏi.

## Các câu hỏi

::: definition def:bqpc-query (Câu hỏi lượng tử) {lean="none: Mathlib chưa có mạch lượng tử"}
Cho $f : \{0, 1\}^n \to \{0, 1\}^l$. Một [[quantum-query|**câu hỏi lượng tử**]], hay *câu hỏi*, đến $f$ là cổng $\lvert x \rangle \lvert y \rangle \mapsto \lvert x \rangle \lvert y \oplus f(x) \rangle$ trên $n + l$ qubit. Với một tập $A \subseteq \{0, 1\}^*$ và $k \geq 0$, một câu hỏi đến $A$ là cổng $\lvert u \rangle \lvert b \rangle \mapsto \lvert u \rangle \lvert b \oplus A(u) \rangle$ trên $k + 1$ qubit, với $u \in \{0, 1\}^k$, trong đó $A(u) = 1$ nếu $u \in A$ và $A(u) = 0$ nếu không.

Lớp $\mathrm{BQP}^A$ được định nghĩa như trong @def:bqpc-bqp, nhưng các mạch có thể chứa thêm các câu hỏi đến $A$. Máy viết ra các mạch không có lời sấm.
:::

Cổng này hoán vị các từ, nên nó là một ma trận trực giao, và nó là nghịch đảo của chính nó. Với một thuật toán ngẫu nhiên, một câu hỏi là một từ $x$ với câu trả lời $f(x)$. Thuật toán có thể chọn câu hỏi tiếp theo sau khi đã thấy các câu trả lời.

Với các từ $x, y$ có độ dài $n$, gọi $x \cdot y$ là tổng $x_1 y_1 + \dots + x_n y_n$ môđun $2$. Nếu ta áp dụng $H$ cho mỗi qubit trong $n$ qubit, một từ $x$ đi tới một tích của $n$ trạng thái, và ta khai triển tích:
$$ \lvert x \rangle \mapsto 2^{-n/2} \sum_{y \in \{0, 1\}^n} (-1)^{x \cdot y} \lvert y \rangle . $$ {#eq:bqpc-hadamard-all}

## Một vòng

Trong [[simon-problem|**bài toán Simon**]], có một từ $s \in \{0, 1\}^n$ và một hàm $f : \{0, 1\}^n \to \{0, 1\}^n$ với *lời hứa* rằng với mọi $x, x'$
$$ f(x) = f(x') \quad \text{khi và chỉ khi} \quad x' = x \ \text{ hoặc } \ x' = x \oplus s . $$ {#eq:bqpc-promise}
Ta có thể hỏi $f$, và ta muốn tìm $s$. Với $s = 0^n$, hàm là một hoán vị của các từ. Với $s \neq 0^n$, hàm nhận mỗi giá trị của nó đúng hai lần.

Một vòng của thuật toán dùng $2n$ qubit bắt đầu bằng $0$. Nó áp dụng $H$ cho mỗi qubit trong $n$ qubit đầu, hỏi $f$ một lần, lại áp dụng $H$ cho mỗi qubit trong $n$ qubit đầu, và đo chúng (@fig:bqpc-simon).

::: figure fig:bqpc-simon {fig=d14-bqpc-simon width=0.85}
Một vòng của thuật toán Simon. Mỗi đường thẳng thay cho $n$ qubit, và một hộp có $H$ thay cho một cổng Hadamard trên mỗi qubit đó. Đường dưới không được dùng sau câu hỏi, nhưng các giá trị của nó làm cho các đường đi gặp nhau theo từng cặp.
:::

::: theorem thm:bqpc-simon (Simon) {lean="none: Mathlib chưa có mạch lượng tử và chưa có thuật toán ngẫu nhiên có câu hỏi"}
Cho $n \geq 1$, và cho $f$ và $s$ như trong @eq:bqpc-promise.

1. Kết quả $y$ của một vòng có phân phối đều trong không gian $V_s = \{ y \in \{0, 1\}^n : s \cdot y = 0 \}$.
2. Sau $n + 2$ vòng, một thuật toán tìm ra $s$ với xác suất lớn hơn $\frac34$. Nó dùng $n + 2$ câu hỏi.
3. Giả sử một thuật toán ngẫu nhiên hỏi không quá $q$ câu hỏi và, với mỗi hàm $f$ như vậy, xác định với xác suất ít nhất là $\frac23$ xem $s = 0^n$ hay không. Khi đó $q (q - 1) \geq \frac23 (2^n - 1)$.
:::

::: proof (của Phần 1 của @thm:bqpc-simon)
Trước các cổng Hadamard cuối cùng, trạng thái là $2^{-n/2} \sum_x \lvert x \rangle \lvert f(x) \rangle$. Theo @eq:bqpc-hadamard-all, sau các cổng đó trạng thái là
$$ 2^{-n} \sum_{y} \sum_{x} (-1)^{x \cdot y} \lvert y \rangle \lvert f(x) \rangle . $$
*Cho $s \neq 0^n$.* Mỗi giá trị $v$ của $f$ đến từ hai từ $x$ và $x \oplus s$. Vậy $\lvert y \rangle \lvert v \rangle$ có biên độ
$$ 2^{-n} \bigl( (-1)^{x \cdot y} + (-1)^{(x \oplus s) \cdot y} \bigr) = 2^{-n} (-1)^{x \cdot y} \bigl( 1 + (-1)^{s \cdot y} \bigr) . $$
Biên độ này là $0$ nếu $s \cdot y = 1$, và là $\pm 2^{1-n}$ nếu $s \cdot y = 0$. Có $2^{n-1}$ giá trị $v$, nên mỗi $y$ có $s \cdot y = 0$ có xác suất $2^{n-1} \cdot 4^{1-n} = 2^{1-n}$. Đó là $1 / |V_s|$.

*Cho $s = 0^n$.* Khi đó mỗi biên độ là $\pm 2^{-n}$, và có $2^n$ giá trị. Mỗi $y$ có xác suất $2^{-n}$, và $V_s$ chứa mọi từ.
:::

::: example ex:bqpc-simon-three (Ba bit)
Cho $n = 3$ và $s = 110$. Khi đó $s \cdot y = y_1 + y_2$ môđun $2$, và các kết quả là $000$, $001$, $110$ và $111$, mỗi kết quả với xác suất $\frac14$. Trong hình lập phương của mọi từ, chúng tạo thành một mặt phẳng (@fig:bqpc-simon-lines). Hai kết quả $001$ và $111$ cùng nhau cho các phương trình $s_3 = 0$ và $s_1 + s_2 + s_3 = 0$. Vậy $s$ là $000$ hoặc $110$.
:::

::: figure fig:bqpc-simon-lines {fig=d14-bqpc-simon-lines width=0.6}
Các từ có độ dài $3$ như các đỉnh của một hình lập phương, với $s = 110$. Mặt phẳng màu xám chứa bốn kết quả $y$ có thể có. Các đường nét đứt nối các cặp $x$ và $x \oplus s$ có cùng giá trị của $f$.
:::

## Đủ phương trình

Mỗi kết quả $y$ là một phương trình $s \cdot y = 0$ trên trường có hai phần tử. Ta cần đủ phương trình độc lập.

::: lemma lem:bqpc-span (Các vectơ ngẫu nhiên sinh ra không gian) {lean="none: Mathlib có cỡ của những không gian như vậy, nhưng chưa có mệnh đề về không gian sinh bởi các vectơ ngẫu nhiên"}
Cho $V$ là một không gian vectơ có số chiều $d$ trên trường có hai phần tử. Xác suất để $k$ vectơ độc lập có phân phối đều của $V$ không sinh ra $V$ nhỏ hơn $2^{d-k}$.
:::

::: proof
Nếu chúng không sinh ra $V$, thì tất cả chúng nằm trong một không gian con có số chiều $d - 1$. Một không gian con như vậy là hạt nhân của một ánh xạ tuyến tính khác không từ $V$ vào trường, và có $2^d - 1$ ánh xạ như vậy. Mỗi hạt nhân có một nửa số vectơ của $V$, nên nó chứa cả $k$ vectơ với xác suất $2^{-k}$. Tổng của các xác suất này nhỏ hơn $2^d \cdot 2^{-k}$.
:::

::: proof (của Phần 2 của @thm:bqpc-simon)
Thuật toán tìm các nghiệm $t$ của $n + 2$ phương trình $t \cdot y = 0$ bằng phép khử. Nếu $t = 0^n$ là nghiệm duy nhất, nó trả lời $0^n$. Nếu có đúng một nghiệm khác, nó trả lời nghiệm đó. Trong mọi trường hợp khác, nó trả lời $0^n$.

Không gian $V_s$ có số chiều $n$ nếu $s = 0^n$, và $n - 1$ nếu không. Nếu các kết quả sinh ra $V_s$, thì các nghiệm là các từ trực giao với $V_s$. Số các từ trực giao với một không gian có số chiều $d$ là $2^{n-d}$, và $0^n$ và $s$ nằm trong số đó. Vậy không có từ nào khác, và câu trả lời là đúng. Theo @lem:bqpc-span, các kết quả không sinh ra $V_s$ với xác suất nhỏ hơn $2^{n - (n+2)} = \frac14$.
:::

Đây là một vòng trên bộ mô phỏng. Hàm `Query` áp dụng một câu hỏi đến `f`, và `Measure` đo mọi qubit. Đối số `rng` cho các số ngẫu nhiên của phép đo.

```go file=examples/D14/quantum/simon.go region=simon
// Round is one round of Simon's algorithm: a random word y with y.s = 0 for the hidden word s of f.
func Round(n int, f func(uint64) uint64, rng *rand.Rand) uint64 {
    psi := Basis(2*n, 0)
    for q := range n {
        psi.Hadamard(q)
    }
    psi.Query(n, f)
    for q := range n {
        psi.Hadamard(q)
    }
    return psi.Measure(rng) & (1<<n - 1)
}
```

Hàm `Simon` chạy các vòng và giải các phương trình. Mỗi từ mới được cộng vào các hàng đã lưu có cùng bit cao nhất, cho đến khi nó bằng $0$ hoặc trở thành một hàng mới.

```go file=examples/D14/quantum/simon.go region=solve
// Simon runs k rounds. It returns the only nonzero word that fulfils all equations y.s = 0 if the
// rank is n-1, and 0 otherwise. The second value is the rank.
func Simon(n, k int, f func(uint64) uint64, rng *rand.Rand) (s uint64, rank int) {
    row := make([]uint64, n) // row[i] is 0 or has its highest bit at the place i
    for range k {
        y := Round(n, f, rng)
        for i := n - 1; i >= 0 && y != 0; i-- {
            if y>>i&1 == 1 {
                if row[i] == 0 {
                    row[i] = y
                    rank++
                }
                y ^= row[i]
            }
        }
    }
    if rank != n-1 {
        return 0, rank
    }
    for i := range n { // the place without a row is the free bit of s
        if row[i] == 0 || bits.OnesCount64(row[i]&s)%2 == 1 {
            s |= 1 << i
        }
    }
    return s, rank
}
```

## Máy có đồng xu

::: proof (của Phần 3 của @thm:bqpc-simon)
Ý tưởng là các câu trả lời của $f$ trông như nhau với $s = 0^n$ và với một $s$ ngẫu nhiên, cho đến khi có hai câu hỏi sai khác nhau đúng $s$.

Nếu $q \geq 2^n$, khẳng định đúng. Vậy cho $q < 2^n$. Ta có thể giả sử thuật toán hỏi đúng $q$ từ khác nhau. Nó giữ các câu trả lời trong một bảng và không cần hỏi lại một câu hỏi, và các câu hỏi thêm không gây hại.

*Hai hàm ngẫu nhiên.* Chọn ngẫu nhiên các từ khác nhau $z_1, z_2, \dots, z_q$ có độ dài $n$, và cố định các đồng xu của thuật toán. Trong trường hợp thứ nhất, cho $s = 0^n$, và cho $f$ là một hoán vị ngẫu nhiên. Khi đó ta có thể đưa từ $z_i$ làm câu trả lời cho câu hỏi thứ $i$. Gọi $x_1, \dots, x_q$ là các câu hỏi trong lần chạy này. Trong trường hợp thứ hai, cho $s$ có phân phối đều trong $2^n - 1$ từ khác không, độc lập với mọi $z_i$ và với các đồng xu, và cho $f$ là một hàm ngẫu nhiên với lời hứa cho $s$. Mỗi cặp mới $\{x, x \oplus s\}$ nhận một giá trị mới ngẫu nhiên. Vậy ta lại có thể đưa $z_i$ làm câu trả lời cho câu hỏi thứ $i$, chừng nào không có hai câu hỏi nào sai khác nhau đúng $s$.

*Sự khác biệt.* Nếu $s$ không phải là một từ nào trong các từ $x_i \oplus x_j$ với $i < j$, thì hai lần chạy như nhau. Các $x_i$ không phụ thuộc vào $s$. Có không quá $\frac{q (q-1)}{2}$ từ như vậy, nên hai lần chạy khác nhau với xác suất không quá $\delta = \frac{q (q-1)}{2 (2^n - 1)}$. Thuật toán nói "$s = 0^n$" với xác suất ít nhất là $\frac23$ trong trường hợp thứ nhất, và với xác suất không quá $\frac13$ trong trường hợp thứ hai. Điều này đúng với mỗi $f$, nên cũng đúng với một $f$ ngẫu nhiên. Do đó $\frac13 \leq \delta$.
:::

Bản tạp chí của bài báo của D. R. Simon là từ năm 1997 [@simon1997]. Với $n = 20$, thuật toán lượng tử cần $22$ câu hỏi và thất bại với xác suất nhỏ hơn $\frac14$. Một thuật toán có đồng xu mà xác định với xác suất ít nhất là $\frac23$ xem $s = 0^n$ hay không cần ít nhất $837$ câu hỏi. Đây là bài toán ngày sinh: với $s \neq 0^n$, $1024$ câu hỏi ngẫu nhiên khác nhau tìm ra hai từ có cùng giá trị với xác suất $0.393$, và $1206$ câu hỏi với xác suất lớn hơn $\frac12$.

## Một lời sấm

::: corollary cor:bqpc-simon-oracle (BPP và BQP có lời sấm) {lean="none: Mathlib chưa có các lớp định nghĩa bằng thời gian và chưa có mạch lượng tử"}
Có một tập quyết định được $A$ với $\mathrm{BQP}^A \not\subseteq \mathrm{BPP}^A$.
:::

Ở đây $\mathrm{BPP}^A$ là lớp $\mathrm{BPP}$ cho các máy xác suất có lời sấm $A$ trên một băng câu hỏi, như trong @def:phie-relativized.

::: proof
*Mã hóa.* Với mỗi $n \geq 1$, cho $f_n$ là một hàm như trong @eq:bqpc-promise. Tập $A$ chứa từ $x \, 1^j \, 0^{n-j}$ có độ dài $2n$, với $|x| = n$ và $1 \leq j \leq n$, nếu chữ cái thứ $j$ của $f_n(x)$ là $1$. Nó không chứa từ nào khác. Gọi $L$ là tập mọi $1^n$ với $n \geq 1$ mà từ ẩn của $f_n$ không phải là $0^n$.

*$L \in \mathrm{BQP}^A$.* Một mạch hỏi $f_n$ bằng $n$ câu hỏi đến $A$: với $j = 1, \dots, n$, nó đổi chữ cái thứ $j$ của nửa sau từ $0$ thành $1$ và hỏi, với qubit $y_j$ làm đích. Sau đó nó đổi các chữ cái này trở lại. Mạch làm $n + 2$ vòng trên các qubit riêng biệt, không có các phép đo. Theo @thm:bqpc-classical, khi đó một mạch gồm các cổng Toffoli xác định xem đầu vào có phải là $1^n$ hay không và $n + 2$ kết quả có không sinh ra không gian $\{0, 1\}^n$ hay không. Đây là đầu ra. Nếu $1^n \in L$, câu trả lời luôn là $1$, vì mọi kết quả nằm trong $V_s$. Nếu $1^n \notin L$, nó là $1$ với xác suất nhỏ hơn $\frac14$ (@lem:bqpc-span). Với mọi đầu vào không thuộc $\{1\}^*$, và với $n = 0$, nó là $0$.

*$L \notin \mathrm{BPP}^A$.* Như trong @sec:phie-two-oracles, có một danh sách $M_1, M_2, \dots$ các máy xác suất có lời sấm và có đồng hồ. Với mọi lời sấm, $M_i$ chạy trong thời gian $p_i$, với một đa thức $p_i$. Mỗi tập thuộc $\mathrm{BPP}^A$ được một $M_i$ nào đó với lời sấm $A$ quyết định với sai số không quá $\frac13$. Bắt đầu với $f_n(x) = x$ cho mọi $n$. Ở giai đoạn $i \geq 1$, chọn $n_i$ nhỏ nhất với
$$ n_i > n_{i-1} , \qquad 2 n_i > p_j(n_j) \ \text{ với mọi } j < i , \qquad p_i(n_i)^2 < \tfrac23 (2^{n_i} - 1) , $$ {#eq:bqpc-stage}
trong đó $n_0 = 0$. Bây giờ cho $f_{n_i}$ chạy qua mọi hàm có lời hứa, và giữ nguyên các $f_n$ khác. Trên $1^{n_i}$, máy $M_i$ hỏi không quá $p_i(n_i)$ từ, và mỗi câu trả lời cần không quá một giá trị của $f_{n_i}$. Theo Phần 3 của @thm:bqpc-simon, máy không thể đúng với xác suất ít nhất là $\frac23$ với mọi hàm như vậy. Ta cố định $f_{n_i}$ là hàm đầu tiên mà máy không đúng.

Các giai đoạn sau chỉ thay đổi $A$ ở các từ có độ dài $2 n_k > p_i(n_i)$ với $k > i$, và $M_i$ trên $1^{n_i}$ không bao giờ hỏi một từ như vậy. Vậy cả với $A$ cuối cùng, máy $M_i$ cũng không quyết định $L$ với sai số không quá $\frac13$. Mỗi giai đoạn là một phép tìm kiếm hữu hạn, nên $A$ quyết định được.
:::

Theo nhận xét sau @thm:bqpc-pp, ta có $\mathrm{BQP}^A \subseteq \mathrm{PP}^A$ với mỗi $A$, trong đó $M$ hỏi lời sấm khi một đường đi qua một câu hỏi. Ở đây $\mathrm{PP}^A$ là lớp $\mathrm{PP}$ cho các máy có lời sấm $A$.

::: check chk:bqpc-simon
1. Cho $n = 3$ và $s = 111$. Những kết quả $y$ nào có thể xảy ra?
2. Vì sao một thuật toán ngẫu nhiên không được lợi gì nếu nó hỏi cùng một từ hai lần?
3. Trong chứng minh của @cor:bqpc-simon-oracle, vì sao các hàm $f_n$ cũng phải thỏa mãn lời hứa ở các độ dài mà không giai đoạn nào dùng?
:::
