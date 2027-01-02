---
title: "Tái sinh"
source: content/C13-monte-carlo-methods/06-general-state-chains/05-gssc-regeneration.md
source_hash: "3fe39775"
translator: agent
reviewed_by: ""
---

Ta giữ tập $C$, hằng số $\varepsilon \in (0, 1)$, phân phối $\nu$ của @eq:gssc-one-step, và xích tách $\check{X}_n = (X_n, Y_n)$ của @def:gssc-split-chain xuất phát từ một phân phối ban đầu $\check{\mu}$. Cho $\alpha = C \times \{1\}$ là nguyên tử của nó. Theo Phần 3 của @thm:gssc-nummelin-split, xích bắt đầu lại từ đầu từ $\check{\nu}$ tại thời điểm ngay sau mỗi lần thăm $\alpha$.

::: definition def:gssc-regeneration-time (Thời điểm tái sinh) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Cho $\sigma_0 = \inf\{n \ge 0 : \check{X}_n \in \alpha\}$ và $\sigma_k = \inf\{n > \sigma_{k-1} : \check{X}_n \in \alpha\}$ với $k \ge 1$, với quy ước $\inf \emptyset = \infty$. Các **thời điểm tái sinh** là $T_k = \sigma_{k-1} + 1$ với $k \ge 1$, và $T_0 = 0$. Với $k \ge 0$ có $T_{k+1} < \infty$, *chu kỳ* thứ $k$ là dãy hữu hạn
$$ \mathsf{C}_k = (\check{X}_{T_k}, \check{X}_{T_k + 1}, \ldots, \check{X}_{T_{k+1} - 1}) , $$
và độ dài của nó là $L_k = T_{k+1} - T_k$.
:::

Chu kỳ $\mathsf{C}_0$ là *đoạn trễ*: nó xuất phát từ $\check{\mu}$, không phải từ $\check{\nu}$. Một thời điểm tái sinh không phải là thời điểm dừng đối với lọc của $(X_n)$, vì nó phụ thuộc vào các đồng xu. Nó là một thời điểm dừng đối với $(\check{\mathcal{F}}_n)$: $\{\sigma_k = n\}$ được quyết định bởi $\check{X}_0, \ldots, \check{X}_n$, và $\{T_k = n\} = \{\sigma_{k-1} = n - 1\}$. Một chu kỳ lấy giá trị trong tập $W = \bigsqcup_{\ell \ge 1} \check{E}^\ell$ các dãy hữu hạn, với σ-đại số có các tập là các hợp $\bigcup_\ell B_\ell$ với $B_\ell$ đo được trong $\check{E}^\ell$. Biến cố $\{\mathsf{C}_0 \in B_\ell\} = \{T_1 = \ell\} \cap \{(\check{X}_0, \ldots, \check{X}_{\ell - 1}) \in B_\ell\}$ đo được, nên $\mathsf{C}_0$ là một phần tử ngẫu nhiên của $W$ trên $\{T_1 < \infty\}$.

Với một xích đếm được và một trạng thái $x$, tập $C = \{x\}$ thỏa mãn điều kiện @eq:gssc-one-step với $\nu = P(x, \cdot)$ và mọi $\varepsilon \in (0, 1)$. Ở đó không cần đồng xu: trạng thái $x$ đã là một nguyên tử, và các chu kỳ là các chuyến đi của @prop:cmc-excursions-iid. Đồng xu tạo ra một nguyên tử ở nơi xích không có nguyên tử nào.

::: proposition prop:gssc-cycles-iid (Các chu kỳ là i.i.d.) {lean="none: Mathlib has no strong Markov property for chains"}
Cho $\check{\mathbb{P}}_{\check{\mu}}(\check{X}_n \in \alpha \text{ với vô số } n) = 1$. Khi đó dưới $\check{\mathbb{P}}_{\check{\mu}}$, mọi $T_k$ đều hữu hạn, các chu kỳ $\mathsf{C}_0, \mathsf{C}_1, \mathsf{C}_2, \ldots$ độc lập, và $\mathsf{C}_1, \mathsf{C}_2, \ldots$ đều có phân phối của $\mathsf{C}_0$ dưới $\check{\mathbb{P}}_{\check{\nu}}$. Nói riêng, các độ dài $L_1, L_2, \ldots$ là i.i.d. với phân phối của $T_1 = \sigma_0 + 1$ dưới $\check{\mathbb{P}}_{\check{\nu}}$.
:::

