---
title: "Phân thớ Hopf"
source: content/F11-homotopy-type-theory/09-covering-types-hopf-fibration/08-hfib-hopf.md
source_hash: "53090fce"
translator: agent
reviewed_by: ""
---

Bây giờ ta áp dụng phép dựng Hopf cho đường tròn. Đường tròn là một H-không gian $0$-liên thông theo @prop:hfib-circle-h-space, và $S^2 \equiv \Sigma S^1$ theo @def:hits-spheres. Vậy ta được một họ đường tròn trên mặt cầu $2$ chiều, và không gian toàn phần của nó là $S^1 * S^1 \simeq S^3$. Khi đó dãy khớp dài tính $\pi_2(S^2)$.

Ta cố định các dữ liệu sau cho cả mục. Gọi $\mu$ là phép nhân của @prop:hfib-circle-h-space, và gọi $H : S^2 \to \mathcal{U}_0$ là họ của @thm:hfib-hopf-construction cho $(S^1, \mathrm{base}, \mu)$. Đặt $E := \sum_{x : S^2} H(x)$, với điểm gốc $(\mathrm{N}, \mathrm{base})$, và đặt $p := \mathrm{pr}_1 : E \to S^2$, bảo toàn điểm gốc nhờ $\mathrm{refl}$. Họ $H$, hay ánh xạ $p$, là **phân thớ Hopf của các kiểu**. Gọi $\varphi$ và $\psi$ là các ánh xạ của @prop:eqvt-fibre-projection giữa $\mathrm{fib}_p(\mathrm{N})$ và $H(\mathrm{N}) \equiv S^1$, và gọi $\delta$ là ánh xạ của @sec:hfib-fibres cho $p$.

::: theorem thm:hfib-hopf (Phân thớ Hopf) {lean="none: Lean has no higher inductive types, and univalence is false in Lean, so this family of types has no counterpart there"}
Với các dữ liệu này:

1. Ánh xạ $\psi : S^1 \to \mathrm{fib}_p(\mathrm{N})$ là một ánh xạ bảo toàn điểm gốc nhờ $\mathrm{refl}$, và là một tương đương. Vậy $S^1 \to E \to S^2$ là một dãy thớ với ánh xạ thứ nhất là $u \mapsto (\mathrm{N}, u)$.
2. Có một tương đương $g : E \simeq S^3$, và $E$ là $2$-liên thông.
3. Ánh xạ $d := \varphi \circ \delta : \Omega(S^2, \mathrm{N}) \to S^1$ đưa $q$ tới $\mathrm{transport}^H(\mathrm{refl} \bullet q, \mathrm{base})$. Ánh xạ nối $\partial_1 : \pi_2(S^2) \to \pi_1(\mathrm{fib}_p(\mathrm{N}))$ và đồng cấu
$$ \pi_1(d) = \pi_1(\varphi) \circ \partial_1 : \pi_2(S^2) \to \pi_1(S^1) $$
là các đẳng cấu nhóm. Ánh xạ nghịch đảo $\partial_1^{-1} \circ \pi_1(\psi) : \pi_1(S^1) \to \pi_2(S^2)$ cũng là một đẳng cấu nhóm.

Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_0$ và $\mathcal{U}_1$, và tính ngoại diên của hàm.
:::

::: proof
Phần 1. Điểm gốc của $\mathrm{fib}_p(\mathrm{N})$ là $((\mathrm{N}, \mathrm{base}), \mathrm{refl})$, và $\psi(\mathrm{base}) \equiv ((\mathrm{N}, \mathrm{base}), \mathrm{refl})$. Vậy $\psi$ bảo toàn điểm gốc nhờ $\mathrm{refl}$. Nó là một tương đương theo @prop:eqvt-fibre-projection, và $\mathrm{pr}_1(\psi(u)) \equiv (\mathrm{N}, u)$.

Phần 2. Đường tròn là $0$-liên thông theo @cor:trnc-spheres. Vậy các phép tịnh tiến của nó là tương đương, và phần 2 của @thm:hfib-hopf-construction cho $E \simeq S^1 * S^1$. @cor:hits-join-circles cho $S^1 * S^1 \simeq S^3$, và $g$ là hợp thành. Theo @thm:trnc-join-connectivity với $n = m = 0$, phép nối $S^1 * S^1$ là $2$-liên thông. Một tương đương $E \simeq S^1 * S^1$ cho một tương đương $\lVert E \rVert_2 \simeq \lVert S^1 * S^1 \rVert_2$ theo @lem:trnc-functor, nên $\lVert E \rVert_2$ cũng co rút được.

Phần 3. Theo định nghĩa, $\delta(q) \equiv ((\mathrm{N}, \mathrm{base}), \mathrm{refl} \bullet q)$, và $\varphi$ vận chuyển thành phần thứ hai của cặp $(\mathrm{N}, \mathrm{base})$ dọc theo đường đó, nên $d(q) \equiv \mathrm{transport}^H(\mathrm{refl} \bullet q, \mathrm{base})$. Vì $\varphi(\psi(u)) \equiv u$, ánh xạ $\varphi$ bảo toàn điểm gốc nhờ $\mathrm{refl}$, và nó là một tương đương. Xét đoạn
$$ \pi_2(E) \to \pi_2(S^2) \xrightarrow{\ \partial_1\ } \pi_1(\mathrm{fib}_p(\mathrm{N})) \to \pi_1(E) $$
của dãy trong @thm:hfib-long-exact cho $p$. Các nhóm $\pi_2(E)$ và $\pi_1(E)$ tầm thường theo phần 2 của định lý và phần 2 của @prop:scir-vanishing. Vậy hạt nhân của $\partial_1$ tầm thường, và một đồng cấu có hạt nhân tầm thường là đơn ánh. Ảnh của $\partial_1$ là hạt nhân của một ánh xạ vào một nhóm tầm thường, nên nó là toàn bộ $\pi_1(\mathrm{fib}_p(\mathrm{N}))$. Vậy $\partial_1$ là một đẳng cấu. Ánh xạ $\pi_1(\varphi)$ là một song ánh vì $\varphi$ là một tương đương bảo toàn điểm gốc, và là một đồng cấu theo phần 5 của @prop:scir-groups. Cũng phần đó cho $\pi_1(\varphi \circ \delta) = \pi_1(\varphi) \circ \pi_1(\delta)$, và $\pi_1(\delta) \equiv \partial_1$. Cuối cùng, $\pi_1(\psi)$ là nghịch đảo của $\pi_1(\varphi)$, vì $\varphi \circ \psi \equiv \mathrm{id}$.
:::

