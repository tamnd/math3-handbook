---
title: "Lời giải"
source: content/F9-forcing/09-martins-axiom/solutions.md
source_hash: "a543fd1b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:itma-opening
1. Thêm ba khoảng có độ dài $\frac{1}{16}$ quanh ba điểm đó, chẳng hạn $(2 - \frac{1}{32}, 2 + \frac{1}{32})$ quanh $2$. Tổng độ dài là $\frac{3}{4} + \frac{3}{16} = \frac{15}{16} < 1$.
2. Đặt $p_n = (0, 1 - 2^{-n})$ với $n \ge 1$, và $p_0 = \emptyset$. Một cận dưới sẽ nhận cả khoảng $(0, 1)$ làm tập con, và khi đó tổng độ dài của nó ít nhất là $1$.
3. Với $g$ cho trước, hàm $g + 1$ lớn hơn $g$ tại mọi chỗ.
4. Cả ba câu trả lời đều là không. Khi có CH, $\aleph_1$ là lực lượng của continuum. Vậy ta có thể lấy tập mọi số thực, mọi tập có một điểm, và mọi hàm.
:::

::: answer chk:itma-axiom
1. Ta dùng điều đó khi nói rằng $g = \bigcup G$ là một hàm. Hai điều kiện của $G$ có một mở rộng chung, nên chúng không cho hai giá trị tại cùng một chỗ.
2. Lũy thừa này ít nhất là $\aleph_6$, theo phần 3 của @prop:itma-bounds.
3. Poset $\mathbb{Q}$ là một tập con của $\mathbb{P}$, nên nó đếm được, dù có bao nhiêu tập trù mật đi nữa. Với $\mathbb{P}$ đếm được, bổ đề không nói gì mới, vì ta có thể lấy $\mathbb{Q} = \mathbb{P}$.
4. Có. Cho $a$ là một trong các điều kiện không tương thích đó. Điều kiện này không có mở rộng nào ngoài chính nó, nên mỗi tập trù mật chứa $a$. Bộ lọc $\{a, \mathbb{1}\}$ gặp mọi tập trù mật. Poset này không có ccc, nên ccc không phải là điều cần thiết để có một bộ lọc như vậy.
:::

::: answer chk:itma-category-measure
1. Có không đếm được danh sách vô hạn các khoảng có đầu mút hữu tỉ. Vậy có thể xảy ra trường hợp không có hai điều kiện nào trong số $\aleph_1$ điều kiện có cùng một phủ.
2. Hợp của các $N_\xi$ có thể trù mật, chẳng hạn nếu chúng là các tập $\{q\}$ với $q \in \mathbb{Q}$. Khi đó không có tập mở khác rỗng nào không gặp tất cả các tập này. Trong chứng minh, một điều kiện với một tập $U$ và với $B_m \subseteq U$ sẽ không thể hứa rằng $U$ không gặp một $N_\xi$ mà $N_\xi$ gặp $B_m$.
3. Khẳng định thứ nhất, thứ ba và thứ tư đúng. Với khẳng định thứ tư, mỗi khoảng mở có $2^{\aleph_0} > \kappa$ điểm. Khẳng định thứ hai có thể sai: $X$ có thể nhận $\mathbb{Q}$ làm tập con.
4. Khi đó ta chỉ biết rằng tổng độ dài của hai phần còn lại nhỏ hơn $2 (\varepsilon - \ell)$. Tổng $\ell + 2 (\varepsilon - \ell)$ lớn hơn $\varepsilon$.
:::

::: answer chk:itma-consequences
1. Cặp thứ nhất không tương thích. Một mở rộng chung $(s, F)$ sẽ có $4 \in s$, mà $4 \in B_0$ không thuộc $\{1\}$. Cặp thứ hai tương thích, và $(\{1, 3\}, \{B_0\})$ là một mở rộng chung.
2. Chỗ khác nhau đầu tiên là $k = 3$. Vậy có $k + 1 = 4$ phần tử chung: $\emptyset$, $0$, $00$ và $001$.
3. Trong chứng minh rằng $D_\alpha$ trù mật. Trong một cây không chuẩn tắc, có thể có một đỉnh mà không có đỉnh nào nằm trên nó ở các tầng cao hơn.
4. Không. Các điều kiện $\{(0, \alpha)\}$ với $\alpha < \omega_1$ đôi một không tương thích. Poset này không có ccc.
:::

::: answer chk:itma-two-step
1. Chỉ có $(p, \check{a}_0)$. Điều kiện $p$ không quyết định $a_1$ có thuộc poset thứ hai hay không, và nó cưỡng bức rằng $a_2$ không thuộc poset này.
2. Không. Một mở rộng chung $(r, \dot{q})$ sẽ cưỡng bức rằng $\dot{q}$ nằm dưới $a_0$ và nằm dưới $a_1$. Hai phần tử này thuộc hai thành phần khác nhau, và không có phần tử nào nằm dưới cả hai.
3. Trong @lem:itma-often, là bổ đề cho $\beta$, và trong bước “$K$ không đếm được trong $M[G]$”, vì ccc bảo toàn $\omega_1$.
4. Nếu không, các cặp sẽ tạo thành một lớp thực sự. Một phần tử của một poset trong $M[G]$ có một lớp thực sự các tên.
:::

::: answer chk:itma-iteration
1. Ta có $\operatorname{supp}(p) = \{0, 5\}$. Hạn chế $p \restriction 5$ có giá trị $\check{s}$ với $s = \{(3, 1)\}$ tại $0$, và có giá trị là phần tử lớn nhất tại $1, 2, 3, 4$.
2. Trong việc chọn $\beta < \alpha$ với $R \subseteq \beta$. Nếu $\alpha = \beta' + 1$, thì $\beta'$ có thể thuộc $R$.
3. Với $\kappa = \omega$, hợp $S$ của đếm được giá hữu hạn có thể là toàn bộ $\omega$. Vậy hợp này không nhất thiết bị chặn. Trong @ex:itma-cohen-iteration với độ dài $\omega$, lấy số thực có số hạng thứ $n$ là số hạng đầu tiên của số thực Cohen thứ $n$. Số thực này không thuộc mô hình $M[G_n]$ nào.
4. Hai hàm bằng nhau trên $\beta$. Với $\beta \le \gamma < \alpha$, ta có $\gamma \notin \operatorname{supp}(p)$, nên $p(\gamma) = \dot{\mathbb{1}}_\gamma$. Đây là giá trị của $i_{\beta\alpha}(p \restriction \beta)$ tại $\gamma$.
:::

