---
title: "Kiểm tra đồng nhất thức đa thức"
source: content/D15-randomized-algorithms/04-fingerprints-identity-testing/04-fing-pit.md
source_hash: "85aa4b68"
translator: agent
reviewed_by: ""
---

Phép kiểm tra Freivalds và phép kiểm tra bằng dấu vân tay có cùng một kế hoạch. Mỗi phép hỏi một đa thức có bằng $0$ hay không, và mỗi phép trả lời bằng một giá trị tại một điểm ngẫu nhiên. Trong mục này, đa thức được cho bởi một chương trình gồm các phép cộng, trừ và nhân. Một chương trình như vậy có thể ngắn trong khi đa thức của nó có nhiều số hạng hơn mức mà bất kỳ máy tính nào viết ra được.

## Mạch

::: definition def:fing-circuit (Mạch số học) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Cho $x_1, \dots, x_k$ là các biến. Một mạch số học là một danh sách hữu hạn các cổng $g_1, g_2, \dots, g_s$. Mỗi cổng có một trong ba dạng:

1. một đầu vào $x_j$, với một $j \in \{1, \dots, k\}$ nào đó;
2. một hằng số $-1$, $0$ hoặc $1$;
3. $g_a + g_b$, $g_a - g_b$ hoặc $g_a \cdot g_b$, với $a$ và $b$ nào đó nhỏ hơn chỉ số của cổng.

Mỗi cổng tính một đa thức trong $\mathbb{Z}[x_1, \dots, x_k]$, theo các quy tắc của dạng của nó. Mạch tính đa thức của cổng cuối cùng $g_s$ của nó. Cỡ của mạch là $s$, số cổng.
:::

Ta viết mạch dưới dạng danh sách của nó. Một cổng dạng 3 nêu tên hai cổng trước nó, nên danh sách gồm $s$ cổng tốn $O(s \log (s + k))$ bit. Các hằng số khác có được từ ba hằng số cho trước: $2 = 1 + 1$, v.v.

::: definition def:fing-pit (Kiểm tra đồng nhất thức đa thức) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Kiểm tra đồng nhất thức đa thức là bài toán sau. Đầu vào là một mạch số học $C$. Câu trả lời là “bằng không” nếu đa thức mà $C$ tính là đa thức không, tức là nếu mọi hệ số của nó bằng $0$ sau khi ta khai triển nó. Nếu không, câu trả lời là “khác không”.
:::

Số không của định nghĩa là phần tử không của vành $\mathbb{Z}[x_1, \dots, x_k]$, không phải là hàm hằng $0$ trên một tập hữu hạn nào đó. Trên $\mathbb{F}_2$, đa thức $x^2 - x$ bằng $0$ tại cả hai điểm, nhưng nó không phải là đa thức không. Một đồng nhất thức $P = Q$ giữa hai mạch là câu hỏi mạch $P - Q$, với thêm một cổng, có tính ra đa thức $0$ hay không.

Hai cận cho ta biết một mạch cỡ $s$ có thể tính những gì. Với mỗi cổng $g_i$:

1. bậc của $g_i$ nhiều nhất là $2^{i-1}$;
2. nếu mỗi biến nhận một giá trị nguyên trong $\{1, \dots, K\}$ với $K \ge 2$ thì giá trị của $g_i$ có giá trị tuyệt đối nhiều nhất $K^{2^{i-1}}$.

Cả hai được chứng minh bằng quy nạp theo $i$. Các đầu vào và các hằng số có bậc nhiều nhất $1 = 2^0$ và giá trị tuyệt đối nhiều nhất $K$. Với một cổng dạng 3, hai cổng trước nó có chỉ số nhiều nhất $i - 1$. Vậy bậc của chúng nhiều nhất là $2^{i-2}$, và giá trị của chúng nhiều nhất là $K^{2^{i-2}}$ về giá trị tuyệt đối. Một tích có bậc nhiều nhất $2 \cdot 2^{i-2} = 2^{i-1}$ và giá trị tuyệt đối nhiều nhất $K^{2^{i-1}}$. Một tổng hay một hiệu có bậc nhiều nhất $2^{i-2}$ và giá trị tuyệt đối nhiều nhất $2K^{2^{i-2}} \le K^{2^{i-1}}$, vì $K^{2^{i-2}} \ge 2$.

