---
title: "Toán tử của một hệ"
source: content/N16-ergodic-theory/01-measure-preserving/07-mps-koopman.md
source_hash: "009b986b"
translator: agent
reviewed_by: ""
---

Ánh xạ $f \mapsto f \circ T$ là tuyến tính, dù $T$ là gì đi nữa. Trong mục này $L^2 = L^2(X, \mu)$ gồm các hàm phức và có tích vô hướng $\langle f, g \rangle = \int f \overline{g} \, d\mu$.

::: definition def:mps-koopman (Toán tử Koopman)
**Toán tử Koopman** của hệ $(X, \mathcal{B}, \mu, T)$ là $U_T : L^2 \to L^2$, $U_T f = f \circ T$.
:::

Theo @prop:mps-integral nó được xác định tốt trên các lớp hàm và $\langle U_T f, U_T g \rangle = \langle f, g \rangle$. Vậy $U_T$ là một phép đẳng cự. Với các phép quay và các ánh xạ của xuyến ta biết nó hoàn toàn, vì nó đưa sóng tới sóng:

- với phép quay theo $\alpha$, $U_T e_n = e^{2 \pi i n \alpha} e_n$, nên mỗi sóng là một hàm riêng;
- với ánh xạ nhân đôi, $U_T e_n = e_{2n}$;
- với ánh xạ con mèo có ma trận $A$, $U_T e_k = e_{A^{\mathsf T} k}$.

Toán tử thứ nhất và toán tử thứ ba hoán vị cơ sở gồm các sóng, sai khác các thừa số có môđun $1$, nên chúng là unita. Toán tử thứ hai không toàn ánh, vì $e_1$ trực giao với miền giá trị của nó. Nếu một ánh xạ của khoảng bảo toàn $m$, thì @prop:mps-transfer nói rằng $\langle U_T f, g \rangle = \langle f, \mathcal{L} g \rangle$, nên $\mathcal{L}$ là toán tử liên hợp của $U_T$. Với ánh xạ nhân đôi, $\mathcal{L} g(y) = \frac12 \left( g(\frac y2) + g(\frac{y+1}{2}) \right)$.

::: proposition prop:mps-koopman (Unita và khả nghịch)
1. Nếu $T$ khả nghịch sai khác một tập không, thì $U_T$ là unita.
2. Nếu $(X, \mathcal{B}, \mu)$ là chuẩn và $U_T$ là unita, thì $T$ khả nghịch sai khác một tập không.
:::

Để chứng minh phần 2, ta cần một bổ đề về ánh xạ ngược.

::: lemma lem:mps-inverse (Ánh xạ ngược đo được)
Cho $X_0$ là một tập con Borel của một không gian mêtric compact $K$, và cho $\mu$ là một độ đo hữu hạn trên các tập Borel của tập con này. Cho $\theta : X_0 \to L$ là một đơn ánh đo được Borel vào một không gian mêtric compact $L$. Khi đó có một tập Borel $X_1 \subseteq X_0$ với $\mu(X_0 \setminus X_1) = 0$ sao cho $\theta(X_1)$ là một tập Borel và $\theta^{-1} : \theta(X_1) \to X_1$ đo được Borel.
:::

::: proof
Cho $y_1, y_2, \dots$ là một dãy trù mật trong $L$, và cho $d$ là mêtric của $L$. Ánh xạ $\theta$ liên tục trên một tập $C$ nếu mọi hàm $h_j(x) = d(\theta(x), y_j)$ liên tục trên $C$. Thật vậy, cho $x_n \to x$ trong $C$ và chọn $j$ với $h_j(x) < \varepsilon$. Khi đó $h_j(x_n) < \varepsilon$ với $n$ lớn, và $d(\theta(x_n), \theta(x)) < 2 \varepsilon$.

Cố định $n$. Theo @prop:rmk-lusin mỗi $h_j$, với giá trị $0$ bên ngoài $X_0$, bằng một hàm liên tục trên $K$ bên ngoài một tập có độ đo nhỏ hơn $2^{-n-j}$. Vậy mọi $h_j$ liên tục trên một tập Borel mà phần bù của nó trong $X_0$ có độ đo nhỏ hơn $2^{-n}$. Theo @thm:rmk-regular tập này chứa một tập compact $C_n$ với $\mu(X_0 \setminus C_n) < 2^{-n}$. Đặt $K_n = C_1 \cup \dots \cup C_n$. Ánh xạ $\theta$ liên tục trên $K_n$, vì nó liên tục trên hữu hạn tập đóng có hợp là tập này. Tập $X_1 = \bigcup_n K_n$ có độ đo toàn phần trong $X_0$.