::: answer chk:itma-model
1. MA trong $M[G]$ nói về mọi poset có ccc của $M[G]$, và phần lớn các poset này không thuộc $M$. Ngoài ra, một poset có ccc của $M$ có thể mất ccc trên đường đi, như poset của một cây Suslin.
2. Ở lượt $\alpha$, ta cần ccc trong $M[G_\alpha]$. Chỉ khi đó giá trị của $\dot{\le}_\alpha$ mới là $R$. Ta có điều đó từ ccc trong $M[G]$.
3. Giả thiết $2^{<\omega_1} = \omega_1$ nói rằng CH đúng trong $M$. Khi đó định lý cho một mở rộng với CH và MA. Điều đó không có gì mới, vì từ CH suy ra MA.
4. Không, vì $\omega_\omega$ không chính quy. Theo @cor:itma-regular, không có phương pháp nào khác có thể cho giá trị này khi có MA. Với câu hỏi thứ hai, câu trả lời là có: $\kappa = \omega_{\omega + 1}^M$ chính quy, và theo GCH, $2^{<\kappa} = 2^{\aleph_\omega} = \kappa$ trong $M$.
:::

::: answer chk:itma-characteristics
1. Tập $\{2^j : j \in \omega\}$. Với $m$ cho trước, chỉ có các phần tử $2^j$ với $j < m$ nằm ngoài $B_m$.
2. Ta biết một điều về hai phần tử liên tiếp $a < a'$: khoảng cách giữa chúng lớn. Giữa $n$ và phần tử đầu tiên $a$ lớn hơn $n$, khoảng cách có thể bằng $1$. Vậy $a$ không cho biết gì về $f_\alpha(n)$, nhưng phần tử tiếp theo lớn hơn $f_\alpha(a) \ge f_\alpha(n)$.
3. Không, vì $\mathfrak{b} \le 2^{\aleph_0}$. Trong mô hình Cohen, $\mathfrak{b} = \aleph_1$, nên $\mathfrak{p} = \mathfrak{t} = \aleph_1$ theo @eq:itma-inequalities.
4. Chỉ có $\mathrm{MA}$. Từ PFA và từ MM suy ra $\mathrm{MA}(\aleph_1)$, và do đó $2^{\aleph_0} > \aleph_1$.
:::

::: answer chk:itma-computing
1. Với $t = 30$, ta có $m = 5$ và $j = 5$, nên nhiệm vụ là $(5, 5)$. Nhiệm vụ $(5, 2)$ được xử lý ở lượt $25 + 10 - 2 = 33$.
2. Có. Với $d = \beta + \gamma$, lượt của $(\beta, \gamma)$ là $d (d + 1) / 2 + \beta \ge \beta$.
3. Ta có $11 = 2 \cdot 5 + 1$, $5 = 2 \cdot 2 + 1$ và $2 = 2 \cdot 0 + 2$. Vậy $11$ là đỉnh $100$. Đỉnh này nằm trên mỗi nhánh bắt đầu bằng $1, 0, 0$. Nếu nhánh đi tiếp bằng các số không, thì đỉnh tiếp theo của nhánh là $23$.
:::

## Bài tập

::: solution exr:itma-smaller
1. Một tập gồm không quá $\lambda$ tập trù mật có không quá $\kappa$ phần tử. Vậy bộ lọc mà $\mathrm{MA}(\kappa)$ cho cũng dùng được cho $\mathrm{MA}(\lambda)$.
2. Đặt $\mathbb{Q} = \{q : q \le p\}$, với điều kiện lớn nhất $p$. Hai phần tử của $\mathbb{Q}$ tương thích trong poset đã cho có một mở rộng chung trong poset đó, và mở rộng chung này thuộc $\mathbb{Q}$. Vậy $\mathbb{Q}$ có ccc. Với $D \in \mathcal{D}$, tập $D \cap \mathbb{Q}$ trù mật trong $\mathbb{Q}$. Cho $H$ là một bộ lọc trên $\mathbb{Q}$ gặp tất cả các tập này. Tập mọi điều kiện nằm trên một phần tử nào đó của $H$ là một bộ lọc. Bộ lọc này chứa $p$ và gặp mỗi $D$.
:::

::: solution exr:itma-collapse
Với $n \in \omega$, cho $E_n$ là tập các điều kiện xác định tại $n$. Với $\alpha < \omega_1$, cho $D_\alpha$ là tập các điều kiện nhận giá trị $\alpha$ tại một chỗ nào đó. Các tập này trù mật, vì ta có thể mở rộng một hàm hữu hạn tại một chỗ trống bằng một giá trị bất kỳ. Có $\aleph_0 + \aleph_1 = \aleph_1$ tập như vậy.

Nếu một bộ lọc $G$ gặp tất cả các tập này, thì $\bigcup G$ sẽ là một hàm từ $\omega$ lên $\omega_1$. Nhưng $\omega_1$ không đếm được. Giả thiết còn thiếu là ccc: các điều kiện $\{(0, \alpha)\}$ với $\alpha < \omega_1$ tạo thành một phản xích không đếm được.
:::

