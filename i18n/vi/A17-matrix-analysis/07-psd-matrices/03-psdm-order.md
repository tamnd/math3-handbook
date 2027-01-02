---
title: Các quy tắc cho thứ tự
source: content/A17-matrix-analysis/07-psd-matrices/03-psdm-order.md
source_hash: "0e1f1319"
translator: agent
reviewed_by: ""
---

Phần mở đầu đã cho thấy phép bình phương có thể phá vỡ thứ tự, trong khi căn bậc hai bảo toàn nó trong một trường hợp. Mục này chứng minh các quy tắc luôn đúng. Phép tương đẳng bảo toàn thứ tự, phép lấy nghịch đảo đảo ngược nó, và các lũy thừa $t \mapsto t^r$ với $0 \le r \le 1$ bảo toàn nó.

## Phép tương đẳng và nghịch đảo

::: proposition prop:psdm-order-rules (Phép tương đẳng, nghịch đảo và các đại lượng đơn điệu) {lean="none: Mathlib có quy tắc tương đẳng cho các ma trận nửa xác định dương, nhưng không có quy tắc cho nghịch đảo theo thứ tự Loewner"}
Cho $A, B \in H_n$ với $A \preceq B$.

1. $X^*AX \preceq X^*BX$ với mọi $X \in M_{n, k}$.
2. Nếu $A \succ 0$, thì $B \succ 0$ và $B^{-1} \preceq A^{-1}$.
3. $\lambda_k(A) \le \lambda_k(B)$ với mỗi $k$, và $\operatorname{tr} A \le \operatorname{tr} B$. Nếu ngoài ra $A \succeq 0$, thì $\lVert A \rVert \le \lVert B \rVert$ và $\det A \le \det B$.
:::

::: proof
Phần 1. $X^*BX - X^*AX = X^*(B - A)X \succeq 0$ theo @lem:psdm-basics.

Phần 2. Theo @prop:psdm-cone, $B \succeq A \succeq \lambda_n(A)I$, và $\lambda_n(A) > 0$. Vậy $x^*Bx \ge \lambda_n(A)\lvert x \rvert^2 > 0$ với $x \neq 0$, và $B \succ 0$. Theo phần 1 của @thm:psdm-block, ma trận
$$ \begin{pmatrix} A & I \\ I & A^{-1} \end{pmatrix} $$
là nửa xác định dương, vì phần bù Schur của $A$ là $A^{-1} - A^{-1} = 0$. Cộng thêm ma trận nửa xác định dương $(B - A) \oplus 0$. Vậy $\begin{pmatrix} B & I \\ I & A^{-1} \end{pmatrix} \succeq 0$. Khối góc $B$ của nó là xác định dương, và phần 1 của @thm:psdm-block cho $A^{-1} \succeq B^{-1}$.

Phần 3. Bất đẳng thức cho các trị riêng là @prop:wmin-monotone, và vết là tổng các trị riêng. Với $A \succeq 0$, mọi trị riêng của $A$ và $B$ đều ít nhất bằng $0$. Theo phần 6 của @lem:psdm-basics, chuẩn của một ma trận nửa xác định dương là trị riêng lớn nhất của nó. Vậy $\lVert A \rVert = \lambda_1(A) \le \lambda_1(B) = \lVert B \rVert$, và $\det A = \prod_k \lambda_k(A) \le \prod_k \lambda_k(B) = \det B$.
:::

::: example ex:psdm-t-over-1-plus-t (Hàm $t/(1 + t)$)
Cho $0 \preceq A \preceq B$. Khi đó $I \preceq I + A \preceq I + B$, và phần 2 cho $(I + B)^{-1} \preceq (I + A)^{-1}$. Bây giờ $A(I + A)^{-1} = I - (I + A)^{-1}$, vì cả hai vế có các vectơ riêng của $A$ và các trị riêng $\lambda_i/(1 + \lambda_i) = 1 - 1/(1 + \lambda_i)$. Vậy
$$ A(I + A)^{-1} = I - (I + A)^{-1} \preceq I - (I + B)^{-1} = B(I + B)^{-1} . $$
Hàm $t \mapsto t/(1 + t)$ bảo toàn thứ tự, mặc dù $t \mapsto t^2$ thì không. Chương 8 bắt đầu từ ví dụ này.
:::

## Căn bậc hai

