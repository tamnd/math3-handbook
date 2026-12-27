---
title: "Các mô hình của số học"
source: content/F8-model-theory/08-omitting-types/09-omty-arithmetic.md
source_hash: "8a08440c"
translator: agent
reviewed_by: ""
---

Chương này đã bắt đầu với số học đúng. Mục này trở lại với các mô hình của $\mathsf{PA}$ (@def:pa-peano-arithmetic) và dùng định lý bỏ qua kiểu để dựng các mở rộng có một hình dạng định trước. Sau đó, mục này xét một mô hình trong đó câu Gödel là sai.

## Mở rộng về cuối

Cho $\mathfrak{M} \preccurlyeq \mathfrak{N}$ là các mô hình của $\mathsf{PA}$. Khi đó $\mathfrak{N}$ là một **mở rộng về cuối** của $\mathfrak{M}$ nếu mỗi phần tử của $N \setminus M$ nằm trên mỗi phần tử của $M$. Một cách tương đương, nếu $b \in N$, $a \in M$ và $b < a$, thì $b \in M$. Theo phần 2 của @prop:pa-standard-initial, mỗi mô hình của số học đúng là một mở rộng về cuối của mô hình chuẩn, nếu ta đồng nhất mô hình chuẩn với phần chuẩn như trong Mục 8.1.

Chứng minh của định lý cần một nguyên lý chuồng bồ câu bên trong một mô hình. Trong nguyên lý này, $\psi(x, y)$ là một $\mathcal{L}_A$-công thức có tham số từ $M$. Vì các tiên đề quy nạp trong @def:pa-induction-schema bắt đầu bằng $\forall y_1 \cdots \forall y_m$, các tiên đề ấy cũng đúng trong $\mathfrak{M}$ đối với các công thức có tham số.

::: lemma lem:omty-pigeonhole (Nguyên lý chuồng bồ câu trong một mô hình)
Cho $\mathfrak{M} \models \mathsf{PA}$, cho $\psi(x, y)$ là một $\mathcal{L}_A$-công thức có tham số từ $M$, và cho $z \in M$. Giả sử $\mathfrak{M} \models \forall b \, \exists y > b \, \exists x < z \, \psi(x, y)$. Khi đó $\mathfrak{M} \models \exists x < z \, \forall b \, \exists y > b \, \psi(x, y)$.
:::

::: proof
Gọi $\theta(z)$ là công thức $\forall b \, \exists y > b \, \exists x < z \, \psi \to \exists x < z \, \forall b \, \exists y > b \, \psi$. Ta chứng minh $\mathfrak{M} \models \theta(z)$ với mọi $z$ bằng quy nạp trong $\mathfrak{M}$. Ta dùng các phần của @prop:pa-order, vốn đúng trong $\mathfrak{M}$.

*Bước cơ sở.* Không $x$ nào thỏa mãn $x < 0$: theo phần 4, $0 \leq x$, và cùng với $x < 0$, phần 1 cho $x < x$. Vậy giả thiết của $\theta(0)$ là sai, và $\theta(0)$ đúng.

*Bước quy nạp.* Giả sử $\theta(z)$ và giả thiết của $\theta(S(z))$ đều đúng. Theo phần 3, $x < S(z)$ có nghĩa là $x < z$ hoặc $x = z$. Nếu $\forall b \, \exists y > b \, \psi(z, y)$ đúng, thì ta chọn được $x = z$, vì $z < S(z)$ theo phần 3. Nếu công thức này không đúng, ta lấy $b_0$ thỏa mãn $\neg \psi(z, y)$ với mọi $y > b_0$. Với $b$ cho trước, đặt $b' = \max(b, b_0)$; phần tử này tồn tại theo phần 2. Giả thiết cho ta $y > b'$ và $x < S(z)$ thỏa mãn $\psi(x, y)$. Ở đây $x \neq z$, vì $y > b_0$, nên $x < z$, và $y > b$ theo phần 1. Vậy giả thiết của $\theta(z)$ đúng, và $\theta(z)$ cho ta một $x < z$, với $x < S(z)$ theo phần 1.
:::

