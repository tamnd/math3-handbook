---
title: Lời giải
source: content/F3-set-theory/09-filters-clubs/solutions.md
source_hash: "9714ef38"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:club-filters
1. (a) Một bộ lọc: nó là $\langle \{0, 1\} \rangle$. (b) Không phải bộ lọc: tập các số chẵn và tập các số lẻ đều vô hạn, và giao của chúng rỗng. (c) Một bộ lọc: nó là $\langle E \rangle$, trong đó $E$ là tập các số chẵn. (d) Một bộ lọc, gồm các tập $A$ có $E \setminus A$ hữu hạn. Tính chất 4 đúng vì $E \setminus (A \cap B) = (E \setminus A) \cup (E \setminus B)$. Nó không chính: một tập $A$ có $\langle A \rangle$ bằng nó sẽ nằm trong mỗi $\omega \setminus \{e\}$ với $e \in E$, nên $E \setminus A = E$ sẽ vô hạn.
2. Giao của hai tập là $\{b\}$, nên bộ lọc là $\langle \{b\} \rangle = \{\{b\}, \{a, b\}, \{b, c\}, \{a, b, c\}\}$.
3. Các tập $A \subseteq \omega_1$ có phần bù đếm được.
:::

::: answer chk:club-ultrafilters
1. Có ba siêu lọc: $\langle \{a\} \rangle = \{\{a\}, \{a, b\}, \{a, c\}, \{a, b, c\}\}$, và $\langle \{b\} \rangle$ và $\langle \{c\} \rangle$ tương tự.
2. (a) và (b) chắc chắn thuộc $U$: chúng có phần bù hữu hạn, và $U$ không chứa tập hữu hạn nào. (c) và (d) thì không nhất thiết. Tập các số nguyên tố và tập các số còn lại đều vô hạn, nên có một siêu lọc không chính chứa các số nguyên tố và một siêu lọc khác chứa các số còn lại.
3. Hợp của tập các số chẵn và tập các số lẻ là $\omega$, thuộc bộ lọc Fréchet. Không tập nào trong hai tập có phần bù hữu hạn.
:::

::: answer chk:club-ultrafilter-uses
1. Giới hạn thứ nhất là $0$, giới hạn thông thường. Giới hạn thứ hai là $1$: với $\varepsilon > 0$, tập các $n$ có $|x_n - 1| < \varepsilon$ chứa mọi số chẵn đủ lớn, nên nó chứa một tập thuộc $U$. Với dãy thứ ba, các $n$ chẵn cho $1$ khi $4 \mid n$ và cho $-1$ khi $n \equiv 2 \pmod 4$. Vậy giới hạn là $1$ hoặc $-1$, tùy theo $U$ có chứa các bội của $4$ hay không, và các sự kiện đã cho không quyết định được điều này.
2. Các số chẵn tạo thành một tập thuần nhất màu $0$. Một tập thuần nhất màu $1$ có nhiều nhất hai phần tử: trong ba số, có hai số cùng tính chẵn lẻ, và tổng của chúng chẵn.
3. $[n \mapsto n] > [r]$ với mỗi số thực $r$, vì tập các $n$ có $n > r$ có phần bù hữu hạn. Lớp này lớn vô hạn.
:::

::: answer chk:club-clubs
1. (a) Một tập club: nó gồm $0$ cùng với các số thứ tự giới hạn đếm được. (b) Không phải tập club: nó là một tập các số thứ tự kế tiếp, nên nó không đóng. (c) Một tập club: một đuôi. (d) Một tập club: đây là các bội khác không của $\omega^2$, tập giá trị của ánh xạ chuẩn tắc $\alpha \mapsto \omega^2 \cdot (1 + \alpha)$.
2. Cận trên nhỏ nhất của nó là một hợp đếm được các số thứ tự đếm được, nên nó đếm được theo @prop:cho-countable-union, và nó nhỏ hơn $\omega_1$.
3. Tính chính quy giữ $\beta_{n+1}$, một cận trên nhỏ nhất của $\lambda < \kappa$ số thứ tự, nhỏ hơn $\kappa$. Điều kiện $\operatorname{cf} \kappa > \omega$ giữ $\alpha = \sup_n \beta_n$ nhỏ hơn $\kappa$.
:::

