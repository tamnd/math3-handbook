---
title: "Các hàm tử thớ khác"
source: content/F14-monoidal-categories/10-tannaka-finite-groups/06-tnfg-fibre-functors.md
source_hash: "73dcc399"
translator: agent
reviewed_by: ""
---

Bây giờ ta chỉ biết phạm trù $\operatorname{Rep}_K(G)$ cùng với tích tensor của nó, và ta phải tự chọn các không gian. Có phải chỉ có một cách chọn không?

::: definition def:tnfg-fibre-functor (Hàm tử thớ)
Một **hàm tử thớ** (fibre functor) trên một [[tensor-category|phạm trù tensor]] $\mathcal{C}$ trên $K$ là một hàm tử monoidal mạnh $K$-tuyến tính và khớp $\omega' \colon \mathcal{C} \to \mathsf{Vect}_K$. Khi $\mathcal{C}$ là đối xứng, $\omega'$ được gọi là *đối xứng* nếu nó thỏa mãn @eq:tnfg-symmetric. Một đẳng cấu giữa các hàm tử thớ là một đẳng cấu tự nhiên monoidal.
:::

Theo @cor:rgpv-faithful, một hàm tử thớ là trung thành và có các giá trị hữu hạn chiều. Tên gọi này đến từ tôpô: một hệ các không gian vectơ trên các điểm của một không gian có một thớ tại mỗi điểm.

## Trên một trường đóng đại số

Theo @prop:tnfg-points, một hàm tử thớ $\omega'$ trên $\operatorname{Rep}_K(G)$ đẳng cấu với $\omega$ khi và chỉ khi đại số $\omega'(K^G)$ có một đồng cấu đến $K$.

::: theorem thm:tnfg-unique (Tính duy nhất của hàm tử thớ đối xứng)
Cho $K$ là một trường đóng đại số có đặc số tùy ý và $G$ là một nhóm hữu hạn. Mỗi hàm tử thớ đối xứng trên $\operatorname{Rep}_K(G)$ đẳng cấu với hàm tử quên.
:::

::: proof
Cho $\omega'$ là một hàm tử thớ đối xứng và $B = \omega'(K^G)$. Đại số này là hữu hạn chiều, và $B \neq 0$ theo @cor:rgpv-faithful. Phép nhân $m$ của $K^G$ là giao hoán, nên $m \circ \sigma = m$ đối với phép đổi chỗ $\sigma$. Theo @eq:tnfg-symmetric, ta được $\omega'(m) \circ \varphi \circ \tau = \omega'(m) \circ \omega'(\sigma) \circ \varphi = \omega'(m) \circ \varphi$, nên $B$ là giao hoán. Cho $J$ là một iđêan tối đại của $B$. Khi đó $B / J$ là một trường mở rộng hữu hạn của $K$, nên bằng $K$. Ánh xạ $B \to B/J = K$ là một đồng cấu đại số, và @prop:tnfg-points cho đẳng cấu $\omega' \cong \omega$.
:::

Vậy trên một trường như thế, phạm trù $\operatorname{Rep}_K(G)$, cùng với cấu trúc $K$-tuyến tính, tích tensor và phép đối xứng của nó, xác định nhóm $G$ sai khác một đẳng cấu (@exr:tnfg-determines). Với $D_4$ và $Q_8$, hãy so sánh với @cor:rphf-d4-q8. Phép đối xứng là cần thiết: có những nhóm không đẳng cấu mà các phạm trù biểu diễn trên $\mathbb{C}$ của chúng tương đương với nhau như các phạm trù monoidal [@etingofgelaki2001]. Ngoài ra, @exr:tnfg-quaternions có một hàm tử thớ không đối xứng, và không đẳng cấu với $\omega$ trên bất kỳ trường nào có đặc số khác 2.

## Trên các số hữu tỉ

