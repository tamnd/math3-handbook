---
title: "Các hàm từ các tập con"
source: content/F10-topos-theory/05-elementary-toposes/03-etop-exponentials.md
source_hash: "f657c0b3"
translator: agent
reviewed_by: ""
---

Trong các tập hợp, một hàm $A \to B$ là một quan hệ trong đó mỗi phần tử của $A$ có đúng một phần tử tương ứng. Vậy tập $B^A$ là một phần của tập lũy thừa $P(A \times B)$. Mục này thực hiện cùng cách dựng đó trong một topos, chỉ với các vật tập lũy thừa và các giới hạn hữu hạn. Sau đó mục này chứng minh rằng một topos là đóng Descartes. Không có vật lũy thừa nào được dùng trước khi nó được dựng.

## Các tập một phần tử và các đồ thị

::: definition def:etop-singleton (Ánh xạ tập một phần tử) {lean="none: chương này không có liên kết với Lean"}
Cho $B$ là một vật của một topos. **Ánh xạ tập một phần tử** $\{\}_B \colon B \to PB$ là tên của đường chéo $\Delta_B = (1_B, 1_B) \colon B \rightarrowtail B \times B$. Vậy $(\{\}_B \times 1_B)^{-1}(\in_B) = \Delta_B$.
:::

Trong các tập hợp, $\{\}_B(b) = \{ c : (b, c) \in \Delta_B \} = \{ b \}$. Cho $f \colon A \to B$ là một ánh xạ. *Đồ thị* của nó là đơn cấu $\Gamma_f = (1_A, f) \colon A \rightarrowtail A \times B$. Nó là một đơn cấu vì tọa độ thứ nhất của nó là $1_A$.

::: lemma lem:etop-singleton (Các đồ thị và các tập một phần tử) {lean="none: chương này không có liên kết với Lean"}
Cho $f \colon A \to B$ là một ánh xạ trong một topos.

1. Vật con $(f \times 1_B)^{-1}(\Delta_B)$ của $A \times B$ là đồ thị $\Gamma_f$. Vậy tên của $\Gamma_f$ là $\{\}_B f$.
2. Nếu $\Gamma_f = \Gamma_g$ như các vật con, thì $f = g$. Vậy $\{\}_B$ là một đơn cấu.
3. Cho $r \colon R \rightarrowtail A \times B$ là một vật con sao cho $\pi_1 r \colon R \to A$ là một đẳng cấu. Khi đó $R = \Gamma_f$ với đúng một $f$.
:::

::: proof
1. Một ánh xạ $(t, b) \colon Z \to A \times B$ phân tích qua kéo lùi của $\Delta_B$ theo $f \times 1_B$ khi và chỉ khi $(f t, b)$ phân tích qua $\Delta_B$, tức là khi và chỉ khi $f t = b$. Nó phân tích qua $\Gamma_f$ khi và chỉ khi $(t, b) = (u, f u)$ với một $u$ nào đó, và khi đó $u = t$, nên một lần nữa điều này xảy ra khi và chỉ khi $f t = b$. Hai vật con mà có cùng các ánh xạ phân tích qua chúng thì bằng nhau. Theo tính tự nhiên của các tên (@def:etop-topos), tên của $(f \times 1_B)^{-1}(\Delta_B)$ là tên $\{\}_B$ của $\Delta_B$ hợp với $f$.

2. Cho $\Gamma_f = \Gamma_g u$ với một đẳng cấu $u \colon A \to A$. Tọa độ thứ nhất cho $1_A = u$, và tọa độ thứ hai cho $f = g u = g$. Bây giờ cho $\{\}_B f = \{\}_B g$ với $f, g \colon A \to B$. Theo phần 1, $\Gamma_f$ và $\Gamma_g$ có cùng tên, nên chúng là các vật con bằng nhau, và $f = g$.

3. Cho $i$ là nghịch đảo của $\pi_1 r$, và đặt $f = \pi_2 r i$. Khi đó $r i = (\pi_1 r i, \pi_2 r i) = (1_A, f) = \Gamma_f$. Vì $i$ là một đẳng cấu, $r$ và $\Gamma_f$ là cùng một vật con. Phần 2 cho tính duy nhất.
:::

Vậy một ánh xạ là một quan hệ có phép chiếu thứ nhất là một đẳng cấu. Để nói điều này bên trong topos, trước hết ta cần các vật lũy thừa của các vật tập lũy thừa.

## Các vật lũy thừa của các vật tập lũy thừa

Cho $A$ và $X$ là các vật. Đơn cấu $\in_{A \times X} \, \rightarrowtail P(A \times X) \times (A \times X)$, đọc qua đẳng cấu $P(A \times X) \times (A \times X) \cong (P(A \times X) \times A) \times X$, là một vật con của $(P(A \times X) \times A) \times X$. Cho
$$ e \colon P(A \times X) \times A \to PX $$
là tên của nó. Trong các tập hợp, $e(S, a) = \{ x : (a, x) \in S \}$.

