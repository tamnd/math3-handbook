---
title: "Lời giải"
source: content/F9-forcing/10-measurable-cardinals/solutions.md
source_hash: "ec5adf6f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:msbl-opening
1. Đặt $m'(B) = m(f^{-1}(B))$ với $B \subseteq T$. Phép lấy nghịch ảnh giữ các hợp rời, nên tính chất 3 đúng. Tính chất 2 là giả thiết về $f$, và $m'(T) = m(S) = 1$.
2. Lập luận không còn đúng ngay ở bước đầu tiên: $A_n \in U$ có nghĩa là $5 > n$, nên $A_n \notin U$ với $n \ge 5$. Thật ra siêu lọc $U$ này đóng với mọi giao. Hai hàm bằng nhau trên một tập thuộc $U$ khi và chỉ khi chúng có cùng một giá trị tại $5$. Vì $f_n(5) = \max(5 - n, 0)$, các hàm $f_n$ với $n \ge 5$ bằng nhau trên một tập như vậy.
3. Nếu không, thì mỗi tập $S \setminus g^{-1}(\{n\})$ đều thuộc $U$. Giao của các tập này rỗng, và giao đó cũng sẽ thuộc $U$.
:::

::: answer chk:msbl-measurable
1. Có. Mỗi giao của các tập chứa $0$ đều chứa $0$. Vậy nếu không có chữ “không chính”, thì mỗi bản số không đếm được sẽ là đo được.
2. Ít nhất một $B_n$ là tập lớn, vì hợp của đếm được tập có độ đo $0$ cũng có độ đo $0$. Nếu các tập đôi một rời nhau, thì có đúng một tập là tập lớn. Nếu không, có thể có nhiều tập lớn.
3. Với mỗi $\xi < \kappa$, tập $\kappa \setminus \{\xi\}$ thuộc $U$. Đó là $\kappa < \kappa^+$ tập, và giao của chúng rỗng.
4. Chứng minh vẫn đúng ở mọi chỗ. Ta có $2^\omega \ge \omega_1$, và giao của $\omega$ tập $A_\alpha$ là tập lớn, vì $U$ là $\aleph_1$-đầy đủ. Vậy không có siêu lọc không chính $\aleph_1$-đầy đủ nào trên $\omega_1$. Đây là một chứng minh thứ hai của @thm:club-ulam.
:::

::: answer chk:msbl-normal
1. Phép lấy nghịch ảnh qua $f$ giữ các giao, nên $D$ là $\kappa$-đầy đủ. Mỗi $f^{-1}(\{\gamma\})$ có nhiều nhất một phần tử, nên $D$ không chính. Tập các số thứ tự kế tiếp thuộc $D$. Đặt $g(\alpha + 1) = \alpha$, và $g(\xi) = 0$ với các $\xi$ khác. Khi đó $g(\xi) < \xi$ trên một tập thuộc $D$. Nhưng $g$ nhận mỗi giá trị $\gamma$ tại đúng một số thứ tự kế tiếp, nên hàm này không phải là hàm hằng trên bất kỳ tập nào thuộc $D$.
2. Hàm đồng nhất, trên một tập lớn. Nếu $g <_U \mathrm{id}$, thì $g$ là hàm hằng trên một tập lớn, nên $g \notin \mathcal{F}$. Vậy hàm đồng nhất là một hàm nhỏ nhất trong $\mathcal{F}$. Nếu $h$ là một hàm nhỏ nhất khác, thì cả $h <_U \mathrm{id}$ lẫn $\mathrm{id} <_U h$ đều không đúng, và do đó $h =_U \mathrm{id}$.
3. Ngay từ đầu: $\omega_1$ không đo được, nên trên đó không có siêu lọc chuẩn tắc nào. Với mỗi $\alpha$, ta vẫn có thể chọn một tập không đếm được $H_\alpha$ có cùng một màu. Nhưng giao chéo của các tập không đếm được có thể là $\{0\}$.
4. Có thể có vô hạn màu, nếu số màu ít hơn $\kappa$. Với $\kappa$ màu, định lý sai. Chỉ có $\kappa$ cặp, nên ta có thể tô các cặp bằng những màu đôi một khác nhau. Khi đó không có tập nào có ba điểm là thuần nhất.
:::

::: answer chk:msbl-ultrapower
1. Phần tử $[c_\emptyset]$. Lớp của nó đối với $=_U$ gồm mọi $f$ với $\{s : f(s) = \emptyset\} \in U$. Bên ngoài một tập lớn, một hàm $f$ như vậy có thể có giá trị bất kỳ.
2. Công thức “$z = \{x, y\}$” đúng với $f(s), a(s), b(s)$ tại mỗi $s$. Theo @thm:msbl-los, công thức này đúng trong $M$ với $[f], [a], [b]$. Vì $M$ bắc cầu, nó cũng đúng trong $\mathbf{V}$.
3. Trong bước cho $\neg \varphi$. Đối với một bộ lọc, $A \notin U$ không kéo theo $S \setminus A \in U$.
4. Dãy $([f_n])_{n \in \omega}$ tồn tại trong $\mathbf{V}$. Câu này chỉ nói rằng không có *phần tử nào của siêu lũy thừa* thỏa mãn định nghĩa của một dãy như vậy. Vậy không có phần tử nào của $\operatorname{Ult}(\mathbf{V}, U)$ đại diện cho dãy này.
:::

