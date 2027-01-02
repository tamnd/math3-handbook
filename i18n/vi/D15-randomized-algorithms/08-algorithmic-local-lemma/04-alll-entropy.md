---
title: "Thủ tục Fix của Moser và nén entropy"
source: content/D15-randomized-algorithms/08-algorithmic-local-lemma/04-alll-entropy.md
source_hash: "0b2e949e"
translator: agent
reviewed_by: ""
---

Bây giờ cho $\varphi$ là một công thức ở dạng chuẩn hội với các biến $x_1, \dots, x_n$ và các mệnh đề tuyển $C_1, \dots, C_m$. Mỗi mệnh đề tuyển có $k$ literal với $k$ biến khác nhau. Một mệnh đề tuyển $C$ sai dưới đúng một trong $2^k$ phép gán các biến của nó. Với một mệnh đề tuyển $C$, gọi $\Gamma[C]$ là danh sách các mệnh đề tuyển có chung một biến với $C$, kể cả chính $C$, theo thứ tự chỉ số của chúng. Với công thức vòng, $\Gamma[C_1] = (C_1, C_2, C_8)$ và $\Gamma[C_5] = (C_4, C_5, C_6)$.

## Thủ tục

Thủ tục của Moser lấy mẫu lại một mệnh đề tuyển sai $C$, rồi sửa, bằng các lần gọi bên trong lần gọi đó, mọi mệnh đề tuyển của $\Gamma[C]$ mà các giá trị mới đã làm sai. Trong khi chạy, nó viết ra một bản ghi gồm các bit. Gọi $b$ là một số với $2^b \ge |\Gamma[C]|$ với mọi mệnh đề tuyển $C$. Vị trí của một mệnh đề tuyển trong một danh sách $\Gamma[C]$ là một số từ $0$ đến $|\Gamma[C]| - 1$, và nó được viết ở hệ nhị phân bằng $b$ bit.

::: algorithm alg:alll-fix (Thủ tục Fix của Moser) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Đầu vào: một công thức $\varphi$ với các danh sách $\Gamma[C]$, và số $b$. Đầu ra: các giá trị của $x_1, \dots, x_n$ thỏa mãn $\varphi$, và một bản ghi gồm các bit.

Thủ tục chính Solve:

1. Gán cho mỗi biến giá trị $0$ hoặc $1$, độc lập và đều.
2. Lần lượt với $i = 1, \dots, m$: nếu $C_i$ sai, viết $1$ và gọi Fix$(C_i)$; nếu không, viết $0$.
3. Trả về các giá trị và bản ghi.

Thủ tục Fix$(C)$:

1. Gán cho $k$ biến của $C$ các giá trị mới, độc lập và đều.
2. Chừng nào còn một mệnh đề tuyển của $\Gamma[C]$ sai: gọi $D$ là mệnh đề tuyển đầu tiên như vậy trong $\Gamma[C]$, viết $1$ và vị trí của $D$ trong $\Gamma[C]$ bằng $b$ bit, rồi gọi Fix$(D)$.
3. Viết $0$ và trả về.
:::

Các phương thức `Solve` và `fix` của chương trình `lll.go` trong `examples/D15/lll` làm theo thuật toán này. Trong chương trình, các mệnh đề tuyển được đánh số từ $0$, bản ghi là lát cắt `Log`, và `Limit` dừng một lần chạy ngay sau khi một lần gọi cho trước đã rút các giá trị của nó. Chúng ta dùng cách dừng này trong chứng minh dưới đây.

Một lần gọi có thể làm sai những mệnh đề tuyển đang đúng, nhưng chỉ các mệnh đề tuyển trong danh sách của chính nó, và nó sửa chúng trước khi trả về. Đây là bất biến của thủ tục.

::: proposition prop:alll-fix-invariant (Một lần gọi Fix giữ được gì) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Nếu một lần gọi Fix$(C)$ trả về, thì lúc trả về, mệnh đề tuyển $C$ đúng, và mỗi mệnh đề tuyển đã đúng khi lần gọi bắt đầu thì vẫn đúng khi lần gọi trả về. Nếu Solve dừng, các giá trị của nó thỏa mãn $\varphi$.
:::

::: proof
Một lần gọi có trả về thì thực hiện hữu hạn lần gọi bên trong nó. Chúng ta quy nạp theo số này. Mỗi lần gọi Fix$(D)$ bên trong Fix$(C)$ đều trả về và thực hiện ít lần gọi bên trong hơn, nên theo giả thiết quy nạp, nó giữ đúng mỗi mệnh đề tuyển đã đúng khi nó bắt đầu.

