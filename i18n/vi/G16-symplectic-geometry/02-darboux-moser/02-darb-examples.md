---
title: "Các ví dụ"
source: content/G16-symplectic-geometry/02-darboux-moser/02-darb-examples.md
source_hash: "382a6e87"
translator: agent
reviewed_by: ""
---

Với ta, hai đa tạp symplectic là như nhau khi một vi phôi đưa dạng này đến dạng kia. Ta đặt tên cho ánh xạ này, rồi tập hợp các ví dụ của cuốn sách. Phần việc chính của mục là dạng trên không gian xạ ảnh phức.

## Các ánh xạ giữ nguyên dạng

::: definition def:darb-symplectomorphism (Vi phôi symplectic) {lean="none: Mathlib has no symplectic manifolds"}
Cho $(M, \omega)$ và $(M', \omega')$ là các đa tạp symplectic. Một **vi phôi symplectic** từ $M$ đến $M'$ là một vi phôi $\varphi \colon M \to M'$ với $\varphi^*\omega' = \omega$. Một phép nhúng symplectic là một phép nhúng trơn $\varphi \colon M \to M'$ với $\varphi^*\omega' = \omega$. Các vi phôi symplectic từ $M$ đến $M$ tạo thành nhóm $\operatorname{Symp}(M, \omega)$.
:::

Một [[canonical-transformation|phép biến đổi chính tắc]] của C8 là một ánh xạ trơn $\Phi$ với $\Phi^*\omega' = \omega$ giữa các đa tạp có cùng số chiều (@def:cano-canonical-transformation). Nó là một vi phôi địa phương, nhưng nó không nhất thiết đơn ánh. Ánh xạ $z \mapsto z^2/(\sqrt2\,|z|)$ của $\mathbb{C} \setminus \{0\}$ giảm $|z|^2$ đi một nửa và nhân đôi góc. Trong tọa độ cực $\omega_0 = r\,dr \wedge d\theta = d(\frac12 r^2) \wedge d\theta$, nên ánh xạ này giữ nguyên $\omega_0$. Nhưng $z$ và $-z$ có cùng ảnh. Vậy nó là một phép biến đổi chính tắc và không phải là một vi phôi symplectic.

::: definition def:darb-symplectic-submanifold (Đa tạp con symplectic) {lean="none: Mathlib has no symplectic manifolds"}
Một **đa tạp con symplectic** của $(M, \omega)$ là một đa tạp con nhúng $Q$ sao cho hạn chế của $\omega$ trên $Q$ không suy biến. Nói cách khác, mỗi $T_xQ$ là một không gian con symplectic của $T_xM$ (@def:slin-subspaces).
:::

Hạn chế của $\omega$ trên $Q$ là đóng, nên bản thân $Q$ là một đa tạp symplectic.

## Bốn nguồn

1. Một tập con mở của $\mathbb{R}^{2n}$ với $\omega_0$.
2. Một mặt được định hướng với một dạng diện tích. Dạng này đóng vì không có $3$-dạng nào trên một mặt, và không suy biến vì nó khác $0$ ở mọi nơi.
3. Phân thớ đối tiếp xúc $T^*Q$ của một đa tạp $Q$ với $\omega = -d\lambda$, trong đó $\lambda$ là [[tautological-one-form|1-dạng chính tắc]] (@thm:dfm-symplectic-canonical). Mỗi vi phôi của $Q$ nâng lên thành một vi phôi symplectic của $T^*Q$ giữ nguyên $\lambda$ (@prop:cano-cotangent-lift).
4. Tích của $(M, \omega)$ và $(M', \omega')$. Cho $\pi_1$ và $\pi_2$ là các phép chiếu của $M \times M'$. Ta viết $\omega \oplus \omega'$ cho $\pi_1^*\omega + \pi_2^*\omega'$. Dạng này đóng. Trên $T_xM \oplus T_yM'$ nó là tổng trực tiếp của hai dạng không suy biến, nên nó không suy biến.

