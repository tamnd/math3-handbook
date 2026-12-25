---
title: "Bất đẳng thức đẳng kính"
source: content/N20-geometric-measure-theory/01-hausdorff-coverings/03-hcov-isodiametric.md
source_hash: "c067d756"
translator: agent
reviewed_by: ""
---

N6 đã phát biểu mà không chứng minh hằng số chính xác giữa độ đo Hausdorff và thể tích. Bước còn thiếu là một định lý về một tập. Chứng minh làm cho tập đó tròn dần qua từng bước.

## Một tập có đường kính d không nhất thiết nằm trong một hình cầu có đường kính d

::: pitfall pit:hcov-ball (Chứng minh sai)
“Một tập có đường kính $d$ nằm trong một hình cầu có đường kính $d$, nên thể tích của nó không quá thể tích của hình cầu này.” Nửa đầu là sai. Một tam giác đều cạnh $1$ có đường kính $1$. Hình tròn nhỏ nhất chứa nó có bán kính $\frac{1}{\sqrt3} = 0.577$ chứ không phải $\frac12$.
:::

Khẳng định này đúng với một tập $A$ có $A = -A$. Nếu $x \in A$ thì $-x \in A$, nên $2|x| \le \operatorname{diam} A$. Vậy kế hoạch là thay một tập bằng một tập đối xứng có cùng thể tích mà đường kính không lớn hơn.

