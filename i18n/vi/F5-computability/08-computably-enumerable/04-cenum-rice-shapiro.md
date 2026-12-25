---
title: Định lý Rice-Shapiro
source: content/F5-computability/08-computably-enumerable/04-cenum-rice-shapiro.md
source_hash: "4b81429a"
translator: agent
reviewed_by: ""
---

Theo định lý Rice, không tập chỉ số không tầm thường nào quyết định được. Dù vậy, một số tập chỉ số vẫn là tập c.e. Tập $\{ e : W_e \ne \emptyset \}$ là một ví dụ: tìm trên các cặp $(x, t)$ một lần chạy của $P_e$ trên $x$ dừng sau $t$ bước. Tập $\{ e : \varphi_e(3) = 5 \}$ cũng vậy. Trong cả hai trường hợp, một phần hữu hạn của $\varphi_e$ đã cho thấy $e$ thuộc tập. Mục này chứng minh rằng mọi tập chỉ số c.e. đều hoạt động theo cách này.

::: definition def:cenum-index-ce (Hàm hữu hạn, lớp c.e.)
Một *hàm hữu hạn* là một hàm bộ phận $\theta \colon \mathbb{N} \rightharpoonup \mathbb{N}$ có miền xác định hữu hạn. Với các hàm bộ phận $\theta$ và $\psi$, $\theta \subseteq \psi$ nghĩa là $\psi(x) = \theta(x)$ với mỗi $x$ thuộc miền xác định của $\theta$. Một lớp $\mathcal{C}$ gồm các hàm bộ phận tính được một đối số là *c.e.* nếu tập chỉ số $\{ e : \varphi_e \in \mathcal{C} \}$ của nó là tập c.e.
:::

::: lean def:cenum-index-ce
:::

::: theorem thm:cenum-rice-shapiro (Định lý Rice-Shapiro) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\mathcal{C}$ là một lớp c.e. gồm các hàm bộ phận tính được. Khi đó với mọi hàm bộ phận tính được $\psi$,
$$ \psi \in \mathcal{C} \iff \theta \in \mathcal{C} \text{ for some finite } \theta \subseteq \psi . $$
:::

**Định lý Rice-Shapiro** mang tên Rice [@rice1956] và Shapiro [@shapiro1956]. @fig:cenum-rice-shapiro minh họa chiều từ trái sang phải trên một hàm.

::: figure fig:cenum-rice-shapiro {fig=f5-cenum-rice-shapiro width=0.9}
Hàm $\psi(x) = (x^2 + 3) \bmod 7$ với $x = 0, \dots, 9$, và lớp $\mathcal{C}$ gồm các hàm bộ phận nhận giá trị $0$. Tập chỉ số của nó là tập c.e.: tìm một đầu vào và một lần chạy cho kết quả $0$. Số $0$ đầu tiên của $\psi$ nằm tại $x = 2$, nên hàm hữu hạn $\theta$ với miền xác định $\{ 0, 1, 2 \}$, vẽ bằng điểm tô đặc, đã thuộc $\mathcal{C}$.
:::

::: proof
Cho $A = \{ e : \varphi_e \in \mathcal{C} \}$, là một tập c.e. Mỗi nửa của chứng minh giả sử nửa đó sai và dựng một phép quy dẫn $\overline{K} \le_m A$. Theo @prop:cenum-union, điều này làm $\overline{K}$ thành tập c.e., trái với @prop:cenum-k-ce.

($\Rightarrow$) Cho $\psi \in \mathcal{C}$, và giả sử không có hàm hữu hạn $\theta \subseteq \psi$ nào thuộc $\mathcal{C}$. Theo định lý s-m-n, có một hàm toàn phần tính được $g$ sao cho $P_{g(e)}$ trên $x$ làm như sau. Nó chạy $P_e$ trên $e$ trong $x$ bước. Nếu lần chạy đó đã dừng, nó lặp mãi; nếu chưa, nó tính $\psi(x)$. Nếu $e \notin K$, thì $\varphi_{g(e)} = \psi \in \mathcal{C}$. Nếu $P_e$ dừng trên $e$ sau $t$ bước, thì $\varphi_{g(e)}$ bằng $\psi$ trên các đầu vào $x < t$ và không xác định ở những chỗ khác. Đây là một hàm hữu hạn nằm dưới $\psi$, nên nó không thuộc $\mathcal{C}$. Do đó $e \in \overline{K} \iff g(e) \in A$.