Chứng minh cho căn bậc hai chỉ dùng một vectơ riêng.

::: proposition prop:psdm-root-monotone (Căn bậc hai bảo toàn thứ tự) {lean="none: Mathlib có tính đơn điệu của căn bậc hai trong một C*-đại số, nhưng không có chứng minh này"}
Nếu $0 \preceq A \preceq B$, thì $A^{1/2} \preceq B^{1/2}$.
:::

::: proof
Trước hết cho $B \succ 0$. Đặt $S = B^{1/2}$, $T = A^{1/2}$ và $H = S - T$. Khi đó $S \succ 0$, $T \succeq 0$, và $H$ là ma trận Hermite. Nhân ra để kiểm tra
$$ B - A = S^2 - T^2 = \tfrac12\bigl((S + T)H + H(S + T)\bigr) . $$
Cho $\lambda$ là trị riêng nhỏ nhất của $H$, và cho $x$ là một vectơ đơn vị với $Hx = \lambda x$. Khi đó cũng có $x^*H = \lambda x^*$, vì $H$ là ma trận Hermite và $\lambda$ là số thực. Vậy
$$ 0 \le x^*(B - A)x = \tfrac12\bigl(\lambda\, x^*(S + T)x + \lambda\, x^*(S + T)x\bigr) = \lambda\, x^*(S + T)x . $$
Ở đây $x^*(S + T)x \ge x^*Sx > 0$. Vậy $\lambda \ge 0$, và $H \succeq 0$.

Với một $B$ tổng quát và $\varepsilon > 0$, ma trận $B + \varepsilon I$ là xác định dương và $A \preceq B + \varepsilon I$. Vậy $A^{1/2} \preceq (B + \varepsilon I)^{1/2}$. Khi $\varepsilon \to 0$, $(B + \varepsilon I)^{1/2} \to B^{1/2}$, như trong chứng minh của @thm:psdm-block. Theo @prop:psdm-cone, giới hạn bảo toàn thứ tự.
:::

## Các lũy thừa giữa 0 và 1

::: theorem thm:psdm-loewner-heinz (Bất đẳng thức Loewner-Heinz) {lean="none: Mathlib có tính đơn điệu này cho rpow trong một C*-đại số, nhưng chúng tôi chưa gắn phát biểu này với nó"}
Nếu $0 \preceq A \preceq B$ và $0 \le r \le 1$, thì $A^r \preceq B^r$.
:::

::: proof
Bước 1: các ma trận xác định dương. Cho $R$ là tập các số $r \in [0, 1]$ sao cho $A^r \preceq B^r$ với mọi $n$ và mọi cặp ma trận xác định dương $A \preceq B$ trong $M_n$. Các số $0$ và $1$ nằm trong $R$. Ta chỉ ra rằng $s, t \in R$ cho $u = (s + t)/2 \in R$.

Cố định các ma trận xác định dương $A \preceq B$. Với $r \in R$ đặt $X_r = A^{r/2}B^{-r/2}$. Phần 1 của @prop:psdm-order-rules với $X = B^{-r/2}$ biến $A^r \preceq B^r$ thành
$$ X_r^*X_r = B^{-r/2}A^rB^{-r/2} \preceq B^{-r/2}B^rB^{-r/2} = I . $$
Vậy $\lVert X_r \rVert \le 1$ theo phần 6 của @lem:psdm-basics. Bây giờ cho $s, t \in R$ và $a = (t - s)/4$. Các quy tắc cho lũy thừa cho
$$ X_s^*X_t = B^{-s/2}A^{u}B^{-t/2} = B^{a}\bigl(B^{-u/2}A^uB^{-u/2}\bigr)B^{-a} . $$
Vậy $Y = B^{-u/2}A^uB^{-u/2}$ đồng dạng với $X_s^*X_t$. Ma trận $Y$ là nửa xác định dương, nên trị riêng lớn nhất của nó là bán kính phổ của nó. Theo @prop:man-rho-norm và $\lVert X_s^* \rVert = \lVert X_s \rVert$,
$$ \lambda_1(Y) = \rho(X_s^*X_t) \le \lVert X_s^*X_t \rVert \le \lVert X_s \rVert \, \lVert X_t \rVert \le 1 . $$
Do đó $Y \preceq I$ theo @prop:psdm-cone, và phần 1 của @prop:psdm-order-rules với $X = B^{u/2}$ cho $A^u \preceq B^u$. Vậy $u \in R$.

