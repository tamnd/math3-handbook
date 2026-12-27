---
title: "Tập này lớn đến đâu?"
source: content/D14-computational-complexity/10-interactive-proofs/05-ipsp-set-size.md
source_hash: "71cc5b19"
translator: agent
reviewed_by: ""
---

## Một bên chứng minh muốn có một tập lớn

Bạn không thể đếm các hạt cát trong một chiếc hộp. Nhưng bạn có thể đánh dấu một phần ngẫu nhiên của hộp và yêu cầu người chủ đưa ra một hạt trong phần này. Nếu có ít hạt cát, người chủ thường không làm được.

Ở đây các phương trình ngẫu nhiên cho ta phần ngẫu nhiên đó. Cho $S \subseteq \{0, 1\}^m$ là một tập mà mỗi phần tử có một chứng chỉ cho việc thuộc tập. Bên chứng minh khẳng định $|S| \geq K$. Ta muốn bác bỏ nếu thật ra $|S| \leq \frac K2$. Giữa hai số này không có hứa hẹn gì. Arthur chọn $k$ phương trình ngẫu nhiên $a \cdot y = b$ theo môđun $2$ (@sec:shrp-unique), và Merlin phải gửi một từ $y \in S$ thỏa mãn mọi phương trình, cùng với chứng chỉ của từ đó. Các bit $a \cdot y + b$ tạo thành một ánh xạ afin ngẫu nhiên từ $\{0, 1\}^m$ tới $\{0, 1\}^k$, và ảnh của $y$ phải là $0$. Trong @fig:ipsp-hash, ánh xạ ném các từ của $S$ vào $2^k$ ô, và ta hỏi về một ô cố định.

::: figure fig:ipsp-hash {fig=d14-ipsp-hash width=0.95}
Các tập của @ex:ipsp-four-words dưới cùng ba phương trình ngẫu nhiên. Các từ rơi vào $2^3 = 8$ ô. Tập lớn trúng ô có khung đậm còn tập nhỏ thì không.
:::

::: lemma lem:ipsp-one-run (Một lần chạy) {lean="none: một tổng theo các cặp từ; Mathlib chưa có mệnh đề như vậy"}
Cho $K \geq 1$ là một số nguyên, cho $k \geq 1$ với $2^{k-2} < K \leq 2^{k-1}$, và đặt $p = K / 2^k$, nên $\frac14 < p \leq \frac12$. Cho $S \subseteq \{0, 1\}^m$, và cho $k$ phương trình ngẫu nhiên độc lập.

1. Nếu $|S| \geq K$, thì xác suất để có một từ của $S$ thỏa mãn mọi phương trình ít nhất là $\frac34 p$.
2. Nếu $|S| \leq \frac K2$, thì xác suất này nhiều nhất là $\frac12 p$.
:::

::: proof
Theo @lem:shrp-survivor, một từ thỏa mãn mọi phương trình với xác suất $2^{-k}$, và hai từ khác nhau cùng thỏa mãn mọi phương trình với xác suất $2^{-2k}$.

*Phần 2.* Cận hợp cho ta nhiều nhất $|S| \, 2^{-k} \leq \frac p2$.

*Phần 1.* Lấy $K$ phần tử của $S$. Xác suất để có ít nhất một phần tử trong số đó là nghiệm ít nhất bằng tổng của $K$ xác suất trừ đi tổng theo mọi cặp. Hiệu này là
$$ \frac{K}{2^k} - \frac{K(K-1)}{2} \cdot \frac{1}{2^{2k}} \geq p - \frac{p^2}{2} = p \Bigl( 1 - \frac p2 \Bigr) \geq \frac34 p . $$
:::

::: example ex:ipsp-four-words (Bốn từ so với hai từ)
Cho $m = 3$ và $K = 4$. Khi đó $k = 3$ và $p = \frac12$. Vậy một tập có ít nhất bốn từ cho một nghiệm với xác suất ít nhất là $\frac38$, còn một tập có nhiều nhất hai từ cho một nghiệm với xác suất nhiều nhất là $\frac14$.