($\Leftarrow$) Cho $\theta \subseteq \psi$ là hàm hữu hạn với $\theta \in \mathcal{C}$, và giả sử $\psi \notin \mathcal{C}$. Theo định lý s-m-n, có một hàm toàn phần tính được $g$ sao cho $P_{g(e)}$ trên $x$ cho kết quả $\theta(x)$ nếu $x$ thuộc miền xác định của $\theta$, và trong trường hợp ngược lại thì chạy $P_e$ trên $e$ rồi tính $\psi(x)$. Nếu $e \in K$, thì $\varphi_{g(e)} = \psi \notin \mathcal{C}$, vì $\theta \subseteq \psi$. Nếu $e \notin K$, thì $\varphi_{g(e)} = \theta \in \mathcal{C}$. Một lần nữa $e \in \overline{K} \iff g(e) \in A$.
:::

Định lý biến các câu hỏi về toàn bộ một hàm thành các câu hỏi về những mảnh hữu hạn. Bản thân các mảnh hữu hạn cũng tạo thành một tập c.e. (@exr:cenum-finite-codes). Những ứng dụng đầu tiên của định lý mang tính phủ định.

::: proposition prop:cenum-tot (Tính toàn phần, tính rỗng và tính hữu hạn)
Không tập nào trong các tập $\mathrm{Tot} = \{ e : \varphi_e \text{ is total} \}$, $\overline{\mathrm{Tot}}$, $E = \{ e : W_e = \emptyset \}$ và $\mathrm{Fin} = \{ e : W_e \text{ is finite} \}$ là tập c.e.
:::

::: proof
Hàm đồng nhất là toàn phần, còn không hàm hữu hạn nào toàn phần. Vậy lớp các hàm toàn phần vi phạm chiều từ trái sang phải, và $\mathrm{Tot}$ không là tập c.e. Ba lớp còn lại chứa hàm rỗng, là một phần hữu hạn của mọi hàm. Theo chiều từ phải sang trái, một lớp c.e. chứa hàm rỗng thì chứa mọi hàm bộ phận tính được. Không lớp nào trong ba lớp đó như vậy, vì hàm đồng nhất là toàn phần và có miền xác định vô hạn.
:::

::: lean prop:cenum-tot
:::

Vậy $\mathrm{Tot}$ không là tập c.e. và cũng không là tập đối c.e. Một phép quy dẫn $\mathrm{Tot} \le_m K$ sẽ làm $\mathrm{Tot}$ thành tập c.e. (@prop:cenum-union), và một phép quy dẫn về $\overline{K}$ sẽ làm nó thành tập đối c.e. Không phép nào tồn tại, và $\mathrm{Tot}$ khó hơn $K$ theo nghĩa đã hứa ở Chương 7. @fig:cenum-landscape đặt các tập của chương vào vị trí của chúng.

::: figure fig:cenum-landscape {fig=f5-cenum-landscape width=0.9}
Các tập c.e. và các tập đối c.e. Hai lớp giao nhau ở các tập quyết định được, như $\emptyset$ và tập các số chẵn. $K$ và $K_0$ là tập c.e. và không quyết định được, còn phần bù của chúng là tập đối c.e. và không là tập c.e. $E$ cũng vậy, với phần bù $\{ e : W_e \ne \emptyset \}$ là tập c.e. $\mathrm{Tot}$ và $\mathrm{Fin}$ không thuộc lớp nào.
:::

::: check chk:cenum-rice-shapiro
1. Tập $\{ e : 5 \in W_e \}$ là tập c.e. Những hàm hữu hạn nào đưa một hàm vào lớp của nó?
2. Vì sao $\{ e : \varphi_e \text{ is the constant } 0 \}$ không là tập c.e.?
3. $\mathrm{Fin}$ có là tập đối c.e. không?
:::