Tốc độ tăng của các cận này là chặt. Mạch $g_1 = x$ và $g_i = g_{i-1} \cdot g_{i-1}$ tính $x^{2^{s-1}}$ với $s$ cổng. Vậy ta không thể khai triển đa thức của một mạch, và thậm chí không viết ra được giá trị của nó tại một điểm có các tọa độ nguyên: tại $x = 2$, giá trị này có $2^{s-1} + 1$ bit. Thay vào đó, ta tính giá trị theo môđun một số nguyên tố.

::: example ex:fing-circuit-eleven (Một mạch theo môđun 11)
Lấy mạch cỡ $6$ với $g_1 = x$, $g_2 = y$, $g_3 = g_1 + g_2$, $g_4 = g_1 - g_2$, $g_5 = g_3 \cdot g_4$ và $g_6 = g_5 \cdot g_5$. Nó tính $(x^2 - y^2)^2$, có bậc $4$. Bậc của các cổng là $1, 1, 1, 1, 2, 4$, không vượt quá các cận $1, 2, 4, 8, 16, 32$. Tại điểm $(3, 5)$ theo môđun $11$, các cổng có các giá trị $3, 5, 8, 9, 6, 3$. Chẳng hạn $g_4 = 3 - 5 = -2 \equiv 9$ và $g_5 = 8 \cdot 9 = 72 \equiv 6$. @fig:fing-circuit cho thấy mạch với các giá trị này.

Cổng $g_5$ tính $(x + y)(x - y)$. Đồng nhất thức $(x + y)(x - y) = x^2 - y^2$ đúng: tại $(3, 5)$, cả hai vế cho $6$ theo môđun $11$, vì $9 - 25 = -16 \equiv 6$. Chúng khớp nhau tại mọi điểm, vì hiệu của hai vế là đa thức không. Một điểm ngẫu nhiên không bao giờ bác bỏ được một đồng nhất thức đúng.

Bây giờ kiểm tra đồng nhất thức sai $(x + y)^2 = x^2 + y^2$. Hiệu là $2xy$, có bậc $2$. Trên $\mathbb{F}_{11}$, nó bằng $0$ khi và chỉ khi $x = 0$ hoặc $y = 0$. Đó là $11 + 11 - 1 = 21$ trong $121$ điểm. @thm:gmx-schwartz-zippel cho cận $\frac{2}{11} = \frac{22}{121}$, nên ở đây nó gần như chính xác.
:::

::: figure fig:fing-circuit {fig=d15-fing-circuit width=0.85}
Mạch cỡ $6$ cho $(x^2 - y^2)^2$. Các đầu vào $x$ và $y$ ở dưới cùng và cổng đầu ra ở trên cùng. Mỗi cổng cho thấy phép toán của nó, tên $g_k$ của nó ở bên trái, và giá trị của nó tại $(3, 5)$ theo môđun $11$ ở bên phải: các giá trị là $3, 5, 8, 9, 6, 3$. Cổng trên cùng lấy tích của $g_5$ với chính nó.
:::

## Nhiều số nguyên tố

Phép kiểm tra cần một số nguyên tố ngẫu nhiên có $t$ bit. Ta cần một cận dưới của số $\pi(N)$ các số nguyên tố $p \le N$. T1 Lý thuyết số sơ cấp chứng minh các cận chặt hơn trong Chương 10 của nó. Cận dưới đây yếu hơn, nhưng nó gói gọn trong vài dòng.

::: lemma lem:fing-many-primes (Các số nguyên tố tới một lũy thừa của hai) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Với mọi số nguyên $t \ge 1$,
$$ \pi(2^t) \ge \frac{2^t - t - 1}{t} . $$
:::

::: proof
Đặt $k = 2^{t-1}$, nên $2k = 2^t$. Viết hệ số nhị thức trung tâm $\binom{2k}{k} = \frac{(2k)!}{k! \, k!}$ thành một tích các số nguyên tố, theo @thm:fundamental-theorem-arithmetic. Một số nguyên tố $p > 2k$ không chia hết thừa số nào của $(2k)!$, nên nó không chia hết $\binom{2k}{k}$.

