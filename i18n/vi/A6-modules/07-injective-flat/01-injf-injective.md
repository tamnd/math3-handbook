---
title: Môđun nội xạ
source: content/A6-modules/07-injective-flat/01-injf-injective.md
source_hash: "85ed227e"
translator: agent
reviewed_by: ""
---

## Mở rộng các ánh xạ

Chương 6 đã áp dụng $\operatorname{Hom}_{\mathbb{Z}}(-, N)$ cho dãy khớp $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ của @ex:exsq-two. Với $N = \mathbb{Z}$, ánh xạ cuối $2^*: \operatorname{Hom}(\mathbb{Z}, \mathbb{Z}) \to \operatorname{Hom}(\mathbb{Z}, \mathbb{Z})$ là phép nhân với $2$ trên $\mathbb{Z}$, và nó không là toàn ánh. Với $N = \mathbb{Q}$, ánh xạ $2^*$ là phép nhân với $2$ trên $\mathbb{Q}$, và nó là toàn ánh. Vậy $\operatorname{Hom}(-, \mathbb{Q})$ bảo toàn tính khớp mà $\operatorname{Hom}(-, \mathbb{Z})$ đánh mất.

Hãy xem “toàn ánh” có nghĩa gì ở đây. Một ánh xạ $f$ đi ra từ $\mathbb{Z}$ thứ nhất là một ánh xạ trên nhóm con $2\mathbb{Z}$ của $\mathbb{Z}$ thứ hai. Ánh xạ $2^*$ là toàn ánh khi mỗi $f$ như vậy là thu hẹp của một ánh xạ $g$ trên toàn bộ $\mathbb{Z}$. Vào $\mathbb{Q}$, ánh xạ $f$ với $f(2) = q$ đến từ $g$ với $g(1) = q/2$. Vào $\mathbb{Z}$, ánh xạ $f$ với $f(2) = 1$ không đến từ $g$ nào, như trong @fig:injf-opening.

::: definition def:injf-injective (Môđun nội xạ)
Cho $R$ là một vành. Một $R$-môđun trái $E$ là một **môđun nội xạ** nếu mỗi ánh xạ $R$-tuyến tính $f: A \to E$ mở rộng được dọc theo mỗi ánh xạ $R$-tuyến tính đơn ánh $i: A \to B$ giữa các $R$-môđun trái. Tức là, có một ánh xạ $R$-tuyến tính $g: B \to E$ với $gi = f$.
:::

::: lean def:injf-injective
:::

Ánh xạ $g$ là một phần mở rộng của $f$ từ $A$ lên môđun lớn hơn $B$. Nó không nhất thiết duy nhất. Đây là định nghĩa của môđun xạ ảnh (@def:proj-projective) với các mũi tên đảo chiều: một môđun xạ ảnh nâng các ánh xạ qua các toàn ánh, và một môđun nội xạ mở rộng các ánh xạ dọc theo các đơn ánh. @fig:injf-dual-triangles trong @sec:injf-table đặt hai định nghĩa cạnh nhau.

::: proposition prop:injf-injective-forms (Ba dạng của tính nội xạ) {lean="none: thư viện này chỉ có một trong các phép kéo theo"}
Với một $R$-môđun trái $E$, các điều sau là tương đương.

1. $E$ là nội xạ.
2. Với mỗi dãy khớp ngắn $0 \to A \xrightarrow{i} B \xrightarrow{p} C \to 0$, dãy $0 \to \operatorname{Hom}_R(C, E) \xrightarrow{p^*} \operatorname{Hom}_R(B, E) \xrightarrow{i^*} \operatorname{Hom}_R(A, E) \to 0$ là khớp.
3. Mỗi ánh xạ $R$-tuyến tính đơn ánh $j: E \to B$ đều chẻ ra: có $r: B \to E$ với $rj = 1_E$. Khi đó $B = j(E) \oplus \ker r$.
:::

::: proof
1 và 2. Theo phần 2 của @thm:hadj-left-exact, dãy trong 2 là khớp, có thể trừ tại $\operatorname{Hom}_R(A, E)$. Tính khớp tại đó nói rằng $i^*$ là toàn ánh, tức là mỗi $f: A \to E$ bằng $gi$ với một $g$ nào đó. Mỗi ánh xạ đơn ánh $i: A \to B$ là ánh xạ đầu tiên của dãy khớp ngắn $0 \to A \to B \to B/i(A) \to 0$. Vậy 2 nói cùng một điều như định nghĩa.

