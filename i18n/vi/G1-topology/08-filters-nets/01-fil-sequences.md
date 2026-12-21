---
title: Khi dãy không đủ
source: content/G1-topology/08-filters-nets/01-fil-sequences.md
source_hash: "0420d18c"
translator: agent
reviewed_by: ""
---

Trong một không gian mêtric, một điểm nằm trong bao đóng của một tập $A$ khi và chỉ khi có một dãy các điểm của $A$ hội tụ tới nó. Trong một không gian thỏa tiên đề đếm được thứ nhất, điều này vẫn đúng (@thm:sax-sequence-lemma). Hai không gian của các chương trước cho thấy nó sai trong trường hợp tổng quát.

Không gian thứ nhất là đường thẳng đối đếm được $\mathbb{R}_c$. Theo @prop:tsp-cocountable-sequences, một dãy hội tụ trong $\mathbb{R}_c$ chỉ khi nó là hằng kể từ một chỉ số nào đó. Vậy một dãy các điểm của $[0, 1]$ chỉ có thể hội tụ tới một điểm của $[0, 1]$. Nhưng bao đóng của $[0, 1]$ là $\mathbb{R}$, vì mỗi tập mở khác rỗng có phần bù đếm được nên gặp $[0, 1]$. Trong @ex:tmap-cocountable, cùng sự kiện này cho một ánh xạ giữ nguyên giới hạn của mọi dãy mà không liên tục.

Không gian thứ hai là $[0, \omega_1]$, các số thứ tự cho tới và kể cả số thứ tự không đếm được đầu tiên, với tôpô thứ tự (@def:tsp-order-topology). Các điểm của nó nhỏ hơn $\omega_1$ tạo thành không gian $[0, \omega_1)$ của @ex:tsp-omega-one.

::: proposition prop:fil-omega-one (Điểm $\omega_1$)
Trong $[0, \omega_1]$, điểm $\omega_1$ nằm trong bao đóng của $[0, \omega_1)$, và không có dãy nào gồm các điểm của $[0, \omega_1)$ hội tụ tới $\omega_1$.
:::

::: proof
Một tập mở chứa $\omega_1$ thì chứa một khoảng $(\alpha, \omega_1]$ với $\alpha < \omega_1$. Khoảng này chứa số thứ tự đếm được $\alpha + 1$. Vậy mỗi tập mở quanh $\omega_1$ gặp $[0, \omega_1)$, và $\omega_1$ nằm trong bao đóng theo @prop:tsp-closure-limit-points.

Cho $(\alpha_n)$ là một dãy các số thứ tự đếm được. Bản số $\omega_1 = \aleph_0^+$ là chính quy theo @thm:cof-successor-regular, và tập $\{ \alpha_n : n \in \mathbb{N} \}$ là đếm được. Vậy @lem:cof-bounded cho một $\gamma < \omega_1$ với $\alpha_n < \gamma$ với mọi $n$. Tập mở $(\gamma, \omega_1]$ chứa $\omega_1$ và không chứa số hạng nào của dãy. Vậy dãy không hội tụ tới $\omega_1$.
:::

@fig:fil-omega-one minh họa chứng minh. Một dãy các số thứ tự đếm được nằm dưới một cận đếm được, và khoảng phía trên cận đó là một lân cận của $\omega_1$ mà dãy không bao giờ đi vào. Cũng cận này chứng tỏ rằng $[0, \omega_1]$ không thỏa tiên đề đếm được thứ nhất tại $\omega_1$ (@exr:sax-well-ordered-1c).

::: figure fig:fil-omega-one {fig=g1-fil-omega-one width=0.9}
Các số thứ tự cho tới $\omega_1$, vẽ trên một đường thẳng không đúng tỉ lệ. Một dãy $(\alpha_n)$ các số thứ tự đếm được có một cận $\gamma < \omega_1$. Lân cận $(\gamma, \omega_1]$ của $\omega_1$, được tô màu, không chứa số hạng nào của dãy, dù nó chứa không đếm được số thứ tự đếm được.
:::

Các không gian mà ở đó dãy đủ để tìm ra các tập đóng có một tên riêng.

::: definition def:fil-sequential-space (Không gian dãy)
Một tập $A$ của một không gian $X$ là *đóng theo dãy* khi nó chứa mỗi giới hạn của mỗi dãy hội tụ gồm các điểm của $A$. Không gian $X$ là một **không gian dãy** khi mỗi tập đóng theo dãy của $X$ là đóng.
:::

::: lean def:fil-sequential-space
:::

Một tập đóng $A$ là đóng theo dãy. Nếu $x_n \to x$ với mỗi $x_n \in A$ và $x \notin A$ thì tập mở $X \setminus A$ là một lân cận của $x$, và nó không chứa $x_n$ nào. Vậy trong một không gian dãy, các tập đóng chính là các tập đóng theo dãy.

::: proposition prop:fil-first-countable-sequential (Không gian thỏa tiên đề đếm được thứ nhất là không gian dãy)
Mỗi không gian thỏa tiên đề đếm được thứ nhất là một không gian dãy.
:::

::: proof
Cho $A$ là một tập đóng theo dãy, và cho $x \in \overline{A}$. Theo phần 1 của @thm:sax-sequence-lemma, có một dãy các điểm của $A$ hội tụ tới $x$. Vậy $x \in A$, và $A = \overline{A}$ là đóng.
:::

::: lean prop:fil-first-countable-sequential
:::

Vậy mỗi không gian mêtric là một không gian dãy, và đường thẳng Sorgenfrey cũng vậy. Hai không gian ở trên không phải là không gian dãy. Trong $\mathbb{R}_c$, tập $[0, 1]$ đóng theo dãy mà không đóng. Trong $[0, \omega_1]$, tập $[0, \omega_1)$ đóng theo dãy, vì theo @prop:fil-omega-one không có dãy nào gồm các điểm của nó có giới hạn $\omega_1$, và nó không đóng.

Trong một không gian dãy, dãy cũng kiểm tra được tính liên tục. Cho $f \colon X \to Y$ là một ánh xạ sao cho $x_n \to x$ kéo theo $f(x_n) \to f(x)$, và cho $C$ đóng trong $Y$. Nếu $x_n \to x$ với $f(x_n) \in C$ thì $f(x_n) \to f(x)$, và $f(x) \in C$ vì $C$ đóng theo dãy. Vậy $f^{-1}(C)$ đóng theo dãy, do đó đóng, và $f$ liên tục.

Một không gian dãy không nhất thiết thỏa tiên đề đếm được thứ nhất. Không gian Arens của @exr:fil-arens là một không gian dãy, và một điểm của nó không có cơ sở lân cận đếm được. Vậy các không gian dãy tạo thành một lớp rộng hơn, nhưng không phải mọi không gian đều thuộc lớp này. Để đi tới $\omega_1$ từ phía dưới, ta cần một tập chỉ số dài như $[0, \omega_1)$, và trong trường hợp tổng quát là một tập chỉ số lớn như họ các lân cận của một điểm. Mục tiếp theo dùng các tập chỉ số như vậy.

::: check chk:fil-sequences
1. Trong $[0, \omega_1]$, dãy $\alpha_n = n$ có hội tụ không? Nếu có, giới hạn của nó là gì?
2. Không gian $[0, \omega_1)$ có phải là một không gian dãy không?
3. Cho $X$ là một không gian thô có từ hai điểm trở lên. Những tập nào của $X$ là đóng theo dãy? Không gian $X$ có phải là một không gian dãy không?
:::