Cố định một số nguyên tố $p \le 2k$. Với $N \ge 1$ và $j \ge 1$, có đúng $\lfloor N/p^j \rfloor$ số trong các số $1, \dots, N$ là bội của $p^j$. Một số $m \le N$ được đếm một lần cho mỗi $j$ với $p^j \mid m$. Vậy số mũ của $p$ trong $N!$ là $\sum_{j \ge 1} \lfloor N/p^j \rfloor$. Do đó số mũ của $p$ trong $\binom{2k}{k}$ là
$$ e_p = \sum_{j \ge 1} \Bigl( \Bigl\lfloor \frac{2k}{p^j} \Bigr\rfloor
   - 2 \Bigl\lfloor \frac{k}{p^j} \Bigr\rfloor \Bigr) . $$
Với mỗi số thực $y$, số $\lfloor 2y \rfloor - 2\lfloor y \rfloor$ là $0$ hoặc $1$. Số hạng của $j$ là $0$ khi $p^j > 2k$. Vậy $e_p$ nhiều nhất là số các $j \ge 1$ với $p^j \le 2k$, và $p^{e_p} \le 2k$.

Do đó $\binom{2k}{k} \le (2k)^{\pi(2k)}$. Theo @prop:central-binomial-bounds, $\binom{2k}{k} \ge \frac{4^k}{2k + 1}$. Với $2k = 2^t$ và $4^k = 2^{2^t}$ ta được
$$ \frac{2^{2^t}}{2^t + 1} \le 2^{t \pi(2^t)} . $$
Ta lấy $\log_2$ của hai vế và dùng $\log_2(2^t + 1) \le t + 1$. Điều này cho $2^t - t - 1 \le t \, \pi(2^t)$.
:::

## Phép kiểm tra

Ta nhắc lại công cụ từ D3, Chương 10. Cho $F$ là một trường, và cho $P \in F[x_1, \dots, x_k]$ là một đa thức khác không có bậc toàn phần $d$. Cho $S \subseteq F$ hữu hạn, và chọn $a_1, \dots, a_k$ độc lập và đều từ $S$. Bổ đề Schwartz-Zippel (@thm:gmx-schwartz-zippel) nói rằng $P(a_1, \dots, a_k) = 0$ với xác suất nhiều nhất $d/|S|$. Với một mạch, ta biết $d \le 2^{s-1}$, nên một tập $S$ có $2^{s+1}$ phần tử cho cận $\frac{1}{4}$. Các giá trị tại những điểm như vậy có thể rất lớn, và một số nguyên tố ngẫu nhiên giữ chúng nhỏ.

Cho $C$ là một mạch cỡ $s$ theo $k \le s$ biến. Đặt
$$ t = 2s + 6, \qquad M = 2^t, \qquad K = 2^{s+1} . $$
Phép kiểm tra dưới đây kiểm tra một số có nguyên tố không bằng thuật toán của Agrawal, Kayal và Saxena [@agrawal2004], mà ta dùng không chứng minh. Thuật toán này là tất định và chạy trong thời gian đa thức theo số bit.

::: algorithm alg:fing-circuit-test (Phép kiểm tra ngẫu nhiên cho một mạch)
1. chọn $a_1, \dots, a_k$ độc lập và đều từ $\{1, \dots, K\}$
2. lặp lại nhiều nhất $4t$ lần: chọn $q$ đều từ $\{1, \dots, M\}$; dừng nếu $q$ là một số nguyên tố với $q > K$
3. nếu không tìm được $q$ nào như vậy, cho đầu ra “bằng không” và dừng
4. tính các giá trị của $g_1, \dots, g_s$ tại $(a_1, \dots, a_k)$ theo môđun $q$, lần lượt từng cổng một
5. cho đầu ra “khác không” nếu giá trị của $g_s$ khác $0$ theo môđun $q$, và “bằng không” nếu không
:::

