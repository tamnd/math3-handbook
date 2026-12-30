---
title: Nguyên lý đồng nhất cấu trúc
source: content/F11-homotopy-type-theory/11-structure-identity-principle/04-sipr-principle.md
source_hash: "18834fce"
translator: agent
reviewed_by: ""
---

Một nhóm là một tập hợp có cấu trúc, và một đẳng cấu nhóm là một song ánh bảo toàn cấu trúc. Các tập sắp thứ tự bộ phận, các vị nhóm và các không gian tôpô đều theo cùng một khuôn mẫu. Mục này đặt khuôn mẫu đó vào một định nghĩa, trên một tiền phạm trù $\mathcal{A}$ bất kỳ thay cho các tập hợp. Khi đó nguyên lý nói rằng: nếu $\mathcal{A}$ đơn trị thì các vật có cấu trúc của nó cũng vậy.

## Các khái niệm cấu trúc

Cho $\mathcal{A}$ là một tiền phạm trù với các vật trong $\mathcal{U}_i$ và các cấu xạ trong $\mathcal{U}_j$.

::: definition def:sipr-notion-of-structure (Khái niệm cấu trúc chuẩn) {lean="none: Mathlib states transfer of structure along equivalences for each kind of structure, as Equiv.mulEquiv does for multiplication, and has no general notion of this form; no tie in math3-lean yet"}
Một **khái niệm cấu trúc chuẩn** $(P, H)$ trên $\mathcal{A}$ gồm:

1. một họ $P : \mathcal{A}_0 \to \mathcal{U}_k$; một phần tử $\alpha : P(x)$ là một *cấu trúc* trên $x$;
2. với $x, y : \mathcal{A}_0$, $\alpha : P(x)$, $\beta : P(y)$ và $f : \mathrm{hom}(x, y)$, một mệnh đề $H_{\alpha\beta}(f) : \mathcal{U}_l$; ta đọc nó là “$f$ bảo toàn cấu trúc từ $\alpha$ tới $\beta$”;
3. các phần tử của $H_{\alpha\alpha}(1_x)$, và các ánh xạ $H_{\alpha\beta}(f) \to H_{\beta\gamma}(g) \to H_{\alpha\gamma}(g \circ f)$;
4. một ánh xạ $H_{\alpha\beta}(1_x) \to H_{\beta\alpha}(1_x) \to (\alpha = \beta)$ với mọi $x$ và mọi $\alpha, \beta : P(x)$.

Phần 4 là điều kiện *chuẩn*.
:::

Phần 3 nói rằng các cấu xạ đồng nhất và các cấu xạ hợp thành bảo toàn cấu trúc. Với hai cấu trúc $\alpha, \beta$ trên cùng một vật $x$, viết $\alpha \le \beta$ cho $H_{\alpha\beta}(1_x)$: cấu xạ đồng nhất bảo toàn cấu trúc từ $\alpha$ tới $\beta$. Theo phần 3, quan hệ này có tính phản xạ và tính bắc cầu. Phần 4 nói rằng nó có tính phản xứng. Trên các tập hợp, với các nhóm làm cấu trúc, $\alpha \le \beta$ nói rằng ánh xạ đồng nhất là một đồng cấu, nên nó chỉ đúng khi $\alpha = \beta$. Với các tôpô, $\alpha \le \beta$ nói rằng $\alpha$ mịn hơn $\beta$.

::: lemma lem:sipr-structures-set (Tiền phạm trù các cấu trúc) {lean="none: the statement is about types of structures with their paths, and in Lean every type is a set; no tie in math3-lean yet"}
Cho $(P, H)$ là một khái niệm cấu trúc chuẩn trên $\mathcal{A}$.

1. Mỗi $P(x)$ là một tập hợp.
2. Có một tiền phạm trù $\mathsf{Str}_{(P, H)}(\mathcal{A})$ với các vật $\sum_{x : \mathcal{A}_0} P(x)$, với
$$ \mathrm{hom}\bigl((x, \alpha), (y, \beta)\bigr) := \sum_{f : \mathrm{hom}(x, y)} H_{\alpha\beta}(f), $$
và với các cấu xạ đồng nhất và các cấu xạ hợp thành của $\mathcal{A}$ ở thành phần thứ nhất.
3. Một cấu xạ $(f, h)$ của $\mathsf{Str}_{(P, H)}(\mathcal{A})$ là một đẳng cấu khi và chỉ khi $f$ là một đẳng cấu của $\mathcal{A}$ và $H_{\beta\alpha}(f^{-1})$ đúng. Chính xác hơn, có một tương đương
$$ \bigl((x, \alpha) \cong (y, \beta)\bigr) \simeq \sum_{f : x \cong y} H_{\alpha\beta}(f) \times H_{\beta\alpha}(f^{-1}) $$
giữ nguyên cấu xạ $f$ của $\mathcal{A}$.

