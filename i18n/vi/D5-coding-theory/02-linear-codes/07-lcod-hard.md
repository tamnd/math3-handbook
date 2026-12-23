---
title: "Giải mã nói chung là khó"
source: content/D5-coding-theory/02-linear-codes/07-lcod-hard.md
source_hash: "227f7e17"
translator: agent
reviewed_by: ""
---

Có một phương pháp tốt hơn phép tìm kiếm trên mọi từ mã và bảng của @sec:lcod-syndrome. Nó dùng được cho mọi mã tuyến tính, nhưng nó vẫn chậm.

## Đoán những chỗ không có lỗi

Giả sử $c$ được gửi và $y = c + e$ được nhận, với ít lỗi. Nếu ta đoán được $k$ vị trí không có lỗi, và chúng tạo thành một tập thông tin, thì $y$ và $c$ trùng nhau ở đó và từ mã được xác định. Đây là giải mã theo tập thông tin.

::: algorithm alg:lcod-isd (Giải mã theo tập thông tin)
Đầu vào: một ma trận sinh $G$ của một mã $[n, k]_q$, một từ $y$, một cận $t$ cho số lỗi, và một giới hạn cho số lần đoán.

1. lặp lại cho đến giới hạn
2. | chọn một tập $I$ gồm $k$ vị trí, ngẫu nhiên và phân phối đều
3. | nếu $G_I$ suy biến, chuyển sang lần đoán tiếp theo
4. | tính $c' = y_I G_I^{-1} G$, từ mã trùng với $y$ trên $I$
5. | nếu $d(y, c') \le t$, trả về $c'$
6. trả về "không tìm thấy"
:::

```go file=examples/D5/linear/linear.go region=isd
k := len(g)
for guess := 1; guess <= limit; guess++ {
    set := rng.Perm(n)[:k]
    c, ok := Agree(g, y, set) // the codeword that equals y on set
    if ok && bits.OnesCount64(c^y) <= t {
        return c, guess, true
    }
}
return 0, limit, false
```

Hàm `Agree` thực hiện phép khử Gauss trên các cột trong $I$, nên một lần đoán tốn khoảng $k^2 n$ phép toán trong $\mathbb{F}_q$.

::: proposition prop:lcod-information-set-decoding (Giải mã theo tập thông tin) {lean="none: the expected number of tries over random information sets; there is no probability model of the algorithm in the module"}
Cho $C$ là một mã $[n, k, d]_q$ với $d \ge 2t + 1$, cho $c \in C$ và cho $y = c + e$ với $w = \operatorname{wt}(e) \le t$.

1. Nếu @alg:lcod-isd trả về một từ, thì từ đó là $c$. Một lần đoán $I$ trả về $c$ khi và chỉ khi $I$ là một tập thông tin và $e$ bằng không trên $I$.
2. Gọi $P$ là xác suất của một lần đoán như vậy. Khi đó $P > 0$. Với nhiều nhất $m$ lần đoán, thuật toán thất bại với xác suất $(1 - P)^m$, và số lần đoán trung bình là $(1 - (1 - P)^m)/P \le 1/P$.
3. Ta có
$$ P \le \binom{n - w}{k} \Big/ \binom{n}{k} , $$ {#eq:lcod-isd-bound}
với dấu bằng khi mọi tập gồm $k$ vị trí là tập thông tin.
:::

::: proof
Với phần 1, một từ $c'$ được trả về là một từ mã với $d(y, c') \le t$. Theo @thm:chan-correct-detect, $c$ là từ mã duy nhất cách $y$ không quá $t$, nên $c' = c$. Cho $I$ là một tập thông tin. Nếu $e$ bằng không trên $I$ thì $c$ trùng với $y$ trên $I$, và nó là từ mã duy nhất như vậy, nên $c' = c$, và $c$ qua được phép kiểm tra. Nếu $c' = c$ thì $c$ trùng với $y$ trên $I$, nên $e$ bằng không trên $I$.

Với phần 2, ta phải tìm một tập tốt. Gọi $S$ là tập gồm $n - w$ vị trí mà ở đó $e$ bằng không. Một từ mã triệt tiêu trên $S$ có trọng số không quá $w \le t < d$, nên nó bằng không. Vậy ánh xạ $u \mapsto u G_S$ là đơn ánh, ma trận $G_S$ có hạng $k$, và có $k$ cột nào đó của nó độc lập. Các vị trí của chúng là một tập thông tin nằm trong $S$. Vậy $P > 0$. Các lần đoán là độc lập. Cả $j$ lần đoán đầu tiên thất bại với xác suất $(1 - P)^j$, và lần đoán $j + 1$ được thực hiện đúng trong trường hợp đó. Số lần đoán trung bình là tổng của các xác suất này với $j = 0, \dots, m - 1$ (@thm:linearity-expectation-finite), một tổng cấp số nhân có giá trị $(1 - (1 - P)^m)/P$.

Với phần 3, trong $\binom{n}{k}$ tập, có $\binom{n - w}{k}$ tập tránh được $w$ vị trí lỗi, và một lần đoán tốt là một trong các tập này.
:::

Với một ma trận sinh nhị phân ngẫu nhiên, mỗi $G_I$ là một ma trận cỡ $k \times k$ ngẫu nhiên phân phối đều. Theo @eq:lcod-full-rank, nó khả nghịch với xác suất khoảng $0.29$ khi $k$ lớn. Vậy với một mã nhị phân điển hình, $P$ bằng khoảng $0.29$ lần cận @eq:lcod-isd-bound.

::: example ex:lcod-isd (Số lần đoán)
Lấy $n = 100$ và $k = 50$. Với $w = 5$ lỗi, cận là $\binom{95}{50}/\binom{100}{50} = 0.0281$. Với thừa số $0.2888$, trung bình là khoảng 123 lần đoán, so với $2^{50}$ từ mã. Với 10 lỗi, nó là khoảng 5800 lần đoán. Với 20 lỗi, một lần đoán tìm được từ mã đã gửi đến sau trung bình khoảng 39 triệu lần đoán, nhưng thuật toán trả về một từ sai từ lâu trước đó. Không mã $[100, 50]$ nào có $d \ge 41$, vì các quả cầu bán kính 20 quanh các từ mã sẽ không xếp vừa vào $\mathbb{F}_2^{100}$. Với một mã ngẫu nhiên, nhiều từ mã khác cách $y$ không quá 20, và với $t = 20$ một từ trong số đó sớm qua được phép kiểm tra. @fig:lcod-isd cho thấy cận này với đến 25 lỗi.

Ta cũng chạy chương trình 1000 lần trên một mã $[60, 20]$ ngẫu nhiên có $d = 12$ với 5 lỗi ngẫu nhiên. Nó luôn tìm được từ mã đã gửi, sau trung bình $28.9$ lần đoán. Công thức $1/P$ cho $28.7$.
:::

::: figure fig:lcod-isd {fig=d5-lcod-isd width=1}
Xác suất để một tập ngẫu nhiên gồm 50 trong 100 vị trí tránh được $e$ lỗi, với $n = 100$ và $k = 50$ (dấu chấm). Thang chia là lôgarit. Mỗi lỗi làm giảm xác suất ít nhất 2 lần, nên không dấu chấm nào nằm phía trên đường $2^{-e}$.
:::

Cận @eq:lcod-isd-bound là tích của các thừa số $(n - k - i)/(n - i)$ với $i = 0, \dots, w - 1$. Mỗi thừa số không vượt quá thừa số đầu tiên, nên cận này không vượt quá $(1 - k/n)^w$. Với một tốc độ cố định $R = k/n$, số lần đoán trung bình cho đến khi tìm được $c$ ít nhất là $(1 - R)^{-w}$. Nếu $w$ tăng tỉ lệ với $n$, số này là hàm mũ theo $n$. Chưa có phương pháp nào cho các mã tổng quát loại bỏ được hàm mũ này.

## NP-khó

Một bài toán quyết định thuộc lớp NP khi mỗi câu trả lời "có" có một chứng minh kiểm tra được trong thời gian đa thức. Một bài toán là NP-khó khi một thuật toán thời gian đa thức cho nó sẽ cho một thuật toán như vậy cho mọi bài toán trong NP. Chưa biết thuật toán nào như vậy cho bất kỳ bài toán NP-khó nào [@garey1979].

::: proposition prop:lcod-hard (Giải mã là NP-khó) {lean="none: Mathlib has no NP-hardness"}
Bài toán quyết định sau đây là NP-khó. Cho một ma trận $H$ cỡ $r \times n$ trên $\mathbb{F}_2$, một cột $s \in \mathbb{F}_2^r$ và một số nguyên $w \ge 0$, có một từ $e \in \mathbb{F}_2^n$ nào với $H e^{\mathsf T} = s$ và $\operatorname{wt}(e) \le w$ không?
:::

Đây là một định lý của Berlekamp, McEliece và van Tilborg [@berlekamp1978], và @exr:lcod-hardness đưa ra bước chính của một chứng minh. Bài toán hỏi về trọng số của một đại diện lớp kề. Một bộ giải mã tìm được một từ mã gần nhất cho mọi mã tuyến tính sẽ giải được nó: tìm một nghiệm $y$ của $H y^{\mathsf T} = s$ bằng phép khử. Nếu không có nghiệm nào, câu trả lời là không. Nếu có, giải mã $y$ thành $D(y)$, và so sánh trọng số của $y - D(y)$ với $w$.

::: remark rem:lcod-hard-limits (Điều mà phát biểu này không nói)
Bài toán khó khi ma trận là một phần của đầu vào. Với một họ mã cố định, có thể có một bộ giải mã nhanh, như với các mã Hamming. Phát biểu này cũng nói về trường hợp xấu nhất, và nó không nói gì về các mã ngẫu nhiên.
:::

## Các bài toán khó giữ bí mật {#sec:lcod-link-d12 link=D12}

Năm 1978, McEliece đề xuất một hệ mật dựa trên bài toán khó này. Bên nhận chọn một mã có bộ giải mã nhanh và giữ bí mật mã đó. Công chúng chỉ thấy một ma trận sinh đã được trộn bằng một ma trận khả nghịch và một hoán vị. Bên gửi mã hóa thông điệp bằng ma trận này và cố ý thêm các lỗi. Cách tấn công tự nhiên là giải mã theo tập thông tin. D12 định nghĩa thế nào là một hệ như vậy an toàn.

::: check chk:lcod-hard
1. Với $n = 7$, $k = 4$ và một lỗi, tính cận @eq:lcod-isd-bound. Với mã Hamming và một lỗi ở vị trí 1, tính chính $P$.
2. Vì sao @alg:lcod-isd cần một ma trận sinh nhưng không cần bảng các hội chứng?
3. Các mã Hamming có một bộ giải mã nhanh. Vì sao điều này không mâu thuẫn với @prop:lcod-hard?
:::
