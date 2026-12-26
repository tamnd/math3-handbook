---
title: "Tiên đề Martin"
source: content/F9-forcing/09-martins-axiom/02-itma-axiom.md
source_hash: "47b4d131"
translator: agent
reviewed_by: ""
---

Bổ đề Rasiowa-Sikorski nói về mọi poset và đếm được tập trù mật. Nếu ta đòi hỏi nhiều tập trù mật hơn, ta phải trả giá bằng một điều kiện đặt lên các poset. Hai ví dụ nhỏ cho thấy điều đó.

- Cho $\mathbb{P} = \operatorname{Fn}(\omega, \omega_1)$. Với $\alpha < \omega_1$, cho $D_\alpha$ là tập các điều kiện nhận $\alpha$ làm một giá trị. Với $n \in \omega$, cho $E_n$ là tập các điều kiện xác định tại $n$. Một bộ lọc gặp tất cả $\aleph_1$ tập trù mật này cho một hàm từ $\omega$ lên $\omega_1$. Không có hàm nào như vậy.
- Cho $\mathbb{P} = \operatorname{Fn}(\omega, 2)$, một poset đếm được. Một bộ lọc gặp *mọi* tập trù mật của $\mathbb{P}$ cho một hàm $g: \omega \to 2$ khác với mỗi hàm $f: \omega \to 2$, nên khác với chính $g$. Không có bộ lọc nào như vậy.

Trong ví dụ thứ nhất, poset có một phản xích không đếm được. Trong ví dụ thứ hai, có quá nhiều tập trù mật. Tiên đề tránh cả hai điều đó.

## Phát biểu

Trong các mục từ 9.2 đến 9.4, không có mô hình $M$ nào và không có bộ lọc generic nào trên một mô hình. Ta làm việc trong ZFC, và ta thêm một giả thiết khi cần đến nó.

::: definition def:itma-ma (Tiên đề Martin)
Cho $\kappa$ là một bản số vô hạn. Ký hiệu $\mathrm{MA}(\kappa)$ chỉ phát biểu sau:

> Cho $\mathbb{P}$ là một poset forcing có điều kiện xích đếm được, và cho $\mathcal{D}$ là một tập gồm không quá $\kappa$ tập con trù mật của $\mathbb{P}$. Khi đó có một bộ lọc $G$ trên $\mathbb{P}$ với $G \cap D \ne \emptyset$ với mỗi $D \in \mathcal{D}$.

**Tiên đề Martin**, ký hiệu $\mathrm{MA}$, là phát biểu rằng $\mathrm{MA}(\kappa)$ đúng với mỗi bản số vô hạn $\kappa < 2^{\aleph_0}$.
:::

Nhắc lại rằng một bộ lọc như vậy được gọi là $\mathcal{D}$-generic (@def:fpos-generic). Trong giải tích, người ta tìm một điểm thuộc nhiều tập mở trù mật. Hai câu hỏi này liên quan với nhau, và Chương 4 so sánh chúng trong trường hợp đếm được tập.

::: proposition prop:itma-bounds (Phạm vi của tiên đề)
1. Phát biểu $\mathrm{MA}(\aleph_0)$ đúng, ngay cả đối với các poset không có ccc.
2. Nếu $\kappa < \lambda$ là các bản số vô hạn, thì từ $\mathrm{MA}(\lambda)$ suy ra $\mathrm{MA}(\kappa)$.
3. Phát biểu $\mathrm{MA}(2^{\aleph_0})$ sai. Vậy từ $\mathrm{MA}(\kappa)$ suy ra $\kappa < 2^{\aleph_0}$.
4. Từ CH suy ra $\mathrm{MA}$.
:::

::: proof
*Phần 1* là @lem:fpos-rasiowa-sikorski.

*Phần 2.* Một tập gồm không quá $\kappa$ tập trù mật có không quá $\lambda$ phần tử.

