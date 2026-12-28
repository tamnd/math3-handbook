---
title: "Lời giải"
source: content/N15-several-complex-variables/06-levi-problem/solutions.md
source_hash: "e943531f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lvpb-opening
1. Hàm $\frac{1}{z - p}$. Hàm này chỉnh hình trên $\mathbb{C} \setminus \{ p \}$, và $p \notin \Omega$, nên đó là một hàm trên toàn bộ $\Omega$.
2. Dạng này bằng 0 ở nơi $\chi$ là hằng số: ở gần $p$ và ở ngoài giá của $\chi$. Giá của $\bar\partial\chi$ bao quanh $p$, nên cắt $\partial\Omega$. Nói chung, đó không phải là một tập con compact của $\Omega$.
:::

::: answer chk:lvpb-separate
1. Ở bước 3. Nếu không có cực điểm thì ta không biết $u(a)$. Vậy $F(a) = 1 - u(a)$ không nhất thiết bằng 1, và có thể bằng 0.
2. Ở vế phải có thừa số $\lvert \bar\partial\chi \rvert^2$, bằng 0 ở gần $a$. Trên giá $S$ của thừa số này, hàm $\lvert z - a \rvert^{-2n}$ bị chặn.
3. Bao $\hat K_\Omega$ là đĩa đơn vị đóng, và bao này chứa 0. Lấy $\Omega' = \mathbb{C} \setminus \{ 0 \}$ và $a = 0.1$. Các hàm $z$ và $1/z$ chỉ ra rằng bao của $K$ trong $\Omega'$ là $K$, nên bổ đề áp dụng được cho $a$.
:::

::: answer chk:lvpb-theorem
1. Giả sử có $V$ và $W$ như trong @def:dhol-domain, và lấy $C$ và $p \in V \cap \partial C$ từ @lem:dhol-boundary. Hàm $\frac{1}{z - p}$ không bị chặn trên $C$ ở gần $p$, nên không có thác triển lên $V$.
2. Câu trả lời là “không”. Đó là tập $\lvert w \rvert < e^{-v(z)}$ với $v = - \log(1 + \lvert z \rvert^2)$. Hàm $-v$ điều hòa dưới ngặt, nên $v$ không điều hòa dưới.
3. Theo @prop:plsh-narasimhan, có một lân cận $U$ của $p$ sao cho $\Omega \cap U$ song chỉnh hình với một tập lồi. Vậy $\Omega \cap U$ là một miền chỉnh hình. Theo @thm:lvpb-levi, toàn bộ $\Omega$ là một miền chỉnh hình, kể cả khi có những điểm biên khác là điểm yếu.
:::

::: answer chk:lvpb-consequences
1. Câu trả lời là “có”, theo phần 2 của @prop:dhol-operations. Kết quả này thuộc Chương 3, và ta không cần gì từ chương này.
2. Cho $U$ là một lân cận của $p$. Theo phần 2 của @cor:hart-isolated, mỗi hàm trong $\mathcal{O}(\Omega \cap U)$ thác triển được đến $p$, nên bị chặn ở gần $p$. Vậy giả thiết mới không đúng tại $p$. Kết luận này phù hợp với việc $\Omega$ không là miền chỉnh hình.
3. Với mỗi $k$, bao là đĩa $\{ (z, 0) : \lvert z \rvert \le 1 \}$. Trên $K$, hàm $w$ bằng 0 và $z$ có giá trị tuyệt đối bằng 1, nên bao là tập con của đĩa. Đĩa này là tập con của $\Omega_k$, và nguyên lý cực đại trên đĩa cho bao hàm thức còn lại. Bao không phụ thuộc vào $k$.
:::

::: answer chk:lvpb-runge
1. Câu trả lời là “có”, nhờ các hàm $z$ và $1/z$. Định lý nói rằng $f$ là giới hạn đều trên $K$ của các hàm chỉnh hình trên $\mathbb{C} \setminus \{ 0 \}$. Ở đây, các tổng riêng của chuỗi Taylor của $f$ tại 0 là những hàm như vậy.
2. Để có $\bar\partial(\chi f) = f \, \bar\partial\chi$, ta cần $\bar\partial f = 0$ trên giá của $\chi$, và giá này là một tập con compact của $U$ chứa $\{ p \le 0 \}$.
3. Câu trả lời là “có”. Theo @thm:hsev-taylor, các tổng riêng của chuỗi Taylor tại 0 hội tụ đều trên mỗi tập con compact của $\Omega_1$, và các tổng này là đa thức.
:::

::: answer chk:lvpb-cousin
1. Dạng $g$ có thừa số $1/z_n$. Nếu $\chi = 1$ chỉ trên $E_1$ thì $\bar\partial\chi / z_n$ không nhất thiết bị chặn hay trơn ở gần $E_1$. Nếu $\chi = 1$ ở gần $E_1$ thì $g = 0$ ở đó.
2. Đó là định lý Mittag-Leffler. Cho $a_j$ là các cực điểm, lập thành một tập không có điểm giới hạn, và $q_j$ là phần chính tại $a_j$. Lấy $U_j$ là $\mathbb{C}$ bỏ đi mọi cực điểm trừ $a_j$, và $m_j = q_j$ trên $U_j$.
3. Trọng là $\lvert (z, w) \rvert^{-6}$. Theo @lem:lvpb-jet, hàm và các đạo hàm cấp một của hàm phải bằng 0 tại gốc tọa độ, và @eq:lvpb-jet-sum chỉ ra rằng điều kiện này là đủ. Vậy tích phân chỉ hữu hạn với $zw$ và với $w^2$.
4. Dạng $g$ bằng 0 ở gần mỗi $a_j$, và chỉ có hữu hạn điểm $a_j$ thuộc tập compact đó. Ở ngoài các lân cận này, $e^{-\psi}$ liên tục.
:::

