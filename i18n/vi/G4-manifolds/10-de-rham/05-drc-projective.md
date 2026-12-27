---
title: Không gian xạ ảnh và bậc cao nhất
source: content/G4-manifolds/10-de-rham/05-drc-projective.md
source_hash: "d671868c"
translator: agent
reviewed_by: ""
---

Dạng diện tích $\sigma$ của $S^2$ sinh ra $H^2(S^2)$. Mặt phẳng xạ ảnh $\mathbb{R}P^2$ là $S^2$ với mỗi điểm được dán với điểm xuyên tâm đối của nó, và một dạng trên $\mathbb{R}P^2$ là một dạng trên $S^2$ được ánh xạ xuyên tâm đối giữ bất biến. Ánh xạ xuyên tâm đối $a$ biến $\sigma$ thành $-\sigma$. Vậy $\sigma$ không đến từ $\mathbb{R}P^2$, và ta sẽ thấy rằng $H^2(\mathbb{R}P^2) = 0$. Bậc cao nhất phát hiện tính định hướng được.

## Các dạng trên thương theo ánh xạ xuyên tâm đối

Cho $\pi \colon S^n \to \mathbb{R}P^n$ là ánh xạ thương, một vi phôi địa phương hai đối một, với $\pi \circ a = \pi$ cho $a(p) = -p$. Một $k$-dạng $\eta$ trên $S^n$ là bất biến nếu $a^*\eta = \eta$. Vì $\pi \circ a = \pi$, mỗi kéo lùi $\pi^*\omega$ đều bất biến. Ngược lại, mỗi dạng bất biến $\eta$ là $\pi^*\omega$ với một dạng $\omega$ duy nhất trên $\mathbb{R}P^n$. Gần $[p]$, $\pi$ có một nghịch đảo địa phương đi qua $p$ và một nghịch đảo địa phương đi qua $-p$, và $\eta$ cho cùng một dạng qua cả hai vì $a^*\eta = \eta$.

::: lemma lem:drc-invariant (Các lớp bất biến) {lean="none: phát biểu dùng đối đồng điều de Rham, mà Mathlib không có"}
Ánh xạ $\pi^* \colon H^k(\mathbb{R}P^n) \to H^k(S^n)$ là đơn ánh, và ảnh của nó là không gian các lớp $c$ với $a^*c = c$.
:::

::: proof
Cho $\pi^*\omega = d\eta$ với một dạng $\eta$ trên $S^n$. Khi đó cũng có $\pi^*\omega = a^*\pi^*\omega = d(a^*\eta)$, nên $\pi^*\omega = d\bar{\eta}$ với $\bar{\eta} = \frac{1}{2}(\eta + a^*\eta)$. Dạng $\bar{\eta}$ bất biến, nên $\bar{\eta} = \pi^*\lambda$. Khi đó $\pi^*(\omega - d\lambda) = 0$, và $\omega = d\lambda$ vì $\pi$ là một vi phôi địa phương. Vậy $\pi^*$ là đơn ánh. Mỗi lớp $\pi^*[\omega]$ đều bất biến. Nếu $a^*[\eta] = [\eta]$ thì $\bar{\eta} = \frac{1}{2}(\eta + a^*\eta)$ đóng và bất biến, và $[\bar{\eta}] = [\eta]$. Vậy $[\eta] = \pi^*[\omega]$ với dạng $\omega$ thỏa $\pi^*\omega = \bar{\eta}$.
:::

::: proposition prop:drc-projective (Các không gian xạ ảnh) {lean="none: phát biểu dùng đối đồng điều de Rham, mà Mathlib không có"}
Cho $n \ge 1$. Khi đó $H^0(\mathbb{R}P^n) \cong \mathbb{R}$, và $H^k(\mathbb{R}P^n) = 0$ với $0 < k < n$. Nhóm bậc cao nhất $H^n(\mathbb{R}P^n)$ bằng $\mathbb{R}$ khi $n$ lẻ và bằng $0$ khi $n$ chẵn.
:::

::: proof
Theo @lem:drc-invariant và @thm:drc-spheres, chỉ các bậc $0$ và $n$ có thể khác không. Ở bậc $0$, các hằng số đều bất biến. Ở bậc $n$, cho $\mu$ là dạng thể tích của $S^n$. Ánh xạ xuyên tâm đối bảo toàn định hướng của $S^n$ khi $n$ lẻ và đảo ngược nó khi $n$ chẵn (@prop:stk-projective). Vậy $\int_{S^n} a^*\mu = (-1)^{n+1} \int_{S^n} \mu$. Vì tích phân là một đẳng cấu trên $H^n(S^n)$, $a^*[\mu] = (-1)^{n+1}[\mu]$. Lớp này bất biến khi và chỉ khi $n$ lẻ.
:::

