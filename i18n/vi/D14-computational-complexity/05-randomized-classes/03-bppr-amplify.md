---
title: "Sai số nhỏ hơn"
source: content/D14-computational-complexity/05-randomized-classes/03-bppr-amplify.md
source_hash: "3da6c9b4"
translator: agent
reviewed_by: ""
---

Vì sao định nghĩa của $\mathrm{BPP}$ lại dùng số $\frac23$? Không có gì phụ thuộc vào số này. Ta chạy máy nhiều lần và lấy câu trả lời của đa số. Phép [[error-reduction|**giảm sai số**]] này biến một độ lợi nhỏ so với việc tung đồng xu thành gần như chắc chắn.

::: theorem thm:bppr-amplification (Bỏ phiếu theo đa số) {lean="none: Mathlib chưa có các lớp định nghĩa bằng đồng xu; @exr:bppr-lean phát biểu cận cho việc bỏ phiếu"}
Cho $c, d \geq 1$ là các số nguyên, và cho $M$ là một máy xác suất chạy trong thời gian đa thức. Giả sử với mỗi đầu vào $x$ có độ dài $n \geq 2$, câu trả lời của $M$ về “$x \in A$” sai với xác suất không vượt quá $\frac12 - n^{-c}$. Khi đó có một máy xác suất chạy trong thời gian đa thức và trả lời sai trên mỗi $x$ như vậy với xác suất nhỏ hơn $2^{-n^d}$. Máy này chạy $M$ đúng $n^{2c + d}$ lần.
:::

::: proof
*Máy.* Trên $x$ với $n = |x| \geq 2$, máy chạy $M$ trên $x$ tất cả $k = n^{2c + d}$ lần, mỗi lần với các đồng xu mới, và đếm số lần chấp nhận. Máy chấp nhận nếu có hơn $\frac{k}{2}$ lần chạy chấp nhận, và bác bỏ trong trường hợp còn lại. Một bộ đếm giữ số lần chạy, và một bộ đếm giữ số lần chấp nhận. Thời gian là đa thức theo $n$.

*Sai số.* Đặt $X_i = 1$ nếu lần chạy thứ $i$ cho câu trả lời sai, và $X_i = 0$ trong trường hợp còn lại. Đặt $S = X_1 + \dots + X_k$. Nếu máy trả lời sai, thì $S \geq \frac{k}{2}$, kể cả khi hòa phiếu. Các biến $X_i$ độc lập, và $\mathbb{E}[S] \leq k \bigl( \frac12 - n^{-c} \bigr)$. Vậy $S - \mathbb{E}[S] \geq k n^{-c}$. Theo bất đẳng thức Hoeffding (@thm:hoeffding), với mọi $X_i$ nằm giữa $0$ và $1$,
$$ \Pr[\text{sai}] \leq \exp \Bigl( - \frac{2 (k n^{-c})^2}{k} \Bigr) = \exp \bigl( -2 k n^{-2c} \bigr) = e^{-2 n^d} < 2^{-n^d} . $$
:::

Chỉ có ba từ có độ dài nhỏ hơn $2$, và máy có thể giữ câu trả lời cho các từ này trong một bảng.

Vậy trong định nghĩa của $\mathrm{BPP}$ ta có thể đặt $\frac12 - n^{-c}$ hoặc $2^{-n^d}$ vào chỗ của $\frac13$, và lớp này không thay đổi. Một xác suất sai bằng $2^{-100}$ nhỏ hơn xác suất để một máy tính bị hỏng trong lúc chạy.

::: example ex:bppr-vote (Một trăm lẻ một lần chạy)
Giả sử xác suất sai của một lần chạy đúng bằng $\frac13$. Câu trả lời của đa số trong $101$ lần chạy là sai nếu ít nhất $51$ lần trong số đó sai:
$$ \sum_{i = 51}^{101} \binom{101}{i} \Bigl( \frac13 \Bigr)^i \Bigl( \frac23 \Bigr)^{101 - i} = 0.000272\ldots $$
Bất đẳng thức Hoeffding cho $\exp(-2 \cdot 101 \cdot \frac{1}{36}) = 0.00366$. Cận này lớn hơn giá trị đúng hơn mười lần, nhưng cũng giảm theo hàm mũ (@fig:bppr-majority).
:::

::: figure fig:bppr-majority {fig=d14-bppr-majority width=0.9}
Xác suất sai của một cuộc bỏ phiếu theo đa số với $k$ lần chạy, với $k$ lẻ, nếu mỗi lần chạy sai với xác suất $\frac13$. Trục tung có thang lôgarit. Các chấm là các giá trị chính xác, và đường thẳng là cận Hoeffding $e^{-k/18}$.
:::

Các giá trị chính xác được tính bằng hàm sau, với các phân số của những số nguyên lớn.

```go file=examples/D14/random/random.go region=vote
// VoteError is the exact probability that at least half of k independent runs are
// wrong, if each run is wrong with probability p.
func VoteError(k int, p *big.Rat) *big.Rat {
    q := new(big.Rat).Sub(big.NewRat(1, 1), p)
    sum := new(big.Rat)
    for i := (k + 1) / 2; i <= k; i++ {
        term := new(big.Rat).SetInt(new(big.Int).Binomial(int64(k), int64(i)))
        term.Mul(term, power(p, i))
        sum.Add(sum, term.Mul(term, power(q, k-i)))
    }
    return sum
}
```