Chứng minh không dùng tiên đề nào.
:::

::: proof
Phần 1. Đặt $R(\alpha, \beta) := H_{\alpha\beta}(1_x) \times H_{\beta\alpha}(1_x)$ trên $P(x)$. Nó là một tích các mệnh đề, nên là một mệnh đề. Phần 3 của @def:sipr-notion-of-structure cho $R(\alpha, \alpha)$, và phần 4 cho một ánh xạ $R(\alpha, \beta) \to (\alpha = \beta)$. Vậy $P(x)$ là một tập hợp theo @thm:ntyp-relation-set.

Phần 2. Các cấu xạ tạo thành một kiểu $\Sigma$ trên một tập hợp với các thớ là mệnh đề, nên là một tập hợp theo phần 3 của @thm:ntyp-closure. Cấu xạ đồng nhất là $(1_x, i)$ với phần tử $i$ của $H_{\alpha\alpha}(1_x)$, và $(g, k) \circ (f, h) := (g \circ f, c(h, k))$ với ánh xạ $c$ của phần 3. Với các luật, một đường giữa các cấu xạ là một đường giữa các thành phần thứ nhất của chúng, theo @prop:ntyp-subtype-paths. Các đường này đến từ các luật của $\mathcal{A}$.

Phần 3. Viết $\mathrm{Iso}_H$ cho vế phải. Theo chiều từ trái sang phải, cho $(f, h)$ có nghịch đảo $(g, h')$ trong $\mathsf{Str}_{(P, H)}(\mathcal{A})$. Áp dụng $\mathrm{ap}_{\mathrm{pr}_1}$ vào hai đường của $\mathrm{isIso}$ cho thấy $g$ là một nghịch đảo của $f$ trong $\mathcal{A}$. Ta được $f : x \cong y$ với $f^{-1} \equiv g$, cùng với $h$ và $h'$. Theo chiều từ phải sang trái, cho $f : x \cong y$, $h : H_{\alpha\beta}(f)$ và $h' : H_{\beta\alpha}(f^{-1})$. Khi đó $(f^{-1}, h')$ là một nghịch đảo của $(f, h)$, vì theo @prop:ntyp-subtype-paths, hai đường của $\mathrm{isIso}$ đến từ hai đường của $f$. Cả hai ánh xạ đều giữ nguyên cấu xạ $f$. Hai đẳng cấu của $\mathsf{Str}_{(P, H)}(\mathcal{A})$ có cùng $f$ thì bằng nhau, theo phần 2 của @prop:sipr-isomorphism-property và @prop:ntyp-subtype-paths. Hai phần tử của $\mathrm{Iso}_H$ có cùng $f$ thì bằng nhau theo cùng hai kết quả đó, vì $\mathrm{Iso}_H$ có các thớ là mệnh đề trên $x \cong y$. Vậy hai ánh xạ hợp thành đồng luân với các ánh xạ đồng nhất, và hai ánh xạ là các tương đương nghịch đảo của nhau (phần 2 của @lem:eqvt-biinv-inverse).
:::

@fig:sipr-principle vẽ tiền phạm trù các cấu trúc thành một hình trên $\mathcal{A}$.

::: figure fig:sipr-principle {fig=f11-sipr-principle width=0.8}
Các cấu trúc trên một tiền phạm trù. Ở dưới là hai vật $x$ và $y$ của $\mathcal{A}$ với một đẳng cấu $f$. Ở trên mỗi vật là tập hợp $P(x)$ hoặc $P(y)$ các cấu trúc của nó. Các cấu trúc $\alpha$ và $\beta$ được nối bởi cấu xạ $(f, h)$ của $\mathsf{Str}_{(P, H)}(\mathcal{A})$, trong đó $h$ nói rằng $f$ bảo toàn cấu trúc.
:::

## Nguyên lý

::: theorem thm:sipr-principle (Nguyên lý đồng nhất cấu trúc) {lean="none: the statement needs a univalent category and the paths of its objects, which the proof irrelevant equality of Lean cannot express; no tie in math3-lean yet"}
Cho $\mathcal{A}$ là một phạm trù đơn trị và $(P, H)$ là một khái niệm cấu trúc chuẩn trên $\mathcal{A}$. Khi đó $\mathsf{Str}_{(P, H)}(\mathcal{A})$ là một phạm trù đơn trị. Chứng minh không dùng tiên đề nào ngoài tính đơn trị của $\mathcal{A}$.
:::

