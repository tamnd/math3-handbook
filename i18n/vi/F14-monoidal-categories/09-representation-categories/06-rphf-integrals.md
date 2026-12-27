---
title: "Tích phân và định lý Maschke"
source: content/F14-monoidal-categories/09-representation-categories/06-rphf-integrals.md
source_hash: "cd357452"
translator: agent
reviewed_by: ""
---

Phần tử $t = \sum_{g \in G} g$ của một đại số nhóm thỏa mãn $ht = t$ với mọi $h \in G$. Chứng minh của định lý Maschke chia $t$ cho $|G|$ rồi lấy trung bình bằng phần tử nhận được (@eq:msk-average-projection). Phần tử nào giữ vai trò của $t$ trong một đại số Hopf hữu hạn chiều? Và khi nào ta chia được?

::: definition def:rphf-integral (Tích phân)
Cho $H$ là một đại số Hopf trên $K$. Một **tích phân trong đại số Hopf** $H$ (tích phân trái) là một phần tử $t \in H$ thỏa mãn $ht = \varepsilon(h) t$ với mọi $h \in H$. Một tích phân phải thỏa mãn $th = \varepsilon(h) t$ với mọi $h$.
:::

::: example ex:rphf-integrals (Ba tích phân)
1. Trong $K[G]$ với một nhóm hữu hạn $G$, điều kiện đối với $t = \sum_g a_g g$ là $ht = t$ với $h \in G$. Vậy tất cả các $a_g$ bằng nhau, và các tích phân trái là các bội của $\sum_g g$. Các phần tử này cũng là các tích phân phải.
2. Trong $K^G$, ta có $\varepsilon(f) = f(1)$. Điều kiện $ft = f(1) t$ với mọi $f$ nói rằng $t$ bằng 0 tại mọi phần tử khác $1$. Vậy các tích phân là các bội của $\delta_1$.
3. Trong đại số Sweedler $H$ với cơ sở $1, g, x, gx$, phần tử $t = x + gx = (1 + g) x$ là một tích phân trái, vì $gt = t$ và $xt = xgx = -gx^2 = 0$. Một tích phân phải là $x - gx = x(1 + g)$. Hai phần tử này không tỉ lệ với nhau nếu đặc số khác 2.
:::