::: answer chk:club-stationary
1. Một điểm $\xi$ thuộc giao chéo nếu $\xi > \alpha + 1$ với mỗi $\alpha < \xi$. Điều này đúng với $\xi = 0$ và với các số thứ tự giới hạn. Nó sai với $\xi = \beta + 1$, khi lấy $\alpha = \beta$. Vậy đáp án là $\{0\}$ cùng với các số thứ tự giới hạn.
2. Không. Nó rời với tập club các số thứ tự giới hạn đếm được.
3. Một tập đếm được $A$ bị chặn bởi một $\beta < \omega_1$ nào đó. Đuôi $C$ phía trên $\beta$ là một tập club, nên $S \cap C$ là tập dừng, và $S \cap C \subseteq S \setminus A$.
:::

::: answer chk:club-fodor
1. Có, vì $0 < \alpha$ với mỗi $\alpha > 0$. Giá trị $0$ có mọi số thứ tự đếm được khác không làm đối số, và chúng tạo thành một tập club, do đó một tập dừng.
2. $\omega \cdot 5 = \omega \cdot 4 + \omega$, nên $f(\omega \cdot 5) = 4$. Tiếp theo, $\omega^2 + \omega = \omega \cdot \omega + \omega$, nên $f(\omega^2 + \omega) = \omega$. Cuối cùng, $\omega^2 = \omega \cdot \omega$ với $\omega$ là số thứ tự giới hạn, nên nó không có dạng $\omega \cdot \beta + \omega$, và $f(\omega^2) = 0$.
3. Chứng minh dùng việc $S$ là tập dừng để tìm $\alpha \in S \cap C$ với $\alpha > 0$. Nó dùng việc $f$ là hàm lùi để có $\gamma = f(\alpha) < \alpha$, điều này đặt $\alpha$ vào $C_\gamma$.
:::

::: answer chk:club-ulam
1. Tính chất 3. Tập các số thứ tự giới hạn và tập các số thứ tự kế tiếp rời nhau, và cả hai đều có phần bù không đếm được, nên cả hai có $\mu = 0$. Hợp của chúng là $\omega_1$ bỏ đi $\{0\}$, với $\mu = 1$.
2. Hợp là tập các $\beta > 5$. Một tập $A_{5, n}$ có thể rỗng: nếu mỗi $f_\beta$ với $\beta > 5$ gửi $5$ tới $0$ thì $A_{5, n} = \emptyset$ với mỗi $n \ge 1$.
3. Trong việc chọn các đơn ánh $f_\beta$, mỗi đơn ánh cho một $\beta < \omega_1$. Phần còn lại của chứng minh chỉ lấy các phần tử nhỏ nhất.
:::

## Bài tập

::: solution exr:club-which-filters
1. Một bộ lọc: siêu lọc chính $\langle \{3\} \rangle$.
2. Một iđêan, iđêan đối ngẫu của bộ lọc Fréchet. Nó không phải là bộ lọc, vì nó chứa $\emptyset$.
3. Một bộ lọc: bộ lọc chính của tập các bội của $10$.
4. Không là cả hai. Nó không phải là bộ lọc, vì $\{0, 1\} \cap \{2, 3\} = \emptyset$. Nó không phải là iđêan, vì nó chứa $\omega$.
5. Không là cả hai. Các tập $\omega \setminus \{0, 1, 2\}$ và $\omega \setminus \{3, 4, 5\}$ là các phần tử, và giao của chúng thiếu sáu điểm. Nó chứa $\omega$, nên nó không phải là iđêan.
:::

::: solution exr:club-three-point
1. Các siêu lọc là $\langle \{a\} \rangle$, $\langle \{b\} \rangle$ và $\langle \{c\} \rangle$. Mỗi siêu lọc có bốn tập chứa điểm của nó. Hai siêu lọc đầu chứa $\{a, b\}$.
2. $\{a, b\} \cap \{a, c\} = \{a\}$ không phải là một phần tử, nên tính chất 4 không thỏa.
3. $\langle A \rangle$ chứa $\{a, b\}$ khi và chỉ khi $A \subseteq \{a, b\}$. Vậy có ba bộ lọc: $\langle \{a\} \rangle$, $\langle \{b\} \rangle$ và $\langle \{a, b\} \rangle$.
:::

