---
title: "Các mã đọc lại được"
source: content/P5-information-theory/05-source-coding/02-srcd-codes.md
source_hash: "415ab1c1"
translator: agent
reviewed_by: ""
---

Các chữ số là $0, 1, \ldots, D - 1$, với $D \ge 2$. Một từ là một danh sách hữu hạn các chữ số. Ta viết hai từ cạnh nhau để chỉ từ dài hơn mà chúng tạo thành, nên $01$ và $1$ cho $011$.

::: definition def:srcd-uniquely-decodable (Mã giải mã được duy nhất) {lean="none: Mathlib có khái niệm này cho một tập từ"}
Một mã cho một bảng chữ cái hữu hạn hoặc đếm được $\mathcal{X}$ gán cho mỗi chữ cái $x$ một từ không rỗng $c(x)$ gồm các chữ số, gọi là từ mã của $x$. Độ dài của $c(x)$ là $\ell_x \ge 1$. Từ mã của một văn bản $x_1 x_2 \ldots x_n$ là $c(x_1) c(x_2) \ldots c(x_n)$. Mã này là một **mã giải mã được duy nhất** nếu hai văn bản khác nhau luôn có các từ mã khác nhau. Các văn bản có thể có độ dài $m, n \ge 1$ bất kỳ, kể cả khi $m \ne n$.
:::

Định nghĩa bao gồm cả các văn bản có một chữ cái. Vậy các chữ cái khác nhau có các từ mã khác nhau, và ta cũng có thể nói “mã $\{0, 10, 11\}$” cho một tập từ. Định nghĩa nói về các văn bản có độ dài khác nhau, vì bên đọc chỉ thấy các chữ số và không biết có bao nhiêu chữ cái. Trong mã C của @sec:srcd-opening, các chữ cái có các từ khác nhau, nhưng $aa$ và $c$ có cùng một từ mã.

Từ $u$ là đoạn đầu, hay tiền tố, của từ $v$ nếu $v = ur$ với một từ $r$ nào đó, trong đó $r$ được phép rỗng. Một mã là mã tiền tố nếu không từ mã nào là đoạn đầu của một từ mã khác. D12 nghiên cứu các mã như vậy với hai chữ số, cũng dưới tên mã tiền tố (@def:grd-prefix-code). Một mã tiền tố luôn giải mã được duy nhất. Trong hai đoạn đầu của cùng một văn bản, đoạn ngắn hơn là đoạn đầu của đoạn dài hơn, nên chỉ có một từ mã là đoạn đầu của văn bản. Bỏ từ mã này đi rồi làm tiếp. Việc đọc cũng không có độ trễ, vì ta nhận ra một từ mã ngay tại chữ số cuối cùng của nó.

Mệnh đề đảo là sai. Mã $\{0, 01, 11\}$ không phải là mã tiền tố, nhưng các từ viết ngược $0$, $10$, $11$ lập thành một mã tiền tố. Vậy ta có thể đọc mỗi văn bản từ cuối về đầu. Nếu đọc từ đầu, ta phải chờ. Sau chữ số 0 có nhiều chữ số 1, và chỉ số lượng các chữ số 1 này cho ta biết văn bản bắt đầu bằng $0$ hay bằng $01$.

## Phép thử của Sardinas và Patterson

Với một mã hữu hạn, có một phép thử. Hãy so sánh hai cách đọc của cùng một văn bản. Ở chỗ bắt đầu, một từ mã dài hơn từ mã kia, và một phần dư của nó thò ra. Từ mã tiếp theo của cách đọc kia phải khớp với phần dư này.

Quy tắc chính xác như sau. Các phần dư đầu tiên là các từ không rỗng $r$ thỏa mãn $c \, r = c'$ với hai từ mã $c$ và $c'$. Từ một phần dư $s$ và một từ mã $c$, ta được một phần dư mới $r$ trong hai trường hợp, với $r$ luôn không rỗng: nếu $s \, r = c$, hoặc nếu $c \, r = s$. Các phần dư của mã là mọi từ mà ta đi tới từ các phần dư đầu tiên sau hữu hạn bước.