::: answer chk:lvpb-cousin-two
1. Hàm $\beta_i$ chỉ liên tục. Vậy $\bar\partial\beta_i$ là một phân bố và không nhất thiết là một dạng trơn, và ta không áp dụng được phần 2 của @thm:dbar-smooth.
2. Đối với cả hai mảnh, hàm $w - z - 1$ là một nghiệm. Số $n_h$ của hàm này tăng thêm 1 tại $\theta = \frac{2\pi}3$ và giảm đi 1 tại $\theta = \frac{4\pi}3$. Sau một vòng đầy đủ, số này trở lại giá trị ban đầu.
3. Một nghiệm là $f = z - \frac32$.
:::

::: answer chk:lvpb-limits
1. Trong đạo hàm cấp $j$, số hạng thứ $k$ không vượt quá $2^{jk} 2^{-k^2}$ với $\lvert z \rvert \le 1$. Tổng theo $k$ hội tụ, nên chuỗi đã lấy đạo hàm hội tụ đều.
2. Bước có $- \log d_{\Omega_k}$. Khoảng cách đến biên được định nghĩa bằng chuẩn của $\mathbb{C}^n$, và các miền phải là tập con của cùng một không gian $\mathbb{C}^n$.
3. Ở đây $q = 0$, và $h_1 = f/g_1$ ở nơi $g_1 \ne 0$. Định lý nói rằng: nếu $\int \lvert f/g_1 \rvert^2 e^{-\psi}$ hữu hạn thì $f/g_1$ thác triển chỉnh hình được qua các không điểm của $g_1$.
:::

::: solution exr:lvpb-five
1. Câu trả lời là “có”. Đó là giao của $B$ với nghịch ảnh của $\mathbb{C} \setminus \{ 0 \}$ qua $z$. Dùng các phần 1, 2 và 4 của @prop:dhol-operations.
2. Câu trả lời là “không”. Theo phần 2 của @cor:hart-isolated, mỗi hàm chỉnh hình đều thác triển được lên $B$.
3. Câu trả lời là “có”. Đó là nghịch ảnh của $\Delta$ qua $w e^{-z}$. Ta cũng có thể dùng @prop:plsh-hartogs-domain với $v = - \operatorname{Re} z$.
4. Câu trả lời là “không”. Theo phần 1 của @cor:hart-isolated, mỗi hàm chỉnh hình đều thác triển được lên hình cầu bán kính 2.
5. Câu trả lời là “không”. Đó là một miền Reinhardt đầy đủ, và ảnh của miền này qua lôgarit là $\{ s < 0 \text{ hoặc } t < 0 \}$. Tập này chứa $(2, -1)$ và $(-1, 2)$, nhưng không chứa trung điểm $(\frac12, \frac12)$. Dùng @thm:dhol-reinhardt.
:::

::: solution exr:lvpb-ball-point
Đặt $\ell(z) = \lvert a \rvert^{-2} \sum_j z_j \bar a_j$. Khi đó $\ell(a) = 1$, và $\lvert \ell \rvert \le 1/\lvert a \rvert$ trên $K$ theo bất đẳng thức Cauchy-Schwarz. Vậy $F = \ell^m$ có $\lvert F \rvert \le \lvert a \rvert^{-m}$ trên $K$, và ta lấy $m$ lớn.

Với $\lvert a \rvert = 2$ ta cần $2^{-m} \le 0.001$. Vì $2^{-9} \approx 0.00195$ và $2^{-10} \approx 0.00098$, bậc là $m = 10$.
:::

::: solution exr:lvpb-integer-poles
Đặt $U_n = \mathbb{C} \setminus \{ k \in \mathbb{Z} : k \ne n \}$ và $m_n = \frac{1}{z - n}$ trên $U_n$. Các tập này mở và phủ $\mathbb{C}$. Với $n \ne k$, tập $U_n \cap U_k$ không chứa số nguyên nào, nên $m_n - m_k$ chỉnh hình ở đó.

Một nghiệm là $\pi \cot \pi z = \pi \cos \pi z / \sin \pi z$. Các cực điểm của hàm này là các số nguyên, và ở gần $n$, thương này bằng $\frac{1}{z - n}$ cộng với một hàm chỉnh hình, vì $\sin \pi z = (-1)^n \pi (z - n) + \cdots$ và $\cos \pi z = (-1)^n + \cdots$ không có số hạng bậc nhất.

Hiệu của hai nghiệm chỉnh hình trên mỗi $U_n$, nên là hàm nguyên. Mọi nghiệm có dạng $\pi \cot \pi z + h$ với $h$ là hàm nguyên.
:::

::: solution exr:lvpb-plane-pairs
1. Câu trả lời là “có”, nhờ các tổng riêng của chuỗi Taylor tại 0.
2. Câu trả lời là “có”, nhờ các tổng riêng của chuỗi Laurent tại 0. Các tổng này chỉnh hình trên $\mathbb{C} \setminus \{ 0 \}$ và hội tụ đều trên các tập con compact của hình vành khăn.
3. Câu trả lời là “không”. Cho $f = \frac1z$ và $K = \{ \lvert z \rvert = \frac32 \}$. Với $F$ chỉnh hình trên $\{ \lvert z \rvert < 2 \}$, tích phân của $F$ trên $K$ bằng 0, nhưng tích phân của $f$ bằng $2\pi i$. Độ dài của $K$ là $3\pi$, nên $\max_K \lvert F - f \rvert \ge \frac23$.
:::

::: solution exr:lvpb-convex-hull
Các đa thức là những hàm trong $\mathcal{O}(\Omega)$, nên $\hat K_\Omega \subseteq \hat K$.

