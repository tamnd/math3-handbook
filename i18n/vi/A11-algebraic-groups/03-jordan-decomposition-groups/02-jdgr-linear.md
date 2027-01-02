---
title: "Toán tử hữu hạn địa phương"
source: content/A11-algebraic-groups/03-jordan-decomposition-groups/02-jdgr-linear.md
source_hash: "4a319be9"
translator: agent
reviewed_by: ""
---

Một phần tử $g$ của một nhóm đại số $G$ tác động lên $k[G]$ bởi phép tịnh tiến phải $\rho_g$. Để tách $g$ thành hai phần, ta tách toán tử $\rho_g$. Không gian $k[G]$ có số chiều vô hạn, trừ khi $G$ hữu hạn, nhưng mỗi vectơ của không gian này nằm trong một không gian con hữu hạn chiều mà $\rho_g$ giữ. Mục này mở rộng phân tích Jordan-Chevalley của A2 cho các toán tử như vậy, và chỉ ra rằng các phần của một tự đẳng cấu đại số là các tự đẳng cấu đại số.

## Hai sự kiện trong số chiều hữu hạn

Cho $V$ là một không gian hữu hạn chiều và $T \in \operatorname{End}(V)$. Theo @thm:minp-jordan-chevalley, có duy nhất các toán tử giao hoán với nhau $T_s$ và $T_n$ với $T = T_s + T_n$, $T_s$ nửa đơn và $T_n$ lũy linh, và cả hai là đa thức theo $T$. Với $\lambda \in k$, cho $V_\lambda = \ker (T - \lambda)^{\dim V}$ là không gian riêng suy rộng. Vì $k$ đóng đại số, $V = \bigoplus_\lambda V_\lambda$.

Thứ nhất, $T_s = \lambda$ trên $V_\lambda$. Thật vậy, $T_s$ là một đa thức theo $T$, nên $T_s$ giữ $V_\lambda$, và trên $V_\lambda$ ta có $T_s - \lambda = (T - \lambda) - T_n$. Đây là hiệu của hai toán tử lũy linh giao hoán với nhau, nên hiệu này lũy linh. Hiệu này cũng nửa đơn, vì hạn chế của một toán tử chéo hóa được lên một không gian con bất biến là chéo hóa được (đa thức tối tiểu của hạn chế chia hết đa thức tối tiểu của $T_s$). Một toán tử vừa lũy linh vừa nửa đơn là $0$.