::: example ex:srcd-rests (Hai mã nhỏ)
Lấy $\{0, 01, 11\}$. Phần dư đầu tiên duy nhất là 1, từ $0 \cdot 1 = 01$. Phần dư 1 là đoạn đầu của từ mã 11, và điều này lại cho phần dư 1. Không có phần dư nào khác. Không phần dư nào là từ mã.

Lấy $\{0, 01, 10\}$. Phần dư đầu tiên cũng là 1. Phần dư này là đoạn đầu của từ mã 10, và điều này cho phần dư 0. Lần này 0 là một từ mã. Hãy đi ngược lại các bước: văn bản 010 có hai cách đọc $0 \cdot 10$ và $01 \cdot 0$. @fig:srcd-rests cho thấy cả hai trường hợp.
:::

::: figure fig:srcd-rests {fig=p5-srcd-rests panels=2 width=1.0}
Các phần dư của hai mã $\{0, 01, 11\}$ và $\{0, 01, 10\}$. Mũi tên từ một phần dư đến một phần dư mang từ mã thực hiện bước đó. Từ phần dư 0 trong hình bên phải, từ mã 01 dẫn trở lại 1. Trong hình bên trái, phần dư 1 lặp lại mãi mãi. Trong hình bên phải, phần dư 0, có đường viền kép, là một từ mã, nên văn bản 010 có hai cách đọc.
:::

::: theorem thm:srcd-sardinas-patterson (Phép thử của Sardinas và Patterson) {lean="none: chưa có trong Mathlib"}
Cho $C$ là một tập hữu hạn gồm các từ không rỗng. Mã $C$ giải mã được duy nhất khi và chỉ khi không phần dư nào của nó là từ mã. Số phần dư của mã không vượt quá tổng độ dài của các từ mã.
:::

::: proof
Mỗi phần dư là đoạn cuối của một từ mã: điều này đúng với các phần dư đầu tiên, và cả hai loại bước đều giữ tính chất này. Một từ có độ dài $\ell$ có $\ell$ đoạn cuối không rỗng. Từ đó ta được cận cho số phần dư.

