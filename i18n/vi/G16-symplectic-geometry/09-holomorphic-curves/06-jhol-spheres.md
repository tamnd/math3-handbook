---
title: "Các mặt cầu thuộc một lớp"
source: content/G16-symplectic-geometry/09-holomorphic-curves/06-jhol-spheres.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Năng lượng của một $J$-mặt cầu được biết từ lớp của nó. Trong các trường hợp tốt, ta có thể tìm mọi mặt cầu thuộc một lớp. Mục này có hai ví dụ trong đó đúng một mặt cầu như vậy đi qua một điểm cho trước hay một cặp điểm cho trước. Chúng là mẫu cho lý thuyết tổng quát, nơi ta biết rằng các mặt cầu như vậy tồn tại nhưng không thể viết chúng ra.

## Đường thẳng trong không gian xạ ảnh

Một *đường thẳng phức* trong $\mathbb{C}P^n$ là tập các điểm $[z]$ với $z$ nằm trong một không gian con phức cố định của $\mathbb{C}^{n + 1}$ có số chiều phức $2$.

::: proposition prop:jhol-lines (Một đường thẳng qua hai điểm) {lean="none: planned for the Lean file of this chapter"}
Cho $n \ge 1$. Qua hai điểm khác nhau của $\mathbb{C}P^n$ có đúng một đường thẳng phức. Nó là ảnh của một mặt cầu chỉnh hình đơn ánh có năng lượng $\pi$ và có $c_1 = n + 1$.
:::

::: proof
Cho $[a] \ne [b]$. Khi đó $a$ và $b$ độc lập trên $\mathbb{C}$, nên có đúng một không gian con phức có số chiều $2$ chứa cả hai. Không gian con này là không gian sinh bởi chúng.

Mặt cầu là $u(\zeta) = [\zeta a + b]$ với $u(\infty) = [a]$. Nó chỉnh hình, và nó đơn ánh, vì $[\zeta a + b]$ xác định thương $\zeta$ của hai hệ số. Ảnh của nó là đường thẳng đó. Một ma trận unita biến không gian sinh bởi $a$ và $b$ thành không gian sinh bởi hai vectơ cơ sở đầu tiên. Nó giữ nguyên $\omega_{\mathrm{FS}}$ và $J$, nên nó giữ nguyên năng lượng và $c_1$. Mặt cầu mới là đường thẳng của hai tọa độ đầu, sai khác một ánh xạ Möbius. Một ánh xạ Möbius không làm thay đổi số nào trong hai số đó, vì có thể nối nó với ánh xạ đồng nhất. Đường thẳng ấy có diện tích $\pi$ (@prop:darb-fubini-study) và $c_1 = n + 1$ (@ex:jhol-chern-numbers).
:::

Một đường cônic trong $\mathbb{C}P^2$ có nhiều tự do hơn. Mặt cầu $u(\zeta) = [\zeta^2 : 1 : \zeta]$ nằm trên đường cong $xy = z^2$. Để tìm năng lượng của nó, ta dùng dạng đóng $\omega_{\mathrm{FS}}$ và một phép đồng luân. Các ánh xạ $[\zeta^2 : 1 : \lambda\zeta]$ với $0 \le \lambda \le 1$ nối $u$ với một đường thẳng được $\zeta \mapsto \zeta^2$ phủ hai lần. Theo @ex:jhol-rational, năng lượng của ánh xạ này là $2\pi$, và vì vậy $E(u) = 2\pi$. Theo cùng cách đó, $c_1(u)$ gấp đôi số của đường thẳng, tức là $6$.

## Các mặt cầu trong một tích

Cho $n \ge 1$. Cho $\sigma$ là một dạng diện tích trên $S^2$, dương đối với hướng của $S^2 = \mathbb{C} \cup \{\infty\}$, với $\int\sigma = a$. Cho $T$ là một hình xuyến $\mathbb{R}^{2n - 2}/L\mathbb{Z}^{2n - 2}$ với $L > 0$ và với dạng $\omega_T$ do $\omega_0$ cảm sinh. Với $n = 1$, hình xuyến là một điểm. Tích $S^2 \times T$ có dạng symplectic $\sigma \oplus \omega_T$.

Cho $J_T$ là một cấu trúc bất kỳ trên $T$ tương thích với $\omega_T$, và cho $J = j \oplus J_T$. Các ánh xạ $\zeta \mapsto (\zeta, c)$ là các $J$-mặt cầu. Lớp của chúng là $A = [S^2 \times \{c\}]$, và nó không phụ thuộc vào $c$, vì hình xuyến liên thông.

::: proposition prop:jhol-product-spheres (Các mặt cầu là các thớ) {lean="none: Mathlib has no almost complex structures on manifolds"}
Cho $J = j \oplus J_T$ như trên, và cho $u \colon S^2 \to S^2 \times T$ là một mặt cầu $J$-chỉnh hình với $[u] = A$. Khi đó $u(\zeta) = (\varphi(\zeta), c)$ với một điểm $c \in T$ và một vi phôi chỉnh hình $\varphi$ của $S^2$. Vậy qua mỗi điểm của $S^2 \times T$ có đúng một mặt cầu như vậy, sai khác cách tham số hóa.
:::