::: solution exr:club-clubs-omega1
1. Một tập club: nó không bị chặn, và cận trên nhỏ nhất của các số thứ tự ít nhất bằng $\omega^\omega$ thì ít nhất bằng $\omega^\omega$.
2. Không phải tập club. Các phần tử của nó là số thứ tự kế tiếp, và $\omega^2$ là cận trên nhỏ nhất của các phần tử $\omega \cdot n + 1$, nên tập này không đóng.
3. Không phải tập club. Tập này chứa mỗi $\omega \cdot \beta + \omega$, nên nó không bị chặn. Nhưng $\omega^2$ là cận trên nhỏ nhất của các phần tử $\omega \cdot (n + 1)$, và $\omega^2$ là giới hạn của các số thứ tự giới hạn, nên tập này không đóng.
4. Một tập club, theo @prop:club-fixed-points: đây là các điểm bất động của ánh xạ chuẩn tắc $\alpha \mapsto \omega^\alpha$.
5. Không phải tập club. Nó đóng, nhưng bị chặn bởi $\omega^2 + 1$.
:::

::: solution exr:club-ultrafilter-char
1. Cho $U$ là một siêu lọc. Hợp của các $A_i$ là $S \in U$, nên có một $A_i \in U$, theo phần 3 của @prop:club-ultrafilter-char và quy nạp theo $k$. Hai tập rời nhau không thể cùng thuộc $U$, vì giao của chúng rỗng. Ngược lại, hãy áp dụng điều kiện cho phân hoạch của $S$ thành $A$ và $S \setminus A$.
2. Cho $A \cup B \in U$. Hãy phân hoạch $S$ thành $A$, $B \setminus A$ và $S \setminus (A \cup B)$. Có đúng một phần thuộc $U$, và đó không phải là phần cuối, vì phần bù của phần cuối thuộc $U$. Vậy $A \in U$, hoặc $B \setminus A \in U$ và khi đó $B \in U$.
3. Họ $U_A = \{B \cap A : B \in U\}$ là họ các tập con của $A$ thuộc $U$, vì $B \cap A \in U$ với $B \in U$. Vậy nó chứa $A$ và không chứa $\emptyset$, và nó đóng với phép lấy tập chứa nó bên trong $A$ và với phép giao. Với $C \subseteq A$, hoặc $C \in U$, hoặc $S \setminus C \in U$ và khi đó $A \setminus C = (S \setminus C) \cap A \in U_A$.
:::

::: solution exr:club-finite-principal
1. Nếu $F = \langle A \rangle$ thì giao các phần tử của nó là $A$, thuộc $F$. Ngược lại, gọi $K$ là giao đó, với $K \in F$. Mỗi phần tử chứa $K$, và mỗi tập chứa $K$ thuộc $F$, nên $F = \langle K \rangle$.
2. Các tập $A$ sao cho $E \setminus A$ hữu hạn, trong đó $E$ là tập các số chẵn. Nó không chính theo @chk:club-filters. Nó chứa $E$, vốn không có phần bù hữu hạn, nên nó không phải là bộ lọc Fréchet. Nó không phải là siêu lọc: nó không chứa tập các bội của $4$ cũng không chứa phần bù của tập đó, vì $E$ trừ đi mỗi tập đều vô hạn.
3. Cho $A$ có phần bù hữu hạn. Tập hữu hạn $S \setminus A$ không thuộc $U$, theo @prop:club-finite-principal. Vậy $A \in U$.
:::