*Nếu một phần dư là từ mã, thì có một văn bản với hai cách đọc.* Ta khẳng định rằng với mỗi phần dư $s$, có các từ mã $u_1, \ldots, u_i$ và $v_1, \ldots, v_j$ với $i, j \ge 1$, $u_1 \ne v_1$ và
$$ u_1 \ldots u_i \, s = v_1 \ldots v_j . $$ {#eq:srcd-rest}
Với một phần dư đầu tiên $c \, r = c'$, lấy $u_1 = c$ và $v_1 = c'$, hai từ này khác nhau vì $r$ không rỗng. Bây giờ giả sử @eq:srcd-rest đúng với $s$. Nếu $s \, r = c$, hãy đặt $r$ vào sau cả hai vế: $u_1 \ldots u_i \, c = v_1 \ldots v_j \, r$. Nếu $c \, r = s$, thì $u_1 \ldots u_i \, c \, r = v_1 \ldots v_j$. Trong cả hai trường hợp, phần dư mới $r$ có một đẳng thức cùng dạng, và $u_1$ và $v_1$ vẫn là các từ đầu tiên. Khẳng định được chứng minh. Nếu chính $s$ là một từ mã, thì @eq:srcd-rest cho một văn bản có hai cách đọc khác nhau ở từ đầu tiên. Vậy $C$ không giải mã được duy nhất.

*Hai cách đọc cho một phần dư như vậy.* Giả sử một văn bản nào đó có hai cách đọc khác nhau. Bỏ đi các từ mã giống nhau ở đầu. Một cách đọc không thể kết thúc trước cách đọc kia, vì các từ mã không rỗng. Vậy ta được một văn bản có hai cách đọc với các từ đầu tiên khác nhau. Trong tất cả các văn bản như vậy, lấy $t$ là một văn bản ngắn nhất. Đánh dấu trong $t$ các vị trí mà ở đó một từ mã của một trong hai cách đọc kết thúc. Cả hai cách đọc đều kết thúc ở cuối của $t$. Không có vị trí nào trước đó mà cả hai cách đọc cùng có dấu, vì khi ấy phần của $t$ cho đến vị trí này sẽ là một văn bản ngắn hơn cùng loại.

Gọi $m_1 < m_2 < \cdots < m_N$ là các vị trí được đánh dấu, trong đó $m_N$ là cuối của $t$. Với $k < N$, dấu $m_k$ thuộc về một cách đọc. Trong cách đọc kia, một từ mã đi qua vị trí $m_k$. Gọi $f_k > m_k$ là chỗ kết thúc của từ mã này, và gọi $s_k$ là phần của $t$ từ $m_k$ đến $f_k$. Ta chỉ ra rằng mỗi $s_k$ là một phần dư, và $s_{N-1}$ là một từ mã.

Với $k = 1$, cả hai từ mã đều bắt đầu ở đầu của $t$. Từ ngắn hơn kết thúc tại $m_1$ và từ dài hơn kết thúc tại $f_1$, nên $s_1$ là một phần dư đầu tiên. Với bước quy nạp, gọi $c$ là từ mã bắt đầu tại $m_k$, trong cách đọc có dấu này, và gọi $g$ là chỗ kết thúc của $c$. Khi đó $m_{k+1}$ là số nhỏ hơn trong hai số $g$ và $f_k$.

- Nếu $g < f_k$, thì $s_k = c \, r$, trong đó $r$ là phần từ $g$ đến $f_k$. Vậy $r = s_{k+1}$ là một phần dư.
- Nếu $g > f_k$, thì $c = s_k \, r$, trong đó $r$ là phần từ $f_k$ đến $g$. Ta lại có $r = s_{k+1}$ là một phần dư.
- Nếu $g = f_k$, thì cả hai cách đọc đều có dấu tại vị trí này, nên đây là cuối của $t$. Khi đó $k = N - 1$ và $s_k = c$.

Trường hợp thứ ba xảy ra ở cuối, và khi ấy phần dư $s_{N-1}$ là một từ mã.
:::

Đây là **phép thử Sardinas-Patterson**. Phép thử này kết thúc, vì chỉ có hữu hạn phần dư. Chương trình theo đúng quy tắc, từng dòng một. Các vòng lặp đầu tiên xét $\lvert C \rvert^2$ cặp từ mã, và vòng lặp chính xét mỗi cặp gồm một phần dư và một từ mã đúng một lần.

```go file=examples/P5/coding/coding.go region=rests
// Rests returns the rests of the code in the order in which they are found,
// and true if no rest is a code word, so if the code is uniquely decodable.
func Rests(code []string) (rests []string, ok bool) {
    add := func(long, short string) { // the rest of long after short
        r, found := strings.CutPrefix(long, short)
        if found && r != "" && !slices.Contains(rests, r) {
            rests = append(rests, r)
        }
    }
    for _, c := range code {
        for _, d := range code {
            add(d, c)
        }
    }
    for i := 0; i < len(rests); i++ { // the list grows inside the loop
        for _, c := range code {
            add(c, rests[i])
            add(rests[i], c)
        }
    }
    for _, r := range rests {
        if slices.Contains(code, r) {
            return rests, false
        }
    }
    return rests, true
}
```

Với các mã vô hạn, chứng minh vẫn đúng, nhưng danh sách phần dư có thể vô hạn, và khi đó chương trình không kết thúc.

::: check chk:srcd-codes
1. Một mã tiền tố không có phần dư nào. Vì sao?
2. Áp dụng phép thử cho $\{1, 011, 01110\}$ và, nếu mã không qua được phép thử, hãy tìm một văn bản có hai cách đọc.
3. Thêm một từ $w$ trên các chữ số 0, 1, 2 vào $\{0, 1, 2\}$. Mã nhận được có thể giải mã được duy nhất không?
:::