Đây là **nguyên lý đồng nhất cấu trúc** (structure identity principle). Nói bằng lời: với các vật có cấu trúc, một đường cũng chính là một đẳng cấu bảo toàn cấu trúc.

::: proof
Cho $(x, \alpha)$ và $(y, \beta)$ là các vật của $\mathsf{Str}_{(P, H)}(\mathcal{A})$, và viết $B(f) := H_{\alpha\beta}(f) \times H_{\beta\alpha}(f^{-1})$ với $f : x \cong y$. Kế hoạch có bốn bước:

1. tách một đường giữa các cặp thành một đường $p : x = y$ và một đường giữa các cấu trúc;
2. thay đường giữa các cấu trúc bằng $B(\mathrm{idtoiso}(p))$;
3. thay $p$ bằng đẳng cấu $\mathrm{idtoiso}(p)$;
4. so sánh ánh xạ hợp thành với $\mathrm{idtoiso}$ tại $\mathrm{refl}$.

Bước 1. Theo @thm:pths-sigma-paths, có một tương đương
$$ \bigl((x, \alpha) = (y, \beta)\bigr) \simeq \sum_{p : x = y} \bigl(\mathrm{transport}^P(p, \alpha) = \beta\bigr). $$

Bước 2. Với mọi $y$, $p : x = y$ và $\beta : P(y)$, ta cho các ánh xạ theo cả hai chiều
$$ \bigl(\mathrm{transport}^P(p, \alpha) = \beta\bigr) \leftrightarrow B(\mathrm{idtoiso}(p)). $$
Bằng quy nạp đường có gốc theo $p$, ta có thể lấy $p \equiv \mathrm{refl}_x$. Khi đó vế trái là $\alpha = \beta$, theo quy tắc tính của phép vận chuyển, và vế phải là $H_{\alpha\beta}(1_x) \times H_{\beta\alpha}(1_x)$, vì $1_x^{-1} \equiv 1_x$. Theo chiều từ trái sang phải, bằng quy nạp đường theo $\alpha = \beta$, phần 3 của @def:sipr-notion-of-structure cho hai phần tử của $H_{\alpha\alpha}(1_x)$. Theo chiều từ phải sang trái, phần 4 cho $\alpha = \beta$. Cả hai vế đều là mệnh đề: vế trái là một kiểu đường trong tập hợp $P(y)$ (@lem:sipr-structures-set), và vế phải là một tích các mệnh đề. Theo @lem:ntyp-logical-equivalence, các ánh xạ là các tương đương, và phần 1 của @thm:eqvt-total cho
$$ \sum_{p : x = y} \bigl(\mathrm{transport}^P(p, \alpha) = \beta\bigr) \simeq \sum_{p : x = y} B(\mathrm{idtoiso}(p)). $$

Bước 3. Ánh xạ $\mathrm{idtoiso} : (x = y) \to (x \cong y)$ là một tương đương, vì $\mathcal{A}$ đơn trị. Theo @thm:eqvt-adjointify, nó có dữ liệu của một tương đương nửa liên hợp. Khi đó phần 1 của @prop:eqvt-type-formers nói rằng $(p, u) \mapsto (\mathrm{idtoiso}(p), u)$ là một tương đương
$$ \sum_{p : x = y} B(\mathrm{idtoiso}(p)) \simeq \sum_{f : x \cong y} B(f). $$
Phần 3 của @lem:sipr-structures-set cho một tương đương từ vế phải tới $(x, \alpha) \cong (y, \beta)$.

Bước 4. Cho $\Phi$ là ánh xạ hợp thành của bốn tương đương; nó là một tương đương theo @prop:eqvt-two-of-three. Ta cho một đường $\Phi(e) = \mathrm{idtoiso}(e)$ với mọi $(y, \beta)$ và $e : (x, \alpha) = (y, \beta)$, bằng quy nạp đường có gốc theo $e$. Với $e \equiv \mathrm{refl}$, Bước 1 cho $(\mathrm{refl}_x, \mathrm{refl}_\alpha)$, và Bước 3 thay $\mathrm{refl}_x$ bằng $\mathrm{idtoiso}(\mathrm{refl}_x) \equiv 1_x$. Vậy $\Phi(\mathrm{refl})$ là một đẳng cấu có cấu xạ với thành phần thứ nhất là $1_x$. Đẳng cấu đồng nhất $\mathrm{idtoiso}(\mathrm{refl}) \equiv 1_{(x, \alpha)}$ cũng có thành phần thứ nhất là $1_x$. Hai cấu xạ bằng nhau theo @prop:ntyp-subtype-paths, và hai đẳng cấu bằng nhau theo phần 2 của @prop:sipr-isomorphism-property. Vậy $\Phi \sim \mathrm{idtoiso}$, và @lem:eqvt-homotopic-equivalence kết thúc chứng minh.
:::

