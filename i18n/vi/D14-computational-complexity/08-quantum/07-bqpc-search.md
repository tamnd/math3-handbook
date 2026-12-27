---
title: "Giới hạn của phép tìm kiếm"
source: content/D14-computational-complexity/08-quantum/07-bqpc-search.md
source_hash: "dbd1c568"
translator: agent
reviewed_by: ""
---

Một máy không tất định tìm ra một chứng chỉ trong số $2^n$ từ. Một mạch lượng tử có cả $2^n$ từ trong một trạng thái. Nó có tìm ra chứng chỉ không? Cho một hàm $f$ trên $N$ vị trí nhận giá trị $1$ tại một vị trí. Ta có thể hỏi $f$, và ta muốn tìm vị trí *được đánh dấu* này.

## Bốn vị trí, một câu hỏi

Sẽ có ích nếu câu trả lời nằm trong dấu. Một *câu hỏi đổi dấu* đến $f : \{0, 1\}^n \to \{0, 1\}$ là cổng $\lvert x \rangle \mapsto (-1)^{f(x)} \lvert x \rangle$. Ta có nó từ một câu hỏi của @def:bqpc-query khi qubit đích ở trạng thái $H \lvert 1 \rangle$:
$$ \lvert x \rangle \tfrac{1}{\sqrt2} \bigl( \lvert 0 \rangle - \lvert 1 \rangle \bigr) \mapsto \lvert x \rangle \tfrac{1}{\sqrt2} \bigl( \lvert f(x) \rangle - \lvert 1 \oplus f(x) \rangle \bigr) = (-1)^{f(x)} \lvert x \rangle \tfrac{1}{\sqrt2} \bigl( \lvert 0 \rangle - \lvert 1 \rangle \bigr) . $$ {#eq:bqpc-sign}
Theo chiều ngược lại, lấy một câu hỏi đổi dấu được điều khiển bởi một qubit $b$, tức là $\lvert x \rangle \lvert b \rangle \mapsto (-1)^{b f(x)} \lvert x \rangle \lvert b \rangle$. Với một cổng Hadamard trên $b$ trước và sau nó, đây là câu hỏi của @def:bqpc-query, vì $HZH = X$ (@exr:bqpc-hadamard).

::: example ex:bqpc-four (Vị trí được đánh dấu trong bốn vị trí)
Cho $N = 4$, với từ được đánh dấu là $11$. Hai cổng Hadamard cho các biên độ $\frac12, \frac12, \frac12, \frac12$. Một câu hỏi đổi dấu đổi chúng thành $\frac12, \frac12, \frac12, -\frac12$. Giá trị trung bình của chúng là $\frac14$. Bây giờ ta phản xạ mỗi biên độ qua giá trị trung bình: $a$ đi tới $2 \cdot \frac14 - a$. Kết quả là $0, 0, 0, 1$. Vậy một phép đo cho thấy $11$ với xác suất $1$, sau một câu hỏi. Một thuật toán cổ điển có thể cần ba câu hỏi.
:::

Phép phản xạ qua giá trị trung bình là một ánh xạ mà ta dựng được. Đặt $\lvert u \rangle = 2^{-n/2} \sum_x \lvert x \rangle$. Giá trị trung bình của các biên độ $a_x$ là $2^{-n/2} \, (\lvert u \rangle \cdot \lvert \psi \rangle)$. Vậy phép phản xạ là $\lvert \psi \rangle \mapsto 2 (\lvert u \rangle \cdot \lvert \psi \rangle) \lvert u \rangle - \lvert \psi \rangle$. Nó giữ nguyên $\lvert u \rangle$ và nhân mọi vectơ trực giao với $\lvert u \rangle$ với $-1$. Ta có nó bằng $H$ trên mỗi qubit, rồi dấu $-1$ cho mọi từ $x \neq 0^n$, và lại $H$ trên mỗi qubit.

*Thuật toán Grover* [@grover1996] bắt đầu với $\lvert u \rangle$ và lặp lại một bước gồm hai cổng: câu hỏi đổi dấu và phép phản xạ qua giá trị trung bình. Cả hai đều là phép phản xạ của mặt phẳng chứa $\lvert u \rangle$ và vectơ cơ sở được đánh dấu, và cùng nhau chúng quay mặt phẳng này một góc cố định (@fig:bqpc-grover).

::: figure fig:bqpc-grover {fig=d14-bqpc-grover width=1}
Bên trái, một bước với $N = 16$ trong mặt phẳng có vectơ được đánh dấu $\lvert w \rangle$ làm trục đứng. Câu hỏi phản xạ $\lvert u \rangle$ qua trục ngang, và cổng thứ hai phản xạ qua đường thẳng của $\lvert u \rangle$. Kết quả là một phép quay góc $2 \theta$. Bên phải, xác suất của vị trí được đánh dấu sau $t$ bước, với $N = 1024$.
:::

Hàm `Sign` nhân với $-1$ các biên độ của những từ mà đối số của nó cho giá trị đúng.

```go file=examples/D14/quantum/grover.go region=grover
// Grover returns the probability of the marked word after t steps of Grover's algorithm for the
// 2^n words of n bits.
func Grover(n, t int, marked uint64) float64 {
    psi := Basis(n, 0)
    all := func() {
        for q := range n {
            psi.Hadamard(q)
        }
    }
    all()
    for range t {
        psi.Sign(func(x uint64) bool { return x == marked }) // the question
        all()
        psi.Sign(func(x uint64) bool { return x != 0 })
        all()
    }
    return psi[marked] * psi[marked]
}
```

Sau $t$ bước, vị trí được đánh dấu có xác suất $\sin^2 ((2t + 1) \theta)$ với $\sin \theta = \frac{1}{\sqrt N}$ (@exr:bqpc-grover). Với $N = 1024$ và $t = 25$, chương trình và công thức cho $0.99946$. Nói chung khoảng $\frac{\pi}{4} \sqrt N$ câu hỏi là đủ. Một phép tìm kiếm cổ điển theo thứ tự ngẫu nhiên cần trung bình khoảng $\frac{N}{2}$ câu hỏi.

## Không thuật toán nào tốt hơn nhiều

::: theorem thm:bqpc-bbbv (Bennett, Bernstein, Brassard và Vazirani) {lean="none: Mathlib chưa có mạch lượng tử"}
Cho $S \subseteq \{0, 1\}^n$ có $N \geq 1$ phần tử. Lấy một mạch hỏi một hàm $\{0, 1\}^n \to \{0, 1\}$ không quá $T$ lần. Giữa các câu hỏi, mạch có thể dùng mọi cổng trực giao không phụ thuộc vào hàm, trên một số qubit thêm tùy ý. Một câu hỏi có thể được điều khiển bởi một qubit khác: khi đó nó chỉ tác động lên các từ có chữ cái $1$ tại qubit này. Gọi $\lvert \varphi \rangle$ là trạng thái cuối cùng với hàm bằng $0$ ở mọi nơi, và với $x \in S$ gọi $\lvert \varphi^x \rangle$ là trạng thái cuối cùng với hàm bằng $1$ chỉ tại $x$.

1. $\displaystyle \sum_{x \in S} \bigl| \lvert \varphi^x \rangle - \lvert \varphi \rangle \bigr|^2 \leq 4 T^2$.
2. Giả sử mạch chấp nhận với xác suất ít nhất là $\frac23$ với mỗi hàm có một dấu $x \in S$, và với xác suất không quá $\frac13$ với hàm không có dấu. Khi đó $T \geq \frac{1}{12} \sqrt N$.
:::

Đây là [[bbbv-theorem|**cận dưới lai cho tìm kiếm lượng tử**]] [@bennett1997a]. Ý tưởng là nhìn vào lần chạy không có dấu và hỏi mỗi câu hỏi nhìn vào vị trí $x$ bao nhiêu. Mọi vị trí dùng chung một vectơ có độ dài $1$ trong mỗi câu hỏi. Vậy có một vị trí mà lần chạy hầu như không nhìn vào, và một dấu tại vị trí này tạo ra ít khác biệt.

::: proof
*Các trọng số.* Gọi $\lvert \varphi_i \rangle$ là trạng thái trước câu hỏi thứ $i$ trong lần chạy không có dấu. Gọi $w_i(x)$ là tổng bình phương các biên độ của nó ứng với các từ cơ sở hỏi $f(x)$ trong câu hỏi này, với chữ cái điều khiển $1$. Các phần ứng với các $x$ khác nhau không có từ chung, nên
$$ \sum_{x \in S} w_i(x) \leq 1 \qquad (1 \leq i \leq T) . $$ {#eq:bqpc-weights}

*Một câu hỏi.* Khi không có dấu, câu hỏi không thay đổi gì. Với dấu $x$, nó chỉ thay đổi phần của vectơ hỏi $f(x)$. Phần này có độ dài $\sqrt{w_i(x)}$ trước và sau câu hỏi. Vậy với $\lvert \varphi_i \rangle$, hai câu trả lời cho các trạng thái có hiệu với độ dài không quá $2 \sqrt{w_i(x)}$.

*Các trạng thái lai.* Với $0 \leq i \leq T$, gọi $\lvert h_i \rangle$ là trạng thái cuối cùng nếu $i$ câu hỏi đầu được trả lời không có dấu, và các câu hỏi sau được trả lời với dấu $x$. Khi đó $\lvert h_0 \rangle = \lvert \varphi^x \rangle$ và $\lvert h_T \rangle = \lvert \varphi \rangle$. Các lần chạy cho $h_{i-1}$ và $h_i$ như nhau cho đến câu hỏi thứ $i$, và cả hai đến câu hỏi đó ở trạng thái $\lvert \varphi_i \rangle$. Sau đó chúng dùng cùng các ánh xạ trực giao, và các ánh xạ này giữ nguyên độ dài của hiệu. Vậy $\lvert h_{i-1} \rangle$ và $\lvert h_i \rangle$ có hiệu với độ dài không quá $2 \sqrt{w_i(x)}$. Theo bất đẳng thức tam giác và bất đẳng thức Cauchy-Schwarz (@thm:orth-cauchy-schwarz),
$$ \bigl| \lvert \varphi^x \rangle - \lvert \varphi \rangle \bigr|^2 \leq \Bigl( \sum_{i=1}^{T} 2 \sqrt{w_i(x)} \Bigr)^2 \leq 4 T \sum_{i=1}^{T} w_i(x) . $$
Tổng theo $x \in S$ và @eq:bqpc-weights cho Phần 1.

*Phần 2.* Theo Phần 1, có một $x \in S$ mà hai trạng thái cuối cùng có hiệu với độ dài không quá $\frac{2T}{\sqrt N}$. Theo @lem:bqpc-errors, các xác suất chấp nhận sai khác nhau không quá $\frac{4T}{\sqrt N}$. Chúng sai khác nhau ít nhất $\frac13$, nên $T \geq \frac{1}{12} \sqrt N$.
:::

Cận này và thuật toán Grover khớp nhau đến một thừa số hằng. Vị trí $x$ được chọn sau mạch. Với một $x$ cố định, có một mạch chỉ hỏi $f(x)$.

Bây giờ lấy $2^n$ từ có độ dài $n$ làm các vị trí. Một mạch chỉ hỏi, và xác định với xác suất ít nhất là $\frac23$ xem có một từ được đánh dấu hay không, cần ít nhất $\frac{1}{12} \, 2^{n/2}$ câu hỏi. Theo nghĩa này, một máy tính lượng tử không thử mọi chứng chỉ cùng một lúc.

## NP và BQP có lời sấm

::: corollary cor:bqpc-np-oracle (NP và BQP có lời sấm) {lean="none: Mathlib chưa có các lớp định nghĩa bằng thời gian và chưa có mạch lượng tử"}
Có một tập quyết định được $A$ với $\mathrm{NP}^A \not\subseteq \mathrm{BQP}^A$. Điều này cũng đúng nếu máy viết ra các mạch được phép hỏi $A$.
:::

::: proof
Ta dùng tập $L_A = \{ 1^n : A \text{ chứa một từ có độ dài } n \}$ của @sec:phie-two-oracles. Nó thuộc $\mathrm{NP}^A$ với mọi $A$. Cho $W_1, W_2, \dots$ là một danh sách các máy tất định có lời sấm và có đồng hồ viết ra các mạch, với các đa thức $p_i$ làm cận thời gian. Đặt $n_0 = 0$ và $A_0 = \emptyset$. Ở giai đoạn $i \geq 1$, chọn $n = n_i$ nhỏ nhất với
$$ n > n_{i-1} , \qquad n > p_j(n_j) \ \text{ với mọi } j < i , \qquad 144 \, p^2 < 2^n - p \ \text{ với } p = p_i(n) . $$
Chạy $W_i$ trên $1^n$ với lời sấm $A_{i-1}$. Nó hỏi không quá $p$ từ. Nếu kết quả không phải là một mạch như trong @def:bqpc-query, đặt $A_i = A_{i-1}$. Nếu là một mạch như vậy, gọi $\varrho$ là xác suất để mạch chấp nhận $1^n$ với lời sấm $A_{i-1}$. Tập $A_{i-1}$ không có từ nào có độ dài $n$.

*Trường hợp $\varrho > \frac13$.* Đặt $A_i = A_{i-1}$.

*Trường hợp $\varrho \leq \frac13$.* Gọi $S$ là tập các từ có độ dài $n$ mà $W_i$ đã không hỏi. Tập này có ít nhất $2^n - p$ phần tử. Mạch có không quá $p$ câu hỏi. Các câu hỏi đến những từ có độ dài khác không phụ thuộc vào việc ta làm bây giờ, nên chúng được tính là các cổng giữa các câu hỏi đến những từ có độ dài $n$. Theo Phần 1 của @thm:bqpc-bbbv và @lem:bqpc-errors, có một $x \in S$ sao cho mạch chấp nhận $1^n$ với lời sấm $A_{i-1} \cup \{x\}$ với xác suất không quá
$$ \varrho + \frac{4 p}{\sqrt{2^n - p}} < \tfrac13 + \tfrac13 = \tfrac23 . $$
Đặt $A_i = A_{i-1} \cup \{x\}$ với $x$ đầu tiên như vậy.

*Kết thúc.* Gọi $A$ là hợp của mọi $A_i$. Các giai đoạn sau chỉ thêm các từ có độ dài lớn hơn $p_i(n_i)$. Cả $W_i$ trên $1^{n_i}$ lẫn mạch của nó đều không hỏi một từ như vậy, vì mỗi qubit của một câu hỏi tốn ít nhất một bước viết. Vậy với lời sấm $A$, máy $W_i$ viết ra cùng một mạch, và mạch chấp nhận $1^{n_i}$ với cùng xác suất như ở giai đoạn $i$. Nếu $1^{n_i} \notin L_A$, xác suất này lớn hơn $\frac13$, và nếu $1^{n_i} \in L_A$, nó nhỏ hơn $\frac23$. Nếu kết quả của $W_i$ ở giai đoạn $i$ không phải là một mạch, thì với lời sấm $A$ cũng vậy, và $W_i$ không quyết định $L_A$. Vậy không $W_i$ nào cho thấy $L_A \in \mathrm{BQP}^A$. Các xác suất là các phân số mà ta tính được chính xác theo @eq:bqpc-pairs, nên mỗi giai đoạn là hữu hạn và $A$ quyết định được.
:::

::: check chk:bqpc-search
1. Cho $N = 4$ và làm bước thứ hai của thuật toán Grover trong @ex:bqpc-four. Bây giờ xác suất của từ được đánh dấu là bao nhiêu?
2. Chứng minh của @thm:bqpc-bbbv dùng việc $x$ được chọn sau mạch ở đâu?
3. Một mạch tìm ra một vị trí được đánh dấu trong số $2^{40}$ vị trí với các xác suất của Phần 2. Nó cần ít nhất bao nhiêu câu hỏi?
:::
