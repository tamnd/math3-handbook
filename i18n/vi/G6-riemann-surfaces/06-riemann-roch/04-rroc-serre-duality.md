---
title: "Đối ngẫu Serre và định lý"
source: content/G6-riemann-surfaces/06-riemann-roch/04-rroc-serre-duality.md
source_hash: "43c529d6"
translator: agent
reviewed_by: ""
---

Với $D = 0$, các vật cản là các vi phân chỉnh hình. Với các ước khác, chúng là các vi phân có không điểm và cực điểm do $D$ quy định.

## Phép ghép cặp thặng dư

Với một ước $D$ trên $X$, đặt
$$ \Omega(D) = \{ \omega : \omega \text{ là một vi phân phân hình khác không trên } X \text{ với } \operatorname{div} \omega \geq D \} \cup \{ 0 \} . $$ {#eq:rroc-omega-space}
Khi đó $\Omega(0) = \Omega(X)$. Một số dương $D(p)$ đòi một không điểm, còn một số âm cho phép một cực điểm. Quy tắc này ngược với quy tắc của $L(D)$. Đặt $K = \operatorname{div} \omega_0$. Mỗi vi phân phân hình có dạng $f \omega_0$ với một hàm phân hình $f$ (@prop:sdf-quotient), và $\operatorname{div}(f \omega_0) \geq D$ có nghĩa là $\operatorname{div} f + K - D \geq 0$. Vậy $f \mapsto f \omega_0$ là một đẳng cấu $L(K - D) \to \Omega(D)$, và
$$ \dim \Omega(D) = l(K - D) . $$ {#eq:rroc-omega-dimension}

::: definition def:rroc-residue-pairing (Phép ghép cặp thặng dư)
Với $r \in \mathcal{R}$ và một vi phân phân hình $\omega$ trên $X$, đặt
$$ \langle r, \omega \rangle = \sum_{p \in X} \operatorname{Res}_p(r_p \, \omega) . $$ {#eq:rroc-residue-pairing}
*Phép ghép cặp thặng dư* của $H^1(D)$ và $\Omega(D)$ là ánh xạ song tuyến tính gửi lớp của $r$ và $\omega \in \Omega(D)$ tới $\langle r, \omega \rangle$.
:::

::: lean def:rroc-residue-pairing
:::

Tổng này hữu hạn, vì cả $r_p$ lẫn $\omega$ đều chỉnh hình tại mọi điểm trừ hữu hạn điểm. Phép ghép cặp được xác định tốt trên các lớp. Cho $\omega \in \Omega(D)$. Nếu $r \in \mathcal{R}(D)$ thì $r_p \omega$ có cấp ít nhất $- D(p) + D(p) = 0$ tại $p$, nên nó không có thặng dư. Nếu $r = f \in \mathcal{M}(X)$ thì $\langle f, \omega \rangle$ là tổng mọi thặng dư của vi phân phân hình $f \omega$, và tổng đó bằng $0$ theo @thm:sdf-residue-theorem.

Có một họ được dùng đi dùng lại. Cho $\omega \neq 0$, đặt $k = \operatorname{ord}_p \omega$, và cho $z$ là một bản đồ có tâm tại $p$. *Họ thử* của $\omega$ tại $p$ có mầm $z^{-k - 1}$ tại $p$ và bằng $0$ ở những nơi khác. Vì $\omega = (a z^k + \cdots) \, dz$ với $a \neq 0$, phép ghép cặp của họ này với $\omega$ bằng $a \neq 0$.

::: example ex:rroc-pairing (Phép ghép cặp ở vô cực ở giống 2)
Trên $y^2 = x^5 - 1$, dùng bản đồ $v$ tại $\infty$ với $x = 1/u$, $y = v/u^3$ và $v^2 = u - u^6$. Khi đó $u = v^2 + O(v^{12})$, và
$$ \frac{dx}{y} = - \frac{u \, du}{v} = - 2 v^2 \big( 1 + O(v^{10}) \big) \, dv , \qquad \frac{x \, dx}{y} = - \frac{du}{v} = - 2 \big( 1 + O(v^{10}) \big) \, dv . $$
@fig:rroc-pairing cho các giá trị ghép cặp với các họ có mầm $v^{-n}$ tại $\infty$ và bằng $0$ ở những nơi khác, với $n = 1, \dots, 5$. Chỉ có hai giá trị khác $0$. Vậy $v^{-1}$ và $v^{-3}$ biểu diễn một cơ sở của $H^1(0)$. Các lớp của $v^{-2}$, $v^{-4}$ và $v^{-5}$ bằng $0$, và quả thật $x$, $x^2$ và $y$ có các phần chính này tại $\infty$.
:::

::: figure fig:rroc-pairing {fig=g6-rroc-pairing width=0.8}
Các số $\operatorname{Res}_\infty(v^{-n} \omega)$ trên $y^2 = x^5 - 1$ với $D = 0$. Các hàng là cơ sở $dx/y$, $x \, dx/y$ của $\Omega(X)$, và các cột là các đuôi $v^{-n}$. Dòng cuối ghi một hàm có phần chính này, nếu hàm như vậy tồn tại.
:::

## Đối ngẫu Serre

::: theorem thm:rroc-serre-duality (Đối ngẫu Serre) {lean="none: chứng minh cần định lý thặng dư trên một mặt compact cho cặp thặng dư, mà Mathlib không có"}
Cho $D$ là một ước trên một mặt Riemann compact $X$. Phép ghép cặp thặng dư cho một đẳng cấu từ $\Omega(D)$ lên không gian đối ngẫu của $H^1(D)$. Đặc biệt
$$ h^1(D) = l(K - D) . $$ {#eq:rroc-serre-dimension}
:::

Đây là **đối ngẫu Serre** cho các ước trên một mặt Riemann compact. Trong chứng minh, ta xem một phiếm hàm trên $H^1(D)$ như một ánh xạ tuyến tính $\varphi \colon \mathcal{R} \to \mathbb{C}$ bằng $0$ trên $\mathcal{R}(D)$ và trên $\mathcal{M}(X)$. Với $f \in \mathcal{M}(X)$ và một $\varphi$ như vậy, đặt
$$ (f \varphi)(r) = \varphi(f r) , \qquad r \in \mathcal{R} . $$
Nếu $f \in L(A)$ và $r \in \mathcal{R}(D - A)$ thì $f r \in \mathcal{R}(D)$, vì $-A(p) - (D(p) - A(p)) = -D(p)$. Vậy $f \varphi$ bằng $0$ trên $\mathcal{R}(D - A)$ và trên $\mathcal{M}(X)$: nó là một phiếm hàm trên $H^1(D - A)$. Với phiếm hàm $\varphi_\omega(r) = \langle r, \omega \rangle$ của một vi phân, ta có $f \varphi_\omega = \varphi_{f \omega}$.

::: lemma lem:rroc-functionals (Hai phiếm hàm sai khác một nhân tử) {lean="none: chứng minh dùng dạng thứ nhất của định lý Riemann-Roch, mà Mathlib không có"}
Cho $\varphi_1$ và $\varphi_2$ là các phiếm hàm khác không trên $H^1(D)$. Có các hàm khác không $f_1, f_2 \in \mathcal{M}(X)$ với $f_1 \varphi_1 = f_2 \varphi_2$.
:::

::: proof
Cho $p \in X$ và $A = n p$ với một số nguyên $n > \max(0, \deg D)$. Ánh xạ
$$ L(A) \times L(A) \to H^1(D - A)^* , \qquad (f_1, f_2) \mapsto f_1 \varphi_1 - f_2 \varphi_2 , $$
vào không gian đối ngẫu của $H^1(D - A)$ là tuyến tính. Theo bất đẳng thức Riemann cho ước hữu hiệu $A$, vế trái có số chiều ít nhất $2(n + 1 - g)$. Vì $\deg(D - A) < 0$ nên $l(D - A) = 0$, và @thm:rroc-first-form cho số chiều của vế phải:
$$ h^1(D - A) = - (\deg D - n + 1 - g) = n - \deg D - 1 + g . $$
Vế trái tăng như $2n$ còn vế phải tăng như $n$. Với $n > 3g - 3 - \deg D$, vế trái lớn hơn, nên có $(f_1, f_2) \neq (0, 0)$ với $f_1 \varphi_1 = f_2 \varphi_2$. Giả sử $f_1 = 0$. Khi đó $f_2 \neq 0$ và $\varphi_2(f_2 r) = 0$ với mỗi $r \in \mathcal{R}$. Mỗi $s \in \mathcal{R}$ có dạng $f_2 r$ với $r = s/f_2$, nên $\varphi_2 = 0$, trái với giả thiết. Vậy $f_1 \neq 0$, và tương tự $f_2 \neq 0$.
:::

::: proof (Chứng minh @thm:rroc-serre-duality)
*Bước 1. Ánh xạ là đơn ánh.* Cho $\omega \in \Omega(D)$ khác không. Phép ghép cặp của $\omega$ với họ thử của nó tại một điểm bất kỳ khác $0$. Vậy $\varphi_\omega \neq 0$.

*Bước 2. So sánh với một vi phân cố định.* Cho $\varphi \neq 0$ là một phiếm hàm trên $H^1(D)$. Cho $\omega_0$ là một vi phân phân hình khác không bất kỳ trên $X$ và $K_0 = \operatorname{div} \omega_0$. Cho $D_0$ là ước với $D_0(p) = \min(D(p), K_0(p))$. Khi đó $D_0 \leq D$ và $D_0 \leq K_0$, nên $\varphi$ và $\varphi_{\omega_0}$ đều bằng $0$ trên $\mathcal{R}(D_0)$ và trên $\mathcal{M}(X)$. Theo bước 1 áp dụng cho ước $K_0$, ta có $\varphi_{\omega_0} \neq 0$. Theo @lem:rroc-functionals áp dụng cho $D_0$, có các hàm khác không $f_1, f_2 \in \mathcal{M}(X)$ với $f_1 \varphi = f_2 \varphi_{\omega_0}$.

*Bước 3. Vi phân của $\varphi$.* Đặt $\omega = (f_2/f_1) \, \omega_0$. Với $s \in \mathcal{R}$,
$$ \varphi(s) = (f_1 \varphi)(s/f_1) = (f_2 \varphi_{\omega_0})(s/f_1) = \varphi_{\omega_0}(f_2 s/f_1) = \langle s, \omega \rangle . $$ {#eq:rroc-representation}

*Bước 4. Ước của $\omega$ ít nhất bằng $D$.* Giả sử $k = \operatorname{ord}_p \omega < D(p)$ tại một $p$ nào đó. Họ thử $s$ của $\omega$ tại $p$ có cấp $-k - 1 \geq - D(p)$ tại $p$, nên $s \in \mathcal{R}(D)$ và $\varphi(s) = 0$. Nhưng $\langle s, \omega \rangle \neq 0$, trái với @eq:rroc-representation. Vậy $\omega \in \Omega(D)$ và $\varphi = \varphi_\omega$.

Vậy ánh xạ từ $\Omega(D)$ vào không gian đối ngẫu của $H^1(D)$ là một đẳng cấu. Theo @thm:rroc-first-form, $H^1(D)$ có số chiều hữu hạn, nên không gian đối ngẫu của nó có cùng số chiều. Kết hợp với @eq:rroc-omega-dimension, ta được @eq:rroc-serre-dimension.
:::

Bước 1 là nửa dễ. Nó cho $l(K - D) \leq h^1(D)$. Nửa còn lại nói rằng ngoài các vi phân, không có gì cản trở một hàm, và nó cần phép đếm với $n$ lớn.

## Định lý

::: theorem thm:rroc-riemann-roch (Định lý Riemann-Roch) {lean="none: Mathlib không có định lý Riemann-Roch cho các mặt Riemann compact"}
Cho $D$ là một ước và $K$ là một ước chính tắc trên một mặt Riemann compact $X$ giống $g$. Khi đó
$$ l(D) - l(K - D) = \deg D + 1 - g . $$ {#eq:rroc-riemann-roch}
:::

::: proof
Thay $h^1(D) = l(K - D)$ từ @thm:rroc-serre-duality vào @thm:rroc-first-form.
:::

Đây là **định lý Riemann-Roch**. Vế trái nói về các hàm và các vi phân, còn vế phải chỉ cần bậc của $D$ và tôpô của $X$. Nói chung, không số hạng nào ở vế trái là một hàm của bậc, nhưng hiệu của chúng thì có. Nói bằng lời, khi $D$ hữu hiệu, $l(K - D)$ là số chiều của không gian các vi phân triệt tiêu trên $D$.

Hai trường hợp đặc biệt là những phép kiểm tra công thức. Với $D = 0$, nó nói rằng $1 - l(K) = 1 - g$, nên $l(K) = g$. Với $D = K$, nó nói rằng $g - 1 = \deg K + 1 - g$, nên $\deg K = 2g - 2$. Đây là @thm:sdf-degree, điều ta đã biết. Công thức có tính đối xứng: nếu thay $D$ bằng $K - D$ thì cả hai vế đều đổi dấu.

::: example ex:rroc-check-genus-two (Mọi số hạng ở giống 2)
Trên $y^2 = x^5 - 1$, lấy $K = 2 \infty$. Với $D = Q_0 + \infty$ của @ex:rroc-degree-two, định lý cho $l(K - D) = l(D) - 1 = 0$. Vậy ngoài $0$, không có vi phân chỉnh hình nào triệt tiêu tại cả $Q_0$ lẫn $\infty$. Quả thật, $(a + b x) \, dx/y$ triệt tiêu tại $\infty$ chỉ khi $b = 0$, và $dx/y$ không có không điểm nào ngoài $\infty$. Với $D = 2 \infty$, ta được $l(K - D) = l(0) = 1$, và vi phân tương ứng chính là $dx/y$.
:::

::: check chk:rroc-serre-duality
1. Cho $p \in X$. Tìm $h^1(-p)$ từ dạng thứ nhất, và suy ra $l(K + p) = g$. Điều này nói gì về các vi phân có một cực điểm đơn?
2. Cho $\deg D = 2g - 2$. Chứng minh rằng $l(D) = g$ nếu $D \sim K$, và $l(D) = g - 1$ trong trường hợp ngược lại.
3. Kiểm tra @eq:rroc-riemann-roch trên một xuyến với $D = [a] - [b]$, $a \neq b$.
:::
