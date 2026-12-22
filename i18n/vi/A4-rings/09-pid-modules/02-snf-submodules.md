---
title: Môđun con của môđun tự do
source: content/A4-rings/09-pid-modules/02-snf-submodules.md
source_hash: "e62d0678"
translator: agent
reviewed_by: ""
---

Một không gian con của $F^n$ có một cơ sở gồm không quá $n$ vectơ. Trên một vành điều này có thể sai. Trong $\mathbb{Z}[x]$, iđêan $(2, x)$ là một môđun con của môđun tự do $\mathbb{Z}[x]^1$, và @pit:snf-not-pid chỉ ra rằng nó không có cơ sở. Trên một miền iđêan chính, khẳng định của đại số tuyến tính vẫn đúng, với một chứng minh mới, vì ta không thể chia.

::: theorem thm:snf-submodule-free (Môđun con của một môđun tự do)
Cho $R$ là một miền iđêan chính và $N$ là một môđun con của $R^n$. Khi đó $N$ tự do với hạng không quá $n$.
:::

::: proof
Ta quy nạp theo $n$. Với $n = 0$, môđun $R^0$ bằng $0$, và $N$ cũng vậy, với cơ sở rỗng.

Cho $n \geq 1$, và cho $\pi: R^n \to R$ gửi một vectơ đến phần tử cuối cùng của nó. Nó là một đồng cấu, nên $\pi(N)$ là một môđun con của $R$, tức là một iđêan. Vì $R$ là một miền iđêan chính, $\pi(N) = (d)$ với một $d \in R$ nào đó. Hạt nhân $N' = N \cap \ker \pi$ gồm các vectơ của $N$ có phần tử cuối bằng $0$. Nó là một môđun con của $R^{n-1} \oplus 0$, một bản sao của $R^{n-1}$. Theo giả thiết quy nạp, $N'$ có một cơ sở $h_1, \dots, h_k$ với $k \leq n - 1$.

Nếu $d = 0$, thì $N = N'$ và ta xong. Nếu không, chọn $h \in N$ với $\pi(h) = d$. Ta chỉ ra rằng $h_1, \dots, h_k, h$ là một cơ sở của $N$. Cho $v \in N$. Khi đó $\pi(v) = cd$ với một $c \in R$ nào đó, nên $v - ch$ nằm trong $N$ và có phần tử cuối bằng $0$. Vậy $v - ch \in N'$, và $v - ch = a_1 h_1 + \dots + a_k h_k$ với các $a_i \in R$ nào đó. Điều này viết $v$ thành một tổ hợp. Về tính độc lập, cho $a_1 h_1 + \dots + a_k h_k + ch = 0$. Áp dụng $\pi$: $cd = 0$. Vì $R$ là một miền nguyên và $d \neq 0$, $c = 0$. Khi đó $a_1 = \dots = a_k = 0$, vì các $h_i$ độc lập tuyến tính. Vậy $N$ tự do với hạng $k + 1 \leq n$.
:::

::: lean thm:snf-submodule-free
:::

Chứng minh này là chứng minh của @thm:fab-subgroup-free trong A3, với một thay đổi. A3 dùng sự kiện rằng một nhóm con của $\mathbb{Z}$ có dạng $d\mathbb{Z}$. Ở đây ta dùng sự kiện rằng một iđêan của $R$ có dạng $(d)$, và rằng $R$ không có ước của không. Đây là hai chỗ mà giả thiết về $R$ được dùng đến.

