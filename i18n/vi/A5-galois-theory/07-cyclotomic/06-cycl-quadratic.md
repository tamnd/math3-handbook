---
title: Các trường bậc hai và các mở rộng abel
source: content/A5-galois-theory/07-cyclotomic/06-cycl-quadratic.md
source_hash: "a7cc34c5"
translator: agent
reviewed_by: ""
---

Với $p = 5$, $7$, $13$ và $17$, các chu kỳ độ dài $(p - 1)/2$ cho các căn bậc hai của $5$, $-7$, $13$ và $17$. Mục này chứng minh quy luật đó cho mọi số nguyên tố lẻ, rồi đặt mọi trường bậc hai vào trong một trường chia đường tròn. Định lý Kronecker và Weber, được phát biểu ở cuối mục, nói điều tương tự cho mọi mở rộng abel của $\mathbb{Q}$.

## Trường con bậc hai của Q(ζ_p)

Cho $p$ là một số nguyên tố lẻ. Nhóm $(\mathbb{Z}/p\mathbb{Z})^\times$ là cyclic có cấp chẵn $p - 1$. Vậy nó có đúng một nhóm con chỉ số 2, tập $S$ các bình phương, và $\mathbb{Q}(\zeta_p)$ có đúng một trường con bậc hai. Định nghĩa $\chi(a) = 1$ khi $a \in S$ và $\chi(a) = -1$ trong trường hợp còn lại. Khi đó $\chi$ là một đồng cấu lên $\{\pm 1\}$ có hạt nhân $S$, và $\chi(-1) = (-1)^{(p-1)/2}$. Sự kiện cuối đúng vì $-1 = g^{(p-1)/2}$ với một phần tử sinh $g$, và một phần tử $g^k$ nằm trong $S$ đúng khi $k$ chẵn.

::: proposition prop:cycl-quadratic-subfield (Trường con bậc hai) {lean="none: phát biểu cần bình phương của một tổng Gauss và trường con bậc hai của Q(zeta_p), phần này được để lại cho một lượt sau"}
Cho $p$ là một số nguyên tố lẻ, $\zeta = \zeta_p$, và $p^* = (-1)^{(p-1)/2}p$. Cho $\eta_0$ và $\eta_1$ là tổng các $\zeta^a$ trên các bình phương $a$ và trên các số không phải bình phương, và $\tau = \eta_0 - \eta_1$. Khi đó $\tau^2 = p^*$. Vậy trường con bậc hai của $\mathbb{Q}(\zeta_p)$ là $\mathbb{Q}(\sqrt{p^*})$.
:::

::: proof
Viết $\tau = \sum_{a} \chi(a)\zeta^a$, tổng trên $a = 1, \dots, p - 1$. Khi đó
$$ \tau^2 = \sum_{a, b} \chi(a)\chi(b)\zeta^{a + b} = \sum_{a, t} \chi(a^2t)\zeta^{a(1 + t)} = \sum_{t} \chi(t) \sum_{a} \zeta^{a(1 + t)} , $$
trong đó ta đặt $b = at$ và dùng $\chi(a^2t) = \chi(t)$. Tổng bên trong bằng $p - 1$ khi $t = -1$, và bằng $-1$ trong các trường hợp còn lại, vì khi đó $a(1 + t)$ chạy qua mọi lớp khác không. Tổng các $\chi(t)$ trên mọi $t$ bằng 0, nên tổng trên các $t \neq -1$ là $-\chi(-1)$. Vậy
$$ \tau^2 = \chi(-1)(p - 1) + \chi(-1) = \chi(-1)p = p^* . $$
Mà $\tau = 2\eta_0 + 1$, vì $\eta_0 + \eta_1 = -1$. Theo @prop:cycl-periods-fixed, $\mathbb{Q}(\eta_0)$ là trường cố định của $S$, tức là trường con bậc hai. Nó bằng $\mathbb{Q}(\tau) = \mathbb{Q}(\sqrt{p^*})$.
:::

Vậy $\eta_0 = (-1 \pm \sqrt{p^*})/2$, một nghiệm của $x^2 + x + (1 - p^*)/4$. Với $p = 13$, $p^* = 13$ và $\eta_0$ là một nghiệm của $x^2 + x - 3$ (@fig:cycl-quadratic-period). Với $p = 7$, $p^* = -7$, và $\eta_0 = (-1 + \sqrt{-7})/2$ như trong @sec:cycl-galois. Dấu của $p^*$ là dấu của $\chi(-1)$: nó là $+$ khi $p \equiv 1 \pmod 4$ và $-$ khi $p \equiv 3 \pmod 4$.

::: figure fig:cycl-quadratic-period {fig=a5-cycl-quadratic-period width=0.9}
Mười hai căn $\zeta^a$, $\zeta = e^{2\pi i/13}$. Các bình phương $a = 1, 3, 4, 9, 10, 12$ có màu đậm và các số còn lại có màu nhạt. Tổng của hai tập là số thực, vì $-1$ là một bình phương modulo 13, và chúng là các điểm $(-1 \pm \sqrt{13})/2$ trên trục thực.
:::