Lần gọi Fix$(C)$ chỉ trả về khi mọi mệnh đề tuyển của $\Gamma[C]$ đều đúng. Vì $C$ nằm trong $\Gamma[C]$, mệnh đề tuyển $C$ đúng khi trả về. Bây giờ cho $D'$ là một mệnh đề tuyển đã đúng khi lần gọi bắt đầu. Nếu $D'$ nằm trong $\Gamma[C]$, nó đúng khi trả về, vì toàn bộ $\Gamma[C]$ đều đúng. Nếu không, $D'$ không có biến chung nào với $C$, nên các giá trị mới của bước 1 giữ nó đúng. Khi đó mỗi lần gọi bên trong bắt đầu với $D'$ đúng và giữ nó đúng. Vậy $D'$ đúng khi trả về.

Với Solve, chúng ta chứng minh bằng quy nạp theo $i$ rằng $C_1, \dots, C_i$ đúng sau lượt của $i$. Nếu $C_i$ đúng ở lượt của nó, không có gì thay đổi. Nếu không, Fix$(C_i)$ làm $C_i$ đúng và giữ $C_1, \dots, C_{i-1}$ đúng. Sau lượt của $m$, mọi mệnh đề tuyển đều đúng.
:::

Vậy Fix là một thuật toán Las Vegas: khi Solve dừng, đầu ra của nó đúng. Chỉ có số lần gọi Fix, ký hiệu $T$, là ngẫu nhiên.

::: example ex:alll-fix-run (Fix trên vòng)
Chạy Solve trên công thức vòng với $b = 2$, vì mỗi danh sách $\Gamma[C_i]$ có $3$ mệnh đề tuyển, và với các bit của `rand.NewPCG(2026, 50)` trong @ex:alll-ring-run. Các danh sách chúng ta cần là $\Gamma[C_1] = (C_1, C_2, C_8)$, $\Gamma[C_2] = (C_1, C_2, C_3)$ và $\Gamma[C_5] = (C_4, C_5, C_6)$.

1. Mệnh đề tuyển $C_1$ sai ở lượt của nó. Solve viết $1$, và lần gọi 1, Fix$(C_1)$, rút $111$. Bây giờ $C_2$ sai, ở vị trí $1$ của $\Gamma[C_1]$. Lần gọi 1 viết $1$ và $01$, và lần gọi 2, Fix$(C_2)$, rút $110$ cho $(x_3, x_4, x_5)$. Toàn bộ $\Gamma[C_2]$ đều đúng, nên lần gọi 2 viết $0$. Toàn bộ $\Gamma[C_1]$ đều đúng, nên lần gọi 1 viết $0$.
2. Các mệnh đề tuyển $C_2$, $C_3$ và $C_4$ đúng ở lượt của chúng, và Solve viết $000$.
3. Mệnh đề tuyển $C_5$ sai. Solve viết $1$, và lần gọi 3 rút $100$, tức là các giá trị cũ. Mệnh đề tuyển $C_5$ ở vị trí $1$ của $\Gamma[C_5]$, nên lần gọi 3 viết $101$, và lần gọi 4 rút $110$. Sau đó các lần gọi 4 và 3 mỗi lần viết một $0$, và Solve viết $000$ cho $C_6$, $C_7$ và $C_8$.

Bản ghi là $1\,101\,0\,0\,000\,1\,101\,0\,0\,000$, gồm $18$ bit. Các lần gọi được thực hiện trên $C_1, C_2, C_5, C_5$, như trong lần chạy của @ex:alll-ring-run, và các giá trị cuối cùng là `1111000111000100`. @fig:alll-fix vẽ các lần gọi thành một cây.
:::

::: figure fig:alll-fix {fig=d15-alll-fix width=0.8}
Lần chạy của @ex:alll-fix-run. Hàng trên cùng là Solve, với bit mà nó viết ở lượt của mỗi mệnh đề tuyển. Bên dưới là bốn lần gọi Fix, được đánh số theo thứ tự của chúng. Mỗi cạnh từ một lần gọi tới một lần gọi bên trong nó mang bit $1$ và vị trí trong danh sách, và mỗi lần gọi viết $0$ khi nó trả về.
:::

Bây giờ hãy dừng cùng lần chạy đó ngay sau khi lần gọi 4 đã rút các giá trị của nó. Bản ghi đến lúc đó là `1101000001101`, gồm $13$ bit, và các giá trị là `1111000111000100`. Từ hai xâu này, chúng ta có thể dựng lại mọi bit mà lần chạy đã đọc.

