---
title: Tương đương
source: content/F14-monoidal-categories/01-monoidal-categories/06-mnct-equivalence.md
source_hash: "96f1cbd0"
translator: agent
reviewed_by: ""
---

Hàm tử $n \mapsto K^n$ từ các ma trận tới các không gian hữu hạn chiều là một tương đương (@thm:eqv-mat-vect), và nó tôn trọng các tích. Nghịch đảo của nó cần một cơ sở của mỗi không gian. Nghịch đảo này có tôn trọng các tích không? Trước hết ta trả lời một câu hỏi tổng quát hơn về các hàm tử liên hợp.

## Các cặp liên hợp

Cho $L \colon \mathcal{C} \to \mathcal{D}$ là liên hợp trái của $R \colon \mathcal{D} \to \mathcal{C}$, với đơn vị $\eta \colon 1 \Rightarrow R \circ L$ và đối đơn vị $\varepsilon \colon L \circ R \Rightarrow 1$. Một cấu xạ $h \colon L(A) \to X$ có chuyển vị $R(h) \circ \eta_A \colon A \to R(X)$, và $f \colon A \to R(X)$ có chuyển vị $\varepsilon_X \circ L(f) \colon L(A) \to X$. Đây là hai song ánh nghịch đảo của nhau (@thm:adj-unit-counit).

::: theorem thm:mnct-adjoint (Cấu trúc monoidal trên các hàm tử liên hợp)
Cho $\mathcal{C}$ và $\mathcal{D}$ là các phạm trù monoidal và $L \dashv R$ như trên.

