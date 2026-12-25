---
title: "Các nguyên tố trên một nguyên tố"
source: content/T2-algebraic-number-theory/04-ramification/02-ramk-efg.md
source_hash: "1ed17ab5"
translator: agent
reviewed_by: ""
---

Cho $K \subseteq L$ là các trường số. Một nguyên tố $\mathfrak{p}$ của $K$ sinh ra iđêan $\mathfrak{p}\mathcal{O}_L$ của $\mathcal{O}_L$, và iđêan này là tích của các nguyên tố của $L$. Trong mục này ta đặt tên cho các số mô tả tích đó, và chứng minh hệ thức duy nhất luôn đúng giữa chúng.

## Chỉ số phân nhánh và bậc thặng dư

Theo @lem:idfn-extension, $\mathfrak{p}\mathcal{O}_L \cap K = \mathfrak{p}$, nên $\mathfrak{p}\mathcal{O}_L \neq \mathcal{O}_L$. Do đó có ít nhất một nhân tử nguyên tố. Một nguyên tố $\mathfrak{P}$ của $L$ là một nhân tử của $\mathfrak{p}\mathcal{O}_L$ khi và chỉ khi $\mathfrak{P} \cap \mathcal{O}_K = \mathfrak{p}$. Nếu $\mathfrak{P}$ chia hết $\mathfrak{p}\mathcal{O}_L$ thì $\mathfrak{P} \cap \mathcal{O}_K$ là một iđêan nguyên tố chứa iđêan tối đại $\mathfrak{p}$, nên nó là $\mathfrak{p}$. Chiều ngược lại đúng vì chứa là chia hết (@prop:idfn-divides). Trong trường hợp này ta nói rằng $\mathfrak{P}$ *nằm trên* $\mathfrak{p}$. Khi đó phép nhúng $\mathcal{O}_K \subseteq \mathcal{O}_L$ cho một phép nhúng các trường hữu hạn $\mathcal{O}_K/\mathfrak{p} \to \mathcal{O}_L/\mathfrak{P}$, tức các trường thặng dư.