Có $2^{12} = 4096$ danh sách gồm ba phương trình cho các từ có ba bit. Tập $\{000, 001, 010, 100\}$ có nghiệm với $1695$ danh sách trong số đó, tức là một tỉ lệ $0.413\ldots$. Tập $\{000, 001\}$ có nghiệm với $960$ danh sách, tức là một tỉ lệ $\frac{15}{64} = 0.234\ldots$.
:::

## Giao thức

::: theorem thm:ipsp-set-lower-bound (Goldwasser, Sipser) {lean="none: một mệnh đề về các trò chơi có đồng xu"}
Cho $m$ là một đa thức, và cho $D \in \mathrm{P}$. Với một đầu vào $x$ có độ dài $n$, gọi $S_x$ là tập tất cả các $y \in \{0, 1\}^{m(n)}$ mà có một $c \in \{0, 1\}^{m(n)}$ với $\langle x, yc \rangle \in D$. Cho $K_x \geq 1$ là một số nguyên tính được từ $x$ trong thời gian đa thức. Có một giao thức theo thứ tự AM cho kết quả đúng với xác suất ít nhất là $\frac23$ trong cả hai trường hợp:

1. nếu $|S_x| \geq K_x$, thì Merlin tốt nhất làm cho Arthur chấp nhận;
2. nếu $|S_x| \leq \frac12 K_x$, thì Arthur bác bỏ, dù Merlin gửi gì.
:::

Đây là [[set-lower-bound-protocol|**giao thức cận dưới cho số phần tử**]] của S. Goldwasser và M. Sipser [@goldwassersipser1986].

::: proof
Arthur tính $k$ từ $K_x$ và gửi các đồng xu cho $t = 600$ danh sách độc lập, mỗi danh sách gồm $k$ phương trình. Với mỗi danh sách, Merlin gửi một cặp $(y, c)$. Arthur đếm các *lần trúng*, tức là các danh sách mà $\langle x, yc \rangle \in D$ và $y$ thỏa mãn mọi phương trình. Arthur chấp nhận nếu tỉ lệ các lần trúng ít nhất là $\frac58 p$.

Với Merlin tốt nhất, các lần trúng là các biến cố độc lập, mỗi danh sách một biến cố. Theo @lem:ipsp-one-run, mỗi biến cố có xác suất ít nhất là $\frac34 p$ trong trường hợp 1 và nhiều nhất là $\frac12 p$ trong trường hợp 2. Khoảng cách tới $\frac58 p$ là $\frac18 p > \frac{1}{32}$. Theo @thm:hoeffding, sai số nhiều nhất là
$$ e^{-2t / 1024} = e^{-1200/1024} = 0.309\ldots < \frac13 . $$
Các số $k$ và $t$ và mọi từ đều có độ dài đa thức.
:::

Chứng minh này tương đối hóa được: với $D \in \mathrm{P}^A$ không có gì thay đổi.

Chương trình dưới đây chạy một giao thức với một tập được cho dưới dạng danh sách. Một từ $y$ là một số có các bit là các chữ cái của từ đó. Một `Equation` có mặt nạ `A` cho $a$ và bit `B` cho $b$, và `bits.OnesCount64(e.A&y)%2` là $a \cdot y$. Đối số `rng` là nguồn của các đồng xu. Hàm `Hits` là một lần chạy, và hàm này thay cho Merlin tốt nhất. Hàm `AtLeast` tìm $k$ và so sánh tỉ lệ các lần trúng với $\frac58 \cdot K / 2^k$, viết bằng các số nguyên.

```go file=examples/D14/interactive/setsize.go region=setsize
// Equation says that the bits of A.y have the sum B modulo 2.
type Equation struct{ A, B uint64 }

// Hits draws k random equations for words of m bits, and tells if some word of the set solves all of
// them. Then the prover can send this word.
func Hits(set []uint64, m, k int, rng *rand.Rand) bool {
    eq := make([]Equation, k)
    for i := range eq {
        eq[i] = Equation{rng.Uint64N(1 << m), rng.Uint64N(2)}
    }
    for _, y := range set {
        good := true
        for _, e := range eq {
            good = good && uint64(bits.OnesCount64(e.A&y)%2) == e.B
        }
        if good {
            return true
        }
    }
    return false
}

// AtLeast is the set lower bound protocol with t runs. It accepts most of the time if the set has at
// least K >= 1 elements, and it rejects most of the time if the set has at most K/2 elements.
func AtLeast(set []uint64, m, K, t int, rng *rand.Rand) bool {
    k := 1
    for 1<<(k-1) < K { // now 2^(k-2) < K <= 2^(k-1)
        k++
    }
    hits := 0
    for range t {
        if Hits(set, m, k, rng) {
            hits++
        }
    }
    return 8*hits<<k >= 5*K*t // the fraction of the hits is at least 5/8 of K / 2^k
}
```

