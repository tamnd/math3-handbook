---
title: Dịch chuyển
source: content/C3-numerical-linear-algebra/07-qr-algorithm/04-qra-shifts.md
source_hash: "4360cc55"
translator: agent
reviewed_by: ""
---

Một bước có dịch chuyển @eq:qra-step làm hàng cuối chạy phép lặp nghịch đảo với dịch chuyển $s$ (@sec:qra-subspace). Mục này chọn $s$. Mục tiêu là một tốc độ tiến về không, như với phép lặp thương Rayleigh của C1.

## Dịch chuyển Rayleigh

Dịch chuyển Rayleigh là $s = h_{nn} = e_n^{\mathsf T} H e_n$, thương Rayleigh của $e_n$. Khi $h_{n, n - 1}$ nhỏ, $e_n^{\mathsf T}$ gần là một vectơ riêng trái, và $h_{nn}$ gần là trị riêng của nó.

::: theorem thm:qra-rayleigh-quadratic (Dịch chuyển Rayleigh hội tụ bậc hai) {lean="none: cận cần giá trị kỳ dị nhỏ nhất của một khối đầu và dạng chính xác của một bước QR bằng các phép quay Givens, và Mathlib không có cả hai"}
Cho $H$ là ma trận Hessenberg trên cấp $n$, đặt $s = h_{nn}$ và $\varepsilon = \lvert h_{n, n - 1} \rvert$. Gọi $H_{11}$ là ma trận con chính đầu cấp $n - 1$, và giả sử $H_{11} - s I$ có giá trị kỳ dị nhỏ nhất $\delta > 0$. Khi đó bước @eq:qra-step cho
$$ \lvert h'_{n, n - 1} \rvert \le \frac{\varepsilon^{2} \lVert H(1{:}n{-}1, n) \rVert_2}{\delta^{2}} . $$ {#eq:qra-rayleigh-bound}
Nếu $H$ là ma trận ba đường chéo đối xứng thì $\lvert h'_{n, n - 1} \rvert \le \varepsilon^{3} / \delta^{2}$.
:::

::: proof
Áp dụng $G_1^{\mathsf T}, \dots, G_{n - 2}^{\mathsf T}$ cho $H - s I$. Chúng tác động lên các hàng $1, \dots, n - 1$, nên hàng cuối vẫn là $(0, \dots, 0, h_{n, n - 1}, 0)$, vì $h_{nn} - s = 0$. Gọi $x$ và $y$ là các phần tử mới ở $(n - 1, n - 1)$ và $(n - 1, n)$.

Phép quay cuối cùng có $c = x / r$ và $\sigma = h_{n, n - 1} / r$, trong đó $r = \sqrt{x^{2} + \varepsilon^{2}}$. Nó đặt $r_{nn} = -\sigma y$, sai khác dấu. Trong $R Q$, hàng cuối là $r_{nn} e_n^{\mathsf T}$ cho đến khi phép quay cuối $G_{n - 1}$ tác động lên các cột $n - 1$ và $n$. Phép quay đó làm phần tử $(n, n - 1)$ bằng $\pm \sigma r_{nn}$. Cộng thêm $s I$ không làm đổi nó, nên
$$ \lvert h'_{n, n - 1} \rvert = \frac{\varepsilon^{2} \lvert y \rvert}{x^{2} + \varepsilon^{2}} \le \frac{\varepsilon^{2} \lvert y \rvert}{x^{2}} . $$
$n - 1$ cột đầu của ma trận đã quay, giới hạn trên các hàng $1, \dots, n - 1$, tạo thành $\tilde G^{\mathsf T} (H_{11} - s I)$, với $\tilde G$ trực giao. Ma trận này là tam giác trên với $x$ ở vị trí cuối trên đường chéo. Với một ma trận tam giác trên $T$, $\lVert T^{-1} \rVert \ge \lvert (T^{-1})_{n - 1, n - 1} \rvert = 1 / \lvert x \rvert$. Vậy $\lvert x \rvert \ge \delta$.

Phần tử $y$ là một thành phần của $\tilde G^{\mathsf T} H(1{:}n{-}1, n)$. Các phép quay là trực giao, nên $\lvert y \rvert \le \lVert H(1{:}n{-}1, n) \rVert_2$, và điều này cho @eq:qra-rayleigh-bound. Khi $H$ là ma trận ba đường chéo, cột $n$ bằng không bên trên hàng $n - 1$, và phép quay $G_{n - 2}^{\mathsf T}$ trộn các phần tử $n - 2$ và $n - 1$ của nó. Vậy $y = c_{n - 2} h_{n - 1, n}$, và trong trường hợp đối xứng $\lvert y \rvert \le \lvert h_{n - 1, n} \rvert = \varepsilon$.
:::

Giả sử $h_{nn}$ hội tụ về một trị riêng đơn $\lambda$. Khi đó $H$ tiến tới một ma trận tam giác theo khối, và các trị riêng của $H_{11}$ tiến tới các trị riêng còn lại. Chuẩn cột trong @eq:qra-rayleigh-bound không vượt quá $\lVert H \rVert_F$, đại lượng mà các bước QR giữ nguyên. Trong trường hợp đối xứng, $\delta$ tiến tới khoảng cách từ $\lambda$ tới các trị riêng còn lại, nên sự hội tụ là bậc ba địa phương. Với một ma trận không đối xứng, $\delta$ là một giá trị kỳ dị, không phải khoảng cách đó, và nó có thể nhỏ khi $H_{11}$ ở xa ma trận chuẩn tắc. Nếu $\delta$ luôn lớn hơn một cận dương thì sự hội tụ là bậc hai địa phương.

