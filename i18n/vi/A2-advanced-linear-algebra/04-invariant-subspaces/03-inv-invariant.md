---
title: Không gian con bất biến
source: content/A2-advanced-linear-algebra/04-invariant-subspaces/03-inv-invariant.md
source_hash: "dd291c40"
translator: agent
reviewed_by: ""
---

Từ đây trở đi, $T$ là một toán tử trên $V$: một ánh xạ tuyến tính từ $V$ vào $V$. Một vectơ riêng sinh ra một đường thẳng mà $T$ gửi vào chính nó. Mục này nghiên cứu mọi không gian con có tính chất này.

::: definition def:inv-invariant-subspace (Không gian con bất biến)
Một không gian con $U$ của $V$ là một **không gian con bất biến** của $T$, hay bất biến dưới $T$, khi $Tu$ thuộc $U$ với mỗi $u$ thuộc $U$.
:::

::: lean def:inv-invariant-subspace
:::

::: example ex:inv-first-invariant (Những ví dụ đầu tiên)
1. Các không gian con $\{0\}$ và $V$ bất biến dưới mọi toán tử.
2. Hạt nhân $\ker T$ là bất biến: với $u$ thuộc $\ker T$, $Tu = 0$ thuộc $\ker T$.
3. Ảnh $\operatorname{im} T$ là bất biến: mỗi $Tu$ thuộc $\operatorname{im} T$, bất kể $u$ là gì.
4. Mỗi không gian riêng $E_\lambda$ là bất biến: với $u$ thuộc $E_\lambda$, $Tu = \lambda u$ thuộc $E_\lambda$.
5. Trong ví dụ mở đầu, mặt phẳng $z = 0$ bất biến dưới $A$, còn đường thẳng của $e_3$ thì không.
:::

Để chứng minh một không gian con $U = \operatorname{span}(u_1, \dots, u_m)$ là bất biến, chỉ cần chứng minh mỗi $Tu_i$ thuộc $U$. Khi đó $T(c_1 u_1 + \dots + c_m u_m) = c_1 Tu_1 + \dots + c_m Tu_m$ thuộc $U$.

::: proposition prop:inv-eigen-line (Đường thẳng bất biến)
Cho $v \neq 0$. Đường thẳng $\operatorname{span}(v)$ bất biến dưới $T$ đúng khi $v$ là một vectơ riêng của $T$.
:::

::: proof
Đường thẳng là bất biến đúng khi $Tv$ thuộc $\operatorname{span}(v)$, tức là khi $Tv = \lambda v$ với một vô hướng $\lambda$.
:::

::: lean prop:inv-eigen-line
:::

Một vectơ $v$ không phải là vectơ riêng thì rời khỏi đường thẳng của nó. Khi đó mỗi không gian con bất biến chứa $v$ cũng chứa $Tv$, rồi $T^2 v$, và cứ thế. Mệnh đề tiếp theo tìm không gian con nhỏ nhất như vậy.

::: proposition prop:inv-smallest-invariant (Không gian con bất biến của một vectơ) {lean="none: thư viện này chưa phát biểu kết quả này: chứng minh cần chỉ số đầu tiên d của một phụ thuộc tuyến tính giữa các vectơ T mũ j tác động lên v"}
Cho $V$ hữu hạn chiều, cho $v \neq 0$, và cho $d$ là chỉ số đầu tiên mà $T^d v$ thuộc $\operatorname{span}(v, Tv, \dots, T^{d-1} v)$. Khi đó $U = \operatorname{span}(v, Tv, \dots, T^{d-1} v)$ bất biến dưới $T$, có số chiều $d$, và nằm trong mọi không gian con bất biến của $T$ chứa $v$.
:::

::: proof
Chỉ số $d$ tồn tại, vì $V$ không có danh sách độc lập nào dài hơn $\dim V$. Theo cách chọn $d$, các vectơ $v, \dots, T^{d-1} v$ độc lập tuyến tính (A1, @prop:add-vector), nên $\dim U = d$. Toán tử $T$ gửi $T^i v$ tới $T^{i+1} v$. Với $i < d - 1$, đây là một trong các vectơ sinh ra $U$, và với $i = d - 1$ nó thuộc $U$ theo cách chọn $d$. Vậy $U$ là bất biến. Nếu $W$ bất biến và chứa $v$, thì theo quy nạp nó chứa mỗi $T^i v$, nên nó chứa $U$.
:::

Chương 7 gọi $U$ là không gian con cyclic của $v$ và xây dựng dạng chính tắc hữu tỉ từ những không gian con như vậy. Với một vectơ riêng, $d = 1$ và $U$ là đường thẳng của nó.

::: definition def:inv-restriction (Thu hẹp)
Cho $U$ bất biến dưới $T$. **Thu hẹp** của $T$ lên $U$ là toán tử $T|_U \colon U \to U$ cho bởi $T|_U(u) = Tu$.
:::

