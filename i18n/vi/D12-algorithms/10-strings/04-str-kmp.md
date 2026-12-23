---
title: "Thuật toán Knuth-Morris-Pratt"
source: content/D12-algorithms/10-strings/04-str-kmp.md
source_hash: "c392b893"
translator: agent
reviewed_by: ""
---

## Độ dịch sau một chỗ không khớp

Cho mẫu đứng tại độ dịch $s$, và cho $q$ chữ cái đầu của nó khớp, sao cho $t[s:s+q] = p[0:q]$. Cho chữ cái tiếp theo khác nhau: $t_{s+q} \ne p_q$. Bộ so khớp ngây thơ chuyển sang độ dịch $s + 1$ và bắt đầu lại từ $p_0$. Một độ dịch $s + d$ với $0 < d < q$ chỉ có thể là một lần xuất hiện nếu $p[0:q-d] = t[s+d:s+q] = p[d:q]$, tức là chỉ khi $p[0:q]$ có một biên độ dài $q - d$. Giá trị $d$ nhỏ nhất như vậy là $q - \pi(q)$. Vậy mẫu có thể dịch ngay đi $q - \pi(q)$ chỗ. Tại độ dịch mới, $\pi(q)$ chữ cái đầu của nó đã được biết là khớp, và phép so sánh tiếp tục với $p_{\pi(q)}$ đối với cùng chữ cái $t_{s+q}$ của văn bản. @fig:str-kmp-shift cho thấy một bước như vậy.

::: figure fig:str-kmp-shift {fig=d12-str-kmp-shift width=0.85}
Mẫu ababaca tại độ dịch 0 của văn bản ababababacaba. Năm chữ cái khớp, và chữ cái b của văn bản tại vị trí 5 khác c. Vì $\pi(5) = 3$, mẫu dịch đi $5 - 3 = 2$ chỗ, và biên aba của nó nằm dưới ba chữ cái đã khớp cuối cùng. Phép so sánh tiếp theo lại ở vị trí 5.
:::

Con trỏ văn bản không bao giờ lùi lại. Bộ so khớp giữ một số $q$, độ dài của phần của $p$ khớp với văn bản đã đọc, và nó đọc mỗi chữ cái của $t$ một lần, từ trái sang phải.

## Bộ so khớp

**Thuật toán Knuth-Morris-Pratt** kết hợp quy tắc này với hàm tiền tố của @alg:str-prefix-function. Nó lần lượt đọc $t_0, t_1, \dots$. Một lần khớp chữ cái tiếp theo làm $q$ tăng 1, và một chỗ không khớp thay $q$ bằng $\pi(q)$ và thử lại. Khi $q$ đạt $m$, nó báo một lần xuất hiện và tiếp tục từ $\pi(m)$, để tìm được các lần xuất hiện chồng lên nhau.

::: algorithm alg:str-kmp (So khớp Knuth-Morris-Pratt)
Đầu vào: một văn bản $t$ có độ dài $n$ và một mẫu $p$ có độ dài $m \ge 1$.

1. tính $\pi$ bằng @alg:str-prefix-function, và đặt $q = 0$
2. với $i = 0, 1, \dots, n - 1$:
3. $\quad$ chừng nào $q > 0$ và $p_q \ne t_i$: đặt $q = \pi(q)$
4. $\quad$ nếu $p_q = t_i$: đặt $q = q + 1$
5. $\quad$ nếu $q = m$: báo lần xuất hiện $i - m + 1$, và đặt $q = \pi(m)$
:::

```go file=examples/D12/strings/kmp.go region=kmp
q := 0 // the number of letters of p matched so far
for i := 0; i < len(t); i++ {
    for {
        cmp++
        if p[q] == t[i] {
            q++
            break
        }
        if q == 0 {
            break
        }
        q = pi[q] // shift p by q - pi[q]
    }
    if q == m {
        occ = append(occ, i-m+1)
        q = pi[q]
    }
}
```

Vòng lặp Go đếm mỗi phép so sánh một chữ cái của mẫu với một chữ cái của văn bản, và phép kiểm thử kiểm tra cận của định lý tiếp theo trên các văn bản ngẫu nhiên. Hai thuật toán của mục này và mục trước có cùng dạng. @alg:str-prefix-function là bộ so khớp chạy trên mẫu đối với chính nó, từ chữ cái thứ hai trở đi.

Với một từ $x$, cho $\sigma(x)$ là độ dài của tiền tố dài nhất của $p$ là một hậu tố của $x$ và ngắn hơn $p$. Bộ so khớp giữ $q = \sigma(t[0:i])$.

::: theorem thm:str-kmp (Tính đúng đắn và chi phí của bộ so khớp) {lean="none: thư viện này chưa phát biểu bộ so khớp của Knuth, Morris và Pratt như một chương trình"}
Lúc bắt đầu mỗi lượt $i$ của vòng lặp của @alg:str-kmp, $q = \sigma(t[0:i])$. Thuật toán báo đúng các lần xuất hiện của $p$ trong $t$, và nó thực hiện nhiều nhất $2n$ phép so sánh chữ cái. Cùng với hàm tiền tố, nó chạy trong $O(n + m)$ bước.
:::