::: solution exr:itma-four
Có sáu cặp phần tử của $\{1, 2, 3, 4\}$. Cho các số $0, 1, \dots, 5$ ứng với các cặp $12, 13, 14, 23, 24, 34$. Với $i = 1, 2, 3, 4$, cho $P_i$ là tập mọi $k \ge 6$ có số dư $i - 1$ khi chia cho $4$. Cho $A_i$ gồm $P_i$ và ba số mà cặp tương ứng chứa $i$. Vậy
$$ A_1 \supseteq \{0, 1, 2\}, \quad A_2 \supseteq \{0, 3, 4\}, \quad A_3 \supseteq \{1, 3, 5\}, \quad A_4 \supseteq \{2, 4, 5\} . $$
Các tập $P_i$ đôi một rời nhau, nên $A_i \cap A_j$ gồm đúng số của cặp $ij$. Một số nhỏ hơn $6$ chỉ thuộc hai trong các tập này, nên không có ba tập nào có một phần tử chung.

Đặt $X = P_3 \cup P_4$. Giao của $X$ với $A_3$ và với $A_4$ là các tập vô hạn, còn giao của $X$ với $A_1$ và với $A_2$ là tập rỗng.
:::

::: solution exr:itma-aleph-one
Tập $f[X]$ có không quá $\aleph_1$ phần tử. Một tập có một điểm có độ đo không và là không đâu trù mật. Vì $\aleph_1 < \mathfrak{c}$, ta có $\mathrm{MA}(\aleph_1)$. Vậy theo @thm:itma-null và @thm:itma-meager, hợp của không quá $\aleph_1$ tập $\{y\}$ với $y \in f[X]$ có độ đo không và là tập gầy. Hàm $f$ có thể phức tạp đến đâu cũng được.
:::

::: solution exr:itma-closed
1. Cho $\mathcal{D} = \{D_\alpha : \alpha < \omega_1\}$. Ta chọn $p_\alpha$ với $\alpha < \omega_1$ bằng đệ quy, sao cho $p_\beta \le p_\alpha$ với $\alpha < \beta$. Đặt $p_0 = \mathbb{1}$. Cho $p_{\alpha + 1} \le p_\alpha$ là một phần tử của $D_\alpha$. Nếu $\alpha$ là một số thứ tự giới hạn, thì nó đếm được, nên có $\alpha_0 < \alpha_1 < \dots$ với cận trên nhỏ nhất là $\alpha$. Cho $p_\alpha$ là một cận dưới của dãy $p_{\alpha_0} \ge p_{\alpha_1} \ge \dots$. Khi đó $p_\alpha$ nằm dưới mỗi $p_\beta$ với $\beta < \alpha$. Tập $G = \{q : p_\alpha \le q \text{ với một } \alpha < \omega_1\}$ là một bộ lọc, và nó chứa $p_{\alpha + 1} \in D_\alpha$ với mỗi $\alpha$.
2. Cho $\mathbb{P}$ là tập mọi hàm bộ phận đếm được từ $\omega_1$ vào $\omega_2$, với thứ tự $\supseteq$. Hợp của một dãy điều kiện $p_0 \subseteq p_1 \subseteq \dots$ là một điều kiện, nên $\mathbb{P}$ có tính chất đã nêu. Với $\xi < \omega_1$, tập các điều kiện xác định tại $\xi$ là trù mật. Với $\alpha < \omega_2$, tập các điều kiện nhận giá trị $\alpha$ là trù mật, vì một hàm đếm được có một chỗ trống trong $\omega_1$. Một bộ lọc gặp tất cả $\aleph_2$ tập này cho một hàm từ $\omega_1$ lên $\omega_2$. Không có hàm nào như vậy.

Vậy với tính chất này, trường hợp $\aleph_1$ tập trù mật là một định lý của ZFC, và trường hợp $\aleph_2$ tập trù mật là sai. Không còn chỗ cho một tiên đề mới có dạng này.
:::

::: solution exr:itma-boolean
Theo @lem:itma-small, ta có thể lấy một poset có ccc $\mathbb{P}$ với $|\mathbb{P}| \le \kappa$ và một tập $\mathcal{D}$ gồm không quá $\kappa$ tập con trù mật. Cho $\mathbb{B}$ là đại số Boole đầy đủ và $e: \mathbb{P} \to \mathbb{B} \setminus \{0\}$ là phép nhúng trù mật của @thm:fpos-completion.

*Tính chất ccc.* Cho $(b_\xi)$ là một phản xích trong $\mathbb{B} \setminus \{0\}$. Chọn $p_\xi$ với $e(p_\xi) \le b_\xi$. Một mở rộng chung $r$ của $p_\xi$ và $p_\eta$ sẽ cho $e(r) \le b_\xi, b_\eta$. Vậy các $p_\xi$ đôi một không tương thích, và chỉ có đếm được điều kiện như vậy.

*Các tập trù mật.* Với $D \in \mathcal{D}$, cho $D^*$ là tập mọi $b \ne 0$ với $b \le e(p)$ với một $p \in D$ nào đó. Với $b$ cho trước, lấy $q$ với $e(q) \le b$, rồi lấy $p \le q$ trong $D$. Khi đó $e(p) \in D^*$ nằm dưới $b$. Với $p, p' \in \mathbb{P}$, cho $E_{p, p'}$ là tập mọi $b \ne 0$ sao cho

