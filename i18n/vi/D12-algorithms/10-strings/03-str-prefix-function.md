---
title: "Biên và hàm tiền tố"
source: content/D12-algorithms/10-strings/03-str-prefix-function.md
source_hash: "b9dd393e"
translator: agent
reviewed_by: ""
---

## Biên

Khi bộ so khớp ngây thơ thất bại tại một độ dịch, các chữ cái đã khớp là một tiền tố của $p$. Một độ dịch về sau có thể thành công hay không chỉ phụ thuộc vào tiền tố đó. Một lần dịch đi $d$ chỗ chỉ có thể thành công nếu các chữ cái cuối của tiền tố đã khớp trùng với các chữ cái đầu của $p$. Điều này dẫn tới các từ vừa là tiền tố vừa là hậu tố của một từ.

::: definition def:str-border (Biên)
Một **biên** của một từ $w$ là một từ vừa là một tiền tố thực sự của $w$ vừa là một hậu tố của $w$.
:::

::: lean def:str-border
:::

Từ rỗng là một biên của mọi từ khác rỗng, và chính từ rỗng không có biên. Từ abacaba có các biên aba, a và $\varepsilon$. Từ abcd chỉ có $\varepsilon$. Một từ có độ dài $n$ với một biên có độ dài $k$ chồng lên chính nó khi dịch đi $n - k$ chỗ. @fig:str-borders cho thấy các biên của một từ dài hơn.

::: figure fig:str-borders {fig=d12-str-borders width=0.85}
Các biên khác rỗng của $x = \text{abacabadabacaba}$, có độ dài 7, 3 và 1. Mỗi biên được vẽ dưới các chữ cái đầu của $x$ và dưới các chữ cái cuối của nó. Mỗi biên là biên dài nhất của biên ở trên nó.
:::

Các biên của $w$ đều là tiền tố của $w$, nên hai biên bất kỳ so sánh được với nhau: biên ngắn hơn là một tiền tố của biên dài hơn. Nó cũng là một hậu tố của biên dài hơn, vì cả hai đều là hậu tố của $w$. Vậy một biên ngắn hơn của $w$ là một biên của mỗi biên dài hơn. Điều này cho cấu trúc trong hình.

::: proposition prop:str-border-chain (Chuỗi các biên)
Với một từ khác rỗng $w$, cho $\beta(w)$ là biên dài nhất của nó. Các biên của $w$ chính là các từ $\beta(w)$, $\beta(\beta(w))$, $\dots$, xuống tới $\varepsilon$.
:::

::: proof
Mỗi từ trong chuỗi là một biên của từ đứng trước nó, và quan hệ này có tính bắc cầu: một tiền tố của một tiền tố là một tiền tố, và một hậu tố của một hậu tố là một hậu tố. Vậy mỗi từ trong chuỗi là một biên của $w$. Ngược lại, cho $u$ là một biên của $w$. Ta chứng minh bằng quy nạp theo $|w|$ rằng $u$ nằm trong chuỗi. Nếu $u = \beta(w)$ thì điều này đúng. Ngược lại $|u| < |\beta(w)|$, và $u$ là một biên của $\beta(w)$ theo nhận xét ở trên. Chuỗi của $\beta(w)$ là chuỗi của $w$ bỏ đi số hạng đầu tiên. Theo giả thiết quy nạp, $u$ nằm trong chuỗi đó.
:::

::: lean prop:str-border-chain
:::

## Hàm tiền tố

Bộ so khớp cần các biên của mọi tiền tố của mẫu. Theo mệnh đề, chỉ cần lưu độ dài của biên dài nhất.

::: definition def:str-prefix-function (Hàm tiền tố)
**Hàm tiền tố** của một mẫu $p$ có độ dài $m$ là hàm $\pi$ trên $\{1, \dots, m\}$ sao cho $\pi(q)$ là độ dài của biên dài nhất của tiền tố $p[0:q]$.
:::

::: lean def:str-prefix-function
:::

Vậy $0 \le \pi(q) < q$ và $\pi(1) = 0$. Với $p = \text{ababaca}$, các giá trị $\pi(1), \dots, \pi(7)$ là $0, 0, 1, 2, 3, 0, 1$. Chẳng hạn $\pi(5) = 3$, vì ababa có các biên aba, a và $\varepsilon$. Theo @prop:str-border-chain, các độ dài biên của $p[0:q]$ là $\pi(q)$, $\pi(\pi(q))$, và cứ thế xuống tới 0. Ta viết $\pi^*(q)$ cho tập các độ dài này.

