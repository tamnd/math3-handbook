---
title: Định lý Cayley
source: content/A3-groups/04-group-actions/04-act-cayley.md
source_hash: "ee3871fd"
translator: agent
reviewed_by: ""
---

Cho $S_3$ tác động lên chính nó bằng phép nhân bên trái. Mỗi phần tử $g$ di chuyển sáu phần tử $e, r, r^2, s, rs, r^2 s$ bởi $x \mapsto gx$, nên nó là một hoán vị của sáu chấm (@fig:act-regular-action). Phép quay $r$ di chuyển các chấm theo hai chu trình độ dài 3, và mỗi phép phản xạ di chuyển chúng theo ba chu trình độ dài 2. Các phần tử khác nhau cho các hoán vị khác nhau, nên $S_3$ là một nhóm các hoán vị của sáu điểm.

::: figure fig:act-regular-action {fig=a3-act-regular-action width=0.95}
$S_3$ tác động lên chính nó bằng phép nhân bên trái, với $r = (1\ 2\ 3)$ và $s = (1\ 2)$. Mỗi hình cho thấy hoán vị $x \mapsto gx$ của sáu phần tử ứng với một $g$. Chỉ có $e$ giữ cố định một chấm.
:::

## Mọi nhóm đều là một nhóm hoán vị

::: theorem thm:act-cayley (Định lý Cayley)
Mọi nhóm $G$ đều đẳng cấu với một nhóm con của nhóm đối xứng $S_G$. Nếu $G$ hữu hạn cấp $n$ thì nó đẳng cấu với một nhóm con của $S_n$.
:::

::: proof
Cho $G$ tác động lên chính nó bằng phép nhân bên trái. Theo @prop:act-action-hom, điều này cho một đồng cấu $\lambda : G \to S_G$ với $\lambda(g)(x) = gx$. Hạt nhân của nó là tập các $g$ với $gx = x$ với mọi $x$; lấy $x = e$ cho $g = e$. Vậy $\lambda$ là đơn ánh (@prop:hom-injective-kernel), và $G$ đẳng cấu với ảnh của nó, một nhóm con của $S_G$. Nếu $|G| = n$, hãy đánh số các phần tử của $G$ từ 1 tới $n$; điều này đồng nhất $S_G$ với $S_n$.
:::

::: lean thm:act-cayley
:::

::: example ex:act-cayley-examples (Các nhóm như các nhóm hoán vị)
1. Đánh số các phần tử của $\mathbb{Z}/4$ là $0 \mapsto 1$, $1 \mapsto 2$, $2 \mapsto 3$, $3 \mapsto 4$. Phép cộng 1 là hoán vị $(1\ 2\ 3\ 4)$, nên $\mathbb{Z}/4$ là nhóm con $\langle (1\ 2\ 3\ 4) \rangle$ của $S_4$.
2. Đánh số các phần tử $e, a, b, c$ của nhóm bốn Klein $V_4$ (@def:grp-klein-four) từ 1 tới 4. Khi đó $a$ tác động như $(1\ 2)(3\ 4)$, $b$ như $(1\ 3)(2\ 4)$ và $c$ như $(1\ 4)(2\ 3)$. Ba hoán vị này cùng với $e$ tạo thành nhóm con chuẩn tắc $V$ của $S_4$ ở @ex:hom-s4-mod-v.
3. $S_3$ là một nhóm con của $S_6$ theo @fig:act-regular-action, dù nó cũng là $S_3$ tác động lên 3 điểm. Định lý Cayley cho một phép nhúng nào đó, không phải phép nhúng nhỏ nhất.
:::

Định lý Cayley nói rằng các tiên đề của nhóm không làm mất gì cả: mọi nhóm, dù được cho theo cách nào, đều là một nhóm các hoán vị. Đó là lý do các chương trình cho nhóm hữu hạn thường làm việc với hoán vị, như các gói của cuốn sách này.

## Tác động lên các lớp kề