@fig:qra-convergence-rate cho thấy cả hai tốc độ. Ma trận không đối xứng cho $7.1 \cdot 10^{-3}$, $8.9 \cdot 10^{-6}$, $1.6 \cdot 10^{-11}$ và $4.3 \cdot 10^{-23}$. Ma trận đối xứng cho $9.7 \cdot 10^{-2}$, $8.7 \cdot 10^{-4}$, $2.2 \cdot 10^{-9}$ và $6.3 \cdot 10^{-26}$. Trong độ chính xác kép, phần tử này xuống dưới ngưỡng hạ bậc sau ba hoặc bốn bước.

::: figure fig:qra-convergence-rate {fig=c3-qra-convergence-rate width=0.9}
Độ lớn của $h_{65}$ sau mỗi bước với dịch chuyển Rayleigh. Đen: dạng Hessenberg của $V \operatorname{diag}(1, \dots, 6) V^{-1}$, không đối xứng; số mũ tăng gần gấp đôi ở mỗi bước. Màu nhấn: một ma trận ba đường chéo đối xứng; số mũ tăng gần gấp ba.
:::

## Khi dịch chuyển Rayleigh thất bại

Định lý trên mang tính địa phương. Nó cần $\varepsilon$ nhỏ và $\delta$ không nhỏ, và ở xa sự hội tụ thì dịch chuyển có thể không làm được gì.

::: proposition prop:qra-rayleigh-fails (Dịch chuyển Rayleigh có thể bị kẹt)
Cho $H$ có các hàng $(0, 1)$ và $(1, 0)$. Với dịch chuyển Rayleigh $s = h_{22} = 0$, bước QR cho $H' = H$, sai khác dấu ($H' = D H D$ với $D = \operatorname{diag}(\pm 1)$).
:::

::: proof
Ma trận $H - s I = H$ là trực giao, nên phân tích QR của nó với đường chéo dương là $H = H \cdot I$. Khi đó $H' = R Q + 0 \cdot I = I H = H$. Một cách chọn dấu khác đổi $Q$ thành $Q D$ và $R$ thành $D R$, và cho $D H D$. Một phép quay có định thức 1 và $\det H = -1$, nên phép quay $G_1$ của @eq:qra-step làm $r_{11} = 1$ sẽ làm $r_{22} = -1$. Nó cho $-H = D H D$ với $D = \operatorname{diag}(1, -1)$.
:::

::: lean prop:qra-rayleigh-fails
:::

C1 đã gặp cùng ma trận này trong @ex:evc-qr-stall. Các trị riêng là $1$ và $-1$, và dịch chuyển 0 nằm chính giữa chúng. Phép lặp nghịch đảo với dịch chuyển này có tốc độ 1. Toán tử Laplace của @fig:qra-opening bị kẹt vì cùng lý do: phổ của nó đối xứng qua dịch chuyển 2.

## Phép dịch Wilkinson

[[wilkinson-shift|Phép dịch Wilkinson]] là trị riêng của khối $2 \times 2$ cuối của $H$ gần $h_{nn}$ hơn (@def:evc-wilkinson-shift). Với ma trận của @prop:qra-rayleigh-fails, khối đó là toàn bộ ma trận. Các trị riêng $\pm 1$ của nó cách 0 như nhau, và lựa chọn nào cũng làm $H - s I$ suy biến. Khi đó một bước tách ma trận, như @sec:qra-step đã chỉ ra cho một dịch chuyển chính xác.

Khi $h_{n, n - 1}$ nhỏ, phép dịch Wilkinson khác $h_{nn}$ một lượng $O(\varepsilon)$, và $O(\varepsilon^{2})$ trong trường hợp đối xứng. Khi đó các tốc độ địa phương của @thm:qra-rayleigh-quadratic cũng đúng cho nó (@exr:qra-rayleigh-quadratic-proof). Thế mạnh của nó mang tính toàn cục.

::: theorem thm:qra-wilkinson-global (Sự hội tụ toàn cục của phép dịch Wilkinson) {lean="none: sự hội tụ nói về toàn bộ quá trình chạy của thuật toán QR có dịch trên mọi ma trận ba đường chéo không rút gọn, và Mathlib không có thuật toán QR"}
Cho $T$ là một ma trận ba đường chéo đối xứng thực không rút gọn. Thuật toán QR với phép dịch Wilkinson làm $t_{n, n - 1}$ tiến về không với mọi $T$ như vậy. Sự hội tụ ít nhất là bậc hai, và là bậc ba trong trường hợp tổng quát.
:::

Wilkinson chứng minh điều này năm 1968 [@wilkinson1968]. Parlett trình bày chứng minh, theo dõi một đại lượng dựng từ hai phần tử ngoài đường chéo cuối cùng, giảm ở mỗi bước [@parlett1998, Chapter 8]. Không có định lý nào như vậy được biết cho ma trận không đối xứng. Ở đó thuật toán thực hành thêm vào các dịch chuyển ngoại lệ của @sec:qra-francis.

::: check chk:qra-shifts
1. Cho $\varepsilon = 10^{-3}$, $\delta = 1$ và $\lVert H(1{:}n{-}1, n) \rVert_2 = 1$. @eq:qra-rayleigh-bound cho gì sau một bước, và sau hai bước nếu $\delta$ và chuẩn cột vẫn bằng 1?
2. Hãy tìm phép dịch Wilkinson cho ma trận có các hàng $(2, 1)$ và $(1, 0)$.
3. Các số mũ của đường đối xứng trong @fig:qra-convergence-rate là khoảng $-1, -3, -9, -25$. Sự hội tụ bậc ba chính xác sẽ cho tỉ số nào?
:::
