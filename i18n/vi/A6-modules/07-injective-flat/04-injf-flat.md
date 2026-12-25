---
title: Môđun phẳng
source: content/A6-modules/07-injective-flat/04-injf-flat.md
source_hash: "9350e71b"
translator: agent
reviewed_by: ""
---

## Phép lấy tích tensor bảo toàn các ánh xạ đơn ánh

Chương 5 đã lấy tích tensor của ánh xạ đơn ánh $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ với $\mathbb{Z}/2$ (@fig:tnsm-not-left-exact). Kết quả là phép nhân với $2$ trên $\mathbb{Z}/2$, tức là ánh xạ không, và nó không phải là đơn ánh. Khi lấy tích tensor với $\mathbb{Q}$, cùng ánh xạ đó trở thành phép nhân với $2$ trên $\mathbb{Q}$, một đơn ánh. Khi lấy tích tensor với $\mathbb{Z}^n$, nó trở thành phép nhân với $2$ trên $\mathbb{Z}^n$, cũng là một đơn ánh. @fig:injf-flat cho thấy hai trường hợp đầu.

::: definition def:injf-flat (Môđun phẳng)
Cho $R$ là một vành. Một $R$-môđun trái $N$ là một **môđun phẳng** nếu với mỗi ánh xạ tuyến tính đơn ánh $f: A \to B$ giữa các $R$-môđun phải, ánh xạ $f \otimes 1: A \otimes_R N \to B \otimes_R N$ là đơn ánh.
:::

::: lean def:injf-flat
:::

Theo @thm:tnsm-right-exact, $N$ phẳng khi và chỉ khi $- \otimes_R N$ biến mỗi dãy khớp ngắn thành một dãy khớp ngắn.

::: figure fig:injf-flat {fig=a6-injf-flat width=0.9}
Ánh xạ đơn ánh $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ sau khi lấy tích tensor. Hàng trên: với $\mathbb{Q}$, nó trở thành $\mathbb{Q} \xrightarrow{2} \mathbb{Q}$, và các điểm phân biệt vẫn phân biệt. Hàng dưới: với $\mathbb{Z}/2$, nó trở thành ánh xạ không $\mathbb{Z}/2 \to \mathbb{Z}/2$, ánh xạ này đưa $1 \otimes 1$ tới $2 \otimes 1 = 1 \otimes 2 = 0$.
:::

::: proposition prop:injf-projective-flat (Môđun xạ ảnh là phẳng)
Cho $R$ là một vành.

1. $R$-môđun trái $R$ là phẳng.
2. Một tổng trực tiếp $\bigoplus_j N_j$ các $R$-môđun trái là phẳng khi và chỉ khi mỗi $N_j$ phẳng.
3. Mỗi môđun tự do và mỗi môđun xạ ảnh đều phẳng.
:::

::: proof
1. Theo @prop:tnsm-unit, $A \otimes_R R \cong A$ qua $a \otimes r \mapsto ar$. Vì $f(a) r = f(ar)$, đẳng cấu này biến $f \otimes 1$ thành $f$.

2. Theo @prop:tnsm-direct-sums, $A \otimes \bigoplus_j N_j \cong \bigoplus_j (A \otimes N_j)$, và đẳng cấu này biến $f \otimes 1$ thành ánh xạ $(f \otimes 1_{N_j})_j$, ánh xạ tác động trên từng tọa độ. Một ánh xạ như vậy là đơn ánh khi và chỉ khi ánh xạ trên mỗi tọa độ là đơn ánh.

3. Một môđun tự do là một tổng trực tiếp các bản sao của $R$, và một môđun xạ ảnh là một hạng tử trực tiếp của một môđun tự do (@thm:proj-equivalent). Áp dụng 1 và 2.
:::

::: lean prop:injf-projective-flat
:::

## Môđun phẳng trên một miền iđêan chính