::: answer chk:msbl-embedding
1. Với $\alpha < \kappa$, ta có $\alpha = j(\alpha)$, và $j(\alpha) \in j(X)$ khi và chỉ khi $\alpha \in X$. Nếu $X \subseteq \beta < \kappa$, thì $j(X) \subseteq j(\beta) = \beta$. Vậy $j(X) = X$.
2. Vì $\kappa = [\mathrm{id}]$, hàm $\xi \mapsto \xi + 1$ đại diện cho $\kappa + 1$, và hàm $\xi \mapsto 2^{|\xi|}$ đại diện cho $(2^\kappa)^M$. Điều này suy ra từ @thm:msbl-los, áp dụng cho định nghĩa của các số thứ tự này.
3. Không. Cận trên nhỏ nhất của các $j(\alpha) = \alpha$ là $\kappa$, và $\kappa < j(\kappa)$.
4. Không. Các số tự nhiên và $\omega$ có các định nghĩa $\Delta_0$, nên $j(n) = n$ và $j(\omega) = \omega$. Vậy $\kappa > \omega$, và theo phần 2 của @thm:msbl-embedding, $\kappa$ đo được. Khi đó $\kappa$ không đạt tới được, còn $\omega_1$ thì không có tính chất này.
:::

::: answer chk:msbl-scott
1. Ở cuối. Ta vẫn được $M = \mathbf{V}$, và $\kappa$ và $j(\kappa)$ đều đo được. Nhưng hai bản số đo được khác nhau không phải là một mâu thuẫn. Với một $\kappa$ bất kỳ, ta có thể dùng $U \notin M$ để thay thế.
2. Có, chẳng hạn $N = \mathbf{L}$. Chiều ngược lại cũng có thể xảy ra, nếu các bản số đo được là phi mâu thuẫn. Cho $\kappa$ đo được trong $N = \mathbf{L}[U]$ (@exr:msbl-l-of-u), và cho $\mathbf{V} = N[G]$, trong đó $G$ làm cho $\kappa$ đếm được. Khi đó $\mathbf{V} = \mathbf{L}[A]$ với một tập $A$ mã hóa $U \cap N$ và $G$. Một bản số $\mu$ đo được trong $\mathbf{V}$ nằm trên $\kappa$, nên $A \in V_\mu$. Điều này mâu thuẫn với @ex:msbl-l-of-real.
3. Đúng các siêu lũy thừa với $U$ chính. Theo @thm:msbl-ultrapower-wf, siêu lọc $U$ phải là đầy đủ đếm được. Một siêu lọc không chính như vậy sẽ cho một bản số đo được theo @prop:msbl-least.
:::

::: answer chk:msbl-reals-of-l
1. Một $X$ đếm được có phép co là $L_\beta$ với $\beta$ đếm được. Bước cuối của chứng minh viết mỗi $x \in P$ thành $\pi(y)$, và để làm điều đó, phép co phải là toàn bộ $L_\kappa$. Vậy ta cần $|X| = \kappa$.
2. Không. Phép co của $B$ là $L_\kappa$, nên $B$ chứa $\kappa$ số thứ tự. Trong chứng minh sẽ có $\kappa$ màu, còn @thm:msbl-rowbottom cần ít màu hơn.
3. Có. Theo @thm:msbl-silver, bản số $\aleph_\omega^{\mathbf{V}}$ không đạt tới được trong $\mathbf{L}$. Dãy $\aleph_0, \aleph_1, \aleph_2, \dots$ của $\mathbf{V}$ đồng cuối trong bản số này, và dãy đó không phải là một phần tử của $\mathbf{L}$.
:::

::: answer chk:msbl-hierarchy
1. Poset này có $\kappa$ phần tử. Vậy $\kappa$ là hợp của $\kappa$ tập $A^0_r \cup A^1_r$, và tất cả các tập này có thể có độ đo $0$. Thật ra $\kappa$ đếm được trong $M[G]$.
2. Trước hết, cưỡng bức CH bằng poset cho lý thuyết 1 trong @cor:msbl-ch. Trong mô hình mới, $\kappa$ đo được và $\aleph_n^{\aleph_0} = \aleph_n$ với $n \ge 1$. Sau đó, cưỡng bức với $\operatorname{Fn}(\omega_n \times \omega, 2)$, một poset có $\aleph_n < \kappa$ phần tử. Theo @thm:cnch-continuum, ta được $2^{\aleph_0} = \aleph_n$, và $\kappa$ vẫn đo được.
3. Cho $j : \mathbf{V} \to M$ với $V_{\kappa + 2} \subseteq M$, và cho $U$ là một siêu lọc không chính $\kappa$-đầy đủ trên $\kappa$. Khi đó $U \in V_{\kappa + 2}$, nên $U \in M$ và $\kappa$ đo được trong $M$. Vậy câu “có một bản số đo được nhỏ hơn $j(\kappa)$” đúng trong $M$. Theo tính sơ cấp, có một bản số đo được nhỏ hơn $\kappa$.
4. Với $\lambda = \kappa$, phép nhúng $j$ thỏa mãn cả hai điều kiện, theo @prop:msbl-closure. Với $\lambda = \kappa^+$ thì không. Giả sử dãy các $j(\alpha)$ với $\alpha < \kappa^+$ thuộc $M$. Dãy này đồng cuối trong $j(\kappa^+)$, vì mỗi hàm từ $\kappa$ vào $\kappa^+$ đều bị chặn. Vậy trong $M$, $j(\kappa^+)$ có độ đồng cuối không vượt quá $\kappa^+ < j(\kappa^+)$. Nhưng $j(\kappa^+)$ chính quy trong $M$.
:::