Hàm này thỏa mãn một hệ thức truy hồi. Một biên khác rỗng của $p[0:q+1]$ có dạng $u\,p_q$, trong đó $u$ là một biên của $p[0:q]$ mà theo sau nó trong $p$ là chữ cái $p_q$. Vậy $\pi(q + 1) = k + 1$ với $k \in \pi^*(q)$ lớn nhất có $p_k = p_q$, và $\pi(q + 1) = 0$ nếu không có $k$ như vậy. Thuật toán đi xuống theo chuỗi từ $\pi(q)$ cho tới khi nó tìm được một $k$ như vậy hoặc tới 0.

::: algorithm alg:str-prefix-function (Hàm tiền tố)
Đầu vào: một mẫu $p$ có độ dài $m \ge 1$.

1. đặt $\pi(1) = 0$ và $k = 0$
2. với $q = 2, \dots, m$:
3. $\quad$ chừng nào $k > 0$ và $p_k \ne p_{q-1}$: đặt $k = \pi(k)$
4. $\quad$ nếu $p_k = p_{q-1}$: đặt $k = k + 1$
5. $\quad$ đặt $\pi(q) = k$
:::

```go file=examples/D12/strings/kmp.go region=prefix-function
k := 0 // k = pi[q-1]
for q := 2; q <= m; q++ {
    for k > 0 && p[k] != p[q-1] {
        k = pi[k] // the next border in the chain
    }
    if p[k] == p[q-1] {
        k++
    }
    pi[q] = k
}
```

Lúc bắt đầu vòng lặp cho $q$, biến $k$ giữ $\pi(q - 1)$, biên dài nhất của $p[0:q-1]$. Dòng 3 đi xuống theo $\pi^*(q - 1)$, dài nhất trước, và dòng 4 kéo dài biên đầu tiên mà theo sau nó là đúng chữ cái cần có. Theo hệ thức truy hồi, kết quả là $\pi(q)$. Hàm Go lưu $\pi$ trong một slice có độ dài $m + 1$ và không dùng `pi[0]`.

## Thời gian tuyến tính

Vòng lặp trong có thể chạy nhiều lần cho một $q$. Với $p = a^{m-1}b$, nó chạy $m - 2$ lần tại $q = m$, khi chữ cái b được thêm vào sau một dãy dài các chữ a. Tổng trên mọi $q$ vẫn nhỏ.

::: proposition prop:str-prefix-function-linear (Hàm tiền tố trong thời gian tuyến tính) {lean="none: thư viện này có hàm tiền tố, nhưng không có chương trình tính nó cùng với số bước của chương trình đó"}
@alg:str-prefix-function chạy vòng lặp của dòng 3 tổng cộng nhiều nhất $m - 1$ lần. Vậy nó tính $\pi$ trong $O(m)$ bước.
:::

::: proof
Dùng phương pháp thế năng (@thm:amz-potential-method) với thế năng $\Phi = k$. Nó bắt đầu từ 0 và không bao giờ âm. Mỗi lượt của dòng 3 tốn một bước và làm $k$ giảm ít nhất 1, vì $\pi(k) < k$. Vậy chi phí khấu hao của nó nhiều nhất là 0. Dòng 4 làm $k$ tăng nhiều nhất 1, một lần cho mỗi $q$, nên chi phí khấu hao của mỗi lượt của vòng lặp ngoài, không kể dòng 3, là $O(1)$. Tổng lượng tăng của $k$ nhiều nhất là $m - 1$, và tổng lượng giảm cũng vậy, điều này chặn số lượt của dòng 3.
:::

Cùng phép đếm đó cho một sự kiện về chính hàm này. Giá trị có thể tăng nhiều nhất 1 từ $q$ tới $q + 1$, và tổng lượng giảm của nó không vượt quá tổng lượng tăng. @exr:str-pi-changes hỏi về các hệ quả.

::: check chk:str-prefix-function
1. Tìm mọi biên của aabaaab và của abcabcab.
2. Tính $\pi(1), \dots, \pi(9)$ với $p = \text{aabaabaaa}$ bằng @alg:str-prefix-function.
3. Với $p = a^m$, $\pi(q)$ bằng bao nhiêu, và dòng 3 chạy bao nhiêu lần?
:::
