---
title: "Đối đại số của một hàm tử thớ"
source: content/F14-monoidal-categories/11-tannakian-categories/04-tnag-coalgebra.md
source_hash: "0ea11971"
translator: agent
reviewed_by: ""
---

Lấy phạm trù các không gian hữu hạn chiều $V$ cùng với một ánh xạ tuyến tính $N$ thỏa mãn $N^2 = 0$. Gọi $\omega$ là hàm tử quên $N$. Chỉ từ phạm trù này và $\omega$, ta có thể tìm ra đại số ẩn trong phạm trù này không?

Hãy tìm các họ ánh xạ tuyến tính $\theta_V \colon V \to V$ giao hoán với mọi cấu xạ. Vật $P = K^2$ với $N p = q$, $N q = 0$ có một vectơ đặc biệt: với mỗi $V$ và $v \in V$, có đúng một cấu xạ $P \to V$ với $p \mapsto v$. Vậy $\theta$ được xác định bởi $\theta_P(p) = \alpha p + \beta q$, và $\theta_V = \alpha + \beta N$. Các họ này lập thành đại số $K[N]/(N^2)$. Không gian đối ngẫu của nó là một đối đại số $B$ với cơ sở $1, x$, trong đó $1$ có kiểu nhóm và $x$ là nguyên thủy. Một đối tác động $\rho(v) = v \otimes 1 + N v \otimes x$ của $B$ là một ánh xạ $N$ với $N^2 = 0$. Vậy phạm trù này là phạm trù các đối môđun trên một đối đại số có số chiều 2.

Với một phạm trù lớn hơn, không có một vật $P$ riêng lẻ nào là đủ, và ta lấy hợp của các đối đại số.

::: theorem thm:tnag-coalgebra (Đối đại số của một hàm tử khớp và trung thành)
Cho $K$ là một trường bất kỳ. Cho $\mathcal{C}$ là một phạm trù abel $K$-tuyến tính mà các lớp đẳng cấu của các vật lập thành một tập hợp. Cho $\omega \colon \mathcal{C} \to \mathsf{Vect}_K$ là một hàm tử khớp, trung thành và $K$-tuyến tính có các giá trị hữu hạn chiều. Khi đó có một đối đại số $B$ trên $K$ và các đối tác động tự nhiên $\rho_X \colon \omega(X) \to \omega(X) \otimes B$ sao cho:

1. Hàm tử $X \mapsto (\omega(X), \rho_X)$ là một tương đương từ $\mathcal{C}$ đến phạm trù các $B$-đối môđun phải hữu hạn chiều.
2. Với mỗi không gian vectơ $V$, ánh xạ
$$ \operatorname{Hom}_K(B, V) \to \operatorname{Nat}(\omega, \omega \otimes V) , \qquad u \mapsto (1 \otimes u) \circ \rho , $$ {#eq:tnag-universal}
là song ánh.
:::

Ở đây $\omega \otimes V$ là hàm tử $X \mapsto \omega(X) \otimes V$. Theo phần 2, cặp $(B, \rho)$ là duy nhất sai khác một đẳng cấu tuyến tính duy nhất. Đẳng cấu này là một đẳng cấu đối đại số, vì $(\rho \otimes 1) \rho = (1 \otimes \Delta) \rho$ và $(1 \otimes \varepsilon) \rho = 1$ xác định $\Delta$ và $\varepsilon$.

*Kế hoạch của chứng minh.* Ta cắt $\mathcal{C}$ thành các mảnh $\langle X \rangle$. Trong mỗi mảnh, ta tìm một vật $P_X$ với một vectơ đặc biệt, như trong ví dụ. Khi đó, theo @lem:rgpv-generator, mảnh ấy là một phạm trù các môđun trên một đại số hữu hạn chiều $A_X$, và $B$ là hợp của các đối đại số $A_X^*$.

## Một vật

Với một vật $X$, gọi $\langle X \rangle$ là phạm trù con đầy đủ gồm các *thương con* của các tổng hữu hạn $X^m$, tức là gồm các vật đẳng cấu với một thương của một vật con của một $X^m$ nào đó. Phạm trù con này đóng với phép lấy vật con, phép lấy thương và phép lấy tổng hữu hạn. Vậy nó là phạm trù abel, và phép nhúng của nó vào $\mathcal{C}$ là khớp.

Ta dùng một số tính chất của $\omega$. Mọi không gian $\operatorname{Hom}(X, Y)$ đều hữu hạn chiều, vì $\omega$ là trung thành. Nếu $\omega(Z) = 0$ thì $1_Z = 0$ và $Z = 0$. Theo @lem:rgpv-length, mỗi vật có độ dài hữu hạn. Hàm tử $\omega$ là khớp, nên nó bảo toàn hạt nhân, ảnh, nghịch ảnh của các vật con và giao của hai vật con. Với $P \subseteq Z$, ta xem $\omega(P)$ như một không gian con của $\omega(Z)$. Nếu $\omega(P) = \omega(Z)$ thì $\omega(Z/P) = 0$ và $P = Z$.

::: lemma lem:tnag-generator (Một vật với một vectơ đặc biệt)
Cho $\mathcal{C}$ và $\omega$ như trong @thm:tnag-coalgebra. Với mỗi vật $X$, có một vật $P_X$ của $\langle X \rangle$ và một vectơ $p_X \in \omega(P_X)$ sao cho với mọi $Y$ trong $\langle X \rangle$, ánh xạ
$$ \operatorname{Hom}(P_X, Y) \to \omega(Y) , \qquad f \mapsto \omega(f)(p_X) , $$ {#eq:tnag-special-vector}
là song ánh. Vật $P_X$ là một vật sinh xạ ảnh của $\langle X \rangle$.
:::

::: proof
*Vật $P_X$.* Cho $e_1, \dots, e_n$ là một cơ sở của $\omega(X)$. Khi đó $\omega(X^n) = \omega(X)^n$ là không gian $\operatorname{End}_K(\omega(X))$, trong đó $u$ tương ứng với $(u(e_1), \dots, u(e_n))$. Mỗi vectơ $v = \sum_i \lambda_i e_i$ cho ta cấu xạ $\operatorname{ev}_v = \sum_i \lambda_i \operatorname{pr}_i \colon X^n \to X$, và $\omega(\operatorname{ev}_v)(u) = u(v)$. Nếu hai vật con $P$ và $P'$ của $X^n$ thỏa mãn $1 \in \omega(P)$ và $1 \in \omega(P')$ thì $P \cap P'$ cũng có tính chất ấy. Vì $X^n$ có độ dài hữu hạn nên có một vật con nhỏ nhất có tính chất ấy. Ta gọi vật con này là $P_X$, và đặt $p_X = 1$.

*Đơn ánh.* Giả sử $\omega(f)(p_X) = 0$. Khi đó $p_X \in \omega(\ker f)$. Vì $P_X$ là nhỏ nhất nên $\ker f = P_X$ và $f = 0$.

*Toàn ánh.* Trước hết xét $Y = X^m$ và $w = (w_1, \dots, w_m) \in \omega(X)^m$. Cấu xạ $(\operatorname{ev}_{w_1}, \dots, \operatorname{ev}_{w_m})$, thu hẹp lên $P_X$, đưa $1$ đến $w$. Tiếp theo xét $Y \subseteq X^m$ và $w \in \omega(Y)$. Có một cấu xạ $f \colon P_X \to X^m$ với $\omega(f)(p_X) = w$. Vật con $f^{-1}(Y)$ của $P_X$ có $p_X \in \omega(f^{-1}(Y))$, nên nó là $P_X$. Do đó $f$ có đích là $Y$. Cuối cùng xét $Y$ là một thương của $Y' \subseteq X^m$. Một vectơ $w \in \omega(Y)$ là ảnh của một vectơ trong $\omega(Y')$, và ta lấy hợp thành của cấu xạ $P_X \to Y'$ ứng với vectơ sau và của $Y' \to Y$.

Vậy $\operatorname{Hom}(P_X, -) \cong \omega$ trên $\langle X \rangle$. Hàm tử này là khớp và trung thành, tức là $P_X$ là xạ ảnh và là một vật sinh.
:::

Với $X = (K^2, N)$ trong ví dụ, $P_X$ là không gian con của $\operatorname{End}(K^2)$ sinh bởi các ma trận $1$ và $N$.

::: lemma lem:tnag-pieces (Đại số của một mảnh)
Gọi $A_X = \operatorname{End}(\omega|_{\langle X \rangle})$ là đại số các tự đồng cấu tự nhiên của $\omega$ trên $\langle X \rangle$.

