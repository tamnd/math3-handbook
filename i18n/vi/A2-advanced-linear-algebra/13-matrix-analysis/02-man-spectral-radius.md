---
title: Bán kính phổ
source: content/A2-advanced-linear-algebra/13-matrix-analysis/02-man-spectral-radius.md
source_hash: "9d06e8f1"
translator: agent
reviewed_by: ""
---

Với một ma trận chéo hóa được $A = V \Lambda V^{-1}$, các lũy thừa là $A^k = V \Lambda^k V^{-1}$, và trị riêng có độ lớn lớn nhất quyết định chúng tăng ra sao. Mục này chứng minh rằng cùng số đó quyết định sự tăng của $A^k$ với mọi ma trận, trong giới hạn $k \to \infty$, và dùng nó để tính tổng chuỗi $I + A + A^2 + \cdots$. Ta làm việc với ma trận phức, và một ma trận thực là một ma trận phức có các phần tử thực.

::: definition def:man-spectral-radius (Bán kính phổ)
**Bán kính phổ** của một ma trận phức $n \times n$ $A$ là
$$ \rho(A) = \max \{ |\lambda| : \lambda \text{ là một trị riêng của } A \} . $$
:::

::: lean def:man-spectral-radius
:::

Phép quay $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ có các trị riêng $\pm i$ và $\rho = 1$. Ma trận $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ có $\rho = 0$, nhưng nó khác 0, nên $\rho$ không phải là một chuẩn. Nó là một cận dưới của mọi chuẩn toán tử.

::: proposition prop:man-rho-norm (Bán kính phổ và các chuẩn)
Cho $\lVert \cdot \rVert$ là một chuẩn trên $\mathbb{C}^n$. Với mỗi ma trận $n \times n$ $A$, $\rho(A) \le \lVert A \rVert$ theo chuẩn toán tử.
:::

::: proof
Cho $Ax = \lambda x$ với $x \ne 0$. Khi đó $|\lambda| \, \lVert x \rVert = \lVert Ax \rVert \le \lVert A \rVert \, \lVert x \rVert$, nên $|\lambda| \le \lVert A \rVert$.
:::

::: lean prop:man-rho-norm
:::

Cận này có thể kém, như với ma trận $\begin{bmatrix} 0 & 100 \\ 0 & 0 \end{bmatrix}$. Nhưng với mỗi ma trận có một chuẩn đến gần nó.

::: lemma lem:man-norm-near-rho (Một chuẩn gần bán kính phổ) {lean="none: chứng minh cần dạng tam giác Schur và một phép co giãn bằng một ma trận chéo, và nó dài"}
Cho $A$ là một ma trận phức $n \times n$ và $\varepsilon > 0$. Có một chuẩn trên $\mathbb{C}^n$ mà chuẩn toán tử của nó thỏa $\lVert A \rVert \le \rho(A) + \varepsilon$.
:::

::: proof
Theo @thm:spec-schur, $A = U T U^*$ với $U$ unita và $T$ tam giác trên, và các phần tử chéo của $T$ là các trị riêng của $A$. Với $t > 0$, đặt $D = \operatorname{diag}(1, t, \dots, t^{n-1})$. Phần tử $(i, j)$ của $D^{-1} T D$ là $t^{j-i} t_{ij}$. Vậy $D^{-1} T D$ có đường chéo của $T$, và các phần tử phía trên đường chéo của nó dần tới 0 khi $t \to 0$. Chọn $t$ đủ nhỏ để tổng độ lớn của chúng nhỏ hơn $\varepsilon$ trên mỗi hàng. Khi đó $\lVert D^{-1} T D \rVert_\infty \le \rho(A) + \varepsilon$ theo @eq:man-norm-formulas. Đặt $S = U D$ và $\lVert x \rVert = \lVert S^{-1} x \rVert_\infty$, đây là một chuẩn. Vì $S^{-1} A S = D^{-1} T D$,
$$ \lVert A x \rVert = \lVert D^{-1} T D \, S^{-1} x \rVert_\infty \le (\rho(A) + \varepsilon) \lVert x \rVert . $$
:::

## Công thức Gelfand

