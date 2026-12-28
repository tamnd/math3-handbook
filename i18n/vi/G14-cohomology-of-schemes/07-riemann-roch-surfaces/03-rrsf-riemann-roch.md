---
title: "Định lý Riemann-Roch"
source: content/G14-cohomology-of-schemes/07-riemann-roch-surfaces/03-rrsf-riemann-roch.md
source_hash: "ef65be65"
translator: agent
reviewed_by: ""
---

## Định lý

Cho $X$ là một mặt và $K$ là một *ước chính tắc*, nghĩa là $\mathcal{O}_X(K) \cong \omega_X$ (@def:smo-canonical). Ta viết $h^i(D)$ cho $\dim_k H^i(X, \mathcal{O}_X(D))$ và $\chi(D)$ cho $\chi(\mathcal{O}_X(D))$. Tính đối ngẫu (@cor:sdua-smooth) nói rằng $h^i(D) = h^{2-i}(K - D)$, nên $\chi(D) = \chi(K - D)$.

Phát biểu tiếp theo là **định lý Riemann-Roch cho mặt**.

::: theorem thm:rrsf-riemann-roch (Riemann-Roch cho mặt) {lean="none: Mathlib không có bó chính tắc của một lược đồ"}
Với mỗi ước $D$ trên một mặt $X$, ta có
$$ h^0(D) - h^1(D) + h^0(K - D) = \chi(D) = \tfrac{1}{2} D \cdot (D - K) + \chi(\mathcal{O}_X) . $$ {#eq:rrsf-riemann-roch}
:::

::: proof
Đẳng thức thứ nhất là tính đối ngẫu cho $h^2(D)$. Đối với đẳng thức thứ hai, ta áp dụng @def:rrsf-intersection cho hai ước $-D$ và $D - K$:
$$ (-D) \cdot (D - K) = \chi(\mathcal{O}_X) - \chi(D) - \chi(K - D) + \chi(K) . $$
Theo tính đối ngẫu, $\chi(K - D) = \chi(D)$ và $\chi(K) = \chi(\mathcal{O}_X)$. Vậy $-D \cdot (D - K) = 2\chi(\mathcal{O}_X) - 2\chi(D)$.
:::

Định lý này ngắn vì định nghĩa của phép ghép cặp đã chứa phần khó. Trên một đường cong, nửa đầu của định lý Riemann-Roch định nghĩa bậc. Trên một mặt, công thức với $\chi$ định nghĩa phép ghép cặp theo cùng cách đó, và nội dung nằm ở tính cộng tính trong @thm:rrsf-pairing. Xem như một hàm theo $n$, ta được
$$ \chi(nD) = \tfrac{1}{2}D^2n^2 - \tfrac{1}{2}(D \cdot K)n + \chi(\mathcal{O}_X) . $$ {#eq:rrsf-polynomial}
Với $D$ rất dồi dào, đây là đa thức Hilbert của $X \subset \mathbb{P}^N_k$. Vậy $D^2$ là bậc của mặt đó.

## Các con số của một mặt

::: definition def:rrsf-invariants (Giống hình học và độ bất thường) {lean="none: Mathlib không có bó chính tắc của một lược đồ"}
**Giống hình học của mặt** $X$ là $p_g = h^0(X, \omega_X) = h^2(X, \mathcal{O}_X)$. **Độ bất thường** của $X$ là $q = h^1(X, \mathcal{O}_X)$.
:::

Theo @cor:sfin-functions, $h^0(\mathcal{O}_X) = 1$. Vậy $\chi(\mathcal{O}_X) = 1 - q + p_g$, và giống số học trong @def:sfin-arithmetic-genus là $p_a(X) = p_g - q$. Trong Mục 7.8, chữ $q$ là số phần tử của một trường.

::: example ex:rrsf-space (Các mặt trong không gian)
Cho $X \subset \mathbb{P}^3_k$ là một mặt trơn bậc $d$, và $H$ là một thiết diện phẳng. Khi đó $H^2 = d$. Theo @cor:smo-hypersurface, $K \sim (d - 4)H$, và theo @prop:cpsp-hypersurface, $q = 0$ và $p_g = \binom{d-1}{3}$. Vậy $K^2 = d(d - 4)^2$, và
$$ \chi(nH) = \tfrac{1}{2}dn(n - d + 4) + 1 + \tbinom{d - 1}{3} . $$ {#eq:rrsf-space}

| $d$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
|---|---|---|---|---|---|---|---|
| $K^2$ | $9$ | $8$ | $3$ | $0$ | $5$ | $24$ | $63$ |
| $p_g$ | $0$ | $0$ | $0$ | $1$ | $4$ | $10$ | $20$ |

Với $d = 1$, mặt này là mặt phẳng, với $K = -3H$ và $\chi(nH) = \frac{(n + 1)(n + 2)}{2}$, như trong @cor:cpsp-numbers.
:::

## Giống của một đường cong trên một mặt

Với một ước hữu hiệu $C \neq 0$, giống số học là $p_a(C) = 1 - \chi(\mathcal{O}_C)$. Nếu $C$ là nguyên thì $h^0(\mathcal{O}_C) = 1$, nên $p_a(C) = h^1(\mathcal{O}_C) \geq 0$. Nếu $C$ là một đường cong trơn thì đây là giống của nó. Với $C$ khả quy hoặc không rút gọn, giống số học có thể âm: hai đường thẳng rời nhau có $p_a = -1$.

::: corollary cor:rrsf-adjunction (Công thức liên hợp) {lean="none: Mathlib không có bó chính tắc của một lược đồ"}
Với mỗi ước hữu hiệu $C \neq 0$ trên một mặt $X$, ta có
$$ 2p_a(C) - 2 = C \cdot (C + K) . $$ {#eq:rrsf-adjunction}
:::

::: proof
Dãy khớp của $C$ và định lý với $D = -C$ cho ta
$$ \chi(\mathcal{O}_C) = \chi(\mathcal{O}_X) - \chi(-C) = -\tfrac{1}{2}(-C) \cdot (-C - K) = -\tfrac{1}{2}C \cdot (C + K) . $$
:::

Với một đường cong trơn $C$, đây cũng là bậc của $\omega_C \cong \omega_X(C)|_C$ (@thm:smo-adjunction). Nói riêng, $C \cdot (C + K)$ luôn là số chẵn, và theo định lý, $D \cdot (D - K)$ cũng vậy với mỗi ước $D$.

::: example ex:rrsf-adjunction (Bốn ứng dụng)

1. *Đường cong phẳng.* Một đường cong bậc $d$ có $2p_a - 2 = d(d - 3)$, nên $p_a = \frac{(d - 1)(d - 2)}{2}$, như trong @eq:sfin-plane-genus.
2. *Mặt bậc hai.* Ở đây $K = \mathcal{O}(-2, -2)$. Một ước hữu hiệu kiểu $(a, b)$ có $2p_a - 2 = a(b - 2) + b(a - 2)$, nên $p_a = (a - 1)(b - 1)$.
3. *Đường thẳng.* Một đường thẳng $L$ trên một mặt trơn bậc $d$ trong $\mathbb{P}^3_k$ có $-2 = L^2 + (d - 4)$, nên $L^2 = 2 - d$. Số này là $1, 0, -1, -2$ với $d = 1, 2, 3, 4$. Kết quả này khớp với Mục 7.1, và bây giờ ta không cần thiết diện phẳng nào gồm $d$ đường thẳng.
4. *Các mặt có $K = 0$.* Ở đây $2p_a(C) - 2 = C^2$. Một đường cong hữu tỉ trơn có bình phương bằng $-2$, và một đường cong trơn giống $1$ có bình phương bằng $0$.
:::

## Các bội của một ước

::: corollary cor:rrsf-effective (Các bội hữu hiệu) {lean="none: Mathlib không có bó chính tắc của một lược đồ"}
Cho $D$ là một ước trên một mặt $X$ với $D^2 > 0$, và cho $H$ là một ước dồi dào với $D \cdot H > 0$. Khi đó $h^0(nD) \geq \chi(nD)$ với mọi $n$ đủ lớn. Vậy $h^0(nD)$ tăng ít nhất nhanh như $\frac{1}{2}D^2n^2$, và $nD$ tương đương tuyến tính với một ước hữu hiệu $C \neq 0$ với mọi $n$ đủ lớn.
:::

::: proof
Lấy $n$ đủ lớn để $nD \cdot H > K \cdot H$. Nếu $h^2(nD) = h^0(K - nD)$ khác $0$ thì $K - nD \sim C'$ với một ước hữu hiệu $C'$. Theo @cor:rrsf-positive, $C' \cdot H \geq 0$, nhưng $(K - nD) \cdot H < 0$. Vậy $h^2(nD) = 0$ và $h^0(nD) \geq \chi(nD)$. Theo @eq:rrsf-polynomial, số này dương với mọi $n$ đủ lớn. Ước $C$ của một lát cắt khác không là khác $0$, vì $C \cdot H = nD \cdot H > 0$.
:::

Đây là cách dùng thường gặp nhất của định lý: các con số đi vào, và một đường cong đi ra. Ta không cần thông tin nào về $h^1$, vì số này có mặt với dấu có lợi.

::: check chk:rrsf-riemann-roch

1. Cho $X$ là một mặt bậc bốn trơn trong $\mathbb{P}^3_k$. Chỉ ra rằng $D^2$ là số chẵn với mỗi ước $D$, và rằng $D$ hoặc $-D$ tương đương tuyến tính với một ước hữu hiệu nếu $D^2 \geq -2$.
2. Một đường cong trơn trên mặt bậc hai có kiểu $(2, 3)$. Tìm giống của nó và bậc của nó trong $\mathbb{P}^3_k$.
3. Với những ước hữu hiệu $C \neq 0$ nào trong mặt phẳng ta có $p_a(C) = 0$?
:::