Mỗi số trong phép kiểm tra có nhiều nhất $t + 1 = 2s + 7$ bit. Dòng 2 chạy phép thử nguyên tố nhiều nhất $4t$ lần, và dòng 4 thực hiện $s$ phép toán theo môđun $q$. Vậy phép kiểm tra chạy trong thời gian đa thức theo $s$.

::: proposition prop:fing-circuit-test (Một phép kiểm tra ngẫu nhiên cho mạch) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Cho $C$ là một mạch số học cỡ $s \ge 1$. Nếu $C$ tính đa thức không thì @alg:fing-circuit-test cho đầu ra “bằng không”. Nếu $C$ tính một đa thức khác không thì nó cho đầu ra “khác không” với xác suất lớn hơn $\frac{1}{2}$.
:::

::: proof
Đặt $c = C(a_1, \dots, a_k)$, một số nguyên. Giá trị của $g_s$ theo môđun $q$ là $c \bmod q$.

Nếu $C$ tính đa thức không thì $c = 0$. Vậy phép kiểm tra cho đầu ra “bằng không” ở dòng 3 hoặc ở dòng 5.

Cho $C$ tính một đa thức khác không $P$. Phép kiểm tra chỉ sai trong một trong ba biến cố.

$E_1$: dòng 2 không tìm được số nguyên tố nào. Mỗi lần thử cho một số nguyên tố trong $(K, M]$ với xác suất $(\pi(M) - \pi(K))/M$. Theo @lem:fing-many-primes, $\pi(M) - \pi(K) \ge \frac{M - t - 1}{t} - K$. Ta chứng minh rằng số này ít nhất là $\frac{M}{2t}$, tức là $M \ge 2tK + 2(t + 1)$. Vì $K \ge 4$, ta có $2(t + 1) \le tK$, nên chỉ cần $3tK \le M$. Điều này có nghĩa là $3(2s + 6) 2^{s+1} \le 2^{2s+6}$, tức là $3(s + 3) \le 2^{s+4}$, đúng với mọi $s \ge 0$. Vậy mỗi lần thử thất bại với xác suất nhiều nhất $1 - \frac{1}{2t}$. Các lần thử độc lập, và $1 - y \le e^{-y}$, nên
$$ \mathbb{P}(E_1) \le \Bigl(1 - \frac{1}{2t}\Bigr)^{4t}
    \le e^{-2} < 0.136 . $$

$E_2$: $c = 0$. Bậc của $P$ nhiều nhất là $2^{s-1}$, nên @thm:gmx-schwartz-zippel trên $\mathbb{Q}$ với $S = \{1, \dots, K\}$ cho $\mathbb{P}(E_2) \le 2^{s-1}/2^{s+1} = \frac{1}{4}$.

$E_3$: $c \ne 0$, dòng 2 tìm được $q$, và $q$ là ước của $c$. Cố định $a$ với $c \ne 0$. Theo cận 2 ở trên, $|c| \le K^{2^{s-1}}$. Gọi $r$ là số các số nguyên tố khác nhau lớn hơn $K$ là ước của $c$. Nếu $r \ge 1$ thì tích của chúng lớn hơn $K^r$ và là ước của $c$, nên $K^r < |c|$. Trong cả hai trường hợp, $r < 2^{s-1}$. Lần thử thành công đầu tiên cho một số nguyên tố phân phối đều trên các số nguyên tố trong $(K, M]$, và các lần thử không phụ thuộc vào $a$. Vậy
$$ \mathbb{P}(E_3) \le \frac{2^{s-1}}{\pi(M) - \pi(K)}
    \le \frac{2^{s-1} \cdot 2t}{2^{2s+6}}
    = \frac{s + 3}{2^{s+5}} \le \frac{1}{16} . $$

Bước cuối dùng $s + 3 \le 2^{s+1}$. Theo cận hợp (@thm:union-bound), phép kiểm tra sai với xác suất nhiều nhất $0.136 + 0.25 + 0.0625 < 0.45$.
:::

Như trong phép kiểm tra Freivalds, sai số là một phía: câu trả lời “khác không” cho thấy một điểm và một số nguyên tố mà tại đó $P$ khác $0$. Theo ngôn ngữ của D14 Độ phức tạp tính toán, Chương 5, bài toán này thuộc lớp coRP. Nếu $j$ lần chạy độc lập đều nói “bằng không” thì sai số dưới $0.45^j$.

