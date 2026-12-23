---
title: "Xâu và bộ so khớp ngây thơ"
source: content/D12-algorithms/10-strings/01-str-naive.md
source_hash: "c13ffd5a"
translator: agent
reviewed_by: ""
---

## Từ, tiền tố và hậu tố

Một bảng chữ cái $\Sigma$ là một tập hữu hạn các chữ cái, và một từ trên $\Sigma$ là một dãy hữu hạn các chữ cái (@def:word). Trong chương trình, một từ là một xâu, và ở đây hai tên này có cùng nghĩa. Ta viết $|w|$ cho độ dài của $w$ và đánh số các chữ cái từ 0, sao cho $w = w_0 w_1 \cdots w_{n-1}$ với $n = |w|$. Đây là thứ tự của gói Go, trong đó `w[i]` là chữ cái $w_i$. Với $0 \le i \le j \le n$, ta viết $w[i:j]$ cho từ con $w_i \cdots w_{j-1}$, có độ dài $j - i$, như trong Go. Từ rỗng $\varepsilon$ có độ dài 0.

Một từ $u$ là một tiền tố của $w$ nếu $w = uv$ với một từ $v$ nào đó, và là một hậu tố của $w$ nếu $w = vu$. Nó là một từ con, hay xâu con, của $w$ nếu $w = vuv'$. Vậy các tiền tố của $w$ là các từ $w[0:q]$ với $0 \le q \le n$, và các hậu tố là các từ $w[i:n]$. Ta cũng viết $w[i:]$ cho hậu tố $w[i:n]$. Một tiền tố hay hậu tố của $w$ là thực sự nếu nó không phải chính $w$. Các quan hệ này là các thứ tự bộ phận trên các từ, và $\varepsilon$ là một tiền tố và một hậu tố của mọi từ.

## Bài toán so khớp

Cho một văn bản $t$ có độ dài $n$ và một mẫu $p$ có độ dài $m \le n$ là các từ trên $\Sigma$. Một độ dịch $s$ với $0 \le s \le n - m$ là một lần xuất hiện của $p$ trong $t$ nếu $t[s:s+m] = p$. Bài toán **so khớp xâu** là tìm mọi lần xuất hiện của $p$ trong $t$. Các chương trình cho bài toán này là các bộ so khớp. Một trình soạn thảo văn bản chạy một bộ so khớp ở mỗi lần tìm kiếm, và một lần tìm kiếm trong một bộ gen chạy một bộ so khớp trên hàng tỷ chữ cái.

Ta đếm các phép so sánh một chữ cái của $p$ với một chữ cái của $t$. Mỗi bộ so khớp của chương này làm $O(1)$ việc khác cho mỗi phép so sánh, nên trên máy RAM theo từ (@def:amz-word-ram), số đếm này chặn thời gian chạy, sai khác một hằng số nhân.

## Bộ so khớp ngây thơ

Phương pháp trực tiếp thử mỗi độ dịch. Tại một độ dịch $s$, nó so sánh $p_0$ với $t_s$, rồi $p_1$ với $t_{s+1}$, và cứ thế, cho tới khi một cặp khác nhau hoặc cả $m$ chữ cái đều khớp.

::: algorithm alg:str-naive (So khớp xâu ngây thơ)
Đầu vào: một văn bản $t$ có độ dài $n$ và một mẫu $p$ có độ dài $m \le n$.

1. với $s = 0, 1, \dots, n - m$:
2. $\quad$ đặt $j = 0$; chừng nào $j < m$ và $t_{s+j} = p_j$: đặt $j = j + 1$
3. $\quad$ nếu $j = m$: báo lần xuất hiện $s$
:::

```go file=examples/D12/strings/naive.go region=naive
for s := 0; s+m <= n; s++ { // try each shift
    j := 0
    for j < m {
        cmp++
        if t[s+j] != p[j] {
            break // the first mismatch ends this shift
        }
        j++
    }
    if j == m {
        occ = append(occ, s)
    }
}
```

