---
title: "Các giá trị p phụ thuộc"
source: content/P7-mathematical-statistics/09-multiple-testing/05-mltp-dependence.md
source_hash: "0496d4f4"
translator: agent
reviewed_by: ""
---

Trong thử nghiệm ở Mục 9.1, mỗi bệnh nhân cung cấp dữ liệu cho cả mười lăm phép so sánh, nên các giá trị p phụ thuộc nhau. Với một kiểu phụ thuộc dương, cận của @thm:mltp-bh vẫn đúng, còn với sự phụ thuộc bất kỳ, một mức nhỏ hơn khôi phục được cận này.

## Sự phụ thuộc dương

Một tập $D \subset [0, 1]^m$ là *tăng* nếu từ $x \in D$ và $x \le y$ theo từng tọa độ suy ra $y \in D$. Đặt $p = (p_1, \ldots, p_m)$.

::: definition def:mltp-prds (Phụ thuộc hồi quy dương)
Các giá trị p có **phụ thuộc hồi quy dương** đối với các giá trị p đúng nếu với mỗi $i \in I_0$ và mỗi tập Borel tăng $D \subset [0, 1]^m$, tồn tại một hàm không giảm $h \colon [0, 1] \to [0, 1]$ sao cho $P(p \in D \mid p_i) = h(p_i)$ hầu chắc chắn.
:::

Nói bằng lời: nếu một giá trị p đúng lớn hơn thì các giá trị p khác cũng có xu hướng lớn hơn. Các giá trị p độc lập thỏa mãn điều kiện này của Benjamini và Yekutieli [@benjaminiyekutieli2001]. Chứng minh cần điều kiện $p_i \le u$ thay cho một giá trị cho trước của $p_i$.

::: lemma lem:mltp-below (Từ một giá trị đến một cận trên) {lean="none: không có trong Mathlib"}
Giả sử các giá trị p thỏa mãn @def:mltp-prds, cho $D$ là một tập tăng và $i \in I_0$. Nếu $u \le v$ và $P(p_i \le u) > 0$ thì $P(p \in D \mid p_i \le u) \le P(p \in D \mid p_i \le v)$.
:::

::: proof
Vế trái là $a = E[h(p_i) \mid p_i \le u]$, nên $a \le h(u)$. Giả sử $P(u < p_i \le v) > 0$; nếu xác suất này bằng $0$ thì hai vế bằng nhau. Khi đó $b = E[h(p_i) \mid u < p_i \le v] \ge h(u) \ge a$. Vế phải là một trung bình có trọng số của $a$ và $b$, nên nó ít nhất bằng $a$.
:::

::: theorem thm:mltp-prds (Benjamini và Yekutieli, sự phụ thuộc dương) {lean="none: không có trong Mathlib"}
Giả sử các giá trị p đúng đều hợp lệ, và các giá trị p có phụ thuộc hồi quy dương đối với các giá trị p đúng. Khi đó tỉ lệ phát hiện sai kỳ vọng của @alg:mltp-bh ở mức $q$ không vượt quá $\frac{q \, m_0}{m}$.
:::

::: proof
Đặt $t_k = \frac{q k}{m}$ và $D_k = \{R \le k\}$ với $0 \le k \le m$. Nếu một giá trị p tăng thì $R$ không tăng. Vậy $D_k$ là một tập tăng các giá trị của $p$. Cho $i \in I_0$. Nếu $R = k$ thì $H_i$ bị bác bỏ khi và chỉ khi $p_i \le t_k$. Vậy phần đóng góp của $H_i$ vào tỉ lệ kỳ vọng là $e_i = \sum_{k = 1}^m \frac1k \, P(R = k, \, p_i \le t_k)$. Gọi $k_0$ là $k$ nhỏ nhất thỏa mãn $P(p_i \le t_k) > 0$. Nếu không có số nào như vậy thì $e_i = 0$. Các số hạng với $k < k_0$ bằng $0$. Với $k \ge k_0$, ta có $P(p_i \le t_k) \le t_k = \frac{q k}{m}$, và do đó
$$ e_i \le \frac{q}{m} \sum_{k = k_0}^m \Big( P(D_k \mid p_i \le t_k) - P(D_{k - 1} \mid p_i \le t_k) \Big) . $$
Theo @lem:mltp-below, ta có $P(D_{k-1} \mid p_i \le t_k) \ge P(D_{k - 1} \mid p_i \le t_{k - 1})$ với $k > k_0$. Sau khi thay như vậy, các số hạng kế tiếp trong tổng triệt tiêu nhau. Giá trị còn lại không vượt quá $P(D_m \mid p_i \le t_m) = 1$. Vậy $e_i \le \frac{q}{m}$, và tổng trên $I_0$ không vượt quá $\frac{q m_0}{m}$.
:::

