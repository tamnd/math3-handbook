---
title: "Các chỗ của trường hàm hữu tỉ"
source: content/T5-local-fields/10-positive-characteristic/02-lpos-places.md
source_hash: "a02ae382"
translator: agent
reviewed_by: ""
---

Theo @thm:labs-rational-places, các chỗ của $F = \mathbb{F}_q(t)$ là các đa thức bất khả quy monic $P$ và chỗ $\infty$. Với $P$ có bậc $d$, trường thặng dư $A/(P)$ có $q^d$ phần tử, và $F_P \cong \mathbb{F}_{q^d}((X))$ với $P$ đóng vai trò của $X$ (@ex:lcdv-completion-function-field). Tại $\infty$, trường thặng dư là $\mathbb{F}_q$, và $\frac1t$ là một phần tử đơn trị hóa. Ta gọi $d$ là *bậc* của chỗ $P$, còn $\infty$ có bậc $1$.

Mọi chỗ đều cùng một loại. Phép thế $t \mapsto \frac1t$ là một tự đẳng cấu của $F$, và nó hoán đổi $\infty$ với chỗ $t$. Vậy $\infty$ chỉ đặc biệt vì ta đã chọn vành $A$. Đối với $\mathbb{Q}$, không có tự đẳng cấu nào hoán đổi chỗ thực với một số nguyên tố.

Bây giờ ta xét các mở rộng bậc hai khi $q$ lẻ. Mỗi mở rộng như vậy có dạng $F(\sqrt g)$ với một đa thức $g \in A$ không có nhân tử bình phương, vì ta có thể nhân $g$ với các bình phương. Ta muốn biết điều gì xảy ra trên mỗi chỗ. Đối với $\mathbb{Q}(\sqrt m)$, câu trả lời có một trường hợp đặc biệt tại số nguyên tố $2$. Ở đây không có trường hợp nào như vậy.

::: proposition prop:lpos-quadratic (Các chỗ trong một mở rộng bậc hai) {lean="none: Mathlib không có các chỗ của một mở rộng bậc hai của trường hàm hữu tỉ"}
Cho $q$ lẻ, và cho $g \in A$ là một đa thức không có nhân tử bình phương, có bậc $n \geq 1$ và hệ số cao nhất $c$. Đặt $L = F(\sqrt g)$.

1. Nếu $P \mid g$ thì chỉ có một chỗ của $L$ nằm trên $P$. Chỗ này phân nhánh với $e = 2$.
2. Nếu $P \nmid g$ và $g$ là một bình phương modulo $P$ thì có hai chỗ nằm trên $P$, cả hai đều có $e = f = 1$.
3. Nếu $P \nmid g$ và $g$ không phải là một bình phương modulo $P$ thì chỉ có một chỗ nằm trên $P$, với $e = 1$ và $f = 2$.
4. Nếu $n$ lẻ thì $\infty$ phân nhánh. Nếu $n$ chẵn thì có hai chỗ nằm trên $\infty$ khi $c$ là một bình phương trong $\mathbb{F}_q$, và chỉ có một chỗ, với $f = 2$, khi $c$ không phải là bình phương.
:::

::: proof
Cho $v$ là một chỗ của $F$. Theo @thm:lext-tensor, các chỗ của $L$ nằm trên $v$ ứng với các nhân tử bất khả quy của $x^2 - g$ trên $F_v$. Nếu $g$ là một bình phương trong $F_v$ thì có hai chỗ với $L_w = F_v$. Nếu không thì chỉ có một chỗ, với $L_w = F_v(\sqrt g)$ có bậc $2$.

Cho $\pi$ là một phần tử đơn trị hóa của $F_v$. Ta viết $g = \pi^ru$ với một phần tử khả nghịch $u$. Sai khác một bình phương, $g$ là $u$ hoặc $\pi u$. Nếu $r$ lẻ thì $\sqrt g$ có định giá $\frac r2$, nên $e = 2$. Nếu $r$ chẵn thì $g$ là một bình phương trong $F_v$ khi và chỉ khi $u$ là một bình phương. Đặc số thặng dư là số lẻ, nên theo bổ đề Hensel, $u$ là một bình phương khi và chỉ khi lớp của nó trong trường thặng dư là một bình phương. Nếu $u$ không phải là bình phương thì $F_v(\sqrt u)$ không phân nhánh và có bậc $2$ (@prop:lunr-quadratic).

