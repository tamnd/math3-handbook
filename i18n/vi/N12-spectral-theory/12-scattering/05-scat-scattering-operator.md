---
title: "Toán tử tán xạ"
source: content/N12-spectral-theory/12-scattering/05-scat-scattering-operator.md
source_hash: "6a5fcf62"
translator: agent
reviewed_by: ""
---

Giả sử $\Omega_\pm$ tồn tại. Trong quá khứ xa, một trạng thái $\psi = \Omega_- \varphi_-$ chuyển động như $e^{-itH_0} \varphi_-$. Nếu ta cũng có $\psi \in \operatorname{ran} \Omega_+$ thì $\psi = \Omega_+ \varphi_+$ với $\varphi_+ = \Omega_+^* \psi$, vì $\Omega_+^* \Omega_+ = I$, và trong tương lai xa $\psi$ chuyển động như $e^{-itH_0} \varphi_+$. Ánh xạ $\varphi_- \mapsto \varphi_+$ là điều mà một thí nghiệm đo được: các trạng thái tự do đi vào, và các trạng thái tự do đi ra.

::: definition def:scat-scattering-operator (Toán tử tán xạ)
**Toán tử tán xạ** của cặp $(H, H_0)$ là $S = \Omega_+^* \Omega_-$.
:::

Toán tử $S$ là một toán tử co, vì $\Omega_+^*$ và $\Omega_-$ là các toán tử co. Nó được dựng từ $H$, nhưng nó tác động lên các trạng thái tự do, và nó giao hoán với chuyển động tự do.

::: proposition prop:scat-commutes (Toán tử tán xạ giao hoán với $H_0$)
Ta có $e^{isH_0} S = S e^{isH_0}$ với mọi $s \in \mathbb{R}$. Nếu $\operatorname{ran} \Omega_+ = \operatorname{ran} \Omega_-$, nói riêng nếu $\Omega_\pm$ đầy đủ, thì $S$ unita.
:::

::: proof
Theo phần 2 của @thm:scat-intertwining với $-s$, ta có $e^{-isH} \Omega_+ = \Omega_+ e^{-isH_0}$, và lấy liên hợp thì được $\Omega_+^* e^{isH} = e^{isH_0} \Omega_+^*$. Do đó
$$ e^{isH_0} S = \Omega_+^* e^{isH} \Omega_- = \Omega_+^* \Omega_- e^{isH_0} = S e^{isH_0} . $$
Với một phép đẳng cự $\Omega$, toán tử $\Omega \Omega^*$ là phép chiếu trực giao $P$ lên $\operatorname{ran} \Omega$: nó tự liên hợp, $(\Omega \Omega^*)^2 = \Omega \Omega^*$, và nó giữ nguyên $\Omega \varphi$. Gọi $P_\pm$ là các phép chiếu lên $\operatorname{ran} \Omega_\pm$. Khi đó
$$ S^* S = \Omega_-^* P_+ \Omega_- , \qquad S S^* = \Omega_+^* P_- \Omega_+ . $$
Nếu hai ảnh bằng nhau thì $P_+ \Omega_- = \Omega_-$ và $P_- \Omega_+ = \Omega_+$, nên $S^* S = \Omega_-^* \Omega_- = I$ và $S S^* = I$.
:::

Như vậy $S$ chuyển $D(H_0)$ vào chính nó và giao hoán với mọi phép chiếu phổ của $H_0$ (@exr:scat-commutes). Trong một dạng nhân của $H_0$ (@thm:spub-multiplication-form), nó tác động lên từng mức năng lượng riêng rẽ. Với $H_0 = -\Delta$ trên $\mathbb{R}^3$, phép biến đổi Fourier viết $L^2(\mathbb{R}^3)$ thành các hàm của năng lượng $\lambda = 4\pi^2 |\xi|^2$ với giá trị trong $L^2$ của mặt cầu các hướng. Khi đó, tại mỗi $\lambda$, $S$ tác động bằng một toán tử $S(\lambda)$ trên $L^2(S^2)$, gọi là **ma trận tán xạ** [@yafaev1992]. Trong một chiều, không gian ở năng lượng $k^2$ được sinh bởi $e^{ikx}$ và $e^{-ikx}$. Khi đó $S(k)$ là một ma trận $2 \times 2$ có các phần tử là các hệ số truyền qua và phản xạ của mục sau [@teschl2014]. Tính unita của nó bao hàm đẳng thức $|r|^2 + |t|^2 = 1$, mà ta sẽ chứng minh trực tiếp.

::: check chk:scat-scattering-operator
1. Chứng minh rằng $\lVert S \rVert \le 1$ và $S^* = \Omega_-^* \Omega_+$.
2. Toán tử $S$ là gì nếu $\Omega_+ = \Omega_-$?
:::