Thứ hai, cho $T'$ là một toán tử trên một không gian hữu hạn chiều $V'$, và cho $\psi \colon V \to V'$ là một ánh xạ tuyến tính với $\psi T = T'\psi$. Khi đó $(T' - \lambda)^m\psi = \psi(T - \lambda)^m$ với mọi $m$, nên $\psi(V_\lambda) \subseteq V'_\lambda$. Trên $V_\lambda$ cả $T'_s\psi$ và $\psi T_s$ đều là $\lambda\psi$. Do đó $\psi T_s = T'_s\psi$ và $\psi T_n = T'_n\psi$.

Khi $T$ khả nghịch, các trị riêng của $T$ khác không, nên $T_s$ khả nghịch. Khi đó $T_u = T_s^{-1}T = 1 + T_s^{-1}T_n$ lũy đơn, và $T = T_sT_u = T_uT_s$ là phân tích của @lem:tnag-jordan.

## Toán tử hữu hạn địa phương

Cho $A$ là một không gian vectơ trên $k$, có số chiều bất kỳ, và cho $\sigma \in \operatorname{End}(A)$. Ta nói $\sigma$ là *hữu hạn địa phương* khi mỗi $a \in A$ nằm trong một không gian con hữu hạn chiều $W$ với $\sigma(W) \subseteq W$. Khi đó không gian sinh bởi $a, \sigma a, \sigma^2a, \dots$ là không gian con nhỏ nhất như vậy. Tổng của hữu hạn không gian con bất biến dưới $\sigma$ là bất biến dưới $\sigma$, nên mỗi không gian con hữu hạn chiều của $A$ nằm trong một không gian con hữu hạn chiều bất biến dưới $\sigma$. Với $\lambda \in k$ ta đặt

$$A_\lambda = \{ a \in A : (\sigma - \lambda)^m a = 0 \text{ với một } m \ge 0 \}.$$

Một toán tử hữu hạn địa phương $s$ là *nửa đơn* khi $A$ được sinh bởi các vectơ riêng của $s$. Một toán tử $n$ là *lũy linh địa phương* khi với mỗi $a \in A$ có một $m$ với $n^ma = 0$. Một toán tử khả nghịch $u$ là *lũy đơn địa phương* khi $u - 1$ lũy linh địa phương. Khi $A$ hữu hạn chiều, đây là các toán tử nửa đơn, lũy linh và lũy đơn của A2 và F14.

::: lemma lem:jdgr-locally-finite (Phân tích Jordan của một toán tử hữu hạn địa phương) {lean="none: Mathlib has the Jordan-Chevalley decomposition only on finite-dimensional spaces"}
Cho $\sigma$ là một toán tử hữu hạn địa phương trên $A$.

1. $A = \bigoplus_\lambda A_\lambda$. Cho $\sigma_s$ bằng $\lambda$ trên $A_\lambda$, và cho $\sigma_n = \sigma - \sigma_s$. Khi đó $\sigma_s$ nửa đơn, $\sigma_n$ lũy linh địa phương, cả hai đều hữu hạn địa phương, và $\sigma_s\sigma_n = \sigma_n\sigma_s$. Chúng là cặp $(s, n)$ duy nhất gồm các toán tử giao hoán với nhau trên $A$ với $\sigma = s + n$, $s$ nửa đơn và $n$ lũy linh địa phương.
2. Cho $\tau$ là một toán tử hữu hạn địa phương trên một không gian $B$, và cho $\psi \colon A \to B$ tuyến tính với $\psi\sigma = \tau\psi$. Khi đó $\psi\sigma_s = \tau_s\psi$ và $\psi\sigma_n = \tau_n\psi$.
3. Cho $W \subseteq A$ là một không gian con bất biến dưới $\sigma$. Khi đó $W$ bất biến dưới $\sigma_s$ và $\sigma_n$, và các hạn chế của chúng lên $W$ là các phần của $\sigma|_W$. Khi $W$ có số chiều hữu hạn, đây là các phần của @thm:minp-jordan-chevalley.
4. Cho $\sigma$ song ánh. Khi đó $A_0 = 0$, và $\sigma_s$ song ánh. Toán tử $\sigma_u = \sigma_s^{-1}\sigma$ lũy đơn địa phương, và $\sigma = \sigma_s\sigma_u = \sigma_u\sigma_s$. Đây là tích duy nhất như vậy của một toán tử nửa đơn song ánh và một toán tử lũy đơn địa phương giao hoán với nhau. Các phần 2 và 3 đúng với $\sigma_u$ thay cho $\sigma_n$, khi $\tau$ cũng song ánh, và với $W$ hữu hạn chiều các phần này cho các phần của @lem:tnag-jordan.
:::

::: proof
1. Cho $a \in A$, và cho $W$ là một không gian con hữu hạn chiều bất biến dưới $\sigma$ chứa $a$. Các không gian riêng suy rộng $W_\lambda$ của $\sigma|_W$ nằm trong $A_\lambda$, và $W = \bigoplus_\lambda W_\lambda$. Vậy $A = \sum_\lambda A_\lambda$. Cho $a_1 + \dots + a_r = 0$ với $a_i \in A_{\lambda_i}$ và $\lambda_1, \dots, \lambda_r$ đôi một khác nhau. Lấy $W$ hữu hạn chiều và bất biến dưới $\sigma$ với $a_1, \dots, a_r \in W$. Một lũy thừa của $\sigma - \lambda_i$ triệt tiêu $a_i$, nên $a_i \in W_{\lambda_i}$. Tổng của các $W_\lambda$ là tổng trực tiếp, nên mỗi $a_i = 0$. Do đó tổng của các $A_\lambda$ là tổng trực tiếp.

   Toán tử $\sigma$ giao hoán với $(\sigma - \lambda)^m$, nên $\sigma$ giữ mỗi $A_\lambda$. Trên $A_\lambda$ toán tử $\sigma_s$ là vô hướng $\lambda$, nên $\sigma_s$ giao hoán với $\sigma$, và do đó với $\sigma_n$. Các vectơ riêng của $\sigma_s$ sinh ra $A$, nên $\sigma_s$ nửa đơn. Trên $A_\lambda$ ta có $\sigma_n = \sigma - \lambda$, nên một lũy thừa của $\sigma_n$ triệt tiêu mỗi phần tử của $A_\lambda$, và do đó mỗi phần tử của $A$, vì một phần tử là một tổng hữu hạn các phần tử của các $A_\lambda$. Một không gian con $W$ hữu hạn chiều bất biến dưới $\sigma$ là tổng của các $W_\lambda = W \cap A_\lambda$, nên $\sigma_s(W) \subseteq W$. Do đó $\sigma_s$ và $\sigma_n$ hữu hạn địa phương.

   Để chứng minh tính duy nhất, cho $(s, n)$ là một cặp thứ hai. Toán tử $s$ giao hoán với $\sigma = s + n$, nên $s$ giao hoán với $(\sigma - \lambda)^m$ và giữ $A_\lambda$. Cho $a \in A_\lambda$. Viết $a = b_1 + \dots + b_r$ với $sb_j = \mu_jb_j$, và cho $W$ là không gian sinh bởi mọi $n^ib_j$ với $i \ge 0$. Không gian này có số chiều hữu hạn, vì $n$ lũy linh địa phương. Mỗi $n^ib_j$ là một vectơ riêng của $s$ ứng với $\mu_j$, vì $n$ giao hoán với $s$. Vậy $W$ bất biến dưới $s$ và $n$, và do đó dưới $\sigma$. Trên $W$ toán tử $s$ nửa đơn, $n$ lũy linh, và hai toán tử này giao hoán với nhau. Theo tính duy nhất trong @thm:minp-jordan-chevalley, $s|_W$ là phần nửa đơn của $\sigma|_W$. Phần này bằng $\lambda$ trên $W_\lambda$, và $a \in W \cap A_\lambda = W_\lambda$. Vậy $sa = \lambda a = \sigma_sa$. Do đó $s = \sigma_s$ và $n = \sigma - s = \sigma_n$.
2. Với mọi $m$ ta có $(\tau - \lambda)^m\psi = \psi(\sigma - \lambda)^m$, nên $\psi(A_\lambda) \subseteq B_\lambda$. Trên $A_\lambda$ cả $\tau_s\psi$ và $\psi\sigma_s$ đều bằng $\lambda\psi$. Vì $A = \bigoplus_\lambda A_\lambda$, ta được $\psi\sigma_s = \tau_s\psi$. Lấy $\psi\sigma = \tau\psi$ trừ đẳng thức này để được $\psi\sigma_n = \tau_n\psi$.
3. Hạn chế $\sigma|_W$ là hữu hạn địa phương. Áp dụng phần 2 cho phép nhúng $\psi \colon W \to A$: ta được $\sigma_s(w) = (\sigma|_W)_s(w) \in W$ với $w \in W$, và điều tương tự cho các phần lũy linh. Với $W$ hữu hạn chiều, toán tử $(\sigma|_W)_s$ bằng $\lambda$ trên $W_\lambda$, và phần nửa đơn của A2 cũng vậy, theo sự kiện thứ nhất của mục này.
4. Cho $a \in A_0$, và cho $W$ là một không gian con hữu hạn chiều bất biến dưới $\sigma$ chứa $a$. Ánh xạ $\sigma|_W$ đơn ánh, nên song ánh, và $0$ không là trị riêng của $\sigma|_W$. Vì một lũy thừa của $\sigma$ triệt tiêu $a$, ta được $a = 0$. Vậy $\sigma_s$ là vô hướng $\lambda \neq 0$ trên mỗi $A_\lambda$, và $\sigma_s$ song ánh, với nghịch đảo $\lambda^{-1}$ trên $A_\lambda$. Trên $A_\lambda$ ta có $\sigma_u - 1 = \lambda^{-1}(\sigma - \lambda)$, nên $\sigma_u - 1$ lũy linh địa phương, và $\sigma_u$ giao hoán với $\sigma_s$. Cho $\sigma = su$ là một tích thứ hai như vậy, và đặt $n = s(u - 1) = \sigma - s$. Khi đó $n$ giao hoán với $s$, và $n^m = s^m(u - 1)^m$, nên $n$ lũy linh địa phương. Theo phần 1, $s = \sigma_s$, nên $u = s^{-1}\sigma = \sigma_u$. Nếu $\psi\sigma_s = \tau_s\psi$, thì $\tau_s^{-1}\psi = \psi\sigma_s^{-1}$, nên $\psi\sigma_u = \tau_u\psi$. Điều này cho phần 2 đối với $\sigma_u$. Một không gian con $W$ bất biến dưới $\sigma$ có $\sigma(W) = W$, vì $\sigma$ song ánh trên mỗi không gian con hữu hạn chiều bất biến dưới $\sigma$, nên phần 3 đối với $\sigma_u$ suy ra từ phần 2 như trước. Với $W$ hữu hạn chiều, phần nửa đơn là $T_s$ của @lem:tnag-jordan, nên phần lũy đơn là $T_u = T_s^{-1}T$ của bổ đề đó.
:::

Ta gọi $\sigma_s$, $\sigma_n$ và $\sigma_u$ là *phần nửa đơn*, *phần lũy linh* và *phần lũy đơn* của $\sigma$. Theo phần 3, ta có thể tính các phần này trên bất kỳ không gian con hữu hạn chiều bất biến nào bằng các phương pháp của A2.

::: example ex:jdgr-polynomials (Phép tịnh tiến và phép co giãn của đa thức)
Cho $A = k[x]$. Các đa thức có bậc không quá $d$ tạo thành một không gian con hữu hạn chiều $A_{\le d}$, và ba toán tử dưới đây giữ không gian con này.

- Cho $\sigma f(x) = f(x + 1)$. Khi đó $\sigma - 1$ hạ bậc, nên $(\sigma - 1)^{d + 1} = 0$ trên $A_{\le d}$. Do đó $A = A_1$, $\sigma_s = 1$ và $\sigma_u = \sigma$: toán tử $\sigma$ lũy đơn địa phương. Trong đặc số $p > 1$ ta có $\sigma^pf(x) = f(x + p) = f(x)$, nên $\sigma^p = 1$ mặc dù $\sigma \neq 1$.
- Cho $\operatorname{char} k \neq 2$ và $\tau f(x) = f(2x)$. Khi đó $\tau x^d = 2^dx^d$, nên các đơn thức là vectơ riêng, và $\tau$ nửa đơn: $\tau_s = \tau$ và $\tau_u = 1$.
- Phép nhân với $x$ không hữu hạn địa phương: một không gian con bất biến chứa $1$ thì chứa mọi $x^i$, nên không gian con đó là $k[x]$.

Hai toán tử đầu là các phép tịnh tiến phải. Với $\mathbb{G}_a$ ta có $k[\mathbb{G}_a] = k[x]$ và $(\rho_tf)(x) = f(x + t)$, nên $\sigma = \rho_1$. Với $\mathbb{G}_m$ các đa thức tạo thành một không gian con bất biến dưới $\rho$ của $k[x, x^{-1}]$, và $\tau$ là hạn chế của $\rho_2$.
:::

## Tích của các vectơ riêng suy rộng

::: lemma lem:jdgr-algebra-auto (Các phần của tự đẳng cấu và phép suy dẫn) {lean="none: Mathlib has the Jordan-Chevalley decomposition only on finite-dimensional spaces"}
Cho $A$ là một $k$-đại số, với một phép nhân song tuyến tính $(x, y) \mapsto xy$.

1. Cho $\sigma$ là một tự đẳng cấu đại số hữu hạn địa phương của $A$. Khi đó $A_\lambda A_\mu \subseteq A_{\lambda\mu}$ với mọi $\lambda, \mu$, và $\sigma_s$ và $\sigma_u$ là các tự đẳng cấu đại số của $A$.
2. Cho $\delta$ là một phép suy dẫn hữu hạn địa phương của $A$, nghĩa là $\delta(xy) = \delta(x)y + x\delta(y)$. Khi đó $A_\lambda A_\mu \subseteq A_{\lambda + \mu}$ với mọi $\lambda, \mu$, trong đó $A_\lambda$ được lập với $\delta$, và $\delta_s$ và $\delta_n$ là các phép suy dẫn.
:::

::: proof
1. Với $x \in A_\lambda$, cho $e(x)$ là số $m \ge 0$ nhỏ nhất với $(\sigma - \lambda)^mx = 0$. Với $x \in A_\lambda$ và $y \in A_\mu$ ta có

   $$(\sigma - \lambda\mu)(xy) = (\sigma x - \lambda x)\,\sigma y + \lambda x\,(\sigma y - \mu y),$$

   vì vế phải là $\sigma x\,\sigma y - \lambda x\,\sigma y + \lambda x\,\sigma y - \lambda\mu\,xy$. Ở đây $\sigma x - \lambda x \in A_\lambda$ với $e(\sigma x - \lambda x) = e(x) - 1$ khi $x \neq 0$. Cũng vậy, $\sigma y \in A_\mu$ với $e(\sigma y) \le e(y)$, vì $\sigma$ giao hoán với $\sigma - \mu$, và $e(\sigma y - \mu y) = e(y) - 1$ khi $y \neq 0$. Ta chứng minh $xy \in A_{\lambda\mu}$ bằng quy nạp theo $e(x) + e(y)$. Nếu $e(x) = 0$ hoặc $e(y) = 0$, thì $x = 0$ hoặc $y = 0$, và $xy = 0$. Trong trường hợp còn lại, hai tích ở vế phải có tổng các số $e$ nhỏ hơn, nên chúng nằm trong $A_{\lambda\mu}$ theo giả thiết quy nạp. Vậy một lũy thừa của $\sigma - \lambda\mu$ triệt tiêu $(\sigma - \lambda\mu)(xy)$, và $xy \in A_{\lambda\mu}$.

   Bây giờ với $x \in A_\lambda$ và $y \in A_\mu$ ta được $\sigma_s(xy) = \lambda\mu\,xy = \sigma_s(x)\sigma_s(y)$. Cả hai vế song tuyến tính theo $(x, y)$, và $A = \bigoplus_\lambda A_\lambda$, nên $\sigma_s(xy) = \sigma_s(x)\sigma_s(y)$ với mọi $x, y$. Theo @lem:jdgr-locally-finite, $\sigma_s$ song ánh, nên $\sigma_s$ là một tự đẳng cấu đại số, và $\sigma_u = \sigma_s^{-1}\sigma$ cũng vậy. Nếu $A$ có đơn vị, thì $\sigma(1) = 1$, nên $1 \in A_1$ và $\sigma_s(1) = 1$.
2. Chứng minh là như vậy, với đẳng thức

   $$(\delta - \lambda - \mu)(xy) = (\delta x - \lambda x)\,y + x\,(\delta y - \mu y).$$

   Đẳng thức này cho $A_\lambda A_\mu \subseteq A_{\lambda + \mu}$. Khi đó $\delta_s(xy) = (\lambda + \mu)xy = \delta_s(x)y + x\delta_s(y)$ với $x \in A_\lambda$ và $y \in A_\mu$, nên $\delta_s$ là một phép suy dẫn, và $\delta_n = \delta - \delta_s$ cũng vậy.
:::

Vậy phân tích $A = \bigoplus_\lambda A_\lambda$ của một đại số dưới một tự đẳng cấu là một phân bậc theo nhóm $k^\times$: tích của các vectơ riêng suy rộng là vectơ riêng suy rộng, và các trị riêng nhân với nhau (@fig:jdgr-eigenspaces). Với một phép suy dẫn, phân bậc là theo nhóm cộng $k$.

::: figure fig:jdgr-eigenspaces {fig=a11-jdgr-eigenspaces width=0.9}
Đại số $A = k[x, x^{-1}]$ với $\sigma f(x) = f(2x)$, trong đặc số $0$. Các không gian riêng suy rộng là các đường thẳng $A_{2^d} = kx^d$. Tích của $x \in A_2$ và $x^2 \in A_4$ là $x^3 \in A_8$, như @lem:jdgr-algebra-auto nói.
:::

::: example ex:jdgr-algebra-auto (Một tự đẳng cấu có hai phần)
Cho $\operatorname{char} k \neq 2$, và cho $\sigma$ là tự đẳng cấu của $k[x, y]$ với $\sigma(x) = 2x$ và $\sigma(y) = x + 2y$. Tự đẳng cấu này giữ không gian các đa thức thuần nhất bậc $d$ với mỗi $d$, nên nó hữu hạn địa phương. Trên các dạng tuyến tính, $\sigma$ chỉ có trị riêng $2$, nên theo bổ đề, mỗi đa thức thuần nhất bậc $d$ nằm trong $A_{2^d}$. Do đó $\sigma_s(f) = 2^df$ với $f$ thuần nhất bậc $d$. Phần lũy đơn $\sigma_u = \sigma_s^{-1}\sigma$ là tự đẳng cấu với $\sigma_u(x) = x$ và $\sigma_u(y) = y + \frac{1}{2}x$, nên $\sigma_u f(x, y) = f(x, y + \frac{x}{2})$. Kiểm tra: $\sigma_s\sigma_u(y) = \sigma_s(y) + \frac{1}{2}\sigma_s(x) = 2y + x$.
:::

::: check chk:jdgr-linear
1. Chứng minh rằng $f(x) \mapsto f(x + 1)$ trên $k[x]$ hữu hạn địa phương, và rằng phần nửa đơn của nó là $1$.
2. Cho $\operatorname{char} k \neq 2$, và cho $\sigma f(x) = f(2x + 1)$ trên $k[x]$. Chứng minh rằng $\sigma$ nửa đơn, và tìm một cơ sở gồm các vectơ riêng.
3. Chứng minh rằng phép nhân với $x$ trên $k[x]$ không hữu hạn địa phương.
:::