1. Nếu $(L, \psi, \psi_0)$ là monoidal đối lỏng, thì $R$ là monoidal lỏng với
$$ \varphi_{X, Y} = R\bigl( (\varepsilon_X \otimes \varepsilon_Y) \circ \psi_{R(X), R(Y)} \bigr) \circ \eta_{R(X) \otimes R(Y)} , \qquad \varphi_0 = R(\psi_0) \circ \eta_I . $$ {#eq:mnct-mate}
2. Nếu $(R, \varphi, \varphi_0)$ là monoidal lỏng, thì $L$ là monoidal đối lỏng với
$$ \psi_{A, B} = \varepsilon_{L(A) \otimes L(B)} \circ L\bigl( \varphi_{L(A), L(B)} \circ (\eta_A \otimes \eta_B) \bigr) , \qquad \psi_0 = \varepsilon_I \circ L(\varphi_0) . $$ {#eq:mnct-mate-back}
3. Hai quy tắc này là nghịch đảo của nhau. Chúng cho một song ánh giữa các cấu trúc đối lỏng trên $L$ và các cấu trúc lỏng trên $R$.
4. Cho $\psi$ và $\varphi$ tương ứng với nhau, và giả sử $\psi$ và $\psi_0$ là các đẳng cấu. Khi đó $\eta$ và $\varepsilon$ là các phép biến đổi tự nhiên monoidal đối với các hợp thành $R \circ L$ và $L \circ R$ của @prop:mnct-compose.
:::

Các cấu xạ $\psi$ và $\varphi$ được gọi là một *cặp đôi* (mates). @fig:mnct-mates cho thấy cấu xạ này trở thành cấu xạ kia như thế nào. Kế hoạch của chứng minh: ta viết @eq:mnct-mate thành hai đẳng thức giữa các hợp thành, @eq:mnct-mate-counit và @eq:mnct-mate-unit. Sau đó ta chứng minh mỗi tiên đề cho $\varphi$ bằng cách lấy chuyển vị của cả hai vế và đưa mọi $\varepsilon$ sang bên trái.

::: figure fig:mnct-mates {fig=f14-mnct-mates width=0.95}
Một cấu trúc đối lỏng trên liên hợp trái $L$ trở thành một cấu trúc lỏng trên liên hợp phải $R$. Ba mũi tên ở phía trên và ở bên phải là đơn vị $\eta$, rồi $R$ áp dụng cho $\psi$, rồi $R$ áp dụng cho hai đối đơn vị. Hợp thành của chúng là $\varphi$. Hàng dưới là trường hợp của không gian vectơ tự do và hàm tử quên.
:::

::: proof
*Hai đẳng thức cho cặp đôi.* Công thức thứ nhất của @eq:mnct-mate nói rằng $\varphi_{X, Y}$ là chuyển vị của $(\varepsilon_X \otimes \varepsilon_Y) \circ \psi_{R(X), R(Y)}$. Nói cách khác,
$$ \varepsilon_{X \otimes Y} \circ L(\varphi_{X, Y}) = (\varepsilon_X \otimes \varepsilon_Y) \circ \psi_{R(X), R(Y)} . $$ {#eq:mnct-mate-counit}
Công thức thứ nhất của @eq:mnct-mate-back nói rằng $\psi_{A, B}$ là chuyển vị của $\varphi_{L(A), L(B)} \circ (\eta_A \otimes \eta_B)$. Nói cách khác,
$$ R(\psi_{A, B}) \circ \eta_{A \otimes B} = \varphi_{L(A), L(B)} \circ (\eta_A \otimes \eta_B) . $$ {#eq:mnct-mate-unit}
Cho $\varphi$ và $\psi$ là tự nhiên. Ta khẳng định rằng @eq:mnct-mate-counit với mọi $X, Y$ tương đương với @eq:mnct-mate-unit với mọi $A, B$. Giả sử đẳng thức thứ nhất đúng. Chuyển vị của vế phải của @eq:mnct-mate-unit là
$$ \begin{aligned} \varepsilon_{L(A) \otimes L(B)} \circ L(\varphi_{L(A), L(B)}) \circ L(\eta_A \otimes \eta_B) &= (\varepsilon_{L(A)} \otimes \varepsilon_{L(B)}) \circ \psi_{RL(A), RL(B)} \circ L(\eta_A \otimes \eta_B) \\ &= (\varepsilon_{L(A)} \otimes \varepsilon_{L(B)}) \circ (L(\eta_A) \otimes L(\eta_B)) \circ \psi_{A, B} = \psi_{A, B} , \end{aligned} $$
theo tính tự nhiên của $\psi$ và các đẳng thức tam giác (@def:adj-unit-counit). Chuyển vị của vế trái cũng là $\psi_{A, B}$, nên @eq:mnct-mate-unit đúng. Chiều kia là đối ngẫu. Hai công thức cho các họ tự nhiên, vì mỗi họ là một hợp thành của các phép biến đổi tự nhiên. Vậy @eq:mnct-mate và @eq:mnct-mate-back là nghịch đảo của nhau trên các phép biến đổi tự nhiên. Với $\varphi_0$ và $\psi_0$ điều này cũng đúng, vì chúng là chuyển vị của nhau.

*Ba nhân tử.* Cho $\psi$ là đối lỏng và $\varphi$ là cấu xạ cùng cặp đôi với nó. Ta chứng minh @eq:mnct-lax-assoc cho $R$. Ta viết $\varepsilon \otimes \varepsilon \otimes \varepsilon$ với các dấu ngoặc khi cần, và ta bỏ các chỉ số của $\varepsilon$. Chuyển vị của $R(\alpha) \circ \varphi_{X \otimes Y, Z} \circ (\varphi_{X, Y} \otimes 1)$ là
$$ \begin{aligned} \alpha \circ \varepsilon \circ L(\varphi_{X \otimes Y, Z}) \circ L(\varphi_{X, Y} \otimes 1) &= \alpha \circ (\varepsilon \otimes \varepsilon) \circ \psi_{R(X \otimes Y), R(Z)} \circ L(\varphi_{X, Y} \otimes 1) \\ &= \alpha \circ \bigl( (\varepsilon \circ L(\varphi_{X, Y})) \otimes \varepsilon \bigr) \circ \psi_{R(X) \otimes R(Y), R(Z)} \\ &= \alpha \circ ((\varepsilon \otimes \varepsilon) \otimes \varepsilon) \circ (\psi_{R(X), R(Y)} \otimes 1) \circ \psi_{R(X) \otimes R(Y), R(Z)} \\ &= (\varepsilon \otimes (\varepsilon \otimes \varepsilon)) \circ \alpha \circ (\psi_{R(X), R(Y)} \otimes 1) \circ \psi_{R(X) \otimes R(Y), R(Z)} . \end{aligned} $$
Các bước là @eq:mnct-mate-counit, tính tự nhiên của $\psi$, lại @eq:mnct-mate-counit, và tính tự nhiên của $\alpha$. Theo cùng cách, chuyển vị của $\varphi_{X, Y \otimes Z} \circ (1 \otimes \varphi_{Y, Z}) \circ \alpha$ là
$$ (\varepsilon \otimes (\varepsilon \otimes \varepsilon)) \circ (1 \otimes \psi_{R(Y), R(Z)}) \circ \psi_{R(X), R(Y) \otimes R(Z)} \circ L(\alpha) . $$
Hai cấu xạ này bằng nhau theo @eq:mnct-oplax-assoc cho các vật $R(X)$, $R(Y)$ và $R(Z)$. Vậy hai vế của @eq:mnct-lax-assoc bằng nhau.

*Vật đơn vị.* Chuyển vị của $R(\lambda_X) \circ \varphi_{I, X} \circ (\varphi_0 \otimes 1)$ là
$$ \lambda_X \circ (\varepsilon_I \otimes \varepsilon_X) \circ \psi_{R(I), R(X)} \circ L(\varphi_0 \otimes 1) = \lambda_X \circ (\psi_0 \otimes \varepsilon_X) \circ \psi_{I, R(X)} = \varepsilon_X \circ \lambda_{LR(X)} \circ (\psi_0 \otimes 1) \circ \psi_{I, R(X)} . $$
Ta đã dùng tính tự nhiên của $\psi$ với $\varepsilon_I \circ L(\varphi_0) = \psi_0$, rồi tính tự nhiên của $\lambda$. Theo @eq:mnct-oplax-unit, ánh xạ cuối là $\varepsilon_X \circ L(\lambda_{R(X)})$, tức là chuyển vị của $\lambda_{R(X)}$. Đẳng thức cho $\rho$ được chứng minh theo cùng cách. Điều này chứng minh phần 1. Phần 2 là phần 1 cho các phạm trù đối, ở đó $R^{\mathrm{op}}$ là liên hợp trái của $L^{\mathrm{op}}$, và phần 3 suy ra từ đó.

*Phần 4.* Hợp thành $R \circ L$ có cấu trúc $\chi = R(\psi^{-1}) \circ \varphi_{L(A), L(B)}$, và @eq:mnct-mate-unit nói rằng $\eta_{A \otimes B} = \chi_{A, B} \circ (\eta_A \otimes \eta_B)$. Đây là đẳng thức thứ nhất của @eq:mnct-transformation cho $\eta$. Hợp thành $L \circ R$ có cấu trúc $L(\varphi_{X, Y}) \circ \psi_{R(X), R(Y)}^{-1}$, và @eq:mnct-mate-counit là đẳng thức cho $\varepsilon$. Các đẳng thức đơn vị của @eq:mnct-transformation là $\eta_I = R(\psi_0^{-1}) \circ \varphi_0$ và $\varepsilon_I \circ L(\varphi_0) \circ \psi_0^{-1} = 1_I$. Chúng suy ra từ công thức cho $\varphi_0$ trong @eq:mnct-mate và công thức cho $\psi_0$ trong @eq:mnct-mate-back.
:::

Với hàm tử không gian vectơ tự do, $\psi(e_{(x, y)}) = e_x \otimes e_y$. Theo định lý, hàm tử quên nhận cấu trúc lỏng $(v, w) \mapsto e_{(v, w)} \mapsto e_v \otimes e_w \mapsto v \otimes w$. Vậy một liên hợp trái mạnh cho một liên hợp phải lỏng, và liên hợp phải này thường không mạnh.

## Tương đương giữa các phạm trù monoidal

::: definition def:mnct-monoidal-equivalence (Tương đương monoidal)
Một **tương đương monoidal** là một hàm tử monoidal mạnh $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ sao cho $F$ là một tương đương phạm trù. Nếu có một hàm tử như thế, thì $\mathcal{C}$ và $\mathcal{D}$ tương đương monoidal.
:::

Định nghĩa không đòi hỏi gì ở hàm tử nghịch đảo. Theo @thm:adj-adjoint-equivalence, mỗi tương đương có một tựa nghịch đảo liên hợp: một hàm tử $G$ với các đẳng cấu tự nhiên $\eta \colon 1 \Rightarrow G \circ F$ và $\varepsilon \colon F \circ G \Rightarrow 1$ thỏa mãn các đẳng thức tam giác.

::: theorem thm:mnct-equivalence (Nghịch đảo của một tương đương monoidal)
Cho $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ là một tương đương monoidal, và cho $(G, \eta, \varepsilon)$ là một tựa nghịch đảo liên hợp của $F$. Khi đó có đúng một cấu trúc monoidal mạnh $(\gamma, \gamma_0)$ trên $G$ sao cho $\eta$ và $\varepsilon$ là các phép biến đổi tự nhiên monoidal.
:::

::: proof
*Sự tồn tại.* Hàm tử $F$ là liên hợp trái của $G$, và $(F, \varphi^{-1}, \varphi_0^{-1})$ là đối lỏng. Theo @thm:mnct-adjoint, $G$ nhận một cấu trúc lỏng $(\gamma, \gamma_0)$ sao cho $\eta$ và $\varepsilon$ là monoidal. Công thức @eq:mnct-mate cho thấy $\gamma$ và $\gamma_0$ là các hợp thành của các đẳng cấu, nên cấu trúc này là mạnh.

*Tính duy nhất.* Nếu $\varepsilon$ là monoidal, thì
$$ \varepsilon_{X \otimes Y} \circ F(\gamma_{X, Y}) \circ \varphi_{G(X), G(Y)} = \varepsilon_X \otimes \varepsilon_Y , \qquad \varepsilon_I \circ F(\gamma_0) \circ \varphi_0 = 1_I . $$
Mọi ánh xạ ở đây trừ $F(\gamma_{X, Y})$ và $F(\gamma_0)$ là các đẳng cấu đã cho, nên hai ánh xạ này được xác định. Vì $F$ là trung thành (@thm:eqv-criterion), $\gamma$ và $\gamma_0$ được xác định.
:::

Với một tựa nghịch đảo bất kỳ, phát biểu này sai. Giả sử $K$ có một phần tử $c \neq 0, 1$. Lấy $F = G = 1$ trên $\mathsf{Vect}_K$, trong đó $F$ có cấu trúc là các ánh xạ đồng nhất, với $\varepsilon = 1$ và $\eta = c$. Nếu $\varepsilon$ là monoidal, thì $\gamma = 1$, và khi đó $\eta$ là monoidal chỉ khi $c = c^2$. Nhưng $c^2 \neq c$.

## Chuyển cấu trúc

Ta có thể chuyển một tích sang một phạm trù tương đương, chẳng hạn sang một khung, không?

::: proposition prop:mnct-transport (Chuyển một cấu trúc monoidal)
Cho $\mathcal{D}$ là một phạm trù monoidal, $\mathcal{C}$ là một phạm trù và $F \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử đầy đủ và trung thành. Giả sử ta chọn

- với mọi vật $A$ và $B$ của $\mathcal{C}$, một vật $A \boxtimes B$ của $\mathcal{C}$ và một đẳng cấu $\varphi_{A, B} \colon F(A) \otimes F(B) \to F(A \boxtimes B)$;
- một vật $J$ của $\mathcal{C}$ và một đẳng cấu $\varphi_0 \colon I \to F(J)$.

Khi đó có đúng một cấu trúc monoidal trên $\mathcal{C}$ với tích $A \boxtimes B$ trên các vật và với vật đơn vị $J$ sao cho $(F, \varphi, \varphi_0)$ là một hàm tử monoidal mạnh.
:::

Nếu $F$ là một tương đương với tựa nghịch đảo $G$, thì có những lựa chọn như thế: $A \boxtimes B = G(F(A) \otimes F(B))$ và $J = G(I)$, với các ánh xạ $\varepsilon^{-1}$.

::: proof
Với $f \colon A \to A'$ và $g \colon B \to B'$, tính tự nhiên của $\varphi$ đòi hỏi
$$ F(f \boxtimes g) = \varphi_{A', B'} \circ (F(f) \otimes F(g)) \circ \varphi_{A, B}^{-1} . $$
Vì $F$ đầy đủ và trung thành, có đúng một cấu xạ $f \boxtimes g$ thỏa mãn điều này, và $\boxtimes$ là một hàm tử vì $\otimes$ là một hàm tử. Các đẳng thức @eq:mnct-lax-assoc và @eq:mnct-lax-unit cũng có dạng $F(\alpha) = \dots$, $F(\lambda) = \dots$ và $F(\rho) = \dots$ với các đẳng cấu ở vế phải. Vậy chúng xác định $\alpha$, $\lambda$ và $\rho$ trên $\mathcal{C}$. Các ánh xạ này tự nhiên, vì mọi ánh xạ ở vế phải đều tự nhiên và $F$ trung thành, và chúng là các đẳng cấu, vì $F$ đầy đủ và trung thành (@lem:eqv-reflect).

Ta phải kiểm tra ngũ giác và tam giác. Với mỗi cách đặt dấu ngoặc $P$ cho các vật của $\mathcal{C}$, các ánh xạ $\varphi$ và $\varphi_0$ tạo nên một đẳng cấu $\varphi_P$ từ cùng cách đặt dấu ngoặc đó cho các ảnh trong $\mathcal{D}$ tới $F(P)$. Chẳng hạn, $\varphi_P = \varphi_{A \boxtimes B, C} \circ (\varphi_{A, B} \otimes 1)$ với $P = (A \boxtimes B) \boxtimes C$. Cho $e \colon P \to Q$ là một cạnh của ngũ giác trong $\mathcal{C}$ và $e'$ là cạnh đó trong $\mathcal{D}$. Khi đó
$$ F(e) \circ \varphi_P = \varphi_Q \circ e' . $$
Với $e = \alpha_{A, B, C}$, đây là định nghĩa của $\alpha$. Với $e = \alpha_{A \boxtimes B, C, D}$, ta dùng thêm tính tự nhiên của $\alpha$ trong $\mathcal{D}$ đối với ánh xạ $\varphi_{A, B}$, và làm theo cùng cách cho hai cạnh còn lại có một tích làm chỉ số. Với $e = \alpha_{A, B, C} \boxtimes 1$ và $e = 1 \boxtimes \alpha_{B, C, D}$, ta dùng tính tự nhiên của $\varphi$. Vậy hai đường đi $r$ và $s$ của ngũ giác trong $\mathcal{C}$ thỏa mãn $F(r) \circ \varphi_P = \varphi_Q \circ r'$ và $F(s) \circ \varphi_P = \varphi_Q \circ s'$. Trong $\mathcal{D}$ ta có $r' = s'$. Vì $\varphi_P$ là một đẳng cấu và $F$ trung thành, $r = s$. Tam giác suy ra theo cùng cách.
:::

::: example ex:mnct-transport (Hai khung)
1. *Ma trận từ các cơ sở có thứ tự.* Cho $F \colon \mathrm{Mat}_K \to \mathsf{Vect}_K$ là hàm tử $n \mapsto K^n$, với cơ sở $e_0, \dots, e_{n-1}$. Chọn $m \boxtimes n = mn$ và
$$ \varphi_{m, n} \colon K^m \otimes K^n \to K^{mn} , \qquad e_i \otimes e_k \mapsto e_{in + k} . $$
Đây là thứ tự của tích Kronecker. Vậy $A \boxtimes B$ là tích Kronecker của các ma trận, và phép kết hợp gửi $e_{(in + k)p + l}$ tới $e_{i(np) + (kp + l)}$, và đó là cùng một vectơ. Cấu trúc được chuyển sang là cấu trúc ngặt trong bảng của @sec:mnct-examples. Nếu ta sắp các cặp theo cột, với $e_i \otimes e_k \mapsto e_{i + km}$, ta được $B \boxtimes A$ ở chỗ của $A \boxtimes B$, và cấu trúc đó cũng ngặt.
2. *Tập hữu hạn.* Các tập $[n] = \{0, \dots, n - 1\}$ lập thành một khung của phạm trù các tập hữu hạn. Với $[m] \boxtimes [n] = [mn]$ và các song ánh $(i, k) \mapsto in + k$, ta được một cấu trúc monoidal trên khung này với $(f \boxtimes g)(in + k) = f(i) n' + g(k)$ cho $f \colon [m] \to [m']$ và $g \colon [n] \to [n']$. Phép kết hợp lại là phép đồng nhất.
:::

Trong cả hai ví dụ, một lựa chọn tốt của $\varphi$ cho một cấu trúc ngặt. Trên một khung, điều này không phải lúc nào cũng làm được: mục sau có một phạm trù mà với nó, như Chương 2 chứng minh, không có lựa chọn nào là ngặt nếu $1 \neq -1$ trong $K$.

::: check chk:mnct-equivalence
1. Trong @thm:mnct-adjoint, cho $L$ là mạnh. $R$ có nhất thiết là mạnh không? Cho một ví dụ.
2. Cho $F \colon \mathcal{C} \to \mathcal{D}$ là một tương đương monoidal với tựa nghịch đảo $G$. Chứng minh rằng hàm tử $G$ là một tương đương monoidal.
3. Trong phần 2 của @ex:mnct-transport, tính $f \boxtimes 1_{[2]}$ với ánh xạ $f \colon [2] \to [2]$ đổi chỗ $0$ và $1$.
:::
