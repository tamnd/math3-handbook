---
title: "Các tập compact của $L^p$"
source: content/N6-measure/08-lp-spaces/08-lsp-compact.md
source_hash: "bc5108e8"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{R}^n$ một tập là compact khi nó đóng và bị chặn. Trong $L^p$ điều này sai, và hai ví dụ cho thấy hai cách nó sai. Các bướu $\mathbf{1}_{[k, k + 1]}$ trên $\mathbb{R}$ có chuẩn $1$, nhưng hai bướu bất kỳ cách nhau một khoảng $2^{1/p}$, nên không có dãy con nào là dãy Cauchy. Khối lượng của chúng thoát ra vô cùng. Các hàm $w_k(x) = \sin(2 \pi k x)$ trên $[0, 1]$, và bằng $0$ ở nơi khác, ở lại trong $[0, 1]$. Nhưng $\langle w_j, w_k \rangle = 0$ với $j \ne k$, nên $\lVert w_j - w_k \rVert_2^2 = \lVert w_j \rVert_2^2 + \lVert w_k \rVert_2^2 = 1$, và một lần nữa không có dãy con nào hội tụ. Chúng dao động ngày càng nhanh.

## Các điều kiện đều

Một phép tịnh tiến nhỏ làm mỗi hàm riêng lẻ thay đổi ít trong $L^p$ (@prop:lsp-translation). Với các $w_k$ điều đó không xảy ra một cách đều. @fig:lsp-translates vẽ $\lVert \tau_h w_k - w_k \rVert_1$ theo $h$.

::: figure fig:lsp-translates {fig=n6-lsp-translates width=0.85}
Khoảng cách $\lVert \tau_h w_k - w_k \rVert_1$ theo $h \in [0, \frac12]$, với $w_k(x) = \sin(2 \pi k x)$ trên $[0, 1]$ và $k = 1, 2, 4$. Mỗi đường cong bắt đầu tại $0$ và đạt $\frac{4}{\pi} \approx 1.27$ tại $h = \frac{1}{2k}$. Đỉnh này dịch về phía $h = 0$ khi $k$ tăng. Vậy không có một $\delta$ duy nhất nào làm khoảng cách nhỏ với mọi $k$ khi $|h| < \delta$.
:::

::: theorem thm:lsp-kolmogorov-riesz (Định lý Kolmogorov-Riesz)
Cho $1 \le p < \infty$ và $\mathcal{F} \subseteq L^p(\mathbb{R}^n)$. Khi đó $\mathcal{F}$ hoàn toàn bị chặn, nghĩa là bao đóng của nó compact, khi và chỉ khi

1. $\mathcal{F}$ bị chặn: $\sup_{f \in \mathcal{F}} \lVert f \rVert_p < \infty$;
2. các tịnh tiến gần nhau một cách đều: $\sup_{f \in \mathcal{F}} \lVert \tau_h f - f \rVert_p \to 0$ khi $h \to 0$;
3. các đuôi nhỏ một cách đều: $\sup_{f \in \mathcal{F}} \int_{|x| > R} |f|^p \to 0$ khi $R \to \infty$.
:::

Đây là **định lý Kolmogorov-Riesz**. Hai dạng của kết luận là như nhau theo @cor:cpt-closed-totally-bounded, vì $L^p$ đầy đủ. Các bướu vi phạm điều kiện 3 và các hàm $w_k$ vi phạm điều kiện 2. Ta chứng minh rằng ba điều kiện là đủ. @exr:lsp-kr-converse chứng minh rằng chúng là cần.

::: proof
Cho $\delta > 0$, và cho $C = \sup_{f \in \mathcal{F}} \lVert f \rVert_p$. Theo điều kiện 3 chọn $R$ với $\int_{|x| > R} |f|^p < \delta^p$ với mọi $f \in \mathcal{F}$, và cho $K$ là hình cầu đóng $|x| \le R$. Theo điều kiện 2 chọn $\varepsilon > 0$ với $\lVert \tau_h f - f \rVert_p < \delta$ với mọi $|h| \le \varepsilon$ và $f \in \mathcal{F}$. Cho $\varphi$ là một hàm làm trơn và $q$ là số mũ liên hợp của $p$. Theo @eq:lsp-mollify-bound, $\lVert f * \varphi_\varepsilon - f \rVert_p \le \delta$ với mọi $f \in \mathcal{F}$.

Chứng minh của @prop:lsp-mollify cho, với mọi $f \in \mathcal{F}$ và $x$,
$$ |f * \varphi_\varepsilon(x)| \le C \lVert \varphi_\varepsilon \rVert_q , \qquad |f * \varphi_\varepsilon(x + h) - f * \varphi_\varepsilon(x)| \le \lVert \tau_h f - f \rVert_p \lVert \varphi_\varepsilon \rVert_q . $$
Theo các điều kiện 1 và 2, các hàm $f * \varphi_\varepsilon$ trên $K$ bị chặn và đồng liên tục. Theo định lý Arzelà-Ascoli (@thm:asc-arzela-ascoli) chúng tạo thành một tập hoàn toàn bị chặn của $C(K)$ với chuẩn đều. Vậy có $f_1, \dots, f_N \in \mathcal{F}$ sao cho mỗi $f \in \mathcal{F}$ có một $i$ với $|f * \varphi_\varepsilon - f_i * \varphi_\varepsilon| < \delta \, m(K)^{-1/p}$ trên $K$. Với $i$ này, tách $f - f_i$ thành phần ngoài $K$ và phần trên $K$, và tách phần trên $K$ làm ba:
$$ \lVert f - f_i \rVert_p \le \lVert (f - f_i) \mathbf{1}_{\mathbb{R}^n \setminus K} \rVert_p + \lVert f - f * \varphi_\varepsilon \rVert_p + \lVert (f * \varphi_\varepsilon - f_i * \varphi_\varepsilon) \mathbf{1}_K \rVert_p + \lVert f_i * \varphi_\varepsilon - f_i \rVert_p . $$
Bốn số hạng lần lượt không quá $2\delta$, $\delta$, $\delta$ và $\delta$. Vậy các hình cầu bán kính $5 \delta$ tâm $f_1, \dots, f_N$ phủ $\mathcal{F}$, và $\mathcal{F}$ hoàn toàn bị chặn.
:::

Chứng minh xấp xỉ cả họ bằng các hàm trơn, vốn được Arzelà và Ascoli kiểm soát. Cùng ý tưởng đó với các trung bình trên các hình lập phương nhỏ thay cho $\varphi_\varepsilon$ cho một chứng minh chỉ dùng các hàm bậc thang.

::: check chk:lsp-compact
1. Điều kiện nào trong ba điều kiện đúng với các bướu $\{\mathbf{1}_{[k, k + 1]} : k \ge 1\}$ trong $L^1(\mathbb{R})$?
2. Tìm $\lVert \tau_h w_k - w_k \rVert_2$ với $h = \frac{1}{2k}$, bỏ qua hai mảnh đầu mút có độ dài $\frac{1}{2k}$.
3. Tập $\{\mathbf{1}_{[0, t]} : 0 \le t \le 1\}$ có hoàn toàn bị chặn trong $L^1(\mathbb{R})$ không?
:::