Kết hợp với phần 2 của @cor:scir-circle-groups, hợp thành của $\pi_1(d)$ và ánh xạ $\lvert r \rvert_0 \mapsto \mathrm{encode}(\mathrm{base}, r)$ là một đẳng cấu $\pi_2(S^2) \cong \mathbb{Z}$. Nói bằng lời, một $2$-vòng $q$ tại $\mathrm{N}$ là một vòng gồm các vòng. Phép vận chuyển trong $H$ dọc theo mỗi vòng của họ di chuyển điểm $\mathrm{base}$ của thớ, và các điểm này tạo thành một vòng trong $S^1$. Số vòng quấn của nó là số nguyên ứng với $q$.

::: corollary cor:hfib-sphere-groups (Các nhóm của mặt cầu 2 chiều) {lean="none: Lean has no higher inductive types, and univalence is false in Lean, so homotopy groups of types have no counterpart there"}

1. Có một đẳng cấu nhóm $\pi_2(S^2, \mathrm{N}) \cong \mathbb{Z}$.
2. Với mỗi $k \ge 3$ có một đẳng cấu nhóm $\pi_k(S^2, \mathrm{N}) \cong \pi_k(S^3, \mathrm{N})$.

Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_0$ và $\mathcal{U}_1$, và tính ngoại diên của hàm.
:::

::: proof
Phần 1 là hợp thành ở trên.

Phần 2 có ba bước. Cho $k \ge 3$. Bước 1 (tính khớp). Xét đoạn
$$ \pi_k(\mathrm{fib}_p(\mathrm{N})) \to \pi_k(E) \xrightarrow{\ \pi_k(p)\ } \pi_k(S^2) \xrightarrow{\ \partial_{k-1}\ } \pi_{k-1}(\mathrm{fib}_p(\mathrm{N})) $$
của dãy cho $p$. Theo phần 1 của định lý, $\pi_j(\mathrm{fib}_p(\mathrm{N})) \cong \pi_j(S^1)$, và nhóm này tầm thường với $j \ge 2$ theo phần 3 của @cor:scir-circle-groups. Ở đây $j = k$ và $j = k - 1$ đều ít nhất là $2$. Vậy $\pi_k(p)$ có hạt nhân tầm thường và có ảnh là toàn bộ $\pi_k(S^2)$, nên nó là một đẳng cấu $\pi_k(E) \cong \pi_k(S^2)$.

Bước 2 (tương đương $g$). Lấy $s := g(\mathrm{N}, \mathrm{base})$ làm điểm gốc của $S^3$. Khi đó $g$ là một tương đương bảo toàn điểm gốc nhờ $\mathrm{refl}$, nên $\pi_k(g)$ là một đẳng cấu $\pi_k(E) \cong \pi_k(S^3, s)$.

Bước 3 (chuyển điểm gốc). Với $x : S^3$, đặt $T(x) := \pi_k(S^3, x)$. Phép vận chuyển trong $T$ dọc theo một đường $s = x$ là một song ánh, và là một đồng cấu nhờ quy nạp đường. Vậy ta có một ánh xạ $\tau$ từ $s = \mathrm{N}$ tới kiểu $I$ của các đẳng cấu $T(s) \cong T(\mathrm{N})$. Kiểu $I$ là một tập hợp: nó là một kiểu con của kiểu các hàm giữa hai tập hợp, và điều kiện là một mệnh đề (@thm:ntyp-closure). Vậy $\tau$ được phân tích qua $\lVert s = \mathrm{N} \rVert_0$ theo @prop:trnc-universal. Kiểu này co rút được: @thm:trnc-paths cho $\lVert s = \mathrm{N} \rVert_0 \simeq (\lvert s \rvert_1 = \lvert \mathrm{N} \rvert_1)$, và $\lVert S^3 \rVert_1$ co rút được vì $S^3$ là $2$-liên thông (@cor:trnc-spheres, @lem:trnc-connected-lower). Giá trị của ánh xạ đã phân tích tại tâm là một đẳng cấu $T(s) \cong T(\mathrm{N})$. Hợp thành của ba bước là phần 2.
:::

Bước 3 cho một đẳng cấu đã chọn, không chỉ cho biết rằng tồn tại thuần túy một đẳng cấu. Điều này quan trọng khi các chương sau tính toán với nó. Với $k = 3$, phần 2 đưa $\pi_3(S^2)$ về $\pi_3(S^3)$, và @sec:hfib-classical sẽ trở lại nhóm này.

::: check chk:hfib-hopf

1. Đoạn nào của dãy khớp dài chỉ ra rằng $\partial_1$ là toàn ánh?
2. Vì sao chứng minh phần 2 của hệ quả cần $k \ge 3$?
3. Trong bước 3, vì sao chỉ biết rằng tồn tại thuần túy một đường $s = \mathrm{N}$ thì chưa đủ?
:::
