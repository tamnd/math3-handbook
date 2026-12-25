---
title: Tính nhất quán và hàm tử monoidal
source: content/F6-category-theory/10-monoidal-closed/03-mcc-coherence.md
source_hash: "d0b1b8ae"
translator: agent
reviewed_by: ""
---

Mục này phát biểu định lý nhất quán của Mac Lane: trong một phạm trù monoidal, mọi biểu đồ dựng từ các phép kết hợp và các phép đơn vị đều giao hoán. Sau đó mục này định nghĩa các hàm tử bảo toàn một cấu trúc monoidal.

## Định lý nhất quán

Bốn vật có năm cách đặt dấu ngoặc, là năm đỉnh của ngũ giác, và $n + 1$ vật có số cách đặt dấu ngoặc bằng số Catalan $\frac{1}{n + 1} \binom{2n}{n}$. Giữa hai cách đặt dấu ngoặc có nhiều hợp thành của các phép kết hợp và các phép đơn vị. Định lý nhất quán nói rằng ngũ giác và tam giác làm cho mọi hợp thành đó bằng nhau.

Để phát biểu định lý, ta cố định các biến $x_1, x_2, \dots$. Một từ là một biểu thức dựng từ các biến và một hằng $I$ bằng $\otimes$, chẳng hạn $(x_1 \otimes I) \otimes (x_2 \otimes x_3)$. Một cấu xạ hình thức giữa hai từ là một hợp thành của các cấu xạ mà $\otimes$ dựng từ các cấu xạ đồng nhất và từ các thành phần của $\alpha$, $\lambda$, $\rho$ cùng các nghịch đảo của chúng. Trong một phạm trù monoidal $\mathcal{C}$, một cách chọn vật cho các biến biến mỗi từ thành một vật và mỗi cấu xạ hình thức thành một cấu xạ của $\mathcal{C}$.

::: theorem thm:mcc-coherence (Định lý nhất quán)
Cho $\mathcal{C}$ là một phạm trù monoidal. Với hai từ $W$ và $W'$ và mỗi cách chọn các vật của $\mathcal{C}$ cho các biến, hai cấu xạ hình thức bất kỳ từ $W$ tới $W'$ cho cùng một cấu xạ của $\mathcal{C}$. Hơn nữa, $\mathcal{C}$ tương đương với một phạm trù monoidal ngặt qua một hàm tử monoidal mạnh (@def:mcc-monoidal-functor).
:::

::: lean thm:mcc-coherence
:::

Đây là **định lý nhất quán**. Mac Lane chứng minh nó năm 1963, cùng với một phiên bản cho phép đối xứng [@maclane1963natural], và về sau Kelly chỉ ra rằng một số tiên đề của ông suy ra từ các tiên đề còn lại. Ta trình bày ý tưởng cho các từ không chứa $I$. Ta gọi một từ là đặt ngoặc về bên phải khi nó có dạng $x_1 \otimes (x_2 \otimes (x_3 \otimes \cdots))$. Một bước áp dụng một phép kết hợp $\alpha$, không phải nghịch đảo của nó, dời các dấu ngoặc sang phải, và một số hữu hạn bước như vậy đưa mỗi từ về từ đặt ngoặc về bên phải. Hai bước đầu tiên khác nhau có thể tác động lên các phần tách rời của từ, và khi đó chúng giao hoán vì $\otimes$ là một hàm tử và $\alpha$ tự nhiên. Nếu không, chúng chồng lên nhau trên bốn nhân tử, và ngũ giác lấp chỗ hở. Bằng quy nạp theo độ dài của đường đi dài nhất, hai đường đi bất kỳ gồm các bước như vậy từ $W$ tới từ đặt ngoặc về bên phải đều bằng nhau. Khi đó một cấu xạ hình thức $W \to W'$ bằng đường đi từ $W$ tới từ đặt ngoặc về bên phải, tiếp theo là nghịch đảo của đường đi từ $W'$. Để xử lý vật đơn vị, ta cần tam giác và hai đẳng thức suy ra từ ngũ giác và tam giác, $\lambda_{A \otimes B} \circ \alpha_{I, A, B} = \lambda_A \otimes 1_B$ và $\lambda_I = \rho_I$. @exr:mcc-coherence yêu cầu bạn làm các chi tiết của phần thứ nhất.

Định lý cho phép ta viết $A \otimes B \otimes C$ không cần dấu ngoặc và viết $A$ thay cho $I \otimes A$. Định lý chỉ nói về các cấu xạ hình thức: khi hai từ khác nhau cho cùng một vật, một biểu đồ trộn một phép kết hợp với một cấu xạ đồng nhất không nhất thiết giao hoán.

## Ngũ giác và tam giác trong tập hợp