Vậy $b_0 = 1$ và $b_1 = b_2 = 0$ với $\mathbb{R}P^2$, và $\chi(\mathbb{R}P^2) = 1$, bằng một nửa của $\chi(S^2) = 2$. Nhóm quay $SO(3)$ đồng phôi với $\mathbb{R}P^3$ (@prop:smf-so3-ball), nên theo @thm:drc-de-rham, các số Betti của nó là $1, 0, 0, 1$. @exr:drc-klein xử lý chai Klein theo cùng cách, như một thương của mặt xuyến.

## Bậc cao nhất

Các không gian xạ ảnh cho thấy một quy luật. $\mathbb{R}P^n$ định hướng được khi và chỉ khi $n$ lẻ, và đó cũng là lúc $H^n(\mathbb{R}P^n) \ne 0$. Tích phân cho lý do theo một chiều.

::: theorem thm:drc-top-cohomology (Đối đồng điều bậc cao nhất) {lean="none: phát biểu dùng đối đồng điều de Rham, mà Mathlib không có"}
Cho $M$ là một đa tạp compact liên thông có số chiều $n \ge 1$ và không có biên.

1. Nếu $M$ được định hướng thì tích phân cho một đẳng cấu $H^n(M) \to \mathbb{R}$, $[\omega] \mapsto \int_M \omega$.
2. Nếu $M$ không định hướng được thì $H^n(M) = 0$.
:::

::: proof
1. Tích phân của một $n$-dạng khớp bằng $0$ (@prop:stk-exact-zero), nên ánh xạ xác định tốt. Nó tuyến tính. Một dạng thể tích dương (@thm:stk-volume-form-orientable) có tích phân dương, nên ánh xạ là toàn ánh. Việc nó là đơn ánh, tức là một $n$-dạng có tích phân $0$ thì khớp, ta không chứng minh. Chứng minh phủ $M$ bằng hữu hạn bản đồ và chuyển tích phân của dạng vào một bản đồ, với bổ đề Poincaré cho các dạng có giá compact trong $\mathbb{R}^n$ [@lee2013, Chapter 17].
2. Cho $\pi \colon \widetilde{M} \to M$ là phủ kép định hướng (@def:stk-orientation-cover), và $\tau$ là ánh xạ đổi chỗ hai điểm của mỗi thớ. Khi đó $\widetilde{M}$ compact và được định hướng, và $\tau$ đảo ngược định hướng của nó. Nó liên thông: một thành phần liên thông $C$ được ánh xạ lên $M$, vì $\pi(C)$ mở và compact. Nếu $C \ne \widetilde{M}$ thì $C$ gặp mỗi thớ đúng một lần và là một cách chọn liên tục một định hướng của $M$, điều không tồn tại. Cho $\omega$ là một $n$-dạng trên $M$. Vì $\pi \circ \tau = \pi$, $\int_{\widetilde{M}} \pi^*\omega = \int_{\widetilde{M}} \tau^*\pi^*\omega = -\int_{\widetilde{M}} \pi^*\omega$. Vậy tích phân bằng $0$, và $\pi^*\omega$ khớp theo phần 1. Lấy trung bình theo $\tau$, như trong @lem:drc-invariant, cho thấy $\omega$ khớp.
:::

Trong phần 2, ta đã dùng phần 1 cho $\widetilde{M}$, nên phần 2 dựa trên bước mà ta không chứng minh. Với $\mathbb{R}P^n$, bước đó không cần thiết, vì ta đã biết $H^n(S^n)$. Với mặt xuyến, @prop:drc-torus đã chứng minh trực tiếp phần 1.

## Các dạng trên tập mở của mặt phẳng và của không gian

Các nhóm của một tập mở đếm các lỗ của nó. Trong N2, @exr:df-annulus đã chỉ ra rằng một $1$-dạng đóng có cùng tích phân dọc theo hai đường tròn bao quanh một hình vành khăn. Trong ngôn ngữ của chương này, hình vành khăn có $H^1 \cong \mathbb{R}$, theo @eq:drc-punctured, và tích phân dọc theo một đường tròn là đẳng cấu. Với mặt phẳng bỏ đi $m$ điểm, dãy Mayer-Vietoris cho $H^1 \cong \mathbb{R}^m$, với một tích phân quanh mỗi điểm (@exr:drc-points-removed). Trong N2, @exr:df-sphere-not-exact đã chỉ ra rằng dạng thông lượng $\omega = (x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy)/|x|^3$ trên $\mathbb{R}^3 \setminus \{0\}$ không khớp. Bây giờ $H^2(\mathbb{R}^3 \setminus \{0\}) \cong H^2(S^2) \cong \mathbb{R}$, và thông lượng qua mặt cầu đơn vị là đẳng cấu. Một $2$-dạng đóng trên $\mathbb{R}^3 \setminus \{0\}$ có thông lượng $0$ qua mặt cầu đơn vị thì khớp.

::: check chk:drc-projective
1. Dạng $x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy$ trên $S^2$ có bất biến dưới ánh xạ xuyên tâm đối không?
2. Tìm các số Betti và đặc trưng Euler của $\mathbb{R}P^4$ và của $\mathbb{R}P^5$.
3. Dùng @thm:drc-top-cohomology để tìm $H^3(S^1 \times \mathbb{R}P^2)$.
:::
