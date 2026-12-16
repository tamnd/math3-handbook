---
title: "Độ phân tán của một trung bình mẫu"
source: content/S22-statistics/08-sampling-distributions/04-sdi-mean.md
source_hash: "4b0767fc"
translator: agent
reviewed_by: ""
---

Một tỉ lệ mẫu là trung bình của các số 0 và 1. Nhiều câu hỏi nói về những số khác: chiều cao, khối lượng, thời gian, điểm số. Với chúng, ta dùng trung bình mẫu $\bar{x}$. Trong mục này, ta tìm tâm và độ phân tán của phân phối mẫu của nó, bằng cùng phương pháp như ở Mục 3.

## Một lần rút từ một tổng thể

Cho một tổng thể có $N$ phần tử với các giá trị $v_1, v_2, \ldots, v_N$. Như ở Chương 3, trung bình của nó là $\mu = \frac{v_1 + \cdots + v_N}{N}$, và độ lệch chuẩn $\sigma$ của nó là căn bậc hai của $\frac{(v_1 - \mu)^2 + \cdots + (v_N - \mu)^2}{N}$.

::: proposition prop:sdi-one-draw (Một lần rút)
Gọi $X$ là giá trị của một phần tử được rút ngẫu nhiên từ tổng thể, mỗi phần tử có xác suất $\frac{1}{N}$. Khi đó $E(X) = \mu$ và $\operatorname{Var}(X) = \sigma^2$.
:::

::: proof
$X$ nhận giá trị $v_k$ trên kết quả “rút được phần tử $k$”, có xác suất $\frac1N$. Vậy $E(X) = \frac{v_1}{N} + \cdots + \frac{v_N}{N} = \mu$. Tương tự, $\operatorname{Var}(X) = E\big((X - \mu)^2\big) = \frac{(v_1 - \mu)^2}{N} + \cdots + \frac{(v_N - \mu)^2}{N} = \sigma^2$.
:::

Vậy trung bình và độ lệch chuẩn của tổng thể ở Chương 3 là giá trị kỳ vọng và độ lệch chuẩn của một lần rút ngẫu nhiên. Ở đây ta dùng số chia $N$, vì ta biết toàn bộ tổng thể.

## Một mẫu gồm $n$ lần rút

::: theorem thm:sdi-mean (Tâm và độ phân tán của một trung bình mẫu)
Gọi $\bar{x}$ là trung bình của một mẫu ngẫu nhiên cỡ $n$, rút có hoàn lại từ một tổng thể có trung bình $\mu$ và độ lệch chuẩn $\sigma$. Khi đó
$$ E(\bar{x}) = \mu \quad \text{và} \quad \operatorname{SE}(\bar{x}) = \frac{\sigma}{\sqrt{n}} . $$
:::

::: proof
Gọi $X_i$ là giá trị của lần rút thứ $i$. Các lần rút độc lập, nên $X_1, \ldots, X_n$ độc lập, và theo @prop:sdi-one-draw, mỗi biến có $E(X_i) = \mu$ và $\operatorname{Var}(X_i) = \sigma^2$. Khi đó $\bar{x} = \frac{1}{n}(X_1 + \cdots + X_n)$. Theo tính tuyến tính của kỳ vọng, $E(\bar{x}) = \frac{n\mu}{n} = \mu$. Theo @thm:sdi-variance-sum và $\operatorname{Var}(cX) = c^2\operatorname{Var}(X)$,
$$ \operatorname{Var}(\bar{x}) = \frac{1}{n^2}(\sigma^2 + \cdots + \sigma^2) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n} . $$
Sai số chuẩn là căn bậc hai, $\frac{\sigma}{\sqrt{n}}$.
:::

Với các giá trị 0 và 1 có tỉ lệ số 1 là $p$, ta có $\mu = p$ và $\sigma^2 = p(1 - p)^2 + (1 - p)p^2 = p(1 - p)$. Vậy @thm:sdi-proportion là trường hợp đặc biệt của @thm:sdi-mean cho các số 0 và 1. Luật căn bậc hai cũng đúng cho trung bình: mẫu gấp bốn lần cho sai số chuẩn bằng một nửa.

