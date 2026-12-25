---
title: Tính khớp trái
source: content/A6-modules/06-hom-adjunction/02-hadj-left-exact.md
source_hash: "66ca509d"
translator: agent
reviewed_by: ""
---

## Một ví dụ theo hai cách

Áp dụng $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/2, -)$ cho dãy khớp $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \xrightarrow{\pi} \mathbb{Z}/2 \to 0$ của @ex:exsq-two. Theo @prop:hadj-cyclic-hom, $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) = 0$ và $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/2) \cong \mathbb{Z}/2$. Dãy mới là
$$ 0 \to 0 \to 0 \to \mathbb{Z}/2 \to 0 , $$
dãy này khớp trừ tại $\mathbb{Z}/2$: ánh xạ đồng nhất của $\mathbb{Z}/2$ không phân tích qua $\pi$.

Bây giờ áp dụng $\operatorname{Hom}_{\mathbb{Z}}(-, \mathbb{Z})$. Các mũi tên đổi chiều, và $\operatorname{Hom}(\mathbb{Z}, \mathbb{Z}) \cong \mathbb{Z}$ qua $h \mapsto h(1)$. Ánh xạ $2^*$ gửi $h$ đến $h \circ 2 = 2h$, nên dãy mới là
$$ 0 \to \operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) = 0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to 0 , $$
dãy này khớp trừ tại $\mathbb{Z}$ cuối cùng. @fig:hadj-left-exact cho thấy cả hai kết quả. Trong mỗi trường hợp, tính khớp còn đúng ở hai vị trí đầu và không còn đúng ở vị trí thứ ba.

::: figure fig:hadj-left-exact {fig=a6-hadj-left-exact width=0.95}
Dãy $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ sau hai phép toán. Trên: sau $\operatorname{Hom}(\mathbb{Z}/2, -)$, các nhóm là $0$, $0$ và $\mathbb{Z}/2$, và ánh xạ cuối vào $\mathbb{Z}/2$ không toàn ánh. Dưới: sau $\operatorname{Hom}(-, \mathbb{Z})$, các mũi tên đổi chiều, các nhóm là $0$, $\mathbb{Z}$ và $\mathbb{Z}$, và phép nhân với $2$ bỏ sót các số lẻ. Các vị trí mà tính khớp không còn đúng được đánh dấu.
:::

::: theorem thm:hadj-left-exact (Hom là khớp trái)
Cho $M$ và $N$ là các $R$-môđun trái.

1. Nếu $0 \to A \xrightarrow{f} B \xrightarrow{g} C$ khớp thì $0 \to \operatorname{Hom}_R(M, A) \xrightarrow{f_*} \operatorname{Hom}_R(M, B) \xrightarrow{g_*} \operatorname{Hom}_R(M, C)$ khớp.
2. Nếu $A \xrightarrow{f} B \xrightarrow{g} C \to 0$ khớp thì $0 \to \operatorname{Hom}_R(C, N) \xrightarrow{g^*} \operatorname{Hom}_R(B, N) \xrightarrow{f^*} \operatorname{Hom}_R(A, N)$ khớp.
:::

::: proof
1. Nếu $fh = 0$ thì $h = 0$, vì $f$ là đơn ánh. Tiếp theo, $g_* f_* = (gf)_* = 0$. Cho $h: M \to B$ với $gh = 0$. Khi đó $h(M) \subseteq \ker g = f(A)$. Vì $f$ là một song ánh từ $A$ lên $f(A)$ nên $h' = f^{-1}h$ là một ánh xạ $R$-tuyến tính $M \to A$ với $fh' = h$.

2. Nếu $hg = 0$ thì $h = 0$, vì $g$ là toàn ánh. Tiếp theo, $f^* g^* = (gf)^* = 0$. Cho $h: B \to N$ với $hf = 0$. Khi đó $h$ bằng $0$ trên $f(A) = \ker g$. Theo @thm:modh-isomorphism-theorems, $g$ cảm sinh một đẳng cấu $\bar g: B/\ker g \to C$, và $h$ cảm sinh $\bar h: B/\ker g \to N$. Vậy $h = h'g$ với $h' = \bar h \bar g^{-1}$.
:::