Cho $R$ là một miền nguyên, $N$ là một $R$-môđun, và $rn = 0$ với $r \neq 0$ và $n \neq 0$. Phép nhân với $r$ là đơn ánh trên $R$. Khi lấy tích tensor với $N$, nó trở thành phép nhân với $r$ trên $N$, phép nhân này triệt tiêu $n$. Vậy một môđun phẳng trên một miền nguyên không có xoắn. Điều này giải thích trường hợp $\mathbb{Z}/2$. Để chỉ ra rằng $\mathbb{Q}$ phẳng, ta quy về các môđun con hữu hạn sinh.

::: lemma lem:injf-finite (Tính phẳng từ các mảnh hữu hạn sinh) {lean="none: chứng minh cần sự kiện mỗi phần tử của một tích tensor đến từ một môđun con hữu hạn sinh, một bổ đề về tính phẳng mà Mathlib không có ở dạng này"}
Cho $N$ là một $R$-môđun trái sao cho mỗi môđun con hữu hạn sinh của $N$ nằm trong một môđun con phẳng của $N$. Khi đó $N$ phẳng.
:::

::: proof
Cho $f: A \to B$ là đơn ánh, và cho $u = \sum_i a_i \otimes n_i$ trong $A \otimes N$ với $(f \otimes 1)(u) = 0$. Viết $B \otimes N = F/K$ như trong @def:tnsm-tensor-product. Khi đó $\sum_i [f(a_i), n_i] \in K$, nên nó là một tổ hợp nguyên hữu hạn của các phần tử sinh @eq:tnsm-relations. Các phần tử sinh này chỉ liên quan tới hữu hạn phần tử của $N$. Cho $N'$ là một môđun con phẳng của $N$ chứa chúng và các $n_i$. Cùng các phần tử sinh đó nằm trong nhóm con $K'$ ứng với $B \otimes N'$. Vậy $\sum_i f(a_i) \otimes n_i = 0$ trong $B \otimes N'$. Vì $N'$ phẳng, $u' = \sum_i a_i \otimes n_i$ bằng $0$ trong $A \otimes N'$. Ánh xạ $A \otimes N' \to A \otimes N$ cảm sinh từ phép bao hàm đưa $u'$ tới $u$, nên $u = 0$.
:::

::: theorem thm:injf-flat-torsion-free (Phẳng nghĩa là không xoắn)
Cho $R$ là một miền nguyên và $N$ là một $R$-môđun.

1. Nếu $N$ phẳng, thì $N$ không có phần tử xoắn nào ngoài $0$.
2. Nếu $R$ là một miền iđêan chính và $N$ không có phần tử xoắn nào ngoài $0$, thì $N$ phẳng.
:::

::: proof
Phần 1 là lập luận ở trên. Với phần 2, cho $N_0$ là một môđun con hữu hạn sinh của $N$. Nó hữu hạn sinh và không có xoắn, nên nó tự do theo @cor:snf-torsion-free và phẳng theo @prop:injf-projective-flat. Theo @lem:injf-finite, với $N' = N_0$, $N$ phẳng.
:::

::: lean thm:injf-flat-torsion-free
:::

::: proposition prop:injf-q-not-projective (Nhóm các số hữu tỉ phẳng nhưng không xạ ảnh)
Trên $\mathbb{Z}$, nhóm $\mathbb{Q}$ phẳng và nội xạ, nhưng nó không xạ ảnh.
:::

::: proof
$\mathbb{Q}$ không có xoắn, nên nó phẳng theo @thm:injf-flat-torsion-free, và nó chia được, nên nó nội xạ (@ex:injf-divisible-groups). Giả sử $\mathbb{Q}$ xạ ảnh. Theo @thm:proj-equivalent, nó là một hạng tử trực tiếp của một nhóm tự do $F$ với một cơ sở $(e_k)$. Có một hàm tọa độ $F \to \mathbb{Z}$ khác không trên $\mathbb{Q}$, và hàm này cho một đồng cấu khác không $\mathbb{Q} \to \mathbb{Z}$. Nhưng $\operatorname{Hom}(\mathbb{Q}, \mathbb{Z}) = 0$ (@ex:injf-first).
:::

::: lean prop:injf-q-not-projective
:::

@exr:proj-q-not-projective đã cho một chứng minh thứ hai. Theo @thm:injf-flat-torsion-free, nhóm $\mathbb{Z}^{\mathbb{N}}$ các dãy số nguyên cũng phẳng. Nó không tự do (@thm:pidm-baer-specker), nên cũng không xạ ảnh (@sec:injf-table).

