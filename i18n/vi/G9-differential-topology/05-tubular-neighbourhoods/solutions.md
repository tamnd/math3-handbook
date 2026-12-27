---
title: "Lời giải"
source: content/G9-differential-topology/05-tubular-neighbourhoods/solutions.md
source_hash: "ba7e6438"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tubn-opening
1. Không có đường cong nào. Mặt xuyến định hướng được, nên mỗi đường cong đóng trong nó là đường cong hai phía.
2. Dải là một dải Möbius, vì $C \cdot C = 1$ với một đường thẳng trong $\mathbb{R}P^2$. Phần còn lại là một đĩa. Phần của $S^2$ ở ngoài một dải quanh đường xích đạo gồm hai chỏm cầu, và ánh xạ xuyên tâm đối đổi chỗ hai chỏm này.
3. Hình vành khăn cho hai mảnh. Dải Möbius cho một mảnh: các vectơ $v \neq 0$ của $\nu_C$ tạo thành một tập liên thông, vì $v$ trở thành $-v$ sau một vòng.
:::

::: answer chk:tubn-tubes
1. Hai lần. Trong Bước 3, giới hạn này chặn khoảng cách giữa $z$ và $z'$ khi $E(z, v) = E(z', v')$, nên cả hai cặp nằm trong cùng một tập mà $E$ là đơn ánh trên đó. Với tính chất 2, giới hạn này giữ cho các điểm $z_j$ bị chặn. Một cận cho $|v|$ chặn khoảng cách từ $z + v$ đến $z$. Nhưng $E(z, v)$ là $\rho(z + v)$, và phép co rút $\rho$ di chuyển điểm thêm một lần nữa, với một khoảng cách không biết trước.
2. Lấy $e((x, 0), v) = (x, v)$ với một vectơ thẳng đứng $v$. Ảnh là $(0, 1) \times \mathbb{R}$, và ống đóng $(0, 1) \times [-c, c]$ không đóng trong $\mathbb{R}^2$. Các điểm giới hạn với $x = 0$ hoặc $x = 1$ bị thiếu.
3. $f(z, w) = w$, với giá trị chính quy $1$.
4. Không. Gradient của hàm sẽ là một trường pháp tuyến không có không điểm, nên phân thớ pháp sẽ tầm thường. Nhưng phân thớ này là dải Möbius.
:::