Chứng minh cho nhiều hơn phát biểu. Một đường $(x, \alpha) = (y, \beta)$ cũng chính là một đẳng cấu $f : x \cong y$ cùng với $H_{\alpha\beta}(f)$ và $H_{\beta\alpha}(f^{-1})$. Trên $\mathsf{Set}_i$, điều này được phát biểu như sau.

::: corollary cor:sipr-principle-sets (Nguyên lý trên các tập hợp) {lean="none: the statement needs univalence, which contradicts the proof irrelevant equality of Lean; no tie in math3-lean yet"}
Cho $(P, H)$ là một khái niệm cấu trúc chuẩn trên $\mathsf{Set}_i$, và cho $(X, \alpha)$ và $(Y, \beta)$ là các tập hợp có cấu trúc. Khi đó
$$ \bigl((X, \alpha) = (Y, \beta)\bigr) \simeq \sum_{f : X \cong Y} H_{\alpha\beta}(f) \times H_{\beta\alpha}(f^{-1}), $$
và $\mathrm{refl}$ được đưa tới ánh xạ đồng nhất của $X$. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_i$.
:::

::: proof
@thm:sipr-sets-univalent cho thấy $\mathsf{Set}_i$ đơn trị, với tiên đề cho $\mathcal{U}_i$. Khi đó @thm:sipr-principle áp dụng được, và các Bước 1 đến 3 trong chứng minh của nó cho tương đương. Bước 4 nói rằng $\mathrm{refl}$ được đưa tới ánh xạ đồng nhất.
:::

Ở đây ta viết $(X, \alpha)$ cho vật $((X, u), \alpha)$, và bỏ đi chứng minh $u$ rằng $X$ là một tập hợp.

## Khi điều kiện không đúng

Không thể bỏ điều kiện chuẩn. Lấy $\mathcal{A} := \mathsf{Set}_i$, $P(X) := X$ và $H_{ab}(f) := \mathbf{1}$ với mọi ánh xạ $f$. Các phần 1 đến 3 của @def:sipr-notion-of-structure đúng, và $\mathsf{Str}_{(P, H)}(\mathsf{Set}_i)$ là tiền phạm trù các tập hợp với một điểm được chọn và mọi ánh xạ. Phần 4 không đúng: nó sẽ làm cho hai phần tử bất kỳ của một tập hợp bằng nhau. Kết luận cũng không đúng. Trong tiền phạm trù này, vật $(\mathbf{2}, 0_{\mathbf{2}})$ có hai tự đẳng cấu: ánh xạ đồng nhất và phép đổi chỗ. Theo @thm:pths-sigma-paths, @prop:ntyp-subtype-paths, tiên đề đơn trị cho $\mathcal{U}_i$ và @lem:uafe-transport-ua, một vòng tại $(\mathbf{2}, 0_{\mathbf{2}})$ là một tương đương $e : \mathbf{2} \simeq \mathbf{2}$ cùng với một đường $e(0_{\mathbf{2}}) = 0_{\mathbf{2}}$. Khi đó $e(1_{\mathbf{2}}) = 1_{\mathbf{2}}$, vì $e$ có nghịch đảo và $1_{\mathbf{2}} \ne 0_{\mathbf{2}}$. Vậy $e$ là ánh xạ đồng nhất theo @cor:uafe-equal-maps, và đường $e(0_{\mathbf{2}}) = 0_{\mathbf{2}}$ là duy nhất vì $\mathbf{2}$ là một tập hợp. Vậy có một vòng và có hai đẳng cấu.

Với $H_{ab}(f) := (f(a) = b)$, điều kiện đúng: $H_{ab}(\mathrm{id})$ là $a = b$. Ta được tiền phạm trù các tập hợp có điểm gốc và các ánh xạ bảo toàn điểm gốc, và nó đơn trị theo @thm:sipr-principle. Vật $(\mathbf{2}, 0_{\mathbf{2}})$ của nó có một tự đẳng cấu.

::: check chk:sipr-principle

1. Với khái niệm các tập hợp có điểm gốc cùng các ánh xạ bảo toàn điểm gốc, hãy viết ra các phần 2 đến 4 của @def:sipr-notion-of-structure.
2. Trong Bước 2 của chứng minh @thm:sipr-principle, sự kiện $P(y)$ là một tập hợp được dùng ở đâu?
3. Cho $\mathcal{A}$ đơn trị, $P(x) := \mathbf{1}$ và $H_{\star\star}(f) := \mathbf{1}$. $\mathsf{Str}_{(P, H)}(\mathcal{A})$ là gì?
:::
