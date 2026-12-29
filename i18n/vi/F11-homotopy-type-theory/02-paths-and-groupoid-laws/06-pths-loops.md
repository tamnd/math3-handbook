---
title: "Kiểu có điểm gốc và không gian vòng"
source: content/F11-homotopy-type-theory/02-paths-and-groupoid-laws/06-pths-loops.md
source_hash: "ecf86b21"
translator: agent
reviewed_by: ""
---

Các vòng tại một điểm của một kiểu tạo thành một kiểu có phép hợp thành, và các vòng giữa các vòng lại tạo thành một kiểu khác. Trong tô pô, nhóm đồng luân thứ hai của một không gian có tính giao hoán. Mục này chứng minh phát biểu tương ứng trong lý thuyết kiểu: hai 2-vòng bất kỳ giao hoán với nhau sai khác một 3-đường.

## Kiểu có điểm gốc và không gian vòng

::: definition def:pths-pointed (Kiểu có điểm gốc và ánh xạ bảo toàn điểm gốc) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Một **kiểu có điểm gốc** là một cặp $(A, a)$ gồm một kiểu $A : \mathcal{U}$ và một điểm $a : A$. Kiểu của các kiểu có điểm gốc là $\mathcal{U}_\bullet := \sum_{A : \mathcal{U}} A$. Một **ánh xạ bảo toàn điểm gốc** $(A, a) \to (B, b)$ là một cặp $(f, f_0)$ gồm một hàm $f : A \to B$ và một đường $f_0 : f(a) = b$.
:::

Một ánh xạ như vậy giữ điểm gốc sai khác một đường $f_0$ cho trước, và $f_0$ là một phần của dữ liệu.

::: definition def:pths-loops (Không gian vòng) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
**Không gian vòng của một kiểu** $A$ tại $a$ là kiểu có điểm gốc
$$\Omega(A, a) := (a = a, \mathrm{refl}_a).$$
Các không gian vòng bậc cao được định nghĩa bởi $\Omega^0(A, a) := (A, a)$ và $\Omega^{n+1}(A, a) := \Omega^n(\Omega(A, a))$. Một ánh xạ bảo toàn điểm gốc $(f, f_0) : (A, a) \to (B, b)$ cho ánh xạ bảo toàn điểm gốc $\Omega(f) : \Omega(A, a) \to \Omega(B, b)$ với
$$\Omega(f)(q) := \bigl(f_0^{-1} \bullet \mathrm{ap}_f(q)\bigr) \bullet f_0,$$
và với thành phần thứ hai là đường $\Omega(f)(\mathrm{refl}_a) \equiv f_0^{-1} \bullet f_0 = \mathrm{refl}_b$ của @thm:idty-groupoid.
:::

Các điểm của $\Omega(A, a)$ là các vòng, và điểm gốc của nó là vòng đứng yên. Không gian vòng bậc hai $\Omega^2(A, a)$ là kiểu $\mathrm{refl}_a = \mathrm{refl}_a$ với điểm gốc $\mathrm{refl}_{\mathrm{refl}_a}$. Các phần tử của nó là các 2-vòng. Phép nối là một phép toán trên $\Omega(A, a)$, với đơn vị $\mathrm{refl}_a$ và nghịch đảo $q \mapsto q^{-1}$, và với các luật của @thm:idty-groupoid ở dạng các đường.

Công thức của $\Omega(f)$ chuyển vòng $\mathrm{ap}_f(q)$ từ $f(a)$ tới $b$ bằng phép liên hợp của @fig:pths-conjugation. Khi $f_0 \equiv \mathrm{refl}_b$, công thức cho $\Omega(f)(q) \equiv \mathrm{refl} \bullet \mathrm{ap}_f(q)$, và vế phải chỉ bằng $\mathrm{ap}_f(q)$ sai khác $\mathrm{lu}$.

## Phép ghép râu