Mỗi độ dịch thực hiện nhiều nhất $m$ phép so sánh, và có $n - m + 1$ độ dịch. Vậy bộ so khớp ngây thơ thực hiện nhiều nhất $(n - m + 1)m$ phép so sánh, và cận này đạt được. Với $t = a^{n-1}b$ và $p = a^{m-1}b$, mỗi độ dịch $s < n - m$ khớp $m - 1$ chữ cái a và thất bại ở chữ cái cuối, và độ dịch cuối cùng là một lần xuất hiện. Mọi độ dịch đều thực hiện $m$ phép so sánh. Với $m = n/2$, con số này khoảng $n^2/4$, và @fig:str-opening cho thấy parabol với $n = 64$.

Sự lãng phí thấy rõ trong ví dụ này. Sau khi độ dịch 0 thất bại ở chữ cái cuối, chương trình biết rằng $t_0 \cdots t_{m-2}$ đều là a. Độ dịch 1 khi đó đọc lại $t_1, \dots, t_{m-2}$. Các bộ so khớp của các mục sau tránh điều này theo hai cách: một cách so sánh một số ngắn cho cả cửa sổ, và cách kia không bao giờ lùi lại trong văn bản.

## Văn bản ngẫu nhiên

Trên hầu hết các văn bản, bộ so khớp ngây thơ chạy nhanh. Một chỗ không khớp thường xuất hiện ở chữ cái thứ nhất hoặc thứ hai, và khi đó một độ dịch tốn một hoặc hai phép so sánh.

::: proposition prop:str-naive-expected (Bộ so khớp ngây thơ trên một văn bản ngẫu nhiên) {lean="none: phát biểu dùng một văn bản ngẫu nhiên với các chữ cái độc lập và phân phối đều, mà thư viện này chưa phát biểu"}
Cho $|\Sigma| = \sigma \ge 2$, cho $p$ là một mẫu bất kỳ có độ dài $m$, và cho $n$ chữ cái của $t$ độc lập và phân phối đều trên $\Sigma$. Khi đó số phép so sánh kỳ vọng của @alg:str-naive nhiều nhất là $\frac{\sigma}{\sigma - 1}(n - m + 1) \le 2(n - m + 1)$.
:::

::: proof
Cố định một độ dịch $s$. Độ dịch này thực hiện phép so sánh thứ $j + 1$ chỉ khi $j$ phép so sánh đầu tiên đều khớp, tức là nếu $t_{s+i} = p_i$ với $i < j$. Đây là $j$ biến cố độc lập, mỗi biến cố có xác suất $1/\sigma$, nên phép so sánh thứ $j + 1$ xảy ra với xác suất nhiều nhất $\sigma^{-j}$. Số phép so sánh tại $s$ là tổng các hàm chỉ thị của các biến cố này. Theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation), trung bình của nó nhiều nhất là $\sum_{j \ge 0} \sigma^{-j} = \sigma/(\sigma - 1)$. Cộng trên $n - m + 1$ độ dịch, lại theo tính tuyến tính.
:::

Chứng minh không cần tính độc lập giữa các độ dịch. Số đếm tại hai độ dịch chồng lên nhau là phụ thuộc, nhưng tính tuyến tính của kỳ vọng đúng với mọi biến ngẫu nhiên. Mệnh đề không giúp gì với các văn bản khác xa ngẫu nhiên. Các văn bản trong ngôn ngữ tự nhiên, các chương trình và DNA có những đoạn lặp dài, và ở đó trường hợp xấu nhất là quan trọng. Phần còn lại của chương đưa ra các bộ so khớp có chi phí không phụ thuộc vào may rủi.

::: check chk:str-naive
1. Liệt kê mọi tiền tố, hậu tố và từ con của $w = \text{abab}$. Nó có bao nhiêu từ con phân biệt?
2. Đếm số phép so sánh của @alg:str-naive với $p = \text{aab}$ trong $t = \text{aaaaab}$.
3. Với $\sigma = 4$, như với DNA, @prop:str-naive-expected cho cận nào với $n = 10^6$ và $m = 20$?
:::