Với $\mathrm{RP}$ không cần bỏ phiếu. Chạy $M$ tất cả $k$ lần và chấp nhận nếu ít nhất một lần chạy chấp nhận. Xác suất để một từ thuộc tập bị bỏ sót không vượt quá $2^{-k}$, và một từ không thuộc tập thì không bao giờ được chấp nhận. Cùng quy tắc này cho thấy rằng trong định nghĩa của $\mathrm{RP}$ ta có thể đặt $n^{-c}$ vào chỗ của $\frac12$ (@exr:bppr-weak-rp).

Với $\mathrm{PP}$ phương pháp này không dùng được. Trong lớp này, độ lợi có thể là $2^{-p(n)}$ với một đa thức $p$, và cuộc bỏ phiếu sẽ cần khoảng $2^{2 p(n)}$ lần chạy.

## Một lời hứa

Một máy cho $\mathrm{NP}$ không cần tính chất đặc biệt nào: *mỗi* máy không tất định có đồng hồ đều quyết định một tập nào đó trong $\mathrm{NP}$. Vì vậy các từ $\langle N, x, 1^t \rangle$ sao cho $N$ chấp nhận $x$ trong vòng $t$ bước tạo thành một tập $\mathrm{NP}$-đầy đủ. Với $\mathrm{BPP}$, cách làm này không còn đúng. Nếu một máy chấp nhận một đầu vào nào đó với xác suất $\frac12$, thì máy đó không phải là máy cho bất kỳ tập nào của $\mathrm{BPP}$. Khoảng cách giữa $\frac13$ và $\frac23$ là một lời hứa về máy trên mọi đầu vào, và từ bảng chuyển của máy ta không thấy được lời hứa có được giữ hay không. Có một khái niệm riêng cho những câu hỏi thuộc loại này.

::: definition def:bppr-promise (Bài toán có hứa hẹn) {lean="none: Mathlib chưa có những lớp như vậy"}
Một [[promise-problem|**bài toán có hứa hẹn**]] là một cặp $(Y, N)$ gồm hai tập từ rời nhau. Một máy *giải* bài toán này nếu máy chấp nhận các từ trong $Y$ và bác bỏ các từ trong $N$. Trên mọi từ khác, máy có thể làm bất cứ điều gì. Bài toán $(Y, N)$ thuộc $\mathrm{prBPP}$ nếu có một máy xác suất chạy trong thời gian đa thức, chấp nhận mỗi từ $x \in Y$ với xác suất ít nhất là $\frac23$ và mỗi từ $x \in N$ với xác suất không vượt quá $\frac13$. Một *phép quy dẫn* từ $(Y, N)$ về $(Y', N')$ là một hàm $f$ tính được trong thời gian đa thức, với $f(Y) \subseteq Y'$ và $f(N) \subseteq N'$.
:::

Một tập $A$ là bài toán có hứa hẹn $(A, \overline{A})$, trong đó lời hứa là rỗng. Bây giờ cách dựng thông thường dùng được.

::: proposition prop:bppr-promise-complete (Một bài toán đầy đủ có hứa hẹn) {lean="none: Mathlib chưa có những lớp như vậy"}
Gọi $Y$ là tập các từ $\langle M, x, 1^t \rangle$ mà máy xác suất $M$ chấp nhận $x$ trong vòng $t$ bước với xác suất ít nhất là $\frac23$, và gọi $N$ là tập được định nghĩa như vậy với “không vượt quá $\frac13$”. Khi đó $(Y, N)$ thuộc $\mathrm{prBPP}$, và mỗi bài toán trong $\mathrm{prBPP}$ có một phép quy dẫn về bài toán này.
:::

Chứng minh là nội dung của @exr:bppr-promise. Có hay không một *tập* đầy đủ cho $\mathrm{BPP}$ đối với $\leq_p$? Nếu $\mathrm{BPP} = \mathrm{P}$ thì có: mỗi tập trong $\mathrm{P}$ khác $\emptyset$ và khác $\{0, 1\}^*$ là đầy đủ. Không có giả thiết này, vào ngày 25 tháng 12 năm 2026 chưa ai biết một tập nào như vậy. Cũng vì lý do đó, chưa ai biết một định lý phân cấp nào cho thời gian của các máy có sai số bị chặn.

::: check chk:bppr-amplify
1. Một lần chạy sai với xác suất không vượt quá $\frac14$. Dùng bất đẳng thức Hoeffding để tìm số lần chạy đủ để xác suất sai của cuộc bỏ phiếu nhỏ hơn $e^{-10}$.
2. Vì sao chứng minh của định lý cần các đồng xu mới cho mỗi lần chạy?
3. Cho $A$ là một tập trong $\mathrm{BPP}$. Các tập $Y$ và $N$ là gì nếu ta xem $A$ là một bài toán có hứa hẹn?
:::
