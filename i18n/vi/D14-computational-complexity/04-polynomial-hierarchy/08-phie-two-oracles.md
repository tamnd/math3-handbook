---
title: "Hai lời sấm"
source: content/D14-computational-complexity/04-polynomial-hierarchy/08-phie-two-oracles.md
source_hash: "c83f6984"
translator: agent
reviewed_by: ""
---

Phần lớn các chứng minh của chương này tương đối hóa được: các chứng minh ấy vẫn đúng khi mọi máy có cùng một lời sấm. F5 phát biểu rằng một chứng minh như vậy không thể trả lời câu hỏi $\mathrm{P} = \mathrm{NP}$ (@thm:pnp-baker-gill-solovay).

::: theorem thm:phie-baker-gill-solovay (Baker, Gill và Solovay) {lean="none: Mathlib chưa có các lớp thời gian"}
1. Ta có $\mathrm{P}^{\mathrm{TQBF}} = \mathrm{NP}^{\mathrm{TQBF}} = \mathrm{PSPACE}$.
2. Có một tập quyết định được $B$ với $\mathrm{P}^B \neq \mathrm{NP}^B$.
:::

Một chứng minh tương đối hóa được và trả lời được câu hỏi $\mathrm{P} = \mathrm{NP}$ sẽ cho cùng một câu trả lời với mọi lời sấm, trái với Phần 1 hoặc Phần 2 (@baker1975).

## Một lời sấm mạnh

::: proof (của Phần 1)
*Quan hệ $\mathrm{PSPACE} \subseteq \mathrm{P}^{\mathrm{TQBF}}$.* Cho $L \in \mathrm{PSPACE}$. Theo @thm:spcx-tqbf, có một phép quy dẫn $f$ với $L \leq_p \mathrm{TQBF}$. Một máy Turing tính $f(x)$ trên băng câu hỏi, đặt câu hỏi này, và chấp nhận sau trạng thái $q_{\mathrm{yes}}$.

*Quan hệ $\mathrm{NP}^{\mathrm{TQBF}} \subseteq \mathrm{PSPACE}$.* Chỉ cần quan hệ này là đủ, vì $\mathrm{P}^{\mathrm{TQBF}} \subseteq \mathrm{NP}^{\mathrm{TQBF}}$. Giả sử $N$ quyết định $L$ với lời sấm $\mathrm{TQBF}$ trong thời gian $p(n)$. Một máy tất định xét lần lượt mọi từ lựa chọn $b \in \{0, 1\}^{p(n)}$, theo thứ tự của một bộ đếm nhị phân, và chạy $N$ với các lựa chọn $b$. Máy viết mỗi câu hỏi $u$ của $N$ lên một băng riêng, với $|u| \leq p(n)$, và quyết định $u \in \mathrm{TQBF}$ có đúng hay không. Theo @thm:spcx-tqbf, việc này chỉ cần không gian $r(|u|)$ với một đa thức $r$. Máy chấp nhận nếu một lần chạy chấp nhận. Mọi lần chạy dùng lại cùng những ô ấy, nên không gian là $O(p(n) + r(p(n)))$, và $L \in \mathrm{PSPACE}$.
:::

## Một lời sấm giấu một từ

Với mỗi tập $B$, đặt $L_B = \{ 1^n : B \text{ chứa một từ có độ dài } n \}$. Một máy không tất định với lời sấm $B$ đoán một từ có độ dài $n$, hỏi từ đó, và chấp nhận sau trạng thái $q_{\mathrm{yes}}$. Vậy $L_B \in \mathrm{NP}^B$ với mọi $B$. Ta dựng $B$ sao cho mỗi máy chạy trong thời gian đa thức trả lời sai về $L_B$ trên một đầu vào.

Ta cần một danh sách các máy có lời sấm và có đồng hồ. Đánh số mọi máy tất định có lời sấm theo mã của chúng, như trong @sec:tihi-machines; bây giờ mỗi mã còn mô tả cả băng câu hỏi và ba trạng thái mới. Đồng hồ của @lem:tihi-clock chạy trên các băng riêng và đếm mọi bước, kể cả bước hỏi. Vì vậy chứng minh của @prop:tihi-clocked-list vẫn dùng được. Có các máy có lời sấm $P_1, P_2, \dots$ và các đa thức $p_1, p_2, \dots$ sao cho $P_j$ với mọi lời sấm $X$ dừng trong vòng $p_j(n)$ bước. Mỗi tập của $\mathrm{P}^X$ được quyết định bởi một máy $P_j$ nào đó với lời sấm $X$.

