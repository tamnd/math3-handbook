---
title: "Tập sáng tạo và tập sản sinh"
source: content/F5-computability/11-turing-degrees/02-tdeg-creative.md
source_hash: "52df77af"
translator: agent
reviewed_by: ""
---

$\overline{K}$ không là c.e., và chứng minh cho thấy nhiều hơn thế. Với mỗi tập c.e. $W_e$ nằm trong $\overline{K}$, số $e$ là một phần tử của $\overline{K}$ mà $W_e$ bỏ sót. Post gọi một tập c.e. có phần bù mang tính chất này là sáng tạo [@post1944].

::: definition def:tdeg-creative (Tập sản sinh và tập sáng tạo)
Một tập $Y \subseteq \mathbb{N}$ là **sản sinh** nếu có một hàm tính được toàn phần $p$ sao cho với mọi $e$:
$$ W_e \subseteq Y \implies p(e) \in Y \setminus W_e . $$
Một hàm $p$ như vậy là một *hàm sản sinh* của $Y$. Một tập c.e. $C$ là **sáng tạo** nếu $\overline{C}$ là sản sinh.
:::

::: lean def:tdeg-creative
:::

Một tập sản sinh $Y$ không là c.e.: nếu $Y = W_e$, thì $p(e) \in Y \setminus W_e = \emptyset$. Vậy một tập sáng tạo không quyết định được (@thm:cenum-complement). @fig:tdeg-productive vẽ định nghĩa này.

::: figure fig:tdeg-productive {fig=f5-tdeg-productive width=0.8}
Một tập sản sinh $Y$ nằm trong $\mathbb{N}$. Với mỗi tập c.e. $W_e \subseteq Y$, hàm sản sinh cho một số $p(e)$ thuộc $Y$ nằm ngoài $W_e$. Với $Y = \overline{K}$ ta có thể lấy $p(e) = e$.
:::

::: proposition prop:tdeg-k-creative ($K$ là sáng tạo)
1. $K$ là sáng tạo, với hàm sản sinh $p(e) = e$ của $\overline{K}$.
2. Nếu $Y$ là sản sinh và $Y \le_m Z$, thì $Z$ là sản sinh. Vậy nếu $C$ là sáng tạo, $D$ là c.e. và $C \le_m D$, thì $D$ là sáng tạo.
:::

::: proof
1. $K$ là c.e. theo @prop:cenum-k-ce. Cho $W_e \subseteq \overline{K}$. Nếu $e \in W_e$, thì $\varphi_e(e)$ xác định, nên $e \in K$, mâu thuẫn với $W_e \subseteq \overline{K}$. Vậy $e \notin W_e$, và $e \notin K$ theo cùng tương đương $e \in W_e \iff e \in K$.
2. Cho $f$ quy dẫn $Y$ về $Z$, và cho $p$ là hàm sản sinh của $Y$. Theo định lý s-m-n (@thm:halt-smn) có một hàm tính được toàn phần $g$ sao cho $P_{g(e)}$ trên $x$ chạy $P_e$ trên $f(x)$. Khi đó $W_{g(e)} = f^{-1}(W_e)$. Cho $W_e \subseteq Z$. Khi đó $W_{g(e)} \subseteq f^{-1}(Z) = Y$, nên $z = p(g(e))$ nằm trong $Y \setminus W_{g(e)}$. Do đó $f(z) \in Z$, và $f(z) \notin W_e$, vì $z \notin f^{-1}(W_e)$. Vậy $f \circ p \circ g$ là hàm sản sinh của $Z$. Với khẳng định thứ hai, $\overline{C} \le_m \overline{D}$ theo @prop:rice-transitive.
:::

::: lean prop:tdeg-k-creative
:::

Vậy mọi tập c.e. $D$ với $K \le_m D$ đều là sáng tạo, chẳng hạn $K_0$. Kết quả tiếp theo tìm các tập sáng tạo trong logic.

::: proposition prop:tdeg-theory-creative (Các định lý tạo thành một tập sáng tạo) {lean="none: Mathlib không có hệ chứng minh cho logic bậc nhất"}
Cho $T \supseteq \mathsf{Q}$ là một lý thuyết nhất quán trong $\mathcal{L}_A$ với một tập tiên đề c.e. Khi đó tập $\mathrm{Thm}_T$ các mã của các định lý của $T$ là sáng tạo.
:::

::: proof
$\mathrm{Thm}_T$ là c.e. theo @thm:cenum-theories. Đặt $A = \{ d : \varphi_d(d) = 0 \}$ và $B = \{ d : \varphi_d(d) = 1 \}$. Chúng là c.e. và rời nhau, nên @prop:ginc-rosser cho một công thức $\alpha(x)$ với $\mathsf{Q} \vdash \alpha(\bar{d})$ khi $d \in A$ và $\mathsf{Q} \vdash \neg \alpha(\bar{d})$ khi $d \in B$. Cho chương trình $P_{f(z, e)}$, trên mọi đầu vào, liệt kê $W_e$ và $\mathrm{Thm}_T$ luân phiên và chờ mã của $\alpha(\bar{z})$. Nếu mã xuất hiện trong $W_e$ trước, nó xuất ra $0$; nếu mã xuất hiện trong $\mathrm{Thm}_T$ trước, nó xuất ra $1$. Theo định lý s-m-n, $f$ là toàn phần và tính được. @prop:cenum-parameters cho một hàm tính được toàn phần $n$ với $\varphi_{n(e)} = \varphi_{f(n(e), e)}$. Đặt $d = n(e)$, và cho $p(e)$ là mã của $\alpha(\bar{d})$.

