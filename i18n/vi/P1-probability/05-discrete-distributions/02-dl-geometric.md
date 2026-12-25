---
title: Phân phối hình học và phân phối nhị thức âm
source: content/P1-probability/05-discrete-distributions/02-dl-geometric.md
source_hash: "92a095c2"
translator: agent
reviewed_by: ""
---

Trong một trò chơi cờ bàn, bạn chỉ được xuất phát sau khi gieo được mặt sáu. Bạn đã gieo sáu lần, và chưa lần nào ra mặt sáu. Liệu mặt sáu đã “đến lượt” chưa? Nhiều người chơi cảm thấy như vậy. Mục này chỉ ra rằng cảm giác đó sai theo một nghĩa chính xác: thời gian chờ còn lại có cùng phân phối với thời gian chờ từ đầu. Phân phối của thời gian chờ là phân phối hình học, và việc nó không có trí nhớ là đặc trưng xác định nó.

## Lần thành công đầu tiên

Thực hiện các phép thử độc lập với xác suất thành công $p$, trong đó $0 < p \le 1$, và gọi $T$ là số thứ tự của phép thử có lần thành công đầu tiên. Biến cố $\{T = n\}$ đòi hỏi thất bại ở các phép thử $1, \ldots, n - 1$ và thành công ở phép thử $n$. Do tính độc lập, xác suất của nó là $(1 - p)^{n-1} p$. Chương 2 đã chỉ ra rằng $T$ hữu hạn với xác suất 1 (@sec:cp-first-head).

::: definition def:geometric (Phân phối hình học)
Cho $0 < p \le 1$. Một biến ngẫu nhiên $T$ có **phân phối hình học** với tham số $p$ nếu
$$ \mathbb{P}(T = n) = (1 - p)^{n - 1} p , \qquad n = 1, 2, 3, \ldots $$
Ta viết $T \sim \operatorname{Geom}(p)$.
:::

::: lean def:geometric
:::