```go file=examples/D15/fingerprint/fingerprint.go region=circuit
// EvalMod returns the values of all gates of the circuit at the point x, modulo p. The last gate is the output.
func EvalMod(c []Gate, x []int64, p int64) []int64 {
    v := make([]int64, len(c))
    for k, g := range c {
        switch g.Op {
        case 'x':
            v[k] = ((x[g.Var] % p) + p) % p
        case 'c':
            v[k] = ((g.Const % p) + p) % p
        case '+':
            v[k] = (v[g.L] + v[g.R]) % p
        case '-':
            v[k] = (v[g.L] - v[g.R] + p) % p
        case '*':
            v[k] = v[g.L] * v[g.R] % p
        }
    }
    return v
}
```

::: pitfall pit:fing-small-field (Một trường quá nhỏ)
@thm:gmx-schwartz-zippel cần một tập $S$ lớn hơn bậc. Một mạch cỡ $s$ có thể có bậc $2^{s-1}$. Vậy một trường nhỏ cố định như $\mathbb{F}_{11}$ không dùng được: mạch $x, x^2, x^4, x^8, x^{10}, x^{11}, x^{11} - x$ có $7$ cổng, và giá trị của nó là $0$ tại mọi điểm của $\mathbb{F}_{11}$. Vì thế phép kiểm tra lấy các số của nó từ $\{1, \dots, 2^{s+1}\}$ và số nguyên tố của nó từ khoảng $2^{2s+6}$ số.
:::

::: example ex:fing-circuit-run (Phép kiểm tra trên mạch của ô Lỗi hay gặp)
Mạch của @pit:fing-small-field tính $P = x^{11} - x$, không phải là đa thức không trên $\mathbb{Q}$. Cỡ của nó là $s = 7$, nên $t = 20$, $M = 2^{20}$ và $K = 2^8 = 256$.

Giả sử dòng 1 cho $a = 2$ và dòng 2 cho số nguyên tố $q = 1009$. Dòng 4 tính các cổng theo môđun $1009$: $2, 4, 16, 256$, rồi $256 \cdot 4 = 1024 \equiv 15$, rồi $15 \cdot 2 = 30$, và cuối cùng $30 - 2 = 28$. Vậy phép kiểm tra cho đầu ra “khác không”. Để kiểm tra lại, $2^{11} - 2 = 2046 = 2 \cdot 1009 + 28$.

Bây giờ ta chặn ba biến cố của chứng minh cho mạch này. Có $\pi(2^{20}) - \pi(256) = 82025 - 54 = 81971$ số nguyên tố trong $(256, 2^{20}]$, mà chúng tôi đã đếm bằng một sàng. Vậy một lần thử ở dòng 2 tìm được một số nguyên tố với xác suất khoảng $0.078$, và cả $80$ lần thử thất bại với xác suất khoảng $0.0015$. Giá trị $a^{11} - a$ bằng $0$ với $a \in \{1, \dots, 256\}$ chỉ tại $a = 1$, nên $\mathbb{P}(E_2) = \frac{1}{256}$. Với $a \ge 2$ ta có $0 < a^{11} - a < 256^{11}$, nên nhiều nhất $10$ số nguyên tố lớn hơn $256$ là ước của nó, và $\mathbb{P}(E_3) \le 10/81971 < 1.3 \cdot 10^{-4}$. Các cận của chứng minh, $0.136$, $\frac{1}{4}$ và $\frac{1}{16}$, đúng với mọi mạch cỡ $7$, và mạch này còn xa trường hợp xấu nhất.
:::

::: check chk:fing-pit

1. Một mạch cần bao nhiêu cổng cho $(x + y)^{1024}$ bằng phép bình phương liên tiếp? So sánh bậc với cận $2^{s-1}$.
2. Với một mạch cỡ $s = 10$, cho biết $t$, $K$ và số lần thử ở dòng 2 của @alg:fing-circuit-test.
3. Phép kiểm tra nói “khác không”. Câu trả lời này có thể sai không?
:::