::: theorem thm:omty-end-extension (MacDowell và Specker)
Mỗi mô hình đếm được $\mathfrak{M}$ của $\mathsf{PA}$ có một mở rộng sơ cấp về cuối thực sự và đếm được [@macdowellspecker1961].
:::

::: proof
Cho $c$ là một hằng mới, và đặt $T = \operatorname{Th}(\mathfrak{M}_M) \cup \{m < c : m \in M\}$ trong ngôn ngữ đếm được $\mathcal{L}_A(M) \cup \{c\}$. Một phần hữu hạn của $T$ đúng trong $\mathfrak{M}_M$ khi $c$ nằm trên hữu hạn phần tử $m$ mà phần ấy nhắc đến, nên $T$ có một mô hình theo @thm:lsk-compactness. Với $a \in M$, đặt
$$ \Sigma_a(x) = \{x < a\} \cup \{x \neq m : m \in M\} . $$
Nếu $\Sigma_a$ không phải là một kiểu bộ phận của $T$, thì mỗi mô hình của $T$ bỏ qua $\Sigma_a$. Ta chỉ ra rằng không $\Sigma_a$ nào là cô lập trên $T$. Giả sử $\varphi(x, c)$ cô lập $\Sigma_a$, trong đó $\varphi(x, y)$ là một $\mathcal{L}_A$-công thức có tham số từ $M$.

*Bước 1.* Gọi $Y$ là tập các $y \in M$ thỏa mãn $\mathfrak{M} \models \exists x < a \, \varphi(x, y)$. Giả sử với một $b \in M$ nào đó, không phần tử nào của $Y$ nằm trên $b$. Khi đó câu $\forall y > b \, \neg \exists x < a \, \varphi(x, y)$ thuộc $\operatorname{Th}(\mathfrak{M}_M)$, và $b < c$ thuộc $T$. Vậy $T \models \neg \exists x < a \, \varphi(x, c)$. Cùng với $T \models \forall x \, (\varphi(x, c) \to x < a)$, ta được $T \models \neg \exists x \, \varphi(x, c)$. Nhưng $T \cup \{\exists x \, \varphi(x, c)\}$ có một mô hình. Vậy $\mathfrak{M} \models \forall b \, \exists y > b \, \exists x < a \, \varphi(x, y)$.

*Bước 2.* Theo @lem:omty-pigeonhole với $z = a$, có một $m < a$ trong $M$ thỏa mãn $\mathfrak{M} \models \forall b \, \exists y > b \, \varphi(m, y)$.

*Bước 3.* Lấy một phần hữu hạn của $T \cup \{\varphi(m, c)\}$. Phần này chỉ nhắc đến hữu hạn câu $m_i < c$, và theo Bước 2, có một $y \in M$ nằm trên mọi $m_i$ và thỏa mãn $\mathfrak{M} \models \varphi(m, y)$. Khi $c$ được diễn giải là $y$, cấu trúc $\mathfrak{M}_M$ thỏa mãn phần hữu hạn này. Vậy $T \cup \{\varphi(m, c)\}$ có một mô hình theo @thm:lsk-compactness. Nhưng $T \models \forall x \, (\varphi(x, c) \to x \neq m)$, nên $T \models \neg \varphi(m, c)$. Đây là một mâu thuẫn.

