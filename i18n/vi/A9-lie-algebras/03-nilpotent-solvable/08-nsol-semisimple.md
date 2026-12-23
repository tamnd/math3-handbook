---
title: "Căn và các đại số nửa đơn"
source: content/A9-lie-algebras/03-nilpotent-solvable/08-nsol-semisimple.md
source_hash: "8776e984"
translator: agent
reviewed_by: ""
---

Trong mục này $k$ là một trường bất kỳ, cho đến các ví dụ cuối, được xét trên $\mathbb{C}$.

::: definition def:nsol-semisimple (Đại số Lie nửa đơn)
Một đại số Lie hữu hạn chiều $L$ là một **đại số Lie nửa đơn** khi $L \ne 0$ và $\operatorname{Rad} L = 0$.
:::

::: lean def:nsol-semisimple
:::

::: example ex:nsol-semisimple-examples (Nửa đơn hay không)
1. Cho $L$ đơn, như ở Chương 1: $L$ không abel, và các iđêan duy nhất của nó là $0$ và $L$. Khi đó $[L, L]$ là một iđêan khác không, nên $[L, L] = L$ và $L^{(i)} = L$ với mọi $i$. Vậy $L$ không giải được, và $\operatorname{Rad} L$ là $0$. Do đó mỗi đại số Lie đơn đều nửa đơn. Nói riêng $\mathfrak{sl}_2$ nửa đơn khi $k$ có đặc số khác $2$.
2. Một đại số giải được $L \ne 0$, như $\mathfrak{b}_n$ hoặc $\mathfrak{n}_n$, có $\operatorname{Rad} L = L$, nên nó không nửa đơn.
3. Các ma trận vô hướng $kI$ tạo thành một iđêan abel của $\mathfrak{gl}_n$, nên $\mathfrak{gl}_n$ không nửa đơn.
:::

::: pitfall
Giả thiết về đặc số ở mục 1 là cần thiết. Nếu $k$ có đặc số $2$, thì $[h, e] = 2e = 0$ và $[h, f] = -2f = 0$ trong $\mathfrak{sl}_2$, và $[e, f] = h$. Vậy $h$ nằm trong tâm, và $\mathfrak{sl}_2$ là đại số Heisenberg. Nó lũy linh, và $\operatorname{Rad} \mathfrak{sl}_2 = \mathfrak{sl}_2$.
:::

::: proposition prop:nsol-quotient-semisimple (Thương theo căn) {lean="none: Mathlib has the radical but does not state that the quotient by it is semisimple"}
Cho $L$ là một đại số Lie hữu hạn chiều không giải được. Khi đó $L/\operatorname{Rad} L$ nửa đơn.
:::

::: proof
Viết $R = \operatorname{Rad} L$. Vì $L$ không giải được, $R \ne L$, nên $L/R \ne 0$. Cho $\bar{J}$ là một iđêan giải được của $L/R$. Theo tương ứng giữa các iđêan ở Chương 1, $\bar{J} = J/R$ với một iđêan $J$ của $L$ chứa $R$. Cả $R$ và $J/R$ đều giải được, nên $J$ giải được theo phần 3 của @prop:nsol-solvable-closed. Vậy $J \subseteq R$, và $\bar{J} = 0$.
:::

::: proposition prop:nsol-no-abelian (Không có iđêan abel)
Cho $L \ne 0$ là một đại số Lie hữu hạn chiều. Khi đó $L$ nửa đơn khi và chỉ khi $L$ không có iđêan abel khác không.
:::

::: proof
Một iđêan abel thì giải được, nên nó nằm trong $\operatorname{Rad} L$. Do đó nếu $L$ nửa đơn, mọi iđêan abel là $0$. Ngược lại, giả sử $R = \operatorname{Rad} L \ne 0$. Vì $R$ giải được, có một số hạng $R^{(m)}$ của dãy dẫn xuất khác $0$ trong khi $R^{(m+1)} = 0$. Mỗi $R^{(i)}$ là một iđêan của $L$, bằng quy nạp theo $i$, vì $[I, J]$ là một iđêan của $L$ khi $I$ và $J$ là các iđêan (@sec:nsol-solvable). Vậy $R^{(m)}$ là một iđêan khác không của $L$, và $[R^{(m)}, R^{(m)}] = R^{(m+1)} = 0$ chỉ ra rằng nó là abel.
:::

::: lean prop:nsol-no-abelian
:::

@exr:nsol-no-abelian thay các iđêan abel bằng các iđêan lũy linh.

::: example ex:nsol-radical-gl2 (Căn của đại số tuyến tính tổng quát)
Cho $k = \mathbb{C}$. Định nghĩa $\pi \colon \mathfrak{gl}_2 \to \mathfrak{sl}_2$ bởi

