---
title: "Quy nạp tương đương"
source: content/F11-homotopy-type-theory/04-univalence-and-function-extensionality/03-uafe-induction.md
source_hash: "d522a569"
translator: agent
reviewed_by: ""
---

Với $A$ cố định, quy nạp đường có gốc chứng minh một phát biểu về mọi đường $p : A = B$ từ trường hợp $\mathrm{refl}_A$ của phát biểu đó (@thm:mltt-based-induction). Tính đơn trị biến các đường trong một vũ trụ thành các tương đương, nên ta trông đợi cùng nguyên lý đó cho mọi tương đương xuất phát từ một kiểu cố định. Mục này chứng minh nguyên lý ấy. Chứng minh đi qua một sự kiện: kiểu của mọi tương đương xuất phát từ $A$ co rút được.

## Các tương đương xuất phát từ một kiểu

Cố định $A : \mathcal{U}_i$. Kiểu $\sum_{B : \mathcal{U}_i} (A \simeq B)$ gom mọi kiểu của $\mathcal{U}_i$ có một tương đương từ $A$. Đây là một kiểu của $\mathcal{U}_{i+1}$, vì kiểu đáy $\mathcal{U}_i$ của nó là một kiểu như thế. Ta áp dụng các kết quả của Chương 3 với $\mathcal{U}_{i+1}$ thay cho vũ trụ $\mathcal{U}$ ở đó.

::: lemma lem:uafe-equivalences-contractible (Các tương đương xuất phát từ một kiểu) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Với $A : \mathcal{U}_i$, kiểu $\sum_{B : \mathcal{U}_i} (A \simeq B)$ co rút được, với tâm $(A, \mathrm{id}_A)$.
:::

::: proof
Các ánh xạ $\mathrm{idtoeqv} : (A = B) \to (A \simeq B)$ tạo thành một họ trên $B : \mathcal{U}_i$. Theo tiên đề cho $\mathcal{U}_i$, mỗi ánh xạ trong đó là một tương đương. Phần 1 của @thm:eqvt-total cho biết rằng ánh xạ toàn phần
$$ \mathrm{tot}(\mathrm{idtoeqv}) : \sum_{B : \mathcal{U}_i} (A = B) \to \sum_{B : \mathcal{U}_i} (A \simeq B), \qquad (B, p) \mapsto (B, \mathrm{idtoeqv}(p)), $$
là một tương đương. Miền xác định của nó là $\mathrm{singl}(A)$, kiểu này co rút được với tâm $(A, \mathrm{refl}_A)$ theo @prop:eqvt-singleton. Một nghịch đảo phải $(k, \varepsilon)$ của $\mathrm{tot}(\mathrm{idtoeqv})$ cho thấy miền đích là một cái co rút của $\mathrm{singl}(A)$. Lát cắt là $k$, phép rút (retraction) là $\mathrm{tot}(\mathrm{idtoeqv})$, và $\varepsilon$ là đồng luân. Theo @prop:eqvt-retract-contractible, miền đích co rút được, với tâm $\mathrm{tot}(\mathrm{idtoeqv})(A, \mathrm{refl}_A) \equiv (A, \mathrm{id}_A)$.
:::

@fig:uafe-induction vẽ phép co rút. Mỗi cặp $(B, e)$ có một đường tới $(A, \mathrm{id}_A)$. Dọc theo đường này, kiểu $B$ chuyển về $A$ và tương đương $e$ chuyển về ánh xạ đồng nhất.

::: figure fig:uafe-induction {fig=f11-uafe-induction width=0.8}
Kiểu của các cặp $(B, e)$ với $e : A \simeq B$. Mỗi cặp có một đường tới tâm $(A, \mathrm{id}_A)$, vẽ thành một mũi tên. Khi đó một phát biểu về mọi cặp được suy ra từ phát biểu tại tâm, nhờ phép vận chuyển dọc theo các đường này.
:::

## Nguyên lý quy nạp

::: theorem thm:uafe-equivalence-induction (Quy nạp tương đương) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Cho $A : \mathcal{U}_i$ và cho $P(B, e) : \mathcal{U}_k$ là một họ trên $B : \mathcal{U}_i$ và $e : A \simeq B$, với một vũ trụ $\mathcal{U}_k$ bất kỳ. Với mỗi $d : P(A, \mathrm{id}_A)$ có
$$ s : \prod_{B : \mathcal{U}_i} \prod_{e : A \simeq B} P(B, e) $$
cùng với một đường $s(A, \mathrm{id}_A) = d$.
:::

Kế hoạch chính là cách chứng minh chiều $2 \Rightarrow 3$ trong @thm:eqvt-fundamental-identity, viết lại cho trường hợp này. Ta chuyển $d$ từ tâm tới mỗi cặp dọc theo một đường của phép co rút. Ta sửa phép co rút để đường của nó tại tâm là $\mathrm{refl}$. Khi đó kết quả tại tâm là $d$, sai khác một đường.