::: theorem thm:man-gelfand (Công thức Gelfand)
Cho $A$ là một ma trận phức $n \times n$, và cho $\lVert \cdot \rVert$ là một chuẩn trên các ma trận $n \times n$. Khi đó
$$ \rho(A) = \lim_{k \to \infty} \lVert A^k \rVert^{1/k} . $$ {#eq:man-gelfand}
Hơn nữa $A^k \to 0$ khi $k \to \infty$ khi và chỉ khi $\rho(A) < 1$.
:::

::: proof
Cho $\varepsilon > 0$, và cho $\lVert \cdot \rVert_N$ là chuẩn toán tử của @lem:man-norm-near-rho. Hai chuẩn trên các ma trận là tương đương, nên $c \lVert B \rVert_N \le \lVert B \rVert \le C \lVert B \rVert_N$ với mọi $B$, với các hằng số $c, C > 0$. Các trị riêng của $A^k$ là các $\lambda^k$, nhờ dạng tam giác $T^k$, nên $\rho(A^k) = \rho(A)^k$. Theo @prop:man-rho-norm và @prop:man-operator-norm-rules,
$$ c \, \rho(A)^k \le c \lVert A^k \rVert_N \le \lVert A^k \rVert \le C \lVert A \rVert_N^k \le C (\rho(A) + \varepsilon)^k . $$
Lấy căn bậc $k$. Vì $c^{1/k} \to 1$ và $C^{1/k} \to 1$, với $k$ lớn ta được $\rho(A) - \varepsilon \le \lVert A^k \rVert^{1/k} \le \rho(A) + 2\varepsilon$. Điều này chứng minh @eq:man-gelfand.

Nếu $\rho(A) < 1$, chọn $\varepsilon$ với $\rho(A) + \varepsilon < 1$. Khi đó $\lVert A^k \rVert_N \le (\rho(A) + \varepsilon)^k \to 0$. Nếu $\rho(A) \ge 1$, cho $Ax = \lambda x$ với $|\lambda| \ge 1$ và $x \ne 0$. Khi đó $A^k x = \lambda^k x$ không dần tới 0, nên $A^k$ cũng vậy.
:::

::: lean thm:man-gelfand
:::

Bán kính phổ cho bạn biết điều gì xảy ra ở cuối, không phải ở đầu. @fig:man-gelfand cho thấy một ma trận tam giác với $\rho(A) = 0.9$ mà các lũy thừa của nó lúc đầu tăng tới hơn năm lần $\lVert A \rVert_2$ rồi mới giảm. Sự tăng như vậy cần một ma trận không chuẩn tắc. Với một ma trận chuẩn tắc, $\lVert A^k \rVert_2 = \rho(A)^k$ với mọi $k$, theo @exr:man-normal-powers.

::: figure fig:man-gelfand {fig=a2-man-gelfand width=0.95}
Các lũy thừa của $A = \begin{bmatrix} 0.9 & 2 \\ 0 & 0.8 \end{bmatrix}$, với $\rho(A) = 0.9$ và $\lVert A \rVert_2 = 2.31$. (a) $\lVert A^k \rVert_2$ tăng tới 5.42 tại $k = 6$ rồi giảm như $0.9^k$ (nét đứt). (b) $\lVert A^k \rVert_2^{1/k}$ dần tới $\rho(A)$ từ phía trên, và chậm: nó là 1.04 tại $k = 20$ và 0.934 tại $k = 80$.
:::

## Chuỗi Neumann

Với một số $a$ có $|a| < 1$, chuỗi hình học cho $1/(1 - a) = 1 + a + a^2 + \cdots$. Điều tương tự đúng với ma trận.

::: proposition prop:man-neumann (Chuỗi Neumann) {lean="none: Lean chỉ chứng minh chuỗi Neumann khi chuẩn toán tử của A nhỏ hơn 1. Mathlib chưa có phiên bản với giả thiết yếu hơn là bán kính phổ nhỏ hơn 1"}
Cho $\rho(A) < 1$. Khi đó $I - A$ khả nghịch, và
$$ (I - A)^{-1} = \sum_{k=0}^{\infty} A^k , $$ {#eq:man-neumann}
trong đó chuỗi hội tụ theo từng phần tử. Nếu $\lVert A \rVert < 1$ theo một chuẩn toán tử, thì $\lVert (I - A)^{-1} \rVert \le 1 / (1 - \lVert A \rVert)$.
:::

::: proof
Đặt $S_m = I + A + \dots + A^{m-1}$. Khi đó $(I - A) S_m = I - A^m$. Chọn $\varepsilon$ và $\lVert \cdot \rVert_N$ như trong chứng minh của @thm:man-gelfand, với $q = \rho(A) + \varepsilon < 1$. Mỗi phần tử của một ma trận $B$ có độ lớn không quá $C' \lVert B \rVert_N$ với một hằng số $C'$, nên mỗi phần tử của $A^k$ có độ lớn không quá $C' q^k$. So sánh với chuỗi hình học, $S_m$ hội tụ theo từng phần tử tới một ma trận $S$. Vì $A^m \to 0$, giới hạn của $(I - A) S_m = I - A^m$ là $(I - A) S = I$. Với cận, $\lVert S_m \rVert \le \sum_{k < m} \lVert A \rVert^k \le 1 / (1 - \lVert A \rVert)$, và chuẩn của giới hạn cũng thỏa cùng cận đó.
:::

Chuỗi này giải thích khi nào một phép lặp hội tụ. Để giải $x = Bx + c$, một phương pháp bắt đầu tại một $x_0$ bất kỳ và tính $x_{k+1} = B x_k + c$. Sai số $e_k = x_k - x$ thỏa $e_{k+1} = B e_k$, nên $e_k = B^k e_0$. Theo @thm:man-gelfand, phương pháp hội tụ từ mọi điểm đầu khi và chỉ khi $\rho(B) < 1$, và khi đó $x = (I - B)^{-1} c = \sum_k B^k c$. @exr:man-iteration áp dụng điều này cho phương pháp Jacobi.

::: check chk:man-spectral-radius
1. Tìm $\rho(A)$ với $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ và với $\begin{bmatrix} 0 & 2 \\ 2 & 0 \end{bmatrix}$.
2. Có $A^k \to 0$ không, với $A = \begin{bmatrix} 0.5 & 100 \\ 0 & 0.5 \end{bmatrix}$? $\lVert A \rVert_\infty$ bằng bao nhiêu?
3. Tính tổng chuỗi $\sum_k A^k$ với $A = \begin{bmatrix} 0 & 0.5 \\ 0.5 & 0 \end{bmatrix}$.
:::