::: pitfall pit:cycl-sqrt-p (Căn bậc hai của p không nhất thiết nằm trong Q(ζ_p))
$\mathbb{Q}(\zeta_7)$ chứa $\sqrt{-7}$ nhưng không chứa $\sqrt 7$. Trường con bậc hai duy nhất của nó là $\mathbb{Q}(\sqrt{-7})$, và $\sqrt 7 \notin \mathbb{Q}(\sqrt{-7})$. Trường $\mathbb{Q}(\sqrt 7)$ nằm trong $\mathbb{Q}(\zeta_{28})$, vì $\sqrt 7 = -i\sqrt{-7}$ sai khác một dấu và $i = \zeta_{28}^7$.
:::

::: corollary cor:cycl-quadratic-cyclotomic (Mọi trường bậc hai đều nằm trong một trường chia đường tròn) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $d \neq 0, 1$ là một số nguyên không có ước chính phương. Khi đó $\mathbb{Q}(\sqrt d) \subseteq \mathbb{Q}(\zeta_{4\lvert d\rvert})$.
:::

::: proof
Viết $\lvert d\rvert = 2^k p_1 \cdots p_r$ với $k \in \{0, 1\}$ và các số nguyên tố lẻ phân biệt $p_j$. Khi đó $\sqrt d$, sai khác một dấu, là tích của một số trong các số $i$, $\sqrt 2$ và các $\sqrt{p_j^*}$. Ở đây $i = \zeta_4$, $\sqrt 2 = \zeta_8 + \zeta_8^{-1}$ chỉ được dùng khi $k = 1$, và $\sqrt{p_j^*} \in \mathbb{Q}(\zeta_{p_j})$. Tất cả các số này nằm trong $\mathbb{Q}(\zeta_{4\lvert d\rvert})$, vì $4, p_j$, và $8$ khi $k = 1$, đều chia hết $4\lvert d\rvert$.
:::

## Các mở rộng abel

::: definition def:cycl-abelian-extension (Mở rộng abel)
Một mở rộng Galois hữu hạn $L/K$ là một **mở rộng abel** khi nhóm Galois $\operatorname{Gal}(L/K)$ của nó là abel.
:::

::: lean def:cycl-abelian-extension
:::

Mọi trường con $E$ của $\mathbb{Q}(\zeta_n)$ đều là một mở rộng abel của $\mathbb{Q}$. Nhóm của nó là một thương của nhóm abel $(\mathbb{Z}/n\mathbb{Z})^\times$ theo phần 3 của @thm:ftgt-fundamental. Các trường bậc hai, $\mathbb{Q}(\cos(2\pi/7))$, và trường $\mathbb{Q}(\xi_0)$ bậc 4 bên trong $\mathbb{Q}(\zeta_{17})$ là các ví dụ. Trường phân rã của $x^3 - 2$ không abel: nhóm của nó là $S_3$ (@prop:ftgt-s3). Vậy nó không nằm trong trường chia đường tròn nào.

Chiều ngược lại khó hơn nhiều. Kronecker phát biểu nó năm 1853, Weber công bố một chứng minh có lỗ hổng năm 1886, và Hilbert đưa ra chứng minh đầy đủ đầu tiên năm 1896. Một chứng minh cần số học của các trường số, vượt ra ngoài phạm vi tập sách này.

::: theorem thm:cycl-kronecker-weber (Định lý Kronecker-Weber) {lean="none: định lý Kronecker-Weber không có trong Mathlib, và chứng minh của nó vượt ra ngoài tập này"}
Mọi mở rộng abel hữu hạn của $\mathbb{Q}$ đều nằm trong một trường chia đường tròn $\mathbb{Q}(\zeta_n)$ với một $n$ nào đó.
:::

**Định lý Kronecker-Weber** được phát biểu ở đây mà không chứng minh. Trên một trường khác $\mathbb{Q}$, định lý không còn đúng. Theo lý thuyết của Chương 8, $\mathbb{Q}(i)(\sqrt[4]{2})$ là một mở rộng cyclic bậc 4 của $\mathbb{Q}(i)$. Nó không nằm trong bất kỳ $\mathbb{Q}(i, \zeta_n)$ nào, vì $\mathbb{Q}(\sqrt[4]{2})$ không Galois trên $\mathbb{Q}$. Việc mô tả các mở rộng abel của các trường khác là chủ đề của lý thuyết trường lớp.

::: check chk:cycl-quadratic
1. Tìm $p^*$ với $p = 3, 5, 11, 13$, và trường con bậc hai của $\mathbb{Q}(\zeta_{11})$.
2. Tìm $n$ nhỏ nhất với $\sqrt{-5} \in \mathbb{Q}(\zeta_n)$, dùng @cor:cycl-quadratic-cyclotomic và @prop:cycl-compositum.
3. $\mathbb{Q}(\sqrt 2, \sqrt 3)$ có phải là một mở rộng abel của $\mathbb{Q}$ không? Tìm một $n$ với $\mathbb{Q}(\sqrt 2, \sqrt 3) \subseteq \mathbb{Q}(\zeta_n)$.
:::