::: example ex:snf-submodules (Cơ sở của các môđun con)
1. Cho $N = \{ (a, b) \in \mathbb{Z}^2 : a + b \text{ chẵn} \}$. Các phần tử cuối của các vectơ của $N$ phủ kín $\mathbb{Z}$, vì $(1, 1) \in N$, nên $d = 1$ và $h = (1, 1)$. Các vectơ của $N$ có phần tử cuối bằng $0$ là các $(a, 0)$ với $a$ chẵn, với cơ sở $(2, 0)$. Vậy $N$ có cơ sở $(2, 0), (1, 1)$.
2. Cho $N = \{ (f, g) \in \mathbb{Q}[x]^2 : f(1) = g(1) \}$. Nó chứa $(1, 1)$, nên lại có $d = 1$. Các vectơ $(f, 0)$ của $N$ có $f(1) = 0$, nên $f$ là một bội của $x - 1$. Vậy $N$ có cơ sở $(x - 1, 0), (1, 1)$.
3. Môđun con $2\mathbb{Z}$ của $\mathbb{Z}$ tự do với hạng $1$, cùng hạng với $\mathbb{Z}$, nhưng nó không phải toàn bộ $\mathbb{Z}$. Cơ sở $2$ của nó không thể mở rộng thành một cơ sở của $\mathbb{Z}$. Với các không gian con của $F^n$, không điều nào trong hai điều này xảy ra.
:::

::: pitfall pit:snf-not-pid (Trên các vành khác)
Cả hai giả thiết đều cần thiết.

1. Cho $R = \mathbb{Z}[x]$, một miền nguyên không phải miền iđêan chính. Trong $R$, hai phần tử bất kỳ $a$ và $b$ thỏa $b \cdot a - a \cdot b = 0$, nên một iđêan tự do có một cơ sở gồm một phần tử và là iđêan chính. Iđêan $(2, x)$ không phải iđêan chính (Chương 4), nên nó là một môđun con của $R^1$ không tự do.
2. Cho $R = \mathbb{Z}/6$, một vành iđêan chính có ước của không. Môđun con $\{0, 2, 4\}$ của $R^1$ có $3$ phần tử. Một $R$-môđun tự do hạng $k$ có $6^k$ phần tử, nên môđun con này không tự do.
:::

Định lý cho ta các trình bày hữu hạn, mà ta cần cho phần còn lại của chương.

::: proposition prop:snf-presentation-exists (Trình bày hữu hạn)
Cho $R$ là một miền iđêan chính và $M$ là một $R$-môđun sinh bởi $n$ phần tử.

1. Mọi môđun con của $M$ được sinh bởi không quá $n$ phần tử.
2. $M$ có một ma trận trình bày cỡ $n \times k$ với $k \leq n$ và với các cột độc lập tuyến tính.
:::

::: proof
Cho $\pi: R^n \to M$ gửi $e_i$ đến phần tử sinh thứ $i$. Nó là toàn ánh, theo @prop:modh-quotient-of-free. Với một môđun con $L$ của $M$, nghịch ảnh $\pi^{-1}(L)$ là một môđun con của $R^n$. Theo @thm:snf-submodule-free, nó có một cơ sở gồm không quá $n$ phần tử, và ảnh của chúng sinh ra $L$. Điều này chứng minh phần 1. Với phần 2, lấy $L = 0$: hạt nhân $K = \ker \pi$ có một cơ sở $c_1, \dots, c_k$ với $k \leq n$. Ma trận với các cột $c_j$ sinh ra $K$, nên nó trình bày $R^n / K \cong M$, và các cột của nó độc lập tuyến tính.
:::

::: lean prop:snf-presentation-exists
:::

Trên $\mathbb{Z}$, phần thứ nhất là @cor:fab-subgroup-fg của A3. Trên một vành không phải miền iđêan chính, nó có thể sai. Chương 11 nghiên cứu các vành mà ở đó mọi môđun con của một môđun hữu hạn sinh đều hữu hạn sinh, và @exr:modh-not-finitely-generated cho một vành mà ở đó điều này sai.

::: check chk:snf-submodules
1. Tìm một cơ sở của $N = \{ (a, b, c) \in \mathbb{Z}^3 : a + 2b + 3c = 0 \}$ bằng phương pháp của chứng minh của @thm:snf-submodule-free. Hạng của nó là bao nhiêu?
2. Iđêan $(x^2 - 1, x - 1)$ của $\mathbb{Q}[x]$ có tự do không? Cho một cơ sở hoặc một lý do.
3. Cho một môđun con của $\mathbb{Z}^2$ có hạng $2$ khác $\mathbb{Z}^2$, và một môđun con có hạng $1$.
:::
