---
title: "Tô màu ngẫu nhiên một chu trình"
source: content/D15-randomized-algorithms/09-markov-chain-monte-carlo/01-mcmc-opening.md
source_hash: "f506a7a0"
translator: agent
reviewed_by: ""
---

Lấy chu trình $C_5$ với các đỉnh $1, \dots, 5$ và ba màu $a$, $b$, $c$. Một cách tô màu là đúng nếu hai đầu của mỗi cạnh có màu khác nhau. Chúng ta viết một cách tô màu thành một từ, nên $ababc$ cho đỉnh $1$ màu $a$, cho đỉnh $2$ màu $b$, và cứ thế. Có $2^5 - 2 = 30$ cách tô màu đúng (@exr:mcmc-c5-count). Chúng ta muốn rút ngẫu nhiên một cách tô màu trong số đó, với xác suất $1/30$ cho mỗi cách.

Với $C_5$, chúng ta có thể liệt kê $30$ cách tô màu rồi chọn một cách. Với một đồ thị có một nghìn đỉnh, danh sách này dài quá mức. Vậy chúng ta thử một quy tắc địa phương:

1. Chọn ngẫu nhiên một đỉnh $v$, với cùng một xác suất cho mỗi đỉnh.
2. Cho $v$ một màu ngẫu nhiên mà không láng giềng nào của $v$ có, với cùng một xác suất cho mỗi màu như vậy.

Màu mà $v$ đang có là được phép, nên bước này có thể giữ nguyên màu đó. Mỗi bước lại cho một cách tô màu đúng. Quy tắc này xác định một xích Markov trên $30$ cách tô màu đúng. Một lần chạy dài có cho mỗi cách tô màu với xác suất $1/30$ không?

::: example ex:mcmc-c5 (Một lần chạy trên chu trình có năm đỉnh)
Chúng tôi chạy quy tắc này trong $20$ bước từ $ababc$, với bộ sinh `rand.NewPCG(2026, 90)` của Go trong chương trình `TestNumbersOpening` ở `examples/D15/mcmc`. Trong $17$ bước, cách tô màu không đổi. Hoặc hai láng giềng của đỉnh được chọn có màu khác nhau, hoặc lần rút lại cho màu cũ. Bước $7$ chọn đỉnh $3$ và cho $abcbc$, bước $18$ lại cho $ababc$, và bước $19$ cho $acabc$. Vậy lần chạy chỉ gặp ba cách tô màu.
:::

Một lần chạy dài hơn cũng không giúp được nhiều. Hãy đọc cách tô màu vòng quanh chu trình, và viết $+1$ cho một bước từ $a$ sang $b$, từ $b$ sang $c$ hay từ $c$ sang $a$, và $-1$ cho một bước theo chiều ngược lại. Tổng của năm bước là $\pm 3$ (nó là một bội của $3$ và là số lẻ), và số vòng quấn là tổng này chia cho $3$. Một đỉnh chỉ có thể đổi màu nếu hai láng giềng của nó có cùng một màu. Khi đó bước đi vào $v$ và bước đi ra khỏi $v$ có dấu ngược nhau, và phép đổi màu hoán đổi chúng. Vậy số vòng quấn không bao giờ thay đổi.

::: example ex:mcmc-c5-classes (Hai lớp mười lăm cách tô màu)
Với $ababc$, các bước là $+1, -1, +1, +1, +1$, và số vòng quấn là $1$. Một cách tô màu có số vòng quấn $1$ có bốn bước $+1$ và một bước $-1$. Có $5$ chỗ cho bước $-1$ và $3$ màu cho đỉnh $1$, nên $15$ cách tô màu có số vòng quấn $1$, và $15$ cách có số vòng quấn $-1$. Chương trình tìm thấy rằng xích có đúng hai lớp đóng, là hai tập $15$ cách tô màu này (@fig:mcmc-c5). Một lần chạy bắt đầu tại $ababc$ không bao giờ gặp $acbac$.
:::

Với $4$ màu trở lên, vấn đề này biến mất. Trên $C_5$ với $5$ màu, có $4^5 - 4 = 1020$ cách tô màu đúng, và xích đi được từ mỗi cách tô màu đến mọi cách tô màu khác. @sec:mcmc-rules chứng minh điều này cho mọi đồ thị khi có đủ màu. Khi đó xích hội tụ về phân phối đều, theo định lý hội tụ của P1 (@thm:markov-convergence). Câu hỏi thật sự là xích hội tụ nhanh đến mức nào. Chương trình tìm thấy rằng sau $13$ bước, phân phối của trạng thái cách phân phối đều không quá $1/4$ theo biến phân toàn phần, từ mọi điểm xuất phát. @sec:mcmc-colourings chứng minh một cận $45$ bước, và phương pháp của chứng minh cũng dùng được cho các đồ thị lớn.

Chương này dựng các xích loại này cho nhiều phân phối (@sec:mcmc-rules), chặn trên các thời gian trộn của chúng (@sec:mcmc-path-coupling, @sec:mcmc-colourings, @sec:mcmc-hardcore) và chặn dưới chúng (@sec:mcmc-bottleneck), và cho các mẫu chính xác (@sec:mcmc-cftp).

::: check chk:mcmc-opening

1. Số vòng quấn của $abcbc$ là bao nhiêu? Quy tắc có thể đi từ $abcbc$ sang $acbcb$ không?
:::