Cho $W_e \subseteq \overline{\mathrm{Thm}_T}$. Nếu $p(e) \in W_e$, thì mã không xuất hiện trong $\mathrm{Thm}_T$, nên $\varphi_d(d) = 0$. Khi đó $d \in A$, và $T \vdash \alpha(\bar{d})$, nên $p(e) \in \mathrm{Thm}_T$, mâu thuẫn. Nếu $p(e) \in \mathrm{Thm}_T$, thì mã không xuất hiện trong $W_e$, nên $\varphi_d(d) = 1$. Khi đó $d \in B$, và $T$ chứng minh cả $\alpha(\bar{d})$ lẫn $\neg \alpha(\bar{d})$, trái với tính nhất quán. Vậy $p(e) \in \overline{\mathrm{Thm}_T} \setminus W_e$.
:::

Điều này làm sắc nét @thm:ginc-undecidable: theo định lý tiếp theo, $\mathrm{Thm}_T$ khó như $K$.

::: theorem thm:tdeg-myhill-creative (Myhill) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Một tập sáng tạo $C$ là đầy đủ $1$: $A \le_1 C$ với mọi tập c.e. $A$. Vậy với một tập c.e. $C$ các điều sau tương đương: $C$ là sáng tạo, $K \le_m C$, và $K \le_1 C$.
:::

Trước hết ta làm cho hàm sản sinh trở thành đơn ánh. Theo định lý s-m-n có một hàm tính được toàn phần $g$ với $W_{g(e)} = W_e \cup \{ p(e) \}$. Nếu $W_e \subseteq Y$, thì bằng quy nạp theo $k$, $W_{g^k(e)} = W_e \cup \{ p(g^j(e)) : j < k \} \subseteq Y$ với mọi $k$. Mỗi $p(g^k(e))$ nằm trong $Y \setminus W_{g^k(e)}$, nên các giá trị này đôi một khác nhau và nằm trong $Y \setminus W_e$.

::: lemma lem:tdeg-injective (Một hàm sản sinh đơn ánh) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mọi tập sản sinh $Y$ đều có một hàm sản sinh đơn ánh.
:::

::: proof
Cho $p$ là hàm sản sinh của $Y$, và $g$ như trên. Định nghĩa $q(e)$ bằng đệ quy theo $e$: $q(e)$ là giá trị đầu tiên trong $p(e), p(g(e)), \dots, p(g^e(e))$ không nằm trong số $q(0), \dots, q(e - 1)$. Nếu không có giá trị nào như vậy, $q(e)$ là số nhỏ nhất không nằm trong số $q(0), \dots, q(e - 1)$. Khi đó $q$ là toàn phần, tính được và đơn ánh. Nếu $W_e \subseteq Y$, thì $e + 1$ giá trị đó khác nhau, nên một trong chúng không nằm trong số $e$ giá trị trước đó của $q$, và $q(e)$ là một giá trị $p(g^k(e)) \in Y \setminus W_e$.
:::

::: proof (Chứng minh @thm:tdeg-myhill-creative)
Cho $p$ là một hàm sản sinh đơn ánh của $\overline{C}$, và cho $A$ là c.e. Theo định lý s-m-n có một hàm tính được toàn phần $f$ sao cho $P_{f(z, y)}$ trên $x$ chờ cho tới khi $y$ xuất hiện trong $A$, rồi dừng nếu $x = p(z)$ và lặp mãi trong trường hợp ngược lại. Vậy $W_{f(z, y)} = \{ p(z) \}$ nếu $y \in A$, và $W_{f(z, y)} = \emptyset$ nếu $y \notin A$. Lấy $n$ từ @prop:cenum-parameters, sao cho $W_{n(y)} = W_{f(n(y), y)}$. Chứng minh của nó cho $n(y) = d(v(y))$, trong đó $d$ và $y \mapsto v(y) = s^1_1(b, y)$ là đơn ánh (@exr:halt-smn-length). Vậy $h = p \circ n$ là toàn phần, tính được và đơn ánh.

Nếu $y \notin A$, thì $W_{n(y)} = \emptyset \subseteq \overline{C}$, nên $h(y) \in \overline{C}$. Nếu $y \in A$, thì $W_{n(y)} = \{ h(y) \}$. Nếu $h(y) \in \overline{C}$, thì $W_{n(y)} \subseteq \overline{C}$, nên $h(y) \notin W_{n(y)}$, mâu thuẫn. Vậy $h(y) \in C$. Do đó $h$ là một phép quy dẫn một-một từ $A$ về $C$.

Với sự tương đương: một tập sáng tạo là đầy đủ $1$, nên $K \le_1 C$; $K \le_1 C$ cho $K \le_m C$; và $K \le_m C$ với $C$ là c.e. làm cho $C$ là sáng tạo theo @prop:tdeg-k-creative.
:::

::: check chk:tdeg-creative
1. $\mathbb{N}$ có là sản sinh không? Còn $\emptyset$ thì sao?
2. Chứng minh của @prop:tdeg-theory-creative dùng tính nhất quán của $T$ ở đâu?
3. Trong @lem:tdeg-injective, vì sao các giá trị $p(g^k(e))$ khác nhau khi $W_e \subseteq Y$?
:::