1. Ánh xạ $a \mapsto a_{P_X}(p_X)$ là một đẳng cấu không gian vectơ $A_X \to \omega(P_X)$. Nói riêng, $A_X$ hữu hạn chiều.
2. Hàm tử $Y \mapsto \omega(Y)$ là một tương đương từ $\langle X \rangle$ đến phạm trù các $A_X$-môđun trái hữu hạn chiều.
3. Với mỗi không gian vectơ $V$, mỗi phép biến đổi tự nhiên $\omega|_{\langle X \rangle} \to \omega|_{\langle X \rangle} \otimes V$ có dạng $w \mapsto \sum_i a_i(w) \otimes v_i$ với đúng một phần tử $\sum_i a_i \otimes v_i$ của $A_X \otimes V$.
4. Nếu $\langle X \rangle \subseteq \langle X' \rangle$ thì phép thu hẹp $A_{X'} \to A_X$ là toàn ánh.
:::

::: proof
*Phần 1 và phần 3.* Viết $P = P_X$ và $p = p_X$. Theo @eq:tnag-special-vector và bổ đề Yoneda, một phép biến đổi tự nhiên $\theta \colon \omega \to \omega \otimes V$ trên $\langle X \rangle$ được cho bởi phần tử $\theta_P(p)$ của $\omega(P) \otimes V$, và mỗi phần tử đều xuất hiện. Với $V = K$, đây là phần 1. Phép biến đổi trong phần 3 có phần tử tương ứng là $\sum_i a_i(p) \otimes v_i$. Vậy phần 3 suy ra từ phần 1.

*Phần 2.* Theo @lem:rgpv-generator, hàm tử $\operatorname{Hom}(P, -)$ là một tương đương từ $\langle X \rangle$ đến phạm trù các môđun trái hữu hạn chiều trên $\operatorname{End}(P)^{\mathrm{op}}$. Với $a \in A_X$, gọi $f_a \in \operatorname{End}(P)$ là cấu xạ với $\omega(f_a)(p) = a(p)$. Khi đó $(ab)(p) = a(\omega(f_b)(p)) = \omega(f_b)(a(p)) = \omega(f_b f_a)(p)$. Vậy $f_{ab} = f_b f_a$, và $a \mapsto f_a$ là một đẳng cấu đại số $A_X \to \operatorname{End}(P)^{\mathrm{op}}$. Với $h \colon P \to Y$, ta có $a(\omega(h)(p)) = \omega(h f_a)(p)$. Vậy đẳng cấu $\operatorname{Hom}(P, Y) \cong \omega(Y)$ tương thích với các tác động.