::: proof
Các lần thăm $\alpha$ là vô số, nên mọi $\sigma_k$ và mọi $T_k$ hữu hạn hầu chắc chắn. Cố định $k \ge 1$. Trước hết ta chỉ ra rằng, với mỗi $F$ đo được bị chặn trên không gian quỹ đạo và mỗi $A \in \check{\mathcal{F}}_{\sigma_{k-1}}$,
$$ \check{\mathbb{E}}_{\check{\mu}}[F \circ \theta_{T_k} ; A] = \check{\mathbb{P}}_{\check{\mu}}(A) \, \check{\mathbb{E}}_{\check{\nu}}[F] . $$ {#eq:gssc-regen-markov}
Vì $\theta_{T_k} = \theta_1 \circ \theta_{\sigma_{k-1}}$, tính Markov mạnh (@thm:mkv-strong-markov) tại thời điểm dừng hữu hạn $\sigma_{k-1}$ cho $\check{\mathbb{E}}_{\check{\mu}}[F \circ \theta_{T_k} ; A] = \check{\mathbb{E}}_{\check{\mu}}[u(\check{X}_{\sigma_{k-1}}) ; A]$ với $u(\check{x}) = \check{\mathbb{E}}_{\check{x}}[F \circ \theta_1]$. Theo tính Markov đơn giản, $u(\check{x}) = \int \check{P}(\check{x}, d\check{z}) \, \check{\mathbb{E}}_{\check{z}}[F]$. Với $\check{x} \in \alpha$, đại lượng này là $\int \check{\mathbb{E}}_{\check{z}}[F] \, \check{\nu}(d\check{z}) = \check{\mathbb{E}}_{\check{\nu}}[F]$, và $\check{X}_{\sigma_{k-1}} \in \alpha$. Điều này chứng minh @eq:gssc-regen-markov.

Các chu kỳ $\mathsf{C}_0, \ldots, \mathsf{C}_{k-1}$ là các hàm của $\check{X}_0, \ldots, \check{X}_{\sigma_{k-1}}$, và các biến cố mà chúng xác định nằm trong $\check{\mathcal{F}}_{\sigma_{k-1}}$. Các chu kỳ sau là các chu kỳ của quỹ đạo đã dịch: $\mathsf{C}_{k + j} = \mathsf{C}_j \circ \theta_{T_k}$ với $j \ge 0$. Lấy các tập đo được $B_0, \ldots, B_k$ của $W$, $A = \{\mathsf{C}_0 \in B_0, \ldots, \mathsf{C}_{k-1} \in B_{k-1}\}$ và $F = \mathbf{1}_{\{\mathsf{C}_0 \in B_k\}}$. Khi đó @eq:gssc-regen-markov cho
$$ \check{\mathbb{P}}_{\check{\mu}}(\mathsf{C}_0 \in B_0, \ldots, \mathsf{C}_k \in B_k) = \check{\mathbb{P}}_{\check{\mu}}(\mathsf{C}_0 \in B_0, \ldots, \mathsf{C}_{k-1} \in B_{k-1}) \, \check{\mathbb{P}}_{\check{\nu}}(\mathsf{C}_0 \in B_k) . $$
Với $F = \mathbf{1}_{\{T_1 < \infty\}}$ và $A = \Omega$, đẳng thức @eq:gssc-regen-markov cũng nói rằng $\check{\mathbb{P}}_{\check{\nu}}(T_1 < \infty) = \check{\mathbb{P}}_{\check{\mu}}(T_{k+1} < \infty) = 1$, nên $\mathsf{C}_0$ được xác định $\check{\mathbb{P}}_{\check{\nu}}$-hầu chắc chắn. Bằng quy nạp theo $k$, phân phối đồng thời của $\mathsf{C}_0, \ldots, \mathsf{C}_k$ là tích của phân phối của $\mathsf{C}_0$ dưới $\check{\mathbb{P}}_{\check{\mu}}$ và $k$ bản sao của phân phối của nó dưới $\check{\mathbb{P}}_{\check{\nu}}$. Đây là khẳng định.
:::

Cùng lập luận đó, với $\mathsf{C}_k$ được thay bằng $(\mathsf{C}_k, \mathsf{C}_{k+1}, \ldots)$, chỉ ra rằng toàn bộ tương lai $\check{X} \circ \theta_{T_k}$ độc lập với $\check{\mathcal{F}}_{\sigma_{k-1}}$ và có phân phối $\check{\mathbb{P}}_{\check{\nu}}$. Một hàm của một chu kỳ, chẳng hạn độ dài của nó hay tổng $\sum_{n = T_k}^{T_{k+1} - 1} f(X_n)$, thừa hưởng tính độc lập này.

## Các thời điểm tái sinh của xích AR(1)

Với xích AR(1) có $\rho = 0.9$, $C = [-1, 1]$ và $\varepsilon = 0.03895$, chương trình chạy xích tách $10^5$ bước từ $X_0 = 3$ với hạt giống $(2026, 65)$. Nó tìm được $2700$ thời điểm tái sinh, trung bình một lần sau mỗi $37.04$ bước. Các thời điểm tái sinh nhỏ hơn $300$ là $15, 22, 25, 57, 137$ và $158$. @fig:gssc-regeneration cho thấy $300$ bước đầu của một lần chạy khác, do chương trình vẽ hình thực hiện với các số ngẫu nhiên của riêng nó; ở đó các thời điểm tái sinh là $8, 92, 102$ và $126$. Tại mỗi thời điểm $T_k$ này, xích ở trong $C$ tại thời điểm $T_k - 1$ và đồng xu của nó ra $1$. Nhiều lần thăm $C$ trôi qua mà không có tái sinh, vì mỗi đồng xu có xác suất $0.039$.

::: figure fig:gssc-regeneration {fig=c13-gssc-regeneration width=0.95}
300 bước đầu của một lần chạy xích AR(1) tách từ $X_0 = 3$, do chương trình vẽ hình thực hiện. Dải là $C = [-1, 1]$. Một đường thẳng đứng đánh dấu mỗi thời điểm tái sinh $T_k$: trạng thái ở đó được rút từ $\nu$, độc lập với quá khứ.
:::

::: check chk:gssc-regeneration

1. Vì sao $T_1 = \sigma_0 + 1$, chứ không phải $\sigma_0$, là thời điểm đầu tiên mà xích bắt đầu lại từ đầu?
2. Nói chung, $\{T_1 = n\}$ có thuộc $\sigma(X_0, \ldots, X_n)$ không? Có thuộc $\check{\mathcal{F}}_n$ không?
3. Dưới $\check{\mathbb{P}}_{\check{\nu}}$, chỉ ra rằng $T_1 \ge 1$, và rằng $\check{\mathbb{P}}_{\check{\nu}}(T_1 = 1) = \varepsilon \nu(C)$.
:::