Để hợp thành các 2-đường đặt cạnh nhau, ta cần hai phép toán ghép một 2-đường với một đường ở bên cạnh nó. Cho $a, b, c : A$.

::: definition def:pths-whiskering (Phép ghép râu) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}

1. Cho $p, q : a = b$, $\alpha : p = q$ và $r : b = c$. **Phép ghép râu** (whiskering) bên phải $\alpha \bullet_r r : p \bullet r = q \bullet r$ được định nghĩa bằng quy nạp đường có gốc theo $r$, với $\alpha \bullet_r \mathrm{refl}_b := \alpha$.
2. Cho $q : a = b$, $r, s : b = c$ và $\beta : r = s$. Phép ghép râu bên trái $q \bullet_l \beta : q \bullet r = q \bullet s$ được định nghĩa bằng quy nạp đường có gốc theo $q$, cho mọi $r$, $s$ và $\beta$, với
$$\mathrm{refl}_a \bullet_l \beta := (\mathrm{lu}_r \bullet \beta) \bullet \mathrm{lu}_s^{-1}.$$
:::

Hai trường hợp khác nhau là do định nghĩa của $\bullet$. Với phép ghép râu bên phải, trường hợp cơ sở đúng kiểu mà không cần hiệu chỉnh: $p \bullet \mathrm{refl} \equiv p$ và $q \bullet \mathrm{refl} \equiv q$, nên chính $\alpha$ có kiểu $p \bullet \mathrm{refl} = q \bullet \mathrm{refl}$. Với phép ghép râu bên trái, trường hợp cơ sở cần một 2-đường $\mathrm{refl} \bullet r = \mathrm{refl} \bullet s$. Các đường $\mathrm{lu}_r$ và $\mathrm{lu}_s^{-1}$ là các đường hiệu chỉnh ở hai đầu. Khi $r \equiv s \equiv \mathrm{refl}_a$, cả hai đường hiệu chỉnh đều là $\mathrm{refl}$, vì $\mathrm{lu}_{\mathrm{refl}} \equiv \mathrm{refl}$, và khi đó
$$\mathrm{refl}_a \bullet_l \beta \equiv (\mathrm{refl} \bullet \beta) \bullet \mathrm{refl} \equiv \mathrm{refl} \bullet \beta.$$

## Hai hợp thành ngang

Cho $p, q : a = b$ và $r, s : b = c$, với $\alpha : p = q$ và $\beta : r = s$. Có hai cách đi từ $p \bullet r$ tới $q \bullet s$: đổi $p$ trước rồi đổi $r$, hoặc đổi $r$ trước rồi đổi $p$.
$$\alpha \star \beta := (\alpha \bullet_r r) \bullet (q \bullet_l \beta), \qquad \alpha \star' \beta := (p \bullet_l \beta) \bullet (\alpha \bullet_r s).$$

::: lemma lem:pths-interchange (Hai hợp thành ngang bằng nhau) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Với $\alpha : p = q$ và $\beta : r = s$ như trên, $\alpha \star \beta = \alpha \star' \beta$.
:::