::: lean thm:hadj-left-exact
:::

Nói cách khác, $\operatorname{Hom}(M, -)$ giữ nguyên hạt nhân, và $\operatorname{Hom}(-, N)$ biến đối hạt nhân thành hạt nhân. Ví dụ trên cho thấy $\operatorname{Hom}(M, -)$ không nhất thiết giữ toàn ánh, và $\operatorname{Hom}(-, N)$ không nhất thiết biến đơn ánh thành toàn ánh.

## Môđun xạ ảnh

Định nghĩa môđun xạ ảnh (@def:proj-projective) nói rằng $p_*: \operatorname{Hom}(P, B) \to \operatorname{Hom}(P, C)$ là toàn ánh với mỗi toàn ánh $p: B \to C$. Cùng với @thm:hadj-left-exact, đây là một phát biểu về các dãy khớp.

::: theorem thm:hadj-projective (Tính xạ ảnh qua Hom)
Với một $R$-môđun trái $P$, các điều sau là tương đương.

1. $P$ là xạ ảnh.
2. Với mỗi đồng cấu toàn ánh $p: B \to C$, ánh xạ $p_*: \operatorname{Hom}_R(P, B) \to \operatorname{Hom}_R(P, C)$ là toàn ánh.
3. Với mỗi dãy khớp ngắn $0 \to A \to B \to C \to 0$, dãy $0 \to \operatorname{Hom}_R(P, A) \to \operatorname{Hom}_R(P, B) \to \operatorname{Hom}_R(P, C) \to 0$ khớp.
:::

::: proof
Với $f \in \operatorname{Hom}(P, C)$, một ánh xạ $g$ với $pg = f$ là một phần tử của $\operatorname{Hom}(P, B)$ với $p_*(g) = f$. Vậy 2 chính là @def:proj-projective. Theo @thm:hadj-left-exact, 2 suy ra 3. Ngược lại, với một toàn ánh $p: B \to C$, dãy $0 \to \ker p \to B \to C \to 0$ khớp, và 3 làm cho $p_*$ là toàn ánh.
:::

::: lean thm:hadj-projective
:::

Trong @thm:hadj-projective, mục 2 là tính chất nâng của @def:proj-projective, còn mục 3 là mới. Vậy cùng với bốn dạng của @thm:proj-equivalent, giờ ta có năm dạng của tính xạ ảnh. Ví dụ ở trên một lần nữa cho thấy $\mathbb{Z}/2$ không xạ ảnh trên $\mathbb{Z}$. Trên $\mathbb{Z}/6$, $\mathbb{Z}/2$ là xạ ảnh (@prop:proj-crt-summands). Với toàn ánh $\mathbb{Z}/6 \to \mathbb{Z}/2$, @prop:hadj-cyclic-hom cho $\operatorname{Hom}_{\mathbb{Z}/6}(\mathbb{Z}/2, \mathbb{Z}/6) \cong \{0, 3\}$ và $\operatorname{Hom}_{\mathbb{Z}/6}(\mathbb{Z}/2, \mathbb{Z}/2) \cong \mathbb{Z}/2$, và ánh xạ gửi $3$ đến $1$, nên nó là toàn ánh. Chương 7 nghiên cứu các môđun $N$ mà với chúng $\operatorname{Hom}(-, N)$ giữ các dãy khớp là khớp, đó là các môđun nội xạ.

::: check chk:hadj-left-exact
1. Áp dụng $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/3, -)$ cho $0 \to \mathbb{Z} \xrightarrow{3} \mathbb{Z} \to \mathbb{Z}/3 \to 0$. Tính khớp không còn đúng ở đâu?
2. Áp dụng $\operatorname{Hom}_{\mathbb{Z}}(-, \mathbb{Q})$ cho $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$. Kết quả có khớp không?
3. Cho $p: \mathbb{Z} \to \mathbb{Z}/4$ là phép rút gọn. Chứng minh rằng $p_*: \operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) \to \operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/4)$ không toàn ánh.
:::