Cùng lập luận đó cho thấy $\omega \oplus -\omega'$ là symplectic. Dạng này có ích cho các ánh xạ. Cho $\varphi \colon M \to M'$ là trơn, và kéo lùi $\omega \oplus -\omega'$ bởi $x \mapsto (x, \varphi(x))$. Kết quả là $\omega - \varphi^*\omega'$. Vậy $\varphi$ giữ nguyên các dạng khi và chỉ khi $\omega \oplus -\omega'$ bằng không trên đồ thị của $\varphi$. Chương 4 dùng điều này để biến các câu hỏi về ánh xạ thành các câu hỏi về đa tạp con.

Xuyến $T^{2n} = \mathbb{R}^{2n}/\mathbb{Z}^{2n}$ mang dạng của $\mathbb{R}^{2n}$, vì các phép tịnh tiến giữ nguyên $\omega_0$. Nó cũng là tích của $n$ xuyến $T^2$.

## Không gian xạ ảnh

[[complex-projective-space|Không gian xạ ảnh]] $\mathbb{C}P^n$ là tập các đường thẳng phức qua $0$ trong $\mathbb{C}^{n+1}$. Ta viết $[z] = [z_1 : \dots : z_{n+1}]$ cho đường thẳng qua $z \ne 0$. Trước hết ta cần cấu trúc trơn. Với mỗi ma trận phức khả nghịch $A$ cỡ $n + 1$, cho $U_A$ là tập các đường thẳng $[z]$ mà $(Az)_{n+1} \ne 0$. Ánh xạ
$$ \varphi_A([z]) = \Bigl( \frac{(Az)_1}{(Az)_{n+1}}, \dots, \frac{(Az)_n}{(Az)_{n+1}} \Bigr) \in \mathbb{C}^n $$
là một song ánh từ $U_A$ đến $\mathbb{C}^n$. Các phép đổi bản đồ là các phân thức của các hàm tuyến tính, nên chúng trơn trên các tập mở. Các ma trận hoán vị cho hữu hạn bản đồ phủ $\mathbb{C}P^n$. Với hai điểm $[z]$ và $[w]$, có một hàm tuyến tính khác không tại $z$ và tại $w$, nên một bản đồ chứa cả hai điểm. Theo @thm:smf-chart-lemma, $\mathbb{C}P^n$ là một đa tạp trơn có số chiều $2n$. Với $A = I$ ta gọi $\varphi_I$ là bản đồ afin. Miền của nó là phần bù của siêu phẳng $z_{n+1} = 0$.

