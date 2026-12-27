---
title: "Miền chỉnh hình"
source: content/N15-several-complex-variables/03-domains-of-holomorphy/02-dhol-definitions.md
source_hash: "8e281698"
translator: agent
reviewed_by: ""
---

Một hàm trên $\Omega$ có thể đi xa hơn nếu có một hàm $g$ trên một tập lớn hơn. Ta dễ nghĩ đến việc đòi hỏi một hàm trên một tập mở chứa $\Omega$. Đòi hỏi này quá mạnh. Gần một điểm biên, $\Omega$ có thể có hai phía, và $g$ có thể chỉ trùng với $f$ ở một phía. Trong @fig:dhol-definition, đĩa $V$ cắt $\Omega$ theo hai mảnh. Vì thế định nghĩa có hai tập: tập $V$ là nơi $g$ xác định, và tập $W$ là nơi $g$ trùng với $f$.

::: figure fig:dhol-definition {fig=n15-dhol-definition width=0.95 panels=2}
Bên trái: một miền $\Omega$ và một đĩa $V$ cắt $\Omega$ theo hai mảnh. Hàm $g$ trên $V$ chỉ phải trùng với $f$ trên tập nhỏ $W$, và khi đó $g$ trùng với $f$ trên mảnh $C$. Bên phải: đĩa bị rạch. Hàm $\sqrt z$ thác triển được từ phía trên của vết rạch lên $V$, và cũng thác triển được từ phía dưới, nhưng không thác triển được từ cả hai phía cùng một lúc.
:::