Trong $(\mathsf{Set}, \times, 1)$, năm đỉnh của ngũ giác là các tập gồm các cặp lồng nhau. Ta theo dõi một phần tử $(((a, b), c), d)$ của $((A \times B) \times C) \times D$ dọc theo hai cạnh của @eq:mcc-pentagon. Đường ngắn áp dụng $\alpha_{A \times B, C, D}$ rồi $\alpha_{A, B, C \times D}$:
$$ (((a, b), c), d) \mapsto ((a, b), (c, d)) \mapsto (a, (b, (c, d))) . $$
Đường dài áp dụng $\alpha_{A, B, C} \times 1_D$, rồi $\alpha_{A, B \times C, D}$, rồi $1_A \times \alpha_{B, C, D}$:
$$ (((a, b), c), d) \mapsto ((a, (b, c)), d) \mapsto (a, ((b, c), d)) \mapsto (a, (b, (c, d))) . $$
Cả hai đường đều cho cùng một phần tử, nên ngũ giác giao hoán. @fig:mcc-triangle theo dõi tam giác theo cùng cách đó.

::: figure fig:mcc-triangle {fig=f6-mcc-triangle width=0.9}
Tam giác của một phạm trù monoidal, và tam giác trong $(\mathsf{Set}, \times, 1)$. Bên trái: phép kết hợp $\alpha_{A, I, B}$ tiếp theo là $1_A \otimes \lambda_B$ bằng $\rho_A \otimes 1_B$, xem như các ánh xạ $(A \otimes I) \otimes B \to A \otimes B$. Bên phải: trong $\mathsf{Set}$ với tích và điểm $1 = \{\ast\}$, cả hai đường đều gửi $((a, \ast), b)$ tới $(a, b)$. Chương trình kiểm tra tam giác trên cả sáu phần tử với $A = \{0, 1\}$ và $B = \{0, 1, 2\}$. Nó cũng kiểm tra ngũ giác cho phép kết hợp $((a, b), c) \mapsto (a, (b, c))$ trên cả $12$ phần tử của bốn tập có cỡ $2$, $1$, $3$ và $2$.
:::

Với các không gian vectơ, gói kiểm tra ngũ giác bằng ma trận.

::: algorithm alg:mcc-pentagon (Ngũ giác cho bốn không gian)
1. cho $U$, $V$, $W$ và $X$ là các không gian có cơ sở đã chọn, cho bởi số chiều của chúng
2. đặt $P = \alpha_{U, V, W \otimes X} \, \alpha_{U \otimes V, W, X}$
3. đặt $Q = (1_U \otimes \alpha_{V, W, X}) \, \alpha_{U, V \otimes W, X} \, (\alpha_{U, V, W} \otimes 1_X)$, với $\otimes$ tính theo @alg:mcc-kronecker
4. trả về $P = Q$ hay không
:::

::: lean alg:mcc-pentagon
:::

Với $N$ là tích của bốn số chiều, ba phép nhân ma trận tốn $O(N^3)$ phép tính. Câu trả lời là “có” với mọi số chiều, theo @sec:mcc-monoidal, và hàm `Pentagon` xác nhận điều này cho @fig:mcc-pentagon và cho các không gian phân bậc của @sec:mcc-braided.

```go file=examples/F6/monoidal/monoidal.go region=pentagon
uv, vw, wx := Tensor(u, v), Tensor(v, w), Tensor(w, x)
top := Mul(Assoc(u, v, wx), Assoc(uv, w, x))
bottom := Mul(Kron(Identity(u.Dim()), Assoc(v, w, x)),
    Mul(Assoc(u, vw, x), Kron(Assoc(u, v, w), Identity(x.Dim()))))
```

## Hàm tử monoidal

Một hàm tử giữa các phạm trù monoidal có thể bảo toàn tích sai khác một cấu xạ, sai khác một đẳng cấu, hoặc một cách chính xác.

::: definition def:mcc-monoidal-functor (Hàm tử monoidal)
Cho $\mathcal{C}$ và $\mathcal{D}$ là các phạm trù monoidal. Một **hàm tử monoidal lỏng** $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử $F \colon \mathcal{C} \to \mathcal{D}$ cùng với một cấu xạ $\varphi_0 \colon I \to F(I)$ và một phép biến đổi tự nhiên $\varphi_{A, B} \colon F(A) \otimes F(B) \to F(A \otimes B)$, sao cho
$$ F(\alpha_{A, B, C}) \circ \varphi_{A \otimes B, C} \circ (\varphi_{A, B} \otimes 1_{F(C)}) = \varphi_{A, B \otimes C} \circ (1_{F(A)} \otimes \varphi_{B, C}) \circ \alpha_{F(A), F(B), F(C)} , $$
$$ F(\lambda_A) \circ \varphi_{I, A} \circ (\varphi_0 \otimes 1_{F(A)}) = \lambda_{F(A)} , \qquad F(\rho_A) \circ \varphi_{A, I} \circ (1_{F(A)} \otimes \varphi_0) = \rho_{F(A)} $$
với mọi vật $A$, $B$ và $C$. Nó là một **hàm tử monoidal mạnh** khi $\varphi_0$ và mỗi $\varphi_{A, B}$ là đẳng cấu, và là ngặt khi chúng là các cấu xạ đồng nhất. Mathlib và nhiều sách gọi một hàm tử monoidal mạnh là **hàm tử monoidal**, và ta theo cách gọi đó.
:::