Cho $S^{2n+1}$ là mặt cầu đơn vị của $\mathbb{C}^{n+1}$, $\iota$ là phép bao hàm của nó, và $\pi \colon S^{2n+1} \to \mathbb{C}P^n$, $\pi(z) = [z]$. Trên $U_I$ ánh xạ $\pi$ có lát cắt trơn
$$ s(w) = \frac{(w, 1)}{\sqrt{1 + |w|^2}} , \quad w \in \mathbb{C}^n , $$ {#eq:darb-section}
viết trong bản đồ afin, và các bản đồ khác có các lát cắt cùng dạng. Mỗi điểm của mặt cầu có dạng $e^{it}s(w)$ với một trong các lát cắt này. Vì $\pi(e^{it}s(w)) = [s(w)]$, đạo hàm của $\pi$ là toàn ánh tại mỗi điểm. Vậy $\pi$ là một phép ngập lên $\mathbb{C}P^n$, và các thớ của nó là các đường tròn $\{ e^{it}z \}$. Hạt nhân của $d\pi_z$ là đường thẳng $\mathbb{R} \cdot iz$.

::: proposition prop:darb-fubini-study (Dạng Fubini-Study) {lean="none: Mathlib has no symplectic manifolds and no complex projective space as a manifold"}
Có đúng một $2$-dạng $\omega_{\mathrm{FS}}$ trên $\mathbb{C}P^n$ với $\pi^*\omega_{\mathrm{FS}} = \iota^*\omega_0$. Nó là một dạng symplectic, và mỗi ma trận unita cỡ $n + 1$ tác động lên $\mathbb{C}P^n$ như một vi phôi symplectic. Một đường thẳng phức trong $\mathbb{C}P^n$ có diện tích $\pi$ đối với $\omega_{\mathrm{FS}}$.
:::

::: proof
Cho $x = [z]$ với $|z| = 1$, và cho $a, b \in T_x\mathbb{C}P^n$. Chọn $v, w \in T_zS^{2n+1}$ với $d\pi_z(v) = a$ và $d\pi_z(w) = b$, và đặt $(\omega_{\mathrm{FS}})_x(a, b) = \omega_0(v, w)$. Điều kiện $\pi^*\omega_{\mathrm{FS}} = \iota^*\omega_0$ không để lại cách chọn nào khác, nên có nhiều nhất một dạng như thế.

*Nó được xác định tốt.* Một cách chọn khác của $v$ là $v + c\,iz$ với $c \in \mathbb{R}$. Ta có $\omega_0(iz, w) = \langle i \cdot iz, w \rangle = -\langle z, w \rangle = 0$, vì $w$ tiếp xúc với mặt cầu. Vậy giá trị không phụ thuộc vào $v$, và tương tự không phụ thuộc vào $w$. Một điểm khác nằm trên $x$ là $e^{it}z$. Phép nhân với $e^{it}$ giữ nguyên $\omega_0$ và mặt cầu, và $\pi(e^{it}z) = \pi(z)$. Vậy $e^{it}v$ và $e^{it}w$ là các cách chọn được phép ở đó, và chúng cho cùng một giá trị.

*Nó trơn và đóng.* Vì $\pi \circ s$ là ánh xạ đồng nhất trong bản đồ, $ds(a)$ và $ds(b)$ là các cách chọn được phép cho $v$ và $w$. Vậy $\omega_{\mathrm{FS}} = s^*\omega_0$ trong bản đồ. Dạng này trơn, và $d(s^*\omega_0) = s^*d\omega_0 = 0$ theo @thm:dfm-pullback-d.

*Nó không suy biến.* Cho $E_z$ là tập các $v \in \mathbb{C}^{n+1}$ với $\sum_k v_k\overline{z_k} = 0$. Đây là một không gian con phức có số chiều thực $2n$ trong $T_zS^{2n+1}$. Nó không chứa $iz$, nên $d\pi_z \colon E_z \to T_x\mathbb{C}P^n$ là một đẳng cấu. Nếu $v \in E_z$ khác $0$, thì $iv \in E_z$ và
$$ \omega_0(v, iv) = \langle iv, iv \rangle = |v|^2 > 0 . $$ {#eq:darb-fs-positive}

*Các ánh xạ unita.* Một ma trận unita $U$ biến mặt cầu thành chính nó, giữ nguyên $\omega_0$ theo @prop:slin-unitary, và biến các đường thẳng thành các đường thẳng. Vậy ánh xạ mà nó cảm sinh trên $\mathbb{C}P^n$ giữ nguyên $\omega_{\mathrm{FS}}$, theo tính duy nhất.

*Diện tích của một đường thẳng.* Một đường thẳng phức trong $\mathbb{C}P^n$ là ảnh của một không gian con phức có số chiều $2$. Một ánh xạ unita biến không gian con này thành tập mà ở đó chỉ $z_1$ và $z_{n+1}$ có thể khác không. Vậy ta có thể tính trong $\mathbb{C}P^1$, và @ex:darb-fs-chart cho diện tích $\pi$.
:::

Dạng $\omega_{\mathrm{FS}}$ là **dạng Fubini-Study**. Nó đến từ $\omega_0$ qua hai bước: hạn chế xuống một mặt cầu, rồi chia cho các đường tròn mà trên đó hạn chế bằng $0$. Đây là trường hợp đầu tiên của phép rút gọn trong Chương 6. Một số sách dùng một hệ số khác. Với hệ số của ta, mặt cầu đơn vị và đĩa đơn vị quy định thang đo.

::: example ex:darb-fs-chart (Bản đồ afin)
Trên $\mathbb{C}^{n+1}$ cho $\alpha = \frac12\sum_k (q_k\,dp_k - p_k\,dq_k)$, nên $d\alpha = \omega_0$. Với một hàm dương $f$, ánh xạ $w \mapsto f(w)(w, 1)$ kéo lùi $\alpha$ thành $f^2$ nhân với kéo lùi bởi $w \mapsto (w, 1)$, vì các số hạng có $df$ triệt tiêu nhau. Với $w_k = u_k + iv_k$ và $f = (1 + |w|^2)^{-1/2}$, theo @eq:darb-section ta được
$$ \omega_{\mathrm{FS}} = d\,\Bigl( \frac{\sum_k (u_k\,dv_k - v_k\,du_k)}{2(1 + |w|^2)} \Bigr) . $$ {#eq:darb-fs-chart}
Với $n = 1$ và tọa độ cực, dạng trong ngoặc là $\frac{r^2}{2(1 + r^2)}\,d\theta$. Vậy
$$ \omega_{\mathrm{FS}} = \frac{r\,dr \wedge d\theta}{(1 + r^2)^2} = \frac{du \wedge dv}{(1 + u^2 + v^2)^2} . $$
Đĩa $|w| < R$ có diện tích $\pi R^2/(1 + R^2)$. Bản đồ phủ $\mathbb{C}P^1$ trừ một điểm, nên tổng diện tích là giới hạn $\pi$. Đĩa đơn vị trong bản đồ chiếm một nửa của nó.
:::

Mệnh đề tiếp theo giải thích số $\pi$. Đó là diện tích của đĩa đơn vị.

::: proposition prop:darb-ball-in-cpn (Hình cầu trong không gian xạ ảnh) {lean="none: Mathlib has no symplectic manifolds and no complex projective space as a manifold"}
Cho $B^{2n}(1)$ là hình cầu đơn vị mở của $\mathbb{C}^n$ với $\omega_0$. Ánh xạ
$$ \Psi \colon B^{2n}(1) \to \mathbb{C}P^n , \quad \Psi(z) = \bigl[ z : \sqrt{1 - |z|^2} \bigr] , $$
là một phép nhúng symplectic đối với $\omega_{\mathrm{FS}}$. Ảnh của nó là phần bù của siêu phẳng $z_{n+1} = 0$.
:::

::: proof
Cho $F(z) = (z, \sqrt{1 - |z|^2})$. Đây là một ánh xạ trơn từ hình cầu mở đến $S^{2n+1}$, và $\Psi = \pi \circ F$. Vậy $\Psi^*\omega_{\mathrm{FS}} = F^*\iota^*\omega_0$. Tọa độ cuối của $F$ là số thực, nên phần ảo $p_{n+1}$ của nó bằng $0$ trên ảnh, và số hạng $dq_{n+1} \wedge dp_{n+1}$ kéo lùi thành $0$. Các số hạng khác cho $\omega_0$ trên hình cầu. Trong bản đồ afin, $\Psi$ là ánh xạ $z \mapsto w = z/\sqrt{1 - |z|^2}$. Nó có ánh xạ ngược trơn $w \mapsto w/\sqrt{1 + |w|^2}$, xác định trên toàn bộ $\mathbb{C}^n$. Vậy $\Psi$ là một vi phôi lên miền của bản đồ afin.
:::

@fig:darb-ball-cpn cho thấy trường hợp $n = 1$. Với $n$ lớn hơn, ánh xạ $F$ mở rộng liên tục lên hình cầu đóng, và $\Psi$ cũng vậy. Trên mặt cầu biên, nó là $z \mapsto [z : 0]$, gửi mỗi đường tròn $\{ e^{it}z \}$ tới một điểm của siêu phẳng. Vậy $\mathbb{C}P^n$ là một hình cầu đóng mà biên của nó bị co dọc theo các đường tròn này thành một bản sao của $\mathbb{C}P^{n-1}$. Nói riêng, thể tích của $\mathbb{C}P^n$ là thể tích của hình cầu đơn vị (@exr:darb-volume-cpn).

::: figure fig:darb-ball-cpn {fig=g16-darb-ball-cpn width=0.95}
Ánh xạ $\Psi$ với $n = 1$. Đĩa bán kính $1$ đi tới mặt cầu $\mathbb{C}P^1$, được vẽ với bán kính $\frac12$ và do đó với diện tích $\pi$. Đường tròn đi tới đường tròn, và các diện tích được giữ nguyên. Đường tròn biên của đĩa co lại thành một điểm $x_\infty$. Đĩa tô nền $|z|^2 < \frac12$ lấp đầy một nửa mặt cầu.
:::

## Các đa tạp con phức

Đẳng cấu $d\pi_z \colon E_z \to T_x\mathbb{C}P^n$ chuyển phép nhân với $i$ thành một ánh xạ $J_x$ của $T_x\mathbb{C}P^n$. Ánh xạ này không phụ thuộc vào cách chọn $z$ nằm trên $x$, vì phép nhân với $e^{it}$ giao hoán với $i$. Theo @eq:darb-fs-positive, $\omega_{\mathrm{FS}}(a, J_xa) > 0$ với mỗi $a \ne 0$. Bây giờ cho $Q \subset \mathbb{C}P^n$ là một đa tạp con nhúng sao cho $J_x(T_xQ) = T_xQ$ với mỗi $x \in Q$. Đó là một đa tạp con phức. Nếu $a \in T_xQ$ khác $0$, thì $J_xa \in T_xQ$ và $\omega_{\mathrm{FS}}(a, J_xa) \ne 0$. Vậy $Q$ là một đa tạp con symplectic.

Trong một bản đồ $\varphi_A$, ánh xạ $J_x$ lại là phép nhân với $i$. Lý do là các tọa độ của $\varphi_A \circ \pi$ là các phân thức của các hàm tuyến tính phức, mà đạo hàm của chúng là tuyến tính phức. Vậy tập không điểm của một đa thức phức trong bản đồ là một đa tạp con phức ở gần mỗi điểm mà đạo hàm phức của đa thức khác $0$.

::: example ex:darb-curves (Các đường cong trong mặt phẳng xạ ảnh)
Cho $d \ge 1$, và cho $Q$ là tập các điểm của $\mathbb{C}P^2$ với $z_1^d + z_2^d + z_3^d = 0$. Trong bản đồ afin, phương trình là $w_1^d + w_2^d + 1 = 0$. Với $d = 1$ đây là một đường thẳng. Với $d \ge 2$ các đạo hàm riêng $d \cdot w_1^{d-1}$ và $d \cdot w_2^{d-1}$ cùng bằng $0$ chỉ tại $w = 0$, và điểm này không nằm trên $Q$. Do tính đối xứng của phương trình, điều tương tự đúng trong hai bản đồ kia. Vậy $Q$ là một đa tạp con phức đóng có số chiều thực $2$, và $\omega_{\mathrm{FS}}$ là một dạng diện tích trên nó.
:::

::: check chk:darb-examples
1. Cho $\varphi \in \operatorname{Symp}(M, \omega)$ và $\chi \in \operatorname{Symp}(M', \omega')$. Chúng cho vi phôi symplectic nào của $M \times M'$?
2. Trong bản đồ afin của $\mathbb{C}P^1$, diện tích của hình vành khăn $1 < |w| < 2$ là bao nhiêu?
3. Ánh xạ $z \mapsto \bar z$ của $\mathbb{C}^{n+1}$ cảm sinh một ánh xạ của $\mathbb{C}P^n$. Kéo lùi của $\omega_{\mathrm{FS}}$ là gì?
:::
