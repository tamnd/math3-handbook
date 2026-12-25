---
title: "Một đối xứng ẩn"
source: content/C8-classical-mechanics/05-symmetry-noether/08-symn-hidden.md
source_hash: "0c3d9d24"
translator: agent
reviewed_by: ""
---

Bài toán Kepler có nhóm đối xứng $SO(3)$, và ánh xạ động lượng cho $\mathbf{M}$. Thời gian cho $E$. Chương 1 đã tìm ra thêm một hằng số, là vectơ Runge-Lenz $\mathbf{A} = \mathbf{x}' \times \mathbf{M} - k\mathbf{x}/\lvert\mathbf{x}\rvert$ (@def:nwtn-runge-lenz, @thm:nwtn-runge-lenz). Nó đến từ đối xứng nào?

## Không ánh xạ nào của không gian cho nó

::: proposition prop:symn-not-from-space (Vectơ Runge-Lenz không là một tích phân Noether của không gian)
Cho $L = \frac12m\lvert\mathbf{v}\rvert^2 + k/\lvert\mathbf{x}\rvert$ trên $Q = \mathbb{R}^3 \setminus \{\mathbf{0}\}$ với $k > 0$, và cho $\mathbf{w} \ne \mathbf{0}$. Không có trường vectơ trơn $X$ và hàm trơn $f$ nào trên $Q$ mà $\mathbf{A} \cdot \mathbf{w} = I_X - f$ trên $TQ$.
:::

::: proof
Ở đây $I_X - f = m\mathbf{v} \cdot X(\mathbf{x}) - f(\mathbf{x})$. Với $\mathbf{x}$ cố định, đây là một đa thức bậc không quá $1$ theo $\mathbf{v}$. Theo quy tắc cho tích có hướng kép,
$$ \mathbf{A} \cdot \mathbf{w} = m\bigl( \lvert\mathbf{v}\rvert^2(\mathbf{x} \cdot \mathbf{w}) - (\mathbf{x} \cdot \mathbf{v})(\mathbf{v} \cdot \mathbf{w}) \bigr) - \frac{k\,\mathbf{x} \cdot \mathbf{w}}{\lvert\mathbf{x}\rvert} . $$ {#eq:symn-a-quadratic}
Đặt $\mathbf{x} = \mathbf{w}$ và lấy $\mathbf{v} = s\mathbf{n}$ với một vectơ đơn vị $\mathbf{n}$ trực giao với $\mathbf{w}$. Vế phải là $ms^2\lvert\mathbf{w}\rvert^2 - k\lvert\mathbf{w}\rvert$, có bậc $2$ theo $s$. Vậy hai hàm khác nhau.
:::

::: lean prop:symn-not-from-space
:::

Hàm $f$ trong phát biểu cũng bao gồm các trường giữ nguyên $L$ sai khác một đạo hàm theo thời gian, như trong @prop:symn-up-to-derivative. Ở đó $X$ và $f$ cũng có thể phụ thuộc vào $t$, và cùng chứng minh này đúng tại mỗi thời điểm cố định. Mệnh đề chỉ nói về các trường trên $Q$. Đối xứng của $\mathbf{A}$ trộn các vị trí và các vận tốc, và Chương 7 dựng các công cụ cho nó. Chương 8 chỉ ra rằng $\mathbf{M}$ và $\mathbf{A}$ đóng kín dưới móc Poisson, như các phần tử sinh của một nhóm lớn hơn.

## Các quỹ đạo có cùng năng lượng

Ta có thể thấy tác dụng của đối xứng ẩn mà không cần các công cụ này. Một phép quay của không gian giữ nguyên hình dạng của một quỹ đạo. Trong bài toán Kepler, các quỹ đạo có hình dạng khác nhau cũng thuộc về nhau.

::: proposition prop:symn-same-axis (Các quỹ đạo có cùng năng lượng)
Xét các chuyển động của bài toán Kepler có $\mathbf{M} \ne \mathbf{0}$ và một năng lượng cố định $E < 0$. Mọi quỹ đạo của chúng có cùng bán trục lớn $a = -k/(2E)$ và cùng chu kỳ. Mọi tâm sai $0 \le e < 1$ đều xuất hiện. Với $\mathbf{D} = \sqrt{m/(-2E)}\,\mathbf{A}$ ta có
$$ \mathbf{M} \cdot \mathbf{D} = 0 , \qquad \lvert\mathbf{M}\rvert^2 + \lvert\mathbf{D}\rvert^2 = \frac{mk^2}{-2E} . $$ {#eq:symn-spheres}
:::

::: proof
Bán trục được cho trong @thm:nwtn-kepler-orbit, và chu kỳ $2\pi\sqrt{ma^3/k}$ trong @prop:nwtn-third-law chỉ phụ thuộc vào $a$. Với $0 \le e < 1$, có thể xuất phát ở khoảng cách $r = a(1 - e)$ với một vận tốc trực giao với $\mathbf{x}$ và $\frac12mv^2 = E + k/r$, vì $E + k/r = \frac{k(1 + e)}{2a(1 - e)} > 0$. Khi đó $M^2 = m^2r^2v^2 = mka(1 - e^2)$, và @eq:nwtn-p-e cho tâm sai $e$. Các vectơ $\mathbf{A}$ và $\mathbf{M}$ trực giao theo @thm:nwtn-runge-lenz. Theo @cor:nwtn-orbit-from-a và @eq:nwtn-p-e, $\lvert\mathbf{A}\rvert^2 = k^2e^2 = k^2 + 2E\lvert\mathbf{M}\rvert^2/m$. Nhân điều này với $m/(-2E)$.
:::

::: lean prop:symn-same-axis
:::

Một họ các quỹ đạo như vậy có trong @fig:symn-same-axis.

::: figure fig:symn-same-axis {fig=c8-symn-same-axis width=0.8}
Bốn quỹ đạo Kepler có năng lượng $-0.28$ quanh cùng một mặt trời, với $m = k = 1$. Các tâm sai của chúng là $0$, $0.272$, $0.44$ và $0.72$. Tất cả có bán trục lớn $1.785714$ và chu kỳ $14.993321$.
:::

Theo @eq:symn-spheres các vectơ $\mathbf{M} + \mathbf{D}$ và $\mathbf{M} - \mathbf{D}$ có cùng độ dài, chỉ phụ thuộc vào $E$. Các phép quay của không gian quay cả hai vectơ cùng nhau. Một đối xứng quay riêng từng vectơ làm thay đổi hình dạng của một quỹ đạo và giữ nguyên năng lượng của nó. Bức tranh này thuộc về nhóm các phép quay của một không gian bốn chiều.

::: check chk:symn-hidden
1. $\mathbf{M} \cdot \mathbf{w}$ có là một đa thức bậc $1$ theo $\mathbf{v}$ không? Trường nào trên $Q$ cho nó?
2. Hai vệ tinh đi qua cùng một điểm với cùng tốc độ, theo các hướng khác nhau, và ở trên các đường elip. Chúng có trở lại điểm đó sau cùng một thời gian không?
3. Với quỹ đạo xuyên suốt hãy tính $\lvert\mathbf{M}\rvert^2$, $\lvert\mathbf{D}\rvert^2$ và kiểm tra @eq:symn-spheres.
:::