::: solution exr:club-two-clubs
1. Giao là đóng, vì cả hai tập đều đóng. Về tính không bị chặn, cho $\beta < \omega_1$. Gọi $c_0$ là phần tử nhỏ nhất của $C$ lớn hơn $\beta$, gọi $d_n$ là phần tử nhỏ nhất của $D$ lớn hơn $c_n$, và gọi $c_{n+1}$ là phần tử nhỏ nhất của $C$ lớn hơn $d_n$. Cận trên nhỏ nhất $\alpha$ của các điểm này là một số thứ tự giới hạn đếm được. Cả $C \cap \alpha$ lẫn $D \cap \alpha$ đều đồng cuối trong $\alpha$, nên $\alpha \in C \cap D$.
2. $C' \subseteq C$, vì $C$ đóng. Cho $\alpha$ là một số thứ tự giới hạn có $\sup (C' \cap \alpha) = \alpha$, và cho $\gamma < \alpha$. Có $\delta \in C'$ với $\gamma < \delta < \alpha$, và $C \cap \delta$ đồng cuối trong $\delta$, nên có một điểm của $C$ nằm giữa $\gamma$ và $\delta$. Vậy $C \cap \alpha$ đồng cuối trong $\alpha$, và $\alpha \in C'$. Về tính không bị chặn, hãy lấy các điểm $c_0 < c_1 < \dots$ của $C$ lớn hơn $\beta$. Cận trên nhỏ nhất của chúng thuộc $C'$.
:::

::: solution exr:club-stationary-unbounded
1. Nếu $S$ bị chặn bởi $\beta$ thì đuôi $\{\xi : \xi > \beta\}$ là một tập club rời với $S$.
2. Cho $C$ là một tập club trong $\omega_2$. Với $\xi < \omega_1$, gọi $c_\xi$ là phần tử nhỏ nhất của $C$ lớn hơn mọi $c_\eta$ với $\eta < \xi$. Đây là ít hơn $\aleph_2$ số thứ tự, nên cận trên nhỏ nhất của chúng nhỏ hơn $\omega_2$, và $c_\xi$ tồn tại. Đặt $\alpha = \sup_{\xi < \omega_1} c_\xi$. Khi đó $\alpha < \omega_2$, vì $\omega_2$ chính quy, và $\alpha \in C$, vì $C$ đóng. Các điểm $c_\xi$ đồng cuối trong $\alpha$, nên $\operatorname{cf} \alpha \le \omega_1$. Giả sử một tập đếm được $X$ đồng cuối trong $\alpha$. Với $x \in X$, gọi $\xi_x$ là $\xi$ nhỏ nhất có $c_\xi > x$. Đếm được các $\xi_x$ bị chặn bởi một $\eta < \omega_1$ nào đó, và khi đó $c_\eta > x$ với mỗi $x \in X$, nên $X$ không đồng cuối. Do đó $\operatorname{cf} \alpha = \omega_1$.
3. Tập $S$ của @prop:club-cof-omega-stationary và tập $T$ của phần 2 rời nhau và đều là tập dừng. Nếu bộ lọc club chứa $S$ thì có một tập club nằm trong $S$ và không giao với $T$. Nếu nó chứa $\omega_2 \setminus S$ thì có một tập club không giao với $S$. Cả hai đều không thể xảy ra.
:::

::: solution exr:club-ultralimit
1. Đặt $L = \lim_U x_n$ và $M = \lim_U y_n$. Với $\varepsilon > 0$, tập các $n$ có $|x_n - L| < \varepsilon / 2$ và $|y_n - M| < \varepsilon / 2$ thuộc $U$, và trên đó $|x_n + y_n - L - M| < \varepsilon$. Với tích, cho $|x_n| \le B$ với mỗi $n$. Khi đó $|x_n y_n - LM| \le B |y_n - M| + |M| |x_n - L|$, và cùng lập luận đó đúng với $\delta$ đủ nhỏ thay cho $\varepsilon / 2$.
2. Giả sử $L > M$, và đặt $\varepsilon = (L - M)/2$. Tập các $n$ có $x_n > L - \varepsilon$ và $y_n < M + \varepsilon$ thuộc $U$, nên nó khác rỗng. Với những $n$ như thế, $y_n < x_n$, mâu thuẫn.
3. Tập các $n$ có $|x_n - L| < \varepsilon$ có phần bù hữu hạn, nên nó thuộc $U$ theo @exr:club-finite-principal. Dãy $(-1)^n$ có giới hạn $1$ theo mỗi $U$ chứa các số chẵn, và $-1$ theo các siêu lọc còn lại. Mục 9.2 chỉ ra rằng cả hai loại đều tồn tại.
:::

