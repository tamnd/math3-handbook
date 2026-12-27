---
title: "Môđun trên một song đại số"
source: content/F14-monoidal-categories/09-representation-categories/02-rphf-modules.md
source_hash: "2dec9389"
translator: agent
reviewed_by: ""
---

Cho $A$ là một đại số trên một trường $K$ và cho $V$ và $W$ là các $A$-môđun trái. Không gian $V \otimes W$ là một môđun trên $A \otimes A$, vì mỗi nhân tử $A$ có thể tác động lên nhân tử tương ứng của $V \otimes W$. Để biến $V \otimes W$ thành một môđun trên $A$, ta cần một cách đưa $a \in A$ vào $A \otimes A$, như trong @fig:rphf-coproduct. Những ánh xạ $\Delta \colon A \to A \otimes A$ nào được phép dùng?

## Phép đối nhân cho ta tích tensor

Ta viết $\mathsf{Mod}_A$ cho phạm trù của tất cả các $A$-môđun trái, và $\omega \colon \mathsf{Mod}_A \to \mathsf{Vect}_K$ cho hàm tử quên. Ta tìm các cấu trúc monoidal trên $\mathsf{Mod}_A$ sao cho $\omega$ là một hàm tử monoidal ngặt. Điều kiện này có nghĩa là không gian của $V \otimes W$ là tích tensor thông thường, không gian của vật đơn vị là $K$, và các ánh xạ $\alpha$, $\lambda$ và $\rho$ là các ánh xạ của không gian vectơ.

