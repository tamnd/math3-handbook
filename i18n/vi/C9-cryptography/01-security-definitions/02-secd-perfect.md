---
title: "Độ mật hoàn hảo"
source: content/C9-cryptography/01-security-definitions/02-secd-perfect.md
source_hash: "0cde24f0"
translator: agent
reviewed_by: ""
---

## Độ mật hoàn hảo {#sec:secd-perfect}

Hãy mã hóa một trong các từ NO, OK và MM bằng một hệ mã thay thế với khóa phân phối đều. Một bản mã có hai chữ cái bằng nhau cho thấy thông điệp là MM. Một bản mã có hai chữ cái khác nhau loại trừ MM. Kẻ tấn công đã biết được điều gì đó mà không cần khóa và không cần tính toán gì. Vậy nói rằng một bản mã không tiết lộ gì nghĩa là sao?

::: definition def:secd-perfect-secrecy (Độ mật hoàn hảo)
Cho $M$ là một thông điệp ngẫu nhiên trong $\mathcal{M}$ với phân phối bất kỳ. Cho $K$ là một khóa do $\mathrm{Gen}$ chọn, độc lập với $M$, và cho $C = \mathrm{Enc}(K, M)$, trong đó các lựa chọn ngẫu nhiên của $\mathrm{Enc}$ độc lập với $K$ và $M$. Hệ mã có **độ mật hoàn hảo** nếu với mỗi phân phối của $M$, các biến $M$ và $C$ độc lập:
$$ \Pr[M = m, C = c] = \Pr[M = m] \Pr[C = c] \quad \text{với mọi } m \in \mathcal{M},\ c \in \mathcal{Y} . $$ {#eq:secd-perfect}
:::

Kẻ tấn công của định nghĩa này biết hệ mã và phân phối của $M$, thấy một bản mã $C$, và có sức tính toán không giới hạn. Nó thắng khi $C$ làm thay đổi xác suất của một thông điệp nào đó. Các từ NO, OK và MM cho thấy hệ mã thay thế trên hai chữ cái không có độ mật hoàn hảo.

::: proposition prop:secd-perfect-forms (Các dạng tương đương)
Với một hệ mã, các điều sau tương đương.

1. Hệ mã có độ mật hoàn hảo.
2. Với mỗi phân phối của $M$, mỗi $m$, và mỗi $c$ có $\Pr[C = c] > 0$, bản mã không làm thay đổi xác suất của thông điệp: $\Pr[M = m \mid C = c] = \Pr[M = m]$.
3. Với mọi $m, m' \in \mathcal{M}$ và mỗi $c \in \mathcal{Y}$, $\Pr[\mathrm{Enc}(K, m) = c] = \Pr[\mathrm{Enc}(K, m') = c]$.
:::

::: proof
1 và 2 tương đương. Nếu $\Pr[C = c] > 0$, chia @eq:secd-perfect cho $\Pr[C = c]$. Nếu $\Pr[C = c] = 0$, cả hai vế của @eq:secd-perfect bằng 0.

1 suy ra 3. Cho $M$ phân phối đều trên $\mathcal{M}$. Vì $K$ và các lựa chọn của $\mathrm{Enc}$ độc lập với $M$, tính độc lập của $M$ và $C$ cho $\Pr[\mathrm{Enc}(K, m) = c] = \Pr[C = c \mid M = m] = \Pr[C = c]$. Vế phải không phụ thuộc vào $m$.

3 suy ra 2. Gọi $q_c$ là giá trị chung của $\Pr[\mathrm{Enc}(K, m) = c]$ với mọi $m$. Cho $\Pr[C = c] > 0$ và $\Pr[M = m] > 0$. Lấy các tổng trên những $m'$ có $\Pr[M = m'] > 0$. Công thức Bayes (@thm:bayes) cho
$$ \Pr[M = m \mid C = c] = \frac{q_c \Pr[M = m]}{\sum_{m'} q_c \Pr[M = m']} = \Pr[M = m] . $$
Nếu $\Pr[M = m] = 0$, cả hai vế của 2 bằng 0.
:::

Dạng 3 không chứa phân phối nào của thông điệp. Nó nói rằng các bản mã của hai thông điệp bất kỳ có cùng một phân phối.

Năm 1926, Vernam mô tả một máy điện báo cộng một băng các chữ cái khóa vào thông điệp [@vernam1926]. Với một băng ngẫu nhiên dài bằng thông điệp, chỉ dùng một lần, đó là **đệm dùng một lần**. Ta phát biểu nó cho một nhóm hữu hạn bất kỳ. Với các xâu $n$ bit, nhóm là $\{0, 1\}^n$ với $\oplus$, phép cộng modulo 2 theo từng bit, và mỗi phần tử là nghịch đảo của chính nó.

::: theorem thm:secd-one-time-pad (Đệm dùng một lần)
Cho $G$ là một nhóm hữu hạn, viết theo lối nhân, và cho $\mathcal{K} = \mathcal{M} = \mathcal{Y} = G$. Cho $\mathrm{Gen}$ chọn đều $k \leftarrow G$, và cho $\mathrm{Enc}(k, m) = mk$ và $\mathrm{Dec}(k, c) = ck^{-1}$. Hệ mã này có độ mật hoàn hảo, và mỗi bản mã có phân phối đều trên $G$.
:::

::: proof
Hệ mã là đúng, vì $(mk)k^{-1} = m$. Cố định $m$ và $c$. Phương trình $mk = c$ có đúng một nghiệm, $k = m^{-1}c$. Vậy $\Pr[\mathrm{Enc}(K, m) = c] = \Pr[K = m^{-1}c] = 1/\lvert G \rvert$. Giá trị này không phụ thuộc vào $m$, nên @prop:secd-perfect-forms cho độ mật hoàn hảo. Với mọi phân phối của $M$ độc lập với $K$, trung bình theo $M$ lại là $1/\lvert G \rvert$.
:::