1 suy ra 3. Áp dụng định nghĩa cho $j$ và $f = 1_E$. Ta được $r: B \to E$ với $rj = 1_E$. Ánh xạ $jr: B \to j(E)$ là ánh xạ đồng nhất trên $j(E)$, nên $B = j(E) \oplus \ker jr$ theo @prop:modh-summand, và $\ker jr = \ker r$ vì $j$ là đơn ánh.

3 suy ra 1. Cho $i: A \to B$ là đơn ánh và $f: A \to E$. Cho $P$ là thương của $E \oplus B$ theo môđun con $K = \{(f(a), -i(a)) : a \in A\}$, và viết $[e, b]$ cho lớp của $(e, b)$. Đặt $j(e) = [e, 0]$ và $k(b) = [0, b]$. Khi đó $ki(a) = [0, i(a)] = [f(a), 0] = jf(a)$, nên $ki = jf$. Ánh xạ $j$ là đơn ánh: nếu $(e, 0) \in K$, thì $(e, 0) = (f(a), -i(a))$ với một $a$ nào đó, nên $i(a) = 0$, $a = 0$ và $e = 0$. Theo 3, có $r: P \to E$ với $rj = 1_E$. Đặt $g = rk$. Khi đó $gi = rki = rjf = f$.
:::

Môđun $P$ trong bước cuối là đối tích thớ của $i$ và $f$. Nó dán $B$ vào $E$ dọc theo $A$.

::: example ex:injf-first (Các ví dụ đầu tiên)
1. $\mathbb{Z}$ không là một $\mathbb{Z}$-môđun nội xạ, theo @fig:injf-opening. Dạng 3 cũng cho thấy điều này. Cho $h: \mathbb{Q} \to \mathbb{Z}$ là ánh xạ cộng tính. Với mỗi $n \geq 1$, $h(1) = n\,h(1/n)$ chia hết cho $n$, nên $h(1) = 0$. Khi đó $b\,h(a/b) = a\,h(1) = 0$, nên $h = 0$. Do đó $\operatorname{Hom}(\mathbb{Q}, \mathbb{Z}) = 0$, và phép bao hàm $\mathbb{Z} \subset \mathbb{Q}$ không chẻ ra.
2. $\mathbb{Z}/2$ không là một $\mathbb{Z}$-môđun nội xạ. Ánh xạ $\mathbb{Z}/2 \to \mathbb{Z}/4$, $1 \mapsto 2$, là đơn ánh và không chẻ ra, vì $\mathbb{Z}/4$ có một phần tử cấp $4$ còn $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ thì không.
3. Trên một trường $k$, mỗi không gian vectơ $E$ là nội xạ. Nếu $j: E \to B$ là đơn ánh, hãy chọn một cơ sở của $j(E)$, bổ sung nó thành một cơ sở của $B$ (@thm:fld-basis-exists cho phép bổ sung này), và cho $r$ gửi các vectơ cơ sở mới đến $0$ và $j(e)$ đến $e$.
4. $\mathbb{Q}$ và $\mathbb{Q}/\mathbb{Z}$ là các $\mathbb{Z}$-môđun nội xạ. @sec:injf-baer chứng minh điều này.
:::

Một tích trực tiếp của các môđun nội xạ là nội xạ, và một hạng tử trực tiếp của một môđun nội xạ cũng vậy (@exr:injf-products).

::: check chk:injf-injective
1. Dùng dạng 3 để chỉ ra rằng $\mathbb{Z}/3$ không là một $\mathbb{Z}$-môđun nội xạ.
2. Cho $f: 3\mathbb{Z} \to \mathbb{Q}$ là ánh xạ với $f(3) = 1$. Tìm mọi phần mở rộng của $f$ lên $\mathbb{Z}$.
3. Cho $E$ là nội xạ và $E \subseteq B$. Chứng minh rằng mỗi đồng cấu $E \to M$ mở rộng được thành một đồng cấu $B \to M$.
:::
