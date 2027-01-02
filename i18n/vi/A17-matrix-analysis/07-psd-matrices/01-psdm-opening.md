---
title: Một bất đẳng thức bị phép bình phương phá vỡ
source: content/A17-matrix-analysis/07-psd-matrices/01-psdm-opening.md
source_hash: "1e9b616f"
translator: agent
reviewed_by: ""
---

Chương 4 đã gặp cặp ma trận
$$ A = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} , \qquad B = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} $$ {#eq:psdm-pair}
trong @sec:shor-trace-functions. Hiệu $B - A = \operatorname{diag}(1, 0)$ là nửa xác định dương, nên $A \preceq B$. Các bình phương là $A^2 = 2A$ và
$$ B^2 = \begin{pmatrix} 5 & 3 \\ 3 & 2 \end{pmatrix} , \qquad B^2 - A^2 = \begin{pmatrix} 3 & 1 \\ 1 & 0 \end{pmatrix} . $$
Định thức của $B^2 - A^2$ là $-1$, nên một trị riêng của nó là âm. Với $x = (1, -3)$ ta được $x^*(B^2 - A^2)x = 3 - 6 = -3$. Vậy $A \preceq B$ đúng và $A^2 \preceq B^2$ không đúng.

Các căn bậc hai thì tốt hơn. Từ $A^2 = 2A$ ta được $(A/\sqrt 2)^2 = A$. Ma trận $A/\sqrt 2$ là nửa xác định dương, nên theo @thm:spec-square-root nó là căn bậc hai dương $A^{1/2}$. Với $B$ ta dùng @lem:psdm-root-two ở dưới với $\det B = 1$ và $\operatorname{tr} B = 3$. Bổ đề cho $B^{1/2} = (B + I)/\sqrt 5$, và
$$ B^{1/2} - A^{1/2} = \frac{1}{\sqrt 5}\begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix} - \frac{1}{\sqrt 2}\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} . $$
Ma trận này có vết $\sqrt 5 - \sqrt 2 \approx 0.822$ và định thức $1 - 3/\sqrt{10} \approx 0.051$. Cả hai số đều dương, nên cả hai trị riêng đều dương, và $A^{1/2} \preceq B^{1/2}$. Mục 7.3 chứng minh rằng căn bậc hai luôn bảo toàn thứ tự. Hình mở đầu của chương (@fig:psdm-opening) vẽ bốn ma trận này.

Những phép toán nào bảo toàn thứ tự, và những phép toán nào phá vỡ nó? Mục này cố định các thuật ngữ và gom lại các sự kiện mà phần còn lại của chương dùng.

## Thuật ngữ và lũy thừa

Mọi ma trận đều là ma trận phức. Một ma trận $A \in M_n$ là [[positive-semidefinite|nửa xác định dương]], và ta viết $A \succeq 0$, khi $A$ là ma trận Hermite và $x^*Ax \ge 0$ với mọi $x \in \mathbb{C}^n$. Ma trận đó là [[positive-definite|xác định dương]], và ta viết $A \succ 0$, khi ngoài ra $x^*Ax > 0$ với mọi $x \neq 0$. Đây là các toán tử dương và các toán tử xác định dương trên $\mathbb{C}^n$ của A2 (@def:spec-positive-operator). A1 có trường hợp thực (@def:positive-definite, @def:positive-semidefinite). Như trong Chương 2, $A \preceq B$ có nghĩa là $B - A \succeq 0$ với $A, B \in H_n$, và $B \succeq A$ có cùng nghĩa đó. Ta không dùng ký hiệu $\prec$ giữa các ma trận.

Với một tập $S \subseteq \{1, \dots, n\}$, ta viết $A[S]$ cho ma trận con chính của $A$ với các hàng và các cột trong $S$. Đây là ma trận $A[S, S]$ của Chương 5 (@sec:uinv-compound).