::: example ex:secd-pad-table (Đệm dùng một lần trên Z/4)
Lấy $G = \mathbb{Z}/4$ với phép cộng, và cho $M$ có phân phối $0.4, 0.3, 0.2, 0.1$ trên $0, 1, 2, 3$. Bảng (a) của @fig:secd-pad-table cho thấy phân phối đồng thời của $M$ và $C = M + K$ với một khóa phân phối đều. Mỗi hàng là hằng: hàng của $m$ chứa $\Pr[M = m]/4$ bốn lần. Mỗi cột có tổng $1/4$. Biết $C = 0$, thông điệp 0 có xác suất $0.1/0.25 = 0.4$, như lúc đầu.

Trong bảng (b), khóa có phân phối $0.4, 0.2, 0.2, 0.2$. Giờ $\Pr[C = 0] = 0.16 + 0.06 + 0.04 + 0.02 = 0.28$. Biết $C = 0$, thông điệp 0 có xác suất $0.16/0.28 = 0.571429$. Bản mã đã nâng nó lên từ $0.4$.
:::

::: figure fig:secd-pad-table {fig=c9-secd-pad-table width=0.94}
Phân phối đồng thời của thông điệp $m$ (các hàng) và bản mã $c = m + k$ (các cột) trên $\mathbb{Z}/4$. (a) Khóa phân phối đều, và mỗi hàng là hằng. (b) Khóa 0 có xác suất $0.4$ và mỗi khóa khác $0.2$, và đường chéo để lộ điều đó.
:::

Đệm dùng một lần có hai cái giá. Khóa dài bằng thông điệp, và nó chỉ dùng được một lần: hai bản mã dưới một khóa làm lộ $m_1 m_2^{-1}$ (@exr:secd-two-time). Có hệ mã nào tốt hơn không? Năm 1949, Shannon chứng minh rằng không có, chừng nào còn đòi độ mật hoàn hảo [@shannon1949c].

::: theorem thm:secd-shannon (Định lý Shannon)
Cho một hệ mã có độ mật hoàn hảo.

1. Số khóa của nó không ít hơn số thông điệp: $\lvert \mathcal{K} \rvert \ge \lvert \mathcal{M} \rvert$.

Giờ cho $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ là một hệ mã bất kỳ có $\lvert \mathcal{K} \rvert = \lvert \mathcal{M} \rvert = \lvert \mathcal{Y} \rvert$.

2. Nó có độ mật hoàn hảo khi và chỉ khi khóa phân phối đều và với mỗi $m \in \mathcal{M}$ và $c \in \mathcal{Y}$ có đúng một khóa $k$ sao cho $\mathrm{Enc}(k, m) = c$.
:::

Trong phần 2, phép mã hóa không dùng lựa chọn ngẫu nhiên nào. Với một khóa cố định, các tập bản mã có thể có của $\lvert \mathcal{M} \rvert$ thông điệp rời nhau, theo tính đúng của hệ mã, và không rỗng. Chúng nằm trong một tập gồm $\lvert \mathcal{M} \rvert$ phần tử, nên mỗi tập có một phần tử.

::: proof
Phần 1. Cố định một thông điệp $m_0$ và một bản mã $c$ có $\Pr[\mathrm{Enc}(K, m_0) = c] > 0$. Theo dạng 3 của @prop:secd-perfect-forms, $\Pr[\mathrm{Enc}(K, m) = c] > 0$ với mỗi $m$. Vậy với mỗi $m$ có một khóa $k_m$ để $m$ có thể trở thành $c$ dưới khóa đó, và tính đúng cho $\mathrm{Dec}(k_m, c) = m$. Nếu $k_m = k_{m'}$ thì $m = \mathrm{Dec}(k_m, c) = \mathrm{Dec}(k_{m'}, c) = m'$. Vậy các khóa $k_m$ khác nhau với các thông điệp khác nhau, và $\lvert \mathcal{K} \rvert \ge \lvert \mathcal{M} \rvert$.

Phần 2 là @exr:secd-shannon-second, có lời giải đầy đủ.
:::

Chứng minh này là một cuộc tấn công. Khi có ít khóa hơn thông điệp, hãy giải mã $c$ dưới mọi khóa. Những thông điệp không bao giờ hiện ra thì bị loại trừ. Các hệ mã dùng hằng ngày có khóa 128 hoặc 256 bit, nên không hệ nào có độ mật hoàn hảo với các thông điệp dài hơn. Phần còn lại của chương tìm một định nghĩa yếu hơn mà các khóa ngắn đạt được.

::: pitfall pit:secd-perfect (Độ mật hoàn hảo chỉ bao quát một bản mã)
@def:secd-perfect-secrecy nói về một bản mã và về một kẻ tấn công chỉ nghe lén. Với đệm dùng một lần trên các bit, ai lật một bit của $c$ thì lật đúng bit đó của thông điệp. Chương 4 bàn về cuộc tấn công này.
:::

::: check chk:secd-perfect
1. Cho $\mathcal{M}$ là tập mọi từ gồm hai chữ cái. Cặp thông điệp nào và bản mã nào vi phạm dạng 3 của @prop:secd-perfect-forms với hệ mã thay thế?
2. Một người dùng bỏ khóa 0 khỏi đệm dùng một lần trên $\{0, 1\}^8$, vì nó giữ nguyên thông điệp. Hệ mã mới có độ mật hoàn hảo không?
3. Một hệ mã gửi một trong bảy ngày của tuần. Để có độ mật hoàn hảo, nó cần ít nhất bao nhiêu khóa, và hệ mã nào có đúng số khóa đó?
:::
