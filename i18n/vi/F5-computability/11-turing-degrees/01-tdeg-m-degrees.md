---
title: "Các bậc m"
source: content/F5-computability/11-turing-degrees/01-tdeg-m-degrees.md
source_hash: "0fa729be"
translator: agent
reviewed_by: ""
---

Một phép quy dẫn so sánh hai tập. Các tập quy dẫn được về nhau thì khó như nhau, và ta gộp chúng vào một lớp.

::: definition def:tdeg-m-degree (Bậc m)
Các tập $A, B \subseteq \mathbb{N}$ là *tương đương m*, viết $A \equiv_m B$, nếu $A \le_m B$ và $B \le_m A$. **Bậc m** của $A$ là lớp $\deg_m(A) = \{ B : B \equiv_m A \}$. Ta viết $\deg_m(A) \le \deg_m(B)$ nếu $A \le_m B$. Theo cùng cách đó, $\le_1$ cho $A \equiv_1 B$ và các bậc $1$.
:::

::: lean def:tdeg-m-degree
:::

Theo @prop:rice-transitive, $\equiv_m$ có tính phản xạ và bắc cầu, và nó đối xứng do chính dạng của nó. Vậy nó là một quan hệ tương đương. Thứ tự được định nghĩa tốt: nếu $A \equiv_m A'$, $B \equiv_m B'$ và $A \le_m B$, thì $A' \le_m A \le_m B \le_m B'$. Chẳng hạn, $K \equiv_1 K_0$ theo @prop:rice-k-k0, nên $\deg_m(K) = \deg_m(K_0)$.

*Phép nối* của $A$ và $B$ là $A \oplus B = \{ 2x : x \in A \} \cup \{ 2x + 1 : x \in B \}$. Nó chứa một bản sao của $A$ trên các số chẵn và một bản sao của $B$ trên các số lẻ.

::: proposition prop:tdeg-m-order (Thứ tự của các bậc m)
1. Quan hệ $\le$ là một thứ tự bộ phận trên các bậc m.
2. $\deg_m(A \oplus B)$ là cận trên nhỏ nhất của $\deg_m(A)$ và $\deg_m(B)$.
3. $\deg_m(\emptyset) = \{ \emptyset \}$ và $\deg_m(\mathbb{N}) = \{ \mathbb{N} \}$. Nếu $A$ quyết định được và $B \ne \emptyset, \mathbb{N}$, thì $A \le_m B$.
4. Một tập tương đương m với một tập c.e. thì là c.e. Trong các bậc m của các tập c.e., $\deg_m(K)$ là lớn nhất.
:::

::: proof
1. Tính phản xạ và bắc cầu đến từ @prop:rice-transitive. Nếu $\deg_m(A) \le \deg_m(B) \le \deg_m(A)$, thì $A \equiv_m B$, nên hai bậc bằng nhau.
2. Các ánh xạ $x \mapsto 2x$ và $x \mapsto 2x + 1$ quy dẫn $A$ và $B$ về $A \oplus B$. Cho $f$ quy dẫn $A$ về $C$ và $g$ quy dẫn $B$ về $C$. Đặt $h(2x) = f(x)$ và $h(2x + 1) = g(x)$. Khi đó $h$ toàn phần và tính được, và $h$ quy dẫn $A \oplus B$ về $C$.
3. Nếu $f$ quy dẫn $B$ về $\emptyset$, thì $x \in B \iff f(x) \in \emptyset$, nên $B = \emptyset$. Trường hợp $\mathbb{N}$ cũng vậy. Bây giờ cho $b \in B$ và $c \notin B$. Ánh xạ $f(x) = b$ với $x \in A$ và $f(x) = c$ với $x \notin A$ là tính được, vì $A$ quyết định được, và nó quy dẫn $A$ về $B$.
4. Khẳng định thứ nhất là @prop:cenum-union. Mọi tập c.e. đều $\le_1 K$ theo @exr:rice-k-complete, và $K$ là c.e. (@prop:cenum-k-ce).
:::

::: lean prop:tdeg-m-order
:::

Vậy các bậc m của các tập quyết định được là $\{ \emptyset \}$, $\{ \mathbb{N} \}$ và một bậc cho mọi tập còn lại, bậc này nằm dưới mọi bậc trừ hai bậc đầu. @fig:tdeg-m-degrees vẽ một số bậc của tập sách. $K$ và $\overline{K}$ không so sánh được. Nếu $K \le_m \overline{K}$, thì $\overline{K} \le_m K$ theo @prop:rice-transitive, nên $\overline{K}$ sẽ là c.e. theo @prop:cenum-union, trái với @prop:cenum-k-ce. Trường hợp $\overline{K} \le_m K$ cũng vậy.

::: figure fig:tdeg-m-degrees {fig=f5-tdeg-m-degrees width=0.85}
Một số bậc m, với một mũi tên đi lên từ $\deg_m(A)$ tới $\deg_m(B)$ khi $A \le_m B$. Các mũi tên suy ra được từ các mũi tên khác bằng tính bắc cầu được bỏ đi. Các bậc của $\emptyset$ và $\mathbb{N}$ nằm ở dưới cùng và không so sánh được. Các số chẵn đại diện cho các tập quyết định được khác. $K$ và $\overline{K}$ không so sánh được, $K \oplus \overline{K}$ là phép nối của chúng, và $\mathrm{Tot}$ nằm trên tất cả các bậc đó theo @thm:ahier-tot.
:::

::: check chk:tdeg-m-degrees
1. $\{ 0 \}$ có tương đương m với tập các số chẵn không?
2. $K \oplus \overline{K}$ có phải là c.e. không?
3. Vì sao phần 3 của @prop:tdeg-m-order cần $B \ne \emptyset, \mathbb{N}$?
:::