Nếu tỉ số giữa hai kích thước nhỏ hơn $2$, hãy dùng tập $S^s$ gồm mọi danh sách có $s$ phần tử của $S$. Từ $|S| \geq K$ so với $|S| \leq \frac{K}{1 + \varepsilon}$, ta được $K^s$ so với nhiều nhất $K^s / (1 + \varepsilon)^s$, và $(1 + \varepsilon)^s \geq 2$ với $s \geq 1 / \varepsilon$. Mọi thứ vẫn là đa thức chừng nào $\frac1\varepsilon$ còn bị chặn bởi một đa thức theo $n$.

## Đếm các bản sao cùng với các phép đối xứng của chúng

Xét mọi đồ thị $H$ trên $\{1, \dots, n\}$ đẳng cấu với $G_0$ hoặc với $G_1$. Nếu $G_0 \not\cong G_1$, thì có hai họ bản sao như vậy, còn trong trường hợp kia thì có một họ. Nhưng số phần tử của các họ này phụ thuộc vào các phép đối xứng: đường đi có $12$ bản sao còn hình sao có $4$ bản sao. Vì vậy ta đếm mỗi bản sao cùng với các phép đối xứng của bản sao đó.

::: corollary cor:ipsp-gni-am (GNI với đồng xu công khai) {lean="none: Mathlib chưa có các lớp như vậy"}
Ta có $\mathrm{GNI} \in \mathrm{AM}$.
:::

::: proof
Arthur bác bỏ một từ không phải là một cặp đồ thị. Nếu hai đồ thị có số đỉnh khác nhau, Arthur chấp nhận. Nếu không, gọi $S$ là tập tất cả các cặp $(H, \sigma)$, trong đó $H$ là một đồ thị trên $\{1, \dots, n\}$ với $H \cong G_0$ hoặc $H \cong G_1$, và $\sigma$ là một phép đối xứng của $H$, tức là $\sigma(H) = H$.

Cố định một đồ thị $G$ có $s$ phép đối xứng. Hai hoán vị $\pi$ và $\rho$ cho cùng một bản sao $\pi(G) = \rho(G)$ khi và chỉ khi $\rho^{-1} \circ \pi$ là một phép đối xứng của $G$. Vậy $G$ có $\frac{n!}{s}$ bản sao. Mỗi bản sao $\pi(G)$ cũng có $s$ phép đối xứng, cụ thể là $\pi \circ \sigma \circ \pi^{-1}$ với các phép đối xứng $\sigma$ của $G$. Vậy có đúng $n!$ cặp với $H \cong G$, dù $s$ là bao nhiêu.

Từ đó $|S| = 2 \cdot n!$ nếu $G_0 \not\cong G_1$, và $|S| = n!$ nếu $G_0 \cong G_1$. Viết các cặp thành các từ có một độ dài cố định. Một chứng chỉ cho $(H, \sigma) \in S$ là một chỉ số $i$ và một hoán vị $\pi$ với $\pi(G_i) = H$, còn Arthur tự kiểm tra $\sigma(H) = H$. Dùng @thm:ipsp-set-lower-bound với $K = 2 \cdot n!$, một số có $O(n \log n)$ bit với $n \geq 2$.
:::

::: example ex:ipsp-pairs (Lại đường đi và hình sao)
Với đường đi và hình sao, có $12 \cdot 2 = 24$ cặp với một đường đi và $4 \cdot 6 = 24$ cặp với một hình sao, tổng cộng $48$ cặp. Với hai đường đi, có $24$ cặp. Nếu không có các phép đối xứng, các số sẽ là $12 + 4 = 16$ so với $12$. Với $K = 48$, ta có $k = 7$, vì $2^5 < 48 \leq 2^6$, và $p = \frac{48}{128} = \frac38$. Một lần chạy cho một lần trúng với xác suất ít nhất là $\frac{9}{32}$ so với nhiều nhất là $\frac{3}{16}$.
:::