::: answer chk:msbl-computing
1. Với $a = 1$, màu đỏ có $2, 4, 6, 8$ và màu xanh có $3, 5, 7$, nên $H_1 = \{2, 4, 6, 8\}$. Từ đó trở đi, mọi cặp đều xanh. Danh sách là $1$ (đỏ), $2$, $4$, $6$ (xanh), $8$ (tự do), và kết quả là $\{2, 4, 6, 8\}$. Kết quả này lớn nhất có thể: một tập xanh chỉ có các số chẵn hoặc chỉ có các số lẻ. Một tập đỏ có nhiều nhất một số chẵn và nhiều nhất một số lẻ.
2. Các cỡ là $100, 33, 11, 4, 1, 0$. Vậy $t(100) = 5$ và $h(100) = 1 + \lceil 4 / 3 \rceil = 3$.
3. Mệnh đề cho $t(6) = 3$ và $h(6) = 2$, tức là chỉ hai điểm. Cận này yếu hơn sự thật.
:::

## Bài tập

::: solution exr:msbl-principal
Nếu mọi tập $A_i$ đều chứa $a$, thì $\bigcap_i A_i$ chứa $a$, dù có bao nhiêu tập. Ngược lại, lấy $\mu > 2^{|S|}$. Khi đó giao $A$ của *mọi* tập thuộc $U$ cũng thuộc $U$, nên giao này có một phần tử $a$. Tập $A$ không phải là tập con của $S \setminus \{a\}$, nên $S \setminus \{a\}$ không thuộc $U$. Do đó $\{a\} \in U$, và $U$ là siêu lọc chính.
:::

::: solution exr:msbl-small-unions
Một tập $N$ có độ đo $0$ khi và chỉ khi $S \setminus N \in U$. Theo luật De Morgan, $S \setminus \bigcup_i N_i = \bigcap_i (S \setminus N_i)$. Vậy phát biểu về các hợp của các tập $N_i$ chính là phát biểu về các giao của phần bù của chúng.

Cho $S$ được cắt thành ít hơn $\mu$ phần. Nếu tất cả các phần đều có độ đo $0$, thì $S$ sẽ có độ đo $0$. Vậy có một phần là tập lớn. Hai phần cùng là tập lớn sẽ có giao $\emptyset \in U$.
:::

::: solution exr:msbl-omega
Có một siêu lọc không chính trên $\omega$ (@thm:club-ultrafilter-exists), và mỗi siêu lọc đều đóng với các giao của ít hơn $\omega$ tập. Vậy chỉ có chữ “không đếm được” là không đúng. Cả hai phần của chứng minh đều đúng với $\omega$: một hợp hữu hạn của các tập hữu hạn là hữu hạn, và $2^n < \omega$ với $n < \omega$.

Không có siêu lọc nào như vậy. Đặt $f(n) = n - 1$ với $n > 0$ và $f(0) = 0$. Khi đó $f(n) < n$ trên một tập lớn. Nhưng $f$ nhận mỗi giá trị nhiều nhất hai lần, và các tập hữu hạn có độ đo $0$.
:::

::: solution exr:msbl-not-moved
Hàm $f$ cắt $\kappa$ thành không quá $\omega_5 < \kappa$ phần. Vậy hàm này có một giá trị không đổi $\beta$ trên một tập lớn, và $[f] = [c_\beta] = j(\beta) = \beta$. Theo @prop:msbl-identity, $j(\omega) = \omega$ và $j(\omega_5) = \omega_5$. Theo tính sơ cấp, $j(\{3, \omega\}) = \{j(3), j(\omega)\} = \{3, \omega\}$. Cũng theo tính sơ cấp, $j(\kappa + \alpha) = j(\kappa) + j(\alpha)$, và $j(\alpha) = \alpha$.
:::

::: solution exr:msbl-small-sets
Mỗi tập $\{a\}$ có độ đo $0$, vì $U$ không chính. Tập $A$ là hợp của $|A| < \kappa$ tập thuộc loại này. Vậy tập này có độ đo $0$ theo @exr:msbl-small-unions.

Đối với ví dụ, lấy một siêu lọc không chính $\kappa$-đầy đủ $D$ trên $\kappa$, và đặt $U = \{A \subseteq \kappa^+ : A \cap \kappa \in D\}$. Đây là ảnh của $D$ qua phép bao hàm của $\kappa$ vào $\kappa^+$. Vậy $U$ là $\kappa$-đầy đủ và không chính, và chính $\kappa$ là một tập lớn đối với $U$.
:::

