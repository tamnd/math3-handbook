---
title: "Các tính chất toàn cục"
source: content/N15-several-complex-variables/08-analytic-sets/07-aset-global.md
source_hash: "886234c9"
translator: agent
reviewed_by: ""
---

Cho đến nay ta xét tại một điểm. Bây giờ cho $A$ là một tập giải tích trong một tập mở $\Omega \subseteq \mathbb{C}^n$. Tập $A$ là *bất khả quy* nếu nó khác rỗng và không phải là hợp của hai tập giải tích trong $\Omega$ đều khác $A$.

::: example ex:aset-ball (Hai thành phần trong một hình cầu nhỏ, một thành phần trong một hình cầu lớn)
Cho $A$ là đường cong $w^2 = z^2 + z^3$ trong $\mathbb{C}^2$. Các điểm của đường cong này là $z = t^2 - 1$, $w = t(t^2 - 1)$ với $t \in \mathbb{C}$. Các tham số $t = 1$ và $t = -1$ cho $0$, còn mỗi điểm khác có đúng một tham số $t = w/z$. Gọi $B_R$ là hình cầu $|z|^2 + |w|^2 < R^2$. Điểm có tham số $t$ thuộc $B_R$ khi và chỉ khi
$$ \varphi(t) = |t^2 - 1|^2 (1 + |t|^2) < R^2 . $$ {#eq:aset-ball}

*Với $R \le 1$, tập $A \cap B_R$ khả quy.* Trên trục ảo $t = is$, ta có $\varphi = (1 + s^2)^3 \ge 1$. Vậy trục này cắt tập $\varphi < R^2$ thành hai phần mở, một phần quanh $1$ và một phần quanh $-1$ (@fig:aset-components). Mỗi phần cho một mảnh của $A \cap B_R$. Hai mảnh chỉ gặp nhau tại $0$, và ở gần $0$ chúng là hai nhánh của @ex:wprp-split.

*Với $R > 1$, tập này bất khả quy.* Trên đoạn thẳng từ $-1$ đến $1$, ta có $\varphi(t) = (1 - t^2)(1 - t^4) \le 1$. Vậy $1$ và $-1$ thuộc cùng một thành phần liên thông của $\{\varphi < R^2\}$. Không có thành phần nào khác. Thật vậy, $\varphi$ có một cực tiểu trên mỗi thành phần, vì $\varphi \to \infty$ khi $t \to \infty$. Tại điểm cực tiểu này, $\partial \log \varphi/\partial t = 0$ hoặc $\varphi = 0$. Với $\varphi \ne 0$, phương trình thứ nhất là
$$ \frac{2t}{t^2 - 1} + \frac{\bar t}{1 + |t|^2} = 0 , \qquad \text{tức là} \qquad t \, (2 + 3|t|^2) = \bar t . $$
Lấy giá trị tuyệt đối, ta được $t = 0$. Nhưng $0$ thuộc thành phần chứa $1$ và $-1$. Bỏ đi điểm $0$, tập $A \cap B_R$ là ảnh của tập liên thông $\{\varphi < R^2\} \setminus \{1, -1\}$. Vậy phần này là một đa tạp con liên thông, và định lý tiếp theo cho thấy $A \cap B_R$ bất khả quy.
:::

::: figure fig:aset-components {fig=n15-aset-components width=1.0 panels=2}
Bên trái: các điểm thực của đường cong trong @ex:aset-ball và các mặt cầu với $R = 0.8$ (nét liền) và $R = 1.2$ (nét đứt). Bên phải: các tập $\varphi < R^2$ trong mặt phẳng $t$ ứng với hai bán kính đó. Tập nhỏ hơn có hai phần, còn tập lớn hơn chỉ có một phần.
:::

Ví dụ này cho thấy quy tắc chung: các thành phần là các bao đóng của các phần liên thông của $\operatorname{Reg} A$.

::: theorem thm:aset-global-components (Các thành phần bất khả quy) {lean="none: dựa trên thm:aset-parametrization"}
Cho $A$ là một tập giải tích trong $\Omega$. Gọi $M_l$ với $l \in \Lambda$ là các thành phần liên thông của $\operatorname{Reg} A$, và gọi $A_l$ là bao đóng của $M_l$ trong $\Omega$.

1. Mỗi $A_l$ là một tập giải tích bất khả quy trong $\Omega$ có số chiều thuần $\dim M_l$. Mỗi tập con compact của $\Omega$ chỉ cắt hữu hạn tập $A_l$, và $A = \bigcup_l A_l$.
2. Không tập $A_l$ nào là tập con của hợp các tập còn lại. Mỗi tập giải tích bất khả quy $B \subseteq A$ trong $\Omega$ là tập con của một $A_l$ nào đó.
:::

Các tập $A_l$ là các *thành phần bất khả quy* của $A$. Không có họ $\mathcal{F}$ nào khác gồm các tập giải tích bất khả quy có hợp là $A$, nếu trong họ đó không tập nào chứa một tập khác và mỗi tập compact chỉ cắt hữu hạn tập của họ. Theo phần 2, mỗi tập của $\mathcal{F}$ là tập con của một $A_l$ nào đó. Đoạn cuối của chứng minh phần 2 cũng cho thấy mỗi $A_l$ là tập con của một tập của $\mathcal{F}$. Vậy hai họ trùng nhau.

::: proof
*Các tập ở gần một điểm.* Cho $x \in A$, và cho $A^1, \dots, A^s$ là các thành phần của mầm $A_x$, với $U_0$, $P_i$ và $S_i$ như trong chứng minh của @thm:aset-dimension. Tập $S_i$ là một tập con liên thông của $\operatorname{Reg} A$, nên nó là tập con của $M_{l(i)}$ với đúng một chỉ số $l(i)$. Đặt $V = P_1 \cap \dots \cap P_s$. Ta chứng minh
$$ A_l \cap V = \bigcup_{i : \, l(i) = l} A^i \cap V \text{ với mỗi } l \in \Lambda . $$ {#eq:aset-local-global}
Tập $S_i$ trù mật trong $A^i \cap P_i$, và là tập con của $M_{l(i)}$. Điều này cho bao hàm $\supseteq$. Ngược lại, cho $y \in M_l \cap V$. Chọn $i$ với $y \in A^i$. Ở gần $y$, tập $A$ là một đa tạp con liên thông $N \subseteq M_l$. Đa tạp con này chứa các điểm của $S_i$, vì $y$ là một giới hạn của các điểm như vậy. Vậy $M_l$ cắt $M_{l(i)}$, và $l = l(i)$. Do đó $M_l \cap V$ là tập con của vế phải của @eq:aset-local-global. Vế này đóng trong $V$, nên $A_l \cap V$ cũng là tập con của nó.

*Phần 1.* Theo @eq:aset-local-global, $A_l$ giải tích ở gần $x$, nhiều nhất $s$ tập trong số các tập $A_l$ cắt $V$, và số chiều thuần là $\dim M_l$ theo @cor:aset-dimension. Một điểm $x \in \Omega \setminus A$ có một lân cận không chứa điểm nào của $A$. Mỗi tập compact được phủ bởi hữu hạn lân cận như vậy. Hợp của các $A_l$ là $A$, vì $\operatorname{Reg} A$ trù mật trong $A$. Bây giờ cho $A_l = B \cup C$ với các tập giải tích $B$ và $C$. Khi đó $M_l$ là hợp của các tập con đóng $M_l \cap B$ và $M_l \cap C$, nên một trong hai tập này, chẳng hạn $M_l \cap B$, chứa một tập con mở khác rỗng của $M_l$. Theo @lem:aset-identity, $M_l \subseteq B$, nên $A_l = B$.

*Phần 2.* Hợp của các $A_l$ với một tập chỉ số bất kỳ là đóng, vì mỗi tập compact chỉ cắt hữu hạn tập. Các tập $M_l$ mở trong $A$ và đôi một không giao nhau. Vậy $M_l$ không cắt $A_{l'}$ với $l' \ne l$, và $A_l$ không phải là tập con của hợp các tập còn lại. Cho $B \subseteq A$ bất khả quy. Ta áp dụng phần 1 cho $B$. Nếu $\operatorname{Reg} B$ có hai thành phần, thì $B$ sẽ là hợp của hai tập: bao đóng của một thành phần, và hợp của các bao đóng của mọi thành phần còn lại. Cả hai tập đều giải tích và khác $B$. Vậy $\operatorname{Reg} B$ liên thông. Ở gần một điểm của nó, $\operatorname{Reg} B$ được phủ bởi hữu hạn tập đóng $A_l$, nên một trong các tập này chứa một tập con mở khác rỗng của $\operatorname{Reg} B$. Theo @lem:aset-identity, tập này chứa $\operatorname{Reg} B$, và chứa cả bao đóng $B$ của $\operatorname{Reg} B$.
:::

## Tập giải tích compact

::: proposition prop:aset-maximum (Nguyên lý cực đại trên tập giải tích) {lean="none: dựa trên thm:aset-parametrization"}
Cho $A$ là một tập giải tích và $x \in A$. Cho $f$ chỉnh hình trong một lân cận của $x$ trong $\mathbb{C}^n$, với $|f(y)| \le |f(x)|$ với mọi $y \in A$ gần $x$. Khi đó $f$ là hằng trên $A$ ở gần $x$.
:::

::: proof
Chỉ cần chứng minh điều này cho mỗi thành phần $A^i$ của mầm. Nếu $A^i = \{x\}$, thì không cần chứng minh gì. Trong mọi trường hợp khác, ta dùng @thm:aset-parametrization cho thành phần này, với $x = 0$ và một $P$ nhỏ. Với $z' \in P'_\delta$, gọi $g(z')$ là trung bình cộng của $k$ giá trị của $f$ tại các điểm của $A^i$ trên $z'$. Như trong chứng minh của định lý, $g$ thác triển thành một hàm chỉnh hình trên $P'$ theo @thm:hart-riemann. Khi $z' \to 0$, mọi điểm trên $z'$ đều tiến về $0$, nên $g(0) = f(0)$. Ta cũng có $|g| \le |f(0)|$. Theo @thm:hsev-maximum, $g$ là hằng số $f(0)$. Vậy trên mỗi $z' \in P'_\delta$, trung bình cộng của $k$ số có giá trị tuyệt đối không vượt quá $|f(0)|$ bằng $f(0)$. Khi đó tất cả các số này đều bằng $f(0)$. Do đó $f = f(0)$ trên $A^i_\delta$, một tập trù mật trong $A^i \cap P$.
:::

::: proposition prop:aset-compact (Tập giải tích compact là hữu hạn) {lean="none: dựa trên prop:aset-maximum"}
Cho $A$ là một tập giải tích trong một tập mở $\Omega \subseteq \mathbb{C}^n$. Nếu $A$ compact, thì $A$ hữu hạn.
:::

::: proof
Cho $A_l$ là một thành phần bất khả quy. Thành phần này compact, nên $|z_j|$ đạt cực đại trên $A_l$ tại một điểm $x$ nào đó. Theo @prop:aset-maximum, hàm $z_j$ bằng một hằng số $c$ trên $A_l$ ở gần $x$. Tập $\{z_j = c\}$ giải tích và chứa một phần mở của $M_l$. Theo @lem:aset-identity, tập này chứa $M_l$ và do đó chứa $A_l$. Điều này đúng với $j = 1, \dots, n$. Vậy $A_l$ là một điểm. Tập compact $A$ chỉ cắt hữu hạn thành phần, và là hợp của các thành phần đó.
:::

Đây là một điểm khác với hình học thực, trong đó mặt cầu $x_1^2 + \dots + x_n^2 = 1$ là compact. Với $n \ge 2$, tập phức có phương trình này không bị chặn.

## Thác triển qua các tập giải tích

@thm:hart-riemann nói về các không điểm của một hàm. Bây giờ ta có thể phát biểu định lý này cho mọi tập giải tích. Nếu tập có số chiều nhiều nhất là $n - 2$, thì không cần cận nào.

::: theorem thm:aset-riemann (Hai định lý thác triển) {lean="none: dựa trên thm:hart-riemann"}
Cho $A$ là một tập giải tích trong $\Omega \subseteq \mathbb{C}^n$, và cho $f \in \mathcal{O}(\Omega \setminus A)$.

1. Giả sử $\dim A \le n - 1$, và mỗi điểm của $A$ có một lân cận $U$ sao cho $f$ bị chặn trên $U \setminus A$. Khi đó $f$ có đúng một thác triển trong $\mathcal{O}(\Omega)$.
2. Nếu $\dim A \le n - 2$, thì $f$ có đúng một thác triển trong $\mathcal{O}(\Omega)$, không cần cận nào.
:::

::: proof
Tập $\Omega \setminus A$ trù mật trong $\Omega$ theo @cor:aset-dimension. Vậy có nhiều nhất một thác triển liên tục, và các thác triển ở gần các điểm của $A$ khớp với nhau. Chỉ cần thác triển $f$ tới một lân cận của một điểm $x \in A$, và ta lấy $x = 0$.

1. Có $g \in \mathcal{I}(A_0)$ với $g \ne 0$. Trên một đa đĩa nhỏ, $A$ là tập con của $\{g = 0\}$, và @thm:hart-riemann cho thác triển cần tìm.

2. Đặt $d = \dim_0 A \le n - 2$. Theo @thm:wprp-noether, sau một phép đổi tọa độ tuyến tính, $\mathcal{I}(A_0)$ chứa các đa thức Weierstrass $W_{n - 1}$ theo $z_{n - 1}$ và $W_n$ theo $z_n$ với các hệ số chỉ phụ thuộc vào $z_1, \dots, z_d$. Chọn $\rho > 0$, rồi chọn một đa đĩa nhỏ $Q'$ theo các biến $z_1, \dots, z_d$ sao cho với $(z_1, \dots, z_d) \in Q'$, mọi không điểm của hai đa thức này có giá trị tuyệt đối nhỏ hơn $\frac{\rho}{2}$. Gọi $Q$ là đa đĩa gồm mọi $z$ với $(z_1, \dots, z_d) \in Q'$ và $|z_j| < \rho$ với $j > d$. Khi $\rho$ và $Q'$ nhỏ, $f$ xác định trên $Q \setminus A$, và $W_{n - 1}$ và $W_n$ bằng $0$ trên $A \cap Q$. Cố định $r$ với $\frac{\rho}{2} < r < \rho$. Với $z \in Q$ và $|z_n| < r$, đặt
$$ \tilde f(z) = \frac{1}{2\pi i} \int_{|\zeta| = r} \frac{f(z_1, \dots, z_{n - 1}, \zeta)}{\zeta - z_n} \, d\zeta . $$ {#eq:aset-extension}
Các điểm với $|z_n| = r$ không thuộc $A$. Vậy hàm dưới dấu tích phân chỉnh hình theo $z$, và liên tục theo $z$ và $\zeta$ đồng thời. Do đó $\tilde f$ liên tục, và theo @prop:cif-integral-holomorphic, nó chỉnh hình theo từng biến. Theo @thm:hsev-equivalent, nó chỉnh hình. Nếu $|z_{n - 1}| > \frac{\rho}{2}$, thì không có điểm $(z_1, \dots, z_{n - 1}, \zeta)$ nào với $|\zeta| < \rho$ thuộc $A$. Với các $z$ này, công thức Cauchy cho $\tilde f(z) = f(z)$. Đặt $Q_r = \{z \in Q : |z_n| < r\}$. Theo @cor:hart-connected, tập $Q_r \setminus \{W_n = 0\}$ liên thông. Nó trù mật trong $Q_r \setminus A$, nên $Q_r \setminus A$ cũng liên thông. Theo @thm:hsev-identity, $\tilde f = f$ trên $Q_r \setminus A$.
:::

Với $n = 2$ và $A = \{0\}$, phần 2 là một trường hợp đặc biệt của định lý Hartogs: một hàm chỉnh hình không có điểm kỳ dị cô lập nào trong $\mathbb{C}^2$. Cận cho số chiều là tốt nhất. Hàm $1/z$ trên $\mathbb{C}^2$ không có thác triển nào qua đường thẳng $z = 0$.

Chương 10 cần các kết quả này trên các đa tạp phức. Một đa tạp phức là một không gian Hausdorff có các bản đồ vào các tập mở của $\mathbb{C}^n$ với các phép chuyển bản đồ song chỉnh hình. Chương 10 cho định nghĩa chính xác. Một tập con của một đa tạp phức là *giải tích* nếu phần của nó trong mỗi bản đồ là giải tích. Các điểm chính quy và số chiều được định nghĩa ở gần một điểm, và chúng không thay đổi qua các ánh xạ song chỉnh hình. Vậy @thm:aset-global-components và @thm:aset-riemann cũng đúng trên các đa tạp phức có số chiều $n$, với cùng các chứng minh. Nhưng @prop:aset-compact thì không. Không gian $\mathbb{P}^1$ compact và vô hạn, và là một tập giải tích trong chính nó.

::: check chk:aset-global
1. Tìm các thành phần bất khả quy của $\{z^3 = zw^2\}$ trong $\mathbb{C}^2$ và trong $\{(z, w) : z \ne 0\}$.
2. Cho $K$ là đường tròn $|z| = 1$ trong $\mathbb{C}$. Chỉ ra theo hai cách rằng $K$ không phải là một tập giải tích.
:::