*Phần 3.* Cho $\mathbb{P} = \operatorname{Fn}(\omega, 2)$. Poset này đếm được, nên mỗi phản xích trong đó đều đếm được. Với $n \in \omega$, đặt $E_n = \{p : n \in \operatorname{dom}(p)\}$. Với $f: \omega \to 2$, đặt
$$ D_f = \{p : p(n) \ne f(n) \text{ với một } n \in \operatorname{dom}(p)\} . $$
Các tập này trù mật: ta có thể mở rộng một hàm hữu hạn tại một chỗ mà hàm chưa xác định, với giá trị tùy ý. Có $\aleph_0 + 2^{\aleph_0} = 2^{\aleph_0}$ tập như vậy. Giả sử có một bộ lọc $G$ gặp tất cả các tập này. Hai phần tử bất kỳ của $G$ có một mở rộng chung, nên $g = \bigcup G$ là một hàm. Hàm này xác định trên toàn bộ $\omega$, vì $G$ gặp mỗi $E_n$. Vì $G$ gặp $D_f$, ta có $g \ne f$. Điều đó đúng với mỗi $f: \omega \to 2$, kể cả với $f = g$. Đây là một mâu thuẫn. Nếu $\kappa \ge 2^{\aleph_0}$, thì $\mathrm{MA}(\kappa)$ sai theo phần 2.

*Phần 4.* Nếu $2^{\aleph_0} = \aleph_1$, thì $\aleph_0$ là bản số vô hạn duy nhất nhỏ hơn $2^{\aleph_0}$. Vậy MA chính là phần 1.
:::

Vậy chỉ riêng MA thì yếu: tiên đề này đúng trong $\mathbf{L}$. Tiên đề cho ta điều gì mới là cặp “MA và phủ định của CH”. Từ cặp này suy ra $\mathrm{MA}(\aleph_1)$, và hầu hết các hệ quả dưới đây chỉ dùng $\mathrm{MA}(\aleph_1)$. Ngược lại, $\mathrm{MA}(\aleph_1)$ cho $2^{\aleph_0} > \aleph_1$ theo phần 3.

::: example ex:itma-atoms (Một poset không có gì xảy ra)
Cho $\mathbb{P}$ có một *nguyên tử*, tức là một điều kiện $a$ có các mở rộng đôi một tương thích. Khi đó $G = \{p : p \text{ tương thích với } a\}$ gặp mọi tập trù mật, vì mỗi tập trù mật chứa một mở rộng của $a$. Tập $G$ là một bộ lọc. Thật vậy, cho $p, q \in G$, và lấy $p' \le p, a$ và $q' \le q, a$. Khi đó $p'$ và $q'$ tương thích, và một mở rộng chung $r$ của chúng nằm dưới $p$ và $q$, và $r$ thuộc $G$. Đối với các poset như vậy, toàn bộ MA đúng mà không cần tiên đề nào. Vậy tiên đề chỉ nói điều gì mới về các poset không có nguyên tử.
:::

## Chỉ cần các poset nhỏ

Một poset có ccc có thể có lực lượng tùy ý. Nhưng chỉ có $\kappa$ tập trù mật là quan trọng, và một tập trù mật chỉ đòi hỏi một mở rộng của mỗi điều kiện. Vậy một phần của poset có lực lượng $\kappa$ đã chứa mọi thứ ta cần. Điều này sẽ quan trọng trong Mục 9.7: có quá nhiều poset, nên ta không xử lý được tất cả, nhưng không có quá nhiều poset có lực lượng nhỏ hơn $2^{\aleph_0}$.

::: lemma lem:itma-small (Chỉ cần các poset nhỏ)
Cho $\kappa$ là một bản số vô hạn. Giả sử phát biểu trong @def:itma-ma đúng với mọi poset $\mathbb{P}$ có ccc và thỏa mãn $|\mathbb{P}| \le \kappa$. Khi đó $\mathrm{MA}(\kappa)$ đúng.
:::

::: proof
Cho $\mathbb{P}$ có ccc, và cho $\mathcal{D}$ là một tập gồm không quá $\kappa$ tập con trù mật của $\mathbb{P}$. Với mỗi $D \in \mathcal{D}$, chọn một hàm $e_D: \mathbb{P} \to D$ với $e_D(p) \le p$. Chọn thêm một hàm $c: \mathbb{P} \times \mathbb{P} \to \mathbb{P}$ sao cho $c(p, q)$ là một mở rộng chung của $p$ và $q$ nếu chúng tương thích, và $c(p, q) = \mathbb{1}$ nếu không.

*Bước 1: một phần nhỏ và đóng.* Đặt $Q_0 = \{\mathbb{1}\}$. Khi đã có $Q_n$, cho $Q_{n + 1}$ gồm $Q_n$, mọi $e_D(p)$ và mọi $c(p, q)$ với $D \in \mathcal{D}$ và $p, q \in Q_n$. Bằng quy nạp, $|Q_n| \le \kappa$, vì $\kappa \cdot \kappa = \kappa$. Đặt $\mathbb{Q} = \bigcup_n Q_n$, với thứ tự của $\mathbb{P}$. Khi đó $|\mathbb{Q}| \le \kappa$, và $\mathbb{Q}$ đóng với $c$ và với mọi $e_D$.