::: solution exr:msbl-club
Đặt $f(\xi) = \sup(C \cap \xi)$, với $\sup \emptyset = 0$. Cho $\xi \notin C$ và $\xi > 0$. Khi đó $f(\xi) < \xi$, vì $C$ đóng. Giả sử $C \notin U$. Khi đó $f(\xi) < \xi$ trên một tập lớn $A$ rời với $C$. Vậy $f$ có một giá trị không đổi $\gamma$ trên một tập lớn $B \subseteq A$. Cho $\delta$ là một phần tử của $C$ lớn hơn $\gamma$. Với $\xi > \delta$, ta có $f(\xi) \ge \delta > \gamma$, nên $B \subseteq \delta + 1$. Tập này có ít hơn $\kappa$ phần tử, và đây là một mâu thuẫn.

Bằng phép nhúng: theo tính sơ cấp, $j(C)$ đóng trong $j(\kappa)$. Ta có $j(C) \cap \kappa = C$, và tập này không bị chặn trong $\kappa$. Vậy $\kappa \in j(C)$. Vì $U$ chuẩn tắc, $\kappa = [\mathrm{id}]$, và phần 3 của @prop:msbl-identity cho $C \in U$.
:::

::: solution exr:msbl-regular-cardinals
Một số thứ tự $\alpha > 0$ là một bản số chính quy vô hạn khi và chỉ khi $\operatorname{cf} \alpha = \alpha$ và $\alpha > 1$. Giả sử khẳng định sai. Khi đó $\operatorname{cf} \alpha < \alpha$ trên một tập lớn. Vậy có một $\gamma < \kappa$ và một tập lớn $A$ sao cho $\operatorname{cf} \alpha = \gamma$ với mọi $\alpha \in A$.

Với $\alpha \in A$, chọn $c_\alpha : \gamma \to \alpha$ sao cho $\alpha$ là số thứ tự nhỏ nhất lớn hơn mọi $c_\alpha(\delta)$. Với mỗi $\delta < \gamma$, ánh xạ $\alpha \mapsto c_\alpha(\delta)$ nằm dưới hàm đồng nhất trên $A$. Vậy ánh xạ này có một giá trị không đổi $e(\delta)$ trên một tập lớn $A_\delta \subseteq A$. Giao của $\gamma < \kappa$ tập $A_\delta$ là tập lớn. Nhưng mỗi $\alpha$ trong giao này là số thứ tự nhỏ nhất lớn hơn mọi $e(\delta)$. Vậy giao này có nhiều nhất một phần tử, và đây là một mâu thuẫn.
:::

::: solution exr:msbl-gch
Cho $U$ là một siêu lọc chuẩn tắc trên $\kappa$ sao cho $2^\alpha = \alpha^+$ trên một tập thuộc $U$. Nếu đẳng thức đúng với mỗi bản số vô hạn $\alpha < \kappa$, thì mỗi siêu lọc chuẩn tắc đều có tính chất này, vì theo @prop:msbl-many-inaccessibles, các bản số vô hạn nhỏ hơn $\kappa$ tạo thành một tập thuộc siêu lọc đó. Theo @thm:msbl-los, câu $2^\kappa = \kappa^+$ đúng trong $M$, vì $\kappa = [\mathrm{id}]$. Vậy trong $M$ có một song ánh từ $\mathcal{P}(\kappa)$ đến $(\kappa^+)^M$. Theo @prop:msbl-closure, $M$ chứa mọi tập con của $\kappa$. Bản số $\kappa^+$ của $\mathbf{V}$ cũng là một bản số trong $M$, nên $(\kappa^+)^M \le \kappa^+$. Do đó $2^\kappa \le \kappa^+$ trong $\mathbf{V}$.
:::

::: solution exr:msbl-v-kappa
Theo phần 3 của @lem:msbl-critical, mỗi $x \in V_\kappa$ thỏa mãn $x = j(x) \in M$. Hạng là tuyệt đối, nên $V_\kappa = (V_\kappa)^M \in M$. Cho $X \subseteq V_\kappa$. Với $x \in V_\kappa$, ta có $x \in X$ khi và chỉ khi $x = j(x) \in j(X)$. Vậy $X = j(X) \cap V_\kappa$, và tập này thuộc $M$. Do đó $V_{\kappa + 1} \subseteq M$.

Siêu lọc $U$ là một tập gồm các tập con của $\kappa$, nên $U \in V_{\kappa + 2}$. Theo phần 3 của @prop:msbl-closure, $U \notin M$.
:::

::: solution exr:msbl-principal-ult
Ta có $f =_U g$ khi và chỉ khi $f(a) = g(a)$, và $f \in_U g$ khi và chỉ khi $f(a) \in g(a)$. Vậy ánh xạ $[f] \mapsto f(a)$ được định nghĩa tốt và là đơn ánh, và nó giữ các quan hệ theo cả hai chiều. Mỗi tập $x$ là giá trị của $c_x$ tại $a$. Vậy ánh xạ này là một đẳng cấu lên lớp bắc cầu $\mathbf{V}$. Theo tính duy nhất trong @thm:msbl-ultrapower-wf, đó là phép co. Vậy $M = \mathbf{V}$ và $j(x) = c_x(a) = x$.
:::