::: lemma lem:etop-power-exponential (Các vật tập lũy thừa có vật lũy thừa) {lean="none: chương này không có liên kết với Lean"}
Trong một topos, $P(A \times X)$ cùng ánh xạ $e$ là một vật lũy thừa $(PX)^A$ theo nghĩa của @def:mcc-cartesian-closed. Với $X = 1$ điều này cho một vật lũy thừa $\Omega^A = PA$, sai khác đẳng cấu $A \times 1 \cong A$.
:::

::: proof
Cho $g \colon Y \times A \to PX$ là một ánh xạ. Nó là tên của một vật con $R_g$ của $(Y \times A) \times X$. Đọc $R_g$ như một vật con của $Y \times (A \times X)$, và cho $\hat g \colon Y \to P(A \times X)$ là tên của nó. Ta chứng minh rằng $\hat g$ là ánh xạ $h$ duy nhất có $e (h \times 1_A) = g$.

Với mỗi $h \colon Y \to P(A \times X)$, ánh xạ $e (h \times 1_A)$ là tên của ảnh ngược của vật con mang tên $e$ theo $(h \times 1_A) \times 1_X$. Đây là ảnh ngược của $\in_{A \times X}$ theo $h \times 1_{A \times X}$, đọc qua cùng đẳng cấu ấy. Nó là vật con mang tên $h$, đọc trong $(Y \times A) \times X$. Vậy $e(h \times 1_A)$ và $g$ là tên của cùng một vật con khi và chỉ khi $h$ và $\hat g$ là tên của cùng một vật con. Các tên là duy nhất, nên $e(h \times 1_A) = g$ khi và chỉ khi $h = \hat g$.
:::

Vậy trong một topos $PX \cong \Omega^X$ với mỗi $X$. Chương 1 đã chứng minh điều này cho các tiền bó (@prop:pshf-power) theo con đường kia, từ vật lũy thừa đến vật tập lũy thừa.

## Vật lũy thừa $B^A$

Cho $A$ và $B$ là các vật của một topos, và cho $e \colon P(A \times B) \times A \to PB$ là ánh xạ của bổ đề, với $X = B$. Cho
$$ S = e^{-1}(\{\}_B) \rightarrowtail P(A \times B) \times A $$
là ảnh ngược của đơn cấu $\{\}_B \colon B \rightarrowtail PB$. Trong các tập hợp, $(R, a) \in S$ khi $a$ có đúng một phần tử tương ứng trong $R$. Cho $\sigma = \chi_S$, và cho $\hat\sigma \colon P(A \times B) \to \Omega^A$ là chuyển vị của nó, theo @lem:etop-power-exponential. Cho $\tau \colon 1 \to \Omega^A$ là chuyển vị của $\top \, !_{1 \times A}$. Trong các tập hợp, $\hat\sigma(R)$ là tập các $a$ có đúng một phần tử tương ứng, và $\tau$ là toàn bộ $A$. Định nghĩa $B^A$ là kéo lùi
$$ i \colon B^A \rightarrowtail P(A \times B) \quad \text{của } \tau \text{ theo } \hat\sigma . $$
Ánh xạ $i$ là một đơn cấu, vì $\tau$ là một đơn cấu có miền $1$.