Với $v = P$, ta có $r = 1$ nếu $P \mid g$, vì $g$ không có nhân tử bình phương, và $r = 0$ với $u = g$ trong trường hợp còn lại. Với $v = \infty$, đặt $\pi = \frac1t$. Khi đó $r = -n$, và $u = gt^{-n}$ có lớp là $c$.
:::

::: example ex:lpos-two-cubics (Hai đa thức bậc ba trên $\mathbb{F}_3$)
Cho $q = 3$, và lấy $g_1 = t^3 - t$ và $g_2 = t^3 - t + 1$. Với mỗi $c \in \mathbb{F}_3$, ta có $c^3 = c$. Vậy $g_1(c) = 0$ và $g_2(c) = 1$ với cả ba $c$.

Đa thức $g_1$ chia hết cho $t$, $t + 1$ và $t + 2$. Ba chỗ này phân nhánh trong $F(\sqrt{g_1})$, và $\infty$ cũng vậy. Trong $F(\sqrt{g_2})$, chính ba chỗ đó phân rã, vì $1$ là một bình phương, còn $\infty$ phân nhánh.

Đối với các chỗ bậc $2$, ta tính trong các trường có chín phần tử. Modulo $P = t^2 + 1$, ta có $t^2 = -1$, nên $g_1 \equiv -2t = t$. Lớp của $t$ có cấp $4$ trong một nhóm cyclic cấp $8$. Vậy nó là một bình phương, và $P$ phân rã trong $F(\sqrt{g_1})$. Ngoài ra, $g_2 \equiv t + 1$, và
$$ (t + 1)^2 = 2t , \qquad (t + 1)^4 = 4t^2 = -1 . $$
Vậy $t + 1$ không phải là bình phương, và $P$ trơ trong $F(\sqrt{g_2})$. Hai đa thức bậc $2$ còn lại cho cùng kết quả. Trong @fig:lpos-splitting, hai trường được đặt cạnh nhau.
:::

::: figure fig:lpos-splitting {fig=t5-lpos-splitting width=0.95}
Các chỗ bậc $1$ và bậc $2$ của $\mathbb{F}_3(t)$ trong các mở rộng sinh bởi $\sqrt{t^3 - t}$ và $\sqrt{t^3 - t + 1}$. Trên một chỗ phân nhánh có một chỗ với nét đậm, trên một chỗ phân rã có hai chỗ, và trên một chỗ trơ có một chỗ với vòng tròn rỗng. Trong trường thứ nhất, các chỗ bậc $1$ không phân rã còn các chỗ bậc $2$ thì phân rã. Trong trường thứ hai thì ngược lại, trừ chỗ $\infty$.
:::

Mệnh đề trên bỏ qua trường hợp $g = c$ là một hằng số. Nếu $c$ không phải là bình phương trong $\mathbb{F}_q$ thì $F(\sqrt c) = \mathbb{F}_{q^2}(t)$. Theo chứng minh trên, mọi chỗ đều không phân nhánh trong trường này.

::: pitfall pit:lpos-unramified (Không phân nhánh tại mọi chỗ)
Trường $\mathbb{Q}$ không có mở rộng bậc $n > 1$ nào mà trong đó mọi số nguyên tố đều không phân nhánh. Đây là một định lý của Minkowski. Đối với $F$, khẳng định này sai: $\mathbb{F}_{q^n}(t)$ là một mở rộng bậc $n$ không có chỗ phân nhánh nào. Ta gọi nó là một mở rộng hằng số, và $\mathbb{Q}$ không có gì tương tự. Vì vậy, một định lý về trường số dùng định lý Minkowski cần thêm một giả thiết mới khi chuyển sang trường hàm.
:::

::: check chk:lpos-places
1. Những chỗ nào của $\mathbb{F}_5(t)$ phân nhánh trong mở rộng sinh bởi $\sqrt{t^3 + t}$?
2. Cho $q$ lẻ. Hãy tìm mọi mở rộng bậc hai của $\mathbb{F}_q(t)$ mà trong đó chỉ có $t$ và $\infty$ phân nhánh.
3. Vì sao chứng minh trên cần $q$ lẻ? Hãy tìm hai bước dùng đến điều này.
:::