*Phần 4.* Vật $P$ thuộc $\langle X' \rangle$. Không gian con $A_{X'} p$ của $\omega(P)$ là một môđun con trên $A_{X'}$. Theo phần 2 cho $X'$, không gian con ấy là $\omega(Q)$ với một vật con $Q$ của $P$. Vì $p \in \omega(Q)$ nên $Q = P$. Vậy $A_{X'} p = \omega(P)$, và theo phần 1, mỗi phần tử của $A_X$ là thu hẹp của một phần tử của $A_{X'}$.
:::

## Hợp của các mảnh

*Chứng minh của @thm:tnag-coalgebra.* *Bước 1: một mảnh.* Đặt $B_X = A_X^*$. Đây là một đối đại số hữu hạn chiều với $B_X^* = A_X$: phép đối nhân là đối ngẫu của phép nhân của $A_X$. Theo @prop:rphf-dual-modules, các $A_X$-môđun trái hữu hạn chiều là các $B_X$-đối môđun phải, với $a(w) = \sum w_0 \, a(w_1)$. Vậy phần 2 của @lem:tnag-pieces cho ta các đối tác động tự nhiên $\rho^X \colon \omega(Y) \to \omega(Y) \otimes B_X$ với $Y$ trong $\langle X \rangle$, và $\langle X \rangle$ tương đương với phạm trù các $B_X$-đối môđun hữu hạn chiều. Vì $\operatorname{Hom}_K(B_X, V) = A_X \otimes V$ nên phần 3 nói rằng mỗi phép biến đổi tự nhiên $\omega \to \omega \otimes V$ trên $\langle X \rangle$ là $(1 \otimes u) \rho^X$ với đúng một ánh xạ tuyến tính $u \colon B_X \to V$.

*Bước 2: lấy hợp.* Viết $X \leq X'$ nếu $\langle X \rangle \subseteq \langle X' \rangle$. Khi đó $X, X' \leq X \oplus X'$. Với $X \leq X'$, đối ngẫu của đồng cấu toàn ánh $A_{X'} \to A_X$ là một ánh xạ đối đại số đơn ánh $B_X \to B_{X'}$. Ánh xạ này đưa $\rho^X$ đến $\rho^{X'}$ trên $\langle X \rangle$, vì cả hai cho ta cùng một tác động của $A_{X'}$. Ta xem ánh xạ này như một phép nhúng. Các đối đại số $B_X$, với một $X$ lấy từ mỗi lớp đẳng cấu, lập thành một hệ có hướng, và các chỉ số của hệ này lập thành một tập hợp. Hợp $B$ của hệ này là một đối đại số với các đối đại số con $B_X$, và các đối tác động $\rho^X$ với mọi $X$ thỏa mãn $Y \in \langle X \rangle$ cho ta một đối tác động chung $\rho_Y \colon \omega(Y) \to \omega(Y) \otimes B$.

*Bước 3: phần 2.* Một phép biến đổi tự nhiên $\theta \colon \omega \to \omega \otimes V$ cũng chính là một phép biến đổi tự nhiên $\theta^X$ trên mỗi $\langle X \rangle$ sao cho $\theta^{X'}$ thu hẹp thành $\theta^X$ khi $X \leq X'$. Theo bước 1, chúng là các ánh xạ tuyến tính $u_X \colon B_X \to V$ sao cho $u_{X'}$ thu hẹp thành $u_X$. Các họ $u_X$ như vậy chính là các ánh xạ tuyến tính $u \colon B \to V$.

*Bước 4: phần 1.* Hàm tử này là trung thành vì $\omega$ là trung thành. Cho $f \colon \omega(Y) \to \omega(Y')$ là một ánh xạ giữa các $B$-đối môđun, và đặt $X = Y \oplus Y'$. Cả hai đối tác động đều có giá trị trong $\omega(-) \otimes B_X$, và $B_X \to B$ là đơn ánh. Vậy $f$ là một ánh xạ giữa các $B_X$-đối môđun, và theo bước 1, nó đến từ một cấu xạ $Y \to Y'$. Hàm tử này là đầy đủ. Bây giờ cho $W$ là một $B$-đối môđun hữu hạn chiều. Đối môđun này có hữu hạn hệ số ma trận, nên tất cả chúng cùng thuộc một $B_X$. Khi đó $W$ là một $B_X$-đối môđun, và theo bước 1, nó đẳng cấu với $\omega(Y)$ với một $Y$ nào đó trong $\langle X \rangle$.

::: example ex:tnag-nilpotent (Tất cả các ánh xạ lũy linh)
Gọi $\mathcal{C}$ là phạm trù các cặp $(V, N)$ với $V$ hữu hạn chiều và $N$ lũy linh. Gọi $X_n$ là không gian với cơ sở $p, Np, \dots, N^{n - 1} p$ và $N^n p = 0$. Khi đó $\langle X_n \rangle$ gồm các cặp với $N^n = 0$, và $P_{X_n} \cong X_n$ với vectơ $p$. Vậy $A_{X_n} = K[N]/(N^n)$. Đối ngẫu $B_{X_n}$ của đại số này có cơ sở $d_0, \dots, d_{n - 1}$ đối ngẫu với $1, N, \dots, N^{n - 1}$, với $\Delta(d_k) = \sum_i d_i \otimes d_{k - i}$. Hợp $B$ là đối đại số các lũy thừa chia trong @ex:hpfm-coalgebras, và
$$ \rho(v) = \sum_i N^i v \otimes d_i . $$ {#eq:tnag-nilpotent-coaction}
@fig:tnag-coalgebra cho thấy các mảnh đầu tiên.
:::

::: figure fig:tnag-coalgebra {fig=f14-tnag-coalgebra width=0.95}
Các mảnh của phạm trù các ánh xạ lũy linh. Bên trái: $\langle X_1 \rangle \subset \langle X_2 \rangle \subset \langle X_3 \rangle$, với $N$ được vẽ bằng các mũi tên giữa các vectơ cơ sở. Ở giữa: các đại số lớn dần và các phép thu hẹp là toàn ánh. Bên phải: mỗi đối đại số đối ngẫu được chứa trong đối đại số tiếp theo.
:::

::: check chk:tnag-coalgebra
1. Cho $\mathcal{C}$ là phạm trù các không gian hữu hạn chiều và $\omega(V) = V \otimes K^2$. Bạn được đối đại số $B$ nào? Với $X = K$ thì $P_X$ là gì?
2. Đối đại số nào ứng với phạm trù các không gian hữu hạn chiều phân bậc theo $\mathbb{Z}$?
:::
