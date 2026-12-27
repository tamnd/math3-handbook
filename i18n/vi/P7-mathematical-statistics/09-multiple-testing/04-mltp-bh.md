---
title: "Tỉ lệ phát hiện sai kỳ vọng"
source: content/P7-mathematical-statistics/09-multiple-testing/04-mltp-bh.md
source_hash: "16af81c4"
translator: agent
reviewed_by: ""
---

Tỉ lệ trong mục này đo tỉ phần trung bình của các kết quả sai, và một thủ tục bước lên kiểm soát được nó.

## Tỉ phần các kết quả sai

::: definition def:mltp-fdr (Tỉ lệ phát hiện sai kỳ vọng)
Giả sử một quy tắc bác bỏ $R$ giả thuyết, và $V$ giả thuyết trong số đó là đúng. **Tỉ lệ phát hiện sai** là $\frac{V}{\max(R, 1)}$. Kỳ vọng của tỉ lệ này là **tỉ lệ phát hiện sai kỳ vọng** của quy tắc.
:::

Tỉ lệ phát hiện sai bằng $0$ nếu không có giả thuyết nào bị bác bỏ, và không ai nhìn thấy được tỉ lệ này, vì ta không biết $V$. Nó không vượt quá $\mathbf{1}\{V \ge 1\}$, nên tỉ lệ phát hiện sai kỳ vọng không vượt quá tỉ lệ sai lầm theo họ. Nếu mọi giả thuyết đều đúng thì tỉ lệ phát hiện sai kỳ vọng và tỉ lệ sai lầm theo họ bằng nhau (@exr:mltp-all-true).

## Quy tắc của Benjamini và Hochberg

::: algorithm alg:mltp-bh (Benjamini-Hochberg)
Đầu vào: các giá trị p $p_1, \ldots, p_m$ và một mức $0 < q \le 1$. Đầu ra: tập các giả thuyết bị bác bỏ.

1. Sắp xếp các giá trị p: $p_{(1)} \le \cdots \le p_{(m)}$.
2. Tìm $k$ lớn nhất sao cho $p_{(k)} \le \frac{q k}{m}$. Nếu không có số nào như vậy, không bác bỏ giả thuyết nào.
3. Bác bỏ các giả thuyết ứng với $k$ giá trị p nhỏ nhất.
:::

**Thủ tục Benjamini-Hochberg** là thủ tục bước lên với $c_k = \frac{q k}{m}$, tức là các ngưỡng trong kiểm định Simes. Theo @eq:mltp-cut, thủ tục này bác bỏ các giả thuyết có $p_i \le \frac{q R}{m}$.

Với mười lăm giá trị p và $q = 0.05$, giá trị tới hạn thứ tư là $0.0133$, và $0.0095$ nhỏ hơn giá trị này (@fig:mltp-fifteen). Mọi giá trị p đứng sau đều lớn hơn giá trị tới hạn của mình, chẳng hạn $0.0201 > 0.0167$. Vậy quy tắc giữ lại bốn kết quả.

::: theorem thm:mltp-bh (Benjamini và Hochberg) {lean="none: không có trong Mathlib"}
Giả sử $m_0$ giá trị p đúng độc lập với nhau, và vectơ các giá trị p đúng độc lập với vectơ các giá trị p còn lại. Cho $0 < q \le 1$.

1. Nếu các giá trị p đúng có phân phối đều trên $[0, 1]$ thì tỉ lệ phát hiện sai kỳ vọng của @alg:mltp-bh bằng $\frac{q \, m_0}{m}$.
2. Nếu các giá trị p đúng chỉ thỏa mãn $P(p_i \le t) \le t$ với mọi $t \in [0, 1]$ thì tỉ lệ kỳ vọng này không vượt quá $\frac{q \, m_0}{m}$.
:::

Các giá trị p còn lại có thể có phân phối đồng thời bất kỳ. Vậy tỉ lệ kỳ vọng không vượt quá $q$, dù các giả thuyết đúng là những giả thuyết nào và dù các hiệu ứng lớn đến đâu.