## Các thống kê chuẩn

::: proposition prop:mltp-gaussian-prds (Thống kê chuẩn, kiểm định một phía) {lean="none: không có trong Mathlib"}
Cho $X \sim N(\mu, \Sigma)$ trong $\mathbb{R}^m$, trong đó $\Sigma_{ii} = 1$ với mọi $i$. Giả sử $H_i$ là giả thuyết $\mu_i \le 0$, và đặt $p_i = 1 - \Phi(X_i)$. Nếu $\Sigma_{ij} \ge 0$ với mỗi $i \in I_0$ và mỗi $j$ thì các giá trị p có phụ thuộc hồi quy dương đối với các giá trị p đúng.
:::

::: proof
Cho $i \in I_0$, và đặt $W_j = X_j - \mu_j - \Sigma_{ij} (X_i - \mu_i)$ với mọi $j$. Vectơ $(X_i, W)$ có phân phối chuẩn (@prop:lind-gaussian-linear), và $\operatorname{Cov}(W_j, X_i) = \Sigma_{ij} - \Sigma_{ij} = 0$. Vậy $W$ độc lập với $X_i$ (@prop:lind-uncorrelated-independent).

Cho $D$ là một tập tăng. Biến cố $p \in D$ nói rằng $X$ thuộc một tập $D'$ có tính chất: từ $x \in D'$ và $y \le x$ suy ra $y \in D'$. Theo @thm:cexp-disintegration, một phiên bản của $P(X \in D' \mid X_i = x)$ là
$$ P \big( (\mu_j + \Sigma_{ij} (x - \mu_i) + W_j)_{j \le m} \in D' \big) . $$
Mọi tọa độ đều không giảm theo $x$, vì $\Sigma_{ij} \ge 0$. Vậy xác suất này không tăng theo $x$. Vì $p_i = 1 - \Phi(X_i)$ giảm theo $X_i$, xác suất này là một hàm không giảm của $p_i$.
:::

Một ví dụ là một thử nghiệm so sánh nhiều phương pháp điều trị với cùng một nhóm đối chứng. Một kết quả xấu của nhóm này làm cho mọi phương pháp điều trị cùng lúc có vẻ tốt, nên các tương quan là dương.

Định lý chỉ cho một cận của kỳ vọng. Trong @fig:mltp-dependence, các kỳ vọng là $0.040$ và $0.035$. Nhưng tỉ lệ phát hiện sai vượt quá $0.2$ với xác suất $0.005$ khi các thống kê độc lập và $0.053$ khi các thống kê phụ thuộc.

::: figure fig:mltp-dependence {fig=p7-mltp-dependence width=0.8}
Xác suất để tỉ lệ phát hiện sai vượt quá $x$, với $q = 0.05$ và $100$ kiểm định một phía trong đó $80$ giả thuyết đúng, trong $20000$ nghiên cứu mô phỏng. Đường đen: các thống kê độc lập. Đường màu: mọi hệ số tương quan bằng $0.5$.
:::

## Sự phụ thuộc bất kỳ

**Thủ tục Benjamini-Yekutieli** là @alg:mltp-bh với mức $\frac{q}{s_m}$ thay cho $q$.

::: theorem thm:mltp-by (Benjamini và Yekutieli, sự phụ thuộc bất kỳ) {lean="none: không có trong Mathlib"}
Giả sử các giá trị p đúng đều hợp lệ, và phân phối đồng thời của tất cả các giá trị p là tùy ý. Khi đó tỉ lệ phát hiện sai kỳ vọng của thủ tục Benjamini-Yekutieli ở mức $q$ không vượt quá $\frac{q \, m_0}{m}$.
:::

::: proof
Đặt $\alpha = \frac{q}{s_m}$, và gọi $g$ là hàm của @eq:mltp-weight. Nếu $R = k \ge 1$ thì mỗi $p_i$ bị bác bỏ không vượt quá $\frac{k \alpha}{m}$, nên $\frac1R \le g(p_i)$. Do đó tỉ lệ phát hiện sai không vượt quá $\sum_{i \in I_0} g(p_i)$. Theo @eq:mltp-weight-mean, kỳ vọng của tổng này không vượt quá $m_0 \cdot \frac{\alpha s_m}{m} = \frac{q \, m_0}{m}$.
:::

Vậy @alg:mltp-bh với chính mức $q$ có tỉ lệ kỳ vọng không vượt quá $\frac{q \, m_0 s_m}{m}$ dưới sự phụ thuộc bất kỳ. Thừa số $s_m$ có thể thật sự xuất hiện: nếu $q s_m \le 1$, hãy cho mọi giả thuyết đều đúng, với phân phối của @prop:mltp-simes-worst. Với thử nghiệm ở Mục 9.1, mức $\frac{0.05}{3.3182} = 0.0151$ để lại ba kết quả.

## Kiểm định hai phía

Cho $X \sim N(\mu, \Sigma)$ như trên, nhưng bây giờ giả sử $H_i$ là giả thuyết $\mu_i = 0$, với $p_i = 2 \Phi(-\lvert X_i \rvert)$. Khi đó @def:mltp-prds nói chung không được thỏa mãn, ngay cả khi các tương quan dương. Trong khoảng hai mươi năm, nhiều người phỏng đoán rằng $q$ vẫn là một cận với mọi $\Sigma$. Năm 2026, Edgar Dobriban chứng minh rằng điều này sai [@dobriban2026]. Trong ví dụ của ông, $q = 0.01$, và các thống kê có một nhân tố chung có phân phối chuẩn. Ví dụ có $m = 100 N$ kiểm định với $96 N$ giả thuyết đúng, và với mọi $N$ đủ lớn, tỉ lệ phát hiện sai kỳ vọng lớn hơn $0.0104$. Chương trình của @exr:mltp-factor tính giới hạn của tỉ lệ này.

Hai bản thảo cùng năm đó đo phần vượt quá khi $q$ nhỏ. Lihua Lei xây dựng các ví dụ với một nhân tố chung [@lei2026]. Tỉ lệ kỳ vọng của các ví dụ này gần tùy ý với
$$ \frac{q \sqrt{\ln (1 / q)}}{2 \sqrt{\pi}} + 0.649 \, q + o(q) \qquad (q \to 0) , $$ {#eq:mltp-lei}
và số hạng chính là lớn nhất có thể khi chỉ có một nhân tố chung. Zijian Wei chứng minh một cận trên có cấp $q \ln \frac1q$ khi các thống kê của các giả thuyết đúng có phân phối chuẩn đồng thời [@wei2026]. Cấp này là cấp đúng nếu các thống kê còn lại có phân phối đồng thời tùy ý. Nếu tất cả các thống kê có phân phối chuẩn đồng thời, với một số cố định các nhân tố chung và các phần dư độc lập, thì tỉ lệ kỳ vọng xấu nhất có số hạng chính của @eq:mltp-lei.

Lei phỏng đoán rằng số hạng chính này đúng với mọi $\Sigma$. Vào ngày 27 tháng 12 năm 2026, đây là vấn đề mở: phiên bản ngày 13 tháng 12 của bản thảo của Wei liệt kê nó là vấn đề mở, và ta không tìm thấy bài báo nào sau đó giải quyết nó.

::: check chk:mltp-dependence
1. Cả $m$ giá trị p đều bằng cùng một biến có phân phối đều. Chúng có thỏa mãn @def:mltp-prds không nếu mọi giả thuyết đều đúng? Tỉ lệ phát hiện sai kỳ vọng của @alg:mltp-bh là bao nhiêu?
2. Thủ tục Benjamini-Yekutieli dùng những giá trị tới hạn nào với $m = 3$ và $q = 0.05$?
3. Vì sao chứng minh của @prop:mltp-gaussian-prds không dùng được cho $p_i = 2 \Phi(-\lvert X_i \rvert)$?
:::