::: solution exr:msbl-limits
Cho $U$ là chuẩn tắc. Theo chứng minh của @prop:msbl-many-inaccessibles, mỗi bản số không đạt tới được của $\mathbf{V}$ đều không đạt tới được trong $M$. Có $\kappa$ bản số như vậy nhỏ hơn $\kappa$. Vậy câu “$\kappa$ là một bản số không đạt tới được và là giới hạn của các bản số không đạt tới được” đúng trong $M$. Vì $\kappa = [\mathrm{id}]$, tập $A$ các $\alpha < \kappa$ có tính chất này thuộc $U$. Vậy tập này có $\kappa$ phần tử.

Mỗi $\alpha \in A$ có cùng tính chất đó trong $M$, và $A$ không bị chặn trong $\kappa$. Vậy trong $M$, $\kappa$ là một bản số không đạt tới được và là giới hạn của các bản số thuộc loại mới. Như trước, một tập lớn các $\alpha < \kappa$ có tính chất này.
:::

::: solution exr:msbl-tree-property
Vì $T$ có $\kappa$ tầng, mỗi tầng có ít hơn $\kappa$ đỉnh, ta có $|T| = \kappa$. Vậy có một siêu lọc không chính $\kappa$-đầy đủ $U$ trên tập $T$. Cho $\alpha < \kappa$. Các đỉnh của các tầng cho đến hết tầng $\alpha$ tạo thành một tập có ít hơn $\kappa$ phần tử, vì $\kappa$ chính quy. Vậy tập các đỉnh ở phía trên tầng $\alpha$ là tập lớn. Mỗi đỉnh trong số đó nằm trên đúng một đỉnh của tầng $\alpha$. Như vậy một tập lớn được cắt thành ít hơn $\kappa$ phần. Vậy có đúng một $x_\alpha$ trong tầng $\alpha$ sao cho $B_\alpha = \{y \in T : x_\alpha < y\}$ là tập lớn.

Cho $\alpha < \beta$. Tập $B_\alpha \cap B_\beta$ là tập lớn, nên nó có một phần tử $y$. Các đỉnh nằm dưới $y$ được sắp thứ tự toàn phần, và $x_\alpha$ và $x_\beta$ là hai đỉnh trong số đó. Vậy $x_\alpha < x_\beta$. Do đó các đỉnh $x_\alpha$ tạo thành một nhánh gặp mỗi tầng.
:::

::: solution exr:msbl-iterate
1. Phát biểu là “$U$ là một siêu lọc không chính $\kappa$-đầy đủ trên $\kappa$”, và ta áp dụng $j$ vào phát biểu này. Vậy @prop:msbl-identity trong $M$ nói rằng $\operatorname{crit}(k) = j(\kappa)$.
2. Trong $\mathbf{V}$, tập $j(x)$ là giá trị của một công thức $\chi(U, x)$: “phần tử $[c_x]$ của siêu lũy thừa theo $U$”. Theo tính sơ cấp, $j(j(x))$ là giá trị của $\chi$ trong $M$ với $j(U)$ và $j(x)$, và đó là $k(j(x))$.

   Lớp $M$ được định nghĩa bởi một công thức $\mu(U, \cdot)$. Trong $M$, cùng công thức đó với $j(U)$ định nghĩa $N$. Cho $a \in M$ và cho $\varphi$ là một công thức. Khi đó “$\varphi^M(a)$” là một phát biểu về $U$ và $a$. Theo tính sơ cấp, phát biểu này đúng khi và chỉ khi $\varphi^N(j(a))$ đúng. Vậy $j \restriction M$ là một phép nhúng sơ cấp vào $N$. Hai ánh xạ khác nhau: $k(\kappa) = \kappa$, vì $\kappa < j(\kappa) = \operatorname{crit}(k)$, nhưng $j(\kappa) > \kappa$.
3. Với $X \subseteq \kappa \times \kappa$, đặt $X_\alpha = \{\beta : (\alpha, \beta) \in X\}$. Nếu $X \notin U^2$, thì $X_\alpha \notin U$ trên một tập lớn. Với các $\alpha$ này, phần bù của $X$ có phần tại $\alpha$ là tập lớn, nên phần bù thuộc $U^2$. Với ít hơn $\kappa$ tập thuộc $U^2$, có một tập lớn các $\alpha$ dùng được cho tất cả các tập đó. Với các $\alpha$ này, giao của các phần tại $\alpha$ là tập lớn. Vậy $U^2$ là một siêu lọc $\kappa$-đầy đủ. Một tập chỉ có một cặp không thuộc $U^2$.

   Với một hàm $f$ trên $\kappa \times \kappa$, cho $F(\alpha)$ là hàm $\beta \mapsto f(\alpha, \beta)$ trên $\kappa$. Khi đó, trong $M$, $[F]$ là một hàm có tập xác định $j(\kappa)$, nên nó đại diện cho một phần tử $e(f)$ của $N$. Theo @thm:msbl-los cho $U$,
   $$ \{\beta < j(\kappa) : [F](\beta) \in [G](\beta)\} \in j(U) \iff \{\alpha : \{\beta : f(\alpha, \beta) \in g(\alpha, \beta)\} \in U\} \in U . $$
   Vậy $e(f) \in e(g)$ khi và chỉ khi $f \in_{U^2} g$, và điều tương tự đúng với quan hệ bằng nhau. Mỗi hàm trong $M$ có tập xác định $j(\kappa)$ là $[F]$ với một $F$ nào đó mà các giá trị là những hàm có tập xác định $\kappa$. Vậy $e$ cho một đẳng cấu từ siêu lũy thừa theo $U^2$ đến $N$. Đối với hàm hằng có giá trị $x$, hàm $[F]$ là hàm hằng có giá trị $j(x)$. Vậy nó đại diện cho $k(j(x))$.