::: proof
Cho $i \in I_0$, và gọi $R_i$ là số giả thuyết bị bác bỏ khi ta thay $p_i$ bằng $0$. Khi đó $R_i \ge 1$ là một hàm của các giá trị p khác. Ta khẳng định rằng
$$ H_i \text{ bị bác bỏ} \iff p_i \le \frac{q R_i}{m} , \qquad \text{và khi đó } R = R_i . $$ {#eq:mltp-leave-one}

Việc thay bằng $0$ chỉ có thể làm $R$ tăng, nên $R \le R_i$. Nếu $H_i$ bị bác bỏ thì $p_i \le \frac{q R}{m} \le \frac{q R_i}{m}$. Ngược lại, giả sử $p_i \le \frac{q R_i}{m}$. Sau khi thay, có $R_i$ giá trị p không vượt quá $\frac{q R_i}{m}$, và trước khi thay, chính các giá trị p đó cũng không vượt quá số này. Vậy $R \ge R_i$, do đó $R = R_i$, và $H_i$ bị bác bỏ.

Theo khẳng định này, tỉ lệ phát hiện sai là
$$ \frac{V}{\max(R, 1)} = \sum_{i \in I_0} \frac{1}{R_i} \, \mathbf{1} \Big\{ p_i \le \frac{q R_i}{m} \Big\} . $$ {#eq:mltp-fdp-sum}
Biến $p_i$ độc lập với $R_i$, và $\frac{q R_i}{m} \le 1$. Vậy khi $p_i$ có phân phối đều, kỳ vọng của một số hạng khi biết $R_i$ là $\frac{1}{R_i} \cdot \frac{q R_i}{m} = \frac{q}{m}$. Trong phần 2, kỳ vọng này không vượt quá $\frac{q}{m}$. Tổng có $m_0$ số hạng.
:::

## Chứng minh thứ hai, dùng martingale

Với một ngưỡng $t$, gọi $R(t)$ là số giá trị p không vượt quá $t$, và $V(t)$ là số giá trị p đúng trong số đó. Khi các giá trị p đúng có phân phối đều, số kết quả sai có kỳ vọng $m_0 t \le m t$. Vậy
$$ \frac{m t}{\max(R(t), 1)} $$ {#eq:mltp-estimated-rate}
là một ước lượng thận trọng của tỉ phần các kết quả sai tại ngưỡng $t$. Quy tắc bác bỏ mọi giá trị p không vượt quá $T = \frac{q}{m} \max(R, 1)$, là ngưỡng lớn nhất mà tại đó ước lượng này không vượt quá $q$ (@fig:mltp-process).

::: figure fig:mltp-process {fig=p7-mltp-process width=1.0 panels=2}
Một nghiên cứu mô phỏng với $100$ kiểm định một phía, $80$ giả thuyết đúng và $20$ hiệu ứng bằng ba sai số chuẩn, với $q = 0.1$. Hình (a) vẽ $R(t)$ (đường bậc thang trên) và $V(t)$ (đường bậc thang dưới). Đường đứt nét đánh dấu ngưỡng $T = 0.022$ với $R = 22$ và $V = 2$. Hình (b) vẽ tỉ lệ ước lượng @eq:mltp-estimated-rate (đường răng cưa), tỉ phần thật của các kết quả sai (đường đen) và mức $q$ (đường đứt nét).
:::

::: proof
Ta chứng minh lại phần 1 của @thm:mltp-bh. Đặt $u_0 = 1$, và cho $u_n = \frac{q (m + 1 - n)}{m}$ với $1 \le n \le m$ chạy giảm dần qua các giá trị tới hạn. Gọi $\mathcal{F}_n$ là σ-đại số sinh bởi mọi $p_i$ với $i \notin I_0$ và mọi $\max(p_i, u_n)$ với $i \in I_0$. σ-đại số này tăng theo $n$, còn $R(u_n)$ và $V(u_n)$ đo được đối với nó.

Đặt $M_n = \frac{V(u_n)}{u_n}$. Khi biết $\mathcal{F}_n$, một giá trị p đúng không vượt quá $u_n$ có phân phối đều trên $[0, u_n]$, nên nó không vượt quá $u_{n+1}$ với xác suất $\frac{u_{n+1}}{u_n}$. Do đó
$$ E[V(u_{n+1}) \mid \mathcal{F}_n] = \frac{u_{n+1}}{u_n} \, V(u_n) , \qquad E[M_{n+1} \mid \mathcal{F}_n] = M_n . $$
Vậy $(M_n)$ là một martingale. Gọi $\tau$ là số $n \ge 1$ đầu tiên thỏa mãn $R(u_n) \ge m + 1 - n$, và đặt $\tau = m$ nếu không có số nào như vậy. Đây là một thời điểm dừng với $\tau \le m$.

Nếu $R \ge 1$ thì $\tau = m + 1 - R$ và $u_\tau = \frac{q R}{m}$, theo định nghĩa của thủ tục bước lên. Vậy $V = V(u_\tau)$ và
$$ \frac{V}{\max(R, 1)} = \frac{q}{m} \cdot \frac{V(u_\tau)}{u_\tau} = \frac{q}{m} \, M_\tau . $$
Nếu $R = 0$ thì mọi giá trị p đều lớn hơn $u_m = \frac{q}{m}$, và cả hai vế bằng $0$. Theo phần 1 của @thm:mart-optional-stopping, $E M_\tau = E M_0 = m_0$.
:::

## Những gì tỉ lệ này không cho biết

::: pitfall pit:mltp-one-result (Mức không phải là một khẳng định về một kết quả riêng lẻ)
Với kết quả có giá trị p lớn nhất trong danh sách, xác suất sai có thể lớn hơn $q$ rất nhiều. Trong Mục 9.7, ta gặp một danh sách có tỉ lệ kỳ vọng $0.1$ mà xác suất này là $0.354$.
:::

::: example ex:mltp-subset (Một phần được chọn của danh sách)
Cho $m = 20$ và $q = 0.05$. Mười giả thuyết là sai, với các giá trị p luôn bằng $0$. Mười giả thuyết còn lại là đúng, với các giá trị p độc lập và có phân phối đều. Theo @thm:mltp-bh, tỉ lệ kỳ vọng là $0.025$. Một người đọc chỉ xem mười giả thuyết đúng, có thể là mười gen mà người đó quan tâm. Trong phần này, mọi kết quả đều sai. Một giả thuyết đúng bị bác bỏ mỗi khi giá trị p của nó nhỏ hơn $\frac{0.05 \cdot 11}{20} = 0.0275$, vì mười giả thuyết khác luôn bị bác bỏ. Vậy tỉ lệ kỳ vọng của phần này ít nhất là $1 - 0.9725^{10} = 0.243$.
:::

::: check chk:mltp-bh
1. Áp dụng @alg:mltp-bh với $q = 0.05$ cho $0.01$, $0.03$, $0.04$. So sánh với thủ tục Holm.
2. Một nghiên cứu bác bỏ $40$ giả thuyết với $q = 0.1$. “Nhiều nhất bốn trong các kết quả này là sai.” Câu này sai ở đâu?
3. Trong chứng minh thứ nhất, ta dùng tính chất $p_i$ độc lập với các giá trị p khác ở đâu?
:::