::: lean def:mcc-monoidal-functor
:::

Sau đây là ba ví dụ.

1. *Hàm tử quên.* Cho $U \colon \mathsf{Vect}_K \to \mathsf{Set}$ quên cấu trúc tuyến tính. Với $\varphi(v, w) = v \otimes w$ và $\varphi_0(\ast) = 1$, nó là monoidal lỏng từ $(\mathsf{Vect}_K, \otimes, K)$ tới $(\mathsf{Set}, \times, 1)$: cả hai vế của đẳng thức thứ nhất đều gửi $((u, v), w)$ tới $u \otimes (v \otimes w)$. Nó không mạnh: tensor $e_1 \otimes e_1 + e_2 \otimes e_2$ của $K^2 \otimes K^2$ không phải là một tensor thuần, nên nó không phải là một giá trị của $\varphi$.
2. *Không gian vectơ tự do.* Hàm tử không gian vectơ tự do là monoidal mạnh, theo @prop:mcc-free-strong dưới đây.
3. *Tích với một tập.* Hàm tử $M \mapsto M \times -$ từ $(\mathsf{Set}, \times, 1)$ tới các tự hàm tử $([\mathsf{Set}, \mathsf{Set}], \circ, 1_{\mathsf{Set}})$ là monoidal mạnh. Ánh xạ $\varphi_{L, M}$ tại một tập $X$ là $(l, (m, x)) \mapsto ((l, m), x)$, và $\varphi_0$ tại $X$ là $x \mapsto (\ast, x)$. Cả hai vế của đẳng thức thứ nhất đều gửi $(l, (m, (n, x)))$ tới $((l, (m, n)), x)$.

::: proposition prop:mcc-free-strong (Không gian vectơ tự do là monoidal mạnh)
Với một tập $X$, cho $K^{(X)}$ là không gian vectơ tự do với cơ sở $e_x$, $x \in X$ (@ex:fnt-free). Các ánh xạ tuyến tính
$$ \varphi_{X, Y} \colon K^{(X)} \otimes K^{(Y)} \to K^{(X \times Y)} , \quad e_x \otimes e_y \mapsto e_{(x, y)} , \qquad \varphi_0 \colon K \to K^{(1)} , \quad c \mapsto c e_\ast , $$
làm cho $X \mapsto K^{(X)}$ thành một hàm tử monoidal mạnh từ $(\mathsf{Set}, \times, 1)$ tới $(\mathsf{Vect}_K, \otimes, K)$.
:::

::: proof
Ánh xạ $(u, v) \mapsto \sum_{x, y} u_x v_y e_{(x, y)}$ song tuyến tính, nên theo @thm:tp-universal nó cho một ánh xạ tuyến tính $\varphi_{X, Y}$ với $\varphi(e_x \otimes e_y) = e_{(x, y)}$. Ánh xạ tuyến tính $\psi$ với $\psi(e_{(x, y)}) = e_x \otimes e_y$ được xác định trên một cơ sở. Khi đó $\varphi \psi$ cố định mỗi $e_{(x, y)}$, và $\psi \varphi$ cố định mỗi $e_x \otimes e_y$, và các tensor này sinh ra $K^{(X)} \otimes K^{(Y)}$, vì $u \otimes v = \sum_{x, y} u_x v_y \, e_x \otimes e_y$. Vậy $\varphi$ là một đẳng cấu, và $\varphi_0$ cũng vậy.

Với các ánh xạ $f \colon X \to X'$ và $g \colon Y \to Y'$, cả $\varphi \circ (K^{(f)} \otimes K^{(g)})$ lẫn $K^{(f \times g)} \circ \varphi$ đều gửi $e_x \otimes e_y$ tới $e_{(f(x), g(y))}$, nên $\varphi$ tự nhiên. Trong đẳng thức thứ nhất của @def:mcc-monoidal-functor, cả hai vế đều gửi $(e_x \otimes e_y) \otimes e_z$ tới $e_{(x, (y, z))}$. Trong đẳng thức thứ hai, cả hai vế đều gửi $c \otimes e_x$ tới $c e_x$, và đẳng thức thứ ba cũng vậy. Các vectơ này sinh ra các miền nguồn, nên các đẳng thức đúng.
:::

::: lean prop:mcc-free-strong
:::

Với các tập hữu hạn, mệnh đề cho $|X \times Y| = |X| \cdot |Y|$ như một đẳng thức về số chiều.

::: check chk:mcc-coherence
1. Năm vật có bao nhiêu cách đặt dấu ngoặc? Viết bốn đỉnh của ngũ giác của $W \otimes X \otimes Y \otimes Z$ mà đường đi dài đi qua.
2. Kiểm tra tam giác trong $(\mathsf{Vect}_K, \otimes, K)$ trên vectơ $(a \otimes c) \otimes b$ với $c \in K$.
3. Chứng minh rằng hợp thành của hai hàm tử monoidal lỏng là monoidal lỏng, với $\varphi$ là hợp thành của hai ánh xạ $\varphi$.
:::