::: lean def:inv-restriction
:::

Thu hẹp là tuyến tính vì $T$ tuyến tính, và nó là một toán tử trên $U$ vì $U$ bất biến. Các vectơ riêng của nó là các vectơ riêng của $T$ nằm trong $U$. Trong ví dụ mở đầu, thu hẹp của $A$ lên mặt phẳng $z = 0$ có ma trận $\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$ trong cơ sở $e_1, e_2$.

::: example ex:inv-rotations (Phép quay)
1. Cho $R$ là phép quay của $\mathbb{R}^2$ một góc $\theta$ không phải là bội của $\pi$. Nó xoay mỗi vectơ khác không ra khỏi đường thẳng của nó, nên nó không có vectơ riêng và không có đường thẳng bất biến. Các không gian con bất biến duy nhất của nó là $\{0\}$ và $\mathbb{R}^2$.
2. Cho $R$ là một phép quay của $\mathbb{R}^3$ một góc $\theta$ như vậy quanh đường thẳng $L$ qua một vectơ đơn vị $a$. Khi đó $L$ là bất biến, và $R|_L$ là ánh xạ đồng nhất. Mặt phẳng $L^\perp$ là bất biến, vì $R$ giữ nguyên tính vuông góc với $a$, và $R|_{L^\perp}$ là phép quay của mặt phẳng một góc $\theta$. @fig:inv-rotation-invariant cho thấy cả hai. Đây là hai không gian con bất biến duy nhất ngoài $\{0\}$ và $\mathbb{R}^3$ (@exr:inv-rotation).
:::

::: figure fig:inv-rotation-invariant {fig=a2-inv-rotation-invariant width=0.6}
Một phép quay của $\mathbb{R}^3$ quanh trục $L$. Mỗi vectơ của $L$ đứng yên, và mặt phẳng $L^\perp$ xoay trong chính nó: $x$ đi tới $Rx$, trong cùng mặt phẳng.
:::

::: example ex:inv-derivative (Đạo hàm)
Cho $D$ là phép lấy đạo hàm trên không gian $\mathcal{P}_n$ các đa thức bậc không quá $n$. Đạo hàm của một đa thức bậc không quá $k$ có bậc không quá $k - 1$. Vậy mỗi $\mathcal{P}_k$ với $k \leq n$ bất biến dưới $D$, và các không gian này tạo thành một xích $\mathcal{P}_0 \subset \mathcal{P}_1 \subset \dots \subset \mathcal{P}_n$. Theo @exr:inv-derivative, chúng cùng với $\{0\}$ là tất cả các không gian con bất biến. Với $v = x^n$, không gian con của @prop:inv-smallest-invariant là toàn bộ $\mathcal{P}_n$, với $d = n + 1$.
:::

::: example ex:inv-shift (Phép dịch)
Cho $S$ là phép dịch $S(x_1, x_2, \dots, x_n) = (0, x_1, \dots, x_{n-1})$ trên $F^n$. Các vectơ có $j$ thành phần đầu bằng $0$ tạo thành một không gian con bất biến, với $j = 0, \dots, n$: phép dịch đẩy các số không sang phải, và thêm một số không nữa. Trị riêng duy nhất là $0$, và các vectơ riêng duy nhất là các bội của $e_n$.
:::

::: proposition prop:inv-sum-intersection (Tổng và giao)
Nếu $U$ và $W$ bất biến dưới $T$, thì $U + W$ và $U \cap W$ bất biến dưới $T$. Mỗi không gian con bất biến dưới $T$ cũng bất biến dưới $T - \lambda I$ với mọi vô hướng $\lambda$, và dưới $T^2$.
:::

::: proof
$T(u + w) = Tu + Tw$ thuộc $U + W$. Nếu $v$ thuộc $U$ và thuộc $W$, thì $Tv$ thuộc cả hai. Với $u$ thuộc $U$, $(T - \lambda I)u = Tu - \lambda u$ thuộc $U$, và $T^2 u = T(Tu)$ thuộc $U$.
:::

::: lean prop:inv-sum-intersection
:::

::: pitfall pit:inv-not-fixed (Bất biến không có nghĩa là đứng yên)
Một không gian con bất biến đi vào chính nó như một tổng thể, nhưng các vectơ của nó có thể di chuyển. Phép quay của @ex:inv-rotations giữ mặt phẳng $L^\perp$ và không giữ cố định vectơ khác không nào của nó. Và $T$ không nhất thiết gửi $U$ lên toàn bộ $U$: toán tử không giữ mọi không gian con và gửi nó tới $\{0\}$.
:::

::: check chk:inv-invariant
Đường thẳng qua $(1, 1)$ có bất biến dưới $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ không? Dưới $\begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$ thì sao?
:::
