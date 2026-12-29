---
title: "Đại số Kac-Moody"
source: content/A20-kac-moody-algebras/02-kac-moody-by-generators/04-kmal-algebra.md
source_hash: "ad779ff3"
translator: agent
reviewed_by: ""
---

Ta chia đại số lớn cho iđêan lớn nhất của nó có giao với $\mathfrak{h}$ bằng $0$. Phần còn lại giữ ba phần, có chiều hữu hạn ở mỗi bậc, và có một tâm nhỏ.

::: definition def:kmal-kac-moody (Đại số Kac-Moody) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Cho $A$ là một ma trận phức cỡ $n \times n$ có một thể hiện $(\mathfrak{h}, \Pi, \Pi^\vee)$, và cho $\mathfrak{r}$ là iđêan của @thm:kmal-big-algebra. Đại số Lie của $A$ là
$$ \mathfrak{g}(A) = \tilde{\mathfrak{g}}(A) / \mathfrak{r}. $$
Khi $A$ là một ma trận Cartan suy rộng (@def:gcmx-generalized-cartan), $\mathfrak{g}(A)$ là **đại số Kac-Moody** của $A$. Ảnh của $e_i$ và $f_i$ trong $\mathfrak{g}(A)$ là **các phần tử sinh Chevalley**, và ta lại ký hiệu chúng là $e_i$ và $f_i$.
:::