::: proof
Với $i = 0$, phần văn bản đã đọc là rỗng và $q = 0$. Giả sử $q = \sigma(t[0:i])$ lúc bắt đầu lượt $i$, và cho $a = t_i$. Một tiền tố khác rỗng của $p$ là một hậu tố của $t[0:i+1]$ có dạng $p[0:k+1]$, trong đó $p[0:k]$ là một hậu tố của $t[0:i]$ với $k < m$ và $p_k = a$. Các tiền tố của $p$ là hậu tố của $t[0:i]$ và ngắn hơn $p$ là $p[0:q]$ và các biên của nó. Cả hai đều là hậu tố của $t[0:i]$, và mỗi tiền tố ngắn hơn là một hậu tố của $p[0:q]$ và là một tiền tố của nó, nên là một biên. Theo @prop:str-border-chain, độ dài của chúng là $q$ và tập $\pi^*(q)$.

Dòng 3 chạy qua các độ dài này, dài nhất trước, và dừng tại $k$ đầu tiên có $p_k = a$, hoặc tại 0. Sau đó dòng 4 đặt $q$ bằng độ dài của tiền tố dài nhất của $p$, có độ dài nhiều nhất $m$, là một hậu tố của $t[0:i+1]$. Độ dài này bằng $m$ khi và chỉ khi $p$ kết thúc tại vị trí $i$, và khi đó dòng 5 báo nó. Trong trường hợp đó, tiền tố ngắn hơn dài nhất là một hậu tố là biên dài nhất của $p$, có độ dài $\pi(m)$. Trong mọi trường hợp, $q = \sigma(t[0:i+1])$ sau dòng 5.

Với chi phí, đếm các phép so sánh như hàm Go làm, trong đó phép thử kết thúc dòng 3 cũng dùng cho dòng 4. Trong mỗi lượt, một phép so sánh kết thúc công việc trên $t_i$: một lần khớp, hoặc một chỗ không khớp tại $q = 0$. Vậy có $n$ phép như vậy. Mọi phép so sánh khác là một chỗ không khớp tại $q > 0$, và nó làm $q$ giảm ít nhất 1. Giá trị $q$ bắt đầu từ 0, không bao giờ âm, và tăng nhiều nhất 1 với mỗi $i$. Vậy nó giảm nhiều nhất $n$ lần, và có nhiều nhất $n$ phép so sánh loại thứ hai. Hàm tiền tố thêm $O(m)$ bước theo @prop:str-prefix-function-linear.
:::

Cận này lại là lập luận thế năng của @prop:str-prefix-function-linear, với thế năng $q$. Một chữ cái của văn bản vẫn có thể tốn nhiều phép so sánh. Với $p = a^{m-1}b$ và $t = a^{m-1}c$, chữ cái c đi xuống từ $q = m - 1$ tới 0 và tốn $m$ phép so sánh. $m - 1$ chữ cái a trước nó đã làm $q$ tăng và đã trả cho lần đi xuống đó.

## Bộ so khớp như một ôtômat

Các giá trị của $q$ là các trạng thái của một máy đọc văn bản. Từ trạng thái $q < m$, chữ cái $p_q$ dẫn tới $q + 1$. Mọi chữ cái khác đi theo liên kết từ $q$ tới $\pi(q)$ và thử lại, cho tới khi một chữ cái khớp hoặc trạng thái là 0. @fig:str-automaton vẽ các trạng thái và liên kết cho ababaca.

::: figure fig:str-automaton {fig=d12-str-automaton width=0.9}
Các trạng thái $0, \dots, 7$ của bộ so khớp cho $p = \text{ababaca}$. Một mũi tên liền từ $q$ tới $q + 1$ mang chữ cái $p_q$. Một cung nét đứt dẫn từ $q$ quay về $\pi(q)$, với các giá trị $\pi(1), \dots, \pi(7) = 0, 0, 1, 2, 3, 0, 1$. Trạng thái 7, tô màu nhấn, có nghĩa là toàn bộ mẫu đã khớp.
:::

Các liên kết có thể được đi theo trước. Với mỗi trạng thái $q$ và mỗi chữ cái $a$, cho $\delta(q, a)$ là trạng thái sau khi đọc $a$ ở trạng thái $q$. Khi đó $\delta(q, p_q) = q + 1$ và $\delta(q, a) = \delta(\pi(q), a)$ với các chữ cái khác, với $\delta(0, a) = 0$ khi $a \ne p_0$. Bảng có $(m + 1)\sigma$ ô và cần $O(m\sigma)$ bước để điền. Khi đó bộ so khớp thực hiện đúng một bước cho mỗi chữ cái của văn bản. Đây là một ôtômat hữu hạn đơn định cho các từ kết thúc bằng $p$, thuộc loại được nghiên cứu trong tổ hợp và trong lý thuyết tính toán được. Hàm tiền tố lưu cùng máy đó trong bộ nhớ $O(m)$, bất kể kích thước của bảng chữ cái, với cái giá là vài bước thêm cho mỗi chữ cái tính trung bình.

::: check chk:str-kmp
1. Chạy @alg:str-kmp với $p = \text{aba}$ trên $t = \text{ababa}$. Cho $q$ sau mỗi chữ cái, và các lần xuất hiện.
2. Trong @fig:str-kmp-shift, bộ so khớp bỏ qua những độ dịch nào giữa 0 và 2, và tại sao chúng không thể là các lần xuất hiện?
3. Cho $\delta(5, a)$, $\delta(5, b)$ và $\delta(5, c)$ với mẫu ababaca.
:::