Cho $A \succeq 0$ với một cơ sở trực chuẩn gồm các vectơ riêng $u_1, \dots, u_n$ và các trị riêng $\lambda_1, \dots, \lambda_n \ge 0$. Với $r > 0$ ta đặt
$$ A^r = \sum_{i = 1}^n \lambda_i^r u_iu_i^* . $$ {#eq:psdm-power}
Trên không gian riêng của một trị riêng $\lambda$ của $A$, ma trận này tác động như $\lambda^r$ lần ma trận đơn vị, nên nó không phụ thuộc vào cách chọn các vectơ riêng. Nó là ma trận $f(A)$ của @sec:shor-trace-functions với $f(t) = t^r$ trên $[0, \infty)$. Ta đặt $A^0 = I$, cả khi $A$ suy biến. Với $A \succ 0$, công thức này định nghĩa $A^r$ với mọi số thực $r$, và $A^{-1}$ là nghịch đảo của $A$. Các quy tắc quen thuộc đúng với $r, s \ge 0$, và đúng với mọi số thực $r, s$ khi $A \succ 0$: $A^rA^s = A^{r + s}$, $(A^r)^s = A^{rs}$, mọi lũy thừa của $A$ giao hoán với nhau, $A^r \succeq 0$, và $(UAU^*)^r = UA^rU^*$ với một ma trận unita $U$. Mỗi quy tắc đúng với các số $\lambda_i$, và các ma trận có cùng các vectơ riêng $u_i$. Nói riêng, $A^{1/2}$ là nửa xác định dương với bình phương bằng $A$, nên nó là căn bậc hai dương của @thm:spec-square-root. Với $A \succ 0$ ta có $A^{-1/2} = (A^{1/2})^{-1}$.

Với các ma trận $2 \times 2$, căn bậc hai có một công thức tường minh.

::: lemma lem:psdm-root-two (Căn bậc hai của một ma trận $2 \times 2$) {lean="none: Mathlib có căn bậc hai dương, nhưng không có công thức này"}
Cho $Y \in M_2$ với $Y \succeq 0$ và $Y \neq 0$. Đặt $d = \det Y$ và $t = \operatorname{tr} Y$. Khi đó $t + 2\sqrt d > 0$ và
$$ Y^{1/2} = \frac{Y + \sqrt d \, I}{\sqrt{t + 2\sqrt d}} . $$ {#eq:psdm-root-two}
:::

::: proof
Cho $\mu_1, \mu_2 \ge 0$ là các trị riêng của $Y$, và đặt $R = Y^{1/2}$. Các trị riêng của $R$ là $\sqrt{\mu_1}$ và $\sqrt{\mu_2}$. Vậy $\det R = \sqrt{\mu_1\mu_2} = \sqrt d$, và $s = \operatorname{tr} R = \sqrt{\mu_1} + \sqrt{\mu_2}$ là số dương, vì $Y \neq 0$. Theo định lý Cayley-Hamilton, $R^2 - sR + \sqrt d \, I = 0$, nên $Y + \sqrt d \, I = sR$. Cuối cùng $s^2 = \mu_1 + \mu_2 + 2\sqrt{\mu_1\mu_2} = t + 2\sqrt d$. Chia cho $s = \sqrt{t + 2\sqrt d}$.
:::

## Các sự kiện cơ bản

Bổ đề tiếp theo gom lại các sự kiện về một ma trận nửa xác định dương mà về sau ta dùng mà không nhắc lại.

::: lemma lem:psdm-basics (Các sự kiện cơ bản) {lean="none: Mathlib có phần lớn các phần cho ma trận trên một trường có thứ tự, nhưng không ở dạng này"}
Cho $A \in H_n$.

1. $A \succeq 0$ khi và chỉ khi mọi trị riêng của $A$ đều ít nhất bằng $0$. Điều này đúng khi và chỉ khi $A = X^*X$ với một $X \in M_{k, n}$ và một $k$ nào đó. Ngoài ra, $A \succ 0$ khi và chỉ khi mọi trị riêng đều dương. Điều này đúng khi và chỉ khi $A \succeq 0$ và $A$ khả nghịch, và khi và chỉ khi $A = X^*X$ với $X \in M_{k, n}$ có hạng $n$.
2. Nếu $A \succeq 0$ và $X \in M_{n, k}$, thì $X^*AX \succeq 0$. Nếu $A \succ 0$ và $X$ có hạng $k$, thì $X^*AX \succ 0$. Nói riêng, mỗi ma trận con chính $A[S]$ của một ma trận nửa xác định dương (xác định dương) là nửa xác định dương (xác định dương).
3. Nếu $A \succeq 0$, thì $|a_{ij}|^2 \le a_{ii}a_{jj}$ với mọi $i, j$. Nếu ngoài ra $a_{ii} = 0$, thì hàng $i$ và cột $i$ của $A$ bằng không.
4. Nếu $A \succeq 0$ và $x^*Ax = 0$, thì $Ax = 0$.
5. Nếu $A, B \succeq 0$, thì $\operatorname{tr}(AB) \ge 0$, với dấu bằng khi và chỉ khi $AB = 0$. Một ma trận $H \in H_n$ là nửa xác định dương khi và chỉ khi $\operatorname{tr}(HB) \ge 0$ với mọi $B \succeq 0$.
6. Với $X \in M_{m, n}$, $\lVert X \rVert \le 1$ khi và chỉ khi $X^*X \preceq I$. Với $H \in H_n$ và $c \ge 0$, $\lVert H \rVert \le c$ khi và chỉ khi $-cI \preceq H \preceq cI$.
:::

::: proof
Phần 1. Hai điều kiện đầu tương đương theo @thm:spec-square-root, và cùng định lý đó cho $A = R^*R$ với $R = A^{1/2}$. Ngược lại, $A = X^*X$ cho $x^*Ax = \lvert Xx \rvert^2 \ge 0$. Với trường hợp xác định dương, khai triển $x$ theo một cơ sở trực chuẩn gồm các vectơ riêng, $x = \sum_i c_iu_i$. Khi đó $x^*Ax = \sum_i \lambda_i|c_i|^2$, và số này dương với mọi $x \neq 0$ khi và chỉ khi mọi $\lambda_i > 0$. Mọi $\lambda_i > 0$ có nghĩa là chúng đều $\ge 0$ và $0$ không là trị riêng. Nếu $X$ có hạng $n$, thì $Xx \neq 0$ với $x \neq 0$, nên $x^*X^*Xx > 0$. Ngược lại, $X = A^{1/2}$ có hạng $n$ khi $A \succ 0$.

Phần 2. Ma trận $X^*AX$ là ma trận Hermite, và $y^*X^*AXy = (Xy)^*A(Xy) \ge 0$. Nếu $X$ có hạng $k$ và $y \neq 0$, thì $Xy \neq 0$, và $A \succ 0$ làm cho số này dương. Với $A[S]$, lấy $X$ là ma trận có các cột $e_i$ với $i \in S$.

Phần 3. Theo phần 2 với $S = \{i, j\}$, ma trận $\begin{pmatrix} a_{ii} & a_{ij} \\ \bar a_{ij} & a_{jj} \end{pmatrix}$ là nửa xác định dương. Định thức của nó là tích của hai trị riêng của nó, nên $a_{ii}a_{jj} - |a_{ij}|^2 \ge 0$. Nếu $a_{ii} = 0$, điều này cho $a_{ij} = 0$ với mọi $j$, và $a_{ji} = \bar a_{ij} = 0$.

Phần 4. Đặt $R = A^{1/2}$. Khi đó $0 = x^*Ax = x^*R^*Rx = \lvert Rx \rvert^2$, nên $Rx = 0$ và $Ax = R(Rx) = 0$.

Phần 5. Vết không đổi qua các phép hoán vị vòng quanh, nên $\operatorname{tr}(AB) = \operatorname{tr}(A^{1/2}BA^{1/2})$. Ma trận $C = A^{1/2}BA^{1/2}$ là nửa xác định dương theo phần 2, nên vết của nó, tổng các trị riêng của nó, ít nhất bằng $0$. Nếu vết bằng $0$, thì mọi trị riêng của $C$ bằng $0$, và $C = 0$ theo định lý phổ. Bây giờ $C = Z^*Z$ với $Z = B^{1/2}A^{1/2}$, và $\operatorname{tr}(Z^*Z) = \sum_{i, j} |z_{ij}|^2 = 0$ cho $Z = 0$. Vậy $BA = B^{1/2}ZA^{1/2} = 0$ và $AB = (BA)^* = 0$. Ngược lại, $AB = 0$ cho vết bằng $0$. Với khẳng định cuối, một chiều là khẳng định đầu. Với chiều kia, lấy $B = xx^*$, ma trận này nửa xác định dương theo phần 1. Khi đó $\operatorname{tr}(Hxx^*) = x^*Hx \ge 0$ với mọi $x$.

Phần 6. Theo @def:man-operator-norm, $\lVert X \rVert \le 1$ có nghĩa là $\lvert Xx \rvert^2 \le \lvert x \rvert^2$ với mọi $x$. Điều này là $x^*(I - X^*X)x \ge 0$ với mọi $x$, tức là $X^*X \preceq I$. Với $H \in H_n$ có các trị riêng $\lambda_i$ và $c > 0$, áp dụng điều này cho $X = H/c$. Vậy $\lVert H \rVert \le c$ khi và chỉ khi $c^2I - H^2 \succeq 0$. Ma trận $c^2I - H^2$ có các trị riêng $c^2 - \lambda_i^2$, còn $cI - H$ và $cI + H$ có các trị riêng $c - \lambda_i$ và $c + \lambda_i$. Theo phần 1, cả ba điều kiện đều nói rằng $|\lambda_i| \le c$ với mỗi $i$. Trường hợp $c = 0$ nói rằng $H = 0$ ở cả hai vế.
:::

Phần 3 cho một phép kiểm tra nhanh theo một chiều. Ma trận $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ không nửa xác định dương, vì $|a_{12}|^2 = 4 > 1 = a_{11}a_{22}$.

## Thứ tự và nón của nó

::: proposition prop:psdm-cone (Nón và thứ tự) {lean="none: Mathlib có thứ tự bộ phận trên các ma trận Hermite cho bởi các hiệu nửa xác định dương, nhưng không có mọi phần ở đây"}
1. Các ma trận nửa xác định dương trong $H_n$ tạo thành một nón lồi đóng. Vậy $sA + tB \succeq 0$ với $A, B \succeq 0$ và $s, t \ge 0$, và giới hạn của các ma trận nửa xác định dương là nửa xác định dương. Nếu $A \succeq 0$ và $-A \succeq 0$, thì $A = 0$.
2. Quan hệ $\preceq$ là một thứ tự bộ phận trên $H_n$. Nếu $A \preceq B$, thì $A + C \preceq B + C$ với $C \in H_n$ và $tA \preceq tB$ với $t \ge 0$. Nếu $A_k \preceq B_k$ với mọi $k$, $A_k \to A$ và $B_k \to B$, thì $A \preceq B$.
3. Với $A \in H_n$ ta có $\lambda_n(A)I \preceq A \preceq \lambda_1(A)I$. Nếu $A \succeq 0$ và $\varepsilon > 0$, thì $A + \varepsilon I \succ 0$.
:::

::: proof
Phần 1. Với mỗi $x$, $x^*(sA + tB)x = s\,x^*Ax + t\,x^*Bx \ge 0$. Nếu $A_k \to A$ theo từng phần tử, thì $A$ là ma trận Hermite và $x^*A_kx \to x^*Ax$, nên $x^*Ax \ge 0$. Nếu $A \succeq 0$ và $-A \succeq 0$, thì theo @lem:psdm-basics mọi trị riêng của $A$ bằng $0$, và $A = 0$ theo định lý phổ.

Phần 2. $A \preceq A$ vì $0 \succeq 0$. Nếu $A \preceq B$ và $B \preceq A$, thì $B - A$ và $A - B$ là nửa xác định dương, nên $A = B$ theo phần 1. Nếu $A \preceq B \preceq C$, thì $C - A = (C - B) + (B - A) \succeq 0$. Hai quy tắc đúng vì $(B + C) - (A + C) = B - A$ và $tB - tA = t(B - A)$. Khẳng định cuối là phần 1 áp dụng cho $B_k - A_k$.

Phần 3. Các ma trận $A - \lambda_n(A)I$ và $\lambda_1(A)I - A$ có các trị riêng $\lambda_i(A) - \lambda_n(A)$ và $\lambda_1(A) - \lambda_i(A)$, các số này ít nhất bằng $0$. Các trị riêng của $A + \varepsilon I$ là $\lambda_i(A) + \varepsilon > 0$.
:::

Thứ tự này không toàn phần. Chương 2 đã đưa ra các ma trận $\operatorname{diag}(1, 0)$ và $\operatorname{diag}(0, 1)$, và không hiệu nào của chúng là nửa xác định dương. Với các ma trận thực $2 \times 2$, ta có thể vẽ nón này. Viết một ma trận đối xứng thực thành
$$ \begin{pmatrix} u + v & w \\ w & u - v \end{pmatrix} $$
với các số thực $u$, $v$ và $w$. Vết của nó là $2u$ và định thức của nó là $u^2 - v^2 - w^2$. Cả hai trị riêng đều ít nhất bằng $0$ khi và chỉ khi vết và định thức đều ít nhất bằng $0$. Vậy ma trận là nửa xác định dương khi và chỉ khi $u \ge \sqrt{v^2 + w^2}$, và nón này là một nón tròn quanh trục của các bội của $I$. @fig:psdm-cone cho thấy nón này cùng với hai ma trận của phần mở đầu.

::: figure fig:psdm-cone {fig=a17-psdm-cone width=0.7}
Ma trận đối xứng thực với các phần tử $u + v$, $w$, $w$ và $u - v$ là điểm $(v, w, u)$. Các ma trận nửa xác định dương tạo thành nón tròn $u \ge \sqrt{v^2 + w^2}$. Điểm $B - A = \operatorname{diag}(1, 0)$ của phần mở đầu là $(\tfrac12, 0, \tfrac12)$, nằm trên mặt của nón. Điểm $B^2 - A^2$ là $(\tfrac32, 1, \tfrac32)$, và nó nằm bên ngoài, vì $\sqrt{13}/2 > 3/2$.
:::

Trong hình, $A \preceq B$ nói rằng $B - A$ nằm trong nón $\mathcal{C}$. Nói cách khác, $B$ nằm trong bản sao $A + \mathcal{C}$ của nón với đỉnh được dời đến $A$. Bản sao có đỉnh tại $A^2$ không chứa $B^2$.

::: check chk:psdm-opening
1. Bình phương $A/\sqrt 2$ với ma trận $A$ của @eq:psdm-pair, và giải thích vì sao kết quả chứng minh $A^{1/2} = A/\sqrt 2$.
2. Dùng @lem:psdm-root-two để tìm căn bậc hai của $\begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$, và kiểm tra câu trả lời của bạn bằng cách bình phương nó.
3. Chỉ ra bằng @lem:psdm-basics rằng $\begin{pmatrix} 1 & 0 & 1 \\ 0 & 0 & 1 \\ 1 & 1 & 2 \end{pmatrix}$ không nửa xác định dương.
:::