Theo @prop:kmal-realization, một thể hiện thứ hai cho một đại số lớn đẳng cấu, với $\mathfrak{r}$ được biến thành $\mathfrak{r}$, nên $\mathfrak{g}(A)$ chỉ phụ thuộc vào $A$, sai khác một đẳng cấu. Vì $\mathfrak{r} \cap \mathfrak{h} = 0$, không gian $\mathfrak{h}$ được biến đơn ánh vào $\mathfrak{g}(A)$. Gọi $\mathfrak{n}_\pm$ là ảnh của $\tilde{\mathfrak{n}}_\pm$. Phần 5 của @thm:kmal-big-algebra cho **phân tích tam giác**
$$ \mathfrak{g}(A) = \mathfrak{n}_- \oplus \mathfrak{h} \oplus \mathfrak{n}_+, $$ {#eq:kmal-triangular}
và $\mathfrak{g}(A) = \bigoplus_\alpha \mathfrak{g}_\alpha$ với $\mathfrak{g}_0 = \mathfrak{h}$ và $\mathfrak{g}_\alpha$ là ảnh của $\tilde{\mathfrak{g}}_\alpha$. Ta gọi $\alpha \neq 0$ là một nghiệm khi $\mathfrak{g}_\alpha \neq 0$. **Bội của một nghiệm** $\alpha$ là $\operatorname{mult}\alpha = \dim \mathfrak{g}_\alpha$, một số hữu hạn theo phần 3 của @thm:kmal-big-algebra. Gọi $\Delta$ là tập các nghiệm và $\Delta_\pm = \Delta \cap (\pm Q_+)$. Mỗi nghiệm nằm trong $Q_+$ hoặc trong $-Q_+$, nên $\Delta = \Delta_+ \cup \Delta_-$. Trong đại số Lie tự do $\tilde{\mathfrak{n}}_+$, bậc $\alpha_i$ là $\mathbb{C}e_i$ và bậc $k\alpha_i$ bằng $0$ với $k \ge 2$, vì $[e_i, e_i] = 0$. Trong $\mathfrak{g}(A)$ ta có $e_i \neq 0$, vì $[e_i, f_i] = \alpha_i^\vee \neq 0$. Vậy $\operatorname{mult}\alpha_i = 1$, và $k\alpha_i$ không là nghiệm với $k \ge 2$. @fig:kmal-triangular vẽ các bậc với $\mathfrak{sl}_3$.

::: figure fig:kmal-triangular {fig=a20-kmal-triangular width=0.8}
Các bậc của $\tilde{\mathfrak{g}}(A)$ với $\mathfrak{sl}_3$, tại các điểm $(k_1, k_2)$ với $|k_1|, |k_2| \le 3$. Góc phần tư trên bên phải chứa $\tilde{\mathfrak{n}}_+$, góc phần tư dưới bên trái chứa $\tilde{\mathfrak{n}}_-$, và hình vuông tại gốc tọa độ là $\mathfrak{h}$. Các chấm đặc là các nghiệm của $\mathfrak{sl}_3$. Các chấm rỗng là các bậc mà ở đó đại số tự do khác không nhưng $\mathfrak{r}$ chiếm cả bậc ấy.
:::

Hai sự kiện về $\mathfrak{g}(A)$ suy ra ngay từ định nghĩa. Thứ nhất, không có iđêan khác không $I$ nào của $\mathfrak{g}(A)$ có giao với $\mathfrak{h}$ bằng $0$. Thật vậy, tạo ảnh $J$ của một iđêan $I$ như vậy là một iđêan của $\tilde{\mathfrak{g}}(A)$; một phần tử của $J \cap \mathfrak{h}$ được biến vào $I \cap \mathfrak{h} = 0$, nên nó bằng $0$; do đó $J \subseteq \mathfrak{r}$ và $I = 0$. Thứ hai, $\tilde{\omega}(\mathfrak{r})$ là một iđêan có giao với $\tilde{\omega}(\mathfrak{h}) = \mathfrak{h}$ bằng $0$, nên $\tilde{\omega}(\mathfrak{r}) \subseteq \mathfrak{r}$, và $\tilde{\omega}$ cảm sinh một tự đẳng cấu $\omega$ của $\mathfrak{g}(A)$ sao cho
$$ \omega(e_i) = -f_i, \qquad \omega(f_i) = -e_i, \qquad \omega(h) = -h. $$
Tự đẳng cấu $\omega$ này là **phép đối hợp Chevalley**. Nó biến $\mathfrak{g}_\alpha$ lên $\mathfrak{g}_{-\alpha}$, nên $\operatorname{mult}(-\alpha) = \operatorname{mult}\alpha$ và $\Delta_- = -\Delta_+$.

Bổ đề tiếp theo là công cụ để quyết định một phần tử của $\mathfrak{n}_+$ có bằng không hay không. Chương trình của @sec:kmal-examples cũng chạy theo cách này.

::: lemma lem:kmal-vacuum (Không có vectơ chân không trong $\mathfrak{n}_+$) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Nếu $a \in \mathfrak{n}_+$ và $[f_i, a] = 0$ với mọi $i$ thì $a = 0$. Nếu $b \in \mathfrak{n}_-$ và $[e_i, b] = 0$ với mọi $i$ thì $b = 0$.
:::

::: proof
Móc $[f_i, \cdot\,]$ biến $\mathfrak{g}_\alpha$ vào $\mathfrak{g}_{\alpha - \alpha_i}$, nên mỗi thành phần trọng của $a$ thỏa giả thiết, và ta có thể lấy $a \in \mathfrak{g}_\alpha$. Gọi $I$ là bao tuyến tính của các phần tử $(\operatorname{ad} e_{i_1}) \cdots (\operatorname{ad} e_{i_k})\, a$ với $k \ge 0$. Đây là các vectơ trọng trong $\mathfrak{n}_+$, nên $I \subseteq \mathfrak{n}_+$ và $I$ ổn định dưới $\operatorname{ad}\mathfrak{h}$ và dưới mỗi $\operatorname{ad} e_i$. Ta chứng minh $[f_j, I] \subseteq I$ bằng quy nạp theo $k$. Với $k = 0$, $[f_j, a] = 0$. Với $y$ trong $I$ có độ dài $k$,
$$ [f_j, [e_i, y]] = -\delta_{ij}[\alpha_i^\vee, y] + [e_i, [f_j, y]] \in I. $$
Vậy $I$ ổn định dưới $\operatorname{ad}$ của mọi phần tử sinh, và nó là một iđêan. Nó có giao với $\mathfrak{h}$ bằng $0$, nên $I = 0$ và $a = 0$. Áp dụng $\omega$ để được khẳng định thứ hai.
:::

::: proposition prop:kmal-centre (Tâm) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Tâm của $\mathfrak{g}(A)$ là
$$ \mathfrak{c} = \{h \in \mathfrak{h} : \langle \alpha_i, h \rangle = 0 \text{ với } i = 1, \dots, n\}, $$
và $\dim \mathfrak{c} = n - \operatorname{rank} A$.
:::

::: proof
Cho $c$ là một phần tử tâm. Khi đó $[h, c] = 0$ với mọi $h \in \mathfrak{h}$, nên $c \in \mathfrak{g}_0 = \mathfrak{h}$. Khi đó $0 = [c, e_i] = \langle \alpha_i, c \rangle e_i$ và $e_i \neq 0$, nên $c \in \mathfrak{c}$. Ngược lại, một phần tử của $\mathfrak{c}$ giao hoán với $\mathfrak{h}$ và với mọi $e_i$ và $f_i$, nên nó giao hoán với đại số mà chúng sinh ra, tức là $\mathfrak{g}(A)$. Ánh xạ $h \mapsto (\langle \alpha_i, h \rangle)_i$ từ $\mathfrak{h}$ vào $\mathbb{C}^n$ là toàn ánh, vì các $\alpha_i$ độc lập tuyến tính. Hạt nhân $\mathfrak{c}$ của nó có chiều $(2n - \operatorname{rank} A) - n$.
:::

::: example ex:kmal-centre-affine (Tâm $\mathbb{C}K$ của $(2, -2; -2, 2)$)
Lấy thể hiện của @ex:kmal-realization-affine. Phần tử $K = \alpha_1^\vee + \alpha_2^\vee$ thỏa $\langle \alpha_1, K \rangle = \langle \alpha_2, K \rangle = 0$, và $n - \operatorname{rank} A = 1$. Vậy tâm của $\mathfrak{g}(A)$ là $\mathbb{C}K$. Phần tử $d$ không phải là phần tử tâm: $[d, e_2] = e_2$.
:::

Đặt $\mathfrak{h}' = \sum_i \mathbb{C}\alpha_i^\vee$. Đại số dẫn xuất $\mathfrak{g}'(A) = [\mathfrak{g}(A), \mathfrak{g}(A)]$ (@def:lalg-derived-algebra) có một mô tả đơn giản.

::: proposition prop:kmal-derived (Đại số dẫn xuất) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
$\mathfrak{g}'(A) = \mathfrak{n}_- \oplus \mathfrak{h}' \oplus \mathfrak{n}_+$, và đây là đại số con sinh bởi các $e_i$ và $f_i$.
:::

::: proof
Đặt $S' = \mathfrak{n}_- \oplus \mathfrak{h}' \oplus \mathfrak{n}_+$ và gọi $\mathfrak{g}_1$ là đại số con sinh bởi các $e_i$ và $f_i$. Khi đó $S'$ ổn định dưới $\operatorname{ad}\mathfrak{h}$. Nó ổn định dưới $\operatorname{ad} e_i$: không gian $[e_i, \mathfrak{g}_{-\alpha}]$ nằm trong $\mathfrak{g}_{\alpha_i - \alpha}$, và không gian này chỉ nằm trong $\mathfrak{h}$ khi $\alpha = \alpha_i$, còn $[e_i, f_i] = \alpha_i^\vee$. Tương tự, nó ổn định dưới $\operatorname{ad} f_i$, nên $S'$ là một iđêan. Chọn $h$ sao cho $\langle \alpha_i, h \rangle = 1$; khi đó $e_i = [h, e_i]$ và $f_i = -[h, f_i]$ nằm trong $[\mathfrak{g}, \mathfrak{g}]$, nên $\mathfrak{g}_1 \subseteq \mathfrak{g}'(A)$. Ngoài ra $S' \subseteq \mathfrak{g}_1$, vì $\alpha_i^\vee = [e_i, f_i]$. Cuối cùng $\mathfrak{g}(A) = S' + \mathfrak{h}$ và $[\mathfrak{h}, \mathfrak{h}] = 0$, nên $\mathfrak{g}'(A) \subseteq S'$.
:::

::: pitfall pit:kmal-derived-grading
Trong $\mathfrak{g}(A)$, trọng của một phần tử cho biết bậc của nó. Trong $\mathfrak{g}'(A)$, vốn chỉ chứa $\mathfrak{h}'$ chứ không chứa cả $\mathfrak{h}$, điều này sai khi $\det A = 0$. Với $(2, -2; -2, 2)$, nghiệm $\delta = \alpha_1 + \alpha_2$ triệt tiêu trên $\mathfrak{h}'$, nên $\mathfrak{h}'$ không phân biệt được bậc $\delta$ với bậc $0$, hay $\alpha_1$ với $\alpha_1 + \delta$. Các lập luận dùng thành phần trọng cần cả $\mathfrak{h}$.
:::

::: check chk:kmal-algebra

1. Cho biết chiều của tâm của $\mathfrak{g}(A)$ với $A = 2I_2$, với $(2, -2; -2, 2)$, và với $(2, -3; -3, 2)$.
2. Với $(2, -2; -2, 2)$, chỉ ra rằng $\mathfrak{g}(A) = \mathfrak{g}'(A) \oplus \mathbb{C}d$ như một không gian vectơ.
:::