Có đếm được phần tử $a \in M$. Theo @thm:omty-omitting-types, áp dụng cho các $\Sigma_a$ là kiểu bộ phận của $T$, lý thuyết $T$ có một mô hình đếm được $\mathfrak{N}'$ bỏ qua mỗi $\Sigma_a$. Thu hẹp của $\mathfrak{N}'$ về $\mathcal{L}_A(M)$ là một mô hình của $\operatorname{Th}(\mathfrak{M}_M)$, nên theo @prop:mstr-diagram ta có thể lấy $\mathfrak{N}$, thu hẹp về $\mathcal{L}_A$, sao cho $\mathfrak{M} \preccurlyeq \mathfrak{N}$. Phần tử $c^{\mathfrak{N}'}$ nằm trên $M$, nên mở rộng này là thực sự. Nếu $b \in N$ và $b < a \in M$, thì $b$ không thực hiện $\Sigma_a$, nên $b \in M$.
:::

Hãy so sánh với @ex:omty-arithmetic-omit. Ở đó, kiểu của một phần tử mới nằm dưới hằng mới $c$ là cô lập, nhờ công thức $S(x) = c$. Ở đây cận $a$ là một phần tử cũ, và không công thức nào có thể cô lập kiểu này. @fig:omty-end-extension cho thấy mở rộng ấy.

::: figure fig:omty-end-extension {fig=f8-omty-end-extension width=0.85}
Một mở rộng sơ cấp về cuối thực sự. Mô hình cũ $\mathfrak{M}$ là một đoạn đầu của $\mathfrak{N}$. Các phần tử mới, trong đó có giá trị của $c$, đều nằm trên $M$. Không phần tử mới nào rơi vào một khoảng trống dưới một phần tử cũ $a$, vì $\mathfrak{N}$ bỏ qua mỗi kiểu $\Sigma_a$.
:::

Ta có thể dùng định lý này lặp đi lặp lại dọc theo các số thứ tự đếm được.

::: corollary cor:omty-omega-one-like (Một mô hình có cỡ aleph một)
Có một mô hình của $\mathsf{PA}$ có cỡ $\aleph_1$ trong đó dưới mỗi phần tử có đếm được phần tử.
:::

::: proof
Đặt $\mathfrak{M}_0 = \mathfrak{N}$. Với một số thứ tự đếm được $\alpha$, cho $\mathfrak{M}_{\alpha+1}$ là một mở rộng sơ cấp về cuối thực sự và đếm được của $\mathfrak{M}_\alpha$ (@thm:omty-end-extension). Với một số thứ tự giới hạn $\lambda < \omega_1$, gọi $\mathfrak{M}_\lambda$ là hợp của các $\mathfrak{M}_\alpha$ với $\alpha < \lambda$. Hợp này đếm được theo @thm:crd-union-bound. Bằng quy nạp theo $\beta$, $\mathfrak{M}_\beta$ là một mở rộng sơ cấp về cuối của $\mathfrak{M}_\alpha$ với mọi $\alpha < \beta$. Tại các số thứ tự giới hạn, @thm:mstr-elementary-chain cho ta phần về tính sơ cấp. Một phần tử của $\mathfrak{M}_\lambda$ nằm dưới $a \in M_\alpha$ thì thuộc một $M_\gamma$ nào đó với $\alpha \leq \gamma < \lambda$, nên thuộc $M_\alpha$ theo giả thiết quy nạp.

Gọi $\mathfrak{M}$ là hợp của mọi $\mathfrak{M}_\alpha$, với $\alpha < \omega_1$. Hợp này là một mô hình của $\mathsf{PA}$ theo @thm:mstr-elementary-chain. Mỗi bước thêm một phần tử mới, nên $|M| \geq \aleph_1$. Theo @thm:crd-union-bound và @thm:crd-hessenberg, $|M| \leq \aleph_1 \cdot \aleph_0 = \aleph_1$. Mỗi $a \in M$ thuộc một $M_\alpha$ nào đó, và cùng lập luận như trên chỉ ra rằng mọi phần tử nằm dưới $a$ đều thuộc tập đếm được $M_\alpha$.
:::

Định lý đi lên của Löwenheim và Skolem cho ta các mô hình có cỡ $\aleph_1$, nhưng trong một mô hình như vậy, tập các phần tử nằm dưới một phần tử có thể không đếm được. Thay vào đó, hệ quả này cho ta một mô hình dài và mảnh.

## Một mô hình trong đó câu Gödel sai

Gọi $G$ là câu Gödel $G_{\mathsf{PA}}$ trong Chương 11 của F2, với $\mathsf{Q} \vdash G \leftrightarrow \neg \mathrm{Prov}_{\mathsf{PA}}(\overline{\ulcorner G \urcorner})$ (@def:inc-provability-predicate).

::: proposition prop:omty-not-godel (Một mô hình của phủ định của câu Gödel)
1. Lý thuyết $\mathsf{PA} \cup \{\neg G\}$ có một mô hình đếm được.
2. Mỗi mô hình của $\mathsf{PA} \cup \{\neg G\}$ là không chuẩn.
3. Trong mỗi mô hình $\mathfrak{M}$ của $\mathsf{PA} \cup \{\neg G\}$, có một $c$ thỏa mãn $\mathfrak{M} \models \mathrm{Prf}_{\mathsf{PA}}[c, \ulcorner G \urcorner]$, và mỗi $c$ như vậy là không chuẩn.
:::

::: proof
1. Cấu trúc $\mathfrak{N}$ là một mô hình của $\mathsf{PA}$, nên $\mathsf{PA}$ phi mâu thuẫn theo @cor:fnd-consistent-if-model. Theo phần 1 của @thm:inc-first, $\mathsf{PA} \nvdash G$. Vậy $\mathsf{PA} \cup \{\neg G\}$ phi mâu thuẫn, và có một mô hình theo @cor:henk-strong-completeness. Các mô hình của lý thuyết này đều vô hạn, nên @thm:mstr-downward cho ta một mô hình đếm được.
2. Theo phần 1 của @thm:inc-first, $\mathfrak{N} \models G$. Vậy một mô hình của $\neg G$ không đẳng cấu với $\mathfrak{N}$, và mô hình ấy là không chuẩn theo phần 3 của @prop:pa-standard-initial.
3. Lý thuyết $\mathsf{PA}$ chứng minh các tiên đề của $\mathsf{Q}$, nên $\mathfrak{M}$ thỏa mãn các tiên đề ấy và $\neg G$, do đó $\mathfrak{M} \models \exists x \, \mathrm{Prf}_{\mathsf{PA}}(x, \overline{\ulcorner G \urcorner})$. Cho $c$ là một nhân chứng. Vì $\mathsf{PA} \nvdash G$, tính chất thứ hai nêu sau @def:inc-provability-predicate cho ta $\mathsf{Q} \vdash \neg \mathrm{Prf}_{\mathsf{PA}}(\bar{n}, \overline{\ulcorner G \urcorner})$ với mỗi $n \in \mathbb{N}$. Vậy $c$ không phải là giá trị của một số hạng số nào.
:::

Phần 3 trả lời mục 2 của @chk:inc-road. Phần tử $c$ “mã hóa một chứng minh của $G$” chỉ ở bên trong $\mathfrak{M}$. Phần tử này thỏa mãn công thức mà trong $\mathfrak{N}$ có nghĩa là “là mã của một phép suy dẫn”. Nhưng $c$ không chuẩn, nên $c$ không mã hóa một phép suy dẫn hữu hạn nào, và $\mathsf{PA}$ không chứng minh $G$.

Nói theo ngôn từ của chương này, đặt $T = \mathsf{PA} \cup \{\neg G\}$ và $\Sigma(x) = \{x \neq \bar{n} : n \in \mathbb{N}\}$. Công thức $\mathrm{Prf}_{\mathsf{PA}}(x, \overline{\ulcorner G \urcorner})$ cô lập $\Sigma$ trên $T$. Mỗi mô hình của $T$ có một phần tử thỏa mãn công thức này, và phần tử ấy thực hiện $\Sigma$. Đây lại chính là phần 2.

::: check chk:omty-arithmetic

1. Có phải các mở rộng sơ cấp về cuối thực sự của $\mathfrak{N}$ chính là các mô hình không chuẩn của số học đúng?
2. Trong chứng minh của @thm:omty-end-extension, vì sao $\Sigma_a$ không phải là một kiểu bộ phận của $T$ khi $a$ là phần tử chuẩn?
3. Mô hình trong @cor:omty-omega-one-like có phải là một mở rộng về cuối của mỗi $\mathfrak{M}_\alpha$ không?
:::