::: definition def:hcov-steiner (Phép đối xứng hóa Steiner)
Cho $e \in \mathbb{R}^n$ là một vectơ đơn vị, $e^\perp$ là không gian các vectơ trực giao với $e$, và $A \subset \mathbb{R}^n$ là một tập Borel. Với $x \in e^\perp$, đặt $A_x = \{ t \in \mathbb{R} : x + te \in A \}$. **Phép đối xứng hóa Steiner** theo hướng $e$ biến $A$ thành
$$ A^s = \big\{ x + te : x \in e^\perp , \ A_x \ne \varnothing , \ |t| \le \tfrac12 |A_x| \big\} . $$ {#eq:hcov-steiner}
:::

Mỗi đường thẳng song song với $e$ cắt $A$ theo một tập có một độ dài nào đó. Phép đối xứng hóa thay tập này bằng một đoạn thẳng có cùng độ dài, với trung điểm nằm trong $e^\perp$. Ở đây chữ $s$ là viết tắt của từ “symmetrization” (phép đối xứng hóa), và nó không phải là một số chiều.

::: example ex:hcov-triangle (Một tam giác theo hai hướng)
Cho $T$ là tam giác có các đỉnh $(0, 0)$, $(4, 0)$ và $(1, 3)$. Nó có diện tích $6$ và đường kính $\sqrt{18} = 4.243$. Theo hướng $(0, 1)$, dây cung trên $x$ có độ dài $3x$ với $0 \le x \le 1$ và $4 - x$ với $1 \le x \le 4$. Vậy $T^s$ là hình cánh diều có các đỉnh $(0, 0)$, $(1, \pm\frac32)$ và $(4, 0)$. Diện tích của nó là $6$, và đường kính của nó là $4$.

Bây giờ hãy đối xứng hóa hình cánh diều theo hướng $(1, 0)$. Dây cung của nó ở độ cao $y$ có độ dài $4 - \frac83 |y|$ với $|y| \le \frac32$. Kết quả là hình thoi có các đỉnh $(\pm 2, 0)$ và $(0, \pm\frac32)$, vẫn có diện tích $6$ và đường kính $4$. Nó đối xứng qua gốc tọa độ, nên nó nằm trong hình tròn bán kính $2$ quanh gốc tọa độ. @fig:hcov-steiner cho thấy bước thứ nhất.
:::

::: figure fig:hcov-steiner {fig=n20-hcov-steiner width=0.95}
Phép đối xứng hóa Steiner theo hướng thẳng đứng. Dây cung của tam giác trên $x = 2$ có độ dài $2$. Nó trượt dọc theo đường thẳng chứa nó cho đến khi trung điểm của nó nằm trên trục hoành. Đường kính giảm từ $4.243$ xuống $4$.
:::

::: lemma lem:hcov-steiner (Thể tích và đường kính)
Cho $A \subset \mathbb{R}^n$ là một tập compact và $e$ là một vectơ đơn vị. Khi đó

1. Tập $A^s$ compact và $|A^s| = |A|$;
2. Ta có $\operatorname{diam} A^s \le \operatorname{diam} A$;
3. Tập $A^s$ đối xứng qua $e^\perp$. Nếu $A$ đối xứng qua $v^\perp$ với một vectơ đơn vị $v$ trực giao với $e$ thì $A^s$ cũng vậy.
:::

::: proof
*Phần 1.* Ta có thể giả sử $A \ne \varnothing$. Gọi $P \subset e^\perp$ là tập các $x$ có $A_x \ne \varnothing$. Nó là hình chiếu trực giao của $A$, nên nó compact. Mọi tập $A_x$ nằm trong cùng một khoảng bị chặn $J$. Cho $x_k \to x$ trong $P$. Nếu $t \in A_{x_k}$ với vô hạn $k$ thì $x + te \in A$, vì $A$ đóng. Vậy $\limsup_k 1_{A_{x_k}} \le 1_{A_x}$ trên $J$. Theo bổ đề Fatou cho các hàm $1 - 1_{A_{x_k}} \ge 0$ trên $J$, ta có
$$ \limsup_{k \to \infty} |A_{x_k}| \le |A_x| . $$ {#eq:hcov-usc}
Bây giờ cho $x_k + t_k e \in A^s$ hội tụ tới $x + te$. Khi đó $x \in P$ và $|t| = \lim_k |t_k| \le \limsup_k \frac12 |A_{x_k}| \le \frac12 |A_x|$. Vậy $A^s$ đóng, và nó bị chặn. Theo định lý Tonelli (@thm:fub-tonelli) trong các tọa độ dọc theo $e^\perp$ và $e$, cả hai thể tích đều là $\int_P |A_x| \, dx$.

*Phần 2.* Cho $x + te$ và $y + ue$ là các điểm của $A^s$. Gọi $a$ và $b$ là số nhỏ nhất và số lớn nhất trong $A_x$, còn $c$ và $d$ là các số đó của $A_y$. Khi đó $|t| \le \frac12 (b - a)$ và $|u| \le \frac12 (d - c)$, nên
$$ |t - u| \le \tfrac12 \big( (b - a) + (d - c) \big) = \tfrac12 \big( (b - c) + (d - a) \big) \le \max(b - c, d - a) . $$ {#eq:hcov-chords}
Giả sử số lớn hơn là $b - c$. Các điểm $x + be$ và $y + ce$ thuộc $A$, nên $|x - y|^2 + (t - u)^2 \le |x - y|^2 + (b - c)^2 \le (\operatorname{diam} A)^2$. Nếu số lớn hơn là $d - a$, hãy dùng $x + ae$ và $y + de$.

*Phần 3.* Phát biểu thứ nhất suy ra từ @eq:hcov-steiner. Gọi $R$ là phép đối xứng qua $v^\perp$. Nó biến $e^\perp$ thành chính nó và giữ $e$ cố định. Nếu $R(A) = A$ thì $A_{Rx} = A_x$ với mọi $x \in e^\perp$, do đó $R(A^s) = A^s$.
:::

## Định lý

::: theorem thm:hcov-isodiametric (Bất đẳng thức đẳng kính)
Với mọi tập $A \subset \mathbb{R}^n$, ta có
$$ |A| \le \omega_n \Big( \frac{\operatorname{diam} A}{2} \Big)^n , $$
trong đó $|A|$ là độ đo Lebesgue ngoài và $\operatorname{diam} \varnothing = 0$.
:::

::: proof
Với tập rỗng và với một tập không bị chặn thì không có gì phải chứng minh. Trong trường hợp khác, bao đóng $K$ của $A$ compact, nó có cùng đường kính, và $|A| \le |K|$. Hãy đối xứng hóa $K$ theo hướng $e_1$, rồi đối xứng hóa kết quả theo hướng $e_2$, và cứ thế cho đến $e_n$. Theo @lem:hcov-steiner, tập cuối cùng $K'$ compact với $|K'| = |K|$ và $\operatorname{diam} K' \le \operatorname{diam} K$. Mỗi bước không làm mất tính đối xứng của các bước trước nó, nên $K'$ đối xứng đối với cả $n$ phép đối xứng $x_i \mapsto -x_i$. Hợp lại, chúng cho $K' = -K'$. Vậy $2|x| \le \operatorname{diam} K'$ với mọi $x \in K'$, và $K'$ nằm trong hình cầu bán kính $\frac12 \operatorname{diam} K$ quanh $0$. Do đó $|A| \le |K'| \le \omega_n (\frac12 \operatorname{diam} A)^n$.
:::

Đây là **bất đẳng thức đẳng kính** (isodiametric): trong mọi tập có đường kính cho trước, hình cầu có thể tích lớn nhất. Trong các tập lồi compact, chỉ hình cầu cho đẳng thức (@exr:hcov-isodiametric-equality).

::: example ex:hcov-reuleaux (Tam giác Reuleaux)
Hãy vẽ một tam giác đều cạnh $1$, và quanh mỗi đỉnh vẽ hình tròn bán kính $1$. Giao của ba hình tròn là *tam giác Reuleaux*. Nó gồm tam giác và ba hình viên phân. Mỗi hình quạt tròn có góc $\frac\pi3$ có diện tích $\frac\pi6$, nên mỗi hình viên phân có diện tích $\frac\pi6 - \frac{\sqrt3}4$. Tổng diện tích là $\frac{\sqrt3}4 + 3 ( \frac\pi6 - \frac{\sqrt3}4 ) = \frac{\pi - \sqrt3}2 = 0.7048$. Đường kính của nó là $1$, và khoảng cách giữa hai đường thẳng song song tiếp xúc với nó luôn là $1$. Hình tròn cũng có hai tính chất này, và có diện tích $\frac\pi4 = 0.7854$. Số $d^2/a$ của tam giác Reuleaux trong @ex:hcov-four-numbers sẽ là $1/0.7048 = 1.419$.
:::

@fig:hcov-isodiametric so sánh sáu tập. Thêm đỉnh không phải lúc nào cũng có lợi: hình ngũ giác đều có diện tích lớn hơn hình lục giác đều.

::: figure fig:hcov-isodiametric {fig=n20-hcov-isodiametric width=0.95}
Sáu tập có đường kính $1$ cùng diện tích của chúng. Tam giác Reuleaux có bề rộng $1$ theo mọi hướng, nhưng chỉ có $90$ phần trăm diện tích của hình tròn.
:::

::: check chk:hcov-isodiametric
1. Hãy đối xứng hóa đoạn thẳng từ $(0, 0)$ đến $(1, 1)$ theo hướng $(0, 1)$. Độ dài và đường kính trước và sau là bao nhiêu?
2. Vì sao chứng minh của @thm:hcov-isodiametric chuyển sang bao đóng trước tiên?
3. Một tập trong mặt phẳng có diện tích $1$. Đường kính nhỏ nhất có thể là bao nhiêu?
4. Trong @eq:hcov-chords, vì sao số lớn hơn ít nhất là $0$?
:::
