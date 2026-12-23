---
title: "Tóm tắt"
source: content/N16-ergodic-theory/10-ergodic-decomposition/summary.md
source_hash: "0f91a960"
translator: agent
reviewed_by: ""
---

- Xét một hệ khả nghịch trên một không gian chuẩn. Các σ-đại số bất biến của nó là các σ-đại số của các nhân tử khả nghịch của nó, sai khác các tập có độ đo không. Kỳ vọng có điều kiện theo một σ-đại số bất biến giao hoán với $T$.
- Với mỗi σ-đại số $\mathcal{Y}$ trên một không gian chuẩn có các độ đo $\mu_x$ với $\int f \, d\mu_x = \mathbb{E}[f \mid \mathcal{Y}](x)$. Chúng duy nhất hầu khắp nơi, và $T_*\mu_x = \mu_{Tx}$ nếu $\mathcal{Y}$ bất biến và $T$ khả nghịch.
- Với $\mathcal{Y} = \mathcal{I}$, hầu mọi $\mu_x$ là bất biến và ergodic. Vậy $\mu$ là một trung bình của các độ đo ergodic, theo một cách duy nhất.
- Phép nối $\mu \times_{\mathcal{Y}} \mu$ chọn hai điểm độc lập trên cùng một thớ. Tích phân của $f(x) \, g(x')$ là $\int \mathbb{E}[f \mid \mathcal{Y}] \, \mathbb{E}[g \mid \mathcal{Y}] \, d\mu$.
- Ánh xạ đồng nhất rời với mỗi hệ ergodic, và mỗi hệ có phổ rời rạc rời với mỗi hệ trộn yếu.
- Hàm $\mathbb{E}[f \overline{g} \mid \mathcal{Y}]$ là một tích vô hướng với các hàm của nhân tử làm vô hướng. Tích chập $H * f$ là một ma trận trên mỗi thớ.

| σ-đại số $\mathcal{Y}$ | Độ đo có điều kiện $\mu_x$ | $\mu \times_{\mathcal{Y}} \mu$ |
| --- | --- | --- |
| $\{\emptyset, X\}$ | $\mu$ | $\mu \times \mu$ |
| một phân hoạch thành các tập $A_i$ có độ đo dương | $\mu(\,\cdot \mid A_i)$ với $x \in A_i$ | $\sum_i \mu(A_i) \, \mu(\,\cdot \mid A_i)^2$ |
| tọa độ thứ nhất của xuyến | $\delta_x \times m$ | phân phối của $(x, y), (x, y')$ |
| σ-đại số $\mathcal{I}$ các tập bất biến | phần ergodic của $x$ | hai điểm trong cùng một phần |
| $\mathcal{B}$ | $\delta_x$ | phân phối của $(x, x)$ |

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{Y}$ | σ-đại số nằm trong $\mathcal{B}$, thường là $\pi^{-1}\mathcal{C}$ | @sec:edc-factors |
| $\pi$ | ánh xạ nhân tử tới nhân tử $(Y, \mathcal{C}, \nu, S)$ | @sec:edc-factors |
| $\mu_x$, $\mu_y$ | các độ đo có điều kiện, theo điểm của $X$ hoặc của $Y$ | @sec:edc-disintegration |
| $\mathcal{I}$ | σ-đại số các tập bất biến | @sec:edc-ergodic |
| $\mathcal{M}(X)$, $\mathcal{E}(X, T)$ | các độ đo xác suất, và các độ đo ergodic trong số đó | @sec:edc-unique |
| $\mu \times_{\mathcal{Y}} \mu$ | phép nối độc lập tương đối | @sec:edc-relative |
| $X \times_Y X$ | các cặp điểm trên cùng một thớ | @sec:edc-relative |
| $H * f$ | tích chập trên nhân tử | @sec:edc-module |