Gọi $L$ là bao lồi đóng của $K$. Tập này compact và là tập con của $\Omega$, và theo Mục 3.8 tập này lồi đa thức. Vậy $\hat K \subseteq \hat L = L \subset \Omega$. Cho $a \in \hat K$ và $f \in \mathcal{O}(\Omega)$. Theo định lý Oka-Weil, có các đa thức $P_j \to f$ đều trên $L$. Từ $\lvert P_j(a) \rvert \le \max_K \lvert P_j \rvert$, qua giới hạn ta được $\lvert f(a) \rvert \le \max_K \lvert f \rvert$. Vậy $a \in \hat K_\Omega$.
:::

::: solution exr:lvpb-two-functions
Các hàm $\phi_j$ trơn, vì mẫu số không có không điểm, và $\phi_1 f_1 + \phi_2 f_2 = 1$. Với mỗi hàm $u$, các hàm $a_1 = \phi_1 - u f_2$ và $a_2 = \phi_2 + u f_1$ thỏa mãn $a_1 f_1 + a_2 f_2 = 1$. Hai hàm này chỉnh hình nếu
$$ f_2 \, \bar\partial u = \bar\partial \phi_1 \qquad \text{và} \qquad f_1 \, \bar\partial u = - \bar\partial \phi_2 . $$

Đặt $\theta = \phi_2 \, \bar\partial\phi_1 - \phi_1 \, \bar\partial\phi_2$. Từ $\phi_1 f_1 + \phi_2 f_2 = 1$ ta được $f_1 \, \bar\partial\phi_1 + f_2 \, \bar\partial\phi_2 = 0$. Vậy
$$ f_2 \, \theta = \phi_2 f_2 \, \bar\partial\phi_1 + \phi_1 f_1 \, \bar\partial\phi_1 = \bar\partial\phi_1 , \qquad f_1 \, \theta = - \phi_2 f_2 \, \bar\partial\phi_2 - \phi_1 f_1 \, \bar\partial\phi_2 = - \bar\partial\phi_2 . $$

Phương trình thứ nhất cho $f_2 \, \bar\partial\theta = 0$ và phương trình thứ hai cho $f_1 \, \bar\partial\theta = 0$. Vì $f_1$ và $f_2$ không có không điểm chung nên $\bar\partial\theta = 0$. Theo phần 2 của @thm:dbar-smooth, có một hàm trơn $u$ với $\bar\partial u = \theta$.
:::

::: solution exr:lvpb-two-sets
Các hàm $f_1, \ldots, f_k, g_1, \ldots, g_l$ không có không điểm chung. Theo @exr:lvpb-more-functions, có $a_j, b_j \in \mathcal{O}(\Omega)$ với $\sum_j a_j f_j + \sum_j b_j g_j = 1$. Đặt $F = \sum_j a_j f_j$. Trên $Z$, mọi $f_j$ bằng 0, nên $F = 0$. Trên $Z'$, mọi $g_j$ bằng 0, nên $F = 1$.
:::

::: solution exr:lvpb-two-balls
Nếu một trong hai tập là rỗng thì tập còn lại lồi, và ta có ngay kết luận theo Mục 3.8. Hai tập lồi compact rời nhau được tách bởi một siêu phẳng thực. Vậy có một hàm tuyến tính phức $\ell$ và $c \in \mathbb{R}$ với $\operatorname{Re} \ell < c$ trên $K_1$ và $\operatorname{Re} \ell > c$ trên $K_2$. Các tập $L_j = \ell(K_j)$ lồi và compact, và chúng rời nhau.

*Tập phẳng.* Phần bù của $L = L_1 \cup L_2$ liên thông. Qua mỗi điểm ở ngoài $L_1$ có $\operatorname{Re} \zeta \le c$, có một đường thẳng không cắt $L_1$. Ta đi ra vô cùng dọc theo đường thẳng này, theo một hướng mà $\operatorname{Re} \zeta$ không tăng, và ta không gặp $L$. Ở phía bên kia cũng vậy, và ở ngoài một đĩa lớn thì mọi điểm nối được với nhau. Theo @cor:lvpb-runge-plane, $L$ lồi đa thức.

*Bao.* Đặt $K = K_1 \cup K_2$ và cho $a \in \hat K$. Với mỗi đa thức một biến $q$, hàm $q \circ \ell$ là một đa thức. Vậy $\ell(a) \in \hat L = L$, và ta có thể giả sử $\ell(a) \in L_1$. Giả sử $a \notin K_1$. Vì $K_1$ lồi đa thức, có một đa thức $P$ với $P(a) = 1$ và $\lvert P \rvert \le \frac14$ trên $K_1$, sau khi chia cho $P(a)$ và lấy lũy thừa. Đặt $M = \max_{K_2} \lvert P \rvert$.

Hàm bằng 1 ở gần $L_1$ và bằng 0 ở gần $L_2$ chỉnh hình ở gần $L$. Vậy theo @cor:lvpb-runge-plane, có một đa thức $q$ với $\lvert q - 1 \rvert \le \eta$ trên $L_1$ và $\lvert q \rvert \le \eta$ trên $L_2$, trong đó $\eta > 0$ nhỏ tùy ý. Với $F = P \cdot (q \circ \ell)$ ta có $\lvert F(a) \rvert \ge 1 - \eta$, nhưng $\lvert F \rvert \le \frac14 (1 + \eta)$ trên $K_1$ và $\lvert F \rvert \le M \eta$ trên $K_2$. Với $\eta$ nhỏ, điều này mâu thuẫn với $a \in \hat K$. Vậy $a \in K_1$.
:::