::: proof
Ta dùng bốn lần quy nạp, lần nào cũng là quy nạp đường có gốc. Quy nạp theo $\alpha$ cho phép ta lấy $q \equiv p$ và $\alpha \equiv \mathrm{refl}_p$. Quy nạp theo $\beta$ cho phép ta lấy $s \equiv r$ và $\beta \equiv \mathrm{refl}_r$. Bây giờ mục tiêu là
$$(\mathrm{refl}_p \bullet_r r) \bullet (p \bullet_l \mathrm{refl}_r) = (p \bullet_l \mathrm{refl}_r) \bullet (\mathrm{refl}_p \bullet_r r),$$
với mọi $c$ và $r : b = c$, và với mọi $b$ và $p : a = b$. Theo quy nạp đường có gốc theo $r$, ta lấy $c \equiv b$ và $r \equiv \mathrm{refl}_b$. Khi đó $\mathrm{refl}_p \bullet_r \mathrm{refl}_b \equiv \mathrm{refl}_p$. Viết $W := p \bullet_l \mathrm{refl}_{\mathrm{refl}_b}$. Mục tiêu là $\mathrm{refl} \bullet W = W \bullet \mathrm{refl}$, và vế phải là $W$. Theo quy nạp đường có gốc theo $p$, ta lấy $b \equiv a$ và $p \equiv \mathrm{refl}_a$. Khi đó
$$W \equiv (\mathrm{lu}_{\mathrm{refl}} \bullet \mathrm{refl}) \bullet \mathrm{lu}_{\mathrm{refl}}^{-1} \equiv (\mathrm{refl} \bullet \mathrm{refl}) \bullet \mathrm{refl} \equiv \mathrm{refl}.$$
Vậy cả hai vế đều là $\mathrm{refl}$, và $\mathrm{refl}$ chứng minh mục tiêu.
:::

## Lập luận Eckmann-Hilton

Trong $\Omega^2(A, a)$, cả bốn đường $p, q, r, s$ đều là $\mathrm{refl}_a$. Khi đó hai hợp thành ngang trở thành hai hợp thành dọc với thứ tự ngược nhau, sai khác luật đơn vị. @fig:pths-eckmann-hilton vẽ các bước.

::: theorem thm:pths-eckmann-hilton (Eckmann-Hilton) {lean="none: a synthetic statement on 2-loops; Mathlib has the algebraic form of this section as EckmannHilton.mul_comm"}
Với $\alpha, \beta : \Omega^2(A, a)$, có một đường $\alpha \bullet \beta = \beta \bullet \alpha$.
:::

::: proof
Lấy $p \equiv q \equiv r \equiv s \equiv \mathrm{refl}_a$. Ta tính hai hợp thành ngang, và chỉ rõ từng chỗ mà một luật đơn vị của $\mathrm{refl}$ xuất hiện.

1. Phép ghép râu bên phải với $\mathrm{refl}$ tính được theo định nghĩa của nó: $\alpha \bullet_r \mathrm{refl}_a \equiv \alpha$, còn $\beta$ giữ nguyên.
2. Phép ghép râu bên trái với $\mathrm{refl}$ tính được, vì $\mathrm{lu}_{\mathrm{refl}} \equiv \mathrm{refl}$: $\mathrm{refl}_a \bullet_l \beta \equiv \mathrm{refl} \bullet \beta$.
3. Vậy $\alpha \star \beta \equiv \alpha \bullet (\mathrm{refl} \bullet \beta)$ và $\alpha \star' \beta \equiv (\mathrm{refl} \bullet \beta) \bullet \alpha$.
4. Luật đơn vị bên trái ở cao hơn một tầng là một 3-đường $\mathrm{lu}_\beta : \mathrm{refl} \bullet \beta = \beta$ trong kiểu $\mathrm{refl}_a = \mathrm{refl}_a$. Nó bỏ đi $\mathrm{refl}$ còn sót lại.

Bây giờ nối các đường lại thành một chuỗi:
$$\alpha \bullet \beta = \alpha \bullet (\mathrm{refl} \bullet \beta) \equiv \alpha \star \beta = \alpha \star' \beta \equiv (\mathrm{refl} \bullet \beta) \bullet \alpha = \beta \bullet \alpha.$$
Bước đầu là $\mathrm{ap}$ của $t \mapsto \alpha \bullet t$ áp dụng cho $\mathrm{lu}_\beta^{-1}$. Bước giữa là @lem:pths-interchange. Bước cuối là $\mathrm{ap}$ của $t \mapsto t \bullet \alpha$ áp dụng cho $\mathrm{lu}_\beta$.
:::

