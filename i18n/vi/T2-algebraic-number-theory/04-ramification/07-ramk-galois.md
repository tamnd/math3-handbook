---
title: "Các mở rộng Galois"
source: content/T2-algebraic-number-theory/04-ramification/07-ramk-galois.md
source_hash: "c7a5b5a7"
translator: agent
reviewed_by: ""
---

Trong một trường bậc hai, mọi nguyên tố trên $p$ có cùng $e$ và cùng $f$. Trong $\mathbb{Q}(\sqrt[3]{2})$ điều này sai với $p = 5$. Khác biệt là một trường bậc hai là Galois trên $\mathbb{Q}$. Trong một mở rộng Galois, nhóm chuyển các nguyên tố trên $p$ sang nhau, và nhóm con giữ một trong các nguyên tố đó tại chỗ chứa đựng các số $e$ và $f$.

## Nhóm hoán vị các nguyên tố

Cho $L/K$ là một mở rộng Galois của các trường số với nhóm $G$. Với $\sigma \in G$ ta có $\sigma(\mathcal{O}_L) = \mathcal{O}_L$, vì $\sigma$ giữ nguyên các đa thức monic trên $\mathbb{Z}$. Nếu $\mathfrak{P}$ là một nguyên tố của $L$ trên $\mathfrak{p}$ thì $\sigma\mathfrak{P}$ cũng vậy, vì $\sigma$ cố định các phần tử của $\mathfrak{p}$.

