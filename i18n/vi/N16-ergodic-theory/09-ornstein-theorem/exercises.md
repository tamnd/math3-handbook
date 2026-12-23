---
title: "Bài tập"
source: content/N16-ergodic-theory/09-ornstein-theorem/exercises.md
source_hash: "17662d55"
translator: agent
reviewed_by: ""
---

::: exercise exr:orn-two-three {level=1}
Hãy nêu một bất biến phân biệt được các phép dịch của $(\frac12, \frac12)$ và $(\frac13, \frac13, \frac13)$. Hãy nêu một bất biến không phân biệt được chúng.
:::

::: exercise exr:orn-six {level=1}
Tìm một phân phối có sáu ký hiệu và có entropy $2$ bit.
:::

::: exercise exr:orn-spectral {level=1}
Chứng minh rằng các hệ đẳng cấu thì đẳng cấu phổ (@def:kpm-spectral-isomorphism).
:::

::: exercise exr:orn-six-brackets {level=1}
Áp dụng mã Meshalkin cho văn bản $(1 \; (0 \; )1 \; (0 \; )0 \; )1$. Sau đó hãy đi ngược lại.
:::

::: exercise exr:orn-product {level=2}
Chứng minh rằng tích của các phép dịch của $p$ và $q$ đẳng cấu với phép dịch của $p \times q$. Phân phối nào ứng với hai đồng xu cân đối độc lập?
:::

::: exercise exr:orn-square {level=2}
Chứng minh rằng hệ $(A^{\mathbb{Z}}, p^{\mathbb{Z}}, \sigma^n)$ đẳng cấu với một phép dịch Bernoulli với mỗi $n \ge 1$. Entropy của nó là bao nhiêu?
:::

::: exercise exr:orn-triangle {level=2}
Chứng minh $\bar d(\mu, \rho) \le \bar d(\mu, \nu) + \bar d(\nu, \rho)$. Gợi ý: ghép hai phép nối tốt nhất với nhau qua quá trình ở giữa bằng các phân phối có điều kiện, rồi lấy trung bình theo các phép dịch.
:::

::: exercise exr:orn-inverse {level=2}
Hãy nêu một quy tắc tính $x$ từ $y$ cho mã Meshalkin, trong một lượt đọc qua một đoạn hữu hạn. Những bit nào vẫn chưa biết?
:::

::: exercise exr:orn-graph {level=2}
Cho $\lambda$ là một phép nối của $(X, \mu, T)$ và $(Y, \nu, S)$ trên các không gian chuẩn, và cho $\varphi : X \to Y$ đo được với $y = \varphi(x)$ với $\lambda$-hầu mọi $(x, y)$. Chứng minh rằng $\varphi$ là một ánh xạ nhân tử và rằng $\lambda = \lambda_\varphi$. Chứng minh rằng $\varphi$ là một đẳng cấu nếu ta còn có $x = \psi(y)$ hầu chắc chắn với một $\psi$ đo được.
:::

::: exercise exr:orn-one-sided {level=2}
Chứng minh rằng các phép dịch một phía của $(\frac14, \frac14, \frac14, \frac14)$ và $(\frac12, \frac18, \frac18, \frac18, \frac18)$ không đẳng cấu.
:::

::: exercise exr:orn-algebra {level=3}
Chứng minh phần 2 của @prop:orn-measure-algebra, theo cả hai chiều.
:::

::: exercise exr:orn-rotations {level=3}
Cho $\gamma$ là số vô tỉ. Tìm một phép nối ergodic của các phép quay theo $2\gamma$ và theo $3\gamma$ mà không là tích, và không nằm trên đồ thị của một ánh xạ theo chiều nào cả.
:::

::: exercise exr:orn-positive {level=3}
Cho $h_\mu(T, \xi) > 0$ với mỗi phân hoạch hữu hạn $\xi$ có $H(\xi) > 0$. Chứng minh rằng $T$ trộn yếu, không dùng @thm:orn-rokhlin-sinai. Chứng minh rằng mỗi nhân tử có cùng tính chất đó.
:::

::: exercise exr:orn-two-coins {level=3}
Chứng minh rằng phép dịch của $(\frac12, \frac12)$ là một nhân tử của phép dịch của $(\frac14, \frac14, \frac14, \frac14)$, còn chiều ngược lại thì không đúng. Tìm vô hạn ánh xạ nhân tử loại này sao cho không có hai ánh xạ nào cho cùng một σ-đại số $\varphi^{-1}\mathcal{C}$ sai khác các tập có độ đo không.
:::

::: exercise exr:orn-k-order {level=3}
Chứng minh rằng một K-tự đẳng cấu trộn mọi bậc $k \ge 2$ (@def:wmx-order-k).
:::

::: exercise exr:orn-roots {level=4 source=ornstein1970}
Cho $p$ là một phân phối trên một tập hữu hạn và $n \ge 1$. Dùng @thm:orn-ornstein, chứng minh rằng phép dịch của $p$ có một căn bậc $n$: có một ánh xạ khả nghịch $R$ trên một tập có độ đo $1$, bảo toàn $p^{\mathbb{Z}}$, với $R^n = \sigma$.
:::

::: exercise exr:orn-finitary {level=4 source=keanesmorodinsky1979}
Một ánh xạ nhân tử $\varphi$ từ $(A^{\mathbb{Z}}, \mu)$ đến $(B^{\mathbb{Z}}, \nu)$ là *finitary* nếu với hầu mọi $x$ có một $n$ sao cho $\varphi(x')_0 = \varphi(x)_0$ với hầu mọi $x'$ có $x'_i = x_i$ với $\lvert i \rvert \le n$. Gọi $W(x)$ là số $n$ nhỏ nhất như vậy.

1. Chứng minh rằng mã Meshalkin và ánh xạ ngược của nó là finitary, với $\mathbb{P}(W > n) = \frac12 u_n$ với $n \ge 1$. Trung bình của $W$ là bao nhiêu?
2. Chứng minh rằng các hợp thành và các tích của những ánh xạ nhân tử finitary là finitary.
3. Tìm một phân phối có $25$ ký hiệu mà phép dịch của nó đẳng cấu với phép dịch của phân phối đều trên $16$ ký hiệu. Đẳng cấu này và ánh xạ ngược của nó phải là finitary.
:::

::: exercise exr:orn-million {level=2 compute=true}
Mã hóa $10^6$ ký hiệu ngẫu nhiên bằng chương trình của @sec:orn-computing. So sánh các tần suất của $125$ từ có độ dài $3$ trong ảnh với phân phối tích.
:::

::: exercise exr:orn-trans {level=2 lean=true}
Định nghĩa trong Lean rằng hai hệ đẳng cấu qua hai ánh xạ mà mỗi ánh xạ là ngược của ánh xạ kia hầu khắp nơi. Chứng minh rằng quan hệ này có tính bắc cầu.
:::

## Cùng trao đổi

Hai người bạn dùng chung từ điển của Meshalkin. Một người gửi ảnh của một văn bản vô tận. Người đọc phải chờ bao lâu để có bit đầu tiên?