::: definition def:dhol-domain (Miền chỉnh hình) {lean="none: thư viện không có định nghĩa này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở. Xét các tập mở $V, W \subseteq \mathbb{C}^n$ có hai tính chất sau:

1. Tập $V$ liên thông và $V \not\subseteq \Omega$;
2. Ta có $\emptyset \ne W \subseteq V \cap \Omega$.

Tập $\Omega$ là một **miền chỉnh hình** nếu không có $V$ và $W$ nào thuộc loại này sao cho với mỗi $f \in \mathcal{O}(\Omega)$ có một $g \in \mathcal{O}(V)$ với $g = f$ trên $W$.

Cho $f \in \mathcal{O}(\Omega)$. Tập $\Omega$ là **miền tồn tại** của $f$ nếu không có $V$ và $W$ nào thuộc loại này mà đối với riêng hàm $f$ này có một $g \in \mathcal{O}(V)$ với $g = f$ trên $W$.
:::

Mặc dù có chữ “miền”, $\Omega$ ở đây không nhất thiết liên thông. Tập rỗng và $\mathbb{C}^n$ là các miền chỉnh hình, vì đối với hai tập này không tồn tại $V$ và $W$. Nếu $\Omega$ là miền tồn tại của một hàm nào đó thì $\Omega$ là một miền chỉnh hình. Chiều ngược lại không hề hiển nhiên: trong định nghĩa thứ nhất, hàm không có thác triển có thể khác nhau với mỗi cặp $V, W$. Mục 3.5 chứng minh chiều ngược lại.

Hình Hartogs $H$ không là miền chỉnh hình, theo @thm:hart-figure với $V = \Delta^2$ và $W = H$. Tập $\mathbb{C}^2 \setminus \{0\}$ cũng không là miền chỉnh hình, theo phần 2 của @cor:hart-isolated.

## Mảnh có vai trò quyết định

Bổ đề sau được dùng trong mỗi chứng minh có $V$ và $W$. Bổ đề cho ta một điểm mà tại đó thác triển vượt qua biên.

::: lemma lem:dhol-boundary (Điểm biên) {lean="none: thư viện không có bổ đề này"}
Cho $\Omega$, $V$ và $W$ là các tập mở có tính chất 1 và 2 của @def:dhol-domain. Cho $C$ là một thành phần liên thông của $V \cap \Omega$ cắt $W$.

1. Nếu $f \in \mathcal{O}(\Omega)$, $g \in \mathcal{O}(V)$ và $g = f$ trên $W$, thì $g = f$ trên $C$.
2. Có một điểm $p \in V \cap \partial C$, và mỗi điểm như vậy đều thỏa mãn $p \notin \Omega$.
3. Cho $P \subseteq V$ là một đa đĩa có tâm là một điểm $p$ như vậy. Khi đó $P$ và $P \cap C$ cũng có tính chất 1 và 2. Nếu $f$ và $g$ như trong phần 1 thì hạn chế của $g$ trên $P$ trùng với $f$ trên $P \cap C$.
:::

::: proof
*Phần 1.* Tập $C$ là một miền, và $f = g$ trên tập mở khác rỗng $C \cap W$. Áp dụng @thm:hsev-identity.

*Phần 2.* Tập $C$ mở, khác rỗng và khác $V$, vì $V \not\subseteq \Omega$. Do $V$ liên thông nên $C$ không đóng trong $V$. Vậy có $p \in V$ thuộc bao đóng của $C$ với $p \notin C$. Bây giờ cho $p$ là một điểm bất kỳ của $V \cap \partial C$, và giả sử $p \in \Omega$. Khi đó $p$ thuộc một thành phần $C'$ của $V \cap \Omega$. Thành phần này là một lân cận của $p$ nên cắt $C$. Hai thành phần cắt nhau thì bằng nhau. Do đó $p \in C' = C$, nhưng tập mở $C$ không chứa điểm biên nào của chính nó.

*Phần 3.* Đa đĩa $P$ liên thông và chứa $p \notin \Omega$. Đa đĩa này cắt $C$, vì $p$ là một điểm biên của $C$. Phần còn lại là phần 1.
:::

Theo phần 3, trong @def:dhol-domain ta có thể chỉ xét các đa đĩa $V$. Khi đó định nghĩa vẫn có cùng ý nghĩa.

::: example ex:dhol-slit (Đĩa bị rạch)
Cho $\Omega = \Delta \setminus [0, 1)$, và cho $f(z) = \sqrt z$ là nhánh có $0 < \arg z < 2\pi$. Lấy đĩa $V = D(\frac12, \frac14)$. Khi đó $V \cap \Omega$ có hai thành phần liên thông, là nửa trên và nửa dưới của $V$. Trên $V$, gọi $g$ là nhánh của căn có $g(\frac12) > 0$. Ở nửa trên $g = f$, còn ở nửa dưới $g = -f$. Vậy không có hàm chỉnh hình nào trên $V$ trùng với $f$ trên toàn bộ $V \cap \Omega$: theo phần 1 của bổ đề, hàm đó sẽ bằng $g$ và cũng bằng $-g$. Nếu trong định nghĩa ta đòi hỏi $W = V \cap \Omega$ thì có vẻ như $f$ dừng lại ở vết rạch. Với định nghĩa của ta, $\Omega$ không là miền tồn tại của $\sqrt z$: lấy $W$ trong nửa trên.

Tuy vậy, $\Omega$ vẫn là một miền chỉnh hình, như ta chứng minh ngay sau đây.
:::

## Các tập trong mặt phẳng và các tích

::: proposition prop:dhol-first (Những miền chỉnh hình đầu tiên) {lean="none: thư viện không có mệnh đề này"}
1. Mỗi tập con mở của $\mathbb{C}$ là một miền chỉnh hình.
2. Nếu $\Omega_1 \subseteq \mathbb{C}^m$ và $\Omega_2 \subseteq \mathbb{C}^n$ là các miền chỉnh hình thì $\Omega_1 \times \Omega_2 \subseteq \mathbb{C}^{m+n}$ cũng là miền chỉnh hình.
:::

::: proof
*Phần 1.* Cho $\Omega \subseteq \mathbb{C}$ là tập mở, và giả sử có $V$ và $W$ như trong @def:dhol-domain sao cho mọi hàm đều thác triển được. Lấy $C$ và $p$ từ @lem:dhol-boundary. Vì $p \notin \Omega$ nên hàm $f(z) = \frac{1}{z - p}$ chỉnh hình trên $\Omega$. Vậy có $g \in \mathcal{O}(V)$ với $g = f$ trên $C$. Hàm $g$ liên tục tại $p$ nên bị chặn gần $p$. Nhưng $f$ không bị chặn trên $C$ gần $p$, vì $p$ là một điểm biên của $C$. Ta gặp mâu thuẫn.

*Phần 2.* Đặt $\Omega = \Omega_1 \times \Omega_2$, và giả sử có $V$ và $W$ như trong định nghĩa sao cho mọi hàm trên $\Omega$ đều thác triển được. Theo phần 3 của bổ đề, ta có thể lấy một đa đĩa $P$ thay cho $V$. Tâm $p = (p_1, p_2)$ của đa đĩa này không thuộc $\Omega$. Vậy $p_1 \notin \Omega_1$ hoặc $p_2 \notin \Omega_2$. Hai trường hợp tương tự nhau, và ta xét trường hợp thứ nhất. Viết $P = P_1 \times P_2$ với các đa đĩa $P_1 \subseteq \mathbb{C}^m$ và $P_2 \subseteq \mathbb{C}^n$, rồi chọn một điểm $(a, b) \in P \cap C$. Đặt $W_1 = \{ z \in P_1 : (z, b) \in C \}$. Tập này mở, chứa $a$, và là tập con của $P_1 \cap \Omega_1$. Đa đĩa $P_1$ liên thông và chứa $p_1 \notin \Omega_1$. Bây giờ cho $f \in \mathcal{O}(\Omega_1)$. Khi đó $F(z, w) = f(z)$ chỉnh hình trên $\Omega$, nên có $G \in \mathcal{O}(P)$ với $G = F$ trên $P \cap C$. Hàm $g(z) = G(z, b)$ chỉnh hình trên $P_1$ và bằng $f$ trên $W_1$. Vậy $\Omega_1$ không là miền chỉnh hình, mâu thuẫn.
:::

Bằng quy nạp, mỗi đa đĩa là một miền chỉnh hình, và mỗi tích của các tập mở trong mặt phẳng cũng vậy. Với song đĩa, ta còn biết được một hàm.

::: example ex:dhol-bidisc (Một hàm cho song đĩa)
Cho $h$ là hàm ở @eq:dhol-gap. Khi đó $\Delta^2$ là miền tồn tại của $f(z, w) = h(z) + h(w)$. Giả sử $V$, $W$ và $g$ mâu thuẫn với khẳng định này. Theo @lem:dhol-boundary, ta có thể giả sử $V = P_1 \times P_2$ là một song đĩa có tâm $(p_1, p_2) \notin \Delta^2$ là một điểm biên của $\Delta^2$. Ta xét trường hợp $\lvert p_1 \rvert = 1$. Trường hợp kia tương tự. Như trong chứng minh vừa rồi, có một $b \in P_2 \cap \Delta$ sao cho $z \mapsto g(z, b) - h(b)$ chỉnh hình trên đĩa $P_1$ và bằng $h$ trên một tập con mở khác rỗng. Tập $P_1 \cap \Delta$ lồi, nên hai hàm trùng nhau trên tập này. Nhưng $h$ không bị chặn trên $P_1 \cap \Delta$ gần những điểm của đường tròn đơn vị mà tại đó $h$ dần tới $\infty$, và các điểm này trù mật trên đường tròn. Ta gặp mâu thuẫn.
:::

Vậy song đĩa có một hàm dừng lại ở toàn bộ biên, còn hình cầu ít nhất có một hàm cho mỗi điểm biên. Đối với vỏ cầu và hình Hartogs thì không có hàm nào như vậy. Mục tiếp theo tìm ra sự khác biệt ngay bên trong $\Omega$.

::: check chk:dhol-definitions
1. Với $\Omega = \Delta \setminus [0, 1)$ và $f = \sqrt z$, chọn $V = D(\frac12, \frac14)$ và lấy nửa dưới của $V$ làm $W$. Hàm $g$ nào chỉ ra rằng $\Omega$ không là miền tồn tại của $f$?
2. Tập $\Delta \cup D(3, 1)$ có là miền chỉnh hình không? Tập này có liên thông không?
3. Tập $\Omega = \Delta \times (\mathbb{C} \setminus \{0\})$ là một miền chỉnh hình theo @prop:dhol-first. Nêu một hàm trên $\Omega$ không thác triển được đến $(0, 0)$.
:::