::: theorem thm:ramk-transitive (Các nguyên tố trên một nguyên tố là liên hợp)
Cho $L/K$ là một mở rộng Galois với nhóm $G$, và cho $\mathfrak{p}$ là một nguyên tố của $K$. Với hai nguyên tố $\mathfrak{P}$ và $\mathfrak{P}'$ bất kỳ của $L$ trên $\mathfrak{p}$ có $\sigma \in G$ với $\sigma\mathfrak{P} = \mathfrak{P}'$. Mọi nguyên tố trên $\mathfrak{p}$ có cùng chỉ số phân nhánh $e$ và cùng bậc thặng dư $f$. Nếu số các nguyên tố này là $g$ thì
$$ efg = [L : K] . $$ {#eq:ramk-efg}
:::

::: proof
Giả sử $\mathfrak{P}'$ không phải là nguyên tố nào trong các $\sigma\mathfrak{P}$. Theo định lý phần dư Trung Hoa có $x \in \mathcal{O}_L$ với $x \equiv 0$ modulo $\mathfrak{P}'$ và $x \equiv 1$ modulo mỗi $\sigma\mathfrak{P}$. Chuẩn $y = \prod_{\sigma \in G}\sigma(x)$ thuộc $\mathcal{O}_K$, và nó là một bội của $x$. Vậy $y \in \mathfrak{P}' \cap \mathcal{O}_K = \mathfrak{p} \subseteq \mathfrak{P}$. Vì $\mathfrak{P}$ là một iđêan nguyên tố, có một $\sigma(x)$ thuộc $\mathfrak{P}$. Khi đó $x \in \sigma^{-1}\mathfrak{P}$, mâu thuẫn với $x \equiv 1$.

Bây giờ cho $\sigma\mathfrak{P} = \mathfrak{P}'$. Ta áp dụng $\sigma$ vào phân tích của $\mathfrak{p}\mathcal{O}_L$. Iđêan $\mathfrak{p}\mathcal{O}_L$ không đổi, nên $\mathfrak{P}$ và $\mathfrak{P}'$ có cùng số mũ. Hơn nữa $\sigma$ cảm sinh một đẳng cấu $\mathcal{O}_L/\mathfrak{P} \cong \mathcal{O}_L/\mathfrak{P}'$ cố định $\mathcal{O}_K/\mathfrak{p}$. Vậy các bậc thặng dư bằng nhau. Khi đó @eq:ramk-fundamental là $gef = [L : K]$.
:::

::: lean thm:ramk-transitive
:::

Vậy một nguyên tố trên $5$ với $f = 1$ bên cạnh một nguyên tố với $f = 2$ chứng minh rằng $\mathbb{Q}(\sqrt[3]{2})$ không phải là Galois trên $\mathbb{Q}$.

## Phân rã và quán tính

::: definition def:ramk-decomposition (Nhóm phân rã và nhóm quán tính)
Cho $L/K$ là Galois với nhóm $G$, và cho $\mathfrak{P}$ là một nguyên tố của $L$ trên $\mathfrak{p}$. Ta gọi **nhóm phân rã** của $\mathfrak{P}$ là
$$ D(\mathfrak{P}) = \{\sigma \in G : \sigma\mathfrak{P} = \mathfrak{P}\} . $$
Ta gọi **nhóm quán tính của một số nguyên tố** $\mathfrak{P}$ là
$$ I(\mathfrak{P}) = \{\sigma \in G : \sigma(x) \equiv x \pmod{\mathfrak{P}} \text{ với mọi } x \in \mathcal{O}_L\} . $$
:::

::: lean def:ramk-decomposition
:::

Một phần tử của $I(\mathfrak{P})$ gửi $\mathfrak{P}$ tới $\mathfrak{P}$, nên $I(\mathfrak{P}) \subseteq D(\mathfrak{P})$. Theo @thm:ramk-transitive quỹ đạo của $\mathfrak{P}$ có $g$ phần tử, nên $\lvert D(\mathfrak{P}) \rvert = \lvert G \rvert/g = ef$. Với $\tau \in G$ các định nghĩa cho
$$ D(\tau\mathfrak{P}) = \tau D(\mathfrak{P})\tau^{-1} , \qquad I(\tau\mathfrak{P}) = \tau I(\mathfrak{P})\tau^{-1} . $$ {#eq:ramk-conjugate-groups}
Vậy nguyên tố $\mathfrak{p}$ chỉ xác định các nhóm này sai khác một phép liên hợp. Trong một mở rộng abel, chúng chỉ phụ thuộc vào $\mathfrak{p}$.

Cho $k = \mathcal{O}_K/\mathfrak{p}$ và $\ell = \mathcal{O}_L/\mathfrak{P}$. Một phần tử của $D(\mathfrak{P})$ tác động trên $\ell$ và cố định $k$. Đây là một đồng cấu $D(\mathfrak{P}) \to \operatorname{Gal}(\ell/k)$, và hạt nhân của nó là $I(\mathfrak{P})$. Nói riêng, $I(\mathfrak{P})$ là chuẩn tắc trong $D(\mathfrak{P})$. Ta viết $L^D$ và $L^I$ cho các trường cố định của hai nhóm.

::: proposition prop:ramk-decomposition (Hai nhóm làm gì)
Cho $D = D(\mathfrak{P})$ và $I = I(\mathfrak{P})$, và cho $e$ và $f$ là các số của $\mathfrak{P}$ trên $\mathfrak{p}$.

1. Đồng cấu $D \to \operatorname{Gal}(\ell/k)$ là toàn ánh. Vậy $\lvert D \rvert = ef$, $\lvert I \rvert = e$, và $D/I$ là cyclic cấp $f$.
2. Nguyên tố $\mathfrak{P} \cap L^D$ có chỉ số phân nhánh $1$ và bậc thặng dư $1$ trên $\mathfrak{p}$, và $\mathfrak{P}$ là nguyên tố duy nhất của $L$ trên nó.
3. Nguyên tố $\mathfrak{P} \cap L^D$ trơ trong $L^I$, với bậc thặng dư $f$, và $\mathfrak{P} \cap L^I$ phân nhánh hoàn toàn trong $L$, với chỉ số phân nhánh $e$.
:::

::: lean prop:ramk-decomposition
:::

Chứng minh là @exr:ramk-decomposition, với lời giải đầy đủ. @fig:ramk-tower cho thấy kết quả. Trên đường đi lên từ $K$ tới $L$, nguyên tố $\mathfrak{P}$ nhận ba số của nó lần lượt từng số một. Trước hết là số các nguyên tố, sau đó là bậc thặng dư, rồi đến sự phân nhánh.

::: figure fig:ramk-tower {fig=t2-ramk-tower width=0.95}
Bên trái: tháp của trường cố định của nhóm phân rã và của nhóm quán tính của $\mathfrak{P}$, với $e$ và $f$ của mỗi bậc. Bên phải: nguyên tố trên $2$ trong trường phân rã của $x^3 - 2$. Ở đây $g = 1$, $f = 2$ và $e = 3$.
:::

::: pitfall pit:ramk-decomposition-field
Phần 2 nói về một nguyên tố của $L^D$ chứ không phải về mọi nguyên tố. Nói chung $\mathfrak{p}$ không phân rã hoàn toàn trong $L^D$. Với $p = 5$ trong ví dụ tiếp theo, $L^D$ là một trường bậc ba, và trong đó $5$ là tích của một nguyên tố có chuẩn $5$ và một nguyên tố có chuẩn $25$. Nguyên tố $\mathfrak{P} \cap L^D$ là nguyên tố thứ nhất.
:::

::: example ex:ramk-s3 (Trường phân rã của x³ − 2)
Cho $\theta = \sqrt[3]{2}$, $\omega = \zeta_3$ và $L = \mathbb{Q}(\theta, \omega)$. Nhóm $G$ là $S_3$, và A5, @prop:ftgt-s3 liệt kê các trường giữa $\mathbb{Q}$ và $L$. Ta tìm $e$, $f$ và $g$ từ các dạng phân rã trong $\mathbb{Q}(\theta)$ và trong $\mathbb{Q}(\omega) = \mathbb{Q}(\sqrt{-3})$, vì $e$ và $f$ có tính nhân trong các tháp.

| $p$ | $e$ | $f$ | $g$ | $D$ | $I$ |
| --- | --- | --- | --- | --- | --- |
| 5 | 1 | 2 | 3 | cấp $2$ | $1$ |
| 7 | 1 | 3 | 2 | $A_3$ | $1$ |
| 31 | 1 | 1 | 6 | $1$ | $1$ |
| 2 | 3 | 2 | 1 | $S_3$ | $A_3$ |
| 3 | 6 | 1 | 1 | $S_3$ | $S_3$ |

- Với $p = 5$ có một nguyên tố với $f = 2$ trong $\mathbb{Q}(\theta)$, và một nguyên tố với $e = f = 1$. Vậy $f$ là số chẵn, và $\lvert D \rvert = ef$ là số chẵn. Nếu $D$ là $S_3$ thì chỉ có một nguyên tố trên $5$, nhưng $\mathbb{Q}(\theta)$ có hai. Vậy $\lvert D \rvert = 2$. Ba nguyên tố của $L$ có ba nhóm con cấp $2$ làm các nhóm phân rã.
- Với $p = 7$ ta có $f = 3$ trong $\mathbb{Q}(\theta)$, và $7$ phân rã trong $\mathbb{Q}(\omega)$, nên $3 \mid f$ và $2 \mid g$.
- Số nguyên tố $31$ phân rã hoàn toàn trong cả hai trường, và $L$ là trường hợp thành của chúng. Vậy nó phân rã hoàn toàn trong $L$ (@exr:ramk-composite).
- Với $p = 2$ ta có $e = 3$ trong $\mathbb{Q}(\theta)$ và $f = 2$ trong $\mathbb{Q}(\omega)$. Với $p = 3$ ta có $e = 3$ trong trường thứ nhất và $e = 2$ trong trường thứ hai. Vậy $6 \mid ef$ trong cả hai trường hợp.
:::

## Các trường con

Các nhóm phân rã cũng cho biết dạng phân rã trong các trường không phải là Galois. Điều này có ích với một trường $E$ nằm trong bao đóng Galois của nó.

::: proposition prop:ramk-split-subfield (Phân rã hoàn toàn trong một trường con) {lean="none: tiêu chuẩn cho một trường con cần một phép đếm các nguyên tố theo các lớp kép của nhóm Galois, mà Mathlib không có"}
Cho $L/K$ là Galois với nhóm $G$, cho $K \subseteq E \subseteq L$, và cho $H = \operatorname{Gal}(L/E)$. Một nguyên tố $\mathfrak{p}$ của $K$ phân rã hoàn toàn trong $E$ khi và chỉ khi $D(\mathfrak{P}) \subseteq H$ với mọi nguyên tố $\mathfrak{P}$ của $L$ trên $\mathfrak{p}$. Nếu $L$ là bao đóng Galois của $E$ trên $K$ thì $\mathfrak{p}$ phân rã hoàn toàn trong $E$ khi và chỉ khi nó phân rã hoàn toàn trong $L$.
:::

::: proof
Cho $\mathfrak{P}$ là một nguyên tố của $L$ trên $\mathfrak{p}$, và $\mathfrak{q} = \mathfrak{P} \cap E$. Nhóm phân rã của $\mathfrak{P}$ trong $L/E$ là $D(\mathfrak{P}) \cap H$, nên cấp của nó là $e(\mathfrak{P}/\mathfrak{q})f(\mathfrak{P}/\mathfrak{q})$. Cùng với @eq:ramk-tower-ef ta được
$$ e(\mathfrak{q}/\mathfrak{p})f(\mathfrak{q}/\mathfrak{p}) = [D(\mathfrak{P}) : D(\mathfrak{P}) \cap H] . $$ {#eq:ramk-subfield}
Số này là $1$ khi và chỉ khi $D(\mathfrak{P}) \subseteq H$. Mọi nguyên tố của $E$ trên $\mathfrak{p}$ có dạng $\mathfrak{P} \cap E$. Điều này chứng minh khẳng định thứ nhất.

Theo @eq:ramk-conjugate-groups, điều kiện với mọi $\mathfrak{P}$ nói rằng một nhóm $D(\mathfrak{P})$ nằm trong $\tau H\tau^{-1}$ với mọi $\tau \in G$. Giao của các nhóm này là chuẩn tắc trong $G$, và trường cố định của nó là mở rộng Galois nhỏ nhất của $K$ chứa $E$. Nếu mở rộng này là $L$ thì giao là $1$. Vậy $D(\mathfrak{P}) = 1$, tức là $e = f = 1$ trong $L$.
:::

::: check chk:ramk-galois
1. Một mở rộng Galois của $\mathbb{Q}$ có bậc $6$, và $p$ phân nhánh trong đó. Liệt kê các bộ ba $(e, f, g)$ mà @eq:ramk-efg cho phép.
2. Cho $L = \mathbb{Q}(i, \sqrt5)$. Tìm $D$ và $I$ với các nguyên tố trên $2$ và trên $5$.
3. Với $p = 7$ trong @ex:ramk-s3, $L^D$ là gì, và $7$ phân tích như thế nào trong đó?
:::