::: solution exr:club-count-filters
1. Chương trình tìm được $0, 1, 3, 7, 15$ bộ lọc và $0, 1, 2, 3, 4$ siêu lọc.
2. Không có phép thử về giao, chương trình đếm các họ chứa $S$, không chứa $\emptyset$ và đóng với phép lấy tập chứa nó. Nó tìm được $0, 1, 4, 18$ và $166$ họ như thế. Đây là các họ tập con đóng lên trên, khác họ rỗng và khác $\mathcal{P}(S)$.
3. Với $S = \{0, 1\}$, các họ là $\{S\}$, $\{S, \{0\}\}$, $\{S, \{1\}\}$ và $\{S, \{0\}, \{1\}\}$. Họ cuối không phải là bộ lọc, vì $\{0\} \cap \{1\} = \emptyset$.
:::

::: solution exr:club-ultrafilter-exists
Một họ $\mathcal{B}$ thuộc $\mathcal{T}$ khi và chỉ khi mỗi họ con hữu hạn của $\mathcal{B}$ thuộc $\mathcal{T}$: tính chất giao hữu hạn của $F \cup \mathcal{B}$ mỗi lần chỉ liên quan tới hữu hạn phần tử của $\mathcal{B}$. Vậy $\mathcal{T}$ có đặc trưng hữu hạn. Nó chứa $\emptyset$, vì $F$ có tính chất giao hữu hạn. Theo bổ đề Tukey, nó có một phần tử tối đại $\mathcal{B}$.

Việc thêm $F$, hoặc giao của hai phần tử của $\mathcal{B}$, hoặc một tập chứa một phần tử, vẫn giữ tính chất giao hữu hạn của $F \cup \mathcal{B}$. Do tính tối đại, $\mathcal{B}$ chứa $F$ và đóng với phép giao và phép lấy tập chứa nó. Nó chứa $S$ và không chứa $\emptyset$, nên nó là một bộ lọc. Cho $A \subseteq S$. Nếu $\mathcal{B} \cup \{A\} \notin \mathcal{T}$ thì có $B \in \mathcal{B}$ với $B \cap A = \emptyset$, nên $B \subseteq S \setminus A$ và $S \setminus A \in \mathcal{B}$. Nếu $\mathcal{B} \cup \{A\} \in \mathcal{T}$ thì $A \in \mathcal{B}$ do tính tối đại. Vậy $\mathcal{B}$ là một siêu lọc.
:::

::: solution exr:club-ramsey
1. Đặt $X_0 = \omega$. Khi đã có một tập vô hạn $X_k$, đặt $h_k = \min X_k$. Trong hai tập $\{m \in X_k : m > h_k, c(h_k, m) = i\}$ với $i = 0, 1$, có ít nhất một tập vô hạn. Đặt $i_k$ là $0$ nếu tập thứ nhất vô hạn và là $1$ nếu ngược lại, và gọi $X_{k+1}$ là tập ứng với $i_k$. Không có lựa chọn nào được thực hiện. Có một màu $i$ bằng $i_k$ với vô hạn $k$. Gọi $H$ là tập các $h_k$ có $i_k = i$. Nếu $j < k$ thì $h_k \in X_k \subseteq X_{j+1}$, nên $c(h_j, h_k) = i_j = i$.
2. Trong chứng minh của @thm:club-ramsey, các tập $R^0_n, \dots, R^{r-1}_n$ phân hoạch một tập thuộc $U$, nên đúng một tập thuộc $U$, theo @exr:club-ultrafilter-char. Phần còn lại của chứng minh giữ nguyên, với $r$ tập $\{n : f(n) = i\}$.
3. Hãy tô cặp $n < m$ màu $0$ nếu $x_n < x_m$ và màu $1$ nếu $x_n > x_m$. Một tập thuần nhất vô hạn liệt kê các chỉ số của một dãy con tăng hoặc giảm.
:::

