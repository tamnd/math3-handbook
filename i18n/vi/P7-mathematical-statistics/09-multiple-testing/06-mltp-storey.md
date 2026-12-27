---
title: "Tỉ phần các giả thuyết đúng"
source: content/P7-mathematical-statistics/09-multiple-testing/06-mltp-storey.md
source_hash: "1636830a"
translator: agent
reviewed_by: ""
---

Theo @thm:mltp-bh, quy tắc của Benjamini và Hochberg có tỉ lệ kỳ vọng $\frac{q m_0}{m}$, không phải $q$. Nếu một nửa số giả thuyết là sai thì một nửa của mức không được dùng đến. John Storey đề xuất ước lượng $\frac{m_0}{m}$ từ các giá trị p lớn [@storey2002].

## Một ước lượng từ các giá trị p lớn

Cố định một số $0 < \lambda < 1$. Phần lớn các giá trị p lớn hơn $\lambda$ thuộc về các giả thuyết đúng, và một giá trị p có phân phối đều lớn hơn $\lambda$ với xác suất $1 - \lambda$. Vậy ta ước lượng $\frac{m_0}{m}$ bằng
$$ \hat\pi = \frac{1 + \#\{i : p_i > \lambda\}}{m (1 - \lambda)} . $$ {#eq:mltp-share}
Số $1$ cộng thêm giữ cho ước lượng này cách xa $0$.

**Thủ tục Storey** là @alg:mltp-bh với mức $\frac{q}{\hat\pi}$ thay cho $q$. Nếu $\hat\pi \le q$, thủ tục bác bỏ tất cả các giả thuyết.

Với mười lăm giá trị p và $\lambda = \frac12$, có bốn giá trị lớn hơn $\frac12$. Vậy $\hat\pi = \frac{5}{7.5} = 0.667$, và mức tăng từ $0.05$ lên $0.075$. Quy tắc so sánh $p_{(k)}$ với $\frac{0.075 k}{15} = 0.005 k$. Vì $p_{(9)} = 0.0459 > 0.045$ và $p_{(8)} = 0.0344 \le 0.04$, quy tắc giữ lại tám kết quả.

## Tỉ lệ kỳ vọng vẫn được kiểm soát

Bây giờ mức phụ thuộc vào chính $p_i$. Nếu $p_i > \lambda$ giảm xuống $0$ thì $\hat\pi$ cũng giảm, và $R$ có thể thay đổi ngay cả khi trước đó $H_i$ đã bị bác bỏ. Vậy khẳng định @eq:mltp-leave-one không đúng ở đây, và ta cần một lập luận mới.

::: theorem thm:mltp-storey (Kiểm soát với tỉ phần được ước lượng) {lean="none: không có trong Mathlib"}
Cho $0 < q \le 1$ và $0 < \lambda < 1$. Giả sử $m_0$ giá trị p đúng đều hợp lệ, độc lập với nhau, và vectơ gồm các giá trị này độc lập với các giá trị p còn lại. Khi đó tỉ lệ phát hiện sai kỳ vọng của thủ tục Storey không vượt quá $q \, (1 - \lambda^{m_0})$.
:::

::: proof
Với $m_0 = 0$, tỉ lệ kỳ vọng bằng $0$. Cho $i \in I_0$, và cố định mọi giá trị p khác. Gọi $R(x)$ và $\hat\pi(x)$ là số giả thuyết bị bác bỏ và ước lượng khi $p_i = x$. Khi $x$ tăng, $\hat\pi(x)$ không giảm và $R(x)$ không tăng. Vậy ngưỡng
$$ c(x) = \frac{q \, R(x)}{m \, \hat\pi(x)} $$
là một hàm không tăng. Giả thuyết $H_i$ bị bác bỏ khi và chỉ khi $R(x) \ge 1$ và $x \le c(x)$. Trong trường hợp này
$$ \frac{1}{R(x)} = \frac{q}{m \, \hat\pi(x) \, c(x)} \le \frac{q}{m \, \hat\pi(0)} \cdot \frac{1}{c(x)} . $$ {#eq:mltp-storey-step}

*Một giá trị p.* Gọi $S$ là tập mọi $x \in [0, 1]$ có $c(x) > 0$ và $x \le c(x)$, và gọi $x^*$ là cận trên đúng của $S$. Nếu $S$ rỗng hoặc $x^* = 0$ thì $H_i$ bị bác bỏ với xác suất $0$, vì $P(p_i = 0) = 0$. Cho $x^* > 0$ và $x \in S$. Với mỗi $z \in S$, ta có $z \le c(x)$: nếu $z \le x$ thì $z \le x \le c(x)$, còn nếu $z > x$ thì $z \le c(z) \le c(x)$. Vậy $c(x) \ge x^*$. Do đó
$$ E \Big[ \frac{1}{c(p_i)} \, \mathbf{1} \{p_i \in S\} \Big] \le \frac{P(p_i \le x^*)}{x^*} \le 1 . $$
Vậy theo @eq:mltp-storey-step, phần đóng góp của $H_i$ vào tỉ lệ kỳ vọng, khi biết các giá trị p khác, không vượt quá $\frac{q}{m \, \hat\pi(0)}$.

*Kỳ vọng theo các giá trị p khác.* Gọi $B'$ là số giá trị p đúng lớn hơn $\lambda$, không kể $p_i$. Khi đó $m \hat\pi(0) \ge \frac{1 + B'}{1 - \lambda}$. Biến $B'$ đếm số biến cố xảy ra trong $m_0 - 1$ biến cố độc lập, mỗi biến cố có xác suất ít nhất $1 - \lambda$. Vậy trên một không gian thích hợp, $B' \ge B$, trong đó $B$ có phân phối nhị thức với $m_0 - 1$ phép thử và xác suất $1 - \lambda$. Với $n = m_0 - 1$ và $\frac{1}{b + 1} \binom{n}{b} = \frac{1}{n + 1} \binom{n + 1}{b + 1}$, ta được
$$ \begin{aligned} E \, \frac{1}{1 + B} &= \sum_{b = 0}^{n} \frac{1}{b + 1} \binom{n}{b} (1 - \lambda)^b \lambda^{n - b} \\ &= \frac{1}{m_0 (1 - \lambda)} \sum_{b = 0}^{n} \binom{m_0}{b + 1} (1 - \lambda)^{b + 1} \lambda^{m_0 - (b + 1)} = \frac{1 - \lambda^{m_0}}{m_0 (1 - \lambda)} . \end{aligned} $$
Vậy phần đóng góp của $H_i$ không vượt quá $q \, (1 - \lambda) \cdot \frac{1 - \lambda^{m_0}}{m_0 (1 - \lambda)}$, và có $m_0$ phần như vậy.
:::

Storey, Taylor và Siegmund chứng minh tính chất kiểm soát này cho một phiên bản chỉ bác bỏ các giá trị p không vượt quá $\lambda$ [@storey2004]. Benjamini, Krieger và Yekutieli chứng minh nó năm 2006 mà không cần ngưỡng này; lịch sử của kết quả có trong [@blanchardroquain2009].

::: pitfall pit:mltp-storey (Tính độc lập quan trọng hơn ở đây)
Với một nhân tố chung, nhiều giá trị p đúng có thể cùng nhỏ. Khi đó $\hat\pi$ quá nhỏ, và mức lại được nâng lên đúng vào lúc không nên nâng. Trong mô phỏng của Mục 9.10 với hệ số tương quan $0.5$ và $q = 0.05$, tỉ lệ kỳ vọng của thủ tục Storey là $0.121$. Vậy thủ tục này không có định lý nào tương tự @thm:mltp-prds.
:::

::: check chk:mltp-storey
1. Cả $m$ giá trị p đều lớn hơn $\lambda$. Thủ tục Storey dùng mức nào?
2. Tính cận của @thm:mltp-storey với $m_0 = 1$, $\lambda = \frac12$ và $q = 0.05$.
3. Chọn $\lambda$ gần $0$ thì có gì không ổn, và chọn $\lambda$ gần $1$ thì sao?
:::