::: definition def:ramk-ef (Chỉ số phân nhánh và bậc thặng dư)
Cho nguyên tố $\mathfrak{P}$ của $L$ nằm trên nguyên tố $\mathfrak{p}$ của $K$. Khi đó **chỉ số phân nhánh của iđêan nguyên tố** $\mathfrak{P}$ trên $\mathfrak{p}$ là số mũ
$$ e(\mathfrak{P}/\mathfrak{p}) = v_{\mathfrak{P}}(\mathfrak{p}\mathcal{O}_L) \geq 1 . $$ {#eq:ramk-e}
Còn **bậc thặng dư** của $\mathfrak{P}$ trên $\mathfrak{p}$ là bậc $f(\mathfrak{P}/\mathfrak{p}) = [\mathcal{O}_L/\mathfrak{P} : \mathcal{O}_K/\mathfrak{p}]$.
:::

::: lean def:ramk-ef
:::

Vậy $\operatorname{N}\mathfrak{P} = (\operatorname{N}\mathfrak{p})^{f(\mathfrak{P}/\mathfrak{p})}$. Với $K = \mathbb{Q}$ và $\mathfrak{p} = p\mathbb{Z}$, ta nói rằng $\mathfrak{P}$ nằm trên $p$, và $f$ là số mũ trong $\operatorname{N}\mathfrak{P} = p^f$. Ta viết $e$ và $f$ khi các nguyên tố đã rõ. Bậc thặng dư $f$ không liên quan gì tới một đa thức $f(x)$, vì đa thức luôn được viết kèm biến của nó.

Trong một tháp $F \subseteq K \subseteq L$ với các nguyên tố $\mathfrak{P}$ trên $\mathfrak{p}$ trên $\mathfrak{q}$ của $F$, cả hai số đều nhân với nhau:
$$ e(\mathfrak{P}/\mathfrak{q}) = e(\mathfrak{P}/\mathfrak{p})\,e(\mathfrak{p}/\mathfrak{q}) , \qquad f(\mathfrak{P}/\mathfrak{q}) = f(\mathfrak{P}/\mathfrak{p})\,f(\mathfrak{p}/\mathfrak{q}) . $$ {#eq:ramk-tower-ef}
Với $f$, đây là công thức tháp cho bậc của các trường. Với $e$, hãy phân tích $\mathfrak{q}\mathcal{O}_K$ thành các nguyên tố và mở rộng mỗi nhân tử lên $\mathcal{O}_L$. Chỉ $\mathfrak{p}\mathcal{O}_L$ có nhân tử $\mathfrak{P}$, vì $\mathfrak{P}$ chỉ nằm trên một nguyên tố của $K$.

## Tổng của các tích

::: theorem thm:ramk-fundamental (Các bậc trên một nguyên tố cộng lại)
Cho $K \subseteq L$ là các trường số và $\mathfrak{p}$ là một nguyên tố của $K$. Cho $\mathfrak{P}_1, \dots, \mathfrak{P}_g$ là các nguyên tố của $L$ trên $\mathfrak{p}$, với $e_i = e(\mathfrak{P}_i/\mathfrak{p})$ và $f_i = f(\mathfrak{P}_i/\mathfrak{p})$. Khi đó
$$ \sum_{i=1}^{g} e_if_i = [L : K] . $$ {#eq:ramk-fundamental}
:::

::: lean thm:ramk-fundamental
:::

Với $K = \mathbb{Q}$, chuẩn cho một chứng minh trong một dòng: $p^n = \operatorname{N}(p\mathcal{O}_L) = \prod \operatorname{N}\mathfrak{P}_i^{e_i} = p^{\sum e_if_i}$. Trong trường hợp tổng quát, ta muốn đếm như vậy cho vành $\mathcal{O}_L/\mathfrak{p}\mathcal{O}_L$ như một không gian vectơ trên $k = \mathcal{O}_K/\mathfrak{p}$. Khó khăn là $\mathcal{O}_L$ không nhất thiết có một cơ sở trên $\mathcal{O}_K$ (so sánh với A7, @thm:dede-steinitz). Sau khi địa phương hóa tại $\mathfrak{p}$ thì nó có.

::: proof
Cho $n = [L : K]$ và $S = \mathcal{O}_K \setminus \mathfrak{p}$. Cho $A = S^{-1}\mathcal{O}_K$ là địa phương hóa tại $\mathfrak{p}$, và $B = S^{-1}\mathcal{O}_L$, cả hai nằm trong $L$.

*Bước 1: $B$ là một $A$-môđun tự do hạng $n$.* Vành $A$ là một vành định giá rời rạc (A7, @prop:dede-local), nên nó là một miền iđêan chính. Nhóm $\mathcal{O}_L$ hữu hạn sinh (@thm:nfld-integral-basis), nên $B$ là một $A$-môđun hữu hạn sinh. Nó không xoắn, vì nó nằm trong trường $L$. Vậy nó tự do (A4, @cor:snf-torsion-free). Một cơ sở của $B$ trên $A$ độc lập trên $K$. Nó sinh ra $L$ trên $K$, vì mỗi phần tử của $L$ là một số nguyên của $L$ chia cho một số nguyên dương (@prop:nfld-fractions). Vậy nó có $n$ phần tử. Do đó $B/\mathfrak{p}B$ là một không gian vectơ $n$ chiều trên $A/\mathfrak{p}A$.

*Bước 2: địa phương hóa không làm thay đổi các thương.* Ta chứng tỏ rằng ánh xạ $\mathcal{O}_L/\mathfrak{p}\mathcal{O}_L \to B/\mathfrak{p}B$ là một đẳng cấu. Cho $y \in \mathcal{O}_L$ và $s \in S$. Vì $\mathfrak{p}$ tối đại, có $t \in \mathcal{O}_K$ với $1 - st \in \mathfrak{p}$. Khi đó $y/s - ty = (1 - st)y/s$ thuộc $\mathfrak{p}B$, nên ánh xạ là toàn ánh. Bây giờ cho $y \in \mathcal{O}_L \cap \mathfrak{p}B$. Khi đó $sy \in \mathfrak{p}\mathcal{O}_L$ với một $s \in S$ nào đó, và với $t$ như trên thì $y = t(sy) + (1 - st)y$ thuộc $\mathfrak{p}\mathcal{O}_L$. Vậy ánh xạ là đơn ánh. Tương tự, $k = \mathcal{O}_K/\mathfrak{p}$ đẳng cấu với $A/\mathfrak{p}A$. Vậy
$$ \dim_k \mathcal{O}_L/\mathfrak{p}\mathcal{O}_L = n . $$ {#eq:ramk-dimension}

*Bước 3: cách đếm kia.* Theo định lý phần dư Trung Hoa (A4, @thm:rcrt-crt),
$$ \mathcal{O}_L/\mathfrak{p}\mathcal{O}_L \cong \mathcal{O}_L/\mathfrak{P}_1^{e_1} \times \dots \times \mathcal{O}_L/\mathfrak{P}_g^{e_g} . $$ {#eq:ramk-crt}
Cho $\mathfrak{P}$ là một trong các $\mathfrak{P}_i$, với số mũ $e$ và bậc thặng dư $f$. Vành $\mathcal{O}_L/\mathfrak{P}^e$ có xích các không gian con $\mathfrak{P}^j/\mathfrak{P}^e$ với $j = 0, \dots, e$. Ta khẳng định rằng với mỗi $j \geq 0$
$$ \mathfrak{P}^j/\mathfrak{P}^{j+1} \cong \mathcal{O}_L/\mathfrak{P} \quad \text{như các } \mathcal{O}_L\text{-môđun}. $$ {#eq:ramk-graded}
Chọn $\alpha \in \mathfrak{P}^j$ với $\alpha \notin \mathfrak{P}^{j+1}$, và gửi $x \in \mathcal{O}_L$ tới lớp kề của $\alpha x$. Ảnh của ánh xạ đến từ iđêan $\alpha\mathcal{O}_L + \mathfrak{P}^{j+1}$. Số mũ của nó tại $\mathfrak{P}$ là $j$ và các số mũ khác của nó là $0$, nên nó là $\mathfrak{P}^j$, và ánh xạ là toàn ánh. Hạt nhân gồm các $x$ với $v_{\mathfrak{P}}(\alpha x) \geq j + 1$, tức là gồm các phần tử của $\mathfrak{P}$. Điều này chứng minh khẳng định. Vậy mỗi bước trong $e$ bước của xích có số chiều $f$ trên $k$, và $\dim_k \mathcal{O}_L/\mathfrak{P}^e = ef$. Bây giờ @eq:ramk-dimension và @eq:ramk-crt cho định lý.
:::

::: corollary cor:ramk-norm-extension (Chuẩn của một iđêan mở rộng)
Cho $\mathfrak{a}$ là một iđêan khác không của $\mathcal{O}_K$. Khi đó $\operatorname{N}(\mathfrak{a}\mathcal{O}_L) = (\operatorname{N}\mathfrak{a})^{[L : K]}$.
:::

::: proof
Cả hai vế có tính nhân theo $\mathfrak{a}$ (@thm:idfn-norm-multiplicative), nên cho $\mathfrak{a} = \mathfrak{p}$ là một nguyên tố. Khi đó vế trái là $\prod \operatorname{N}\mathfrak{P}_i^{e_i} = \prod (\operatorname{N}\mathfrak{p})^{e_if_i}$. Hãy dùng @eq:ramk-fundamental.
:::

::: lean cor:ramk-norm-extension
:::

## Tên của các dạng

::: definition def:ramk-splitting (Phân rã, trơ, phân nhánh)
Cho $\mathfrak{p}$ là một nguyên tố của $K$, và cho $e_i$, $f_i$ và $g$ như trong @thm:ramk-fundamental.

1. $\mathfrak{p}$ là một **số nguyên tố phân rã hoàn toàn** trong $L$ nếu $g = [L : K]$. Khi đó mọi $e_i$ và $f_i$ đều là $1$.
2. $\mathfrak{p}$ là một **số nguyên tố trơ** trong $L$ nếu $\mathfrak{p}\mathcal{O}_L$ là một nguyên tố của $L$. Khi đó $g = 1$, $e_1 = 1$ và $f_1 = [L : K]$.
3. $\mathfrak{p}$ là một **số nguyên tố phân nhánh** trong $L$ nếu có $e_i$ lớn hơn $1$, và nó *không phân nhánh* trong $L$ nếu mọi $e_i$ đều là $1$.
4. $\mathfrak{p}$ *phân nhánh hoàn toàn* trong $L$ nếu $g = 1$ và $e_1 = [L : K]$. Khi đó $f_1 = 1$.
:::

::: lean def:ramk-splitting
:::

Trong một trường bậc hai, các trường hợp này bao gồm mọi $p$. Tổng của các $e_if_i$ là $2$, nên $p$ phân rã hoàn toàn, trơ, hoặc phân nhánh hoàn toàn. Quy tắc cho $\mathbb{Z}[\sqrt{-5}]$ trong A7, @prop:dede-quadratic-primes, bây giờ đọc là: $2$ và $5$ phân nhánh, $3$ và $7$ phân rã hoàn toàn, còn $11$ trơ (@fig:ramk-spec).

::: figure fig:ramk-spec {fig=t2-ramk-spec width=0.95}
Các nguyên tố của $\mathbb{Z}[\sqrt{-5}]$ trên $2$, $3$, $5$, $7$ và $11$. Trên $2$ và $5$ hai lá chạm nhau, và có một nguyên tố với $e = 2$. Trên $3$ và $7$ có hai nguyên tố với $e = f = 1$. Trên $11$ hai lá cũng nhập lại, trong một điểm lớn, nhưng ở đó $e = 1$: đó là nguyên tố $(11)$ với $f = 2$.
:::

Một trường bậc $3$ có nhiều dạng hơn, và ba dạng trong số đó nằm trong @fig:ramk-efg. Mục tiếp theo cho biết cách tìm chúng. Trên $5$ có hai nguyên tố với bậc thặng dư khác nhau. Vậy $5$ không trơ và cũng không phân rã hoàn toàn.

::: figure fig:ramk-efg {fig=t2-ramk-efg width=0.95}
Các nguyên tố trên $5$, $7$ và $31$ trong $K = \mathbb{Q}(\sqrt[3]{2})$. Tất cả đều không phân nhánh, và mỗi nhánh mang bậc thặng dư $f$. Trong mỗi cây, các số $f$ có tổng là $[K : \mathbb{Q}] = 3$.
:::

::: pitfall pit:ramk-relative
Các từ này thuộc về một mở rộng chứ không thuộc về một số nguyên tố. Số nguyên tố $2$ trơ trong $\mathbb{Q}(\sqrt5)$, nó phân rã hoàn toàn trong $\mathbb{Q}(\sqrt{-7})$, và nó phân nhánh trong $\mathbb{Q}(i)$. Ngoài ra, một số nguyên tố phân nhánh không nhất thiết phân nhánh hoàn toàn. Trên một $p$ phân nhánh có thể có một nguyên tố với $e = 2$ bên cạnh một nguyên tố với $e = 1$, như ta sẽ thấy với $p = 503$ trong @sec:ramk-discriminant.
:::

::: check chk:ramk-efg
1. Một nguyên tố $\mathfrak{p}$ không phân nhánh trong một mở rộng bậc $4$. Liệt kê các bậc thặng dư $f_1 \leq \dots \leq f_g$ có thể có.
2. Cho $[L : K] = 5$ và cho $\mathfrak{p}$ có đúng hai nguyên tố trên nó, với $f_1 = f_2 = 1$. Các cặp $(e_1, e_2)$ có thể có là gì? $\mathfrak{p}$ có phân nhánh không?
3. Cho $p$ phân rã hoàn toàn trong $L$, và cho $K \subseteq L$. Dùng @eq:ramk-tower-ef để chứng tỏ rằng $p$ phân rã hoàn toàn trong $K$.
:::