Các xác suất tạo thành một cấp số nhân với công bội $1 - p$, do đó có tên gọi này. Tổng của chúng bằng $p / (1 - (1 - p)) = 1$ theo chuỗi hình học @eq:ser-geometric. Phần đuôi cũng có dạng đơn giản: $T > n$ nghĩa là $n$ phép thử đầu tiên đều thất bại, nên
$$ \mathbb{P}(T > n) = (1 - p)^n , \qquad n = 0, 1, 2, \ldots $$ {#eq:dl-geometric-tail}

::: proposition prop:dl-geometric-mean-variance (Kỳ vọng và phương sai của phân phối hình học)
Nếu $T \sim \operatorname{Geom}(p)$ thì $\mathbb{E}[T] = \dfrac{1}{p}$ và $\operatorname{Var}(T) = \dfrac{1 - p}{p^2}$.
:::

::: proof
Đặt $q = 1 - p$. Theo công thức đuôi (@prop:tail-formula) và @eq:dl-geometric-tail,
$$ \mathbb{E}[T] = \sum_{n \ge 1} \mathbb{P}(T \ge n) = \sum_{n \ge 1} q^{n-1} = \frac{1}{1 - q} = \frac1p . $$
Với phương sai, lấy đạo hàm hai lần chuỗi lũy thừa $\sum_{n \ge 0} x^n = (1 - x)^{-1}$ trên $(-1, 1)$, từng số hạng một (@thm:power-series-differentiable): $\sum_{n \ge 2} n(n-1) x^{n-2} = 2 (1 - x)^{-3}$. Với $x = q$, ta được
$$ \mathbb{E}[T(T-1)] = \sum_{n \ge 2} n(n-1) q^{n-1} p = pq \cdot \frac{2}{p^3} = \frac{2q}{p^2} . $$
Vậy $\operatorname{Var}(T) = \mathbb{E}[T(T-1)] + \mathbb{E}[T] - \mathbb{E}[T]^2 = \frac{2q}{p^2} + \frac{p}{p^2} - \frac{1}{p^2} = \frac{q}{p^2}$, vì $2q + p - 1 = q$. Với $p = 1$, hai vế của khẳng định lần lượt là 1 và 0.
:::

::: lean prop:dl-geometric-mean-variance
:::

Một con xúc xắc cân đối cần trung bình 6 lần gieo để ra mặt sáu đầu tiên, và độ lệch chuẩn của thời gian chờ là $\sqrt{30} \approx 5.5$ lần gieo. Độ phân tán khá lớn: theo @eq:dl-geometric-tail, khả năng 12 lần gieo không ra mặt sáu nào là $(\frac56)^{12} \approx 0.11$.

## Không có trí nhớ

Bây giờ quay lại trò chơi cờ bàn. Biết rằng $m$ lần gieo đầu tiên không ra mặt sáu, khả năng $n$ lần gieo tiếp theo cũng không ra mặt sáu là bao nhiêu?

::: definition def:memoryless (Không nhớ)
Một biến ngẫu nhiên $T$ nhận giá trị trong $\{1, 2, 3, \ldots\}$ là **không nhớ** nếu
$$ \mathbb{P}(T > m + n \mid T > m) = \mathbb{P}(T > n) $$
với mọi số nguyên $m, n \ge 0$ thỏa $\mathbb{P}(T > m) > 0$.
:::

::: lean def:memoryless
:::

::: theorem thm:geometric-memoryless (Phân phối hình học không có trí nhớ)
Nếu $T \sim \operatorname{Geom}(p)$ với $0 < p < 1$ thì $T$ không nhớ. Hơn nữa, với $m \ge 0$, phân phối có điều kiện của $T - m$ khi biết $T > m$ lại là $\operatorname{Geom}(p)$.
:::

::: proof
Đặt $q = 1 - p$. Biến cố $\{T > m + n\}$ nằm trong $\{T > m\}$, nên theo @eq:dl-geometric-tail
$$ \mathbb{P}(T > m + n \mid T > m) = \frac{\mathbb{P}(T > m + n)}{\mathbb{P}(T > m)} = \frac{q^{m+n}}{q^m} = q^n = \mathbb{P}(T > n) . $$
Với khẳng định thứ hai, lấy $k \ge 1$. Khi đó $\mathbb{P}(T - m = k \mid T > m) = \mathbb{P}(T = m + k) / \mathbb{P}(T > m) = q^{m+k-1} p / q^m = q^{k-1} p$.
:::

::: lean thm:geometric-memoryless
:::

Vậy sau sáu lần gieo không ra mặt sáu, khả năng sáu lần gieo tiếp theo không ra mặt sáu là $(\frac56)^6 \approx 0.33$, giống như lúc bắt đầu. Con xúc xắc không có trí nhớ, và thời gian chờ bắt đầu lại từ đầu sau mỗi lần thất bại. @fig:dl-geometric minh họa điều này bằng hình: cắt bỏ $m$ cột đầu tiên, dịch phần còn lại sang trái $m$ vị trí và kéo giãn chúng theo hệ số $1 / \mathbb{P}(T > m)$. Kết quả là phân phối ban đầu. Trong các phân phối trên $\{1, 2, 3, \ldots\}$, chỉ có các phân phối hình học có tính chất này (@exr:dl-memoryless-characterization).

::: figure fig:dl-geometric {fig=p1-geometric width=1}
Phân phối hình học với $p = 0.3$. (a) Các xác suất $\mathbb{P}(T = n) = 0.7^{n-1} \cdot 0.3$; các cột với $n > 3$ được tô đậm hơn. (b) Các cột đậm dịch sang trái 3 vị trí và chia cho $\mathbb{P}(T > 3) = 0.343$: chúng cho phân phối của $T - 3$ khi biết $T > 3$, và chúng trùng với các cột của hình (a).
:::

Một phản ví dụ: tuổi thọ tính theo năm của một chiếc lốp ô tô. Một chiếc lốp đã chạy năm năm thì bị mòn, và nó dễ hỏng trong năm tới hơn một chiếc lốp mới. Tuổi thọ của nó có trí nhớ. Phân phối hình học và người anh em liên tục của nó, phân phối mũ ở Chương 6, phù hợp với thời gian chờ của các biến cố không bị lão hóa. Các ví dụ là một mặt sáu trên con xúc xắc, một lỗi từ một cỗ máy không bị hao mòn, và sự phân rã của một nguyên tử.

## Lần thành công thứ r

Cố định một số nguyên $r \ge 1$, và gọi $N_r$ là số thứ tự của phép thử có lần thành công thứ $r$. Vậy $N_1 = T$. Biến cố $\{N_r = n\}$, với $n \ge r$, đòi hỏi đúng $r - 1$ lần thành công trong $n - 1$ phép thử đầu tiên và một lần thành công ở phép thử $n$. Hai biến cố này phụ thuộc vào các phép thử khác nhau, nên chúng độc lập, và
$$ \mathbb{P}(N_r = n) = \binom{n-1}{r-1} p^{r-1} (1 - p)^{n - r} \cdot p . $$

::: definition def:negative-binomial (Phân phối nhị thức âm)
Cho $r \ge 1$ là một số nguyên và $0 < p \le 1$. Một biến ngẫu nhiên $N$ có **phân phối nhị thức âm** với các tham số $r$ và $p$ nếu
$$ \mathbb{P}(N = n) = \binom{n - 1}{r - 1} p^r (1 - p)^{n - r} , \qquad n = r, r + 1, r + 2, \ldots $$
Ta viết $N \sim \operatorname{NegBin}(r, p)$.
:::

::: lean def:negative-binomial
:::

Vì sao tổng các số này bằng 1? Các biến cố $\{N_r = n\}$ với $n \ge r$ rời nhau, và hợp của chúng là biến cố có ít nhất $r$ lần thành công. Các biến cố thành công $H_1, H_2, \ldots$ độc lập và $\sum_n \mathbb{P}(H_n) = \infty$. Vậy theo bổ đề Borel và Cantelli thứ hai (@thm:borel-cantelli-second), vô số lần thành công xảy ra với xác suất 1, và hợp đó có xác suất 1. Tên gọi đến từ một chuỗi: đẳng thức $\sum_{n \ge r} \binom{n-1}{r-1} q^{n-r} = (1 - q)^{-r}$ là chuỗi nhị thức của @thm:binomial-series với số mũ âm $-r$.

::: proposition prop:dl-negative-binomial-sum (Lần thành công thứ r là tổng của r thời gian chờ) {lean="none: thư viện này lấy luật Geom(p) của mỗi thời gian chờ làm giả thiết, và chỉ chứng minh tổng cùng kỳ vọng của nó"}
Đặt $G_1 = N_1$ và $G_j = N_j - N_{j-1}$ với $j \ge 2$ là các thời gian chờ giữa hai lần thành công liên tiếp. Mỗi $G_j$ có phân phối $\operatorname{Geom}(p)$. Vậy $N_r = G_1 + \cdots + G_r$ và $\mathbb{E}[N_r] = r / p$.
:::

::: proof
Cho $j \ge 2$, $m \ge 1$ và $k \ge 1$. Biến cố $\{N_{j-1} = m\}$ phụ thuộc vào các phép thử $1, \ldots, m$. Khi biết biến cố đó, $G_j = k$ nghĩa là thất bại ở các phép thử $m + 1, \ldots, m + k - 1$ và thành công ở phép thử $m + k$, một biến cố phụ thuộc vào các phép thử khác. Do tính độc lập, $\mathbb{P}(N_{j-1} = m, \, G_j = k) = \mathbb{P}(N_{j-1} = m) \, q^{k-1} p$, với $q = 1 - p$. Lấy tổng theo $m$; các biến cố $\{N_{j-1} = m\}$ có tổng xác suất bằng 1, nên $\mathbb{P}(G_j = k) = q^{k-1} p$. Tổng $N_r = G_1 + \cdots + G_r$ là tổng xếp lồng, và tính tuyến tính cùng với @prop:dl-geometric-mean-variance cho $\mathbb{E}[N_r] = r/p$.
:::

Cùng lập luận đó cho thấy các thời gian chờ $G_1, \ldots, G_r$ là các biến ngẫu nhiên độc lập. Chương 7 làm điều này chính xác, và chỉ ra rằng phương sai của các biến độc lập cộng được với nhau. Khi đó $\operatorname{Var}(N_r) = r (1 - p) / p^2$. @fig:dl-negative-binomial vẽ phân phối này với ba giá trị của $r$. Khi $r$ tăng, tổng của $r$ thời gian chờ trải rộng ra và có hình quả chuông, giống như phân phối nhị thức.

::: figure fig:dl-negative-binomial {fig=p1-negative-binomial width=1}
Phân phối nhị thức âm $\operatorname{NegBin}(r, 0.4)$ của số thứ tự phép thử có lần thành công thứ $r$, với (a) $r = 1$, (b) $r = 3$ và (c) $r = 6$. Đường nét đứt đánh dấu kỳ vọng $r / 0.4$. Phân phối với $r = 1$ là phân phối hình học.
:::

::: example ex:dl-third-six (Một ví dụ giải chi tiết: mặt sáu thứ ba)
Gieo một con xúc xắc cân đối cho đến khi ra mặt sáu lần thứ ba. Khả năng việc này cần đúng 10 lần gieo là
$$ \mathbb{P}(N_3 = 10) = \binom{9}{2} \Big(\frac16\Big)^3 \Big(\frac56\Big)^7 = 36 \cdot \frac{5^7}{6^{10}} \approx 0.047 . $$
Số lần gieo trung bình là $3 \cdot 6 = 18$, và độ lệch chuẩn là $\sqrt{3 \cdot \frac56 \cdot 36} = \sqrt{90} \approx 9.5$.
:::

::: pitfall pit:dl-geometric-conventions (Hai quy ước)
Một số sách đếm số lần thất bại trước lần thành công đầu tiên, $T - 1$, với các giá trị $0, 1, 2, \ldots$ và các xác suất $q^k p$. Kỳ vọng của nó là $\frac{q}{p}$, không phải $\frac1p$. `geometricMeasure` của Mathlib dùng quy ước này. Tương tự, phân phối nhị thức âm đôi khi đếm số lần thất bại trước lần thành công thứ $r$. Trước khi dùng một công thức, bạn hãy kiểm tra xem nó mô tả biến nào.
:::

::: check chk:dl-geometric
1. Một cầu thủ bóng rổ ném phạt thành công với xác suất 0.8, độc lập ở mỗi lần. Tìm xác suất lần ném trượt đầu tiên xảy ra ở lần ném thứ năm, và kỳ vọng của số lần ném cho đến lần trượt đầu tiên.
2. Cho $T \sim \operatorname{Geom}(p)$. Tìm $\mathbb{P}(T > 10 \mid T > 4)$ và $\mathbb{P}(T \text{ là số chẵn})$.
3. Chứng minh rằng phân phối $\operatorname{NegBin}(1, p)$ là $\operatorname{Geom}(p)$.
:::