1. Đọc bản ghi theo cách Solve và Fix viết nó. Các bit $1$, $1\,01$, $0$, $0$ là một lần gọi trên $C_1$, một lần gọi trên vị trí $1$ của $\Gamma[C_1]$, tức là $C_2$, và các điểm kết thúc của các lần gọi 2 và 1. Tiếp theo $000$ là ba lượt, và $1$, $1\,01$ là một lần gọi trên $C_5$ và một lần gọi trên vị trí $1$ của $\Gamma[C_5]$, tức là $C_5$.
2. Đi ngược từ lần gọi 4. Mỗi lần gọi chỉ được thực hiện khi mệnh đề tuyển của nó sai, và không giá trị nào thay đổi giữa phép kiểm tra này và lần rút. Vậy trước lần gọi 4, $(x_9, x_{10}, x_{11})$ là $100$, các giá trị làm $C_5$ sai, và lần gọi 4 đã rút các giá trị hiện tại $110$. Tương tự, lần gọi 3 đã rút $100$, và trước nó các giá trị cũng là $100$. Lần gọi 2 đã rút $110$ cho $(x_3, x_4, x_5)$, và trước nó các biến này là $100$. Lần gọi 1 đã rút $111$, và trước nó $(x_1, x_2, x_3)$ là $100$.

Vậy giá trị ban đầu là `1000000110000100`, và các lần gọi đã rút $111$, $110$, $100$ và $110$. Mã ở đây có $13 + 16 = 29$ bit cho $16 + 12 = 28$ bit ngẫu nhiên, nên nó không nén được gì. Vòng có các danh sách $3$ mệnh đề tuyển, quá nhiều với $k = 3$. Định lý dưới đây cần các danh sách ngắn đến mức mỗi lần gọi viết ít bit hơn số bit nó đọc.

## Định lý

Trong một lần chạy được dừng ngay sau khi lần gọi $t$ đã rút các giá trị của nó, gọi $R$ là bản ghi đến lúc đó và gọi $x$ là các giá trị ở thời điểm đó. Gọi $\operatorname{code}(r)$ là xâu $R$, theo sau là $n$ bit của $x$, trong đó $r$ là xâu các bit mà lần chạy đã đọc.

::: theorem thm:alll-entropy-compression (Định lý của Moser qua nén entropy) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Cho $k \ge 3$, và giả sử mỗi mệnh đề tuyển của $\varphi$ có chung biến với nhiều nhất $2^{k-3} - 1$ mệnh đề tuyển khác. Chạy Solve với $b = k - 3$ trên các bit ngẫu nhiên đều, và gọi $T$ là số lần gọi Fix. Khi đó với mọi số nguyên $t \ge m$,

$$
\mathbb{P}(T \ge t) < 2^{m - t}.
$$

Vậy $T$ hữu hạn với xác suất $1$, $\mathbb{E}\,T < m + 1$, Solve trả về các giá trị thỏa mãn $\varphi$, và $\varphi$ thỏa được.
:::

Mỗi danh sách $\Gamma[C]$ có nhiều nhất $2^{k-3}$ mệnh đề tuyển, nên các vị trí của nó vừa với $b = k - 3$ bit. Một lần gọi đọc $k$ bit, và nó viết nhiều nhất $1 + (k - 3) + 1 = k - 1$ bit. Nó tiết kiệm được một bit, và chừng đó là đủ. Cách chặn thời gian chạy của một thuật toán như thế này gọi là **nén entropy**: một lần chạy dài sẽ cho một mã ngắn của các bit ngẫu nhiên của nó.

Chứng minh có bốn bước.

1. Dừng lần chạy ngay sau lần gọi $t$, và lấy mã là $\operatorname{code}(r)$.
2. Chứng minh rằng mã là đơn ánh: có thể dựng lại các bit $r$ từ nó.
3. Đếm số bit của mã.
4. Áp dụng @lem:alll-incompressible, và lấy tổng theo $t$.

::: proof
Cố định một số nguyên $t \ge 1$. Solve đọc $n$ bit lúc bắt đầu và mỗi lần gọi đọc $k$ bit, nên một lần chạy có $T \ge t$ đã đọc $N = n + tk$ bit khi lần gọi $t$ đã rút các giá trị của nó. Việc $T \ge t$ có xảy ra hay không được quyết định bởi $N$ bit đầu tiên. Gọi $B_t \subseteq \{0, 1\}^N$ là tập các dãy $N$ bit đầu tiên của các lần chạy có $T \ge t$. Với $r \in B_t$, dừng lần chạy ngay sau khi lần gọi $t$ đã rút các giá trị của nó, và lập $\operatorname{code}(r)$.

