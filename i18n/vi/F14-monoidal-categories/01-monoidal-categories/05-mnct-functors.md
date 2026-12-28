---
title: Hàm tử và phép biến đổi
source: content/F14-monoidal-categories/01-monoidal-categories/05-mnct-functors.md
source_hash: "e6cfb266"
translator: agent
reviewed_by: ""
---

Hàm tử quên từ các biểu diễn tới các không gian vectơ giữ tích tensor. Hàm tử quên từ các không gian vectơ tới các tập hợp thì không: một tensor không phải là một cặp. Nhưng mỗi cặp $(v, w)$ cho một tensor $v \otimes w$. Một ánh xạ theo một chiều như thế thường là đủ.

## Lỏng, đối lỏng và mạnh

Ta nhắc lại @def:mcc-monoidal-functor. Một hàm tử monoidal lỏng $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ có một phép biến đổi tự nhiên $\varphi_{A, B} \colon F(A) \otimes F(B) \to F(A \otimes B)$ và một cấu xạ $\varphi_0 \colon I \to F(I)$ với
$$ F(\alpha_{A, B, C}) \circ \varphi_{A \otimes B, C} \circ (\varphi_{A, B} \otimes 1) = \varphi_{A, B \otimes C} \circ (1 \otimes \varphi_{B, C}) \circ \alpha_{F(A), F(B), F(C)} , $$ {#eq:mnct-lax-assoc}
$$ F(\lambda_A) \circ \varphi_{I, A} \circ (\varphi_0 \otimes 1) = \lambda_{F(A)} , \qquad F(\rho_A) \circ \varphi_{A, I} \circ (1 \otimes \varphi_0) = \rho_{F(A)} . $$ {#eq:mnct-lax-unit}
@fig:mnct-lax vẽ các đẳng thức này. Hàm tử là monoidal mạnh nếu $\varphi_0$ và mọi $\varphi_{A, B}$ là các đẳng cấu, và ta gọi nó là một *hàm tử monoidal*. Một số sách dùng từ này cho các hàm tử lỏng.

::: figure fig:mnct-lax {fig=f14-mnct-lax width=0.95}
Các đẳng thức của một hàm tử monoidal lỏng $F$, với cách viết $FA$ cho $F(A)$ và $AB$ cho $A \otimes B$. Bên trái: ba nhân tử. Hai đường đi từ $(FA \, FB) FC$ tới $F(A(BC))$ cho cùng một ánh xạ. Bên phải: vật đơn vị. Đường đi qua $F(IA)$ cho ta phép đơn vị của $FA$. Một hàm tử đối lỏng có các mũi tên $\varphi$ và $\varphi_0$ theo chiều ngược lại.
:::

::: definition def:mnct-oplax (Hàm tử monoidal đối lỏng)
Cho $\mathcal{C}$ và $\mathcal{D}$ là các phạm trù monoidal. Một **hàm tử monoidal đối lỏng** $(F, \psi, \psi_0) \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử $F$ với một phép biến đổi tự nhiên $\psi_{A, B} \colon F(A \otimes B) \to F(A) \otimes F(B)$ và một cấu xạ $\psi_0 \colon F(I) \to I$ sao cho
$$ \alpha_{F(A), F(B), F(C)} \circ (\psi_{A, B} \otimes 1) \circ \psi_{A \otimes B, C} = (1 \otimes \psi_{B, C}) \circ \psi_{A, B \otimes C} \circ F(\alpha_{A, B, C}) , $$ {#eq:mnct-oplax-assoc}
$$ \lambda_{F(A)} \circ (\psi_0 \otimes 1) \circ \psi_{I, A} = F(\lambda_A) , \qquad \rho_{F(A)} \circ (1 \otimes \psi_0) \circ \psi_{A, I} = F(\rho_A) . $$ {#eq:mnct-oplax-unit}
:::

Phạm trù đối $\mathcal{C}^{\mathrm{op}}$ của một phạm trù monoidal là monoidal với cùng tích đó và với các ánh xạ nghịch đảo $\alpha^{-1}$, $\lambda^{-1}$ và $\rho^{-1}$. Một hàm tử đối lỏng $\mathcal{C} \to \mathcal{D}$ cũng chính là một hàm tử lỏng $\mathcal{C}^{\mathrm{op}} \to \mathcal{D}^{\mathrm{op}}$. Vậy mỗi phát biểu về hàm tử lỏng cho một phát biểu về hàm tử đối lỏng. Nếu $\varphi$ và $\varphi_0$ là các đẳng cấu, thì $(F, \varphi, \varphi_0)$ là lỏng khi và chỉ khi $(F, \varphi^{-1}, \varphi_0^{-1})$ là đối lỏng.

::: example ex:mnct-functors (Bốn hàm tử)
1. *Biểu diễn.* Hàm tử quên $\operatorname{Rep}_K(G) \to \mathsf{Vect}_K$ là monoidal. Ở đây $\varphi$ và $\varphi_0$ là các ánh xạ đồng nhất. Hàm tử $\mathsf{Vect}_K(G) \to \mathsf{Vect}_K$ quên các bậc cũng là monoidal theo cùng cách.
2. *Tập lũy thừa.* Cho $P(X)$ là tập các tập con của $X$, và với $f \colon X \to Y$, đặt $P(f)(S) = f(S)$. Với $\varphi(S, T) = S \times T$ và $\varphi_0(\ast) = \{\ast\}$, đây là một hàm tử lỏng từ $(\mathsf{Set}, \times, 1)$ tới chính nó. Nó không thể mạnh với bất kỳ ánh xạ nào khác, vì $P(1)$ có hai phần tử còn $1$ có một phần tử (@exr:mnct-power-set).
3. *Không gian vectơ tự do.* Hàm tử $X \mapsto K^{(X)}$ là monoidal từ $(\mathsf{Set}, \times, 1)$ tới $(\mathsf{Vect}_K, \otimes, K)$, theo @prop:mcc-free-strong. Ở đây $\varphi(e_x \otimes e_y) = e_{(x, y)}$.
4. *Không gian đối ngẫu.* Không gian đối ngẫu đảo chiều các mũi tên, nên nó là một hàm tử $V \mapsto V^*$ từ $\mathsf{Vect}_K^{\mathrm{op}}$ tới $\mathsf{Vect}_K$. Nó là lỏng với
$$ \varphi \colon V^* \otimes W^* \to (V \otimes W)^* , \qquad \varphi(f \otimes g)(v \otimes w) = f(v) g(w) , $$
và với đẳng cấu $\varphi_0 \colon K \to K^*$ gửi $c$ tới phép nhân với $c$. Trên các không gian hữu hạn chiều, $\varphi$ là một đẳng cấu, vì nó gửi tích của các cơ sở đối ngẫu tới cơ sở đối ngẫu. Với $V = W = K^{(\mathbb{N})}$, nó không là toàn ánh. Dạng tuyến tính $\beta$ với $\beta(e_i \otimes e_j) = 1$ khi $i = j$ và bằng $0$ trong các trường hợp khác không phải là một tổng hữu hạn của các dạng $f \otimes g$, vì ma trận của nó không có hạng hữu hạn.
:::

*Một lỗi hay gặp.* "$F$ là monoidal" không phải là một tính chất của $F$: các ánh xạ $\varphi$ và $\varphi_0$ là dữ liệu, và một hàm tử có thể có nhiều dữ liệu như vậy. Lấy hàm tử đồng nhất của $\mathsf{Vect}_K$ và một phần tử $c \neq 0$ của $K$. Khi đó $\varphi_{V, W} = c$ và $\varphi_0 = c^{-1}$, đều xem như các phép nhân, thỏa mãn @eq:mnct-lax-assoc, ở đó mỗi vế có thừa số $c^2$, và @eq:mnct-lax-unit, ở đó các thừa số triệt tiêu.

## Hợp thành

::: proposition prop:mnct-compose (Hợp thành của các hàm tử monoidal)
Cho $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ và $(G, \gamma, \gamma_0) \colon \mathcal{D} \to \mathcal{E}$ là các hàm tử monoidal lỏng. Khi đó $G \circ F$ là monoidal lỏng với
$$ \chi_{A, B} = G(\varphi_{A, B}) \circ \gamma_{F(A), F(B)} , \qquad \chi_0 = G(\varphi_0) \circ \gamma_0 . $$
Nếu $F$ và $G$ là mạnh, thì $G \circ F$ là mạnh. Nếu $(F, \psi, \psi_0)$ và $(G, \psi', \psi'_0)$ là đối lỏng, thì $G \circ F$ là đối lỏng với $\psi'_{F(A), F(B)} \circ G(\psi_{A, B})$ và $\psi'_0 \circ G(\psi_0)$.
:::

::: proof
Họ $\chi$ tự nhiên vì là hợp thành của các phép biến đổi tự nhiên. Với ba nhân tử, ta viết $\alpha'$ cho $\alpha_{F(A), F(B), F(C)}$ và $\alpha''$ cho $\alpha_{GF(A), GF(B), GF(C)}$. Tính tự nhiên của $\gamma$ đối với $\varphi_{A, B}$ và $1_{F(C)}$ cho phép ta chuyển $G(\varphi_{A, B}) \otimes 1$ sang bên trái $\gamma$:
$$ \begin{aligned} GF(\alpha) \circ \chi_{A \otimes B, C} \circ (\chi_{A, B} \otimes 1) &= G\bigl( F(\alpha) \circ \varphi_{A \otimes B, C} \circ (\varphi_{A, B} \otimes 1) \bigr) \circ \gamma_{F(A) \otimes F(B), F(C)} \circ (\gamma_{F(A), F(B)} \otimes 1) \\ &= G\bigl( \varphi_{A, B \otimes C} \circ (1 \otimes \varphi_{B, C}) \bigr) \circ G(\alpha') \circ \gamma_{F(A) \otimes F(B), F(C)} \circ (\gamma_{F(A), F(B)} \otimes 1) \\ &= G\bigl( \varphi_{A, B \otimes C} \circ (1 \otimes \varphi_{B, C}) \bigr) \circ \gamma_{F(A), F(B) \otimes F(C)} \circ (1 \otimes \gamma_{F(B), F(C)}) \circ \alpha'' \\ &= \chi_{A, B \otimes C} \circ (1 \otimes \chi_{B, C}) \circ \alpha'' . \end{aligned} $$
Bước thứ hai là @eq:mnct-lax-assoc cho $F$, bước thứ ba là cùng đẳng thức đó cho $G$, và bước cuối là tính tự nhiên của $\gamma$ đối với $1$ và $\varphi_{B, C}$. Với vật đơn vị, tính tự nhiên của $\gamma$ đối với $\varphi_0$ và @eq:mnct-lax-unit cho $F$ và cho $G$ dẫn tới
$$ \begin{aligned} GF(\lambda_A) \circ \chi_{I, A} \circ (\chi_0 \otimes 1) &= G\bigl( F(\lambda_A) \circ \varphi_{I, A} \circ (\varphi_0 \otimes 1) \bigr) \circ \gamma_{I, F(A)} \circ (\gamma_0 \otimes 1) \\ &= G(\lambda_{F(A)}) \circ \gamma_{I, F(A)} \circ (\gamma_0 \otimes 1) = \lambda_{GF(A)} . \end{aligned} $$
Đẳng thức cho $\rho$ cũng như vậy với các nhân tử đổi chỗ. Nếu mọi ánh xạ là đẳng cấu, thì $\chi$ và $\chi_0$ cũng vậy. Trường hợp đối lỏng là trường hợp lỏng cho các phạm trù đối.
:::

## Điểm của một vật

Một phần tử của một tập $X$ là một ánh xạ $1 \to X$, và một vectơ của $V$ là một ánh xạ tuyến tính $K \to V$. Trong mỗi phạm trù monoidal, ta gọi một cấu xạ $I \to A$ là một điểm của $A$.

::: proposition prop:mnct-points (Các điểm cho một hàm tử monoidal lỏng)
Cho $\mathcal{C}$ là một phạm trù monoidal nhỏ địa phương. Hàm tử $\operatorname{Hom}(I, -) \colon \mathcal{C} \to \mathsf{Set}$ là monoidal lỏng đối với tích của các tập hợp, với
$$ \varphi_{A, B}(x, y) = (x \otimes y) \circ \lambda_I^{-1} \colon I \to I \otimes I \to A \otimes B , \qquad \varphi_0(\ast) = 1_I . $$
:::

::: proof
Tính tự nhiên là luật hoán đổi: $(f \otimes g) \circ (x \otimes y) = (f \circ x) \otimes (g \circ y)$. Cho $x \colon I \to A$, $y \colon I \to B$ và $z \colon I \to C$. Một vế của @eq:mnct-lax-assoc gửi $((x, y), z)$ tới
$$ \alpha_{A, B, C} \circ ((x \otimes y) \otimes z) \circ (\lambda_I^{-1} \otimes 1_I) \circ \lambda_I^{-1} = (x \otimes (y \otimes z)) \circ \alpha_{I, I, I} \circ (\lambda_I^{-1} \otimes 1_I) \circ \lambda_I^{-1} , $$
và vế kia gửi nó tới $(x \otimes (y \otimes z)) \circ (1_I \otimes \lambda_I^{-1}) \circ \lambda_I^{-1}$. Theo tam giác và $\rho_I = \lambda_I$, ta có $(1_I \otimes \lambda_I) \circ \alpha_{I, I, I} = \lambda_I \otimes 1_I$. Vậy $\alpha_{I, I, I} \circ (\lambda_I^{-1} \otimes 1_I) = 1_I \otimes \lambda_I^{-1}$, và hai vế bằng nhau. Với vật đơn vị, $\lambda_A \circ (1_I \otimes y) \circ \lambda_I^{-1} = y$ theo tính tự nhiên của $\lambda$. Tương tự, $\rho_A \circ (x \otimes 1_I) \circ \rho_I^{-1} = x$, và ở đây lại có $\rho_I = \lambda_I$.
:::

Với các $K$-không gian, đây là hàm tử quên tới các tập hợp với $\varphi(v, w) = v \otimes w$. Với các biểu diễn, các điểm của $V$ là các vectơ bất biến, tức là các vectơ có $gv = v$ với mọi $g$. Mệnh đề nói rằng $v \otimes w$ bất biến nếu $v$ và $w$ bất biến.

## Phép biến đổi

::: definition def:mnct-monoidal-transformation (Phép biến đổi tự nhiên monoidal)
Cho $(F, \varphi, \varphi_0)$ và $(G, \gamma, \gamma_0)$ là các hàm tử monoidal lỏng từ $\mathcal{C}$ tới $\mathcal{D}$. Một **phép biến đổi tự nhiên monoidal** $\theta \colon F \Rightarrow G$ là một phép biến đổi tự nhiên với
$$ \theta_{A \otimes B} \circ \varphi_{A, B} = \gamma_{A, B} \circ (\theta_A \otimes \theta_B) , \qquad \theta_I \circ \varphi_0 = \gamma_0 $$ {#eq:mnct-transformation}
với mọi vật $A$ và $B$.
:::

Hợp thành của hai phép biến đổi tự nhiên monoidal là monoidal, và nếu mỗi $\theta_A$ là một đẳng cấu, thì $\theta^{-1}$ là monoidal. Với khẳng định thứ nhất, áp dụng @eq:mnct-transformation với phép biến đổi này rồi với phép biến đổi kia. Với khẳng định thứ hai, hợp thành @eq:mnct-transformation với $\theta_{A \otimes B}^{-1}$ và với $\theta_A^{-1} \otimes \theta_B^{-1}$.

::: example ex:mnct-transformations (Hai phép biến đổi)
1. Các ánh xạ $X \to P(X)$, $x \mapsto \{x\}$, lập thành một phép biến đổi tự nhiên monoidal từ hàm tử đồng nhất tới hàm tử tập lũy thừa, vì $\{x\} \times \{y\} = \{(x, y)\}$.
2. Cho $F$ là hàm tử đồng nhất của $\mathsf{Vect}_K$ với $\varphi = c$ và $\varphi_0 = c^{-1}$, như trong lỗi hay gặp ở trên, và cho $G$ là hàm tử đồng nhất với các ánh xạ đồng nhất. Phép nhân với $t \in K$ là một phép biến đổi tự nhiên $F \Rightarrow G$. Các đẳng thức @eq:mnct-transformation nói rằng $tc = t^2$ và $t c^{-1} = 1$. Vậy $t = c$ là nghiệm duy nhất. Nó là một đẳng cấu, vì $c \neq 0$. Vậy các cấu trúc trong lỗi hay gặp ấy khác nhau với các $c$ khác nhau, nhưng tất cả đều đẳng cấu với $G$.
:::

::: check chk:mnct-functors
1. Hàm tử $F(V) = V \oplus V$ trên các $K$-không gian hữu hạn chiều có $F(V) \otimes F(W)$ với số chiều $4mn$ và $F(V \otimes W)$ với số chiều $2mn$ khi $\dim V = m$ và $\dim W = n$. $F$ có là monoidal mạnh với một $\varphi$ nào đó không? Nó có là monoidal lỏng với một $\varphi$ nào đó không?
2. Một điểm của một không gian $G$-phân bậc là gì?
3. Với hàm tử không gian vectơ tự do $F$ và hàm tử quên $U$, mô tả $\chi_{X, Y}$ của hợp thành $U \circ F$ trên một cặp phần tử.
:::