::: answer chk:tubn-isotopy
1. Vận tốc là vectơ hằng $y - x$, và nó được cho trên vết, tức là đoạn thẳng gồm các điểm $(x + t(y - x), t)$ trong $\mathbb{R}^n \times \mathbb{R}$. Định lý mở rộng vận tốc này thành một trường có giá compact.
2. Vận tốc là một hàm trên vết trong $M \times J$. Ở đó hai điểm là $(F_0(x), 0)$ và $(F_1(x'), 1)$, và chúng khác nhau.
3. Không. Theo @thm:tubn-isotopy-extension, một phép đẳng luân cho một phép đẳng luân $\Phi$ của không gian bao quanh. Ánh xạ $\Phi_t$ mang cặp này đến cặp kia, và số móc nối là một bất biến đồng luân của ánh xạ định nghĩa nó (@def:oint-linking-number). Dọc theo phép đẳng luân, hai đường tròn luôn rời nhau, nên số móc nối vẫn là $1$.
4. Điểm ở giữa phần bị thắt nút ứng với tham số $u = \frac1t$. Đạo hàm của $k(u - \frac1t) + (\frac1t, 0, 0)$ theo $t$ là $\frac{1}{t^2} (k'(u - \frac1t) - \mathbf{e}_1)$. Tại tham số này, đạo hàm là $\frac{1}{t^2} (k'(0) - \mathbf{e}_1)$.
:::

::: answer chk:tubn-uniqueness
1. $f_t(z, y) = (z + t^2y^2, \ \frac1t(ty + zt^2y^2)) = (z + t^2y^2, \ y + tzy^2)$, và $f_0(z, y) = (z, y)$.
2. Ánh xạ $e_1^{-1} \circ e_0$ chỉ có nghĩa ở những nơi $e_0$ nhận giá trị trong ảnh của $e_1$. Điều này đúng ở gần $S$, nhưng không đúng trên cả $\nu_S$. Bước 1 thu $e_0$ vào miền này.
3. Phân thớ $\nu_S$ là không gian vectơ $T_pM$. Hệ quả nói rằng hai đĩa đóng quanh $p$ sinh ra từ các ống chỉ khác nhau một phép đẳng luân của không gian bao quanh giữ cố định $p$.
4. Trong Bước 1, phải có một số $r$ dùng được cho mọi $z \in S$. Ở cuối, định lý mở rộng đẳng luân cần $\overline{D}_c\nu_S$ compact.
:::

::: answer chk:tubn-gluing
1. Chẳng hạn $\kappa(y, s) = (1 - \frac{s}{2})y$ với $y \in S^{n-1}$ và $0 \leq s < 1$. Ảnh của nó là tập $|x| > \frac12$. Một hàm độ cao là $b(x) = 1 - |x|^2$, vì $db(-y) = 2$ tại $y \in S^{n-1}$.
2. Kết quả thứ nhất là mặt xuyến, kết quả thứ hai là chai Klein. Lấy định hướng tích trên $[0, 1] \times S^1$. Hướng $\partial/\partial s$ hướng ra ngoài tại $s = 1$ và hướng vào trong tại $s = 0$, nên hai đường tròn có các định hướng biên ngược nhau. Ánh xạ $(1, w) \mapsto (0, w)$ đảo ngược các định hướng này, nên nó tuân theo quy tắc trong phần 4 của @prop:tubn-gluing. Ánh xạ thứ hai thì không.
3. Ở đây $c = 2$ và $a = 7 \equiv 1$ theo modulo $2$. Vậy $M_A \cong L(2, 1) = \mathbb{R}P^3$.
4. Chứng minh dùng phần 2 của @thm:tubn-collar, và phần này cần biên compact.
:::

::: answer chk:tubn-discs
1. Trong Bước 1. Các lớp tương đương là các hợp của các thành phần. Nếu $M$ có nhiều thành phần thì tâm của hai đĩa có thể nằm trong các thành phần khác nhau, và không có phép đẳng luân nào của không gian bao quanh di chuyển tâm này đến tâm kia.
2. Không có phép nào từ $f$ đến $f_1$, vì một phép đẳng luân của không gian bao quanh bảo toàn định hướng, còn $R$ đảo ngược định hướng. Hai ảnh là cùng một tập $D^2$, nên với các ảnh thì phép đẳng luân hằng là đủ.
3. Ma trận đường chéo với các phần tử $1, 1, 1, -1$.
4. Theo @cor:tubn-disc-complement, ta có thể bỏ đi quả cầu đơn vị. Phần còn lại là $\{ |x| \geq 1 \} \cong S^{n-1} \times [0, \infty)$. Hai bản sao của nó, dán với nhau bằng một vi phôi $\varphi$ của $S^{n-1}$, cho $S^{n-1} \times \mathbb{R}$. Để thấy điều này, hãy dùng ánh xạ đồng nhất trên bản sao thứ nhất và $\varphi^{-1} \times \mathrm{id}$ trên bản sao thứ hai.
:::

::: answer chk:tubn-corners
1. Với hình vuông, các mặt bên là $\{0, 1\} \times [0, 1]$ và $[0, 1] \times \{0, 1\}$, còn $C$ gồm bốn đỉnh. Với hình trụ, các mặt bên là $S^1 \times [0, 1]$ và $D^2 \times \{0, 1\}$, còn $C = S^1 \times \{0, 1\}$.
2. $q(1, 1) = (0, \sqrt2)$ và $q(3, 4) = \frac15(-7, 24)$. Độ dài của $q(s, t)$ là $\sqrt{s^2 + t^2}$, giống như trước.
3. Ảnh là đường thẳng $b = 0$. Ánh xạ $q^{-1}$ biến đường thẳng này thành một đường cong rẽ theo một góc vuông. Nếu $q^{-1}$ trơn tại $\mathbf{0}$ thì $a \mapsto q^{-1}(a, 0)$ có một đạo hàm duy nhất tại $a = 0$. Nhưng hai đạo hàm một phía là $(0, -1)$ và $(1, 0)$.
4. Hàm $u$ bằng không khi $s = 0$ với mọi $t$, nên $\partial u/\partial t = 0$ tại $(y, 0, 0)$. Tương tự, $\partial v/\partial s = 0$, vì $v = 0$ khi $t = 0$.
:::

::: answer chk:tubn-ehresmann
1. Bước nâng các trường. Nếu $x$ là một điểm tới hạn của $p|_{\partial E}$ thì có một $\partial_i$ mà không có vectơ nào tiếp xúc với $\partial E$ tại $x$ nằm trên nó. Một trường không tiếp xúc với $\partial E$ có các đường dòng đi ra khỏi $E$.
2. Không. Mặt cầu đơn liên, nên một ánh xạ $f \colon S^2 \to \mathbb{R}/\mathbb{Z}$ có một phép nâng $\tilde{f} \colon S^2 \to \mathbb{R}$ (@cor:covr-simply-connected-lift). Phép nâng này có một cực đại, và tại đó $d\tilde{f} = 0$, nên $df = 0$.
3. Mọi thớ vi phôi với nhau, nên mỗi thớ có một điểm, và $p$ là song ánh. Vì hai số chiều bằng nhau, mỗi $dp$ là một đẳng cấu, và ánh xạ ngược của $p$ là trơn.
:::

::: answer chk:tubn-computing
1. Cho tâm là $\mathbf{0}$. Với $x, y$ trên mặt cầu, $|y - x|^2 = 2r^2 - 2\langle x, y \rangle$. Phần pháp của $y - x$ có độ dài $|\langle y - x, x/r \rangle| = (r^2 - \langle x, y \rangle)/r$. Vậy $\varrho(x, y) = r$ với mọi cặp, và tầm với là $r$.
2. Tầm với là $\frac12$. Độ cong cho $1$. Chỗ thắt ngắn nhất là khe giữa hai đường tròn, có độ dài $1$.
3. Tầm với không vượt quá $0.7$. Không có cận dưới nào: giữa hai điểm mẫu, đường cong có thể có một chỗ cong gắt hoặc đến gần chính nó.
4. Độ cong. Giá trị lớn nhất của độ cong là $a/b^2$, tại hai đầu của trục dài, và $1/\kappa = b^2/a < b$. Trục ngắn cho $\beta/2 = b$.
:::

## Bài tập

::: solution exr:tubn-circle-tube
Cho tâm của $S$ là $\mathbf{0}$. Với $z \in S$ đặt $n = z/r$, và cho $\mathbf{e}$ là một vectơ đơn vị vuông góc với $P$.

1. Các vectơ pháp tuyến tại $z$ là $an$ với $a \in \mathbb{R}$, và $E(z, an) = (r + a)n$. Khi $|a| < r$, số $r + a$ là dương, nên điểm $y = (r + a)n$ xác định $n = y/|y|$ và $a = |y| - r$. Nếu $c > r$ thì vectơ $-rn$ được phép tại mỗi $z$, và mọi vectơ này đều được biến thành $\mathbf{0}$. Vậy $E$ là đơn ánh khi và chỉ khi $c \leq r$. Với $c = r$, ảnh là $\{ y \in P : 0 < |y| < 2r \}$, tức là một đĩa bỏ đi tâm của nó.
2. Các vectơ pháp tuyến là $an + b\mathbf{e}$, và $E(z, an + b\mathbf{e}) = (r + a)n + b\mathbf{e}$. Nếu $a^2 + b^2 < r^2$ thì $r + a > 0$, và điểm xác định $n$, $a$ và $b$ như trên. Khi $c > r$, điểm $\mathbf{0}$ lại có nhiều nghịch ảnh. Vậy số $c$ lớn nhất cũng là $r$. Ảnh là tập các điểm có khoảng cách đến $S$ nhỏ hơn $r$. Đây là một xuyến đặc mở có lỗ đã khép lại: nó không gặp trục $\mathbb{R}\mathbf{e}$, và chỉ có điểm $\mathbf{0}$ của trục là một điểm giới hạn của nó.
3. Trong $P$, đó là tâm và các điểm với $|y| \geq 2r$. Trong $\mathbb{R}^3$, đó là mọi điểm có khoảng cách đến $S$ ít nhất là $r$.
:::

::: solution exr:tubn-pullback-normal
1. Gọi $k$ là đối chiều của $Z$. Theo @thm:trnv-preimage-boundary, $S$ là một đa tạp con có đối chiều $k$, và $T_zS$ là nghịch ảnh của $T_{f(z)}Z$ qua $df_z$. Với $v \in \nu_S$ tại $z$, gọi $b_z(v)$ là phần pháp của $df_z(v)$ trong $T_{f(z)}N$, đối với $T_{f(z)}Z$. Nếu $b_z(v) = \mathbf{0}$ thì $df_z(v) \in T_{f(z)}Z$, nên $v \in T_zS$. Vì $v$ pháp tuyến với $S$ nên $v$ bằng $\mathbf{0}$. Cả hai không gian pháp có số chiều $k$, nên $b_z$ là một đẳng cấu. Ánh xạ $(z, v) \mapsto (z, b_z(v))$ trơn, nên nó là một đẳng cấu từ $\nu_S$ đến phân thớ kéo lùi của $\nu_Z$ (@lem:vbd-fibrewise-iso).
2. Lấy $Z = \{c\}$. Phân thớ $\nu_Z$ là không gian vectơ $T_cN$ trên một điểm, và phân thớ kéo lùi của nó là $S \times T_cN$.
3. Mặt phẳng tiếp xúc của $S^2$ tại $z \in C$ là không gian vuông góc với $z$. Vi phân của $g|_{S^2}$ tại $z$ là tích vô hướng với $\operatorname{grad} g(z)$ trên mặt phẳng này. Vi phân này khác $0$, vì $\operatorname{grad} g(z)$ không phải là một bội của $z$. Vậy ở gần $C$, đường cong là một tập mức chính quy của $g|_{S^2}$, và phần 2 áp dụng được. Với mỗi đường cong đóng trong $S^2$, khẳng định là @prop:mint-one-sided, vì $S^2$ định hướng được: đường cong là đường cong hai phía, và một phân thớ đường có một lát cắt không có không điểm là tầm thường.
:::

::: solution exr:tubn-klein-annulus
Các ánh xạ của @ex:tubn-klein-curves sinh ra nhóm gồm các ánh xạ
$$ g(x, y) = (x + k, \ (-1)^k y + l) , \qquad k, l \in \mathbb{Z} , $$ {#eq:tubn-klein-group}
và $\mathbb{R}^2 \to K$ là một phép phủ. Cho $\gamma \colon \mathbb{R} \to K$ là một tham số hóa của $C$ có chu kỳ $1$, là đơn ánh trên $[0, 1)$ và có $\gamma'(t) \neq \mathbf{0}$, và giả sử $\gamma(0) \notin A$. Có thể chọn như vậy, vì $C \cap A$ hữu hạn. Cho $\tilde{\gamma} = (x(t), y(t))$ là một phép nâng. Khi đó $\tilde{\gamma}(t + 1) = g(\tilde{\gamma}(t))$ với mọi $t$, với cùng một ánh xạ $g$ của nhóm.

*Dải.* Cho $J$ là phép quay của $\mathbb{R}^2$ theo một góc vuông, và đặt $n(t) = J\tilde{\gamma}'(t)$. Đây là một vectơ pháp tuyến của đường cong đã nâng. Phần tuyến tính của $g$ là ma trận $G = \operatorname{diag}(1, (-1)^k)$, và $JG = (-1)^kGJ$. Vậy $n(t + 1) = JG\tilde{\gamma}'(t) = (-1)^k G n(t)$. Nếu $k$ chẵn thì $n$ cho một trường pháp tuyến của $C$ không có không điểm, và dải là một hình vành khăn. Nếu $k$ lẻ thì mỗi trường pháp tuyến của $C$ có dạng $\mu(t)n(t)$ với $\mu(t + 1) = -\mu(t)$. Vậy $\mu$ có một không điểm, phân thớ pháp không tầm thường, và dải là một dải Möbius.

*Các giao điểm.* Các điểm chung của $C$ và $A$ ứng với các $t \in (0, 1)$ có $x(t) \in \mathbb{Z}$. Tại các $t$ này ta có $x'(t) \neq 0$, vì hai đường cong hoành với nhau. Vậy phần nguyên của $x(t)$ thay đổi $1$ hoặc $-1$ tại đó, và không thay đổi ở nơi nào khác. Từ $t = 0$ đến $t = 1$, nó thay đổi tất cả là $k$. Vậy số các điểm chung có cùng tính chẵn lẻ với $k$.

*Bốn đường cong.* Ảnh của $y = 0$ và $y = \frac12$ gặp $A$ một lần, và các dải của chúng là các dải Möbius. Ảnh của $y = \frac14$ gặp $A$ hai lần, tại $(0, \frac14)$ và tại ảnh của $(1, \frac14)$, tức là $(0, -\frac14)$. Dải của nó là một hình vành khăn. Đường cong thứ tư chính là $A$. Nó không hoành với $A$, nhưng nó là giới hạn của các đường cong $x = s$ khi $s \to 0$. Các đường cong này không gặp $A$, nên các dải của chúng là các hình vành khăn, và dải của $A$ cũng vậy theo @prop:tubn-framed, với $g = x$.
:::

::: solution exr:tubn-move-point
1. Đoạn thẳng từ $p$ đến $q$ là một tập con compact của tập lồi $B$. Cho $\lambda \colon \mathbb{R}^n \to [0, 1]$ là một hàm trơn có giá compact nằm trong $B$ và $\lambda = 1$ trên đoạn này. Theo @lem:tubn-time-flow, dòng của trường $V(y) = \lambda(y)(q - p)$ là một phép đẳng luân của không gian bao quanh với giá nằm trong $B$. Đường cong $p + t(q - p)$ là nghiệm của phương trình khi $0 \leq t \leq 1$, nên $\Phi_1(p) = q$.
2. Theo định lý giá trị trung bình, $|\lambda(y) - \lambda(y')| \cdot |q - p| \leq c|y - y'|$. Vậy $|\Phi_t(y) - \Phi_t(y')| \geq (1 - c)|y - y'|$, và $\Phi_t$ là đơn ánh. Tương tự, $|d\Phi_t(w)| \geq (1 - c)|w|$, nên vi phân khả nghịch, và ảnh của $\Phi_t$ là mở. Ảnh này cũng đóng, vì $\Phi_t$ là ánh xạ đồng nhất ở ngoài một tập compact. Vậy $\Phi_t$ là toàn ánh lên $\mathbb{R}^n$, và nó là một vi phôi theo định lý hàm ngược. Ngoài ra $\Phi_0 = \mathrm{id}$, vì $h(0) = 0$, và $\Phi_1(p) = p + (q - p) = q$.
3. Đặt $d = |q - p| < R$, và chọn $c$ với $d/R < c < 1$. Khi đó $c/d > 1/R$. Vậy có một hàm trơn $\beta$ trên $\mathbb{R}$ nhận giá trị trong $[0, c/d]$, có giá compact nằm trong $(0, R)$ và có tích phân bằng $1$. Đặt $\lambda(y) = 1 - \int_0^{|y - p|} \beta(s) \, ds$. Hàm này bằng $1$ ở gần $p$ và bằng $0$ ở gần biên của $B$ và ở ngoài $B$. Gradient của nó có độ dài $\beta(|y - p|) \leq c/d$.
:::

::: solution exr:tubn-double-mobius
1. Định nghĩa hai ánh xạ từ $X$ đến $K$ bởi
$$ i_1(x, v) = \bigl[ x, \tfrac{v}{4} \bigr] , \qquad i_2(x, v) = \bigl[ x, \tfrac12 - \tfrac{v}{4} \bigr] . $$ {#eq:tubn-double-klein}
Hai ánh xạ này được xác định tốt. Với ánh xạ thứ nhất, $(x + 1, -\frac v4)$ tương đương với $(x, \frac v4)$. Với ánh xạ thứ hai, $(x + 1, \frac12 + \frac v4)$ tương đương với $(x, -\frac12 - \frac v4)$ và với $(x, \frac12 - \frac v4)$. Mỗi điểm của $K$ có một đại diện với $-\frac14 \leq y < \frac34$, và các miền $|y| \leq \frac14$ và $\frac14 \leq y \leq \frac34$ lần lượt cho các ảnh của $i_1$ và $i_2$. Các ánh xạ $i_1$ và $i_2$ là các phép nhúng lên hai miền đóng có biên chung là ảnh của $y = \pm \frac14$. Với $v = 1$, cả hai ánh xạ cho $y = \frac14$. Với $v = -1$, chúng cho $y = -\frac14$ và $y = \frac34$, và hai giá trị này tương đương. Vậy $i_1 = i_2$ trên $\partial X$, và hai ánh xạ ghép lại thành một phép đồng phôi $D(X) \to K$. Lấy vành cổ $v = \pm(1 - s)$ của $X$. Trong bản đồ $y$ của $K$, vành cổ hai phía ở gần $y = \frac14$ là $y = \frac14 + \frac s4$, và ở gần $y = -\frac14$ là $y = -\frac14 - \frac s4$. Vậy phép đồng phôi này là một vi phôi. Các lõi là ảnh của $y = 0$ và $y = \frac12$. Mối nối là ảnh của $y = \frac14$, một đường cong đóng có độ dài $2$.
2. Gọi $W$ là dải Möbius bỏ đi một đĩa mở. Đặc trưng Euler của nó là $0 - 1 = -1$, còn đặc trưng Euler của một đường tròn là $0$. Theo @thm:exc-mayer-vietoris, $\chi(D(W)) = 2 \cdot (-1) - 0 = -2$. Mặt $D(W)$ compact, liên thông và không có biên, và nó chứa một dải Möbius. Mặt này không định hướng được, và theo @cor:cw-distinct-surfaces nó đồng phôi với mặt $N_4$, tổng của bốn mặt phẳng xạ ảnh. Nó cũng là chai Klein của phần 1 bỏ đi hai đĩa, với hai đường tròn biên được dán vào nhau.
:::

::: solution exr:tubn-double-bounds
1. Cho $\chi \colon [0, 1) \to [0, 1]$ là một hàm trơn với $\chi(s) = 1$ khi $s \leq \frac13$ và $\chi(s) = 0$ khi $s \geq \frac23$. Đặt $b(\kappa(y, s)) = \chi(s)s + 1 - \chi(s)$, và $b = 1$ ở ngoài ảnh của $\partial X \times [0, \frac23]$. Ảnh này compact, nên nó đóng, và $b$ trơn. Hàm $b$ dương ở ngoài $\partial X$, và bằng $s$ khi $s \leq \frac13$.
2. Tập $X'$ đóng trong $X \times \mathbb{R}$ và bị chặn theo thừa số thứ hai, nên nó compact. Cho $(x, s) \in X'$. Nếu $x \notin \partial X$ thì $X \times \mathbb{R}$ là một đa tạp không có biên ở gần $(x, s)$. Ở đó hàm $f = b(x) - s^2$ có $0$ là một giá trị chính quy: tại một không điểm, $s^2 = b(x) > 0$, nên $\partial f/\partial s = -2s \neq 0$. Vậy $X' = \{ f \geq 0 \}$ là một đa tạp có biên $f = 0$ ở gần $(x, s)$. Nếu $x = y \in \partial X$ thì $s = 0$. Ở gần $(y, 0)$, tập $X'$ là $\{ (\kappa(y', \sigma), s) : \sigma \geq s^2 \}$. Điều kiện $\sigma \geq 0$ suy ra từ $\sigma \geq s^2$. Vậy $(y', s, \sigma - s^2)$ là các tọa độ trong $\partial X \times \mathbb{R} \times [0, \infty)$, và ở đó $X'$ là một đa tạp có biên $\sigma = s^2$.
3. Cho $g \colon [0, \frac13) \to [0, \frac13)$ là một hàm trơn với $g(t) = t^2$ ở gần $0$, $g(t) = t$ khi $t \geq \frac14$, và $g'(t) > 0$ khi $t > 0$. Chẳng hạn $g = \mu t^2 + (1 - \mu)t$ với một hàm trơn $\mu$ giảm từ $1$ đến $0$. Khi đó $g' = 2\mu t + (1 - \mu) + \mu'(t^2 - t)$, và không có số hạng nào âm. Viết một điểm của $D(X)$ ở gần mối nối là $(y, t)$ với $|t| < \frac13$ trong vành cổ hai phía @eq:tubn-bicollar với $t = -s$, để $t \geq 0$ là bản sao thứ nhất. Đặt
$$ \Theta(y, t) = \Bigl( \kappa(y, g(|t|)), \ \operatorname{sign}(t) \sqrt{g(|t|)} \Bigr) , $$ {#eq:tubn-double-boundary}
và $\Theta(x) = (x, \pm\sqrt{b(x)})$ tại các điểm khác, với dấu $+$ trên bản sao thứ nhất. Khi $|t| \geq \frac14$, hai quy tắc trùng nhau. Ánh xạ này là một song ánh lên tập $s^2 = b(x)$. Ở những nơi $b > 0$, nó là một vi phôi, vì hàm căn trơn và $g' > 0$. Ở gần mối nối, nó là $(y, t) \mapsto (\kappa(y, t^2), t)$, và $(y, s)$ là các tọa độ trên $\partial X'$ tại đó. Vậy $\Theta$ là một vi phôi.
4. Ta có $S^n = D(D^n)$ với $n \geq 1$, mặt xuyến là đa tạp nhân đôi của hình vành khăn, và chai Klein là đa tạp nhân đôi của dải Möbius (@exr:tubn-double-mobius).
:::

::: solution exr:tubn-hopf-boundary
*Chuẩn bị.* Cho $\kappa$ là một vành cổ của $\partial X$. Ở gần $\partial X$, trường có một thành phần theo $\partial/\partial s$, và thành phần này âm tại $s = 0$. Vì $\partial X$ compact, thành phần này âm khi $s \leq \varepsilon$, với một $\varepsilon > 0$ nào đó. Cho $\chi(s)$ bằng $1$ khi $s \leq \varepsilon/3$ và bằng $0$ khi $s \geq 2\varepsilon/3$. Ở đó, hãy thay $V$ bằng $(1 - \chi)V - \chi \, \partial/\partial s$. Thành phần theo $\partial/\partial s$ vẫn âm, nên không có không điểm mới, và các không điểm cũ giữ nguyên chỉ số. Vậy ta có thể giả sử rằng $V = -\partial/\partial s$ ở gần $\partial X$.

1. Không gian $D(X)$ là một đa tạp compact, và phép gấp cho thấy $X$ là một co rút của nó. Vậy đồng điều của $X$ là một hạng tử trực tiếp của đồng điều của $D(X)$, và mọi số Betti đều hữu hạn. Hai bản sao của $X$ là các co rút biến dạng của các lân cận mở mà ta có được từ vành cổ hai phía, và giao của hai bản sao là $\partial X$. Theo @thm:exc-mayer-vietoris, tổng đan dấu của các hạng là $\chi(\partial X) - 2\chi(X) + \chi(D(X)) = 0$.
2. Trong vành cổ hai phía @eq:tubn-bicollar, bản sao thứ nhất là $s \leq 0$, và ở đó $V$ là $+\partial/\partial s$ theo tọa độ của vành cổ hai phía. Trên bản sao thứ hai, lấy $-V$, và trường này cũng là $+\partial/\partial s$. Hai trường ghép lại thành một trường liên tục trên $D(X)$. Một không điểm $p$ của $V$ cho hai không điểm, với các chỉ số $\operatorname{ind}_p(V)$ và $\operatorname{ind}_p(-V) = (-1)^n \operatorname{ind}_p(V)$, vì ánh xạ xuyên tâm đối của $S^{n-1}$ có bậc $(-1)^n$. Theo @thm:oint-poincare-hopf và phần 1,
$$ (1 + (-1)^n) \sum_p \operatorname{ind}_p(V) = 2\chi(X) - \chi(\partial X) . $$ {#eq:tubn-hopf-double}
Với $n$ chẵn, đa tạp $\partial X$ có số chiều lẻ và không có biên. Vậy $\chi(\partial X) = 0$ theo @prop:pdual-odd-euler, và ta được khẳng định. (Nếu $\partial X = \emptyset$, hãy dùng chính @thm:oint-poincare-hopf.)
3. Cho $n$ lẻ. Đa tạp $X'$ của @exr:tubn-double-bounds có số chiều chẵn $n + 1$. Đặt $U(x, s) = (V(x), cs)$ với $c > 0$.

*Trường $U$ hướng ra ngoài.* Ta có $X' = \{ s^2 - b(x) \leq 0 \}$, nên ta phải chứng tỏ rằng đạo hàm của $s^2 - b$ theo hướng $U$ là dương ở những nơi $s^2 = b(x)$. Đạo hàm này là $2cs^2 - db(V) = 2c \, b(x) - db(V(x))$. Ở gần $\partial X$ ta có $db(V) = -1$, nên đạo hàm này ít nhất là $1$. Trên phần còn lại của $X$, hàm $b$ có một giá trị nhỏ nhất dương và $db(V)$ bị chặn, nên đạo hàm này dương khi $c$ lớn.

*Các không điểm.* Đó là các điểm $(p, 0)$ với $V(p) = \mathbf{0}$. Ta chứng tỏ rằng $\operatorname{ind}_{(p, 0)}(U) = \operatorname{ind}_p(V)$. Trong một bản đồ, cho $B' \subset \mathbb{R}^{n+1}$ là một quả cầu đóng quanh $(p, 0)$ không chứa không điểm nào khác, và đặt $B = B' \cap \mathbb{R}^n$. Như trong chứng minh của @lem:oint-index-diffeo, có một ánh xạ trơn $G$ ở gần $B$, gần $V$ tùy ý, có các không điểm $p_i$ trong $B$ đều không suy biến. Khi đó $\operatorname{ind}_p(V)$ là tổng các dấu của $\det dG_{p_i}$. Nếu $G$ đủ gần $V$ thì phép đồng luân từ $(V, cs)$ đến $(G, cs)$ không có không điểm trên $\partial B'$. Các không điểm của $(G, cs)$ trong $B'$ là các điểm $(p_i, 0)$, và định thức tại đó là $c \det dG_{p_i}$. Vậy @lem:oint-direction cho cùng một tổng.

*Kết thúc.* Theo phần 2 áp dụng cho $X'$, tổng các chỉ số là $\chi(X')$. Các ánh xạ $(x, s) \mapsto (x, (1 - t)s)$ ở lại trong $X'$ và co $X'$ về $X \times \{0\}$. Vậy $\chi(X') = \chi(X)$.

4. Trên $D^n$, trường $V(x) = x$ hướng ra ngoài, và không điểm duy nhất của nó có chỉ số $1 = \chi(D^n)$. Nếu $V$ hướng vào trong thì $-V$ hướng ra ngoài, và $\sum_p \operatorname{ind}_p(V) = (-1)^n \chi(X)$.
:::

::: solution exr:tubn-euler-sum
1. Gọi $M^\circ$ là $M$ bỏ đi đĩa mở. Đa tạp $M$ là hợp của $M^\circ$ và một đĩa đóng, và hai tập này gặp nhau tại $S^{n-1}$. Theo @thm:exc-mayer-vietoris, $\chi(M) = \chi(M^\circ) + 1 - \chi(S^{n-1})$, và điều tương tự đúng với $N$. Tổng $M \# N$ là hợp của $M^\circ$ và $N^\circ$, gặp nhau tại $S^{n-1}$. Vậy
$$ \chi(M \# N) = \chi(M^\circ) + \chi(N^\circ) - \chi(S^{n-1}) = \chi(M) + \chi(N) - 2 + \chi(S^{n-1}) . $$ {#eq:tubn-euler-sum}
Cuối cùng $\chi(S^{n-1}) + \chi(S^n) = 2$, vì một trong hai số là $2$ còn số kia là $0$.
2. Với $k$ bản sao của $\mathbb{R}P^2$ ta được $k - 2(k - 1) = 2 - k$. Với $k$ bản sao của $\mathbb{C}P^2$ ta được $3k - 2(k - 1) = k + 2$.
3. Trong số chiều $4$, tổng với $\mathbb{C}P^2$ làm $\chi$ tăng $1$, và tổng với $S^1 \times S^3$ làm $\chi$ giảm $2$, vì $\chi(S^1 \times S^3) = 0$. Bắt đầu với $S^4$, có $\chi = 2$. Với $j$ bản sao của $\mathbb{C}P^2$ và $l$ bản sao của $S^1 \times S^3$, ta được số $2 + j - 2l$. Với $m \geq 2$, lấy $l = 0$ và $j = m - 2$. Với $m < 2$, lấy $j \in \{0, 1\}$ với $j \equiv m$ theo modulo $2$, và $l = (2 + j - m)/2$.
:::

::: solution exr:tubn-collar-field
1. Phủ $X$ bằng các bản đồ $U_i$ với một phân hoạch đơn vị $(\psi_i)$ phụ thuộc phủ này. Trong một bản đồ vào một nửa không gian gặp $\partial X$, đặt $V_i = \partial/\partial x_n$, và trong các bản đồ khác, đặt $V_i = \mathbf{0}$. Đặt $V = \sum_i \psi_i V_i$. Tại một điểm của $\partial X$, trong mỗi bản đồ, một vectơ hướng vào trong khi và chỉ khi thành phần cuối của nó dương. Một tổ hợp lồi của các vectơ như thế cũng là một vectơ như thế. Vậy $V$ hướng vào trong dọc theo $\partial X$.
2. Cho $y \in \partial X$. Trong một bản đồ quanh $y$, mở rộng $V$ thành một trường trơn trên một tập con mở của $\mathbb{R}^n$. Theo @thm:vff-fundamental-flows, dòng $\theta_s(x)$ của nó được xác định và trơn với $x$ ở gần $y$ và $|s| < \varepsilon_y$. Nếu ta lấy $\varepsilon_y$ và lân cận đủ nhỏ thì thành phần cuối của $V$ dương tại mọi điểm $\theta_s(x)$. Vậy với $x \in \partial X$, tọa độ cuối của $\theta_s(x)$ dương khi $s > 0$ và âm khi $s < 0$. Nói riêng, $\theta_s(x) \in X$ khi $s \geq 0$. Các đường cong tích phân của $V$ trong $X$ có cùng điểm xuất phát thì trùng nhau, nên các ánh xạ địa phương khớp với nhau. Hữu hạn lân cận trong số đó phủ $\partial X$, và $\varepsilon$ là số nhỏ nhất trong các số $\varepsilon_y$ của chúng.
3. Vi phân của $\theta$ tại $(y, 0)$ là ánh xạ đồng nhất trên $T_y\partial X$, và nó biến $\partial/\partial s$ thành vectơ hướng vào trong $V(y)$. Vậy nó là một đẳng cấu. Theo định lý hàm ngược, ánh xạ đã mở rộng là một vi phôi giữa các lân cận của $(y, 0)$ và của $y$ trong $\mathbb{R}^n$. Theo phần 2, nó biến $s \geq 0$ vào $X$ và $s < 0$ ra ngoài. Vậy ở gần $(y, 0)$, ánh xạ $\theta \colon \partial X \times [0, \varepsilon) \to X$ là một vi phôi lên một tập con mở của $X$.

Giả sử không có $\varepsilon' > 0$ nào để $\theta$ là đơn ánh trên $\partial X \times [0, \varepsilon')$. Khi đó có các điểm $(y_j, s_j) \neq (y_j', s_j')$ có cùng một ảnh và với $s_j, s_j' \to 0$. Sau khi chọn một dãy con, $y_j \to y$ và $y_j' \to y'$. Khi qua giới hạn, $y = y'$. Vậy khi $j$ lớn, cả hai điểm nằm trong một lân cận của $(y, 0)$ mà $\theta$ là đơn ánh trên đó, mâu thuẫn. Vậy khi $\varepsilon'$ nhỏ, ánh xạ $\theta$ là một vi phôi địa phương đơn ánh trên $\partial X \times [0, \varepsilon')$, và $\kappa(y, s) = \theta_{\varepsilon's}(y)$ là một vành cổ.
:::

::: solution exr:tubn-proper-diffeo
1. Với $n = 0$ không có gì phải chứng minh. Với $n \geq 1$, theo @thm:tubn-ehresmann, $p$ là toàn ánh và là một phép phủ hữu hạn lá. Không gian $\mathbb{R}^n$ liên thông và đơn liên, nên với mỗi điểm $x$, ánh xạ đồng nhất của đáy có một phép nâng $\sigma \colon \mathbb{R}^n \to \mathbb{R}^n$ đi qua $x$ với $p \circ \sigma = \mathrm{id}$ (@cor:covr-simply-connected-lift). Khi đó $\sigma \circ p$ và $\mathrm{id}$ là hai phép nâng của $p$ trùng nhau tại $x$, nên chúng bằng nhau. Do đó $p$ là song ánh. Mỗi $dp$ là một đẳng cấu, nên $p$ là một vi phôi.
2. Giả sử $p \colon \mathbb{R}^n \to \mathbb{R}^m$ là một phép ngập riêng với $n > m \geq 1$. Thớ $F = p^{-1}(\mathbf{0})$ là một đa tạp compact không có biên có số chiều $n - m \geq 1$, và nó khác rỗng. Ánh xạ $H(x, t) = (1 - t)x$ co $F$ về một điểm trong $\mathbb{R}^n$, và ảnh của $F \times [0, 1]$ là compact. Vậy $p \circ H$ nhận các giá trị trong một hình lập phương $Q = (-R, R)^m$. Chứng minh của @thm:tubn-ehresmann áp dụng được cho hình lập phương này, vì đáy là một bản đồ duy nhất: lấy $\chi = 1$ trên $Q$. Vậy có một vi phôi $\Psi \colon F \times Q \to p^{-1}(Q)$ với $\Psi(x, \mathbf{0}) = x$. Cho $\operatorname{pr}$ là phép chiếu từ $F \times Q$ đến $F$. Các ánh xạ $\operatorname{pr} \circ \Psi^{-1} \circ H_t$ là một phép đồng luân từ ánh xạ đồng nhất của $F$ đến một ánh xạ hằng. Vậy $F$ co rút được. Theo @prop:mint-contractible, điều này không thể xảy ra với một đa tạp compact không có biên có số chiều dương.
3. Ánh xạ $(x, y) \mapsto (e^x \cos y, e^x \sin y)$ có định thức $e^{2x} \neq 0$, và $(0, 0)$ và $(0, 2\pi)$ có cùng một ảnh. Ánh xạ này không riêng.
:::

::: solution exr:tubn-two-discs
1. Nâng $\varphi$ thành một hàm trơn $g$ với $\varphi(e^{i\theta}) = e^{ig(\theta)}$. Khi đó $g' \neq 0$ ở mọi nơi, và $g(\theta + 2\pi) = g(\theta) + 2\pi d$ với một số nguyên $d$. Vì $g$ đơn điệu nên $d \neq 0$. Nếu $|d| \geq 2$ thì $g$ nhận giá trị $g(0) + 2\pi$ hoặc $g(0) - 2\pi$ tại một điểm của $(0, 2\pi)$, và $\varphi$ không phải là đơn ánh. Vậy $d = \pm 1$, và $g'$ có dấu của $d$. Đặt $g_t(\theta) = (1 - t)g(\theta) + t \, d\theta$. Đạo hàm của nó có dấu của $d$, và $g_t(\theta + 2\pi) = g_t(\theta) + 2\pi d$. Vậy $g_t$ là một song ánh từ mỗi khoảng có độ dài $2\pi$ lên một khoảng như thế, và nó cho một vi phôi $\varphi_t$ của $S^1$. Ta có $\varphi_0 = \varphi$, và $\varphi_1$ là $w \mapsto w$ hoặc $w \mapsto \bar{w}$.
2. Theo phần 1 và @prop:tubn-isotopic-gluing, ta có thể giả sử rằng ánh xạ dán là ánh xạ đồng nhất hoặc phép phản xạ. Phép phản xạ mở rộng được ra $D^2$. Vậy phần 2 của mệnh đề này, với $\alpha = \mathrm{id}$ và $\beta$ là phép phản xạ, nói rằng cả hai trường hợp cho cùng một đa tạp. Với ánh xạ đồng nhất, đa tạp đó là $D(D^2) = S^2$.
3. Gọi $\varphi_1$ là điểm cuối của phép đẳng luân trong phần 1. Nó mở rộng được thành một phép đẳng cự $L$ của $D^2$. Các ánh xạ $\varphi_t \circ \varphi_1^{-1}$ dẫn từ $\varphi \circ \varphi_1^{-1}$ đến ánh xạ đồng nhất. Như trong @eq:tubn-collar-twist, một vành cổ của $S^1$ trong $D^2$ cho một vi phôi $\Psi$ của $D^2$ là $\varphi \circ \varphi_1^{-1}$ trên $S^1$ và là ánh xạ đồng nhất ở phía trong. Khi đó $\Psi \circ L$ mở rộng $\varphi$.
:::

::: solution exr:tubn-one-form
1. Cố định $x_0 \in M$, và gọi $f(x)$ là lớp của $\int_{x_0}^x \alpha$ theo modulo $\mathbb{Z}$, dọc theo một đường đi bất kỳ. Hai đường đi khác nhau một đường cong đóng, nên $f$ được xác định tốt. Ở gần mỗi điểm, $\alpha = dg$ với một hàm trơn $g$, và $f$ là $g$ cộng với một hằng số. Vậy $f$ trơn và $f^*(dt) = \alpha$. Vì $\alpha$ không có không điểm nên $f$ là một phép ngập. Đa tạp $M$ compact, nên $f$ là một phân thớ theo @thm:tubn-ehresmann.
2. Nếu mọi tích phân đều bằng $0$ thì $\alpha = dg$ trên $M$ với một hàm $g$, và tại một điểm cực đại của $g$ dạng này sẽ bằng không. Vậy nhóm là $d\mathbb{Z}$ với $d \geq 1$.

*Trường hợp $d = 1$.* Chọn một mêtric trên $M$. Trường vectơ ứng với $\alpha$, chia cho $|\alpha|^2$, là một trường $V$ với $\alpha(V) = 1$. Dòng $\theta_s$ của nó tồn tại với mọi thời gian, và $f(\theta_s(x)) = f(x) + s$. Cho $x$ và $x'$ là hai điểm của cùng một thớ, và cho $\gamma$ là một đường đi trong $M$ từ $x$ đến $x'$. Số $\int_\gamma \alpha$ là một số nguyên $k$, vì $f(x) = f(x')$. Có một đường cong đóng có tích phân $-k$, và nếu thêm một đường đi đến $x'$ và quay lại thì nó bắt đầu tại $x'$. Hãy nối nó vào $\gamma$. Vậy ta có thể giả sử rằng $\int_\gamma \alpha = 0$. Gọi $a(t)$ là tích phân của $\alpha$ trên $\gamma$ từ $0$ đến $t$. Đường đi $t \mapsto \theta_{-a(t)}(\gamma(t))$ ở lại trong thớ, vì $f(\gamma(t)) = f(x) + a(t)$. Nó đi từ $x$ đến $x'$, vì $a(0) = a(1) = 0$. Vậy thớ liên thông.

*Trường hợp tổng quát.* Dạng $\alpha/d$ cho một ánh xạ $f_1$ có các thớ liên thông, và $f = m \circ f_1$ với $m(t) = d \cdot t$ trên $\mathbb{R}/\mathbb{Z}$. Mỗi điểm có $d$ nghịch ảnh qua $m$. Vậy một thớ của $f$ là hợp của $d$ thớ của $f_1$, và các thớ này đóng, rời nhau và liên thông.

3. Ở đây $f(x, y) = 2x + 4y$ theo modulo $1$. Một đường cong đóng thuộc lớp $(p, q)$ có tích phân $2p + 4q$, nên $d = 2$, và $f_1(x, y) = x + 2y$. Thớ của $f$ trên $c$ gồm hai đường cong đóng $x + 2y = \frac c2$ và $x + 2y = \frac{c + 1}{2}$ theo modulo $1$. Cả hai đều thẳng và đi theo hướng $(-2, 1)$.
:::

::: solution exr:tubn-homology-spheres
1. Với một đa tạp compact liên thông có định hướng, có số chiều $n$, các nhóm $H_0$ và $H_n$ là $\mathbb{Z}$. Với $0 < k < n$, @thm:pdual-closed cho $H_k \cong H^{n-k}$. Vậy theo @prop:tubn-sum-homology, $H_k(M \# N) \cong H_k(M) \oplus H_k(N)$ với $0 < k < n$. Tổng này bằng $0$ khi và chỉ khi cả hai hạng tử bằng $0$.
2. Gọi $M^\circ$ là $M$ bỏ đi đĩa mở. Nó là một co rút biến dạng của $M$ bỏ đi một điểm, nên $\pi_1(M^\circ) \cong \pi_1(M)$ theo @prop:trnv-complement, vì đối chiều của một điểm là $n \geq 3$. Điều tương tự đúng với $N$. Bằng vành cổ hai phía, hãy làm dày $M^\circ$ và $N^\circ$ trong $M \# N$ thành các tập mở. Giao của chúng là $S^{n-1} \times (-1, 1)$, đơn liên khi $n \geq 3$. Vậy @thm:svk-van-kampen cho tích tự do.
3. Gọi $P_k$ là tổng liên thông của $k$ bản sao của $P$. Theo phần 1 nó là một mặt cầu đồng điều, và theo phần 2 nhóm cơ bản của nó là tích tự do của $k$ bản sao của $G$. Một đồng cấu từ tích này đến $G$ là một bộ $k$ đồng cấu $G \to G$. Vậy số các đồng cấu này là $h^k$, trong đó $h$ là số các đồng cấu $G \to G$. Số $h$ hữu hạn, vì $G$ hữu hạn, và $h \geq 2$, vì ánh xạ đồng nhất và đồng cấu tầm thường khác nhau. Vậy các nhóm $\pi_1(P_k)$ với $k = 1, 2, 3, \dots$ đôi một không đẳng cấu với nhau, và không có hai đa tạp nào trong các đa tạp $P_k$ đồng phôi với nhau.
:::

::: solution exr:tubn-mapping-tori
1. Cho $I$ là một khoảng mở có độ dài không vượt quá $1$, và cho $U$ là ảnh của nó trong $\mathbb{R}/\mathbb{Z}$. Mỗi quỹ đạo trên $U$ có đúng một điểm trong $M \times I$. Vậy $M \times I \to p^{-1}(U)$ là một song ánh, trong đó $p([x, s]) = s$ theo modulo $1$, và nó là một phép đồng phôi, vì các ánh xạ của nhóm đều là phép đồng phôi. Với hai khoảng, phép chuyển từ cách mô tả này sang cách mô tả kia là $(x, s) \mapsto (f^k(x), s - k)$ trên mỗi phần của giao, và ánh xạ này trơn. Ba khoảng như thế phủ đường tròn, nên $T_f$ đếm được thứ hai. Hai điểm trên hai điểm khác nhau của đường tròn có các lân cận rời nhau, và hai điểm trên $U$ cũng vậy. Vậy $T_f$ là một đa tạp, và các ánh xạ $M \times I \to p^{-1}(U)$ cho thấy $p$ là một phân thớ có thớ $M$.
2. Cho $f_t$ là phép đẳng luân từ $f_0 = f$ đến $f_1 = g$, là hằng khi $t \leq 0$ và khi $t \geq 1$. Với $0 \leq s \leq 1$ đặt $\psi_s = g^{-1} \circ f_{2 - 3s}$. Đây là ánh xạ đồng nhất khi $s \leq \frac13$ và là $g^{-1} \circ f$ khi $s \geq \frac23$. Mở rộng họ này ra mọi $s \in \mathbb{R}$ bởi
$$ \psi_s = g^{-1} \circ \psi_{s-1} \circ f . $$ {#eq:tubn-equivariant}
Với $s = 1$, quy tắc cho $g^{-1} \circ f$, trùng với định nghĩa đầu tiên. Họ này là hằng ở gần mỗi số nguyên, nên nó trơn theo $(x, s)$. Đặt $\Psi(x, s) = (\psi_s(x), s)$ trên $M \times \mathbb{R}$. Đây là một song ánh có vi phân khả nghịch, nên nó là một vi phôi. Theo quy tắc này, $\psi_{s-1}(f(x)) = g(\psi_s(x))$. Vậy $\Psi$ biến cặp $(f(x), s - 1)$ thành $(g(\psi_s(x)), s - 1)$, và nó mang các quỹ đạo của $f$ đến các quỹ đạo của $g$. Nó cho một vi phôi $T_f \to T_g$.
3. Theo @exr:tubn-two-discs, ta chỉ cần xét ánh xạ đồng nhất và phép phản xạ. Ánh xạ đồng nhất cho mặt xuyến. Với phép phản xạ, viết $w = e^{2\pi iy}$. Các điểm $(y, s)$, $(y + 1, s)$ và $(-y, s - 1)$ được đồng nhất với nhau, và đây là chai Klein của @ex:tubn-klein-curves với $x = s$.
4. Đa tạp $E$ compact, vì $p$ riêng. Như trong chứng minh của @thm:tubn-ehresmann, có một trường $V$ trên $E$ với $dp(V) = \partial/\partial t$. Dòng của nó thỏa mãn $p(\theta_s(x)) = p(x) + s$. Đặt $F = p^{-1}(0)$. Mọi thớ vi phôi với nhau, nên $F \cong M$. Ánh xạ $f = \theta_1|_F$ là một vi phôi của $F$. Ánh xạ $F \times \mathbb{R} \to E$, $(x, s) \mapsto \theta_s(x)$, là toàn ánh, vì $e = \theta_s(\theta_{-s}(e))$ với $s$ thuộc lớp $p(e)$. Vi phân của nó là một đẳng cấu, vì $V$ không tiếp xúc với các thớ. Nếu $\theta_s(x) = \theta_{s'}(x')$ thì $s' = s - k$ với $k \in \mathbb{Z}$, và $x' = \theta_k(x) = f^k(x)$. Vậy nó cảm sinh một vi phôi $T_f \to E$.
:::

::: solution exr:tubn-rn-isotopic
1. Các ánh xạ $f - tf(\mathbf{0})$ là một phép đẳng luân đến một vi phôi giữ cố định $\mathbf{0}$, nên ta có thể giả sử $f(\mathbf{0}) = \mathbf{0}$. Với $0 < t \leq 1$ đặt $f_t(x) = \frac1t f(tx)$, một vi phôi của $\mathbb{R}^n$. Theo định lý cơ bản của giải tích, $f(x) = B(x)x$ với một ma trận trơn $B(x)$ và $B(\mathbf{0}) = df_{\mathbf{0}}$. Vậy $f_t(x) = B(tx)x$, trơn theo $(x, t)$ kể cả tại $t = 0$, và $f_0$ là ánh xạ tuyến tính $df_{\mathbf{0}}$. Định thức của nó dương. Theo @lem:tubn-gl có một đường đi trơn gồm các ma trận khả nghịch từ nó đến $I$. Hãy nối ba đoạn này bằng hàm bậc thang trơn $h$.
2. Nếu một phép đẳng luân có giá compact thì điểm cuối của nó là ánh xạ đồng nhất ở ngoài một tập compact. Nhưng phép tịnh tiến không có điểm bất động. Với quả cầu $B$, cho $\lambda$ là một hàm trơn có giá compact và bằng $1$ trên một quả cầu chứa $B$ và $B + \mathbf{e}_1$. Quả cầu lớn hơn này là tập lồi. Vậy dòng của trường $\lambda\mathbf{e}_1$ di chuyển $x \in B$ đến $x + t\mathbf{e}_1$ khi $0 \leq t \leq 1$.
3. Cho $\overline{B}$ là quả cầu đóng. Theo phần 1, có một phép đẳng luân $f_t$ từ ánh xạ đồng nhất đến $f$ qua các vi phôi. Hạn chế của nó trên $\overline{B}$ là một phép đẳng luân của các phép nhúng từ đa tạp compact $\overline{B}$ vào $\mathbb{R}^n$, từ phép bao hàm đến $f|_{\overline{B}}$. Theo @thm:tubn-isotopy-extension, có một phép đẳng luân $\Phi$ của không gian bao quanh có giá compact và $\Phi_1(x) = f(x)$ với mọi $x \in \overline{B}$.
:::

::: solution exr:tubn-tischler
*1 kéo theo 2.* Cho $f \colon M \to \mathbb{R}/\mathbb{Z}$ là một phép ngập và đặt $\alpha = f^*(dt)$. Dạng này đóng, vì $dt$ đóng, và nó không có không điểm, vì $df_x$ là toàn ánh với mỗi $x$.

*2 kéo theo 1.* Cho $\alpha$ là một dạng đóng không có không điểm. Đồng điều của đa tạp compact $M$ là hữu hạn sinh, như G5 đã nói trong @sec:pdual-consequences. Vậy $H_1(M)$ là tổng của một nhóm hữu hạn và một nhóm abel tự do có cơ sở $a_1, \dots, a_b$. Theo @thm:shom-hurewicz, mỗi $a_i$ là lớp của một đường cong đóng $c_i$, và ta có thể chọn đường cong này trơn. Theo @thm:drc-de-rham, có các $1$-dạng đóng $\beta_1, \dots, \beta_b$ với $\int_{c_i} \beta_j = 1$ khi $i = j$ và bằng $0$ khi $i \neq j$. Với các số thực $\varepsilon_j$, dạng
$$ \alpha' = \alpha + \sum_{j=1}^b \varepsilon_j \beta_j $$ {#eq:tubn-rational-form}
là đóng, và $\int_{c_i} \alpha' = \int_{c_i} \alpha + \varepsilon_i$. Chọn một mêtric. Vì $M$ compact, $|\alpha|$ có một giá trị nhỏ nhất dương, và các $|\beta_j|$ bị chặn. Vậy khi các $\varepsilon_j$ nhỏ, dạng $\alpha'$ không có không điểm. Các số hữu tỉ trù mật, nên ta có thể chọn các $\varepsilon_i$ nhỏ sao cho mọi số $\int_{c_i} \alpha'$ đều là số hữu tỉ.

Cho $q \geq 1$ là một mẫu số chung. Tích phân của dạng đóng $q\alpha'$ trên một đường cong đóng chỉ phụ thuộc vào lớp của đường cong trong $H_1(M)$, và nó là một đồng cấu. Đồng cấu này bằng $0$ trên các lớp có cấp hữu hạn và là một số nguyên trên mỗi $a_i$. Vậy mọi tích phân của $q\alpha'$ trên các đường cong đóng đều là số nguyên, và @exr:tubn-one-form cho một phân thớ $M \to \mathbb{R}/\mathbb{Z}$.
:::

::: solution exr:tubn-reach-curves
1. Chương trình trong `examples/G9/tubes` in ra các giá trị sau, ở đây được viết với sáu chữ số sau dấu chấm.

| đường cong | kết quả | $1/\kappa$ |
| --- | --- | --- |
| elip $(1, 1)$ | $1.000000$ | $1$ |
| elip $(2, 1)$ | $0.500004$ | $0.5$ |
| elip $(3, 1)$ | $0.333340$ | $0.333333$ |
| elip $(3, 2)$ | $1.333337$ | $1.333333$ |
| $r = 1 + 0.1 \cos 3t$ | $0.605001$ | $0.605$ |
| $r = 1 + 0.3 \cos 2t$ | $0.676001$ | $0.676$ |
| $r = 1 + 0.2 \cos 5t$ | $0.152405$ | $0.152381$ |
| nút $(2, 3)$ | $0.831642$ | $1.430293$ |
| nút $(2, 5)$ | $0.564406$ | $1.208041$ |
| nút $(3, 5)$ | $0.534271$ | $1.380513$ |

Với ba nút, một chỗ thắt quyết định tầm với: kết quả nhỏ hơn $1/\kappa$ nhiều, và chương trình nêu ra hai điểm ở xa nhau trên đường cong. Với đường tròn, cả hai số đều là $1$. Với sáu đường cong còn lại, độ cong quyết định, và cặp tốt nhất gồm hai điểm kề nhau.

2. Với một đường cong $r(t)$ trong tọa độ cực, $\kappa = |r^2 + 2r'^2 - rr''| / (r^2 + r'^2)^{3/2}$. Tại $t = 0$ ta có $r = 1 + a$, $r' = 0$ và $r'' = -ak^2$. Tại $t = \pi/k$ ta có $r = 1 - a$, $r' = 0$ và $r'' = ak^2$. Vậy các giá trị là
$$ \frac{1 + a + ak^2}{(1 + a)^2} \quad \text{và} \quad \frac{|1 - a - ak^2|}{(1 - a)^2} . $$ {#eq:tubn-flower-curvature}
Đường cong đối xứng qua các trục ứng với hai góc này. Vậy độ cong là một hàm chẵn của khoảng cách từ $t$ đến các tham số này, và đạo hàm của nó bằng $0$ tại đó. Với $(0.1, 3)$, các giá trị là $2/1.21$ và $0$. Giá trị lớn hơn cho $1/\kappa = 0.605$. Với $(0.3, 2)$, các giá trị là $2.5/1.69$ và $0.5/0.49$, nên $1/\kappa = 0.676$. Với $(0.2, 5)$, các giá trị là $6.2/1.44$ và $4.2/0.64$. Ở đây giá trị thứ hai lớn hơn, và $1/\kappa = 0.152381$: đường cong uốn mạnh nhất ở nơi nó lõm vào trong. Cả ba số đều khớp với bảng.

3. Các kết quả là $0.536708$ với $20$ điểm, $0.500370$ với $200$ điểm và $0.500004$ với $2000$ điểm. Theo @eq:tubn-ellipse-pair, sai số là $\frac34(1 - \cos\theta) \approx \frac38\theta^2$ với $\theta = 2\pi/m$ khi có $m$ điểm. Vậy khi số điểm lớn gấp mười lần, sai số nhỏ đi khoảng $100$ lần.
:::

::: solution exr:tubn-lean-flow
Theo tính duy nhất, nghiệm xuất phát từ điểm $\Phi(a, b, x)$ tại thời điểm $b$ chính là nghiệm đi qua $x$ tại thời điểm $a$. Vậy $\Phi(b, a, \cdot)$ và $\Phi(a, b, \cdot)$ là hai ánh xạ ngược của nhau.

```lean
import Mathlib.Analysis.ODE.ExistUnique

open scoped NNReal

example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {K : ℝ≥0}
    {V : ℝ → E → E} (hV : ∀ t, LipschitzWith K (V t)) {Φ : ℝ → ℝ → E → E}
    (start : ∀ a x, Φ a a x = x)
    (flow : ∀ a x t, HasDerivAt (fun s => Φ a s x) (V t (Φ a t x)) t) (t : ℝ) :
    Function.Bijective (Φ 0 t) := by
  have back : ∀ a b x, Φ b a (Φ a b x) = x := by
    intro a b x
    have h : (fun s => Φ b s (Φ a b x)) = fun s => Φ a s x :=
      ODE_solution_unique_univ (s := fun _ => Set.univ) (t₀ := b)
        (fun s => (hV s).lipschitzOnWith)
        (fun s => ⟨flow b (Φ a b x) s, Set.mem_univ _⟩)
        (fun s => ⟨flow a x s, Set.mem_univ _⟩)
        (start b (Φ a b x))
    have h' := congrFun h a
    simpa [start] using h'
  exact Function.bijective_iff_has_inverse.mpr ⟨Φ t 0, back 0 t, back t 0⟩
```

Chứng minh không cần giá compact. Giả thiết của nó là có một nghiệm với mọi thời gian, và hằng số Lipschitz cho tính duy nhất.
:::