::: proof (của Phần 2)
*Các giai đoạn.* Đặt $B_0 = \emptyset$ và $n_0 = 0$. Ở giai đoạn $i \geq 1$, chọn $n_i$ nhỏ nhất với
$$ n_i > n_{i-1} , \qquad n_i > p_j(n_j) \ \text{ với mọi } j < i , \qquad p_i(n_i) < 2^{n_i} . $$ {#eq:phie-stage}
Có một số $n_i$ như vậy, vì $2^n$ tăng nhanh hơn mọi đa thức. Chạy $P_i$ trên $1^{n_i}$ với lời sấm $B_{i-1}$. Nếu $P_i$ chấp nhận, đặt $B_i = B_{i-1}$. Nếu $P_i$ bác bỏ, thì $P_i$ đã hỏi ít hơn $2^{n_i}$ câu hỏi. Khi đó gọi $w_i$ là từ nhỏ nhất, theo thứ tự của các số, trong các từ có độ dài $n_i$ mà $P_i$ không hỏi, và đặt $B_i = B_{i-1} \cup \{w_i\}$. Gọi $B$ là hợp của mọi $B_i$.

*Các giai đoạn sau không làm thay đổi các câu trả lời trước.* Lần chạy của $P_i$ trên $1^{n_i}$ chỉ hỏi các từ có độ dài không quá $p_i(n_i)$, và không hỏi $w_i$. Mỗi giai đoạn sau $j > i$ thêm nhiều nhất là một từ, có độ dài $n_j > p_i(n_i)$, theo @eq:phie-stage. Vì vậy mọi câu hỏi của lần chạy này nhận từ $B$ cùng những câu trả lời như từ $B_{i-1}$, và $P_i$ với lời sấm $B$ cho trên $1^{n_i}$ cùng một câu trả lời như ở giai đoạn $i$.

*Mỗi máy đều sai.* Chỉ giai đoạn $i$ thêm một từ có độ dài $n_i$. Nếu $P_i$ chấp nhận $1^{n_i}$, thì $B$ không có từ nào có độ dài $n_i$, nên $1^{n_i} \notin L_B$. Nếu $P_i$ bác bỏ $1^{n_i}$, thì $w_i \in B$, nên $1^{n_i} \in L_B$. Trong cả hai trường hợp, $P_i$ với lời sấm $B$ không quyết định $L_B$. Vậy $L_B \notin \mathrm{P}^B$, vì mỗi tập của $\mathrm{P}^B$ được quyết định bởi một máy $P_i$ nào đó.

*Tập $B$ quyết định được.* Để quyết định xem $w \in B$ có đúng không, ta chạy các giai đoạn cho đến khi $n_i \geq |w|$; mỗi giai đoạn là một phép tính hữu hạn, vì các đa thức $p_j$ và các mã của $P_j$ được tính từ $j$.
:::

::: example ex:phie-stages (Những giai đoạn đầu)
Ta lấy ba máy nhỏ có lời sấm thay cho $P_1, P_2, P_3$, mỗi máy có cận thời gian của mình:

1. Máy $P_1$ hỏi $0^n$ và chấp nhận nếu câu trả lời là “có”; ở đây $p_1(n) = 2n$.
2. Máy $P_2$ hỏi $n$ từ đầu tiên có độ dài $n$ và chấp nhận nếu có một câu trả lời là “có”; ở đây $p_2(n) = 2n^2$.
3. Máy $P_3$ hỏi $2n$ từ đầu tiên có độ dài $n$ và chấp nhận nếu số câu trả lời “có” là số chẵn; ở đây $p_3(n) = 4n^2$.

Giai đoạn 1 cần $2n < 2^n$, và điều kiện này đúng lần đầu với $n_1 = 3$. Máy $P_1$ hỏi $000$, nhận câu trả lời “không”, và bác bỏ. Từ nhỏ nhất có độ dài $3$ mà $P_1$ không hỏi là $001$, nên $B_1 = \{001\}$. Giai đoạn 2 cần $n > p_1(3) = 6$ và $2n^2 < 2^n$, nên $n_2 = 7$, và ở đây $98 < 128$. Máy $P_2$ hỏi lần lượt các từ, đi từ $0000000$ đến $0000110$, lần nào cũng nhận câu trả lời “không”, và bác bỏ. Vậy $w_2 = 0000111$ và $B_2 = \{001, 0000111\}$. Giai đoạn 3 cần $n > p_2(7) = 98$, nên $n_3 = 99$. Máy $P_3$ nhận $0$ câu trả lời “có” và chấp nhận, nên $B_3 = B_2$. Mỗi máy đều sai trên đầu vào của mình (@fig:phie-separation).
:::

::: figure fig:phie-separation {fig=d14-phie-separation width=0.95}
Ba giai đoạn đầu cho các máy của @ex:phie-stages, trên một trục độ dài theo thang lôgarit. Các câu hỏi của giai đoạn $i$ có độ dài không quá $p_i(n_i)$, tức là lần lượt $6$, $98$ và $39\,204$. Các từ $001$ và $0000111$, ứng với các chấm tô đặc, thuộc $B$.
:::

Chương trình dưới đây chạy các giai đoạn với một danh sách các máy được cho dưới dạng các hàm có kèm một cận. Hàm `below(b, n)` cho biết $b < 2^n$ có đúng không.

```go file=examples/D14/hierarchy/stages.go region=stages
// Stages runs the construction of B against the machines ms. It returns the lengths n_i and
// the set B, with words written as strings of 0 and 1.
func Stages(ms []Machine) ([]int, map[string]bool) {
    b := map[string]bool{}
    var lengths []int
    low := 0 // n_i must be larger than low
    for _, m := range ms {
        n := low + 1
        for !below(m.Bound(n), n) {
            n++
        }
        asked := map[string]bool{}
        oracle := func(w string) bool { asked[w] = true; return b[w] }
        if !m.Run(n, oracle) {
            b[leastNotAsked(n, asked)] = true
        }
        lengths = append(lengths, n)
        low = max(n, m.Bound(n))
    }
    return lengths, b
}
```

Một chứng minh tương đối hóa được cũng không thể tách $\Sigma_2^p$ khỏi $\Sigma_1^p$ (@exr:phie-simulation).

::: check chk:phie-two-oracles
1. Trong @ex:phie-stages, $n_2$ bằng bao nhiêu nếu $p_2(n) = 4n^2$?
2. Trong @eq:phie-stage, chỉ cần đòi hỏi $n_i > p_j(n_j)$ với $j = i - 1$ là đủ. Vì sao khi đó điều kiện này đúng với mọi $j < i$, và chứng minh cần điều kiện này ở chỗ nào?
3. Ở giai đoạn 1 của @ex:phie-stages, từ nào được đưa vào $B$ nếu $P_1$ hỏi cả $000$ và $001$ rồi bác bỏ?
:::