::: theorem thm:rphf-bialgebra (Tích tensor của các môđun là phép đối nhân)
Cho $A$ là một đại số trên $K$. Các cấu trúc monoidal trên $\mathsf{Mod}_A$ sao cho $\omega$ là monoidal ngặt tương ứng một-một với các cặp $(\Delta, \varepsilon)$ biến $A$ thành một [[bialgebra|song đại số]]. Cấu trúc ứng với $(\Delta, \varepsilon)$ là
$$ a (v \otimes w) = \sum a_1 v \otimes a_2 w , \qquad a \cdot 1_K = \varepsilon(a) . $$ {#eq:rphf-tensor-action}
:::

::: proof
*Từ một song đại số đến một phạm trù monoidal.* Vì $\Delta$ và $\varepsilon$ là các đồng cấu đại số, @eq:rphf-tensor-action xác định các môđun $V \otimes W$ và $K$. Nếu $f$ và $g$ là các ánh xạ môđun thì $f \otimes g$ cũng vậy. Trên $(U \otimes V) \otimes W$, một phần tử $a$ tác động bởi $(\Delta \otimes 1) \Delta(a)$, còn trên $U \otimes (V \otimes W)$ nó tác động bởi $(1 \otimes \Delta) \Delta(a)$. Hai phần tử này bằng nhau, nên $\alpha$ là một ánh xạ môđun. Trên $K \otimes V$, phần tử $a$ tác động bởi $1 \otimes v \mapsto \sum \varepsilon(a_1) \otimes a_2 v = 1 \otimes av$, nên $\lambda$ là một ánh xạ môđun, và lập luận cho $\rho$ cũng tương tự. Các luật nhất quán đúng vì chúng đúng đối với các không gian vectơ.

*Từ một phạm trù monoidal đến một song đại số.* Đại số $A$ là một môđun trái trên chính nó. Vậy $A \otimes A$ là một môđun, và ta định nghĩa $\Delta(a) = a (1 \otimes 1)$. Ta định nghĩa $\varepsilon(a)$ là số $a \cdot 1_K$.

Cho $v \in V$ và $w \in W$. Các ánh xạ $r_v \colon A \to V$, $b \mapsto bv$, và $r_w \colon A \to W$, $b \mapsto bw$, là các ánh xạ môđun. Vì $\otimes$ là một hàm tử trên $\mathsf{Mod}_A$, ánh xạ $r_v \otimes r_w \colon A \otimes A \to V \otimes W$ cũng là một ánh xạ môđun. Nó đưa $1 \otimes 1$ đến $v \otimes w$. Vậy
$$ a (v \otimes w) = (r_v \otimes r_w)(a (1 \otimes 1)) = (r_v \otimes r_w)(\Delta(a)) = \sum a_1 v \otimes a_2 w . $$
Đây là @eq:rphf-tensor-action, và đẳng thức này cho thấy $\Delta$ xác định cấu trúc.

Còn phải kiểm tra các tiên đề. Với $a, b \in A$, đẳng thức thứ nhất của @eq:rphf-tensor-action, áp dụng cho môđun $A \otimes A$, cho ta $\Delta(ab) = a (b (1 \otimes 1)) = a \Delta(b) = \Delta(a) \Delta(b)$. Ngoài ra $\Delta(1) = 1 \otimes 1$. Tác động trên $K$ là một đồng cấu $\varepsilon \colon A \to K$. Bây giờ ta áp dụng $a$ vào $1 \otimes 1 \otimes 1$ với hai cách đặt dấu ngoặc của $A \otimes A \otimes A$. Ánh xạ $\alpha$ là một ánh xạ môđun, nên $(\Delta \otimes 1) \Delta(a) = (1 \otimes \Delta) \Delta(a)$. Ánh xạ $\lambda \colon K \otimes A \to A$ đưa $a (1 \otimes 1) = \sum \varepsilon(a_1) \otimes a_2$ đến $\sum \varepsilon(a_1) a_2$, và cũng đến $a \lambda(1 \otimes 1) = a$. Ánh xạ $\rho$ cho luật đối đơn vị còn lại.
:::

Ta sẽ cần lại một bước của chứng minh này khi xét các phép bện: một cách xây dựng tự nhiên trên các môđun được xác định bởi kết quả của nó tại $1 \in A$.

::: figure fig:rphf-coproduct {fig=f14-rphf-coproduct width=0.95}
Tác động lên một tích tensor. Sợi của $a$ tách làm hai tại $\Delta$, một phần tác động lên $V$ và phần kia tác động lên $W$. Để đến được $W$, phần thứ hai phải vượt qua sợi của $V$. Đó là phép đổi chỗ của các không gian vectơ. Bên phải: với $\Delta(g) = g \otimes g$, phần tử $g$ tác động lên cả hai nhân tử.
:::

Với $A = K[G]$, tác động là $g (v \otimes w) = gv \otimes gw$, tức là tích tensor của các biểu diễn (@def:rgal-tensor). Đối với đại số các hàm $K^G$ trên một nhóm hữu hạn, một môđun là một tổng của các không gian $V_g$, trên đó hàm $f$ tác động bởi số $f(g)$. Vì $\Delta(f)(g, h) = f(gh)$, tích $V_g \otimes W_h$ có bậc $gh$. Vậy $\mathsf{Mod}_{K^G}$ là phạm trù các không gian phân bậc theo $G$.

Thứ tự của các nhân tử có quan trọng không? Phép đổi chỗ $V \otimes W \to W \otimes V$ là một ánh xạ môđun với mọi $V$ và $W$ khi và chỉ khi $\Delta$ là đối giao hoán, như ta thấy với $1 \otimes 1 \in A \otimes A$. Đối với $K^G$, nếu $gh \neq hg$ trong $G$ thì ngay cả các không gian $V_g \otimes W_h$ và $W_h \otimes V_g$ cũng không đẳng cấu khi chúng khác $0$, vì bậc của chúng là $gh$ và $hg$.

::: example ex:rphf-sweedler-modules (Môđun trên đại số Sweedler)
Cho $H$ là đại số Sweedler (@ex:hpfm-sweedler) trên một trường có đặc số khác 2. Đại số này có các hệ thức $g^2 = 1$, $x^2 = 0$ và $gx = -xg$. Cho $P$ có cơ sở $e_0, e_1$ với
$$ g e_0 = e_0 , \qquad g e_1 = -e_1 , \qquad x e_0 = e_1 , \qquad x e_1 = 0 . $$
Đây là một môđun, vì $xg e_0 = e_1 = -gx e_0$. Ta có $\Delta(x) = 1 \otimes x + x \otimes g$, nên $x$ tác động lên $P \otimes P$ bởi
$$ e_0 \otimes e_0 \mapsto e_0 \otimes e_1 + e_1 \otimes e_0 , \qquad e_0 \otimes e_1 \mapsto -e_1 \otimes e_1 , \qquad e_1 \otimes e_0 \mapsto e_1 \otimes e_1 , $$
và $e_1 \otimes e_1 \mapsto 0$. Dấu trong giá trị thứ hai đến từ $g$ trong $x \otimes g$. Dấu này là cần thiết: nếu thiếu nó thì $x^2$ sẽ đưa $e_0 \otimes e_0$ đến $2 e_1 \otimes e_1$ chứ không phải đến 0.

Vậy $P \otimes P$ là tổng của hai môđun con. Môđun con thứ nhất được sinh bởi $e_0 \otimes e_0$ và $e_0 \otimes e_1 + e_1 \otimes e_0$, và nó đẳng cấu với $P$. Môđun con thứ hai được sinh bởi $e_0 \otimes e_1$ và $e_1 \otimes e_1$, trên đó $g$ có các trị riêng $-1$ và $1$. Phép đổi chỗ không phải là một ánh xạ môđun: nếu trước hết ta áp dụng $x$ vào $e_0 \otimes e_1$ rồi đổi chỗ thì ta được $-e_1 \otimes e_1$, còn theo thứ tự ngược lại ta được $e_1 \otimes e_1$.
:::

## Ánh xạ đối cực cho ta các vật đối ngẫu

Với một biểu diễn $V$ của một nhóm, phần tử $g$ tác động lên $V^*$ bởi $f \mapsto f \circ g^{-1}$ (@def:rgal-dual). Với một đại số Hopf, ánh xạ đối cực $S$ thay cho phép lấy nghịch đảo. Ta dùng quy ước của @pit:rgpv-sides: một [[dual-object|vật đối ngẫu trái]] $V^*$ có phép lấy giá trị $V^* \otimes V \to K$.

::: proposition prop:rphf-dual (Đối ngẫu của các môđun)
Cho $H$ là một đại số Hopf trên $K$, có số chiều tùy ý, và cho $V$ là một $H$-môđun trái hữu hạn chiều.

1. Không gian đối ngẫu $V^*$ với $(hf)(v) = f(S(h) v)$ là một vật đối ngẫu trái của $V$ trong $\mathsf{Mod}_H$. Các ánh xạ $\operatorname{ev}$ và $\operatorname{coev}$ là các ánh xạ của không gian vectơ.
2. Nếu $S$ là song ánh thì không gian đối ngẫu với $(hf)(v) = f(S^{-1}(h) v)$ là một vật đối ngẫu phải ${}^*V$ của $V$, với $\operatorname{ev}' \colon V \otimes {}^*V \to K$, $v \otimes f \mapsto f(v)$.
3. Đẳng cấu của các không gian vectơ $V \to V^{**}$ đưa $S^2(h) v$ đến kết quả của việc áp dụng $h$ vào ảnh của $v$.
:::

::: proof
*Phần 1.* Vì $S$ đảo thứ tự các tích, $V^*$ là một môđun. Cho $e_1, \dots, e_n$ là một cơ sở của $V$ và $e^1, \dots, e^n$ là cơ sở đối ngẫu. Khi đó $\operatorname{coev}(1) = \sum_i e_i \otimes e^i$. Các đẳng thức zigzag @eq:rgpv-zigzag nói rằng $v = \sum_i e^i(v) e_i$ và $f = \sum_i f(e_i) e^i$, và cả hai đều đúng. Vậy chỉ cần chỉ ra rằng cả hai ánh xạ là các ánh xạ môđun. Đối với phép lấy giá trị,
$$ \operatorname{ev}(h (f \otimes v)) = \sum (h_1 f)(h_2 v) = f\Bigl( \sum S(h_1) h_2 v \Bigr) = \varepsilon(h) f(v) . $$
Đối với phép đối lấy giá trị, ta đồng nhất $V \otimes V^*$ với $\operatorname{End}(V)$, trong đó $v \otimes f$ là ánh xạ $w \mapsto f(w) v$. Khi đó $\operatorname{coev}(1) = 1_V$. Một phần tử $h$ đưa $v \otimes f$ đến ánh xạ $w \mapsto \sum f(S(h_2) w) h_1 v$. Vậy nó đưa một tự đồng cấu $\varphi$ đến $w \mapsto \sum h_1 \varphi(S(h_2) w)$, và đưa $1_V$ đến $w \mapsto \sum h_1 S(h_2) w = \varepsilon(h) w$.

*Phần 2.* Ánh xạ $S^{-1}$ cũng đảo thứ tự các tích. Ta áp dụng nó vào $\sum S(h_1) h_2 = \varepsilon(h) 1$ và vào $\sum h_1 S(h_2) = \varepsilon(h) 1$. Ta được
$$ \sum S^{-1}(h_2) h_1 = \varepsilon(h) 1 = \sum h_2 S^{-1}(h_1) . $$ {#eq:rphf-inverse-antipode}
Đẳng thức thứ nhất cho thấy $\operatorname{ev}'$ là một ánh xạ môđun, vì $\operatorname{ev}'(h (v \otimes f)) = \sum f(S^{-1}(h_2) h_1 v)$. Đẳng thức thứ hai cho kết luận tương tự đối với $\operatorname{coev}' \colon K \to {}^*V \otimes V$, như trong phần 1.

*Phần 3.* Gọi $\hat{v}$ là dạng tuyến tính $f \mapsto f(v)$ trên $V^*$. Khi đó $(h \hat{v})(f) = \hat{v}(S(h) f) = (S(h) f)(v) = f(S(S(h)) v)$. Vậy $h \hat{v}$ là ảnh của $S^2(h) v$.
:::

Đối với một đại số nhóm, phần 1 chính là biểu diễn đối ngẫu của A8, và $S^2 = 1$, nên vật đối ngẫu trái và vật đối ngẫu phải trùng nhau và $V \cong V^{**}$ qua ánh xạ thông thường. Nói chung, phần 2 cần ánh xạ ngược của $S$. Theo @thm:rphf-integrals, ánh xạ ngược này tồn tại nếu $H$ hữu hạn chiều. Phần 3 cho thấy còn thiếu gì để có $V \cong V^{**}$. Nếu một phần tử kiểu nhóm $u \in H$ thỏa mãn $S^2(h) = u h u^{-1}$ với mọi $h$ thì ánh xạ $v \mapsto \widehat{uv}$ bù được chỗ thiếu ấy, vì $h \widehat{uv} = \widehat{S^2(h) u v} = \widehat{u h v}$. Trong đại số Taft, ta có $S^2(x) = qx = g x g^{-1}$, nên có thể lấy $u = g$.

::: check chk:rphf-modules
1. Môđun nào là vật đơn vị của $\mathsf{Mod}_{K[G]}$?
2. Gọi $K_-$ là đường thẳng mà đại số Sweedler tác động lên bởi $g = -1$ và $x = 0$. Phần tử $x$ tác động như thế nào lên $P \otimes K_-$ và lên $K_- \otimes P$?
3. Đại số $K[x]$ có hai phép đối nhân: trong phép thứ nhất $x$ là nguyên thủy, còn trong phép thứ hai $x$ có kiểu nhóm. Trong mỗi trường hợp, $x$ tác động như thế nào lên $V \otimes W$?
:::