::: example ex:sdi-die (Trung bình của 25 lần gieo)
Một lần gieo một con xúc xắc cân đối là một lần rút từ tổng thể $1, 2, 3, 4, 5, 6$. Ở đây $\mu = 3.5$ và $\sigma^2 = \frac{(2.5^2 + 1.5^2 + 0.5^2) \cdot 2}{6} = \frac{35}{12} \approx 2.917$, nên $\sigma \approx 1.708$. Trung bình của 25 lần gieo có giá trị kỳ vọng 3.5 và $\operatorname{SE}(\bar{x}) = \frac{1.708}{5} \approx 0.342$. Vậy trung bình của 25 lần gieo thường nằm giữa khoảng 3.2 và 3.8, dù một lần gieo đơn lẻ thường ra 1 hoặc 6.
:::

@fig:sdi-dice cho thấy các phân phối chính xác, tìm được bằng cách cộng xác suất của mọi tổng. Với $n = 2$ có 36 cặp đồng khả năng, và trung bình $\frac{7}{2}$ đến từ 6 cặp trong số đó. Phân phối phẳng của một lần gieo trở thành một tam giác với hai lần gieo, và gần như một hình chuông với năm lần gieo. Độ phân tán co lại theo $\frac{1.708}{\sqrt{n}}$.

::: figure fig:sdi-dice {fig=s22-sdi-dice width=1}
Phân phối mẫu chính xác của trung bình $n$ lần gieo một con xúc xắc cân đối: (a) $n = 1$, (b) $n = 2$, (c) $n = 5$. Cả ba đều có tâm tại 3.5. Các độ lệch chuẩn vào khoảng 1.71, 1.21 và 0.76.
:::

## Khi ta không biết $\sigma$

Công thức $\frac{\sigma}{\sqrt{n}}$ cần độ lệch chuẩn của tổng thể, vốn là một tham số. Trong thực tế, ta đặt độ lệch chuẩn mẫu $s$ vào chỗ của nó và dùng $\frac{s}{\sqrt{n}}$. Với các mẫu lớn, $s$ gần với $\sigma$. Chương 9 cho thấy cách hiệu chỉnh cho các mẫu nhỏ.

::: example ex:sdi-heights-se (Lại chiều cao)
Trong @ex:sdi-heights, một mẫu gồm 40 học sinh có $\bar{x} = 163.2$ cm và $s = 8.1$ cm. Sai số chuẩn của $\bar{x}$ vào khoảng $\frac{8.1}{\sqrt{40}} \approx 1.28$ cm. Vậy chiều cao trung bình của cả 1200 học sinh nhiều khả năng nằm trong phạm vi vài centimét quanh 163.2 cm, trong khi từng học sinh khác với nó khoảng 8 cm.
:::

## Rút không hoàn lại

Các cuộc khảo sát thực tế không hỏi cùng một người hai lần. Khi đó các lần rút không độc lập một cách chính xác. Trong một trường có 2000 học sinh với 800 học sinh đi bộ, học sinh rút đầu tiên là một học sinh đi bộ với xác suất $\frac{800}{2000} = 0.4$. Nếu học sinh đầu tiên đi bộ, học sinh thứ hai đi bộ với xác suất $\frac{799}{1999} \approx 0.3997$, gần như bằng nhau. Khi mẫu là một phần nhỏ của tổng thể, các lần rút gần như độc lập, và các công thức của chương này gần với sự thật. Khi rút không hoàn lại, sai số chuẩn thật nhỏ hơn một chút, vì không phần tử nào có thể xuất hiện hai lần.

::: pitfall
Đừng nhầm $\sigma$ với $\frac{\sigma}{\sqrt{n}}$. Độ lệch chuẩn $\sigma$ mô tả các phần tử đơn lẻ của tổng thể khác nhau bao nhiêu. Sai số chuẩn $\frac{\sigma}{\sqrt{n}}$ mô tả trung bình của các mẫu khác nhau bao nhiêu. Một mẫu lớn hơn làm sai số chuẩn nhỏ hơn, nhưng nó không làm thay đổi $\sigma$.
:::

::: check chk:sdi-mean
1. Khối lượng các quả táo ở một trang trại có $\mu = 150$ g và $\sigma = 20$ g. Tìm giá trị kỳ vọng và sai số chuẩn của khối lượng trung bình của 16 quả táo được rút ngẫu nhiên.
2. Mẫu ở câu 1 phải lớn bao nhiêu để có sai số chuẩn 2 g?
3. Một tổng thể là $0, 0, 1, 1$, với các giá trị 0 và 1 cho các phần tử. Tìm $\mu$ và $\sigma$, và sai số chuẩn của trung bình 2 lần rút có hoàn lại.
:::