::: solution exr:lvpb-cousin-ball
Một phép đồng phôi từ $\Omega$ lên $\mathbb{R}^{2n}$ chuyển phủ và các hàm liên tục $g_{ij}$ sang $\mathbb{R}^{2n}$. Đối với hình cầu, ta có thể lấy $z \mapsto z/(1 - \lvert z \rvert)$. Một *nghiệm* trên $X \subseteq \mathbb{R}^{2n}$ là một họ các hàm liên tục $c_i \colon U_i \cap X \to \mathbb{C} \setminus \{ 0 \}$ với $c_i = g_{ij} c_j$.

1. Trên một hình hộp $Q \subseteq U_k$, lấy $c_i = g_{ik}$. Khi đó $c_i = g_{ij} \, g_{jk} = g_{ij} c_j$.
2. Cho siêu phẳng cắt $Q$ thành $Q'$ và $Q''$ với mặt chung $E$, và cho $c'$ và $c''$ là các nghiệm trên hai phần đó. Trên $U_i \cap E$, thương $c_i'/c_i''$ không phụ thuộc vào $i$, nên đó là một hàm liên tục chung $r \colon E \to \mathbb{C} \setminus \{ 0 \}$. Theo @lem:lvpb-log, $r = e^\gamma$ với $\gamma$ liên tục trên $E$. Gọi $\pi \colon Q'' \to E$ là phép chiếu vuông góc, và thay $c_i''$ bằng $c_i'' \, e^{\gamma \circ \pi}$. Đây vẫn là một nghiệm trên $Q''$, và trên $E$ nghiệm này trùng với $c'$. Hai nghiệm ghép lại thành một nghiệm trên $Q$, liên tục vì $Q'$ và $Q''$ đóng. Bây giờ cắt $[-m, m]^{2n}$ thành các hình lập phương nhỏ bằng nhau sao cho mỗi hình là tập con của một $U_k$. Điều này làm được theo bổ đề phủ Lebesgue. Ghép các hình lập phương thành hàng, các hàng thành lớp, và cứ như vậy, với một mặt chung trong mỗi bước.
3. Cho $c^m$ là một nghiệm trên $Q_m = [-m, m]^{2n}$. Trên $Q_m$, thương $c_i^m / c_i^{m+1}$ là một hàm liên tục chung $e^\gamma$ với $\gamma$ liên tục trên $Q_m$. Gọi $\pi \colon Q_{m+1} \to Q_m$ là ánh xạ đến điểm gần nhất, và ánh xạ này liên tục. Thay $c_i^{m+1}$ bằng $c_i^{m+1} e^{\gamma \circ \pi}$. Khi đó nghiệm này là một thác triển của $c^m$. Ta làm như vậy với $m = 1, 2, \ldots$ và được một nghiệm trên $\mathbb{R}^{2n}$.

Vậy bài toán giải được bằng các hàm liên tục, và @thm:lvpb-cousin-two cho ta một nghiệm chỉnh hình.
:::

::: solution exr:lvpb-logarithm
Cố định $a \in \Omega$ và $h_0$ với $e^{h_0} = f(a)$. Với $z \in \Omega$, cho $\gamma$ là một đường trong $\Omega$ từ $a$ đến $z$. Theo @lem:lvpb-log trên $[0, 1]$, có đúng một hàm liên tục $\beta$ với $e^\beta = f \circ \gamma$ và $\beta(0) = h_0$. Đặt $h(z) = \beta(1)$.

*Việc chọn đường.* Cho $\gamma_1$ là một đường thứ hai từ $a$ đến $z$. Theo giả thiết, đường cong kín gồm $\gamma$ và đường $\gamma_1$ đi ngược lại đồng luân với một đường cong hằng, và do đó $\gamma$ và $\gamma_1$ đồng luân với các đầu mút cố định. Cho $H \colon [0, 1]^2 \to \Omega$ là một phép đồng luân như vậy, trong đó $s$ là tham số của phép đồng luân và $t$ là tham số của các đường. Theo bổ đề, $f \circ H = e^B$ với một hàm liên tục $B$ và $B(0, 0) = h_0$. Với $t = 0$ và với $t = 1$, hàm $f \circ H$ không phụ thuộc vào $s$, nên $B(s, 0)$ và $B(s, 1)$ không đổi theo $s$. Vậy cả hai đường cho cùng một giá trị $h(z)$.

*Tính chỉnh hình.* Trên một hình cầu $B_0 \subseteq \Omega$ có tâm $z_0$, ta dùng một đường đến $z_0$ rồi một đoạn thẳng. Vậy trên $B_0$, hàm $h$ là lôgarit liên tục của $f$ có giá trị $h(z_0)$ tại $z_0$. Ở gần mỗi điểm, $f$ có một lôgarit chỉnh hình, và lôgarit này sai khác $h$ một hằng số. Vậy $h \in \mathcal{O}(\Omega)$ và $e^h = f$.

Ta đã không dùng giả thiết $\Omega$ giả lồi.
:::

::: solution exr:lvpb-arc
1. Trên $K_\alpha$ ta có $\lvert z \rvert = 1$, nên $\lvert \frac1z - P(z) \rvert = \lvert 1 - z P(z) \rvert$. Với mỗi $P$ có bậc không quá $m$, tích phân của $\lvert 1 - z P \rvert^2 w$ không vượt quá $\max_{K_\alpha} \lvert 1 - z P \rvert^2$. Vậy giá trị nhỏ nhất của tích phân không vượt quá $E_m(\alpha)^2$.
2. Chương trình `examples/N15/levi-problem` trực chuẩn hóa các hàm $z, z^2, \ldots, z^{m+1}$ đối với trọng và chiếu hàm 1. Chương trình dừng khi sai số lớn nhất vượt cận dưới không quá $0.1$ phần trăm. Chương trình cho bảng của @ex:lvpb-arc. Với $m = 10$ và $m = 20$, các giá trị trong bảng khớp với $(1 + \cos\frac\alpha2) (\sin\frac\alpha2)^{m+1}$ ở mọi chữ số được viết ra. Đây là một quan sát chứ không phải một chứng minh. Chẳng hạn, $\alpha = \frac\pi2$ và $m = 20$ cho $1.7071 \cdot 0.7071^{21} \approx 0.00118$.
:::

