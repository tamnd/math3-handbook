---
title: "Đuôi Laurent và dạng thứ nhất"
source: content/G6-riemann-surfaces/06-riemann-roch/03-rroc-laurent-tails.md
source_hash: "6f346cd6"
translator: agent
reviewed_by: ""
---

Phép đếm của Riemann xuất phát từ các vi phân. Một cách thứ hai xuất phát từ chính các cực điểm: viết ra các đuôi Laurent mà một hàm cần có, rồi đo vật cản đối với việc tìm ra hàm đó.

## Các họ mầm

Một mầm tại $p$ của một hàm phân hình là một hàm phân hình trên một lân cận nào đó của $p$. Hai hàm như vậy cho cùng một mầm nếu chúng trùng nhau gần $p$. Trong một bản đồ $z$ có tâm tại $p$, một mầm là một chuỗi Laurent hội tụ với hữu hạn lũy thừa âm. Mầm có một cấp tại $p$, với $\operatorname{ord}_p 0 = \infty$.

Gọi $\mathcal{M}(X)$ là trường các hàm phân hình trên $X$. Gọi $\mathcal{R}$ là tập các họ $r = (r_p)_{p \in X}$, trong đó $r_p$ là một mầm tại $p$ của một hàm phân hình, và $r_p$ chỉnh hình tại $p$ với mọi $p$ trừ hữu hạn điểm. Các mầm $r_p$ tại những điểm khác nhau không liên quan gì đến nhau. Các họ được cộng và nhân theo từng điểm, nên $\mathcal{R}$ là một vành và là một không gian vectơ phức. Một hàm $f \in \mathcal{M}(X)$ chỉ có hữu hạn cực điểm, nên các mầm của nó lập thành một họ, mà ta cũng ký hiệu là $f$. Bằng cách này, $\mathcal{M}(X) \subseteq \mathcal{R}$. Với một ước $D$, đặt
$$ \mathcal{R}(D) = \{ r \in \mathcal{R} : \operatorname{ord}_p r_p \geq - D(p) \text{ với mỗi } p \in X \} . $$ {#eq:rroc-families-bounded}
Khi đó $\mathcal{R}(D) \cap \mathcal{M}(X) = L(D)$. Không gian lớn hơn $\mathcal{R}(D)$ đòi hỏi cùng một điều kiện tại mỗi điểm, nhưng không đòi các mầm khớp với nhau.

::: definition def:rroc-laurent-tail (Ước đuôi Laurent)
Cho $D$ là một ước trên $X$. Một **ước đuôi Laurent** cho $D$ là một phần tử của không gian thương $\mathcal{T}(D) = \mathcal{R}/\mathcal{R}(D)$.
:::

::: lean def:rroc-laurent-tail
:::

Chọn một bản đồ $z_p$ có tâm tại mỗi $p$. Bỏ đi các số hạng cấp ít nhất $-D(p)$ khỏi mầm $r_p$ không làm thay đổi lớp của $r$. Vậy mỗi phần tử của $\mathcal{T}(D)$ được cho bởi đúng một họ các tổng hữu hạn
$$ \sum_{j < - D(p)} c_{p, j} \, z_p^{\, j} , $$ {#eq:rroc-tail}
trong đó mọi tổng trừ hữu hạn tổng đều bằng $0$ (@fig:rroc-tails). Với $D = 0$, đó là các phần chính của các $r_p$. Với $D(p) > 0$, các số hạng đầu tiên của một cực điểm không được ghi lại, còn với $D(p) < 0$, một số số hạng của phần chính quy cũng được ghi lại.

::: figure fig:rroc-tails {fig=g6-rroc-tails width=0.95}
Một ước đuôi Laurent cho $D = 2 p_1 - p_2$. Tại $p_1$, các số hạng $z^j$ với $j < -2$ được ghi lại, tại $p_2$ là các số hạng với $j < 1$, và tại mọi điểm khác, như tại $p_3$, là các số hạng với $j < 0$. Một chấm đặc là một số hạng được ghi lại, và một chấm rỗng là một số hạng bị bỏ đi.
:::

## Đối đồng điều thứ nhất

Một hàm phân hình $f$ có các đuôi của các mầm của nó. Ta hỏi những đuôi nào xuất hiện theo cách này. Đây là bài toán Mittag-Leffler trên một mặt compact. Trên $\mathbb{C}$, mỗi cách chọn các phần chính đều đến từ một hàm (@thm:ent-mittag-leffler). Trên $X$ thì có một vật cản.

::: definition def:rroc-h1 (Đối đồng điều thứ nhất)
**Đối đồng điều thứ nhất của ước** $D$ trên $X$ là không gian thương
$$ H^1(D) = \mathcal{R}/(\mathcal{R}(D) + \mathcal{M}(X)) , $$ {#eq:rroc-h1}
tức là $\mathcal{T}(D)$ modulo các đuôi của các hàm phân hình. Số chiều của nó, mà thoạt đầu có thể vô hạn, được ký hiệu là $h^1(D)$.
:::

::: lean def:rroc-h1
:::

Lớp của $r$ trong $H^1(D)$ bằng $0$ khi và chỉ khi có $f \in \mathcal{M}(X)$ với $\operatorname{ord}_p(r_p - f) \geq - D(p)$ với mỗi $p$.

::: example ex:rroc-h1-sphere (Mặt cầu)
Cho $X = \mathbb{P}^1$. Cho $r \in \mathcal{R}$. Cộng các phần chính của nó tại các điểm của $\mathbb{C}$ với một đa thức đóng vai phần chính tại $\infty$. Tổng là một hàm hữu tỉ $f$ sao cho mọi $r_p - f$ đều chỉnh hình. Vậy $H^1(0) = 0$. Bây giờ cho $D = -2 [0]$. Ta cần $r_0 - f$ triệt tiêu đến cấp $2$ tại $0$. Hàm $f$ được xác định sai khác một hằng số, nên ta có thể đạt được $(r_0 - f)(0) = 0$. Khi đó hệ số của $z$ trong $r_0 - f$ là một số phụ thuộc tuyến tính vào $r$. Số đó bằng $0$ khi và chỉ khi $r \in \mathcal{R}(D) + \mathcal{M}(X)$. Vậy $h^1(-2 [0]) = 1$. Họ với $r_0 = z$ và $r_p = 0$ khi $p \neq 0$ cho một cơ sở.
:::

## Hai ước

::: lemma lem:rroc-add-point (So sánh hai ước) {lean="none: chứng minh cần l(D) hữu hạn, điều này dựa trên bậc của một ánh xạ chỉnh hình mà Mathlib không có"}
Cho $D \leq E$ là các ước trên $X$. Ánh xạ tự nhiên $H^1(D) \to H^1(E)$ là toàn ánh, và hạt nhân của nó có số chiều
$$ (\deg E - \deg D) - (l(E) - l(D)) . $$ {#eq:rroc-kernel}
Vậy $h^1(D)$ hữu hạn khi và chỉ khi $h^1(E)$ hữu hạn, và khi đó
$$ l(E) - h^1(E) - \deg E = l(D) - h^1(D) - \deg D . $$ {#eq:rroc-invariant}
:::

::: proof
Vì $\mathcal{R}(D) \subseteq \mathcal{R}(E)$ nên ánh xạ được xác định và là toàn ánh. Hạt nhân của nó là
$$ \frac{\mathcal{R}(E) + \mathcal{M}(X)}{\mathcal{R}(D) + \mathcal{M}(X)} \cong \frac{\mathcal{R}(E)}{\mathcal{R}(E) \cap (\mathcal{R}(D) + \mathcal{M}(X))} . $$
Cho $r = s + f$ thuộc không gian ở mẫu số cuối, với $s \in \mathcal{R}(D)$ và $f \in \mathcal{M}(X)$. Khi đó $f = r - s \in \mathcal{R}(E) \cap \mathcal{M}(X) = L(E)$. Vậy không gian này là $\mathcal{R}(D) + L(E)$, và hạt nhân là thương của $\mathcal{R}(E)/\mathcal{R}(D)$ theo ảnh của $L(E)$.

Một phần tử của $\mathcal{R}(E)/\mathcal{R}(D)$ được cho bởi các hệ số của $z_p^{\, j}$ với $-E(p) \leq j < -D(p)$. Vậy số chiều của nó là $\sum_p (E(p) - D(p)) = \deg E - \deg D$. Ảnh của $L(E)$ trong nó là $L(E)/L(D)$, vì $L(E) \cap \mathcal{R}(D) = L(D)$. Điều này chứng minh @eq:rroc-kernel. Phần còn lại suy ra từ $h^1(D) = h^1(E) + \dim(\text{hạt nhân})$.
:::

Với $E = D + p$, hiệu của các bậc bằng $1$. Vậy khi thêm một điểm, dù $D$ hữu hiệu hay không, đúng một trong hai điều sau xảy ra. Hoặc $l$ tăng thêm $1$ và $h^1$ không đổi, hoặc $l$ không đổi và $h^1$ giảm đi $1$. Một cực điểm mới cho một hàm mới, hoặc nó gỡ bỏ một vật cản (@fig:rroc-add-point).

::: figure fig:rroc-add-point {fig=g6-rroc-add-point width=0.85}
Bước đi từ $n \infty$ đến $(n + 1) \infty$ trên $y^2 = x^5 - 1$. Các cột phía trên trục chỉ $l(n \infty)$, và các cột phía dưới trục chỉ $h^1(n \infty)$. Ở mỗi bước, đúng một trong hai thay đổi: cột trên cao thêm một đơn vị, hoặc cột dưới mất đi một đơn vị.
:::

Bổ đề không nói rằng có một $h^1(D)$ nào đó hữu hạn. Để có điều này, ta cần một ước mà với nó điều đó đã được biết.

## Trường hợp D = 0

Với $r \in \mathcal{R}$ và $\omega \in \Omega(X)$, thặng dư $\operatorname{Res}_p(r_p \omega)$ bằng $0$ tại mỗi $p$ mà ở đó $r_p$ chỉnh hình. Vậy tổng của các thặng dư này trên $X$ là một tổng hữu hạn.

::: proposition prop:rroc-h1-zero (Đối đồng điều thứ nhất của 0) {lean="none: chứng minh cần định lý thặng dư trên một mặt compact và các vi phân có kỳ dị cho trước, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact giống $g$, và cho $r \in \mathcal{R}$. Lớp của $r$ trong $H^1(0)$ bằng $0$ khi và chỉ khi
$$ \sum_{p \in X} \operatorname{Res}_p(r_p \, \omega) = 0 \qquad \text{với mỗi } \omega \in \Omega(X) . $$ {#eq:rroc-mittag-leffler}
Không gian $H^1(0)$ đối ngẫu với $\Omega(X)$ qua phép ghép cặp này, và $h^1(0) = g$.
:::

::: proof
*Bước 1. Từ một đuôi đến một dạng.* Gọi $S$ là tập hữu hạn các điểm mà tại đó $r_p$ không chỉnh hình. Với $p \in S$, chọn các đĩa bản đồ đóng $|z_p| \leq \delta$ đôi một rời nhau, sao cho $r_p$ phân hình trên một lân cận của đĩa của nó và không có cực điểm nào ngoài $p$. Cho $\chi_p$ là một hàm trơn trên $X$ bằng $1$ gần $p$ và bằng $0$ ngoài đĩa của $p$. Khi đó
$$ \rho = \sum_{p \in S} \chi_p \, r_p $$ {#eq:rroc-rho}
là một hàm trơn trên $X \setminus S$. Gần $p \in S$, nó là hàm chỉnh hình $r_p$ ở ngoài $p$, nên tại đó $\bar\partial \rho = 0$. Cho $\eta$ bằng $\bar\partial \rho$ trên $X \setminus S$ và bằng $0$ trên $S$. Đây là một dạng trơn kiểu $(0, 1)$ trên $X$.

*Bước 2. Lớp của $r$ bằng $0$ khi và chỉ khi $\eta = \bar\partial F$ với một hàm trơn $F$ trên $X$.* Giả sử $r_p - f$ chỉnh hình với mọi $p$, trong đó $f \in \mathcal{M}(X)$. Khi đó $f$ chỉnh hình ngoài $S$. Hàm $F = \rho - f$ trơn ngoài $S$, và gần $p \in S$ nó bằng $r_p - f$, một hàm chỉnh hình tại $p$. Vậy $F$ trơn trên $X$, và $\bar\partial F = \eta$. Ngược lại, cho $\eta = \bar\partial F$, và đặt $f = \rho - F$ trên $X \setminus S$. Ở đó $\bar\partial f = 0$, nên $f$ chỉnh hình. Gần $p \in S$ ta có $\bar\partial F = \eta = 0$, nên $F$ chỉnh hình ở đó, và $f = r_p - F$. Vậy $f \in \mathcal{M}(X)$, và $r_p - f$ chỉnh hình với mỗi $p$.

*Bước 3. Tích phân.* Cho $\omega \in \Omega(X)$, và cho $X_\varepsilon$ là $X$ bỏ đi các đĩa mở $|z_p| < \varepsilon$, $p \in S$, với $\varepsilon$ đủ nhỏ để $\eta = 0$ trên các đĩa đó. Trên $X_\varepsilon$ ta có $d(\rho \, \omega) = \bar\partial \rho \wedge \omega$, vì $d \omega = 0$ và $\partial \rho \wedge \omega = 0$. Biên của $X_\varepsilon$ gồm các đường tròn $|z_p| = \varepsilon$, và với tư cách là biên của $X_\varepsilon$, mỗi đường tròn đó có chiều cùng chiều kim đồng hồ. Theo định lý Stokes (@eq:sdf-stokes),
$$ \int_X \eta \wedge \omega = \int_{\partial X_\varepsilon} \rho \, \omega = - \sum_{p \in S} \int_{|z_p| = \varepsilon} r_p \, \omega = - 2 \pi i \sum_{p \in X} \operatorname{Res}_p(r_p \, \omega) , $$ {#eq:rroc-residue-integral}
trong đó các đường tròn trong số hạng thứ ba có chiều ngược chiều kim đồng hồ.

*Bước 4. Khẳng định thứ nhất.* Theo @cor:hodg-dbar, $\eta = \bar\partial F$ với một $F$ trơn khi và chỉ khi $\int_X \eta \wedge \omega = 0$ với mọi $\omega \in \Omega(X)$. Kết hợp với các bước 2 và 3, đây là @eq:rroc-mittag-leffler.

*Bước 5. Tính đối ngẫu.* Theo bước 4, ánh xạ gửi lớp của $r$ tới phiếm hàm $\omega \mapsto \sum_p \operatorname{Res}_p(r_p \, \omega)$ được xác định tốt và là đơn ánh từ $H^1(0)$ vào không gian đối ngẫu của $\Omega(X)$. Nếu nó không phải toàn ánh, sẽ có một $\omega \in \Omega(X)$ khác không mà mọi phiếm hàm trong ảnh đều bằng $0$ tại đó. Nhưng cho $p$ là một điểm bất kỳ, $z$ là một bản đồ có tâm tại $p$, và $\omega = (a z^k + \cdots) \, dz$ với $a \neq 0$. Họ với $r_p = z^{-k - 1}$ và $r_q = 0$ khi $q \neq p$ cho giá trị $a \neq 0$. Vậy ánh xạ là một đẳng cấu, và $h^1(0) = \dim \Omega(X) = g$.
:::

Điều này giải quyết bài toán Mittag-Leffler cho các phần chính, và thực hiện một lời hứa của Mục 3.6.

::: corollary cor:rroc-mittag-leffler (Các phần chính trên một mặt compact) {lean="none: chứng minh dùng sự kiện đối đồng điều thứ nhất của ước 0 bằng không, điều này cần định lý thặng dư trên một mặt compact mà Mathlib không có"}
Cho các phần chính tại hữu hạn điểm $p_1, \dots, p_k$ của $X$, bởi các mầm $r_1, \dots, r_k$. Có một hàm phân hình trên $X$ với các phần chính này và không có cực điểm nào khác khi và chỉ khi $\sum_i \operatorname{Res}_{p_i}(r_i \, \omega) = 0$ với mỗi $\omega \in \Omega(X)$. Hàm đó duy nhất sai khác một hằng số cộng.
:::

::: proof
Họ có các mầm $r_i$ tại $p_i$ và $0$ ở những nơi khác có lớp $0$ trong $H^1(0)$ khi và chỉ khi một hàm như vậy tồn tại. Hiệu của hai nghiệm chỉnh hình trên $X$, nên nó là hằng số.
:::

Vậy $g$ điều kiện tuyến tính trên các phần chính là cần và đủ. Trên $\mathbb{C}/\Lambda$ có một điều kiện, ứng với $\omega = dz$: tổng các thặng dư của các hàm $r_i$ theo tọa độ $z$ bằng $0$.

## Dạng thứ nhất

::: theorem thm:rroc-first-form (Riemann-Roch, dạng thứ nhất) {lean="none: chứng minh dùng sự kiện đối đồng điều thứ nhất của ước 0 bằng không, điều này cần định lý thặng dư trên một mặt compact mà Mathlib không có"}
Cho $D$ là một ước trên một mặt Riemann compact $X$ giống $g$. Khi đó $h^1(D)$ hữu hạn, và
$$ l(D) - h^1(D) = \deg D + 1 - g . $$ {#eq:rroc-first-form}
:::

::: proof
Với $D = 0$, ta có $l(0) - h^1(0) = 1 - g$ theo @prop:rroc-h1-zero. Cho $D$ là một ước bất kỳ, và cho $E$ là ước với $E(p) = \max(D(p), 0)$. Khi đó $0 \leq E$ và $D \leq E$. Theo @lem:rroc-add-point áp dụng cho $0 \leq E$, số $h^1(E)$ hữu hạn và @eq:rroc-first-form đúng với $E$. Theo cùng bổ đề đó áp dụng cho $D \leq E$, số $h^1(D)$ hữu hạn và @eq:rroc-first-form đúng với $D$.
:::

Vì $h^1(D) \geq 0$ nên bây giờ bất đẳng thức Riemann @eq:rroc-riemann-inequality đúng với mọi ước $D$, hữu hiệu hay không. Phần dôi của $l(D)$ so với $\deg D + 1 - g$ là $h^1(D)$. Nó đếm các vật cản. Mục tiếp theo tính nó bằng các vi phân.

::: check chk:rroc-laurent-tails
1. Chứng minh rằng $H^1(D) = 0$ với mỗi ước $D$ trên $\mathbb{P}^1$ có $\deg D \geq -1$.
2. Trên $\mathbb{C}/\Lambda$, cho $r$ có mầm $1/z$ tại $0$ và bằng $0$ ở những nơi khác. Chứng minh rằng lớp của nó trong $H^1(0)$ khác $0$, nhưng lớp của nó trong $H^1([0])$ bằng $0$.
3. Cho $D \leq E$ và $h^1(D) = 0$. Chứng minh rằng $h^1(E) = 0$ và $l(E) - l(D) = \deg E - \deg D$.
:::
