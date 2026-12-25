---
title: "Thiết kế bằng bình phương tối thiểu"
source: content/C6-signal-processing/04-filters/05-fltr-least-squares.md
source_hash: "0d8cb3e8"
translator: agent
reviewed_by: ""
---

Ta cố định số hệ số và tìm bộ lọc có sai số bình phương trung bình nhỏ nhất.

Cho $M = 2K$. Theo @eq:fltr-type-one, biên độ của một bộ lọc loại I là $A(\omega) = \sum_{k=0}^{K} a_k \cos k\omega$, với các số thực tự do $a_0, \dots, a_K$. Cho $D(\omega)$ là biên độ mà ta muốn, và cho $W(\omega) \ge 0$ là một trọng số cho biết một sai số tại $\omega$ được tính nặng đến đâu.

::: proposition prop:fltr-least-squares (Bình phương tối thiểu có trọng số) {lean="none: the normal equations need integrals of products of cosines with a weight and the positive definiteness of the Gram matrix, which have no short proof from Mathlib"}
Cho $D$ và $W \ge 0$ là các hàm đo được và bị chặn trên $[0, \pi]$, với $W > 0$ trên một tập có độ đo dương. Đặt
$$ Q_{jk} = \int_0^\pi W(\omega) \cos j\omega \cos k\omega \, d\omega , \qquad b_j = \int_0^\pi W(\omega)\, D(\omega) \cos j\omega \, d\omega \qquad (0 \le j, k \le K). $$ {#eq:fltr-normal}
Ma trận $Q$ đối xứng và xác định dương. Sai số $J(a) = \int_0^\pi W (A - D)^2\, d\omega$ có đúng một điểm cực tiểu, là nghiệm của $Qa = b$, và giá trị nhỏ nhất của nó là $\int_0^\pi W D^2\, d\omega - b^{\mathsf T} a$.
:::

Bạn chứng minh điều này trong @exr:fltr-least-squares. Ý tưởng là $a^{\mathsf T} Q a = \int W A^2 > 0$ với $a \ne 0$. Các phương trình $Qa = b$ là [[normal-equations|hệ phương trình chuẩn]] của một bài toán bình phương tối thiểu với vô hạn hàng, mỗi hàng cho một tần số.

## Trọng số như nhau ở mọi nơi

Cho $W = 1$, và cho $D$ là hàm hộp với tần số cắt $\omega_c$. Các côsin trực giao trên $[0, \pi]$, nên $Q$ là ma trận đường chéo với các phần tử $\pi, \frac{\pi}{2}, \frac{\pi}{2}, \dots$. Nghiệm là $a_0 = \frac{\omega_c}{\pi}$ và $a_k = \frac{2 \sin \omega_c k}{\pi k}$. Đây là @eq:fltr-cut, bộ lọc lý tưởng bị cắt. Vậy bộ lọc có phần vọt lố là bộ lọc tốt nhất đối với sai số bình phương trung bình. Phần vọt lố cao nhưng hẹp.

## Không có trọng số trên dải chuyển tiếp

Đặt $W = 1$ trên hai dải và $W = 0$ trên dải chuyển tiếp. Bây giờ các tích phân trong @eq:fltr-normal chỉ lấy trên $[0, \omega_p]$ và $[\omega_s, \pi]$, và $Q$ không phải là ma trận đường chéo.

::: example ex:fltr-least-squares (Khe đáng giá bao nhiêu)
Ta lấy các dải của @ex:fltr-kaiser và 75 hệ số. Bộ lọc lý tưởng bị cắt với $\omega_c = \frac{\pi}{2}$ có độ suy giảm $26.2$ dB trên các dải này. Nghiệm của $Qa = b$ không có trọng số trên khe có $55.3$ dB.

Để có độ suy giảm 60 dB, thiết kế bình phương tối thiểu cần 83 hệ số, nhiều hơn cửa sổ 8 hệ số. Các sai số của nó lớn nhất ở cạnh khe.
:::

Khi có nhiều hệ số, ma trận $Q$ có điều kiện xấu. Một số biên độ lớn trong khe và rất nhỏ trên cả hai dải. Số điều kiện của $Q$ là $43$ với 33 hệ số và $4.5 \cdot 10^4$ với 83 hệ số. Tốt hơn là không lập $Q$. Hãy chọn nhiều tần số $\omega_i$ trong các dải và giải bài toán bình phương tối thiểu với các hàng $\sqrt{W(\omega_i)}\, (1, \cos \omega_i, \dots, \cos K\omega_i)$ bằng @alg:qrl-lsq. Số điều kiện của ma trận này xấp xỉ căn bậc hai số điều kiện của $Q$.

::: pitfall pit:fltr-gap (Một khe không ai xét không phải là một khe nhỏ)
Một thiết kế không có trọng số trên dải chuyển tiếp không nói gì về độ lợi ở đó. Với một bộ lọc thông thấp có một khe, độ lợi giảm trơn tru. Với hai khe có độ rộng khác nhau, biên độ có thể vượt xa $1$ trong khe rộng hơn. Hãy vẽ cả đáp ứng trước khi bạn dùng một bộ lọc.
:::

Yêu cầu @eq:fltr-specification giới hạn sai số lớn nhất, không phải bình phương trung bình. Mục tiếp theo làm cho sai số lớn nhất trở nên nhỏ.

::: check chk:fltr-least-squares
1. Tính biên độ hằng tốt nhất $A = a_0$ với $W = 1$ và hàm hộp có tần số cắt $\omega_c$.
2. Lấy $K = 1$, $\omega_p = \frac{\pi}{3}$, $\omega_s = \frac{2\pi}{3}$ và $W = 1$ trên các dải, $0$ trong khe. Tìm $a_0$ và $a_1$. Do đối xứng, $Q_{01} = 0$.
3. Các sai số trong dải chắn phải được tính nặng gấp 100 lần các sai số trong dải thông. Bạn dùng trọng số nào?
:::