::: solution exr:lvpb-more-functions
1. Quy tắc của $\iota$ cho $\iota(e_j \wedge g) = f_j \, g - e_j \wedge \iota g$ với mỗi $j$. Vậy $\iota(\phi \wedge g) = \sum_j \phi_j f_j \, g - \phi \wedge \iota g = g$ nếu $\iota g = 0$. Với $p = 0$, ta luôn có $\iota g = 0$.
2. Với $q = n + 1$ chỉ có các dạng $g = 0$, và ta lấy $h = 0$. Giả sử khẳng định đúng với $q + 1$ và mọi $p$. Cho $g \in L_{p,q}$ với $\bar\partial g = 0$ và $\iota g = 0$. Phần tử $h_0 = \phi \wedge g$ của $L_{p+1,q}$ thỏa mãn $\iota h_0 = g$. Các hàm $\phi_j$ trơn, nên $\bar\partial h_0 = \sum_j e_j \wedge (\bar\partial\phi_j \wedge g)$ thuộc $L_{p+1,q+1}$. Các hàm $f_j$ chỉnh hình, nên $\bar\partial$ và $\iota$ giao hoán, và $\iota(\bar\partial h_0) = \bar\partial g = 0$. Theo giả thiết quy nạp, có $k \in L_{p+2,q+1}$ với $\bar\partial k = 0$ và $\iota k = \bar\partial h_0$. Áp dụng @cor:dbar-local cho từng hệ số, ta có $v \in L_{p+2,q}$ với $\bar\partial v = k$. Với $q + 1 > n$ ta có $k = 0$ và lấy $v = 0$. Đặt $h = h_0 - \iota v$. Vì $\iota \iota = 0$, ta được $\iota h = g$. Hơn nữa $\bar\partial h = \bar\partial h_0 - \iota k = 0$.
3. Cho $g = f$, một phần tử của $L_{0,0}$ với $\bar\partial f = 0$. Phần 2 cho $h = \sum_j h_j e_j$ với $h_j \in L^2_{\mathrm{loc}}(\Omega)$, $\bar\partial h_j = 0$ và $\sum_j f_j h_j = f$ hầu khắp nơi. Theo @lem:dbar-weyl, ta có thể lấy $h_j \in \mathcal{O}(\Omega)$. Khi đó đẳng thức đúng tại mọi điểm, vì cả hai vế liên tục.
:::

