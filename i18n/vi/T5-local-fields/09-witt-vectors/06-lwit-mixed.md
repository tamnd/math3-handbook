---
title: "Các vành đầy đủ có đặc số hỗn hợp"
source: content/T5-local-fields/09-witt-vectors/06-lwit-mixed.md
source_hash: "fef438b6"
translator: agent
reviewed_by: ""
---

Trong trường hợp đặc số bằng nhau, $K \cong k((t))$ theo @thm:lcdv-equal-characteristic: vành $\mathcal{O}_K$ chứa một bản sao của $k$. Trong trường hợp đặc số hỗn hợp, nó không thể chứa $k$, vì $p \neq 0$ trong $\mathcal{O}_K$. Nhưng nó chứa một bản sao của $W(k)$, và đây là vành thay thế tốt nhất. Như trước, $e_K = v_K(p)$ là chỉ số phân nhánh tuyệt đối.

::: theorem thm:lwit-mixed (Đặc số hỗn hợp với trường thặng dư hoàn chỉnh) {lean="none: chứng minh cần tính chất phổ dụng của vectơ Witt, mà Mathlib không có"}
Cho $K$ là một trường đặc số $0$, đầy đủ với một định giá rời rạc, có trường thặng dư $k$ là một trường hoàn chỉnh có đặc số $p$. Đặt $e = e_K$.

1. Có đúng một đồng cấu vành $\iota: W(k) \to \mathcal{O}_K$ sao cho $\iota(x)$ nằm trong lớp $x_0$ với mọi $x \in W(k)$. Đồng cấu này là đơn ánh, và $\iota(x) = \sum_{i \geq 0} [x_i^{1/p^i}]\,p^i$ với các đại diện Teichmüller trong $\mathcal{O}_K$.
2. Ta xem $W(k)$ là một vành con của $\mathcal{O}_K$ qua $\iota$, và gọi $K_0 \subseteq K$ là trường các thương của nó. Khi đó $K/K_0$ phân nhánh hoàn toàn bậc $e$. Với mỗi phần tử đơn trị hóa $\Pi$ của $K$, ta có $\mathcal{O}_K = W(k)[\Pi]$, và đa thức tối tiểu của $\Pi$ trên $K_0$ là một đa thức Eisenstein bậc $e$ trên $K_0$.
3. Ngược lại, cho $g(x)$ là một đa thức Eisenstein bậc $e \geq 1$ trên trường các thương của $W(k)$. Khi đó $W(k)[x]/(g(x))$ là vành các số nguyên của một trường $K$ như trên, với trường thặng dư $k$ và $e_K = e$.
:::

::: proof
*Phần 1.* Đặt $B = \mathcal{O}_K$ và $J = \mathfrak{m}_K$. Khi đó $p \in J$, và $B$ là giới hạn của các vành $B/J^n$ theo @prop:lcmp-limit. Áp dụng @thm:lwit-universal cho ánh xạ đồng nhất $k \to B/J$, ta được đúng một $\iota$. Theo @thm:lcdv-teichmuller, ánh xạ $\tau$ là $a \mapsto [a]$, và @eq:lwit-lift là công thức cho $\iota(x)$. Cho $x \neq 0$. Theo @cor:lwit-dvr, $x = p^mu$ với $u$ là một phần tử khả nghịch. Khi đó $\iota(x) = p^m\iota(u) \neq 0$, vì $\iota(u)$ khả nghịch và $p \neq 0$ trong $K$.

*Phần 2.* Trường $K_0$ đầy đủ với một định giá rời rạc, có $\mathcal{O}_{K_0} = W(k)$ và có phần tử đơn trị hóa $p$. Ta dùng @prop:lcdv-larger-ring với $W(k)$ và $B = \mathcal{O}_K$. Ở đó, $p$ không phải là ước của không, và $\bigcap p^nB = 0$. Ta có $\Pi^eB = pB$. Trường thặng dư $B/\Pi B = k$ có cơ sở $1$ trên $k$. Do đó $1, \Pi, \dots, \Pi^{e - 1}$ là một cơ sở của $\mathcal{O}_K$ trên $W(k)$. Chia cho các lũy thừa của $p$, ta thấy rằng các phần tử này cũng là một cơ sở của $K$ trên $K_0$. Các trường thặng dư của $K$ và $K_0$ trùng nhau, nên $K/K_0$ phân nhánh hoàn toàn bậc $e$. Phần 2 của @thm:lunr-eisenstein nói rằng đa thức tối tiểu là một đa thức Eisenstein.

*Phần 3.* Gọi $\Pi$ là một nghiệm của $g(x)$ trong một bao đóng đại số của $K_0$, trường các thương của $W(k)$. Theo phần 1 của @thm:lunr-eisenstein, trường $K = K_0(\Pi)$ phân nhánh hoàn toàn bậc $e$ trên $K_0$, và vành các số nguyên của nó là $W(k)[\Pi] \cong W(k)[x]/(g(x))$. Vành này đầy đủ theo @thm:lext-extension, và trường thặng dư của nó là $k$. Vì $p$ là một phần tử đơn trị hóa của $K_0$, ta có $v_K(p) = e$.
:::