Tên gọi này đến từ đại số đối ngẫu. Một tích phân trái của $H^*$ là một dạng tuyến tính $\lambda$ trên $H$ thỏa mãn $f \lambda = f(1) \lambda$ với mọi $f \in H^*$. Điều kiện này có nghĩa là
$$ \sum h_1 \lambda(h_2) = \lambda(h) 1 \qquad (h \in H) . $$ {#eq:rphf-haar}
Với $H = K^G$, viết $(L_a h)(b) = h(ab)$. Khi đó @eq:rphf-haar nói rằng $\lambda(L_a h) = \lambda(h)$ với mọi $a \in G$. Vậy $\lambda$ là một bội của $h \mapsto \sum_{g} h(g)$, một tích phân trên $G$ bất biến đối với các phép tịnh tiến.

Có phải luôn có một tích phân khác 0, và tích phân đó có duy nhất sai khác một nhân tử không? Với $\dim H = n$, định nghĩa cho $n^2$ phương trình tuyến tính với $n$ ẩn số, nên việc đếm số phương trình không giúp được gì. Ta dùng một định lý cấu trúc.

## Môđun Hopf

::: definition def:rphf-hopf-module (Môđun Hopf)
Cho $H$ là một đại số Hopf. Một **môđun Hopf** phải là một không gian vectơ $M$ vừa là một $H$-môđun phải vừa là một $H$-đối môđun phải, sao cho
$$ \rho(mh) = \sum m_0 h_1 \otimes m_1 h_2 . $$ {#eq:rphf-hopf-module}
Không gian các *phần tử đối bất biến* (coinvariant) là $M^{\mathrm{co}} = \{ m \in M : \rho(m) = m \otimes 1 \}$.
:::

Bản thân đại số $H$ là một môđun Hopf, với phép nhân của nó và $\rho = \Delta$. Tổng quát hơn, với một không gian vectơ $U$, không gian $U \otimes H$ là một môđun Hopf với $(u \otimes h) h' = u \otimes hh'$ và $\rho = 1 \otimes \Delta$. Sai khác một đẳng cấu, đó là tất cả các môđun Hopf, đối với mỗi đại số Hopf $H$ trên một trường, dù hữu hạn chiều hay không.

::: theorem thm:rphf-hopf-modules (Cấu trúc của các môđun Hopf)
Cho $H$ là một đại số Hopf và $M$ là một môđun Hopf phải trên $H$. Khi đó ánh xạ
$$ \Phi \colon M^{\mathrm{co}} \otimes H \to M , \qquad m \otimes h \mapsto mh , $$
là một đẳng cấu môđun và cũng là một đẳng cấu đối môđun.
:::

::: proof
Kế hoạch: dùng $S$ để định nghĩa một phép chiếu $P$ từ $M$ lên không gian các phần tử đối bất biến, và kiểm tra rằng $\Psi(m) = \sum P(m_0) \otimes m_1$ là ánh xạ ngược của $\Phi$.

*Phép chiếu.* Đặt $P(m) = \sum m_0 S(m_1)$. Theo @eq:rphf-hopf-module và $\Delta(S(h)) = \sum S(h_2) \otimes S(h_1)$ từ @thm:hpfm-antipode,
$$ \rho(P(m)) = \sum m_0 S(m_3) \otimes m_1 S(m_2) = \sum m_0 S(m_1) \otimes 1 = P(m) \otimes 1 . $$
Ở đây $\sum m_0 \otimes m_1 \otimes m_2 \otimes m_3$ là kết quả của ba đối tác động, và bước thứ hai dùng $\sum h_1 S(h_2) = \varepsilon(h) 1$ ở giữa. Vậy $P(m) \in M^{\mathrm{co}}$, và $\Psi$ là một ánh xạ $M \to M^{\mathrm{co}} \otimes H$.

*Cả hai hợp thành.* Trước hết $\Phi(\Psi(m)) = \sum m_0 S(m_1) m_2 = \sum m_0 \varepsilon(m_1) = m$, như trong @fig:rphf-hopf-module. Bây giờ cho $m$ là một phần tử đối bất biến. Khi đó $\rho(mh) = \sum m h_1 \otimes h_2$. Vậy $P(mh) = \sum m h_1 S(h_2) = \varepsilon(h) m$, và
$$ \Psi(\Phi(m \otimes h)) = \sum P(m h_1) \otimes h_2 = \sum \varepsilon(h_1) m \otimes h_2 = m \otimes h . $$

*Cấu trúc.* Ánh xạ $\Phi$ tương thích với tác động của $H$. Đẳng thức $\rho(mh) = \sum m h_1 \otimes h_2$ nói rằng nó tương thích với các đối tác động.
:::

::: figure fig:rphf-hopf-module {fig=f14-rphf-hopf-module width=0.95}
Hợp thành $\Phi \circ \Psi$ trong chứng minh của @thm:rphf-hopf-modules. Hình thứ nhất có hai đối tác động, ánh xạ đối cực và hai tác động. Tiên đề của ánh xạ đối cực bỏ được vòng khép kín, và luật đối đơn vị chỉ để lại sợi của $M$.
:::

Nếu $M \ne 0$ thì $M^{\mathrm{co}} \ne 0$. Nếu $H$ và $M$ hữu hạn chiều thì $\dim M = \dim M^{\mathrm{co}} \cdot \dim H$. Đây là phép đếm mà ta cần. Ta phải tìm một môđun Hopf có số chiều bằng số chiều của $H$ và có các phần tử đối bất biến là các tích phân.

## Sự tồn tại và tính duy nhất

::: theorem thm:rphf-integrals (Tích phân của các đại số Hopf hữu hạn chiều)
Cho $H$ là một đại số Hopf hữu hạn chiều trên một trường $K$.

1. Các tích phân trái của $H$ tạo thành một không gian có số chiều 1, và các tích phân phải cũng vậy.
2. Ánh xạ đối cực $S$ là song ánh.
3. Đại số $H$ là một [[frobenius-algebra|đại số Frobenius]]. Mỗi tích phân trái $\lambda$ khác 0 của $H^*$ là một dạng Frobenius trên $H$.
:::

::: proof
*Một môđun Hopf.* Không gian đối ngẫu $H^*$ là một môđun trái trên đại số $H^*$ bởi phép nhân của nó. Theo @prop:rphf-dual-modules, nó là một đối môđun phải trên $H$, và đối tác động được xác định bởi
$$ f' f = \sum f_0 \, f'(f_1) \qquad (f, f' \in H^*) . $$ {#eq:rphf-dual-coaction}
Ta cho $H$ tác động lên $H^*$ từ bên phải bởi $(f \cdot h)(y) = f(y S(h))$. Đây là một tác động, vì $S$ đảo thứ tự các tích. Ta kiểm tra @eq:rphf-hopf-module. Ta áp dụng $1 \otimes f'$ vào cả hai vế và tính giá trị tại $y \in H$. Vế trái là $(f' (f \cdot h))(y) = \sum f'(y_1) f(y_2 S(h))$ theo @eq:rphf-dual-coaction. Ở vế phải ta được $\sum f_0(y S(h_1)) \, f'(f_1 h_2)$. Ta dùng @eq:rphf-dual-coaction với dạng $z \mapsto f'(z h_2)$ thay cho $f'$ và điểm $y S(h_1)$ thay cho $y$. Khi đó tổng này là
$$ \sum f'(y_1 S(h_2) h_3) \, f(y_2 S(h_1)) = \sum f'(y_1) f(y_2 S(h)) . $$
Ta đã dùng $\Delta(S(h)) = \sum S(h_2) \otimes S(h_1)$ rồi dùng $\sum S(h_2) h_3 = \varepsilon(h_2) 1$. Hai vế bằng nhau với mọi $f'$ và $y$, nên $H^*$ là một môđun Hopf trên $H$.

*Các phần tử đối bất biến của nó.* Đẳng thức $\rho(f) = f \otimes 1$ nói rằng $f' f = f'(1) f$ với mọi $f'$. Vì $f' \mapsto f'(1)$ là đối đơn vị của $H^*$, các phần tử đối bất biến là các tích phân trái của $H^*$. Theo @thm:rphf-hopf-modules, $\dim H^* = \dim (H^*)^{\mathrm{co}} \cdot \dim H$. Vậy không gian các tích phân trái của $H^*$ có số chiều 1. Kết luận này đúng với mỗi đại số Hopf hữu hạn chiều. Ta áp dụng nó cho $H^*$ thay cho $H$ và dùng $H^{**} = H$ (@thm:hpfm-dual). Vậy không gian các tích phân trái của $H$ có số chiều 1.

*Ánh xạ đối cực.* Cho $\lambda \neq 0$ là một tích phân trái của $H^*$. Theo @thm:rphf-hopf-modules, ánh xạ
$$ H \to H^* , \qquad h \mapsto \lambda \cdot h = (y \mapsto \lambda(y S(h))) , $$ {#eq:rphf-integral-iso}
là song ánh. Nếu $S(h) = 0$ thì $\lambda \cdot h = 0$ và $h = 0$. Vậy $S$ là đơn ánh, và nó là song ánh vì $H$ hữu hạn chiều.

*Phần còn lại.* Nếu $t$ là một tích phân trái thì $S(t) S(h) = S(ht) = \varepsilon(h) S(t) = \varepsilon(S(h)) S(t)$. Vì $S$ là toàn ánh, $S(t)$ là một tích phân phải. Tương tự, $S$ đưa các tích phân phải đến các tích phân trái. Vậy $S$ là một ánh xạ đơn ánh giữa hai không gian theo cả hai chiều, và không gian các tích phân phải có số chiều 1. Cuối cùng, ánh xạ @eq:rphf-integral-iso là $S$ theo sau bởi $a \mapsto (y \mapsto \lambda(ya))$. Vậy ánh xạ thứ hai là song ánh. Đây là điều kiện 2 của @thm:hpfm-frobenius cho dạng $\lambda$.
:::

Đối với $K[G]$, dạng $\lambda$ là hệ số của $1$, theo mục 2 của @ex:rphf-integrals. Đây là dạng Frobenius của @ex:hpfm-frobenius. Đối với đại số Sweedler, $\lambda$ là hệ số của $x$ trong cơ sở $1, g, x, gx$. Thật vậy, @eq:rphf-haar đúng với $1$ và $g$ vì cả hai vế bằng 0, đúng với $x$ vì $\Delta(x) = 1 \otimes x + x \otimes g$, và đúng với $gx$ vì $\Delta(gx) = g \otimes gx + gx \otimes 1$.

## Khi nào phạm trù là nửa đơn

::: theorem thm:rphf-maschke (Định lý Maschke cho đại số Hopf)
Cho $H$ là một đại số Hopf hữu hạn chiều trên một trường $K$, và cho $t \ne 0$ là một tích phân trái. Đại số $H$ là nửa đơn khi và chỉ khi $\varepsilon(t) \neq 0$.
:::

::: proof
*Từ nửa đơn đến $\varepsilon(t) \ne 0$.* Hạt nhân $H^+$ của $\varepsilon$ là một iđêan trái. Vì $H$ là một môđun nửa đơn trên chính nó, có một iđêan trái $L$ với $H = H^+ \oplus L$. Iđêan này là một đường thẳng, và $\varepsilon$ khác 0 trên đó. Cho $s \in L$ khác 0 và cho $h \in H$. Khi đó $hs \in L$, nên $hs = cs$ với một số $c$. Áp dụng $\varepsilon$, ta được $\varepsilon(h) \varepsilon(s) = c \, \varepsilon(s)$ và $c = \varepsilon(h)$. Vậy $s$ là một tích phân trái, và theo @thm:rphf-integrals, $t$ là một bội của $s$. Do đó $\varepsilon(t) \neq 0$.

*Từ $\varepsilon(t) \ne 0$ đến nửa đơn.* Ta có thể giả sử $\varepsilon(t) = 1$. Trước hết, với mọi $h \in H$,
$$ \sum h t_1 \otimes S(t_2) = \sum t_1 \otimes S(t_2) h . $$ {#eq:rphf-casimir}
Thật vậy, $\sum h_1 t_1 \otimes h_2 t_2 = \varepsilon(h) \sum t_1 \otimes t_2$ vì $t$ là một tích phân. Ta dùng đẳng thức này với $h_1$ thay cho $h$:
$$ \sum h t_1 \otimes S(t_2) = \sum h_1 t_1 \otimes S(t_2) S(h_2) h_3 = \sum h_1 t_1 \otimes S(h_2 t_2) h_3 = \sum t_1 \otimes S(t_2) h . $$
Bây giờ cho $M$ là một $H$-môđun trái bất kỳ, $N$ là một môđun con, và $\pi \colon M \to N$ là một phép chiếu tuyến tính. Đặt
$$ \bar{\pi}(m) = \sum t_1 \, \pi(S(t_2) m) . $$ {#eq:rphf-average}
Theo @eq:rphf-casimir, $h \bar{\pi}(m) = \bar{\pi}(hm)$. Các giá trị thuộc $N$. Với $n \in N$, ta có $S(t_2) n \in N$, nên $\bar{\pi}(n) = \sum t_1 S(t_2) n = \varepsilon(t) n = n$. Do đó $M = N \oplus \ker \bar{\pi}$ như các môđun. Mỗi môđun con của mỗi môđun có một phần bù, nên $H$ là nửa đơn (@thm:ssm-equivalent).
:::

Cho $H = K[G]$. Nếu $|G|$ khác 0 trong $K$, lấy $t = \frac{1}{|G|} \sum_g g$. Khi đó @eq:rphf-average là trung bình $\frac{1}{|G|} \sum_g g \pi g^{-1}$ của @eq:msk-average-projection. Vì $\varepsilon(\sum_g g) = |G|$, ta được @thm:msk-maschke cùng với chiều ngược lại: đại số $K[G]$ là nửa đơn khi và chỉ khi đặc số của $K$ không chia hết $|G|$. Đối với $K^G$, tích phân $\delta_1$ có $\varepsilon(\delta_1) = 1$, nên $K^G$ là nửa đơn trên mỗi trường. Đối với đại số Sweedler, $\varepsilon(x + gx) = 0$. Vậy đại số này không nửa đơn. Chẳng hạn, đường thẳng của $e_1$ trong môđun $P$ của @ex:rphf-sweedler-modules không có phần bù, vì $x$ đưa mỗi vectơ nằm ngoài đường thẳng này đến một bội khác 0 của $e_1$.

Cấp của $S$ là bao nhiêu? Đối với các đại số Taft, cấp đó là $2n$ (@thm:hpfm-taft), nên nó có thể lớn. Ta nêu hai kết quả mà không chứng minh. Radford chứng minh rằng $S$ có cấp hữu hạn đối với mỗi đại số Hopf hữu hạn chiều [@radford1976]. Larson và Radford chứng minh rằng $S^2 = 1$ nếu $H$ nửa đơn và $K$ có đặc số 0. Một bài báo chỉ ra rằng khi đó $H^*$ cũng nửa đơn [@larsonradford1988b], và bài báo kia chỉ ra rằng $S^2 = 1$ nếu cả $H$ và $H^*$ đều nửa đơn [@larsonradford1988]. Trong trường hợp này, @prop:rphf-dual cho $V \cong V^{**}$ với mọi môđun hữu hạn chiều, qua ánh xạ thông thường.

::: check chk:rphf-integrals
1. Vì sao một tích phân trái của một đại số Hopf giao hoán cũng là một tích phân phải?
2. Không gian $H \otimes H$ với $(a \otimes b) h = \sum a h_1 \otimes b h_2$ và $\rho = 1 \otimes \Delta$ là một môđun Hopf. Tìm các phần tử đối bất biến của nó và ánh xạ $\Phi$. So sánh với ánh xạ trượt của @thm:hpfm-shear.
3. Một môđun trên $K^G$ là một không gian $M$ phân bậc theo $G$. Khi $t = \delta_1$, công thức @eq:rphf-average làm gì với một phép chiếu tuyến tính $\pi$ của $M$?
:::