::: solution exr:club-fodor
Cho $C$ là một tập club rời với $S$, và đặt $f(\alpha) = \sup (C \cap \alpha)$ với $\alpha \in S$, quy ước $\sup \emptyset = 0$. Khi đó $f(\alpha) \le \alpha$. Giả sử $f(\alpha) = \alpha > 0$. Cận trên nhỏ nhất của các số thứ tự nhỏ hơn một số thứ tự kế tiếp $\gamma + 1$ thì không vượt quá $\gamma$, nên $\alpha$ là một số thứ tự giới hạn. Khi đó $\alpha \in C$, vì $C$ đóng, nhưng $\alpha \in S$. Vậy $f$ là hàm lùi. Cho $\gamma < \kappa$, và gọi $c$ là phần tử nhỏ nhất của $C$ lớn hơn $\gamma$. Nếu $f(\alpha) = \gamma$ thì không có điểm nào của $C$ nằm trong $(\gamma, \alpha)$, nên $\alpha \le c$. Vậy tập các $\alpha$ có $f(\alpha) = \gamma$ bị chặn bởi $c + 1$, và nó không phải là tập dừng theo @exr:club-stationary-unbounded.
:::

::: solution exr:club-ulam
Cho $U$ là một siêu lọc như thế trên $\lambda^+$. Như trong phần lý thuyết, $U$ không chứa tập nào có lực lượng không vượt quá $\lambda$, và nếu một hợp của nhiều nhất $\lambda$ tập thuộc $U$ thì có một trong các tập đó cũng vậy. Mỗi $\beta < \lambda^+$ có $|\beta| \le \lambda$. Nhờ tiên đề chọn, hãy cố định các đơn ánh $f_\beta : \beta \to \lambda$, và đặt $A_{\alpha, \nu} = \{\beta : \alpha < \beta, f_\beta(\alpha) = \nu\}$ với $\alpha < \lambda^+$ và $\nu < \lambda$. Các tập trong một hàng rời nhau, và hợp của một cột là $\{\beta : \beta > \alpha\}$, có phần bù với lực lượng không vượt quá $\lambda$. Vậy với mỗi $\alpha$ có một $A_{\alpha, \nu}$ thuộc $U$; gọi $\nu_\alpha$ là $\nu$ nhỏ nhất như thế. Ánh xạ $\alpha \mapsto \nu_\alpha$ từ $\lambda^+$ vào $\lambda$ không phải là đơn ánh. Hai chỉ số $\alpha \ne \alpha'$ với $\nu_\alpha = \nu_{\alpha'}$ cho hai tập rời nhau thuộc $U$, mâu thuẫn.
:::

::: solution exr:club-tarski
Đây là một bài tập đọc. Hãy viết mỗi độ đo nhận giá trị $0$ và $1$ thành họ các tập có độ đo $1$, như trong Mục 9.7. Sau đó hãy so sánh các bước của chứng minh với các bước của chứng minh @thm:club-ultrafilter-exists: một xích các bộ lọc xuất hiện ở đâu, và hợp của xích đóng vai trò cận trên ở đâu.
:::

::: solution exr:club-fodor-paper
Đây là một bài tập đọc. Hãy dịch mỗi giả thiết về một tập sang ngôn ngữ của tập club và của @def:club-stationary. Sau đó hãy tìm chỗ chứng minh dùng một giao chéo, một cách tường minh hoặc dưới một dạng khác, và so sánh nó với @prop:club-diagonal.
:::

::: solution exr:club-ulam-paper
Đây là một bài tập đọc. Hãy viết độ đo như trong @thm:club-ulam, và các tập của ma trận như trong @eq:club-ulam-matrix. Hãy kiểm tra lập luận dùng những tính chất nào của độ đo: tính cộng được qua đếm được tập, các giá trị tại các điểm, và các giá trị $0$ và $1$.
:::

::: solution exr:club-ramsey-paper
Đây là một bài tập đọc. Hãy viết các phép tô màu của bài báo thành các hàm trên $[\omega]^k$, như trong Mục 9.3. Sau đó hãy so sánh cách dựng tập thuần nhất với chứng minh của @thm:club-ramsey và với chứng minh không dùng tiên đề chọn của @exr:club-ramsey.
:::
