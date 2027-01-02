---
title: "Các bit ngẫu nhiên không nén được"
source: content/D15-randomized-algorithms/08-algorithmic-local-lemma/03-alll-incompressible.md
source_hash: "02c70066"
translator: agent
reviewed_by: ""
---

Một chương trình đọc các bit ngẫu nhiên không thể viết ra một bản ghi ngắn hơn nhiều mà từ đó dựng lại được các bit, ngoại trừ với một xác suất nhỏ. Lý do là phép đếm: không có đủ các xâu ngắn. Mục này chứng minh sự kiện đó và biến nó thành một phương pháp chặn thời gian chạy.

Gọi $\{0, 1\}^*$ là tập mọi xâu bit hữu hạn, kể cả xâu rỗng, và gọi $|w|$ là độ dài của một xâu $w$. Một ánh xạ $E$ là đơn ánh nếu các đầu vào khác nhau cho các đầu ra khác nhau.

::: lemma lem:alll-incompressible (Các xâu ngẫu nhiên không nén được) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Cho $N$ và $c$ là các số nguyên với $N \ge 0$ và $c \ge 0$. Cho $B \subseteq \{0, 1\}^N$, và cho $E \colon B \to \{0, 1\}^*$ là một đơn ánh. Nếu $r$ phân phối đều trên $\{0, 1\}^N$, thì

$$
\mathbb{P}\big(r \in B \text{ và } |E(r)| < N - c\big) < 2^{-c}.
$$
:::

::: proof
Đặt $L = N - c$. Nếu $L \le 0$, không xâu nào có độ dài nhỏ hơn $L$, và xác suất bằng $0$. Bây giờ cho $L \ge 1$. Có $2^j$ xâu độ dài $j$, nên số xâu có độ dài nhỏ hơn $L$ là

$$
1 + 2 + \dots + 2^{L-1} = 2^L - 1.
$$

Vì $E$ là đơn ánh, có nhiều nhất $2^L - 1$ phần tử $r$ của $B$ với $|E(r)| < L$. Mỗi phần tử của $\{0, 1\}^N$ có xác suất $2^{-N}$. Vậy xác suất cần tìm không quá $(2^{N-c} - 1)/2^N$, và số này nhỏ hơn $2^{-c}$.
:::

Bổ đề không nói gì về một xâu cố định. Nó là một khẳng định về phân phối đều: ít xâu có mã ngắn, nên một xâu ngẫu nhiên hiếm khi có mã ngắn. Theo ngôn ngữ của độ phức tạp Kolmogorov, một xâu điển hình không có mô tả nào ngắn hơn nhiều so với chính nó. F5 Chương 12 trình bày ngôn ngữ này; ở đây chúng ta chỉ cần phép đếm ở trên.

## Phương pháp

Cho một thuật toán đọc các bit ngẫu nhiên, và gọi $T$ là số bước của nó. Để chặn $\mathbb{P}(T \ge t)$, chúng ta làm ba việc.

1. Cố định $t$ và một số $N_t$ sao cho biến cố $T \ge t$ được xác định bởi $N_t$ bit đầu tiên. Gọi $B_t \subseteq \{0, 1\}^{N_t}$ là tập các dãy $N_t$ bit đầu tiên của các lần chạy có $T \ge t$.
2. Tìm một ánh xạ $E_t$ trên $B_t$ là đơn ánh. Thông thường $E_t(r)$ là những gì thuật toán đã viết ra trong lần chạy, cùng với trạng thái cuối của nó, và chúng ta chỉ ra cách dựng lại $r$ từ chúng.
3. Chứng minh rằng $|E_t(r)| < N_t - c_t$ với mọi $r \in B_t$. Khi đó @lem:alll-incompressible cho $\mathbb{P}(T \ge t) < 2^{-c_t}$.

Thuật toán càng chạy lâu thì càng đọc nhiều bit. Nếu bản ghi của nó tăng chậm hơn số bit mà nó đọc, thì $c_t$ tăng theo $t$, và các lần chạy dài là hiếm. Tao gọi đây là một lập luận nén entropy [@tao2009entropy], và Fortnow viết lại nó theo ngôn ngữ của độ phức tạp Kolmogorov [@fortnow2009kolmogorov].

::: example ex:alll-blocks (Chờ một khối khác không)
Một thuật toán đọc các khối $3$ bit, và nó dừng tại khối đầu tiên khác $000$. Gọi $T$ là số khối mà nó đọc. Biến cố $T \ge t$ nghĩa là $t - 1$ khối đầu tiên đều là $000$, nên $\mathbb{P}(T \ge t) = 8^{-(t-1)}$.

Bây giờ hãy dùng phương pháp trên với $N_t = 3t$. Tập $B_t$ là tập các xâu $3t$ bit mà $t - 1$ khối đầu tiên đều là $000$. Gọi $E_t(r)$ là khối cuối của $r$. Ánh xạ này là đơn ánh trên $B_t$, vì mọi bit khác của $r$ đều bằng $0$. Độ dài của nó là $3 = 3t - (3t - 4) - 1$, nên bước 3 đúng với $c_t = 3t - 4$. Với $t \ge 2$, bổ đề cho

$$
\mathbb{P}(T \ge t) < 2^{4 - 3t} = 2 \cdot 8^{-(t-1)}.
$$

Ở đây phương pháp chỉ mất một thừa số $2$.
:::

::: check chk:alll-incompressible

1. Một ánh xạ $E$ trên $\{0, 1\}^{10}$ là đơn ánh. Chứng minh rằng $\mathbb{P}(|E(r)| \le 6) < 1/8$ với $r$ phân phối đều.
:::
