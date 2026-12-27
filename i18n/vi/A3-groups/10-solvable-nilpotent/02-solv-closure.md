---
title: Nhóm con, nhóm thương và mở rộng
source: content/A3-groups/10-solvable-nilpotent/02-solv-closure.md
source_hash: "f0e84f79"
translator: agent
reviewed_by: ""
---

Nhóm $S_4$ giải được, và mỗi nhóm con của nó cũng vậy: $D_4$ có dãy dẫn xuất $8, 2, 1$, và $A_4$ có $12, 4, 1$. Nhóm thương $S_4/V \cong S_3$ của nó cũng giải được. Theo chiều ngược lại, $S_4$ được xây từ nhóm con chuẩn tắc giải được $A_4$ và nhóm thương giải được $S_4/A_4 \cong \mathbb{Z}/2$. Mục này chỉ ra rằng tính giải được luôn truyền xuống các nhóm con và các nhóm thương, và truyền lên từ một nhóm con chuẩn tắc và nhóm thương của nó tới toàn bộ nhóm.

## Định lý về tính đóng

::: theorem thm:solv-closure (Các tính chất đóng)
Cho $G$ là một nhóm, $H$ là một nhóm con của $G$ và $N$ là một nhóm con chuẩn tắc của $G$.

1. Nếu $G$ giải được, thì $H$ giải được.
2. Nếu $G$ giải được, thì $G/N$ giải được.
3. Nếu $N$ và $G/N$ giải được, thì $G$ giải được.
:::

::: proof
Ta dùng @prop:solv-derived-criterion trong mỗi phần.