:::

::: solution exr:msbl-l-of-u
1. Theo phần 1 của @thm:cstr-l-of-a với $A = U$, ta có $U \cap \mathbf{L}[U] \in \mathbf{L}[U]$, và $\mathbf{L}[U]$ là một mô hình trong của ZFC. Ta kiểm tra định nghĩa trong mô hình này. Số thứ tự $\kappa$ là một bản số không đếm được trong $\mathbf{V}$, nên cũng như vậy trong $\mathbf{L}[U]$. Với $X \subseteq \kappa$ thuộc $\mathbf{L}[U]$, đúng một trong hai tập $X$ và $\kappa \setminus X$ thuộc $U$, và cả hai đều thuộc $\mathbf{L}[U]$. Không có tập một phần tử nào thuộc $W$. Nếu một họ gồm ít hơn $\kappa$ tập thuộc $W$ là một phần tử của $\mathbf{L}[U]$, thì giao của họ này thuộc $\mathbf{L}[U]$ và thuộc $U$. Vậy giao này thuộc $W$. Nếu $f \in \mathbf{L}[U]$ nằm dưới hàm đồng nhất trên một tập thuộc $W$, thì có một $\gamma$ với $\{\alpha : f(\alpha) = \gamma\} \in U$. Tập này thuộc $\mathbf{L}[U]$, nên nó thuộc $W$.
2. Ta có $W \in \mathbf{L}[U]$, nên $\mathbf{L}[W] \subseteq \mathbf{L}[U]$ theo khẳng định thứ hai trong @thm:cstr-l-of-a. Ngược lại, $U \cap \mathbf{L}[W] = W \cap \mathbf{L}[W]$, vì $\mathbf{L}[W] \subseteq \mathbf{L}[U]$. Tập này thuộc $\mathbf{L}[W]$. Vậy cùng khẳng định đó với $N = \mathbf{L}[W]$ cho $\mathbf{L}[U] \subseteq \mathbf{L}[W]$. Các tầng của $\mathbf{L}[W]$ không thay đổi khi ta xây dựng chúng trong mô hình trong $\mathbf{L}[U]$, vì mô hình này chứa $W$. Vậy $\mathbf{V} = \mathbf{L}[W]$ đúng trong đó.
:::

::: solution exr:msbl-real-valued
1. Tập $A$ không phải là một nguyên tử, nên có một $B \subseteq A$ với $0 < m(B) < m(A)$. Một trong hai tập $B$ và $A \setminus B$ có độ đo dương không vượt quá $m(A) / 2$. Ta lặp lại điều này cho đến khi độ đo nhỏ hơn $\varepsilon$.
2. Đặt $a = m(A)$. Cho $B_0, \dots, B_{n - 1}$ là các tập con rời nhau của $A$ có tổng độ đo $b_n \le a / 2$. Cho $s_n$ là cận trên nhỏ nhất của các số $m(B)$, trong đó $B$ chạy trên mọi tập $B \subseteq A \setminus (B_0 \cup \dots \cup B_{n - 1})$ có $m(B) \le a / 2 - b_n$. Chọn một tập $B_n$ như vậy với $m(B_n) \ge s_n / 2$. Cho $B$ là hợp của mọi $B_n$. Khi đó $m(B) \le a / 2$. Giả sử $m(B) < a / 2$. Theo phần 1, có một $C \subseteq A \setminus B$ với $0 < m(C) < a / 2 - m(B)$. Ở mỗi bước, ta đã có thể chọn tập $C$, nên $m(B_n) \ge m(C) / 2$ với mọi $n$. Khi đó tổng các $m(B_n)$ là vô hạn, và đây là một mâu thuẫn.
3. Theo phần 2, có các tập $S_w$ với mọi dãy hữu hạn $w$ các số không và số một, sao cho $S_w$ là hợp rời của $S_{w0}$ và $S_{w1}$, và $m(S_w) = 2^{-n}$ nếu $w$ có độ dài $n$. Mỗi $s \in S$ xác định một dãy vô hạn các chữ số. Cho $\varphi(s)$ là số có các chữ số nhị phân này. Phép lấy nghịch ảnh giữ các hợp rời, nên $\nu$ có tính chất 3. Một điểm $x$ thuộc nhiều nhất hai trong các đoạn $[i / 2^n, (i + 1) / 2^n]$. Vậy $\varphi^{-1}(\{x\})$ nằm trong hợp của nhiều nhất hai tập $S_w$ với $w$ có độ dài $n$, và $\nu(\{x\}) \le 2 \cdot 2^{-n}$ với mỗi $n$. Do đó $\nu(\{x\}) = 0$.

   Mỗi đoạn trong $2^n$ đoạn này có độ đo $\nu$ ít nhất là $2^{-n}$. Các đoạn chỉ có chung các đầu mút, nên tổng các độ đo là $1$, và mỗi độ đo là $2^{-n}$. Vậy $\nu$ và độ đo Lebesgue bằng nhau trên các đoạn này, và do đó bằng nhau trên mọi tập Borel. Một tập có độ đo Lebesgue bằng $0$ nằm trong một tập Borel có độ đo $0$. Vậy $\nu$ bằng độ đo Lebesgue trên mọi tập đo được theo Lebesgue.