::: theorem thm:etop-ccc (Một topos là đóng Descartes) {lean="none: Mathlib không có các topos sơ cấp, và chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một phạm trù có các giới hạn hữu hạn. Hai điều kiện sau là tương đương.

1. $\mathcal{E}$ là một topos.
2. $\mathcal{E}$ có một bộ phân loại vật con và là đóng Descartes.

Trong một topos, $B^A$ ở trên, cùng ánh xạ $\operatorname{ev} \colon B^A \times A \to B$ định nghĩa bởi $\{\}_B \operatorname{ev} = e (i \times 1_A)$, là một vật lũy thừa.
:::

::: proof
*Kế hoạch.* Chiều từ 2 đến 1 là @lem:etop-ccc-power. Với chiều từ 1 đến 2, bộ phân loại là @prop:etop-p1. Trước hết ta chỉ ra rằng $\operatorname{ev}$ tồn tại, rồi chỉ ra rằng nó có tính chất của một vật lũy thừa.

*Một phép thử cho $B^A$.* Cho $u \colon Y \to P(A \times B)$. Khi đó $u$ phân tích qua $i$ khi và chỉ khi $\hat\sigma u = \tau \, !_Y$. Cả hai vế là các ánh xạ vào vật lũy thừa $\Omega^A$, nên điều này đúng khi và chỉ khi các chuyển vị của chúng bằng nhau, tức là khi và chỉ khi $\sigma (u \times 1_A) = \top \, !_{Y \times A}$. Theo tính tự nhiên của các ánh xạ phân loại, điều này nói rằng $(u \times 1_A)^{-1}(S)$ là toàn bộ $Y \times A$. Mà $(u \times 1_A)^{-1}(S) = \bigl(e (u \times 1_A)\bigr)^{-1}(\{\}_B)$. Vật con này là toàn bộ $Y \times A$ khi và chỉ khi $e (u \times 1_A)$ phân tích qua $\{\}_B$. Vậy:

$u$ phân tích qua $i$ khi và chỉ khi $e (u \times 1_A) = \{\}_B g$ với một $g \colon Y \times A \to B$ nào đó.

Ánh xạ $g$ là duy nhất, vì $\{\}_B$ là một đơn cấu theo @lem:etop-singleton.

*Ánh xạ $\operatorname{ev}$.* Lấy $u = i$, ánh xạ này phân tích qua $i$. Phép thử cho đúng một ánh xạ $\operatorname{ev} \colon B^A \times A \to B$ với $\{\}_B \operatorname{ev} = e (i \times 1_A)$.

*Sự tồn tại của các chuyển vị.* Cho $g \colon Y \times A \to B$. Theo @lem:etop-power-exponential có một $u \colon Y \to P(A \times B)$ với $e (u \times 1_A) = \{\}_B g$. Theo phép thử, $u = i v$ với một ánh xạ $v \colon Y \to B^A$. Khi đó
$$ \{\}_B \operatorname{ev} (v \times 1_A) = e (i v \times 1_A) = e (u \times 1_A) = \{\}_B g , $$
và $\operatorname{ev}(v \times 1_A) = g$, vì $\{\}_B$ là một đơn cấu.

*Tính duy nhất.* Cho $v' \colon Y \to B^A$ thỏa mãn $\operatorname{ev}(v' \times 1_A) = g$. Cùng phép tính ấy cho $e (i v' \times 1_A) = \{\}_B g = e(u \times 1_A)$. Theo tính duy nhất trong @lem:etop-power-exponential, $i v' = u = i v$. Vì $i$ là một đơn cấu, $v' = v$. Vậy $B^A$ cùng $\operatorname{ev}$ là một vật lũy thừa, và $\mathcal{E}$ là đóng Descartes.
:::

Nhiều sách định nghĩa một topos bằng điều kiện 2 của định lý. Dạng với các vật tập lũy thừa có ít tiên đề hơn, và @sec:etop-colimits dùng dạng ấy.

::: example ex:etop-two-to-three (Các hàm từ ba điểm đến hai điểm)
Cho $A = \{1, 2, 3\}$ và $B = \{1, 2\}$ trong $\mathsf{FinSet}$. Tập $P(A \times B)$ có $2^6 = 64$ phần tử. Một quan hệ $R$ nằm trong $B^A$ khi mỗi cột $a$ của lưới $A \times B$ chứa đúng một điểm của $R$. Mỗi cột trong $3$ cột có $2$ cách chọn, nên $B^A$ có $2^3 = 8$ phần tử, đúng như phải có. @fig:etop-graph-of-function cho thấy một trong số đó. Hàm dưới đây đếm cả hai số và trả về $64$ và $8$.

```go file=examples/F10/finitetopos/sets.go region=functional
// FunctionalRelations counts the relations R ⊆ A × B, for |A| = a and
// |B| = b, and among them the relations in which each element of A has
// exactly one partner. These are the graphs of the functions A -> B.
func FunctionalRelations(a, b int) (all, functional int) {
    for R := 0; R < 1<<(a*b); R++ {
        all++
        ok := true
        for x := 0; x < a; x++ {
            partners := 0
            for y := 0; y < b; y++ {
                partners += R >> (x*b + y) & 1
            }
            if partners != 1 {
                ok = false
            }
        }
        if ok {
            functional++
        }
    }
    return all, functional
}
```
:::

::: figure fig:etop-graph-of-function {fig=f10-etop-graph-of-function width=0.8}
Đồ thị của hàm $f \colon \{1, 2, 3\} \to \{1, 2\}$ với $f(1) = 2$, $f(2) = 1$, $f(3) = 2$, như một tập con của lưới $A \times B$. Mỗi cột chứa đúng một dấu, nên $\hat\sigma$ gửi quan hệ này đến toàn bộ $A$. Chương trình kiểm tra rằng các dấu tạo thành đồ thị của một hàm, và nó đếm được $64$ quan hệ, trong đó $8$ quan hệ là đồ thị.
:::

::: check chk:etop-exponentials
1. Chỉ ra rằng ánh xạ tập một phần tử $\{\}_1 \colon 1 \to P1 = \Omega$ là ánh xạ $\top$.
2. Trong các tập hợp, cho $A = \{1, 2\}$ và $B = \{1, 2, 3\}$. $P(A \times B)$ có bao nhiêu phần tử, và bao nhiêu phần tử trong số đó nằm trong $B^A$?
3. Trong chứng minh của @thm:etop-ccc, việc $\{\}_B$ là một đơn cấu được dùng ở đâu?
:::