1. Mỗi hoán tử của hai phần tử của $H$ là một hoán tử trong $G$, nên $H' \subseteq G'$. Bằng quy nạp theo $i$, $H^{(i)} \subseteq G^{(i)}$: nếu $H^{(i)} \subseteq G^{(i)}$, thì $H^{(i+1)} = (H^{(i)})' \subseteq (G^{(i)})' = G^{(i+1)}$. Nếu $G^{(n)} = \{e\}$, thì $H^{(n)} = \{e\}$.
2. Cho $\pi \colon G \to G/N$ là ánh xạ thương. Nó biến hoán tử thành hoán tử, $\pi([a, b]) = [\pi(a), \pi(b)]$, và mọi hoán tử của $G/N$ đều có dạng này vì $\pi$ là toàn ánh. Vậy $\pi(G') = (G/N)'$. Bằng quy nạp, $\pi(G^{(i)}) = (G/N)^{(i)}$ với mọi $i$. Nếu $G^{(n)} = \{e\}$, thì $(G/N)^{(n)} = \pi(\{e\})$ là tầm thường.
3. Cho $(G/N)^{(m)}$ tầm thường và $N^{(k)} = \{e\}$. Như trong phần 2, $\pi(G^{(m)}) = (G/N)^{(m)}$ là tầm thường, nên $G^{(m)} \subseteq N$. Như trong phần 1, $G^{(m+k)} = (G^{(m)})^{(k)} \subseteq N^{(k)} = \{e\}$.
:::

::: lean thm:solv-closure
:::

Phần 3 nói rằng lớp các nhóm giải được đóng với phép mở rộng: nếu một nhóm được xây từ một nhóm con chuẩn tắc giải được và một nhóm thương giải được, thì nó giải được. Chứng minh cũng chặn độ dài dẫn xuất của $G$ bởi tổng các độ dài dẫn xuất của $N$ và $G/N$.

::: corollary cor:solv-product (Các tích)
Cho $H$ và $K$ là các nhóm. Tích trực tiếp $H \times K$ giải được khi và chỉ khi $H$ và $K$ giải được. Mọi tích nửa trực tiếp $N \rtimes_\varphi H$ của hai nhóm giải được $N$ và $H$ đều giải được.
:::

::: proof
Nhóm con $H \times \{e\}$ chuẩn tắc trong $H \times K$, nó đẳng cấu với $H$, và nhóm thương đẳng cấu với $K$. Nếu $H$ và $K$ giải được, thì $H \times K$ cũng vậy theo phần 3 của @thm:solv-closure. Nếu $H \times K$ giải được, thì các nhóm con $H \times \{e\}$ và $\{e\} \times K$ của nó giải được theo phần 1. Trong $N \rtimes_\varphi H$ các cặp $(n, e)$ tạo thành một nhóm con chuẩn tắc đẳng cấu với $N$, nhóm thương theo nó đẳng cấu với $H$, và phần 3 lại áp dụng được.
:::

::: lean cor:solv-product
:::

Vậy $S_4 \times D_5$ giải được, còn $S_5 \times \mathbb{Z}/2$ thì không, vì nó có nhóm con $S_5 \times \{0\}$. Một nhóm chứa $A_5$ không bao giờ giải được, vì $A_5$ không giải được.

## Các nhóm cấp nhỏ

Các định lý Sylow của Chương 5 thường tìm ra một nhóm con chuẩn tắc, và khi đó @thm:solv-closure làm nốt phần còn lại.

::: corollary cor:solv-pq (Cấp pq và p bình phương q)
Cho $p$ và $q$ là hai số nguyên tố phân biệt. Mọi nhóm cấp $pq$, và mọi nhóm cấp $p^2 q$, đều giải được.
:::

::: proof
Cho $|G| = pq$, và giả sử $p > q$. Theo định lý Sylow thứ ba (@thm:syl-third), số $n_p$ các $p$-nhóm con Sylow chia hết $q$ và thỏa $n_p \equiv 1 \pmod p$. Vì $q < p$, lựa chọn duy nhất là $n_p = 1$. Vậy $p$-nhóm con Sylow $P$ là chuẩn tắc (@cor:syl-normal-iff-unique). Nó có cấp $p$, và $G/P$ có cấp $q$. Cả hai đều cyclic, do đó giải được, và $G$ giải được theo phần 3 của @thm:solv-closure.

Cho $|G| = p^2 q$. Một nhóm cấp $p^2$ là abel (@cor:act-order-p-squared), và một nhóm cấp $p$ hay $q$ là cyclic. Vậy chỉ cần tìm một nhóm con Sylow chuẩn tắc $P$ hoặc $Q$, vì khi đó $G$ là một mở rộng của một nhóm abel bởi một nhóm abel.

Nếu $p > q$, thì $n_p$ chia hết $q$ và $n_p \equiv 1 \pmod p$, nên $n_p = 1$. Cho $p < q$. Khi đó $n_q$ chia hết $p^2$ và $n_q \equiv 1 \pmod q$, nên $n_q$ là $1$, $p$ hoặc $p^2$. Giá trị $p$ không thể xảy ra, vì $1 < p < q$. Nếu $n_q = 1$ thì ta xong. Giả sử $n_q = p^2$. Hai nhóm con phân biệt có cấp nguyên tố $q$ chỉ giao nhau tại $e$, nên $G$ có $p^2(q - 1)$ phần tử cấp $q$. Còn lại $p^2 q - p^2(q - 1) = p^2$ phần tử khác. Một $p$-nhóm con Sylow có $p^2$ phần tử, không phần tử nào có cấp $q$, nên nó gồm đúng $p^2$ phần tử này. Chỉ có một $p$-nhóm con Sylow, và nó chuẩn tắc.
:::

Trường hợp $n_q = p^2$ có xảy ra. Trong $A_4$, có cấp $12 = 2^2 \cdot 3$, có bốn 3-nhóm con Sylow, và tám chu trình độ dài 3 để lại bốn phần tử của $V$, 2-nhóm con Sylow chuẩn tắc.

Hệ quả này bao quát nhiều cấp nhỏ hơn 60: chẳng hạn 6, 10, 12, 14, 15, 18, 20, 21, 22, 28, 33, 44, 45, 50 và 52. Các nhóm có cấp là lũy thừa của số nguyên tố cũng giải được. Định lý Burnside của @sec:solv-outlook bao quát mọi cấp có hai thừa số nguyên tố, và khi đó dưới 60 chỉ còn lại các cấp $30$ và $42$; @exr:solv-below-sixty xử lý chúng. Cấp 60 là cấp đầu tiên có ba thừa số nguyên tố và có một nhóm đơn, $A_5$.

::: check chk:solv-closure
1. Hãy dùng @thm:solv-closure để chỉ ra rằng mọi nhóm con của $S_4$ đều giải được, mà không liệt kê các nhóm con.
2. Vì sao $S_n$ không giải được với $n \geq 5$, nếu chỉ dùng sự kiện $A_5$ không giải được?
3. Hãy chỉ ra rằng mọi nhóm cấp 75 đều giải được.
:::
