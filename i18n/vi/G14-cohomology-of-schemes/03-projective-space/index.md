---
title: "Đối đồng điều của không gian xạ ảnh"
source: content/G14-cohomology-of-schemes/03-projective-space/index.md
source_hash: "9452335a"
translator: agent
reviewed_by: ""
---

Có $\binom{m+2}{2} = \frac{(m+2)(m+1)}{2}$ đơn thức bậc $m$ theo ba biến. Công thức này là một đa thức theo $m$, nên ta cũng có thể thay các số âm vào:

| $m$ | $-6$ | $-5$ | $-4$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\binom{m+2}{2}$ | $10$ | $6$ | $3$ | $1$ | $0$ | $0$ | $1$ | $3$ | $6$ | $10$ | $15$ |

Không có đơn thức nào bậc $-5$. Nhưng giá trị $6$ là một số nguyên dương, nên nó trông giống như đáp số của một bài toán đếm nào đó. Số này đếm cái gì?

Nó đếm số chiều của $H^2(\mathbb{P}^2, \mathcal{O}(-5))$, và một cơ sở là tập gồm sáu đơn thức $x^{-a}y^{-b}z^{-c}$ với $a, b, c \geq 1$ và $a + b + c = 5$ (@fig:cpsp-plane). Nửa bên phải của bảng là $H^0$, nửa bên trái là $H^2$, và đa thức đó là đặc trưng Euler.

::: figure fig:cpsp-plane {fig=g14-cpsp-plane width=0.9}
Các số $h^0(\mathbb{P}^2, \mathcal{O}(m))$ ở bên phải và các số $h^2(\mathbb{P}^2, \mathcal{O}(m))$ ở bên trái. Đường cong là $\frac{(m+2)(m+1)}{2}$. Hình vẽ đối xứng qua $m = -\frac{3}{2}$. Tại $m = -1$ và $m = -2$, mọi nhóm đều bằng $0$.
:::

Trên $\mathbb{P}^n$ cũng như vậy: chỉ các nhóm $H^0$ và $H^n$ của $\mathcal{O}(m)$ có thể khác $0$, cả hai có cơ sở gồm các đơn thức, và hai cơ sở này đối ngẫu với nhau. Đây là một phép tính duy nhất với một phức các đơn thức, và phép tính này đúng trên mọi vành. Trong chương này ta dùng nó cho các giao đầy đủ, cho các dạng vi phân, cho các phân thớ vectơ trên đường thẳng và cho các phân thớ xạ ảnh trên một đáy bất kỳ.

## Mục tiêu

Sau chương này bạn có thể:

- viết cơ sở của mọi nhóm $H^i(\mathbb{P}^n_A, \mathcal{O}(m))$ trên một vành $A$ bất kỳ, và ghép cặp $H^0$ với $H^n$;
- tính đối đồng điều của $\mathcal{O}_X(m)$ với một giao đầy đủ $X$, và dùng nó để nhận ra rằng một số đường cong không phải là giao đầy đủ;
- tìm mọi số $h^q(\mathbb{P}^n, \Omega^p(m))$ từ phức Koszul;
- phân rã một phân thớ vectơ trên $\mathbb{P}^1$ thành tổng các phân thớ đường, bằng một chứng minh và bằng một thuật toán trên ma trận, và kiểm tra trên $\mathbb{P}^n$ xem một phân thớ có phân rã hay không;
- tìm các ảnh trực tiếp bậc cao của $\mathcal{O}(m)$ đối với một phân thớ xạ ảnh.

## Kiến thức cần có

Từ Chương 1 bạn cần sự triệt tiêu ở các bậc lớn hơn số chiều (@thm:shfc-vanishing), đối đồng điều của một bó trên một tập con đóng (@eq:shfc-closed) và các ảnh trực tiếp bậc cao (@cor:shfc-leray). Bạn cũng cần các mở rộng xem như các lớp trong $H^1$ (@prop:shfc-ext-one) và các phân thớ đường trên các phép làm dày (@prop:shfc-thickening-picard). Từ Chương 2 bạn cần phức Čech thay phiên của một phủ afin (@prop:cech-alternating, @thm:cech-compare, @cor:cech-bound) và kéo lùi của phức này (@eq:cech-pullback). Bạn cũng cần các ảnh trực tiếp (@thm:cech-direct-image, @prop:cech-projection), phép đổi cơ sở phẳng (@thm:cech-flat-base-change) và các tích cup (@eq:cech-cup).

Từ G13 bạn cần bó của một môđun phân bậc và các bó xoắn Serre (@def:qcoh-graded, @lem:qcoh-graded-pieces, @thm:qcoh-serre), bổ đề Nakayama cho các bó (@prop:qcoh-nakayama) và số chiều của các lược đồ trên một trường (@prop:mph-dimension, @prop:mph-dimension-local). Bạn cũng cần các phân thớ đường trên $\mathbb{P}^n$ (@cor:lbd-pic-pn) và các phân thớ xạ ảnh (@def:fop-projective-bundle, @pit:fop-bundle). Về các vi phân, bạn cần dãy Euler và bó chính tắc (@thm:smo-euler, @lem:smo-det, @def:smo-canonical, @thm:smo-adjunction) cùng với dãy đối pháp (@eq:smo-conormal-exact).

Từ A6 bạn cần cơ sở của các lũy thừa ngoài và các định thức (@thm:talg-exterior-basis, @prop:talg-det-top), và các tự đồng cấu toàn ánh của các môđun hữu hạn sinh (@prop:talg-surjective-injective). Từ A10 bạn cần phức Koszul của một dãy chính quy (@eq:exto-koszul-d, @thm:exto-koszul-regular). Từ A4 bạn cần các môđun trên một miền iđêan chính (@cor:snf-torsion-free) và sự phân tích duy nhất trong các vành đa thức (@cor:pring-z-ufd). Từ A7 bạn cần số chiều của $A/(f)$ (@prop:hsam-hypersurface).

Một số chỗ so sánh với các ví dụ của Chương 2 (@ex:cech-line, @ex:cech-three-pieces, @ex:cech-pairing, @ex:cech-not-flat, @ex:cech-plane-curve), với đường bậc ba xoắn (@ex:lbd-twisted-cubic) và với giống trong G7 (@thm:cdiv-plane-genus).