4. Cho $m$ là một hàm như vậy trên $\omega_1$. Các tập đếm được có độ đo $0$. Với mỗi $\xi < \omega_1$, các tập $A_{n, \xi}$ với $n \in \omega$ rời nhau, và hợp $\{\beta : \beta > \xi\}$ của chúng có độ đo $1$. Vậy có một $n(\xi)$ với $m(A_{n(\xi), \xi}) > 0$. Có một số $n$ sao cho $n(\xi) = n$ với mọi $\xi$ thuộc một tập không đếm được nào đó. Với các $\xi$ này, các tập $A_{n, \xi}$ đôi một rời nhau, vì mỗi $f_\beta$ là đơn ánh. Với một $i$ nào đó, vô hạn tập trong số đó có độ đo lớn hơn $1 / i$. Điều này mâu thuẫn với $m(\omega_1) = 1$.

   Nếu có một độ đo $\nu$ như trong phần 3, thì CH sai. Khi có CH, có một song ánh từ $[0, 1]$ đến $\omega_1$, và song ánh này sẽ chuyển $\nu$ sang $\omega_1$.
:::

::: solution exr:msbl-kunen
1. Theo @thm:msbl-embedding, $\kappa_0$ là một bản số đo được. Theo tính sơ cấp, mỗi $\kappa_n$ là một bản số, và $\kappa_0 < \kappa_1$ cho $\kappa_n < \kappa_{n + 1}$. Vậy $\lambda$ là một bản số. Dãy $s = (\kappa_n)_{n \in \omega}$ là một tập, theo tiên đề thay thế cho một công thức có $j$. Theo tính sơ cấp, $j(s)$ là một dãy có tập xác định $\omega$ và các giá trị $j(s)(n) = j(\kappa_n) = \kappa_{n + 1}$. Cận trên nhỏ nhất của dãy này là $j(\lambda)$, và cũng là $\lambda$. Vậy $j(\lambda) = \lambda$ và $j(\lambda^+) = j(\lambda)^+ = \lambda^+$.
2. Tập $S$ là tập dừng: với mỗi tập club, cận trên nhỏ nhất của $\omega$ phần tử đầu tiên của nó thuộc tập club đó và thuộc $S$. Với mỗi $\beta < \lambda^+$, tiên đề chọn cho một đơn ánh $f_\beta$. Đặt $A_{\eta, \xi} = \{\beta \in S : \beta > \xi, \ f_\beta(\xi) = \eta\}$. Với $\xi$ cố định, $\lambda$ tập $A_{\eta, \xi}$ phủ $S \setminus (\xi + 1)$, và tập này là tập dừng. Nếu không tập nào trong số đó là tập dừng, thì $\lambda$ tập club sẽ chỉ ra rằng $S \setminus (\xi + 1)$ không phải là tập dừng. Vậy có một $\eta(\xi)$ sao cho $A_{\eta(\xi), \xi}$ là tập dừng. Vì $\lambda^+$ chính quy, có một $\eta$ sao cho $\eta(\xi) = \eta$ với $\lambda^+$ giá trị của $\xi$. Với các $\xi$ khác nhau thuộc loại này, các tập $A_{\eta, \xi}$ rời nhau, vì $f_\beta$ là đơn ánh. Lấy $\kappa_0$ tập trong số đó, và thêm phần còn lại của $S$ vào một trong chúng.
3. Tập $S$ được định nghĩa từ $\lambda^+$, và $j(\lambda^+) = \lambda^+$. Vậy $j(S) = S$. Bây giờ áp dụng $j$ vào phát biểu “$(S_\alpha)_{\alpha < \kappa_0}$ là một dãy các tập con dừng đôi một rời nhau của $\lambda^+$ có hợp là $S$”. Giá trị của dãy mới tại $j(\alpha)$ là $j(S_\alpha)$, và $j(\alpha) = \alpha$ với $\alpha < \kappa_0$.
4. Cho $C$ là tập mọi số thứ tự giới hạn $\alpha < \lambda^+$ sao cho $j(\beta) < \alpha$ với mỗi $\beta < \alpha$. Thu hẹp của $j$ trên $\lambda^+$ là một hàm từ $\lambda^+$ vào $\lambda^+$, và hàm này là một tập theo tiên đề thay thế. Vậy $C$ là một tập club, như đối với mỗi hàm từ $\lambda^+$ vào $\lambda^+$. Cho $\beta \in C \cap S$. Có một dãy $(\beta_n)_{n \in \omega}$ với cận trên nhỏ nhất là $\beta$. Theo tính sơ cấp, $j(\beta)$ là cận trên nhỏ nhất của các $j(\beta_n)$. Các số này nhỏ hơn $\beta$, nên $j(\beta) \le \beta$. Do đó $j(\beta) = \beta$.
5. Tập $T_{\kappa_0}$ là tập dừng, nên có một $\beta \in C \cap T_{\kappa_0}$. Số thứ tự này thuộc $S$, nên $\beta \in S_\alpha$ với một $\alpha < \kappa_0$ nào đó. Khi đó $\beta = j(\beta) \in j(S_\alpha) = T_\alpha$. Nhưng $T_\alpha$ và $T_{\kappa_0}$ rời nhau, và đây là một mâu thuẫn.

   Tiên đề chọn đã cho các đơn ánh $f_\beta$ và các tập $S_\alpha$, và làm cho $\lambda^+$ chính quy. Đối với một phép nhúng vào một lớp $M$, tập $T_{\kappa_0}$ chỉ là tập dừng trong $M$. Tập club $C$ không nhất thiết thuộc $M$, và khi đó bước cuối không còn đúng.