::: proof
Viết $E := \sum_{B : \mathcal{U}_i} (A \simeq B)$ và $c := (A, \mathrm{id}_A)$. Gọi $K : \prod_{w : E} (c = w)$ là phép co rút của @lem:uafe-equivalences-contractible.

Bước 1. Đặt $K'(w) := K(c)^{-1} \bullet K(w)$. Khi đó $K'(w) : c = w$, và luật $p^{-1} \bullet p = \mathrm{refl}$ của @sec:pths-concatenation cho một đường $\nu : K'(c) = \mathrm{refl}_c$.

Bước 2. Định nghĩa $\hat{P} : E \to \mathcal{U}_k$ là $\hat{P}(w) := P(\mathrm{pr}_1(w), \mathrm{pr}_2(w))$. Định nghĩa này có kiểu đúng, vì $\mathrm{pr}_2(w) : A \simeq \mathrm{pr}_1(w)$. Khi đó $\hat{P}((B, e)) \equiv P(B, e)$ theo các quy tắc tính của các phép chiếu.

Bước 3. Đặt $s(B, e) := \mathrm{transport}^{\hat{P}}(K'((B, e)), d)$. Vì $d : \hat{P}(c)$ và $K'((B, e)) : c = (B, e)$, ta được $s(B, e) : P(B, e)$.

Bước 4. Tại tâm, $s(A, \mathrm{id}_A) \equiv \mathrm{transport}^{\hat{P}}(K'(c), d)$. Áp dụng hàm $q \mapsto \mathrm{transport}^{\hat{P}}(q, d)$ cho $\nu$. Ta được một đường tới $\mathrm{transport}^{\hat{P}}(\mathrm{refl}_c, d)$, và hạng thức này là $d$ theo quy tắc tính của phép vận chuyển.
:::

Ta gọi nguyên lý này là **quy nạp tương đương**. Giống như với tiên đề, quy tắc tính của nguyên lý này chỉ đúng nhờ một đường: giá trị $s(A, \mathrm{id}_A)$ không phải là $d$ theo phán đoán, vì $K'(c)$ không phải là $\mathrm{refl}_c$ theo phán đoán. Trong mỗi lần dùng dưới đây, ta theo dõi đường $s(A, \mathrm{id}_A) = d$.

::: pitfall pit:uafe-free-end (Đầu kia phải thay đổi được)
Quy nạp tương đương cần một phát biểu về mọi cặp $(B, e)$, với $B$ tự do. Nó không chứng minh một phát biểu về các tương đương $\mathbf{2} \simeq \mathbf{2}$ với cả hai đầu cố định. Chẳng hạn, nó không chứng minh rằng mỗi $e : \mathbf{2} \simeq \mathbf{2}$ bằng $\mathrm{id}_{\mathbf{2}}$, một điều sai với $\mathrm{exch}$ theo @prop:uafe-universe-not-set. Với quy nạp đường và các vòng cũng vậy (@sec:mltt-identity).
:::

::: example ex:uafe-invariance (Các tính chất chuyển được dọc theo các tương đương)
Cho $Q : \mathcal{U}_i \to \mathcal{U}_k$ là một họ bất kỳ, đọc như một tính chất của các kiểu. Với mỗi $e : A \simeq B$, ta dựng một ánh xạ $Q(A) \to Q(B)$. Lấy $P(B, e) := Q(A) \to Q(B)$ và $d := \mathrm{id}_{Q(A)}$. @thm:uafe-equivalence-induction cho các ánh xạ này, và ánh xạ ứng với $\mathrm{id}_A$ là $\mathrm{id}_{Q(A)}$, sai khác một đường. Chẳng hạn, nếu $A$ có một phần tử $a$ với $\prod_{x : A} (a = x)$ thì $B$ cũng có một phần tử như thế. Ở đây $Q(X) := \mathrm{isContr}(X)$ (@def:idty-contractible).
:::

Ánh xạ của @ex:uafe-invariance cũng có thể viết là $\mathrm{transport}^Q(\mathrm{ua}(e), -)$. @sec:uafe-structure chứng minh rằng hai ánh xạ này bằng nhau sai khác một đường, và dùng quy nạp tương đương cho việc đó. Mục tiếp theo dùng quy nạp tương đương để chứng minh tính ngoại diên của hàm.

::: check chk:uafe-induction

1. Chứng minh của @lem:uafe-equivalences-contractible dùng tiên đề ở đâu, và cho vũ trụ nào?
2. Trong chứng minh của @thm:uafe-equivalence-induction, vì sao ta thay $K$ bằng $K'$?
3. Hãy dùng quy nạp tương đương để đưa ra, với mỗi $e : A \simeq B$, một ánh xạ $(A \to A) \to (B \to B)$. Với $\mathrm{id}_A$, bạn thu được ánh xạ nào, sai khác một đường?
:::