::: proof
Viết $u = (\varphi, v)$. Cả hai phần đều chỉnh hình, $\varphi$ đối với $j$ và $v$ đối với $J_T$. Kéo lùi các dạng đóng $\omega_T$ và $\sigma$ từ hai thừa số. Vì $[u] = A$, ta được $\int v^*\omega_T = 0$ và $\int\varphi^*\sigma = \int\sigma$. Đẳng thức thứ nhất và @cor:jhol-constant cho thấy $v$ là một hằng $c$. Đẳng thức thứ hai cho thấy $\varphi$ có bậc $1$.

Theo @lem:jhol-power-series, trong các bản đồ quanh $p$ và $\varphi(p)$, ánh xạ $\varphi$ là $\psi^k$ với $\psi'(p) \ne 0$ và một $k \ge 1$ nào đó. Định thức của $d\varphi$ dương ở những nơi $d\varphi \ne 0$. Vậy theo @prop:drc-degree-count, bậc là số các nghịch ảnh của một giá trị chính quy. Nếu $k \ge 2$ tại một điểm $p$ nào đó thì các giá trị chính quy ở gần $\varphi(p)$ có $k$ nghịch ảnh ở gần $p$, trái với bậc $1$. Vậy $k = 1$ ở mọi nơi, và $\varphi$ là một vi phôi địa phương. Nếu $\varphi(p) = \varphi(q)$ với $p \ne q$ thì các điểm ở gần giá trị này có một nghịch ảnh ở gần $p$ và một nghịch ảnh ở gần $q$, lại là một mâu thuẫn. Ảnh của $\varphi$ là mở và compact, nên nó là $S^2$. Do đó $\varphi$ là một vi phôi.
:::

@fig:jhol-fibers cho thấy kết quả. Năng lượng của mỗi thớ là $a$, diện tích của $S^2$. Cấu trúc $J_T$ là tùy ý, nhưng dạng tích của $J$ đã được dùng trong dòng đầu của chứng minh. Với một $J$ tương thích tổng quát trên $S^2 \times T$, hai phần của $u$ không thỏa mãn các phương trình riêng rẽ. @sec:jhol-moduli nói điều gì còn lại.

::: figure fig:jhol-fibers {fig=g16-jhol-fibers width=0.85}
Tích của một mặt cầu với một hình xuyến. Hình xuyến có số chiều $2$ được vẽ như một hình bình hành có các cạnh đối được dán vào nhau. Qua mỗi điểm $c$ có một mặt cầu thuộc lớp $A$, là thớ trên $c$. Các thớ khác nhau không gặp nhau.
:::

## Đếm các giao điểm

Trong một đa tạp có số chiều $4$, hai mặt ở vị trí tổng quát gặp nhau tại các điểm. Với các mặt đóng định hướng, một phép đếm các điểm này có kèm dấu chỉ phụ thuộc vào hai lớp. Đó là tích của dạng giao (@def:pdual-intersection-form). Với các đường cong chỉnh hình, các dấu là dương.

*Tính dương của các giao điểm, được phát biểu.* Cho $(M, J)$ là một đa tạp hầu phức có số chiều $4$. Cho $u$ và $v$ là các đường cong $J$-chỉnh hình không hằng với $u(p) = v(q)$, và giả sử rằng giao điểm này là cô lập. Khi đó phần đóng góp của nó vào phép đếm ít nhất là $1$, và bằng $1$ đúng khi hai đường cong hoành với nhau tại đó [@wendl2010, Theorem 2.123].

Vậy nếu hai đường cong đóng chỉ gặp nhau tại các điểm cô lập thì tích các lớp của chúng ít nhất bằng số các điểm này. Nếu tích là $0$ thì các đường cong không gặp nhau. Chẳng hạn, hai thớ trong $S^2 \times T^2$ có tích $0$, vì chúng đồng luân với các thớ rời nhau.

Trong $\mathbb{C}P^2$, cho $h$ là lớp của một đường thẳng. Hai đường thẳng khác nhau gặp nhau tại một điểm, và tại đó chúng hoành với nhau, nên $h \cdot h = 1$. Đường cônic có lớp $2h$. Vậy một đường thẳng không phải là một phần của đường cônic gặp nó tại nhiều nhất hai điểm, và đúng một lần nếu nó là một tiếp tuyến. Điều này phù hợp với phương trình bậc hai mà ta nhận được từ đường thẳng.

::: check chk:jhol-spheres
1. Tìm điểm nơi các đường thẳng $x = 0$ và $y = z$ trong $\mathbb{C}P^2$ gặp nhau. Có phải luôn có một đường thẳng phức qua ba điểm cho trước không?
2. Các $J$-mặt cầu thuộc lớp $2A$ trong @prop:jhol-product-spheres là gì?
3. Thay hình xuyến $T$ bằng một đa tạp symplectic đóng liên thông $N$ với một cấu trúc tương thích $J_N$. Chứng minh của @prop:jhol-product-spheres có còn dùng được không?
:::