::: solution exr:lvpb-peak
1. Lấy $U$, $\Psi$, $B$ và $\tilde\rho$ từ @prop:plsh-narasimhan, và đặt $\zeta_0 = \Psi(p)$. Đặt $h(z) = 2 \sum_j \partial_j \tilde\rho(\zeta_0) \, (\Psi_j(z) - \zeta_{0,j})$. Phần thực của $h$ tại $\zeta = \Psi(z)$ là phần tuyến tính của $\tilde\rho$ tại $\zeta_0$. Vì $\tilde\rho$ lồi ngặt, $\tilde\rho(\zeta) > \tilde\rho(\zeta_0) + \operatorname{Re} h$ với $\zeta \ne \zeta_0$. Với $z \in \overline\Omega \cap U$ ta có $\tilde\rho(\Psi(z)) \le 0 = \tilde\rho(\zeta_0)$. Vậy $\operatorname{Re} h(z) < 0$ với $z \ne p$.
2. Cho $N$ là một lân cận của $\overline\Omega$. Theo phần 2 của @lem:plsh-strong, ở gần $\partial\Omega$ có một hàm đa điều hòa dưới ngặt $\rho$ là hàm xác định. Cho $W' \subset N$ là một lân cận compact của $\partial\Omega$ mà trên đó $\rho$ xác định, và tại mỗi điểm của $W'$, hàm $\rho$ dương khi và chỉ khi điểm đó ở ngoài $\overline\Omega$. Tập $\partial W' \setminus \Omega$ compact và không cắt $\partial\Omega$, nên trên tập này $\rho \ge 2\delta$ với một $\delta > 0$ nào đó. Gọi $\Omega'$ là hợp của $\Omega$ và tập các điểm trong của $W'$ có $\rho < \delta$. Tập này mở, chứa $\overline\Omega$ và là tập con của $N$. Một điểm biên $b$ của $\Omega'$ không thuộc $\overline\Omega$, nên là giới hạn của các điểm của $W'$ có $\rho < \delta$. Do đó $\rho(b) \le \delta$, và $b$ là một điểm trong của $W'$. Ở gần $b$, tập $\Omega'$ là $\{ \rho < \delta \}$. Theo phần 5 của @prop:plsh-operations, giao của tập này với một hình cầu nhỏ quanh $b$ giả lồi. Vậy $\Omega'$ giả lồi theo @cor:plsh-local.
3. Cho $\chi \in C^\infty_c(U)$ với $\chi = 1$ ở gần $p$, và gọi $S$ là giá của $\bar\partial\chi$. Trên tập compact $S \cap \overline\Omega$ ta có $\operatorname{Re} h < 0$. Vậy tập các điểm của $S$ có $\operatorname{Re} h \ge 0$ compact và không cắt $\overline\Omega$. Theo phần 2, có một tập giả lồi $\Omega' \supset \overline\Omega$ không cắt tập đó. Trên $\Omega'$, dạng $\bar\partial\chi / h$, được thác triển bằng 0, là trơn và đóng. Cho $u \in C^\infty(\Omega')$ với $\bar\partial u = \bar\partial\chi / h$, và đặt $M = \max_{\overline\Omega} \lvert u \rvert$. Hàm $G = \chi/h - u$ chỉnh hình ở gần mỗi điểm của $\overline\Omega \setminus \{ p \}$, và ở đó $\operatorname{Re} G \le M$, vì $\operatorname{Re} \frac1h < 0$ và $\chi \ge 0$.

Bây giờ đặt $c = M + 1$ và $H = \frac{1}{G - c}$. Trên $\overline\Omega \setminus \{ p \}$ ta có $\operatorname{Re}(G - c) \le -1$. Vậy $H$ chỉnh hình ở gần các điểm này, và $\operatorname{Re} H < 0$ ở đó. Ở gần $p$ ta có $\chi = 1$, nên $u$ chỉnh hình và $H = h / (1 - (u + c) h)$. Hàm này chỉnh hình ở gần $p$ với $H(p) = 0$. Vậy $F = e^H$ có $F(p) = 1$ và $\lvert F \rvert < 1$ trên $\overline\Omega \setminus \{ p \}$.
:::

::: solution exr:lvpb-converse-n
1. Cho $E_1$, $E_2$ và $\chi$ như trong chứng minh của @thm:lvpb-hyperplane, đặt $\pi(z) = z'$ trên $\{ z' \in \omega \}$, và cho $f$ là một dạng trơn, đóng kiểu $(0, q)$ trên $\omega$ với $0 \le q \le n - 2$. Dạng $g = \frac{1}{z_n} \bar\partial\chi \wedge \pi^* f$, được thác triển bằng 0, trơn và có kiểu $(0, q + 1)$ trên $\Omega$. Ở ngoài $E_1 \cup E_2$, dạng này là $\bar\partial(\chi \, \pi^* f / z_n)$, nên là dạng đóng. Vì $q + 1 \le n - 1$, có $u$ với $\bar\partial u = g$. Đặt $F = \chi \, \pi^* f - z_n u$. Khi đó $\bar\partial F = \bar\partial\chi \wedge \pi^* f - z_n g = 0$. Gọi $\iota(z') = (z', 0)$ là phép nhúng của $\omega$. Ở gần $E_1$ ta có $\chi = 1$, và $\iota^*(z_n u) = 0$. Vậy $\iota^* F = f$. Với $1 \le q \le n - 2$, có $v$ với $\bar\partial v = F$ trên $\Omega$, và khi đó $f = \iota^* \bar\partial v = \bar\partial(\iota^* v)$. Vậy $\omega$ thỏa mãn giả thiết với $n - 1$ thay cho $n$.
2. Giả thiết không thay đổi qua một phép đổi tọa độ affine. Vậy ta có thể lấy $L$ là trục $z_1$. Với $k = n, n - 1, \ldots, 1$, gọi $\omega_k \subseteq \mathbb{C}^k$ là tập mọi $(z_1, \ldots, z_k)$ có $(z_1, \ldots, z_k, 0, \ldots, 0) \in \Omega$. Theo phần 1, mỗi $\omega_k$ với $k \ge 2$ thỏa mãn giả thiết ứng với $k$, và nói riêng thỏa mãn (D). Theo @thm:lvpb-hyperplane, mỗi hàm chỉnh hình trên $\omega_{k-1}$ thác triển được lên $\omega_k$. Vậy ta đi từ $\omega_1 = \Omega \cap L$ đến $\omega_n = \Omega$ trong $n - 1$ bước.
3. Trong chứng minh của @prop:lvpb-converse, số chiều 2 chỉ được dùng để thác triển $\frac1z$ từ $\Omega \cap L$ lên $\Omega$. Phần 2 cho ta thác triển này với mọi $n$. Phần còn lại của chứng minh không thay đổi.
:::

::: solution exr:lvpb-cousin-domain
Đặt $\omega = \{ z : (z, 0) \in \Omega \}$ và cho $f \in \mathcal{O}(\omega)$. Đặt $U_1 = \{ (z, w) \in \Omega : z \in \omega \}$ và $U_2 = \{ (z, w) \in \Omega : w \ne 0 \}$. Các tập này mở và phủ $\Omega$. Đặt $m_1 = f(z)/w$ trên $U_1$ và $m_2 = 0$ trên $U_2$. Trên $U_1 \cap U_2$, hiệu $f(z)/w$ chỉnh hình. Theo giả thiết, có một hàm phân hình $m$ trên $\Omega$ với $m - f(z)/w = a_1 \in \mathcal{O}(U_1)$ và $m \in \mathcal{O}(U_2)$.

Đặt $F = w m$. Hàm này chỉnh hình trên $U_2$, và trên $U_1$ hàm này là $f(z) + w \, a_1(z, w)$. Vậy $F \in \mathcal{O}(\Omega)$ và $F(z, 0) = f(z)$. Do đó mỗi hàm chỉnh hình trên lát cắt thác triển được lên $\Omega$. Một phép đổi tọa độ affine chuyển các bài toán Cousin thứ nhất thành các bài toán Cousin thứ nhất, nên khẳng định này đúng với mỗi đường thẳng phức. Chứng minh của @prop:lvpb-converse chỉ dùng điều kiện (D) để có phép thác triển này.
:::