Phép nhân bên trái trên $G$ là bắc cầu với các nhóm con ổn định tầm thường. Tác động lên các lớp kề trái của một nhóm con $H$ cũng bắc cầu, với các nhóm con ổn định là các liên hợp của $H$ (@ex:act-orbit-examples, phần 6). Nếu $H$ có chỉ số $n$, nó cho một đồng cấu tới $S_n$ có thể nói lên nhiều điều về $G$.

::: proposition prop:act-coset-action (Tác động lên các lớp kề)
Cho $H$ là một nhóm con có chỉ số $n$ trong $G$. Tác động của $G$ lên $n$ lớp kề trái của $H$ cho một đồng cấu $\rho : G \to S_n$. Hạt nhân của nó là
$$ K = \bigcap_{a \in G} aHa^{-1} , $$
một nhóm con chuẩn tắc của $G$ nằm trong $H$, và $[G : K]$ chia hết $n!$.
:::

::: proof
Hạt nhân của một tác động là giao của các nhóm con ổn định, và nhóm con ổn định của $aH$ là $aHa^{-1}$. Lấy $a = e$ cho thấy $K \subseteq H$. Hạt nhân của một đồng cấu là chuẩn tắc (@prop:hom-kernel-normal). Theo định lý đẳng cấu thứ nhất, $G/K$ đẳng cấu với một nhóm con của $S_n$, nên $[G : K]$ chia hết $|S_n| = n!$ theo định lý Lagrange.
:::

::: lean prop:act-coset-action
:::

Với $n = 2$, điều này cho $[G : K] \leq 2 = [G : H]$, nên $K = H$ và $H$ chuẩn tắc, như @prop:hom-index-two nói. Lập luận tương tự đúng với số nguyên tố nhỏ nhất chia hết cấp của nhóm.

::: corollary cor:act-smallest-prime-index (Chỉ số là số nguyên tố nhỏ nhất)
Cho $G$ là một nhóm hữu hạn và $p$ là số nguyên tố nhỏ nhất chia hết $|G|$. Mọi nhóm con có chỉ số $p$ trong $G$ đều chuẩn tắc.
:::

::: lean cor:act-smallest-prime-index
:::

Chứng minh là @exr:act-smallest-prime-proof: hãy so sánh các số nguyên tố chia hết $[H : K]$ với các số nguyên tố chia hết $(p - 1)!$. Điều kiện về $p$ là cần thiết. Trong $S_4$, nhóm con $D_4$ gồm các phép đối xứng của một hình vuông có chỉ số 3, nhưng nó không chuẩn tắc. $S_4$ có ba nhóm con như vậy, mỗi nhóm con ứng với một cách ghép bốn đỉnh thành hai đường chéo. Ở đây số nguyên tố nhỏ nhất chia hết 24 là 2, không phải 3.

::: example ex:act-order-15 (Một nhóm con có chỉ số 3)
Cho $G$ có cấp 15 và cho $H$ là một nhóm con cấp 5, tức là có chỉ số 3. Số nguyên tố nhỏ nhất chia hết 15 là 3, nên $H$ chuẩn tắc. Chương 5 chứng minh rằng một $H$ như vậy tồn tại, và Chương 12 chứng minh rằng mọi nhóm cấp 15 đều là nhóm cyclic.
:::

::: check chk:act-cayley
1. Hãy viết phần tử 2 của $\mathbb{Z}/4$ thành một hoán vị của $\{1, 2, 3, 4\}$, với cách đánh số ở @ex:act-cayley-examples.
2. Cho $H = \langle (1\ 2) \rangle$ trong $S_3$. Hãy tìm hạt nhân của tác động của $S_3$ lên ba lớp kề trái của $H$.
3. Tại sao một nhóm con có chỉ số 2 trong một nhóm cấp 10 là chuẩn tắc? Một nhóm con có chỉ số 5 trong một nhóm cấp 10 có luôn chuẩn tắc không?
:::