Bước 2. Cho $r \in B_t$. $n$ bit cuối của $\operatorname{code}(r)$ là các giá trị $x$, và phần còn lại là bản ghi $R$. Đọc $R$ từ đầu, như trong @ex:alll-fix-run. Ở mức ngoài cùng, bit cho lượt của $C_i$ là $0$, hoặc là $1$ và mở đầu một lần gọi trên $C_i$. Bên trong một lần gọi trên $C$, bit $0$ kết thúc lần gọi, còn bit $1$ cùng $b$ bit tiếp theo mở đầu một lần gọi trên mệnh đề tuyển ở vị trí đó của $\Gamma[C]$. Vậy $R$ cho các mệnh đề tuyển $D_1, \dots, D_t$ của các lần gọi, theo thứ tự. Bây giờ lần lượt lấy $s = t, t - 1, \dots, 1$. Lần gọi $s$ chỉ được thực hiện khi $D_s$ sai, và không giá trị nào thay đổi giữa phép kiểm tra này và lần rút của lần gọi $s$. Chỉ một phép gán $k$ biến của $D_s$ làm $D_s$ sai. Vậy các bit mà lần gọi $s$ đã rút là các giá trị hiện tại của các biến của $D_s$, và các giá trị trước lần rút là các giá trị hiện tại với $D_s$ được làm cho sai. Cuối cùng chúng ta có $n$ giá trị ban đầu và $tk$ bit đã rút, và gộp lại chúng chính là $r$. Vậy $\operatorname{code}$ là đơn ánh trên $B_t$.

Bước 3. Mức ngoài cùng viết một bit cho mỗi lượt mà nó đi tới, nhiều nhất $m$ bit. Mỗi lần gọi bên trong một lần gọi tốn $1 + b = k - 2$ bit. Lần gọi 1 do Solve thực hiện, nên có nhiều nhất $t - 1$ lần gọi nằm bên trong các lần gọi. Mỗi lần gọi có trả về viết một bit $0$, và lần gọi $t$ chưa trả về, nên có nhiều nhất $t - 1$ bit loại này. Do đó

$$
\begin{aligned} |\operatorname{code}(r)| &\le n + m + (t - 1)(k - 2) + (t - 1) \\ &= N - (t - m) - (k - 1) < N - (t - m). \end{aligned}
$$

Bước 4. Cho $t \ge m$, để $c = t - m \ge 0$. Theo bước 3, biến cố $T \ge t$ là biến cố $r \in B_t$ và $|\operatorname{code}(r)| < N - c$. $N$ bit đầu tiên của một dãy đều thì phân phối đều trên $\{0, 1\}^N$, nên @lem:alll-incompressible cho $\mathbb{P}(T \ge t) < 2^{m-t}$. Số này dần tới $0$, nên $\mathbb{P}(T = \infty) = 0$. Khi đó

$$
\mathbb{E}\,T = \sum_{t \ge 1} \mathbb{P}(T \ge t) < m + \sum_{j \ge 1} 2^{-j} = m + 1,
$$

vì mỗi số hạng trong $m$ số hạng đầu tiên không quá $1$. Với xác suất $1$, lần chạy thực hiện hữu hạn lần gọi, nên Solve dừng, và theo @prop:alll-fix-invariant các giá trị của nó thỏa mãn $\varphi$. Vậy $\varphi$ thỏa được.
:::

Thời gian của một lần chạy nhiều hơn số lần gọi của nó. Mỗi lần đi qua bước 2 của Fix kiểm tra nhiều nhất $2^{k-3}$ mệnh đề tuyển, và nó kết thúc bằng một lần gọi hoặc bằng việc trả về. Vậy một lần chạy có nhiều nhất $2T$ lần đi qua như vậy, và nhiều nhất $m + 2^{k-2}\,T$ phép kiểm tra mệnh đề tuyển. Trung bình của số phép kiểm tra không quá $m + 2^{k-2}(m + 1)$.