::: solution exr:lvpb-division
1. Đặt $N = \lvert g \rvert^2$. Với $w \in \mathbb{C}^n$, đặt $x_j = \partial g_j(w)$. Dạng Levi của $\log N$ là $N^{-2} \bigl( N \sum_j \lvert x_j \rvert^2 - \lvert \sum_j \bar g_j x_j \rvert^2 \bigr)$. Theo đồng nhất thức Lagrange, biểu thức trong ngoặc là $\lvert g_2 x_1 - g_1 x_2 \rvert^2 = \lvert \eta(w) \rvert^2$. Trong @exr:lvpb-two-functions, đặt $\phi_j = \bar g_j / N$. Trong $\phi_2 \, \bar\partial\phi_1 - \phi_1 \, \bar\partial\phi_2$, các số hạng có đạo hàm của $N$ triệt tiêu lẫn nhau, và còn lại $N^{-2} (\bar g_2 \, \bar\partial \bar g_1 - \bar g_1 \, \bar\partial \bar g_2) = \bar\eta / N^2$. Đây là $\theta$.
2. Đặt $\beta = \alpha - 1 > 0$. Trọng $\varphi = \psi + \beta \log N$ trơn và đa điều hòa dưới. Vế trái của @eq:dbar-h-condition đối với dạng $f \theta$ là $\lvert f \rvert^2 \lvert \eta(w) \rvert^2 N^{-4}$. Dạng Levi của $\varphi$ ít nhất bằng $\beta \lvert \eta(w) \rvert^2 N^{-2}$. Vậy điều kiện đúng với $H = \lvert f \rvert^2 N^{-2} / \beta$. Dạng $f\theta$ đóng. Theo @cor:dbar-degenerate, có $u$ với $\bar\partial u = f \theta$ và
$$ \int_\Omega \lvert u \rvert^2 N^{-\beta} e^{-\psi} \, d\lambda \le \frac1\beta \int_\Omega \lvert f \rvert^2 N^{-2 - \beta} e^{-\psi} \, d\lambda . $$
Theo phần 1 của @thm:dbar-smooth, $u$ trơn, sau khi thay đổi trên một tập có độ đo 0.
3. Các hàm $h_1 = f \phi_1 - u g_2$ và $h_2 = f \phi_2 + u g_1$ thỏa mãn $h_1 g_1 + h_2 g_2 = f$. Theo các phương trình của @exr:lvpb-two-functions, $\bar\partial h_1 = f g_2 \theta - g_2 f \theta = 0$, và tương tự $\bar\partial h_2 = 0$. Các vectơ $\bar g$ và $(-g_2, g_1)$ trực giao trong $\mathbb{C}^2$. Vậy $\lvert h \rvert^2 = \lvert f \rvert^2 N^{-1} + \lvert u \rvert^2 N$. Ta nhân với $N^{-\alpha} e^{-\psi}$ rồi lấy tích phân. Vì $N^{1 - \alpha} = N^{-\beta}$ và $N^{-1-\alpha} = N^{-2-\beta}$, ta được
$$ \int_\Omega \lvert h \rvert^2 N^{-\alpha} e^{-\psi} \, d\lambda \le \Bigl( 1 + \frac1\beta \Bigr) \int_\Omega \lvert f \rvert^2 N^{-\alpha - 1} e^{-\psi} \, d\lambda . $$
Ở đây $1 + \frac1\beta = \frac{\alpha}{\alpha - 1}$. Đó là cận @eq:lvpb-skoda với $q = 1$.
:::

::: solution exr:lvpb-three
Bài tập này do ta tự đặt ra. Theo phần 2 của @cor:hart-isolated, mỗi hàm trong $\mathcal{O}(\Omega)$ thác triển được lên $\mathbb{C}^3$, nên $\Omega$ không là miền chỉnh hình.

1. Tập $U_1 \cap U_2$ là một miền Reinhardt, và chứa những điểm có $z_3 = 0$. Vậy theo phần 2 của @thm:hart-laurent, chuỗi của $g_{12}$ chỉ có các số mũ với $\nu_3 \ge 0$. Tương tự, $g_{23}$ chỉ có các số mũ với $\nu_1 \ge 0$, và $g_{31}$ chỉ có các số mũ với $\nu_2 \ge 0$. Ký hiệu các hệ số là $c_\nu(g)$. Trên $U_1 \cap U_2 \cap U_3$, tổng của ba hàm bằng 0, nên theo phần 4 của định lý, $c_\nu(g_{12}) + c_\nu(g_{23}) + c_\nu(g_{31}) = 0$ với mọi $\nu$. Cho $\nu$ có $\nu_1 < 0$ và $\nu_2 < 0$. Khi đó hệ số thứ hai và hệ số thứ ba bằng 0, nên $c_\nu(g_{12}) = 0$. Lập luận này cũng dùng được cho $g_{23}$ và $g_{31}$.
2. Với một chuỗi Laurent $g$, gọi $g^j$ là tổng các số hạng của chuỗi có $\nu_j < 0$ và hai số mũ còn lại $\ge 0$, và gọi $g^0$ là tổng các số hạng có mọi số mũ $\ge 0$. Theo phần 1, ta có
$$ g_{12} = g_{12}^0 + g_{12}^1 + g_{12}^2 , \qquad g_{23} = g_{23}^0 + g_{23}^2 + g_{23}^3 , \qquad g_{31} = g_{31}^0 + g_{31}^3 + g_{31}^1 . $$
Tổng của ba hàm bằng 0, nên $g_{12}^1 = - g_{31}^1$, $g_{23}^2 = - g_{12}^2$, $g_{31}^3 = - g_{23}^3$ và $g_{12}^0 + g_{23}^0 + g_{31}^0 = 0$. Đặt
$$ a_1 = g_{12}^0 + g_{12}^1 , \qquad a_2 = g_{23}^2 , \qquad a_3 = - g_{23}^0 + g_{31}^3 . $$
Khi đó $a_1 - a_2 = g_{12}^0 + g_{12}^1 + g_{12}^2 = g_{12}$. Tiếp theo, $a_2 - a_3 = g_{23}^2 + g_{23}^0 + g_{23}^3 = g_{23}$, và $a_3 - a_1 = g_{31}^0 + g_{31}^3 + g_{31}^1 = g_{31}$.