Cho $F \subseteq K$ đóng. Khi đó $\theta(F \cap X_1) = \bigcup_n \theta(F \cap K_n)$ là một hợp đếm được các tập compact, nên nó là một tập Borel. Với $F = K$ đây là khẳng định thứ nhất. Tập $\theta(F \cap X_1)$ là nghịch ảnh của $F \cap X_1$ qua $\theta^{-1}$, và các tập $F \cap X_1$ sinh ra các tập Borel của $X_1$. Vậy $\theta^{-1}$ đo được.
:::

Theo một định lý của Lusin và Souslin, ảnh của mỗi tập Borel qua một đơn ánh Borel là một tập Borel [@kechris1995]. Ta không cần kết quả mạnh hơn này.

::: proof (của @prop:mps-koopman)
1. Ánh xạ ngược $S$ của $T$ trên $X'$ bảo toàn $\mu$, nên $U_S$ được xác định, và $U_T U_S = U_S U_T = 1$. Một phép đẳng cự có nghịch đảo là unita.
2. Cho $B_1, B_2, \dots$ là một dãy các tập trong $\mathcal{B}$ tách các điểm của $X$. Toán tử $U_T$ là toàn ánh, nên với mỗi $n$ có một hàm $f_n$ với $f_n \circ T = 1_{B_n}$ hầu khắp nơi. Gọi $X_0$ là tập có độ đo $1$ mà trên đó mọi đẳng thức này đều đúng. Nếu $x, x' \in X_0$ và $Tx = Tx'$, thì $x$ và $x'$ nằm trong cùng các tập $B_n$, nên $x = x'$. Vậy $T$ là đơn ánh trên $X_0$. Theo @lem:mps-inverse có một tập $X_1 \subseteq X_0$ có độ đo $1$ sao cho $TX_1$ đo được và $T : X_1 \to TX_1$ có một ánh xạ ngược đo được $S$.

   Với $E \subseteq X_1$ đo được, tập $TE = S^{-1}E$ đo được, và $\mu(TE) = \mu(T^{-1}(TE)) = \mu(E)$, vì $T^{-1}(TE) \cap X_1 = E$. Vậy $TX_1$ có độ đo $1$, và $S$ bảo toàn $\mu$. Đặt $Z_0 = X_1 \cap TX_1$ và $Z_{k+1} = Z_k \cap T^{-1}Z_k \cap S^{-1}Z_k$. Mọi tập này có độ đo $1$, và $X' = \bigcap_k Z_k$ cũng vậy. Nếu $x \in X'$, thì $Tx$ và $Sx$ nằm trong mỗi $Z_k$, nên nằm trong $X'$. Trên $X'$ ta có $S(Tx) = x$ và $T(Sx) = x$. Vậy $T$ là một song ánh của $X'$ với ánh xạ ngược đo được $S$.
:::

Phần 2 sai nếu bỏ từ “chuẩn”. Cho $X = \{0, 1\}$ với $\mathcal{B} = \{ \emptyset, X \}$ và $\mu(X) = 1$, và cho $T$ là ánh xạ hằng tới $0$. Nó đo được và bảo toàn $\mu$. Không gian $L^2$ chỉ có các hằng số, nên $U_T = 1$ là unita. Nhưng tập duy nhất có độ đo $1$ là $X$, và $T$ không đơn ánh trên tập này.

::: check chk:mps-koopman
1. Cho $T$ là ánh xạ nhân đôi. Tính $\mathcal{L} e_n$ trong hai trường hợp $n$ chẵn và lẻ.
2. Chứng minh rằng $U_T(fg) = U_T f \cdot U_T g$ với $f$ và $g$ bị chặn. Toán tử $-U_T$ có phải là một toán tử Koopman không?
3. Toán tử $U_T$ có là unita không với phép dịch Bernoulli một phía và với phép dịch Bernoulli hai phía?
:::