:::

::: solution exr:msbl-sixty
Thuật toán tìm được 4 điểm hai lần, 5 điểm bảy lần và 6 điểm mười một lần. Vậy tập lớn nhất của nó có 6 điểm. Cận là `Bound(2, 2, 60)`, và bằng $h(60) = 1 + \lceil 5 / 2 \rceil = 4$. Phép tìm kiếm đầy đủ bằng `Largest` tìm được 8 điểm với 18 phép tô màu và 9 điểm với hai phép tô màu còn lại. Vậy thuật toán tốt hơn cận của nó, nhưng vẫn còn xa tập tốt nhất. Phép kiểm tra `TestSixty` kiểm tra các số này.
:::

::: solution exr:msbl-lean
```lean
import Mathlib.Order.Filter.CardinalInter
import Mathlib.Order.Filter.Ultrafilter.Basic

open Cardinal Set

universe u

theorem least_complete {α : Type u} (U : Ultrafilter α)
    [CountableInterFilter (U : Filter α)] (hU : ∀ a, {a} ∉ U)
    (least : ∀ (β : Type u) (D : Ultrafilter β),
      CountableInterFilter (D : Filter β) → (∀ b, {b} ∉ D) → #α ≤ #β) :
    CardinalInterFilter (U : Filter α) #α := by
  classical
  refine ⟨fun S hS hmem ↦ ?_⟩
  by_contra hnot
  have hN : (⋂₀ S)ᶜ ∈ U := Ultrafilter.compl_mem_iff_notMem.2 hnot
  obtain ⟨s₀, h₀⟩ : S.Nonempty := by
    rw [nonempty_iff_ne_empty]
    rintro rfl
    exact hnot (by simp)
  let f : α → S := fun x ↦
    if h : ∃ s ∈ S, x ∉ s then ⟨h.choose, h.choose_spec.1⟩ else ⟨s₀, h₀⟩
  have key : ∀ x ∈ (⋂₀ S)ᶜ, x ∉ (f x : Set α) := by
    intro x hx
    have h : ∃ s ∈ S, x ∉ s := by simpa using hx
    simp only [f, dif_pos h]
    exact h.choose_spec.2
  refine absurd (least S (U.map f) ?_ fun s hs ↦ ?_) (not_le.2 hS)
  · rw [Ultrafilter.coe_map]
    infer_instance
  · have h1 : f ⁻¹' {s} ∈ U := hs
    have h2 : (s : Set α) ∈ U := hmem s s.2
    refine U.empty_notMem (Filter.mem_of_superset
      (Filter.inter_mem (Filter.inter_mem h1 h2) hN) ?_)
    rintro x ⟨⟨hx, hxs⟩, hxN⟩
    have : f x = s := hx
    exact key x hxN (this ▸ hxs)
```

Tập `S` có ít hơn `#α` phần tử, tất cả đều thuộc `U`. Nếu giao của các phần tử này không thuộc `U`, thì phần bù của giao thuộc `U`. Hàm `f` chuyển mỗi điểm `x` của phần bù này thành một phần tử của `S` không chứa `x`. Ảnh `U.map f` là một siêu lọc đầy đủ đếm được trên `S`. Siêu lọc này không chính: một điểm `x` trong phần bù với `f x = s` không thuộc `s`, nhưng `s` là tập lớn. Vậy `least` cho `#α ≤ #S`, và đây là một mâu thuẫn. Chứng minh không hề dùng giả thiết `hU`, và Lean báo đó là một biến không được dùng. Khẳng định cũng đúng với một `U` chính.
:::