::: figure fig:pths-eckmann-hilton {fig=f11-pths-eckmann-hilton width=1.0}
Các bước đưa $\alpha$ vòng qua $\beta$ trong $\Omega^2(A, a)$. Mọi cạnh đều là $\mathrm{refl}_a$, và phép hợp thành đi từ dưới lên trên. Đầu tiên là $\alpha \bullet \beta$, rồi $\alpha \star \beta$ với hai 2-vòng nằm cạnh nhau, rồi $\alpha \star' \beta$ nhờ @lem:pths-interchange, và cuối cùng là $\beta \bullet \alpha$.
:::

Chứng minh cần $\Omega^2$: một vòng chỉ có chỗ theo một chiều, còn một 2-vòng có cả một hình vuông với hai chiều. Với mỗi số hạng số $n \ge 2$, kiểu có điểm gốc $\Omega^n(A, a)$ rút gọn về $\Omega^2(\Omega^{n-2}(A, a))$. Vậy cũng lập luận đó chỉ ra rằng các phần tử của nó giao hoán với nhau sai khác các đường.

Phần đại số đằng sau chứng minh này có trước lý thuyết kiểu. Nó cần hai phép toán trên một tập thỏa mãn một luật hoán đổi, và các đơn vị của chúng có thể khác nhau.

::: proposition prop:pths-eckmann-hilton-sets (Eckmann-Hilton cho hai phép toán trên một tập) {lean="none: Mathlib has the commutativity as EckmannHilton.mul_comm; no tie in math3-lean yet"}
Cho $X$ là một tập với hai phép toán $\ast$ và $\circ$. Cho $e$ là một đơn vị hai phía của $\ast$, và $e'$ là một đơn vị hai phía của $\circ$. Giả sử
$$(a \circ b) \ast (c \circ d) = (a \ast c) \circ (b \ast d)$$
với mọi $a, b, c, d \in X$. Khi đó $e = e'$, hai phép toán bằng nhau, và chúng có tính giao hoán và tính kết hợp.
:::

::: proof
Trước hết $e = e \ast e = (e \circ e') \ast (e' \circ e) = (e \ast e') \circ (e' \ast e) = e' \circ e' = e'$, theo tính chất của các đơn vị và luật hoán đổi. Tiếp theo $a \ast b = (a \circ e) \ast (e \circ b) = (a \ast e) \circ (e \ast b) = a \circ b$. Vậy hai phép toán là một, và ta viết phép toán đó bằng cách đặt hai phần tử cạnh nhau. Khi đó $ab = (ea)(be) = (eb)(ae) = ba$ theo luật hoán đổi với $(a, b, c, d) := (e, a, b, e)$. Cuối cùng $(ab)c = (ab)(ec) = (ae)(bc) = a(bc)$.
:::

Trong Mathlib, định lý `EckmannHilton.mul_comm` chỉ nói về tính giao hoán, và cũng tệp đó chứng minh các khẳng định còn lại dưới các tên `EckmannHilton.one`, `EckmannHilton.mul` và `EckmannHilton.mul_assoc`. Trong chứng minh của @thm:pths-eckmann-hilton, hai phép toán là $\bullet$ và $\star$. @exr:pths-interchange chứng minh luật hoán đổi cho các 2-đường, và @exr:pths-interchange-count đếm các cặp phép toán trên những tập nhỏ.

::: check chk:pths-loops

1. Cho $(f, f_0) : (A, a) \to (B, b)$ là ánh xạ bảo toàn điểm gốc với $f_0 \equiv \mathrm{refl}_b$. Tính $\Omega(f)(\mathrm{refl}_a)$.
2. Cho $p : a = b$, $r : b = c$ và $\alpha := \mathrm{refl}_p$. $\mathrm{refl}_p \bullet_r r$ là gì khi $r \equiv \mathrm{refl}_b$?
3. Trong $\Omega^2(A, a)$, hãy tính $\alpha \star \mathrm{refl}_{\mathrm{refl}_a}$ theo các định nghĩa.
:::