- ta có $b \wedge e(p) = 0$, hoặc $b \wedge e(p') = 0$, hoặc $b \le e(r)$ với một mở rộng chung $r$ nào đó của $p$ và $p'$.

Tập này trù mật. Với $b$ cho trước, giả sử không có $b' \le b$ nào thuộc hai loại đầu. Lấy $q$ với $e(q) \le b$. Khi đó $e(q) \wedge e(p) \ne 0$, nên $q$ và $p$ có một mở rộng chung $q_1$. Tương tự, $q_1$ và $p'$ có một mở rộng chung $r$. Khi đó $e(r) \le e(q) \le b$ thuộc loại thứ ba.

*Bộ lọc.* Có không quá $\kappa$ tập như vậy. Cho $H$ là một bộ lọc trên $\mathbb{B} \setminus \{0\}$ gặp tất cả các tập này, và đặt $G = \{p : e(p) \in H\}$. Tập này đóng lên trên. Nếu $b \in H \cap D^*$, thì $b \le e(p)$ với một $p \in D$ nào đó, nên $p \in G \cap D$. Cho $p, p' \in G$, và cho $b \in H \cap E_{p, p'}$. Vì $H$ là một bộ lọc, $b$ tương thích với $e(p)$ và với $e(p')$. Vậy $b \le e(r)$ với một mở rộng chung $r$ của $p$ và $p'$, và $r \in G$. Do đó $G$ là một bộ lọc gặp mỗi $D \in \mathcal{D}$.
:::

::: solution exr:itma-centered
1. Chọn các $p_\alpha \in Y$ đôi một khác nhau với $\alpha < \omega_1$. Theo @lem:itma-knaster, có một bộ lọc $G$ và một tập không đếm được $K \subseteq \omega_1$ với $p_\alpha \in G$ với mọi $\alpha \in K$. Đặt $Z = \{p_\alpha : \alpha \in K\}$. Hữu hạn phần tử bất kỳ của một bộ lọc có một mở rộng chung.
2. Theo @thm:itma-product và bằng quy nạp, tích của hữu hạn poset có ccc cũng có ccc. Cho $(p_\xi)_{\xi < \omega_1}$ là một họ các điều kiện của tích với giá hữu hạn. Theo @lem:cnch-delta-system, có một tập không đếm được $J \subseteq \omega_1$ và một tập hữu hạn $R$ sao cho $\operatorname{dom}(p_\xi) \cap \operatorname{dom}(p_\eta) = R$ với mọi $\xi \ne \eta$ trong $J$. Các hàm $p_\xi \restriction R$ là những phần tử của tích hữu hạn của các $\mathbb{P}_i$ với $i \in R$. Vậy có $\xi \ne \eta$ trong $J$ sao cho $p_\xi \restriction R$ và $p_\eta \restriction R$ có một mở rộng chung $r$. Cho $q$ là hàm bằng $r$ trên $R$, bằng $p_\xi$ trên $\operatorname{dom}(p_\xi) \setminus R$ và bằng $p_\eta$ trên $\operatorname{dom}(p_\eta) \setminus R$. Hàm này là một mở rộng chung của $p_\xi$ và $p_\eta$.
:::

::: solution exr:itma-dominate
Đặt $(s', E') \le (s, E)$ nếu $s \subseteq s'$, $E \subseteq E'$, và $s'(n) \ge f(n)$ với mọi $f \in E$ và mọi $n \in \operatorname{dom}(s') \setminus \operatorname{dom}(s)$. Tập $E$ là một lời hứa: từ đây trở đi, dãy không nhỏ hơn các hàm trong $E$.

*Tính chất ccc.* Điều kiện $(s, E \cup E')$ mở rộng $(s, E)$ và $(s, E')$, và chỉ có đếm được dãy hữu hạn $s$.

*Các tập trù mật.* Với $f \in F$, tập các điều kiện với $f \in E$ là trù mật. Với $n \in \omega$, tập các điều kiện với $n \in \operatorname{dom}(s)$ là trù mật: thêm lần lượt từng chỗ, và tại một chỗ mới $k$, viết số lớn nhất trong các $f(k)$ với $f \in E$, hoặc viết $0$ nếu $E = \emptyset$.