Vậy $R$ chứa $0$ và $1$, và khi chứa hai số thì nó chứa trung điểm của chúng. Còn phải đạt đến các số khác bằng giới hạn. Bằng quy nạp theo $m$, mọi số $k/2^m$ trong $[0, 1]$ đều nằm trong $R$. Cho $r \in [0, 1]$ và chọn các số như vậy $r_j \to r$. Với $\lambda > 0$, ánh xạ $t \mapsto \lambda^t$ liên tục, nên @eq:psdm-power cho $A^{r_j} \to A^r$ và $B^{r_j} \to B^r$. Giới hạn bảo toàn thứ tự, nên $r \in R$. Do đó $R = [0, 1]$.

Bước 2: trường hợp tổng quát. Với $r = 0$ cả hai vế đều là $I$. Cho $0 < r \le 1$ và $\varepsilon > 0$. Khi đó $A + \varepsilon I \preceq B + \varepsilon I$ là các ma trận xác định dương, nên $(A + \varepsilon I)^r \preceq (B + \varepsilon I)^r$ theo bước 1. Với $\lambda \ge 0$ ta có $(\lambda + \varepsilon)^r \to \lambda^r$ khi $\varepsilon \to 0$, vì $r > 0$. Vậy hai vế dần đến $A^r$ và $B^r$, và thứ tự vẫn đúng ở giới hạn.
:::

Bước trung điểm với $s = 0$ và $t = 1$ chứng minh @prop:psdm-root-monotone cho các ma trận xác định dương một lần nữa. Số mũ $1$ là lớn nhất có thể, như hệ quả tiếp theo cho thấy.

::: corollary cor:psdm-power-fails (Không lũy thừa nào với số mũ lớn hơn 1 bảo toàn thứ tự) {lean="none: Mathlib không phát biểu điều này"}
Với mỗi $r > 1$ có các ma trận nửa xác định dương $A \preceq B$ trong $M_2$ với $A^r \not\preceq B^r$.
:::

::: proof
Giả sử $r > 1$ và $A^r \preceq B^r$ với mọi cặp ma trận nửa xác định dương $A \preceq B$ trong $M_2$. Khi đó $A^r \preceq B^r$ lại là một cặp như vậy, nên $A^{r^2} = (A^r)^r \preceq (B^r)^r = B^{r^2}$, và bằng quy nạp $A^{r^k} \preceq B^{r^k}$ với mỗi $k$. Chọn $k$ với $r^k \ge 2$. Khi đó @thm:psdm-loewner-heinz với số mũ $2/r^k \le 1$ cho $A^2 \preceq B^2$ với mọi cặp ma trận nửa xác định dương $A \preceq B$ trong $M_2$. Cặp @eq:psdm-pair cho thấy điều này sai.
:::

## Các hình elip của phần mở đầu

Các hình vẽ của @fig:psdm-opening dựa trên sự kiện tiếp theo. Với $M \succeq 0$ trong $M_n$ đặt $E(M) = \{M^{1/2}u : u \in \mathbb{C}^n, \lvert u \rvert \le 1\}$. Với một ma trận đối xứng thực $M$, ta cũng viết $E(M)$ cho tập thực với $u \in \mathbb{R}^n$, và trong $\mathbb{R}^2$ tập này là một hình elip, một đoạn thẳng hoặc một điểm.

::: proposition prop:psdm-ellipsoids (Thứ tự như phép bao hàm giữa các ellipsoid) {lean="none: Mathlib không có ảnh của quả cầu đơn vị ở dạng này"}
Cho $A, B \succeq 0$ trong $M_n$. Khi đó $E(A) \subseteq E(B)$ khi và chỉ khi $A \preceq B$. Điều tương tự đúng với các ma trận đối xứng thực $A$ và $B$ và các tập thực.
:::