*Sự hội tụ.* Xét $g_{12}^1$ trên một tập compact $K \subset U_1$. Có $\varepsilon, R > 0$ với $\lvert z_1 \rvert \ge \varepsilon$ và $\lvert z_2 \rvert, \lvert z_3 \rvert \le R$ trên $K$. Với $\nu_1 < 0$ và $\nu_2, \nu_3 \ge 0$, ta có $\lvert z^\nu \rvert \le \varepsilon^{\nu_1} R^{\nu_2 + \nu_3}$ trên $K$. Đây là giá trị của $\lvert z^\nu \rvert$ tại điểm $(\varepsilon, R, R)$ của $U_1 \cap U_2$, nơi chuỗi của $g_{12}$ hội tụ tuyệt đối. Vậy $g_{12}^1$ hội tụ chuẩn tắc trên $K$, và thuộc $\mathcal{O}(U_1)$. Các phần khác được xử lý tương tự, và các phần có chỉ số 0 hội tụ trên toàn bộ $\mathbb{C}^3$.

3. Cho $(V_k)$ là một phủ mở của $\Omega$ với các dữ kiện $m_k$. Tập $U_j$ là một miền chỉnh hình, vì đó là nghịch ảnh của $\mathbb{C} \setminus \{ 0 \}$ qua $z_j$. Vậy theo @thm:lvpb-cousin-one, có một hàm phân hình $\mu_j$ trên $U_j$ sao cho $\mu_j - m_k$ chỉnh hình trên $U_j \cap V_k$ với mọi $k$. Khi đó $g_{ij} = \mu_i - \mu_j$ chỉnh hình trên $U_i \cap U_j$, và ba hàm này thỏa mãn giả thiết của phần 1. Với $a_j$ lấy từ phần 2, các hàm $\mu_j - a_j$ trùng nhau trên các phần giao. Các hàm này ghép lại thành một nghiệm $m$, vì $U_1$, $U_2$ và $U_3$ phủ $\Omega$.

Bây giờ cho $f$ là một dạng trơn, đóng kiểu $(0, 1)$ trên $\Omega$. Theo phần 2 của @thm:dbar-smooth, có $u_j \in C^\infty(U_j)$ với $\bar\partial u_j = f$. Các hiệu $g_{ij} = u_i - u_j$ chỉnh hình. Các hàm $u_j - a_j$ trùng nhau trên các phần giao, và ghép lại thành một nghiệm trơn trên $\Omega$.
:::

::: solution exr:lvpb-lean
Cho $M$ là một cận của $\lvert z \rvert$ trên $K$ và đặt $C = \lvert M \rvert + \lvert a \rvert + 1$. Ta lấy $\varepsilon = \frac{1}{2C}$. Nếu trên $K$ khoảng cách từ $P$ đến $\frac{1}{z - a}$ nhỏ hơn $\varepsilon$ thì $\lvert 1 - (z - a) P(z) \rvert \le \frac12$ trên biên của $U$. Theo nguyên lý cực đại, bất đẳng thức này đúng tại $a$, nơi giá trị bằng 1.

```lean
import Mathlib.Analysis.Complex.AbsMax
import Mathlib.Analysis.Calculus.Deriv.Polynomial

open Polynomial

theorem pole_in_hole {K U : Set ℂ} (hK : IsCompact K) (hU : IsOpen U)
    (hb : Bornology.IsBounded U) (hUK : frontier U ⊆ K) {a : ℂ} (ha : a ∈ U) :
    ∃ ε > 0, ∀ P : ℂ[X], ∃ z ∈ K, ε ≤ ‖(z - a)⁻¹ - P.eval z‖ := by
  obtain ⟨M, hM⟩ := hK.isBounded.exists_norm_le
  have hMa : 0 < |M| + ‖a‖ + 1 := by positivity
  refine ⟨1 / (2 * (|M| + ‖a‖ + 1)), by positivity, fun P => ?_⟩
  by_contra hcon
  push Not at hcon
  have hd : Differentiable ℂ (fun z : ℂ => 1 - (z - a) * P.eval z) := by
    have := P.differentiable
    fun_prop
  have hbound : ∀ z ∈ frontier U, ‖1 - (z - a) * P.eval z‖ ≤ 1 / 2 := by
    intro z hz
    have hzK := hUK hz
    have hza : z - a ≠ 0 := by
      intro h
      rw [sub_eq_zero] at h
      rw [hU.frontier_eq] at hz
      exact hz.2 (h ▸ ha)
    have h1 : 1 - (z - a) * P.eval z = (z - a) * ((z - a)⁻¹ - P.eval z) := by
      field_simp
    have h2 : ‖z - a‖ ≤ |M| + ‖a‖ + 1 := by
      have := norm_sub_le z a
      have := hM z hzK
      have := le_abs_self M
      linarith
    rw [h1, norm_mul]
    calc ‖z - a‖ * ‖(z - a)⁻¹ - P.eval z‖
        ≤ (|M| + ‖a‖ + 1) * (1 / (2 * (|M| + ‖a‖ + 1))) :=
          mul_le_mul h2 (hcon z hzK).le (norm_nonneg _) hMa.le
      _ = 1 / 2 := by field_simp
  have h := Complex.norm_le_of_forall_mem_frontier_norm_le hb hd.diffContOnCl hbound
    (subset_closure ha)
  norm_num at h
```
:::