::: example ex:alll-k10 (Một công thức với $k = 10$)
Hàm `RandomCNF` rút một mệnh đề tuyển gồm $10$ biến ngẫu nhiên khác nhau với các dấu ngẫu nhiên. Nó rút lại một mệnh đề tuyển nếu mệnh đề tuyển đó sẽ gặp hơn $127 = 2^7 - 1$ mệnh đề tuyển khác, hoặc nếu khi đó một mệnh đề tuyển khác sẽ gặp hơn $127$ mệnh đề tuyển. Với `rand.NewPCG(2026, 10)`, hàm cho một công thức với $n = 1200$ biến và $m = 1024$ mệnh đề tuyển. Danh sách $\Gamma[C]$ dài nhất của nó có $110$ mệnh đề tuyển, nên $b = 7$.

Một lần gọi đọc $10$ bit và viết nhiều nhất $9$ bit. Bước 3 của chứng minh cho $|\operatorname{code}(r)| \le 2215 + 9t$, và lần chạy đã đọc $N = 1200 + 10t$ bit. Hai đường này cắt nhau tại $t = 1015$, như @fig:alll-bits cho thấy. Chương trình `TestNumbersK10` chạy Solve với các bit của `rand.NewPCG(2026, 105)`. Có hai mệnh đề tuyển sai ở lượt của chúng, và mỗi lần gọi trong hai lần gọi làm mệnh đề tuyển của nó đúng ngay lập tức. Vậy bản ghi có $1024 + 2 = 1026$ bit, và lần chạy đọc $1200 + 2 \cdot 10 = 1220$ bit.
:::

::: figure fig:alll-bits {fig=d15-alll-bits width=0.8}
Công thức của @ex:alll-k10 với $n = 1200$ và $m = 1024$, với số bit tính theo nghìn. Nét liền là số $1200 + 10t$ bit đã đọc khi lần gọi $t$ đã rút các giá trị của nó. Nét đứt là cận $2215 + 9t$ của mã. Hai đường cắt nhau tại $t = 1015$, và bên phải điểm này, mã ngắn hơn số bit mà nó mã hóa.
:::

Chương trình `TestFixRandom` kiểm tra định lý trên các công thức ngẫu nhiên. Với mỗi $k = 6, \dots, 10$, nó lấy $d = 2^{k-3} - 1$, $m = 2^k$ và $n = \lfloor k^2 m / \lfloor 2d/3 \rfloor \rfloor$, để trung bình một mệnh đề tuyển gặp khoảng $2d/3$ mệnh đề tuyển khác. Nó rút $1000$ công thức bằng `RandomCNF`, và chạy Solve một lần trên mỗi công thức. Mọi công thức và mọi bit đều đến từ một bộ sinh, `rand.NewPCG(2026, 84)`. Một lần gọi gốc là một lần gọi do Solve thực hiện.

| $k$ | $n$ | $m$ | lần gọi | lần gọi gốc | $T$ lớn nhất | $T$ trung bình (95%) |
| --- | --- | --- | --- | --- | --- | --- |
| $6$ | $576$ | $64$ | $1037$ | $985$ | $6$ | $1.0370 \pm 0.0661$ |
| $7$ | $627$ | $128$ | $1053$ | $995$ | $6$ | $1.0530 \pm 0.0652$ |
| $8$ | $819$ | $256$ | $1022$ | $952$ | $6$ | $1.0220 \pm 0.0660$ |
| $9$ | $987$ | $512$ | $1008$ | $962$ | $6$ | $1.0080 \pm 0.0645$ |
| $10$ | $1219$ | $1024$ | $1024$ | $966$ | $5$ | $1.0240 \pm 0.0652$ |

Mọi lần chạy đều trả về các giá trị thỏa mãn công thức của nó. Với mọi lần chạy, phép thử đã dựng lại các bit từ mã tại $t = T$, như trong bước 2 của chứng minh, và với $20$ lần chạy đầu tiên của mỗi $k$, phép thử còn dựng lại tại mọi $t \le T$. Trong mọi trường hợp, các bit đều được dựng lại đúng.

Bài báo của Moser chứng minh định lý với $2^{k-5}$ thay cho $2^{k-3}$ [@moser2009]. Dạng với $2^{k-3}$ là dạng trong bài nói của ông tại STOC 2009, theo lời thuật lại của Fortnow [@fortnow2009kolmogorov], và Tao đưa ra một chứng minh mạnh ngang như vậy [@tao2009entropy]. Sau đó Moser và Tardos đưa ra một thuật toán nhanh cho bổ đề đầy đủ, với các cây chứng kiến của D4 Chương 5 (@thm:lll-moser-tardos) [@mosertardos2010].

::: check chk:alll-entropy

1. Trong @ex:alll-fix-run, giả sử lần gọi 3 đã rút $110$ thay cho $100$. Khi đó bản ghi đầy đủ là gì, và nó có bao nhiêu bit?
:::
