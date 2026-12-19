---
title: Ví dụ và các trường hợp thất bại
source: content/P3-probability-theory/07-lindeberg-feller/04-lind-examples.md
source_hash: "293e5131"
translator: agent
reviewed_by: ""
---

Mục này áp dụng @thm:lind-lindeberg-feller cho các mảng của @sec:lind-arrays. Hai trong số đó thỏa mãn điều kiện Lindeberg. Hai mảng còn lại vi phạm điều kiện này theo những cách khác nhau, và tổng của chúng có các giới hạn khác.

## Chu trình, kỷ lục và dấu có trọng số

::: example ex:lind-cycles-clt (Chu trình và kỷ lục)
Trong mảng chu trình, mỗi số hạng $(I_k - 1/k)/s_n$ bị chặn bởi $1/s_n$, và $s_n \to \infty$. Theo phần 4 của @prop:lind-lyapunov-implies và @thm:lind-lindeberg-feller,
$$ \frac{K_n - H_n}{s_n} \Rightarrow Z . $$
Vì $H_n - \log n \to 0.5772$ và $s_n / \sqrt{\log n} \to 1$, @prop:clt-affine cũng cho $(K_n - \log n)/\sqrt{\log n} \Rightarrow Z$. Số kỷ lục $R_n$ có cùng phân phối, nên điều này chứng minh khẳng định của @ex:clt-records. Sự hội tụ diễn ra chậm. Chương trình Go tính khoảng cách chính xác $d_n = \sup_x \lvert \mathbb{P}(K_n \le x) - \Phi((x - H_n)/s_n) \rvert$ từ phân phối của @alg:lind-cycles:

| $n$ | $10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ |
| --- | --- | --- | --- | --- | --- |
| $d_n$ | $0.18195$ | $0.13141$ | $0.10574$ | $0.08946$ | $0.08000$ |
| $d_n s_n$ | $0.2137$ | $0.2477$ | $0.2556$ | $0.2553$ | $0.2586$ |

Tích $d_n s_n$ ổn định gần $0.26$, nên $d_n$ giảm như $1/\sqrt{\log n}$. Phần lớn khoảng cách đến từ các bước nhảy của hàm phân phối của $K_n$, một biến lưới với độ phân tán $s_n$.
:::

::: example ex:lind-weighted-signs (Dấu có trọng số)
Cho $S_n = \sum_{k \le n} a_k \varepsilon_k$ với các dấu cân đối và $s_n^2 = \sum_{k \le n} a_k^2 > 0$. Mỗi số hạng $a_k \varepsilon_k / s_n$ có độ lớn cố định $\lvert a_k \rvert / s_n$, nên
$$ L_n(\varepsilon) = \frac{1}{s_n^2} \sum_{k \le n, \ \lvert a_k \rvert > \varepsilon s_n} a_k^2 . $$
Nếu $\max_{k \le n} \lvert a_k \rvert / s_n \to 0$, thì $L_n(\varepsilon) = 0$ với $n$ lớn, và $S_n / s_n \Rightarrow Z$. Điều này bao gồm $a_k = k^b$ với mỗi $b \ge -\frac12$: khi đó $s_n^2 \to \infty$, và $\max_k a_k^2$ bằng $1$ với $b \le 0$ và bằng $n^{2b}$ với $b > 0$, nhỏ so với $s_n^2$. Nếu tỉ số không dần về $0$, điều kiện Feller không thỏa mãn, và định lý không nói gì. Với $a_k = 2^k$, @exr:lind-binary-signs chỉ ra rằng $S_n / s_n$ dần tới phân phối đều trên $[-\sqrt{3}, \sqrt{3}]$.
:::

## Một số hạng nặng

Trong mảng nặng, hàng $n$ gồm $n$ dấu cân đối nhân với $1/(2\sqrt{n})$ và thêm một dấu cân đối $\eta$ nhân với $\sqrt{3}/2$. Phần đầu của tổng, $T_n = \sum_{k \le n} \varepsilon_k / (2\sqrt{n})$, dần tới $N(0, \frac14)$ theo @thm:chf-clt. Nó độc lập với $\eta$. Vậy $S_n = T_n + (\sqrt{3}/2) \eta$ dần tới hỗn hợp
$$ \frac12 N\Big(-\frac{\sqrt3}{2}, \frac14\Big) + \frac12 N\Big(\frac{\sqrt3}{2}, \frac14\Big) , $$
có kỳ vọng $0$ và phương sai $\frac14 + \frac34 = 1$, nhưng không phải là phân phối chuẩn. Chương trình Go tính các khoảng cách chính xác, trên một lưới với bước $0.01$:

| $n$ | $10$ | $100$ | $1000$ |
| --- | --- | --- | --- |
| khoảng cách tới $\Phi$ | $0.1200$ | $0.0921$ | $0.0830$ |
| khoảng cách tới hỗn hợp | $0.0601$ | $0.0183$ | $0.0059$ |

Trên một lưới mịn hơn, khoảng cách giữa hỗn hợp và $\Phi$ là $0.0782$. Các hàm phân phối che giấu sự khác biệt khá tốt, nhưng các hàm mật độ thì không: hỗn hợp có mật độ $0.1780$ tại $0$, so với $0.3989$ của phân phối chuẩn. @fig:lind-failure cho thấy cả hai.

::: figure fig:lind-failure {fig=p3-lind-failure width=1.0 panels=2}
Mảng có một số hạng nặng. (a) Hàm phân phối của $S_{1000}$ (đường mảnh), giới hạn hỗn hợp (đường đậm) và $\Phi$ (nét đứt). Hai đường đầu gần như trùng nhau. (b) Mật độ của hỗn hợp, với hai mốt gần $\pm\sqrt{3}/2$, so với mật độ chuẩn tắc (nét đứt), và một biểu đồ tần suất của $10^5$ giá trị mô phỏng của $S_{1000}$.
:::

Với mảng này, $L_n(\varepsilon) \ge \frac34$ với mỗi $\varepsilon < \sqrt{3}/2$, vì số hạng nặng luôn vượt quá $\varepsilon$. Điều kiện Feller cũng không thỏa mãn. Bây giờ thay $\eta \sqrt{3}/2$ bằng một biến $N(0, \frac34)$ độc lập $W$. Tổng Lindeberg vẫn có $L_n(\varepsilon) \ge \frac34 \mathbb{P}(\lvert W \rvert > \varepsilon)$ với $\varepsilon$ nhỏ, và đại lượng này không dần về $0$. Nhưng $S_n = T_n + W$ dần tới $N(0, \frac14) * N(0, \frac34) = N(0, 1)$. Vậy định lý giới hạn trung tâm có thể đúng mà không cần điều kiện Lindeberg, và phần 2 của @thm:lind-lindeberg-feller cần điều kiện Feller.

## Các giá trị lớn hiếm gặp

::: example ex:lind-rare (Phương sai từ các giá trị hiếm)
Cho $Y_k = \pm k$ với xác suất $1/(2k^2)$ mỗi giá trị, và $Y_k = 0$ trong các trường hợp còn lại, độc lập. Mỗi $Y_k$ có phương sai $1$, nên $s_n = \sqrt{n}$, và các tỉ phần $1/n$ thỏa mãn điều kiện Feller. Như @sec:lind-condition đã tính, $L_n(\varepsilon) = 1 - \lfloor \varepsilon \sqrt{n} \rfloor / n \to 1$, và điều kiện Lindeberg không thỏa mãn. Vậy theo phần 2 của @thm:lind-lindeberg-feller, $S_n / \sqrt{n}$ không dần tới $N(0, 1)$.

Thật ra $S_n / \sqrt{n} \to 0$ hầu chắc chắn. Vì $\sum_k \mathbb{P}(Y_k \ne 0) = \sum_k 1/k^2 < \infty$, bổ đề thứ nhất của Borel và Cantelli (@thm:borel-cantelli-first) nói rằng hầu chắc chắn chỉ có hữu hạn $Y_k$ khác $0$. Trên biến cố đó, $S_n$ là hằng số với $n$ lớn, và $S_n / \sqrt{n} \to 0$.
:::

Phương sai của $S_n$ bằng $n$, nhưng nó nằm trên các biến cố có xác suất nhỏ. Ở đây, thang đo đúng cho $S_n$ không phải là $s_n$. Khi phương sai vô hạn, hoàn toàn không có $s_n$. @sec:lind-stable chỉ ra rằng khi đó tổng các biến Pareto cần thang đo $n^{1/\alpha}$, và giới hạn của chúng là các phân phối ổn định, không phải phân phối chuẩn.

::: check chk:lind-examples
1. Với $a_k = 1/\sqrt{k}$, hãy xác định xem $S_n / s_n \Rightarrow Z$ hay không.
2. Trong mảng nặng, tính $\mathbb{P}(S_n > 0)$ ở giới hạn, và so sánh nó với $\frac12$. Vì sao phép so sánh này vô ích cho việc phát hiện sự thất bại?
3. Trong @ex:lind-rare, tính $\mathbb{P}(Y_k = 0 \text{ với mọi } k \ge 2)$.
:::