## Tiêu chuẩn môđun đặc trưng

Môđun phẳng và môđun nội xạ gắn với nhau qua các đặc trưng. Với một vành giao hoán $R$ và một $R$-môđun $N$, môđun đặc trưng $N^+$ là một $R$-môđun với $(r\varphi)(n) = \varphi(rn)$.

::: proposition prop:injf-lambek (Tiêu chuẩn môđun đặc trưng)
Cho $R$ là một vành giao hoán và $N$ là một $R$-môđun. Khi đó $N$ phẳng khi và chỉ khi $N^+$ là một $R$-môđun nội xạ.
:::

::: proof
Cho $f: A \to B$ là đơn ánh. Vì $R$ giao hoán, $a \otimes n \mapsto n \otimes a$ là một đẳng cấu $A \otimes N \cong N \otimes A$, theo @thm:tnsm-universal áp dụng theo cả hai chiều, và nó biến $f \otimes 1$ thành $1 \otimes f$. Áp dụng @thm:hadj-adjunction với $S = \mathbb{Z}$, song môđun $N$ và $P = \mathbb{Q}/\mathbb{Z}$:
$$ (N \otimes_R A)^+ = \operatorname{Hom}_{\mathbb{Z}}(N \otimes_R A, \mathbb{Q}/\mathbb{Z}) \cong \operatorname{Hom}_R(A, N^+) . $$
Theo phần 3 của định lý đó, các đẳng cấu này biến $(1 \otimes f)^+$ thành $f^*: \operatorname{Hom}_R(B, N^+) \to \operatorname{Hom}_R(A, N^+)$. Theo phần 2 của @prop:injf-character, $1 \otimes f$ là đơn ánh khi và chỉ khi $(1 \otimes f)^+$ là toàn ánh, tức là khi $f^*$ là toàn ánh. Vậy $1 \otimes f$ là đơn ánh với mọi đơn ánh $f$ khi và chỉ khi mọi $f^*$ là toàn ánh, tức là khi $N^+$ nội xạ.
:::

::: lean prop:injf-lambek
:::

Với $N = \mathbb{Z}$, $N^+ = \mathbb{Q}/\mathbb{Z}$ nội xạ, và $\mathbb{Z}$ phẳng. Với $N = \mathbb{Z}/n$, $N^+ \cong \mathbb{Z}/n$ không nội xạ, và $\mathbb{Z}/n$ không phẳng. Với $N = \mathbb{Q}$, tiêu chuẩn này nói rằng $\mathbb{Q}^+ = \operatorname{Hom}(\mathbb{Q}, \mathbb{Q}/\mathbb{Z})$ chia được. Điều này cũng dễ kiểm tra trực tiếp: với $\varphi \in \mathbb{Q}^+$ và $n \geq 1$, ánh xạ $\psi(x) = \varphi(x/n)$ thỏa mãn $n\psi = \varphi$. Với một vành không giao hoán, cùng chứng minh đó chỉ ra rằng một môđun trái $N$ phẳng khi và chỉ khi môđun phải $N^+$ nội xạ [@lambek1964].

::: check chk:injf-flat
1. Tìm một ánh xạ đơn ánh $f$ giữa các nhóm abel sao cho $f \otimes 1$ không là đơn ánh đối với $- \otimes (\mathbb{Z} \oplus \mathbb{Z}/3)$.
2. Trong các nhóm $\mathbb{Z}[1/2]$, $\mathbb{Q}/\mathbb{Z}$ và $\mathbb{Z}^3 \oplus \mathbb{Q}$, nhóm nào phẳng trên $\mathbb{Z}$?
3. Trên $R = \mathbb{Z}/4$, lấy tích tensor của ánh xạ đơn ánh $\mathbb{Z}/2 \to \mathbb{Z}/4$, $1 \mapsto 2$, với $\mathbb{Z}/2$. $\mathbb{Z}/2$ có phải là một $\mathbb{Z}/4$-môđun phẳng không?
:::
