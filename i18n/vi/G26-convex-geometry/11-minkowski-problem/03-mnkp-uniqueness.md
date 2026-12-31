---
title: "Tính duy nhất"
source: content/G26-convex-geometry/11-minkowski-problem/03-mnkp-uniqueness.md
source_hash: "0c17294c"
translator: agent
reviewed_by: ""
---

## Định lý duy nhất của Minkowski

Độ đo $S_K$ không đổi khi ta tịnh tiến $K$. Với các vật thể có điểm trong, ngoài phép tịnh tiến không có gì khác giữ nguyên nó.

::: theorem thm:mnkp-uniqueness (Tính duy nhất sai khác một phép tịnh tiến) {lean="none: Mathlib không có thể tích hỗn hợp và không có độ đo diện tích mặt"}
Cho $n \ge 2$, và cho $K$ và $L$ là các vật thể lồi trong $\mathbb{R}^n$ có điểm trong. Nếu $S_K = S_L$, thì $L = K + x$ với một $x \in \mathbb{R}^n$ nào đó.
:::

::: proof
Lần lượt dùng @eq:mnkp-defining cho $K$, đẳng thức $S_K = S_L$ và phần 1 của @prop:mnkp-area-measure cho $L$, ta được
$$ V(K[n-1], L) = \frac1n \int h_L \, dS_K = \frac1n \int h_L \, dS_L = \operatorname{vol}(L) . $$
Bất đẳng thức thứ nhất của Minkowski (@thm:mixv-first) cho
$$ \operatorname{vol}(L)^n = V(K[n-1], L)^n \ge \operatorname{vol}(K)^{n-1} \operatorname{vol}(L) . $$
Cả hai thể tích đều dương, nên $\operatorname{vol}(L) \ge \operatorname{vol}(K)$. Cũng lập luận đó, sau khi đổi vai trò của $K$ và $L$, cho $\operatorname{vol}(K) \ge \operatorname{vol}(L)$. Vậy hai thể tích bằng nhau, và dấu bằng xảy ra trong @eq:mixv-first. Theo trường hợp dấu bằng xảy ra trong @thm:mixv-first, $L = \lambda K + x$ với $\lambda > 0$. Khi đó $\operatorname{vol}(L) = \lambda^n \operatorname{vol}(K)$, nên $\lambda = 1$.
:::

Chứng minh chỉ dùng độ đo qua các tích phân của các hàm tựa. Nó không đòi hỏi độ đo phải có mật độ hay có nguyên tử. Đây là nét điển hình của lĩnh vực này: các thể tích hỗn hợp và các bất đẳng thức của chúng làm phần việc chính, còn độ đo chỉ ghi sổ.

## Giới hạn của định lý

Định lý cần các điểm trong. Theo phần 6 của @prop:mnkp-area-measure, mọi vật thể có số chiều $n - 1$, nằm trong các siêu phẳng song song và có cùng thể tích $(n-1)$ chiều, đều có cùng độ đo. Trong $\mathbb{R}^3$, một hình tròn bán kính $1$ và một hình vuông cạnh $\sqrt\pi$, cả hai nằm trong mặt phẳng $x_3 = 0$, có độ đo $\pi(\delta_{e_3} + \delta_{-e_3})$. Mọi vật thể có số chiều không quá $n - 2$ đều có độ đo $0$. Định lý cũng cần $n \ge 2$; ta không định nghĩa $S_K$ trên đường thẳng.

Trong mặt phẳng, định lý nhắc lại điều mà Mục 11.1 đã tìm ra cho các đa giác: các cạnh xem như các vectơ xác định một đa giác lồi, sai khác một phép tịnh tiến. Các cạnh của một đa giác là các vectơ $|e| J^{-1} u$, trong đó $u$ là pháp tuyến ngoài của cạnh $e$ và $J$ là phép quay một phần tư vòng của Mục 11.1.

## Tính đối xứng

Định lý biến các đối xứng của độ đo thành các đối xứng của vật thể. Với một vật thể $K$ có điểm trong, gọi $c(K) = \operatorname{vol}(K)^{-1} \int_K x \, dx$ là trọng tâm của nó. Một phép đổi biến (@thm:cvar-linear) cho $c(gK + x) = g c(K) + x$ với mỗi ánh xạ trực giao $g$ và mỗi $x \in \mathbb{R}^n$.

::: corollary cor:mnkp-symmetry (Độ đo đối xứng cho vật thể đối xứng) {lean="none: Mathlib không có độ đo diện tích mặt"}
Cho $n \ge 2$, cho $K$ là một vật thể lồi trong $\mathbb{R}^n$ có điểm trong và có trọng tâm $c(K) = 0$, và cho $g$ là một ánh xạ trực giao.

1. Nếu $g_* S_K = S_K$, thì $gK = K$.
2. $S_{-K}(A) = S_K(-A)$ với mỗi tập Borel $A$. Vậy $K = -K$ khi và chỉ khi $S_K$ chẵn, tức là $S_K(-A) = S_K(A)$ với mọi tập Borel $A$.
:::

::: proof
Theo phần 4 của @prop:mnkp-area-measure, $S_{gK} = g_* S_K = S_K$. Theo @thm:mnkp-uniqueness, $gK = K + x$ với một $x$ nào đó. Khi đó $g c(K) = c(gK) = c(K) + x$, và $c(K) = 0$ cho $x = 0$. Để chứng minh phần 2, áp dụng phần 4 của @prop:mnkp-area-measure với $g = -I$: $S_{-K}(A) = S_K(-A)$. Nếu $S_K$ chẵn, phần 1 với $g = -I$ cho $-K = K$. Nếu $K = -K$, thì $S_K(-A) = S_{-K}(A) = S_K(A)$.
:::

::: check chk:mnkp-uniqueness

1. Tìm hộp $Q$ có $S_Q = \delta_{e_1} + \delta_{-e_1} + 4(\delta_{e_2} + \delta_{-e_2}) + 4(\delta_{e_3} + \delta_{-e_3})$.
2. Chứng minh của @thm:mnkp-uniqueness dùng các điểm trong của $K$ và $L$ ở chỗ nào?
3. Một vật thể lồi $K$ trong mặt phẳng có độ đo $S_K$ chẵn. Hãy chứng minh rằng $K$ có một tâm đối xứng.
:::