*Bước 2: poset $\mathbb{Q}$ có ccc.* Cho $p, q \in \mathbb{Q}$ tương thích trong $\mathbb{P}$. Khi đó $c(p, q) \in \mathbb{Q}$ là một mở rộng chung, nên chúng tương thích trong $\mathbb{Q}$. Vậy một phản xích trong $\mathbb{Q}$ là một phản xích trong $\mathbb{P}$, và phản xích này đếm được.

*Bước 3: bộ lọc.* Với $D \in \mathcal{D}$, tập $D \cap \mathbb{Q}$ trù mật trong $\mathbb{Q}$, vì $e_D(p) \in D \cap \mathbb{Q}$ với mỗi $p \in \mathbb{Q}$. Theo giả thiết, có một bộ lọc $H$ trên $\mathbb{Q}$ gặp mỗi tập $D \cap \mathbb{Q}$. Đặt
$$ G = \{p \in \mathbb{P} : q \le p \text{ với một } q \in H\} . $$
Tập này đóng lên trên. Nếu $p, p' \in G$, với $q \le p$ và $q' \le p'$ trong $H$, thì $H$ chứa một mở rộng chung của $q$ và $q'$, và mở rộng này nằm dưới $p$ và $p'$. Vậy $G$ là một bộ lọc trên $\mathbb{P}$, và từ $H \subseteq G$ ta được $G \cap D \ne \emptyset$ với mỗi $D \in \mathcal{D}$.
:::

Bước 2 cần đến hàm $c$. Nếu không có hàm này, thì có thể xảy ra trường hợp hai điều kiện của $\mathbb{Q}$ có mọi mở rộng chung nằm ngoài $\mathbb{Q}$. Khi đó $\mathbb{Q}$ có thể có một phản xích lớn mà không phải là một phản xích trong $\mathbb{P}$.

::: remark rem:itma-form (Cách dùng tiên đề)
Mọi chứng minh dùng MA đều có cùng một dạng.

1. Ta muốn có một đối tượng: một tập mở, một tập các số tự nhiên, một nhánh của một cây.
2. Một điều kiện cho một phần hữu hạn hoặc một phần nhỏ của đối tượng, và cũng có thể chứa một lời hứa về phần còn lại.
3. Ta chứng minh rằng poset có ccc. Đây là phần khó.
4. Với mỗi yêu cầu đối với đối tượng, ta tìm một tập trù mật. Có ít hơn $2^{\aleph_0}$ yêu cầu.
5. Bộ lọc cho đối tượng.
:::

Bước thứ ba cũng có một khuôn mẫu. Nếu các phần hữu hạn đến từ một tập đếm được, và hai điều kiện có cùng phần hữu hạn thì tương thích, thì poset có ccc. Thật vậy, trong không đếm được điều kiện, có hai điều kiện có cùng phần hữu hạn. Khi đó các lời hứa có thể lớn tùy ý. Hai trong số các poset ở hai mục tiếp theo thuộc loại này.

::: pitfall
MA không phải là một phát biểu về các bộ lọc generic trên một mô hình. Bộ lọc $G$ là một tập trong vũ trụ mà ta đang làm việc. Bộ lọc này gặp $\kappa$ tập trù mật cho trước, và theo phần 3 của @prop:itma-bounds, nó không thể gặp mọi tập trù mật nếu $\mathbb{P} = \operatorname{Fn}(\omega, 2)$.
:::

::: check chk:itma-axiom
1. Chứng minh của $\neg \mathrm{MA}(2^{\aleph_0})$ dùng việc $G$ là một bộ lọc ở đâu?
2. Giả sử $\mathrm{MA}(\aleph_5)$ đúng. Bạn có thể nói gì về $2^{\aleph_0}$?
3. Trong chứng minh của @lem:itma-small, cho $\mathbb{P}$ đếm được. Bạn có thể nói gì về $\mathbb{Q}$?
4. Một poset gồm $\mathbb{1}$ và không đếm được điều kiện đôi một không tương thích nằm dưới $\mathbb{1}$. Có một bộ lọc nào gặp mọi tập trù mật hay không?
:::