Bây giờ cho $K$ là một trường bất kỳ có đặc số khác 2. Như trong @sec:tnfg-opening, viết $V = V_+ \oplus V_-$ với một biểu diễn $V$ của $\mathbb{Z}/2$, và cho $L$ là đường thẳng với $g = -1$. Với $d \in K^\times$, cho $\omega_d$ là hàm tử quên với $\varphi_0 = 1$ và
$$ \varphi(v \otimes w) = \begin{cases} d \, v \otimes w & \text{nếu } v \in V_- \text{ và } w \in W_- , \\ v \otimes w & \text{nếu } v \in V_+ \text{ hoặc } w \in W_+ . \end{cases} $$ {#eq:tnfg-twisted}
Ta gọi $\omega_d$ là một *hàm tử thớ xoắn*. Với $d = 1$, đó là $\omega$.

::: proposition prop:tnfg-twisted (Các hàm tử thớ xoắn cho nhóm cấp 2)
Cho $K$ là một trường có đặc số khác 2.

1. Với mỗi $d \in K^\times$, hàm tử $\omega_d$ là một hàm tử thớ đối xứng trên $\operatorname{Rep}_K(\mathbb{Z}/2)$.
2. Ta có $\omega_d \cong \omega_{d'}$ khi và chỉ khi $d = c^2 d'$ với một $c \in K^\times$ nào đó.
3. Ta có $\omega_d(K^{\mathbb{Z}/2}) \cong K[y]/(y^2 - d)$ như các đại số.
:::

::: proof
*Phần 1.* Thừa số trong @eq:tnfg-twisted là $1$ hoặc $d$. Trên $v \otimes w \otimes w'$, cả hai vế của @eq:mnct-lax-assoc cho $d$ nếu ít nhất hai trong ba vectơ thuộc các phần trừ, và cho $1$ nếu có nhiều nhất một vectơ như thế. Với vật đơn vị, thừa số là $1$. Quy tắc này đối xứng theo $v$ và $w$. Vậy $\omega_d$ là một hàm tử thớ đối xứng.

*Phần 2.* Cho $\mu \colon L \otimes L \to K$ là đẳng cấu với $1 \otimes 1 \mapsto 1$. Cho $\eta \colon \omega_d \Rightarrow \omega_{d'}$ là một đẳng cấu monoidal và $\eta_L = c$. Do tính tự nhiên đối với $\mu$ và do $\eta_K = 1$, ta có $\eta_{L \otimes L} = 1$. Vậy @eq:mnct-transformation trên $L \otimes L$ nói rằng $d = d' c^2$. Ngược lại, giả sử $d = c^2 d'$. Khi đó $\eta_V = 1$ trên $V_+$ và $\eta_V = c$ trên $V_-$ là một đẳng cấu monoidal.

*Phần 3.* Các hàm $1$ và $y$ với $y(0) = 1$ và $y(1) = -1$ là một cơ sở của $K^{\mathbb{Z}/2}$, và $y$ thuộc phần trừ. Trong $K^{\mathbb{Z}/2}$, ta có $y^2 = 1$, nên trong $\omega_d(K^{\mathbb{Z}/2})$, ta có $y^2 = d$.
:::

Không có hàm tử thớ nào khác trên $\operatorname{Rep}_K(\mathbb{Z}/2)$, sai khác một đẳng cấu (@exr:tnfg-all-fibre).

::: example ex:tnfg-sqrt-two (Trường hợp $d = 2$ trên các số hữu tỉ)
Cho $K = \mathbb{Q}$. Đại số $\omega_2(\mathbb{Q}^{\mathbb{Z}/2})$ là $\mathbb{Q}[y]/(y^2 - 2) = \mathbb{Q}(\sqrt{2})$. Trường này không có đồng cấu nào đến $\mathbb{Q}$, nên $\omega_2 \not\cong \omega$ (@fig:tnfg-twist). Trên $\mathbb{R}$, ta có thể lấy $c = \sqrt{2}$, và hai hàm tử trở nên đẳng cấu. Các lớp của $\mathbb{Q}^\times$ theo môđun các bình phương được cho bởi các số nguyên không có ước chính phương $\pm 1, \pm 2, \pm 3, \pm 5, \dots$, nên trên $\mathbb{Q}$ có vô hạn hàm tử thớ.
:::

::: figure fig:tnfg-twist {fig=f14-tnfg-twist width=0.95}
Hai hàm tử thớ cho $\mathbb{Z}/2$ trên $\mathbb{Q}$. Bên trái: với $\omega$, đại số các hàm có $y^2 = 1$, với hai điểm hữu tỉ. Bên phải: với $\omega_2$, đại số ấy có $y^2 = 2$, và các điểm $\pm \sqrt{2}$ không hữu tỉ.
:::

::: check chk:tnfg-fibre-functors
1. Với những $d \in \mathbb{R}^\times$ nào thì $\omega_d \cong \omega$ trên $\mathbb{R}$? Sai khác một đẳng cấu, $\operatorname{Rep}_{\mathbb{R}}(\mathbb{Z}/2)$ có bao nhiêu hàm tử thớ?
2. Chứng minh của @thm:tnfg-unique dùng giả thiết $\omega'$ là đối xứng ở chỗ nào?
:::