Goldwasser và Sipser dùng cận dưới này cho một kết quả lớn hơn nhiều: mỗi chứng minh tương tác có thể được biến thành một chứng minh tương tác với đồng xu công khai và với số vòng gần bằng số vòng ban đầu [@goldwassersipser1986]. Ta không chứng minh điều này.

## Bài toán đẳng cấu đồ thị có phải là NP-đầy đủ không?

::: theorem thm:ipsp-gi-not-complete (Boppana, Håstad, Zachos) {lean="none: Mathlib chưa có các lớp như vậy và chưa có hệ phân cấp đa thức"}
Nếu $\mathrm{GI}$ là $\mathrm{NP}$-đầy đủ, thì $\mathrm{PH} = \Sigma_2^p$.
:::

::: proof
*Thứ nhất, coNP là tập con của AM.* Giả sử $\mathrm{GI}$ là $\mathrm{NP}$-đầy đủ, và cho $B \in \mathrm{coNP}$. Khi đó có một hàm $f$, tính được trong thời gian đa thức, sao cho $w \in B$ khi và chỉ khi $f(w) \notin \mathrm{GI}$. Arthur tính $f(w)$. Nếu đó không phải là một cặp đồ thị, Arthur chấp nhận. Nếu không, giao thức của @cor:ipsp-gni-am chạy cho cặp $f(w)$. Mọi thông điệp được viết thêm cho đủ một độ dài chỉ phụ thuộc vào $|w|$. Vậy $B \in \mathrm{AM}$.

*Tiếp theo, $\Sigma_2^p$ là tập con của AM.* Cho $A \in \Sigma_2^p$. Theo @def:phie-hierarchy, có một đa thức $q$ và một tập $B \in \mathrm{coNP}$ sao cho $x \in A$ khi và chỉ khi có một $y \in \{0, 1\}^{q(|x|)}$ với $\langle x, y \rangle \in B$. Merlin gửi $y$, rồi Arthur và Merlin chơi giao thức cho $\langle x, y \rangle \in B$. Với $x \in A$, từ $y$ đúng dẫn đến chấp nhận với xác suất ít nhất là $\frac23$. Với $x \notin A$, mỗi $y$ có xác suất nhiều nhất là $\frac13$. Thứ tự là MAM, với ba thông điệp. Theo @thm:ipsp-babai-moran, $A \in \mathrm{AM}$.

*Sự sụp đổ.* Theo @thm:ipsp-am-pi-two, $\Sigma_2^p \subseteq \mathrm{AM} \subseteq \Pi_2^p$. Theo @thm:phie-collapse với $k = 2$, $\mathrm{PH} = \Sigma_2^p$.
:::

Bước thứ hai và bước thứ ba chỉ dùng $\mathrm{coNP} \subseteq \mathrm{AM}$, và R. B. Boppana, J. Håstad và S. Zachos đã chứng minh định lý ở dạng này [@boppanahastadzachos1987]. Cuốn sách này không chứng minh $\mathrm{GI} \in \mathrm{P}$ và cũng không chứng minh điều ngược lại. Năm 2016, Babai công bố một thuật toán cho $\mathrm{GI}$ cần nhiều nhất $2^{(\log n)^{c}}$ bước với một hằng số $c$ và $n$ lớn (@thm:npcr-babai, được phát biểu mà không chứng minh) [@babai2016].

::: check chk:ipsp-set-size
1. Tập $S$ trong chứng minh của @cor:ipsp-gni-am gồm các cặp $(H, \sigma)$. Vì sao Merlin phải chứng minh $H \cong G_0$ hoặc $H \cong G_1$, nhưng không phải chứng minh rằng $\sigma$ là một phép đối xứng?
2. Cho $K = 5$. Tìm $k$ và $p$, và cho biết hai cận của @lem:ipsp-one-run là bao nhiêu.
3. Ở chỗ nào chứng minh của @thm:ipsp-gi-not-complete dùng một giao thức với đồng xu công khai?
:::
