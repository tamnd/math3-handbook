---
title: Phép ngặt hóa
source: content/F14-monoidal-categories/02-coherence/04-mlch-strictification.md
source_hash: "a2789650"
translator: agent
reviewed_by: ""
---

Ta có một phạm trù ngặt $\mathcal{E}(\mathcal{C})$ và một ứng viên cho một hàm tử tới nó, $A \mapsto A \otimes -$. Với một vị nhóm $M$, ánh xạ $a \mapsto L_a$ là một đẳng cấu. Ở đây ta được gì?

## Định lý

::: theorem thm:mlch-strictification (Phép ngặt hóa)
Cho $\mathcal{C}$ là một phạm trù monoidal. Với một vật $A$ và một cấu xạ $f \colon A \to B$, đặt
$$ \Lambda(A) = (A \otimes - , \, \alpha_{A, -, -}) , \qquad \Lambda(f)_X = f \otimes 1_X . $$
Với các ánh xạ $\varphi_{A, B} \colon \Lambda(A) \otimes \Lambda(B) \to \Lambda(A \otimes B)$ và $\varphi_0 \colon 1 \to \Lambda(I)$ cho tại $X$ bởi
$$ (\varphi_{A, B})_X = \alpha_{A, B, X}^{-1} , \qquad (\varphi_0)_X = \lambda_X^{-1} , $$ {#eq:mlch-lambda-structure}
$\Lambda \colon \mathcal{C} \to \mathcal{E}(\mathcal{C})$ là một tương đương monoidal. Nói riêng, mỗi phạm trù monoidal tương đương monoidal với một phạm trù monoidal ngặt.
:::

Kế hoạch của chứng minh có bốn bước:

1. $\Lambda(A)$ là một tự hàm tử môđun, theo ngũ giác và định lý Kelly.
2. $\varphi$ và $\varphi_0$ là các cấu xạ của $\mathcal{E}(\mathcal{C})$ và thỏa mãn các quy tắc của một hàm tử monoidal.
3. $\Lambda$ là đầy đủ và trung thành, vì một cấu xạ của $\mathcal{E}(\mathcal{C})$ được xác định bởi giá trị của nó tại $I$.
4. Mỗi $(F, \gamma)$ đẳng cấu với $\Lambda(F(I))$.

@fig:mlch-strictify cho thấy ý tưởng của Bước 3 và 4: giá trị tại $I$ dẫn trở lại $\mathcal{C}$.

::: figure fig:mlch-strictify {fig=f14-mlch-strictify width=0.95}
Chứng minh vẽ thành một hình vuông gồm các hàm tử, và cùng hình vuông đó cho một vật $A$. Hàm tử $\Lambda$ ở trên gửi $A$ tới phép nhân với $A$ từ bên trái. Mũi tên bên trái là đồng nhất, và mũi tên bên phải lấy giá trị tại $I$. Hình vuông giao hoán sai khác đẳng cấu $\rho_A \colon A \otimes I \to A$.
:::

::: proof
*Bước 1.* Với $F = A \otimes -$ và $\gamma_{X, Y} = \alpha_{A, X, Y}$, quy tắc @eq:mlch-module-pentagon là
$$ (1_A \otimes \alpha_{X, Y, Z}) \circ \alpha_{A, X \otimes Y, Z} \circ (\alpha_{A, X, Y} \otimes 1_Z) = \alpha_{A, X, Y \otimes Z} \circ \alpha_{A \otimes X, Y, Z} , $$
tức ngũ giác cho $A$, $X$, $Y$, $Z$. Quy tắc @eq:mlch-module-unit là $(1_A \otimes \rho_X) \circ \alpha_{A, X, I} = \rho_{A \otimes X}$, đẳng thức thứ hai của @thm:mnct-kelly. Với $f \colon A \to B$, quy tắc @eq:mlch-module-morphism là $(f \otimes 1_{X \otimes Y}) \circ \alpha_{A, X, Y} = \alpha_{B, X, Y} \circ ((f \otimes 1_X) \otimes 1_Y)$, tức tính tự nhiên của $\alpha$. Vậy $\Lambda$ là một hàm tử tới $\mathcal{E}(\mathcal{C})$.

*Bước 2.* Ta làm việc với các ánh xạ nghịch đảo $\psi_{A, B} = \varphi_{A, B}^{-1}$ và $\psi_0 = \varphi_0^{-1}$, nên
$$ (\psi_{A, B})_X = \alpha_{A, B, X} \colon (A \otimes B) \otimes X \to A \otimes (B \otimes X) , \qquad (\psi_0)_X = \lambda_X \colon I \otimes X \to X . $$
Chúng tự nhiên theo $X$, và $\psi_{A, B}$ tự nhiên theo $A$ và $B$. Chúng có là các cấu xạ của $\mathcal{E}(\mathcal{C})$ không? Theo @eq:mlch-module-product, vật $\Lambda(A) \otimes \Lambda(B)$ có ánh xạ cấu trúc $(1_A \otimes \alpha_{B, X, Y}) \circ \alpha_{A, B \otimes X, Y}$. Vậy quy tắc @eq:mlch-module-morphism cho $\psi_{A, B}$ là
$$ \alpha_{A, B, X \otimes Y} \circ \alpha_{A \otimes B, X, Y} = (1_A \otimes \alpha_{B, X, Y}) \circ \alpha_{A, B \otimes X, Y} \circ (\alpha_{A, B, X} \otimes 1_Y) , $$
tức ngũ giác cho $A$, $B$, $X$, $Y$. Quy tắc cho $\psi_0$ là $\lambda_{X \otimes Y} \circ \alpha_{I, X, Y} = \lambda_X \otimes 1_Y$, đẳng thức thứ nhất của @thm:mnct-kelly.

Tiếp theo ta kiểm tra các đẳng thức của @def:mcc-monoidal-functor. Mọi ánh xạ trong đó là đẳng cấu và $\mathcal{E}(\mathcal{C})$ là ngặt, nên ta có thể lấy nghịch đảo của cả hai vế. Đẳng thức thứ nhất trở thành
$$ (\psi_{A, B} \otimes 1) \circ \psi_{A \otimes B, C} = (1 \otimes \psi_{B, C}) \circ \psi_{A, B \otimes C} \circ \Lambda(\alpha_{A, B, C}) . $$
Tại $X$, thừa số $\psi_{A, B} \otimes 1$ là $\alpha_{A, B, C \otimes X}$, và $1 \otimes \psi_{B, C}$ là $1_A \otimes \alpha_{B, C, X}$, theo công thức cho $\theta \otimes \kappa$ trong @prop:mlch-endofunctors-strict. Vậy đẳng thức tại $X$ là
$$ \alpha_{A, B, C \otimes X} \circ \alpha_{A \otimes B, C, X} = (1_A \otimes \alpha_{B, C, X}) \circ \alpha_{A, B \otimes C, X} \circ (\alpha_{A, B, C} \otimes 1_X) , $$
tức ngũ giác cho $A$, $B$, $C$, $X$. Hai đẳng thức cho vật đơn vị trở thành $(\psi_0 \otimes 1) \circ \psi_{I, A} = \Lambda(\lambda_A)$ và $(1 \otimes \psi_0) \circ \psi_{A, I} = \Lambda(\rho_A)$. Tại $X$ chúng là
$$ \lambda_{A \otimes X} \circ \alpha_{I, A, X} = \lambda_A \otimes 1_X , \qquad (1_A \otimes \lambda_X) \circ \alpha_{A, I, X} = \rho_A \otimes 1_X . $$
Đẳng thức đầu là một đẳng thức của @thm:mnct-kelly, và đẳng thức sau là tam giác. Vậy $(\Lambda, \varphi, \varphi_0)$ là một hàm tử monoidal mạnh.

*Bước 3.* Cho $f, g \colon A \to B$ với $\Lambda(f) = \Lambda(g)$. Khi đó $f \otimes 1_I = g \otimes 1_I$. Tính tự nhiên của $\rho$ nói rằng $f \circ \rho_A = \rho_B \circ (f \otimes 1_I)$, và $\rho_A$ là một đẳng cấu. Vậy $f = g$, và $\Lambda$ là trung thành. Bây giờ cho $\theta \colon \Lambda(A) \to \Lambda(B)$ là một cấu xạ của $\mathcal{E}(\mathcal{C})$. Đặt $f = \rho_B \circ \theta_I \circ \rho_A^{-1}$. Lại theo tính tự nhiên của $\rho$, $\rho_B \circ (f \otimes 1_I) = f \circ \rho_A = \rho_B \circ \theta_I$. Vậy $\Lambda(f)$ và $\theta$ có cùng giá trị tại $I$. Theo @lem:mlch-value chúng bằng nhau, và $\Lambda$ là đầy đủ.

*Bước 4.* Cho $(F, \gamma)$ là một tự hàm tử môđun. Ta khẳng định rằng
$$ \tau_Y = F(\lambda_Y) \circ \gamma_{I, Y} \colon F(I) \otimes Y \to F(I \otimes Y) \to F(Y) $$
là một đẳng cấu $\Lambda(F(I)) \to (F, \gamma)$. Đó là một đẳng cấu tự nhiên, và @eq:mlch-module-morphism đúng vì
$$ \begin{aligned} \tau_{X \otimes Y} \circ \alpha_{F(I), X, Y} &= F(\lambda_{X \otimes Y}) \circ \gamma_{I, X \otimes Y} \circ \alpha_{F(I), X, Y} \\ &= F(\lambda_{X \otimes Y} \circ \alpha_{I, X, Y}) \circ \gamma_{I \otimes X, Y} \circ (\gamma_{I, X} \otimes 1_Y) \\ &= F(\lambda_X \otimes 1_Y) \circ \gamma_{I \otimes X, Y} \circ (\gamma_{I, X} \otimes 1_Y) \\ &= \gamma_{X, Y} \circ ((F(\lambda_X) \circ \gamma_{I, X}) \otimes 1_Y) = \gamma_{X, Y} \circ (\tau_X \otimes 1_Y) . \end{aligned} $$
Các bước là @eq:mlch-module-pentagon cho $I$, $X$, $Y$, rồi đẳng thức thứ nhất của @thm:mnct-kelly, rồi tính tự nhiên của $\gamma$ đối với $\lambda_X$.

Theo Bước 3, Bước 4 và @thm:eqv-criterion, $\Lambda$ là một tương đương phạm trù.
:::

Một phạm trù monoidal ngặt cùng với một tương đương monoidal từ $\mathcal{C}$ tới nó là một **phép ngặt hóa** của $\mathcal{C}$. Theo @thm:mnct-equivalence, cũng có một tương đương monoidal trở lại $\mathcal{C}$.

*Về kích thước.* Nếu $\mathcal{C}$ lớn, thì các hàm tử của nó không phải là phần tử của một lớp. Khi đó ta chỉ giữ các tích $\Lambda(A_1) \otimes \dots \otimes \Lambda(A_n)$ với $n \ge 0$, mỗi dãy hữu hạn các vật cho một tích. Chúng đóng đối với $\otimes$, chúng chứa vật đơn vị, và Bước 1 tới Bước 4 đúng cho chúng. Trong @sec:mlch-coherence ta chỉ áp dụng định lý cho phạm trù nhỏ $\mathcal{F}(S)$.

## Hai phép ngặt hóa

Với các không gian vectơ có một mô hình ngặt nhỏ hơn nhiều.

::: example ex:mlch-matrices (Ma trận làm mô hình ngặt)
Cho $K$ là một trường. Phạm trù $\mathrm{Mat}_K$ có các vật $0, 1, 2, \dots$, và một cấu xạ $m \to n$ là một ma trận $n \times m$. Hàm tử $n \mapsto K^n$ là một tương đương tới các không gian hữu hạn chiều (@thm:eqv-mat-vect). Với tích Kronecker, $\mathrm{Mat}_K$ là monoidal ngặt. Các ánh xạ
$$ K^m \otimes K^n \to K^{mn} , \qquad e_i \otimes e_k \mapsto e_{in + k} \qquad (0 \le i < m, \; 0 \le k < n) $$
làm cho hàm tử này là monoidal mạnh. Với ba nhân tử, hai cách đánh số vectơ cơ sở $e_i \otimes e_k \otimes e_l$ của $K^m \otimes K^n \otimes K^p$ cho $(in + k)p + l$ và $i(np) + (kp + l)$, cùng một số.
:::

Trong mô hình này, mỗi lớp không gian đẳng cấu có một vật, là số $n$. Trong ví dụ tiếp theo, phép ngặt hóa phải giữ các vật đẳng cấu nhưng khác nhau.

::: example ex:mlch-graded-strict (Phép ngặt hóa của các không gian phân bậc với một đối chu trình)
Cho $\omega$ là một 3-đối chu trình chuẩn hóa của $G$, và $\mathcal{C} = \mathsf{Vect}_K(G, \omega)$. Ta xét các vật $K_a$, một bản sao của $K$ ở bậc $a$. Hàm tử $\Lambda(K_a) = K_a \otimes -$ dịch các bậc đi $a$, và $\gamma$ của nó là phép nhân với $\omega(a, x, y)$ trên các vectơ có bậc $x$ và $y$. Theo @eq:mlch-module-product, tích $\Lambda(K_a) \otimes \Lambda(K_b)$ dịch đi $ab$, và $\gamma$ của nó là phép nhân với
$$ \omega(b, x, y) \, \omega(a, bx, y) . $$
Vật $\Lambda(K_{ab})$ cũng dịch đi $ab$, nhưng với $\omega(ab, x, y)$. Hai vật đẳng cấu qua các vô hướng $\omega(a, b, x)$ ở bậc $x$, và nói chung chúng không bằng nhau.

Lấy $G = \mathbb{Z}/2$ và dấu của @prop:mnct-z2, nên $\omega(a, b, c) = (-1)^{abc}$. Ta đồng nhất $K_1 \otimes (K_1 \otimes V)$ với $V$ như các không gian. Khi đó $\Lambda(K_1) \otimes \Lambda(K_1)$ là hàm tử đồng nhất với $\gamma = (-1)^{xy + (1 + x)y} = (-1)^y$. Vật đơn vị là hàm tử đồng nhất với $\gamma = 1$. Các vô hướng $\theta_x = \omega(1, 1, x) = (-1)^x$ cho một đẳng cấu $\theta$ giữa chúng, vì $\theta_{x + y} = (-1)^y \, \theta_x$. Phép kết hợp của phạm trù ngặt là một ánh xạ đồng nhất. Dấu đã đi đâu? Hãy nhìn $T \otimes T \otimes T$ với $T = \Lambda(K_1)$. Ta có thể áp dụng $\theta$ cho hai nhân tử đầu hoặc cho hai nhân tử cuối. Theo công thức cho tích của các cấu xạ, hai ánh xạ tới $T$ này là $\theta_{1 + x} = (-1)^{1 + x}$ và $\theta_x = (-1)^x$ ở bậc $x$. Chúng khác nhau một thừa số $-1$.
:::

Phép ngặt hóa đã chuyển dấu từ phép kết hợp vào việc chọn đẳng cấu. @prop:mlch-skeletal chứng minh rằng không thể bỏ dấu đi được.

::: check chk:mlch-strictification
1. Chứng minh dùng tam giác ở đâu?
2. Cho $\mathcal{C}$ là ngặt. $\Lambda \colon \mathcal{C} \to \mathcal{E}(\mathcal{C})$ có là một hàm tử ngặt không? Nó có là một đẳng cấu phạm trù không?
3. @thm:mlch-strictification cho ta điều gì với một vị nhóm $M$, xem như một phạm trù monoidal chỉ có các cấu xạ đồng nhất?
:::
