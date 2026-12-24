---
title: "Các tập chỉ số trong phân cấp"
source: content/F5-computability/10-arithmetical-hierarchy/02-ahier-index-sets.md
source_hash: "3a163251"
translator: agent
reviewed_by: ""
---

Chương 8 đã chỉ ra rằng $\mathrm{Tot}$, $\overline{\mathrm{Tot}}$ và $\mathrm{Fin} = \{ e : W_e \text{ is finite} \}$ không là c.e. (@prop:cenum-tot). Mục này tìm mức của chúng.

::: definition def:ahier-complete (Tập đầy đủ)
Cho $\Gamma$ là $\Sigma_n$ hoặc $\Pi_n$. Một tập $A$ thuộc $\Gamma$ là **$\Gamma$-đầy đủ** nếu $B \le_m A$ với mọi $B$ thuộc $\Gamma$.
:::

::: lean def:ahier-complete
:::

Theo @exr:rice-k-complete, $K$ là $\Sigma_1$-đầy đủ, nên $\overline{K}$ là $\Pi_1$-đầy đủ. Với $\mathrm{Cof} = \{ e : W_e \text{ is cofinite} \}$,
$$ \begin{aligned} e \in \mathrm{Tot} &\iff \forall x \, \exists s \, T(e, x, s), \\ e \in \mathrm{Fin} &\iff \exists n \, \forall x \, \forall s \, (x < n \vee \neg T(e, x, s)), \\ e \in \mathrm{Cof} &\iff \exists n \, \forall x \, \exists s \, (x < n \vee T(e, x, s)). \end{aligned} $$
Vậy $\mathrm{Tot}$ là $\Pi_2$, $\mathrm{Fin}$ là $\Sigma_2$ sau khi thu gọn, và $\mathrm{Cof}$ là $\Sigma_3$.

::: theorem thm:ahier-tot (Tính toàn phần là $\Pi_2$-đầy đủ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
$\mathrm{Tot}$ là $\Pi_2$-đầy đủ. Vậy $\overline{\mathrm{Tot}}$ là $\Sigma_2$-đầy đủ.
:::

::: proof
Cho $A$ là $\Pi_2$, với $x \in A \iff \forall y \, \exists z \, R(x, y, z)$ và $R$ quyết định được. Hàm bộ phận $\psi(x, y) = \mu z \, R(x, y, z)$ tính được. Theo định lý s-m-n (@thm:halt-smn), có một hàm toàn phần tính được $f$ với $\varphi_{f(x)}(y) \simeq \psi(x, y)$. Khi đó $\varphi_{f(x)}$ toàn phần đúng khi $x \in A$, nên $A \le_m \mathrm{Tot}$ qua $f$.
:::

@fig:ahier-tot chạy chứng minh này trên $R(x, y, z) \iff x \cdot z = y$.

::: figure fig:ahier-tot {fig=f5-ahier-tot width=1.0}
Hàng $x$ cho thấy $\varphi_{f(x)}(y)$, số $z$ nhỏ nhất với $x \cdot z = y$, với $y = 0, \dots, 7$. Với $x = 1$, mọi phép tìm kiếm đều dừng. Với $x = 0$ và $x = 2$, phép tìm kiếm tại $y = 1$ không bao giờ dừng.
:::

::: proposition prop:ahier-fin (Tính hữu hạn là $\Sigma_2$-đầy đủ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
$\mathrm{Fin}$ là $\Sigma_2$-đầy đủ, và $\overline{\mathrm{Fin}}$ là $\Pi_2$-đầy đủ.
:::

::: proof
Cho $A$ là $\Sigma_2$, với $x \in A \iff \exists y \, \forall z \, R(x, y, z)$ và $R$ quyết định được. Theo định lý s-m-n, có một hàm toàn phần tính được $g$ sao cho $P_{g(x)}$ trên đầu vào $n$ lần lượt tìm, với $y = 0, 1, \dots, n$, một $z$ với $\neg R(x, y, z)$, và dừng khi mọi phép tìm kiếm đã kết thúc. Vậy $n \in W_{g(x)}$ đúng khi $\forall y \le n \, \exists z \, \neg R(x, y, z)$.

Nếu $x \in A$, lấy $y_0$ với $\forall z \, R(x, y_0, z)$. Với $n \ge y_0$, phép tìm kiếm cho $y_0$ không bao giờ kết thúc, nên $W_{g(x)} \subseteq \{ 0, \dots, y_0 - 1 \}$ hữu hạn. Nếu $x \notin A$, mỗi $y$ có một $z$ với $\neg R(x, y, z)$, nên $W_{g(x)} = \mathbb{N}$. Do đó $x \in A \iff g(x) \in \mathrm{Fin}$.
:::

::: proposition prop:ahier-cof (Tính đối hữu hạn) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
$\mathrm{Cof}$ là $\Sigma_3$-đầy đủ.
:::

Dạng ở trên đặt $\mathrm{Cof}$ vào $\Sigma_3$. Chứng minh rằng mọi tập $\Sigma_3$ quy dẫn về nó dựng $W_{g(x)}$ theo từng giai đoạn; xem [@soare2016]. Việc $\mathrm{Tot}$ không là $\Sigma_2$ cần đến tính thực sự của phân cấp (@sec:ahier-post).

::: check chk:ahier-index-sets
1. Hãy viết $E = \{ e : W_e = \emptyset \}$ bằng các lượng từ. Mức của nó là gì?
2. Trong chứng minh của @prop:ahier-fin, $W_{g(x)}$ là gì khi $R(x, y, z)$ sai với mọi $y$ và $z$?
3. Vì sao chứng minh của @thm:ahier-tot không chỉ ra rằng $\mathrm{Tot}$ cũng là $\Sigma_2$-đầy đủ?
:::