$$
\pi(x) = x - \frac{\operatorname{tr} x}{2} I.
$$

Nó tuyến tính và là toàn ánh, với hạt nhân $\mathbb{C}I$. Nó bảo toàn móc, vì $I$ nằm trong tâm: $[\pi(x), \pi(y)] = [x, y]$, và $[x, y]$ có vết $0$, nên $\pi([x, y]) = [x, y]$. Vậy $\mathfrak{gl}_2/\mathbb{C}I \cong \mathfrak{sl}_2$. Giờ $\pi(\operatorname{Rad} \mathfrak{gl}_2)$ là một iđêan giải được của $\mathfrak{sl}_2$, theo @prop:nsol-solvable-closed, nên nó là $0$. Do đó $\operatorname{Rad} \mathfrak{gl}_2 \subseteq \mathbb{C}I$. Đường thẳng $\mathbb{C}I$ là một iđêan abel, nên $\operatorname{Rad} \mathfrak{gl}_2 = \mathbb{C}I$ (@fig:nsol-radical). Ở đây $\mathfrak{gl}_2 = \mathfrak{sl}_2 \oplus \mathbb{C}I$ như các không gian vectơ, và $\mathfrak{sl}_2$ là một đại số con được chuyển lên toàn bộ thương.
:::

::: figure fig:nsol-radical {fig=a9-nsol-radical width=0.9}
Đại số $\mathfrak{gl}_2$ vẽ thành một hộp có số chiều $4$, cắt thành căn $\mathbb{C}I$ có số chiều $1$ và đại số con $\mathfrak{sl}_2$ có số chiều $3$. Một mũi tên ghi $\pi$ chuyển $\mathfrak{gl}_2$ lên $\mathfrak{sl}_2$ và gửi $\mathbb{C}I$ đến $0$.
:::

Sự tách của $\mathfrak{gl}_2$ là một trường hợp của một định lý tổng quát của Levi. Cho $L$ là một đại số Lie hữu hạn chiều trên một trường đặc số $0$. Khi đó định lý Levi nói rằng $L$ có một đại số con $S$ với $L = S \oplus \operatorname{Rad} L$ như các không gian vectơ. Một $S$ như thế được chuyển lên $L/\operatorname{Rad} L$ với hạt nhân $S \cap \operatorname{Rad} L = 0$, nên $S$ đẳng cấu với $L/\operatorname{Rad} L$. Theo @prop:nsol-quotient-semisimple, $S$ là $0$ hoặc nửa đơn. Ta phát biểu định lý này không chứng minh. Một chứng minh có trong [@jacobson1962]. Chương 5 trở lại với nó cùng định lý Weyl về tính hoàn toàn khả quy.

Đại số con $S$ không nhất thiết giao hoán với $\operatorname{Rad} L$, như ví dụ tiếp theo chỉ ra. Vậy $L$ không nhất thiết là tổng trực tiếp của $S$ và $\operatorname{Rad} L$ như các đại số Lie.

::: example ex:nsol-levi-affine (Một sự tách Levi không phải là một tích)
Trong $\mathfrak{gl}_3$ trên $\mathbb{C}$, cho $L$ là tập các ma trận có một khối $a \in \mathfrak{sl}_2$ ở góc trên bên trái. Các phần tử ở cột $3$ phía trên đường chéo là tự do, và mọi phần tử khác là $0$. Gọi $V$ là không gian sinh bởi $E_{13}$ và $E_{23}$, và gọi $S$ là bản sao của $\mathfrak{sl}_2$ trong khối. Với $a \in S$, móc $[a, E_{i3}]$ là cột $a e_i$ đặt ở cột $3$, và $[E_{13}, E_{23}] = 0$. Vậy $V$ là một iđêan abel, và $L/V \cong \mathfrak{sl}_2$. Như trong @ex:nsol-radical-gl2, $\operatorname{Rad} L = V$, và $L = S \oplus V$. Nhưng $[E_{11} - E_{22}, E_{13}] = E_{13}$, nên $S$ tác động lên $V$ như lên môđun tự nhiên $\mathbb{C}^2$, và $[S, V] = V$.
:::

::: check chk:nsol-semisimple
1. Đại số $L_\mu$ của @prop:nsol-dim-three có nửa đơn không? Cho biết căn của nó.
2. Cho $L = \mathfrak{sl}_2 \oplus \mathbb{C}z$ với $z$ nằm trong tâm. Tìm $\operatorname{Rad} L$.
3. Chỉ ra rằng một $L$ nửa đơn có $Z(L) = 0$.
:::