Khi $e_K = 1$, phần 2 nói rằng $\mathcal{O}_K = W(k)$. Do đó với mỗi $k$ có đúng một trường như vậy, sai khác một đẳng cấu, và trường này phụ thuộc vào $k$ theo kiểu hàm tử. @fig:lwit-mixed cho thấy trường hợp tổng quát. Toàn bộ sự phân nhánh của $K$ trên $K_0$ nằm ở bước phía trên, và một đa thức mô tả bước này.

::: figure fig:lwit-mixed {fig=t5-lwit-mixed width=0.85}
Một trường $K$ như trong @thm:lwit-mixed, trường các thương $K_0$ của $W(k)$, và $\mathbb{Q}_p$. Cột giữa gồm các vành các số nguyên, và cột bên phải gồm các trường thặng dư. Bước phía trên phân nhánh hoàn toàn bậc $e_K$. Trong bước phía dưới, $p$ vẫn là một phần tử đơn trị hóa và chỉ có trường thặng dư lớn lên. Bậc của bước này là vô hạn nếu $k/\mathbb{F}_p$ là vô hạn.
:::

::: example ex:lwit-mixed-fields (Bốn loại trường)
*Các trường địa phương.* Cho $K$ là một trường địa phương đặc số $0$ với $k = \mathbb{F}_q$. Theo @cor:lwit-unramified, $K_0$ là mở rộng không phân nhánh của $\mathbb{Q}_p$ với trường thặng dư $\mathbb{F}_q$.

*Bổ sung đầy đủ của $\mathbb{Q}_p^{ur}$.* Nhóm giá trị của $\mathbb{Q}_p^{ur}$ là $\mathbb{Z}$, và trường thặng dư là $\bar{\mathbb{F}}_p$ (@thm:lunr-maximal). Theo @prop:lcmp-invariants, bổ sung đầy đủ có cùng các bất biến này. Do đó vành các số nguyên của nó là $W(\bar{\mathbb{F}}_p)$. Một phần tử là một chuỗi $\sum [a_i]p^i$ với các $a_i \in \bar{\mathbb{F}}_p$ bất kỳ. Nó chỉ nằm trong một mở rộng hữu hạn $K_f$ khi mọi $a_i$ nằm trong $\mathbb{F}_{p^f}$, vì các chữ số là duy nhất. Do đó $\mathbb{Q}_p^{ur}$ không đầy đủ.

*Cùng một trường thặng dư, hai trường khác nhau.* Các đa thức $x^2 - 3$ và $x^2 + 3$ trên $\mathbb{Z}_3$ cho các trường $\mathbb{Q}_3(\sqrt3)$ và $\mathbb{Q}_3(\sqrt{-3})$. Cả hai đều có $k = \mathbb{F}_3$ và $e = 2$. Chúng không đẳng cấu. Nếu chúng đẳng cấu thì trường thứ hai sẽ chứa một căn bậc hai của $3$ và cả một căn bậc hai của $-1$. Khi đó nó sẽ chứa mở rộng không phân nhánh $\mathbb{Q}_3(\sqrt{-1})$ bậc $2$ và bằng mở rộng này, nhưng $e = 2$. Vậy $k$ và $e_K$ không xác định duy nhất $K$ khi $e_K > 1$.

*Các căn của đơn vị.* Cho $p$ lẻ và $K = \mathbb{Q}_p(\zeta_p)$, với phần tử đơn trị hóa $\Pi = \zeta_p - 1$. Ở đây $k = \mathbb{F}_p$ và $e = p - 1$, và đa thức Eisenstein là $\frac{(x + 1)^p - 1}x = x^{p - 1} + px^{p - 2} + \dots + p$.
:::

::: remark rem:lwit-mixed-nonperfect (Một trường thặng dư không hoàn chỉnh)
Lấy $k = \mathbb{F}_p(s)$, và gọi $B$ là bổ sung đầy đủ của địa phương hóa của $\mathbb{Z}[s]$ tại iđêan nguyên tố $(p)$. Khi đó $B$ là một vành định giá rời rạc đầy đủ với phần tử đơn trị hóa $p$ và trường thặng dư $k$. Phép thế $s \mapsto s + p$ cho một tự đẳng cấu của $B$. Nó là ánh xạ đồng nhất trên $k$, nhưng không phải là ánh xạ đồng nhất trên $B$. Vậy tính duy nhất trong phần 1 của định lý không còn đúng khi ta thay $W(k)$ bằng $B$. Với mỗi trường thặng dư, có một vành $B$ như vậy, và hai vành như vậy luôn đẳng cấu, nhưng nói chung đẳng cấu này không duy nhất [@cohen1946].
:::

::: check chk:lwit-mixed
1. Lấy $K = \mathbb{Q}_2(\sqrt2, \sqrt5)$. Hãy tìm $k$, $e_K$, $K_0$ và một đa thức Eisenstein như trong phần 2 của @thm:lwit-mixed.
2. Vì sao không có đồng cấu vành $\mathbb{F}_p \to \mathcal{O}_K$ khi $K$ có đặc số $0$?
3. Cho $e_K = 1$, và cho $h$ là một tự đẳng cấu của $k$. Có bao nhiêu tự đẳng cấu vành của $\mathcal{O}_K$ cảm sinh $h$ trên $k$?
:::