::: proof
Với $z \in \mathbb{C}^n$, bất đẳng thức Cauchy-Schwarz cho
$$ \max_{w \in E(A)} \operatorname{Re} z^*w = \max_{\lvert u \rvert \le 1} \operatorname{Re} (A^{1/2}z)^*u = \lvert A^{1/2}z \rvert = (z^*Az)^{1/2} , $$
với giá trị lớn nhất đạt tại $u = A^{1/2}z/\lvert A^{1/2}z \rvert$ khi $A^{1/2}z \neq 0$. Nếu $E(A) \subseteq E(B)$, giá trị lớn nhất trên $E(A)$ nhiều nhất bằng giá trị lớn nhất trên $E(B)$. Vậy $z^*Az \le z^*Bz$ với mọi $z$, và $A \preceq B$.

Ngược lại, cho $A \preceq B$. Ma trận $\begin{pmatrix} B & A^{1/2} \\ A^{1/2} & I \end{pmatrix}$ là nửa xác định dương theo phần 1 của @thm:psdm-block, vì $B \succeq A^{1/2}IA^{1/2} = A$. Phần 2 của cùng định lý đó cho $A^{1/2} = B^{1/2}K$ với $\lVert K \rVert \le 1$. Vậy $A^{1/2}u = B^{1/2}(Ku)$ với $\lvert Ku \rvert \le 1$, và $E(A) \subseteq E(B)$. Bây giờ cho $A$ và $B$ là các ma trận đối xứng thực. Theo @thm:spectral-real, chúng có các cơ sở trực chuẩn thực gồm các vectơ riêng, nên các căn $A^{1/2}$ và $B^{1/2}$ là thực. Nửa đầu của chứng minh với $z$ và $u$ thực cho $x^{\mathsf T}Ax \le x^{\mathsf T}Bx$ với mọi $x \in \mathbb{R}^n$. Điều này là đủ: với một ma trận đối xứng thực $M$ và $z = x + iy$ với $x$ và $y$ thực, $z^*Mz = x^{\mathsf T}Mx + y^{\mathsf T}My$. Vậy $A \preceq B$. Trong nửa sau, ma trận $K$ của chứng minh của @thm:psdm-block là giới hạn của các ma trận thực, nên nó là ma trận thực. Do đó $Ku$ là thực với $u$ thực.
:::

Trong phần mở đầu, $E(A)$ là đoạn thẳng từ $-(1, 1)$ đến $(1, 1)$, vì $A^{1/2}u = (u_1 + u_2)(1, 1)/\sqrt 2$. Chứng minh cho thấy nhiều hơn: với $w$ trong $E(B)$, giá trị lớn nhất của $\operatorname{Re}(z^*w)/\lvert z \rvert$ là $(z^*Bz)^{1/2}/\lvert z \rvert$. Đây là khoảng $E(B)$ vươn xa đến đâu theo hướng $z$, đo trên đường thẳng qua $z$. Với các ma trận thực, gọi hình chiếu vuông góc của $E(M)$ lên một đường thẳng là bóng của nó trên đường thẳng này. Khi đó $A \preceq B$ nói rằng không bóng nào của $E(A)$ dài hơn bóng của $E(B)$ trên cùng đường thẳng đó, như trong @fig:psdm-shadow. Với $z = (1, -3)$ và các bình phương của phần mở đầu, $z^*A^2z = 8$ và $z^*B^2z = 5$, nên $E(A^2)$ vươn xa hơn $E(B^2)$ theo hướng này.

::: figure fig:psdm-shadow {fig=a17-psdm-shadow width=0.62}
Các hình elip $E(A)$ và $E(B)$ với $A = \begin{pmatrix} 1 & 1/2 \\ 1/2 & 1/2 \end{pmatrix}$ và $B = \begin{pmatrix} 9/4 & 1/2 \\ 1/2 & 1 \end{pmatrix}$, và các bóng của chúng trên một đường thẳng nằm ngang, với vectơ đơn vị $z = (1, 0)$. Các bóng có độ dài $2$ và $3$. Vì $B - A = \operatorname{diag}(\tfrac54, \tfrac12) \succeq 0$, bóng của $E(A)$ dài nhiều nhất bằng bóng của $E(B)$ theo mọi hướng.
:::

::: check chk:psdm-order
1. Chỉ ra bằng @prop:psdm-order-rules rằng $I \preceq B$ cho $B^{-1} \preceq I$.
2. Vì sao phần 2 của @prop:psdm-order-rules không áp dụng được cho cặp @eq:psdm-pair?
3. Bước trung điểm trong chứng minh của @thm:psdm-loewner-heinz cho số mũ nào từ $s = 1/2$ và $t = 1$?
:::