Cho $G$ là một bộ lọc gặp các tập này, mà số tập không vượt quá $\kappa$. Các dãy $s$ của những điều kiện trong $G$ khớp với nhau, và hợp của chúng là một hàm $g: \omega \to \omega$. Cho $f \in F$, và cho $(s, E) \in G$ với $f \in E$. Cho $n \notin \operatorname{dom}(s)$. Lấy $(s', E') \in G$ với $n \in \operatorname{dom}(s')$, và một mở rộng chung $(s'', E'')$ của hai điều kiện này. Khi đó $g(n) = s''(n) \ge f(n)$. Vậy $f \le^* g$.
:::

::: solution exr:itma-check-product
1. Tên chính tắc là $\check{\mathbb{Q}} = \{(\check{q}, \mathbb{1}) : q \in \mathbb{Q}\}$, nên miền xác định của nó là $\{\check{q} : q \in \mathbb{Q}\}$, và mỗi $p$ cưỡng bức $\check{q} \in \check{\mathbb{Q}}$. Vậy ánh xạ này là toàn ánh. Nó là đơn ánh, vì $\check{q}$ có giá trị $q$. Tên của thứ tự là tên chính tắc của thứ tự trên $\mathbb{Q}$. Vậy $p' \Vdash \check{q}' \le \check{q}$ khi và chỉ khi $q' \le q$. Do đó $(p', \check{q}') \le (p, \check{q})$ khi và chỉ khi $p' \le p$ và $q' \le q$.
2. Như trong phần 1, ánh xạ này giữ thứ tự theo cả hai chiều. Cho $(r, \dot{q})$ là một điều kiện bất kỳ của $\mathbb{P} * \dot{\mathbb{Q}}$. Khi đó $r \Vdash \dot{q} \in \check{\mathbb{Q}}$. Theo @lem:fnam-decide, có một $r' \le r$ và một $q \in \mathbb{Q}$ với $r' \Vdash \dot{q} = \check{q}$. Vậy $(r', \check{q}) \le (r, \dot{q})$. Điều đó chỉ ra rằng ảnh của ánh xạ là trù mật. Từ đó cũng suy ra rằng ánh xạ giữ tính không tương thích: nếu $(r, \dot{q})$ mở rộng ảnh của $(p_1, q_1)$ và ảnh của $(p_2, q_2)$, thì $(r', q)$ mở rộng $(p_1, q_1)$ và $(p_2, q_2)$.

   Ánh xạ này không phải là toàn ánh nếu miền xác định của $\dot{\mathbb{Q}}$ chứa một tên mà giá trị của nó không được quyết định. Chẳng hạn, cho $\mathbb{P} = \operatorname{Fn}(\omega, 2)$, và cho $\dot{q}$ là một tên có giá trị $q_0$ nếu số thực generic bắt đầu bằng $0$, và có giá trị $q_1$ nếu số thực đó bắt đầu bằng $1$. Khi đó $(\mathbb{1}, \dot{q})$ không thuộc ảnh.
:::

::: solution exr:itma-limit-cohen
Hai hàm $p, p' \subseteq c$ có mở rộng chung $p \cup p'$, nên tập này là một bộ lọc. Cho $D \in M$ trù mật trong $\operatorname{Fn}(\omega, 2)$. Ta chỉ ra rằng $c$ mở rộng một phần tử của $D$.

Cho $p \in \mathbb{P}_\omega$. Ta tìm một $q \le p$ cưỡng bức điều đó. Cho $n$ đủ lớn sao cho $\operatorname{supp}(p) \subseteq n$. Dãy hữu hạn $c \restriction n$ thuộc $M[G_n]$, vì $c(j)$ phụ thuộc vào $G_{j + 1}$. Vậy có một $r \le p \restriction n$ trong $\mathbb{P}_n$ và một $s \in 2^n$ sao cho $r$ cưỡng bức rằng $s$ là phần đầu của $c$. Lấy $t_0 \in D$ với $t_0 \supseteq s$, và mở rộng nó thành một dãy hữu hạn $t \in 2^m$ với $m \ge n$.

Bây giờ ta đi tiếp từ $r_n = r$. Cho $n \le j < m$, và giả sử đã có $r_j \in \mathbb{P}_j$. Theo @lem:itma-names, có một $r_j' \le r_j$ và một $\dot{q}_j \in \operatorname{dom}(\dot{\mathbb{Q}}_j)$ sao cho $r_j'$ cưỡng bức $\dot{q}_j = \dot{a}_j$ nếu $t(j) = 1$, và $\dot{q}_j = \dot{b}_j$ nếu $t(j) = 0$. Cho $r_{j + 1}$ là $r_j'$ với thêm giá trị $\dot{q}_j$ tại $j$. Sau bước cuối cùng, đặt $q = i_{m\omega}(r_m)$. Vì $\operatorname{supp}(p) \subseteq n$ và $q \restriction n \le p \restriction n$, ta có $q \le p$.

Cho $q \in G$. Khi đó $c \restriction n = s$. Cho $n \le j < m$. Nếu $t(j) = 1$, thì giá trị của $\dot{a}_j$ thuộc $H_j$, nên $c(j) = 1$. Nếu $t(j) = 0$, thì giá trị của $\dot{b}_j$ thuộc $H_j$. Giá trị của $\dot{a}_j$ không tương thích với giá trị này, nên không thuộc $H_j$, và $c(j) = 0$. Vậy $c \supseteq t \supseteq t_0 \in D$.

Do đó tập các điều kiện $q$ cưỡng bức “$c$ mở rộng một phần tử của $D$” là trù mật, và $G$ chứa một điều kiện như vậy.
:::

::: solution exr:itma-not-maximal
1. Cho $A_0, A_1, \dots$ là các phần tử của họ, không lặp lại. Tập $A_n \setminus (A_0 \cup \dots \cup A_{n - 1})$ vô hạn, vì $A_n \cap A_i$ hữu hạn với $i < n$. Vậy ta có thể chọn $k_0 < k_1 < \dots$ với $k_n$ thuộc tập này. Đặt $X = \{k_n : n \in \omega\}$. Nếu $n > i$, thì $k_n \notin A_i$. Vậy $X \cap A_i$ hữu hạn với mỗi $i$. Do đó $X$ là một phần tử mới.
2. Cho $\mathcal{A}$ là một họ hầu rời nhau vô hạn với $|\mathcal{A}| < \mathfrak{c}$. Cho $\mathcal{F}$ là họ các tập $\omega \setminus A$ với $A \in \mathcal{A}$. Họ này có tính chất giao hữu hạn mạnh. Thật vậy, cho $A_1, \dots, A_n \in \mathcal{A}$. Có một phần tử $A$ khác của họ $\mathcal{A}$, và $A \setminus (A_1 \cup \dots \cup A_n)$ vô hạn. Theo @prop:itma-ma-characteristics, $|\mathcal{F}| < \mathfrak{p}$, nên $\mathcal{F}$ có một giả giao $X$. Tập này vô hạn, và $X \cap A$ hữu hạn với mỗi $A \in \mathcal{A}$. Vậy $\mathcal{A}$ không phải là tối đại. Một họ hầu rời nhau trên $\omega$ có không quá $\mathfrak{c}$ phần tử, nên một họ tối đại có đúng $\mathfrak{c}$ phần tử.
:::

::: solution exr:itma-weak-power
1. Bản số $2^{<\mathfrak{c}}$ là cận trên nhỏ nhất của các $2^\lambda$ với $\lambda < \mathfrak{c}$. Với $\lambda$ vô hạn, lũy thừa này là $\mathfrak{c}$ theo @cor:itma-regular, còn với $\lambda$ hữu hạn thì nó hữu hạn.
2. Cho $M[G]$ là mở rộng đó. Mô hình này có cùng các bản số với $M$. Theo @cor:itma-regular, $\kappa = 2^{\aleph_0}$ chính quy trong $M[G]$. Nếu $M$ có một hàm từ một số thứ tự nhỏ hơn vào $\kappa$ với tập giá trị không bị chặn, thì hàm đó thuộc $M[G]$. Vậy $\kappa$ chính quy trong $M$.

   Cho $\lambda < \kappa$ là một bản số vô hạn. Giả sử $2^\lambda > \kappa$ trong $M$, và cho $\nu$ là bản số kế tiếp của $\kappa$. Khi đó $M$ có một đơn ánh từ $\nu$ vào $\mathcal{P}(\lambda)$, và đơn ánh này thuộc $M[G]$. Theo phần 1, $\mathcal{P}(\lambda)$ có lực lượng $\kappa$ trong $M[G]$. Vậy $\nu$ không phải là một bản số trong $M[G]$, và đây là một mâu thuẫn. Do đó $2^\lambda \le \kappa$ trong $M$ với mỗi $\lambda < \kappa$, và $2^{<\kappa} \le \kappa$. Chiều ngược lại đúng theo định lý Cantor, vì $2^\lambda > \lambda$ với mỗi $\lambda < \kappa$.
:::

::: hint exr:itma-luzin
Liệt kê các tập gầy có dạng đặc biệt đó thành các $N_\xi$ với $\xi < \mathfrak{c}$. Chọn $x_\xi$ nằm ngoài mọi tập $N_\eta$ với $\eta \le \xi$. Vì sao vẫn còn một điểm?
:::

::: solution exr:itma-luzin
Một tập không đâu trù mật có bao đóng không đâu trù mật. Vậy mỗi tập gầy nằm trong một tập gầy là hợp của đếm được tập đóng. Cho $(N_\xi)_{\xi < \mathfrak{c}}$ là một danh sách mọi tập gầy có dạng này. Bằng đệ quy, chọn
$$ x_\xi \notin \bigcup_{\eta \le \xi} N_\eta \cup \{x_\eta : \eta < \xi\} . $$
Ta làm được như vậy. Tập ở vế phải là hợp của ít hơn $\mathfrak{c}$ tập gầy, nên nó là tập gầy theo @thm:itma-meager. Theo @thm:baire-category, tập này không phải là toàn bộ $\mathbb{R}$.

Đặt $X = \{x_\xi : \xi < \mathfrak{c}\}$. Các $x_\xi$ đôi một khác nhau, nên $|X| = \mathfrak{c}$. Cho $N$ là một tập gầy. Khi đó $N \subseteq N_\eta$ với một $\eta$ nào đó, và $x_\xi \notin N_\eta$ với $\xi \ge \eta$. Vậy $X \cap N \subseteq \{x_\xi : \xi < \eta\}$, và tập này có ít hơn $\mathfrak{c}$ phần tử.
:::

::: hint exr:itma-special
Với phần 2, dùng bổ đề hệ Δ cho các miền xác định, và tỉa bớt cho đến khi các điều kiện bằng nhau trên gốc và trông giống nhau ở ngoài gốc. Với phần 3, chú ý rằng hai đỉnh nằm dưới cùng một đỉnh thì so sánh được.
:::

::: solution exr:itma-special
1. Với $t \in T$, cho $D_t$ là tập các $p \in \mathbb{S}$ với $t \in \operatorname{dom}(p)$. Tập này trù mật, vì ta có thể cho $t$ một giá trị mà $p$ không dùng. Có $\aleph_1$ đỉnh. Vậy nếu $\mathbb{S}$ có ccc, thì $\mathrm{MA}(\aleph_1)$ cho một bộ lọc $G$ gặp mỗi $D_t$. Khi đó $f = \bigcup G$ là một hàm từ $T$ vào $\omega$. Nếu $s <_T t$, thì một mở rộng chung của hai điều kiện trong $G$ xác định tại $s$ và tại $t$, nên $f(s) \ne f(t)$. Do đó mỗi tập $\{t : f(t) = n\}$ là một phản xích, và $T$ là hợp của các tập này.
2. Cho các $(p_\alpha)_{\alpha < \omega_1}$ là những điều kiện đôi một không tương thích. Theo @lem:cnch-delta-system, ta có thể trích ra một họ con sao cho các miền xác định tạo thành một hệ Δ với gốc $R$. Có đếm được hàm từ $R$ vào $\omega$, nên ta cũng có thể giả sử rằng mọi $p_\alpha$ bằng nhau trên $R$. Ta có thể giả sử rằng mọi tập $\operatorname{dom}(p_\alpha) \setminus R$ có cùng số phần tử $n$. Viết các tập này thành $\{x^\alpha_1, \dots, x^\alpha_n\}$. Chúng đôi một rời nhau. Ta có $n \ge 1$, vì các $p_\alpha$ khác nhau.

   Mỗi tầng của $T$ đếm được. Vậy với mỗi $\gamma < \omega_1$, chỉ có đếm được tập trong số này có một đỉnh có chiều cao không vượt quá $\gamma$. Do đó ta có thể tỉa bớt một lần nữa, sao cho với $\alpha < \beta$, mọi đỉnh $x^\beta_j$ cao hơn mọi đỉnh $x^\alpha_i$. Đánh số lại các điều kiện còn lại bằng $\omega_1$.

   Cho $\alpha < \beta$. Hàm $p_\alpha \cup p_\beta$ không phải là một điều kiện. Vậy hàm này có cùng một giá trị tại hai đỉnh $s <_T t$ nào đó. Hai đỉnh này không cùng thuộc $\operatorname{dom}(p_\alpha)$, và cũng không cùng thuộc $\operatorname{dom}(p_\beta)$. Vậy một đỉnh là một $x^\alpha_i$, và đỉnh kia là một $x^\beta_j$. Do các chiều cao, ta có $x^\alpha_i <_T x^\beta_j$.
3. Cho $\alpha < \omega_1$. Tập $\{\beta : \beta > \alpha\}$ thuộc $U$. Theo phần 2, tập này là hợp của $n^2$ tập $\{\beta > \alpha : x^\alpha_i <_T x^\beta_j\}$. Vậy một trong các tập đó thuộc $U$, với một cặp $(i, j)$ nào đó phụ thuộc vào $\alpha$. Chỉ có hữu hạn cặp. Vậy có $i, j$ cố định và một tập không đếm được $K \subseteq \omega_1$ sao cho $\{\beta : x^\alpha_i <_T x^\beta_j\} \in U$ với mọi $\alpha \in K$.

   Cho $\alpha, \alpha' \in K$. Hai tập ứng với $\alpha$ và $\alpha'$ thuộc $U$, nên chúng có một phần tử chung $\beta$. Khi đó $x^\alpha_i$ và $x^{\alpha'}_i$ đều nằm dưới $x^\beta_j$, nên chúng so sánh được. Do đó $\{x^\alpha_i : \alpha \in K\}$ là một xích. Xích này không đếm được, vì các đỉnh này đôi một khác nhau. Nhưng $T$ là một cây Aronszajn và không có xích không đếm được. Vậy $\mathbb{S}$ có ccc, và $T$ là đặc biệt theo phần 1.
:::

::: hint exr:itma-random
Hai điều kiện không tương thích khi và chỉ khi giao của chúng có độ đo không. Với phần 2, lấy một phản xích tối đại gồm các điều kiện nằm dưới $p$ và quyết định $\dot{f}(n)$. Phản xích này đếm được, và hữu hạn phần tử của nó đã có gần như toàn bộ độ đo của $p$.
:::

::: solution exr:itma-random
1. Hai điều kiện không tương thích khi và chỉ khi giao của chúng có độ đo không. Nếu có một phản xích không đếm được, thì với một $n$ nào đó, nhiều hơn $n$ phần tử của phản xích này có độ đo lớn hơn $\frac{1}{n}$. Giao của từng cặp phần tử có độ đo không, nên hợp của chúng sẽ có độ đo lớn hơn $1$. Điều đó sai.

   Một σ-đại số có $\aleph_2$ phần tử sinh có không quá $\aleph_2^{\aleph_0}$ phần tử, và số này là $\aleph_2$ theo GCH. Các tập $\{x : x(i) = 1\}$ với $i \in I$ là $\aleph_2$ điều kiện khác nhau. Vậy $|\mathbb{B}| = \aleph_2$.
2. Ta làm việc trong $M$. Cho $n \in \omega$. Tập các điều kiện $q \le p$ quyết định $\dot{f}(n)$ là trù mật dưới $p$. Cho $A_n$ là một phản xích tối đại gồm các điều kiện như vậy. Phản xích này đếm được. Nếu không kể một tập có độ đo không, thì hợp của phản xích này là $p$. Nếu không phải như vậy, phần còn lại sẽ là một điều kiện, và ta có thể thêm vào $A_n$ một điều kiện nằm dưới phần còn lại này và quyết định $\dot{f}(n)$. Vậy có một tập hữu hạn $A_n' \subseteq A_n$ với hợp $u_n \subseteq p$ thỏa mãn $\mu(p \setminus u_n) \le 2^{-n - 2} \mu(p)$. Cho $g(n)$ là giá trị lớn nhất trong các giá trị của $\dot{f}(n)$ mà các phần tử của $A_n'$ cưỡng bức. Đặt $q = \bigcap_n u_n$. Khi đó
   $$ \mu(p \setminus q) \le \sum_n 2^{-n - 2} \mu(p) = \tfrac{1}{2} \mu(p) , $$
   nên $q$ là một điều kiện. Cho $r \le q$ và $n \in \omega$. Vì $r \subseteq u_n$, có một $a \in A_n'$ sao cho tập $r \cap a$ có độ đo dương. Tập này là một điều kiện nằm dưới $r$ và cưỡng bức $\dot{f}(n) \le g(n)$. Vậy tập các điều kiện cưỡng bức $\dot{f}(n) \le \check{g}(n)$ là trù mật dưới $q$, và $q$ cưỡng bức điều đó.
3. Theo phần 1, mở rộng $M[G]$ có cùng các bản số với $M$. Phần 2 đúng với mỗi điều kiện $p$, nên tập các điều kiện $q$ thuộc loại này là trù mật. Vậy với mỗi $f \in \omega^\omega$ của $M[G]$, có một $g \in M$ với $f(n) \le g(n)$ với mọi $n$. Theo CH trong $M$, có $\aleph_1$ hàm trong $M$, nên chúng tạo thành một tập trội có lực lượng $\aleph_1$. Cùng với @thm:itma-inequalities, ta có $\mathfrak{d} = \aleph_1$.

   Với $\alpha < \omega_2$, đặt $x_\alpha(n) = 1$ khi và chỉ khi điều kiện $\{x : x(\alpha, n) = 1\}$ thuộc $G$. Cho $\alpha \ne \beta$. Tập mọi $x \in 2^I$ với $x(\alpha, n) = x(\beta, n)$ với mọi $n$ có độ đo không. Vậy với mỗi điều kiện $p$, có một $n$ sao cho phần của $p$ mà ở đó $x(\alpha, n) \ne x(\beta, n)$ có độ đo dương. Phần này cưỡng bức $x_\alpha \ne x_\beta$. Do đó $\mathfrak{c} \ge \aleph_2$ trong $M[G]$. Theo ccc, có không quá $\aleph_2^{\aleph_0} = \aleph_2$ tên đẹp của các tập con của $\omega$. Vậy $\mathfrak{c} = \aleph_2$.
:::

::: hint exr:itma-tower
Với phần 2, cho $f_B(n)$ là phần tử nhỏ nhất của $C_n \cap B$ không nhỏ hơn $n$, và lấy một $g$ chặn mọi $f_B$. Với phần 3, giữ giả thiết quy nạp rằng $A_\alpha \cap B$ vô hạn với mỗi $B \in \mathcal{F}$.
:::

::: solution exr:itma-tower
1. Thêm mọi giao của hữu hạn phần tử. Họ mới vẫn có lực lượng $\aleph_1$ và có tính chất giao hữu hạn mạnh. Một giả giao của họ mới sẽ là một giả giao của $\mathcal{F}$.
2. Với $B \in \mathcal{F}$ và $n \in \omega$, cho $f_B(n)$ là $k \ge n$ nhỏ nhất trong $C_n \cap B$. Ta có $|\mathcal{F}| = \aleph_1 < \mathfrak{t} \le \mathfrak{b}$ theo @thm:itma-inequalities. Vậy có một $g$ với $f_B \le^* g$ với mọi $B \in \mathcal{F}$. Đặt
   $$ C = \bigcup_{n \in \omega} \{k \in C_n : n \le k \le g(n)\} . $$
   Cho $m \in \omega$. Nếu $k \in C \setminus C_m$, thì $k$ đến từ một tập với $n < m$, vì $C_n \subseteq C_m$ với $n \ge m$. Đó là hữu hạn tập hữu hạn, nên $C \subseteq^* C_m$. Cho $B \in \mathcal{F}$. Với mọi $n$, trừ một số hữu hạn $n$, ta có $n \le f_B(n) \le g(n)$, nên $f_B(n) \in C \cap B$. Vì $f_B(n) \ge n$, tập $C \cap B$ vô hạn.
3. Ta xây dựng dãy này bằng đệ quy, và giữ giả thiết rằng $A_\alpha \cap B$ vô hạn với mỗi $B \in \mathcal{F}$. Đặt $A_0 = \omega$ và $A_{\alpha + 1} = A_\alpha \cap B_\alpha$. Khi đó $A_{\alpha + 1} \cap B = A_\alpha \cap (B_\alpha \cap B)$ vô hạn, vì $B_\alpha \cap B \in \mathcal{F}$. Cho $\alpha < \omega_1$ là một số thứ tự giới hạn, và cho $\alpha_0 < \alpha_1 < \dots$ có cận trên nhỏ nhất là $\alpha$. Đặt $C_n = A_{\alpha_0} \cap \dots \cap A_{\alpha_n}$. Tập này chỉ khác $A_{\alpha_n}$ ở một tập hữu hạn, nên $C_n \cap B$ vô hạn với mỗi $B \in \mathcal{F}$. Cho $A_\alpha$ là tập $C$ của phần 2. Với $\beta < \alpha$, có một $n$ với $\beta < \alpha_n$, nên $A_\alpha \subseteq^* C_n \subseteq A_{\alpha_n} \subseteq^* A_\beta$.

   Vì $\omega_1 < \mathfrak{t}$, dãy $(A_\alpha)_{\alpha < \omega_1}$ không phải là một tháp. Vậy dãy này có một giả giao $A$. Với mỗi $\alpha$, ta có $A \subseteq^* A_{\alpha + 1} \subseteq B_\alpha$. Vậy $A$ là một giả giao của $\mathcal{F}$, và đây là một mâu thuẫn. Do đó $\mathfrak{t} \le \aleph_1$, và $\mathfrak{t} = \aleph_1$ theo @thm:itma-inequalities.
4. Với $\mathfrak{p} = \aleph_2$, dãy phải có độ dài $\omega_2$. Khi đó có các số thứ tự giới hạn $\alpha$ có độ đồng cuối $\omega_1$. Với những $\alpha$ này, ta cần phần 2 cho một dãy giảm có độ dài $\omega_1$. Chứng minh của phần 2 ghép $C$ từ đếm được mẩu hữu hạn, mỗi mẩu ứng với một $C_n$, và cách đó không dùng được cho không đếm được tập. Định lý của Malliaris và Shelah cần các phương pháp khác.
:::

::: solution exr:itma-wait
1. Theo @eq:itma-turn, nhiệm vụ $(\beta, \gamma)$ chờ $\gamma^2$ bước nếu $\beta \le \gamma$, và chờ $\beta^2 + \beta - \gamma$ bước nếu $\beta > \gamma$. Với cạnh $n$, số thứ nhất không vượt quá $(n - 1)^2$. Số thứ hai lớn nhất với $\beta = n - 1$ và $\gamma = 0$. Vậy thời gian chờ dài nhất là $(n - 1)^2 + (n - 1) = n (n - 1)$, ứng với nhiệm vụ $(n - 1, 0)$.

   Trong $n^2$ lượt đầu tiên, ta xử lý đúng các nhiệm vụ với $\beta, \gamma < n$. Trung bình của các lượt là $\frac{1}{2} (n^2 - 1)$, và trung bình của $\beta$ là $\frac{1}{2} (n - 1)$. Vậy thời gian chờ trung bình là
   $$ \tfrac{1}{2} (n^2 - 1) - \tfrac{1}{2} (n - 1) = \tfrac{1}{2} n (n - 1) , $$
   tức là một nửa của thời gian chờ dài nhất. Với $n = 100$, hai số này là $9900$ và $4950$. Hàm `LongestWait` trong `examples/F9/martin` cho $9900$ với nhiệm vụ $(99, 0)$.
2. Đặt $d = \beta + \gamma$. Trước đường chéo của $d$ có $1 + 2 + \dots + d$ nhiệm vụ. Vậy lượt là $\frac{1}{2} d (d + 1) + \beta$, và thời gian chờ là $\frac{1}{2} d (d + 1)$. Thời gian này lớn nhất với $(99, 99)$, khi đó $d = 198$. Ta được $99 \cdot 199 = 19701$ bước.
:::

::: solution exr:itma-lean
```lean
import Mathlib.Data.Set.Finite.Range
import Mathlib.Data.Set.Finite.Lattice
import Mathlib.Data.List.Basic
import Mathlib.Order.Interval.Finset.Nat

/-- The branch of `x` in the binary tree: the set of its finite beginnings. -/
def branch (x : ℕ → Bool) : Set (List Bool) :=
  Set.range fun n => (List.range n).map x

theorem branch_infinite (x : ℕ → Bool) : (branch x).Infinite := by
  refine Set.infinite_range_of_injective fun m n h => ?_
  simpa using congrArg List.length h

theorem branch_inter_finite {x y : ℕ → Bool} (h : x ≠ y) :
    (branch x ∩ branch y).Finite := by
  obtain ⟨k, hk⟩ := Function.ne_iff.mp h
  refine ((Set.finite_Iic k).image fun n => (List.range n).map x).subset ?_
  rintro _ ⟨⟨n, rfl⟩, ⟨m, hm⟩⟩
  have hmn : m = n := by simpa using congrArg List.length hm
  subst hmn
  refine ⟨m, ?_, rfl⟩
  by_contra hn
  have hkm : k < m := not_le.mp hn
  exact hk ((List.map_inj_left.mp hm k (List.mem_range.mpr hkm)).symm)
```

Tập `branch x` là tập $A_x$ của @lem:itma-branches. Định lý thứ nhất nói rằng tập này vô hạn: các danh sách có độ dài khác nhau thì khác nhau. Với định lý thứ hai, cho $k$ là một chỗ mà $x$ và $y$ khác nhau. Một danh sách thuộc cả hai nhánh có một độ dài $m$ nào đó. Nếu $k < m$, thì hai danh sách khác nhau tại chỗ $k$. Vậy $m \le k$, và chỉ có hữu hạn danh sách như vậy.
:::
