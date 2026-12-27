---
title: Đặc trưng Euler và Gauss-Bonnet
source: content/G4-manifolds/10-de-rham/08-drc-link-g3.md
source_hash: "203dcd17"
translator: agent
reviewed_by: ""
---

G3 đã định nghĩa đặc trưng Euler của một mặt compact là $V - E + F$ với một phép tam giác phân, chứng minh rằng nó không phụ thuộc vào phép tam giác phân, và tính độ cong toàn phần $\int K \, dA = 2\pi\chi$. Mục này chứng tỏ rằng $V - E + F$ là tổng đan dấu của các số Betti, và đọc định lý Gauss-Bonnet như một mệnh đề về một lớp trong $H^2$.

## Hai đặc trưng Euler {#sec:drc-link-g3-euler link=G3}

::: proposition prop:drc-euler (Hai đặc trưng Euler trùng nhau) {lean="none: phát biểu dùng đối đồng điều de Rham, mà Mathlib không có"}
Cho $S$ là một mặt compact với một phép tam giác phân $\mathcal{T}$ có $V$ đỉnh, $E$ cạnh và $F$ mặt. Khi đó
$$ V - E + F = b_0(S) - b_1(S) + b_2(S) = \chi(S) . $$ {#eq:drc-euler}
:::

::: proof
1. Cho $n_0 = V$, $n_1 = E$, $n_2 = F$, cho $\partial_k$ là các ma trận biên của $\mathcal{T}$ trên $\mathbb{R}$, và cho $r_k$ là hạng của chúng, với $r_0 = r_3 = 0$. Các số Betti đơn hình là $\beta_k = n_k - r_k - r_{k+1}$, như trong @alg:drc-betti. Khi đó
$$ \beta_0 - \beta_1 + \beta_2 = (n_0 - r_1) - (n_1 - r_1 - r_2) + (n_2 - r_2) = n_0 - n_1 + n_2 , $$
vì các hạng triệt tiêu nhau từng cặp.
2. Đồng điều đơn hình của $\mathcal{T}$ trên $\mathbb{R}$ là đồng điều kỳ dị của $S$ [@hatcher2002, Theorem 2.27]. Theo @thm:drc-de-rham, $H^k(S) \cong \operatorname{Hom}(H_k(S; \mathbb{R}), \mathbb{R})$, nên $\beta_k = b_k(S)$.
:::

Phần 1 là đại số tuyến tính và đúng với mỗi phức hữu hạn. Phần 2 dựa trên hai định lý mà ta đã phát biểu. Kết quả cho một chứng minh mới rằng $V - E + F$ không phụ thuộc vào phép tam giác phân (@thm:ggb-chi-invariant), vì vế phải của @eq:drc-euler không nhắc đến $\mathcal{T}$. Nó cũng mở rộng đặc trưng Euler của @def:ggb-euler-characteristic cho các mặt không định hướng được, mà G3 không xét, với $\chi(\mathbb{R}P^2) = 1$ và $\chi = 0$ cho chai Klein.

## Gauss-Bonnet như một mệnh đề về một lớp {#sec:drc-link-g3-class link=G3}

Cho $S$ là một mặt định hướng liên thông compact với một mêtric Riemann, và cho $dA$ là dạng diện tích của nó. Dạng $K \, dA$ là một $2$-dạng, nên nó đóng. Theo tính đơn ánh trong phần 1 của @thm:drc-top-cohomology, mà ta đã phát biểu không kèm chứng minh, lớp của nó được xác định bởi tích phân của nó. Với $S = T^2$, @prop:drc-torus chứng minh điều này. Cho $\mu$ là một $2$-dạng bất kỳ với $\int_S \mu = 1$. Khi đó định lý Gauss-Bonnet (@thm:ggb-gauss-bonnet) nói rằng
$$ [K \, dA] = 2\pi\chi(S) \, [\mu] \quad \text{trong } H^2(S) . $$ {#eq:drc-gauss-bonnet-class}
Hãy đổi mêtric. Khi đó $K$ và $dA$ thay đổi, nhưng lớp thì không, vì tích phân vẫn là $2\pi\chi(S)$. Chương 9 đã chỉ ra nhiều hơn: một cách địa phương, $K \, dA = -d\theta$ với dạng liên thông $\theta$ của một khung (@eq:stk-connection-curvature). Vậy $K \, dA$ khớp trên mỗi tập có một khung, và lớp của nó là một vật cản đối với một khung trên toàn bộ $S$. Lớp của $K \, dA / 2\pi$ là lớp Euler của phân thớ tiếp xúc, và tích phân của nó là $\chi(S)$. Quyển dự kiến G11 dựng các lớp như vậy cho các phân thớ vectơ, từ độ cong của một liên thông.

Với một mặt $S \subset \mathbb{R}^3$, ánh xạ Gauss $N \colon S \to S^2$ kéo lùi dạng diện tích của $S^2$ về $K \, dA$. Vậy @eq:drc-gauss-map cho $\deg N \cdot 4\pi = 2\pi\chi(S)$, và
$$ \deg N = \tfrac{1}{2}\chi(S) = 1 - g $$ {#eq:drc-gauss-map-degree}
với mặt giống $g$. Mặt cầu có $\deg N = 1$, mặt xuyến có $0$, và mặt giống $2$ có $-1$. Ánh xạ Gauss của mặt xuyến là toàn ánh, nhưng phần ngoài và phần trong triệt tiêu nhau trong phép đếm @eq:drc-degree-count.

## Quả cầu lông, hai lần {#sec:drc-link-g3-hairy link=G3}

G3 đã chứng minh rằng mỗi trường vectơ trên một mặt định hướng compact với $\chi \ne 0$ đều có một không điểm (@thm:ggb-hairy-ball). Chứng minh đó cộng các chỉ số của các không điểm và dùng định lý Poincaré-Hopf (@thm:ggb-poincare-hopf). @prop:drc-hairy-ball chứng minh trường hợp $S^2$ theo một cách khác. Một trường không có không điểm sẽ làm cho ánh xạ xuyên tâm đối đồng luân với ánh xạ đồng nhất, mâu thuẫn với $\deg a = -1$. Chứng minh bằng bậc dùng được trên mọi mặt cầu chẵn chiều $S^{2k}$, và trường hợp $k = 1$ là mặt cầu của G3. Chứng minh bằng chỉ số dùng được trên mọi mặt với $\chi \ne 0$. Hopf đã kết hợp hai ý tưởng này: trên mỗi đa tạp compact, tổng các chỉ số của một trường có các không điểm cô lập là $\chi(M)$ của @eq:drc-euler-characteristic [@hopf1927]. G9 chứng minh điều này bằng các số giao (@thm:oint-poincare-hopf).

::: check chk:drc-link-g3
1. Một phép tam giác phân của chai Klein có $V = 16$ và $E = 48$. Hãy tìm $F$ từ @prop:drc-euler và các số Betti $1, 1, 0$.
2. Hãy tìm $\deg N$ cho mặt giống $3$ trong $\mathbb{R}^3$.
3. Vì sao lớp @eq:drc-gauss-bonnet-class bằng $0$ với mặt xuyến, mặc dù $K \, dA$ không bằng $0$ ở đó?
:::
