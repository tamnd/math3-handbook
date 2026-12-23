---
title: "Tổng các ma trận ngẫu nhiên"
source: content/P8-high-dimensional-probability/07-matrix-concentration/01-mci-opening.md
source_hash: "6daffd56"
translator: agent
reviewed_by: ""
---

Cho $A_1, \ldots, A_N$ là các ma trận đối xứng $n \times n$ cố định, và đặt $S = \sum_{i \le N} \varepsilon_i A_i$. Chuẩn $\lVert S \rVert$ lớn đến mức nào? Với $n = 1$, bất đẳng thức Hoeffding nói rằng $\mathbb{P}(|S| \ge t) \le 2 e^{-t^2/(2\sigma^2)}$, trong đó $\sigma^2 = \sum_i A_i^2 > 0$. Chứng minh có hai bước. Tính độc lập cho
$$ \mathbb{E} e^{\lambda S} = \prod_i \mathbb{E} e^{\lambda \varepsilon_i A_i} \le \prod_i e^{\lambda^2 A_i^2/2} , $$
và phần còn lại là nhờ bất đẳng thức Markov. Bước thứ hai có một dạng tốt cho ma trận.

Cho $A = Q \operatorname{diag}(\lambda_1, \ldots, \lambda_n) Q^{\mathsf T}$ là một ma trận đối xứng, với $Q$ trực giao (@thm:spectral-real), và cho $f$ là một hàm số thực trên một khoảng chứa mọi $\lambda_i$. Ta đặt
$$ f(A) = Q \operatorname{diag}(f(\lambda_1), \ldots, f(\lambda_n)) Q^{\mathsf T} . $$ {#eq:mci-function}
Nếu $p$ là một đa thức thỏa mãn $p(\lambda_i) = f(\lambda_i)$ với mọi $i$ thì $f(A) = p(A)$, nên cách chọn $Q$ không ảnh hưởng đến kết quả. Với $f = \exp$, đây là [[matrix-exponential|hàm mũ ma trận]] (@thm:exp-diagonal). Với $\log A$ và $A^{-1}$, ma trận $A$ phải [[positive-definite|xác định dương]], và khi đó $e^{\log A} = A$. Vết của $f(A)$ là $\sum_i f(\lambda_i)$.

::: proposition prop:mci-laplace (Phương pháp hàm mũ cho ma trận) {lean="none: không có trong Mathlib"}
Cho $S$ là một ma trận ngẫu nhiên đối xứng $n \times n$, và cho $\lambda > 0$ và $t \in \mathbb{R}$. Khi đó
$$ \mathbb{P}\big( \lambda_{\max}(S) \ge t \big) \le e^{-\lambda t} \, \mathbb{E} \operatorname{tr} e^{\lambda S} . $$ {#eq:mci-laplace}
:::

::: proof
Theo @cor:man-weyl, $\lambda_{\max}$ là một hàm liên tục của ma trận, nên $\lambda_{\max}(S)$ là một biến ngẫu nhiên. Các giá trị riêng của $e^{\lambda S}$ đều dương, và $e^{\lambda \lambda_{\max}(S)}$ là một trong các giá trị riêng này. Vậy $e^{\lambda \lambda_{\max}(S)} \le \operatorname{tr} e^{\lambda S}$. Lấy kỳ vọng và dùng bất đẳng thức Markov (@thm:markov-inequality).
:::

Chuẩn là $\lVert S \rVert = \max(\lambda_{\max}(S), \lambda_{\max}(-S))$, nên dùng @eq:mci-laplace hai lần thì chặn được chuẩn. Dùng vết chỉ làm cận tăng nhiều nhất $n$ lần, vì $\operatorname{tr} e^{\lambda S} \le n e^{\lambda \lambda_{\max}(S)}$. Bù lại, vết là tuyến tính, nên có thể đổi chỗ vết và kỳ vọng.

Bước thứ nhất mới là bước khó, vì bước này dùng $e^{a+b} = e^a e^b$.

::: example ex:mci-two-traces (Hai vết)
Đặt $A = \operatorname{diag}(1, -1)$ và $B = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. Ở đây $A^2 = B^2 = I$, nên chuỗi mũ cho $e^A = (\cosh 1) I + (\sinh 1) A$, và cũng vậy với $B$. Cả ba ma trận $A$, $B$ và $AB$ đều có vết $0$. Vậy
$$ \operatorname{tr}(e^A e^B) = 2 \cosh^2 1 = 4.762 . $$
Tiếp theo, $AB + BA = 0$ và $(A + B)^2 = 2I$. Vậy $e^{A+B} = (\cosh \sqrt2) I + \frac{\sinh \sqrt2}{\sqrt2} (A + B)$, và $\operatorname{tr} e^{A+B} = 2 \cosh \sqrt2 = 4.356$. Tích $e^A e^B$ thậm chí không đối xứng.
:::

Vậy kỳ vọng của $\operatorname{tr} e^{\lambda S}$ không phải là một tích. Có hai bất đẳng thức có thể thay cho đẳng thức. @sec:mci-golden-thompson chứng minh $\operatorname{tr} e^{A+B} \le \operatorname{tr}(e^A e^B)$, và bất đẳng thức này tách ra mỗi lần một số hạng. @sec:mci-lieb thay $e^{X_i}$ bằng kỳ vọng của nó ở bên trong vết, cho mọi số hạng cùng một lúc, và cách này cho đúng phương sai.

Dùng một lưới như trong Chương 6 thì không cần bất đẳng thức nào trong hai bất đẳng thức này, nhưng cận thu được kém hơn. Với $A_i = e_i e_i^{\mathsf T}$ và $N = n$, ma trận $S$ là ma trận đường chéo, và $\lVert S \rVert = 1$. Với một vectơ đơn vị $x$, số $\langle x, Sx \rangle = \sum_i \varepsilon_i x_i^2$ có phương sai $\sum_i x_i^4 \le 1$. Cận hợp trên $e^{cn}$ điểm cho một cận cỡ $\sqrt n$, còn các cận của chương này cho $\sqrt{\log n}$.

::: check chk:mci-opening
1. Hãy tính $f(A)$ với $f(x) = x^2$ bằng @eq:mci-function, và so sánh với tích ma trận $AA$.
2. Vì sao không thể dùng cận @eq:mci-laplace với $\lambda < 0$?
3. Với những ma trận đối xứng $S$ nào thì $\operatorname{tr} e^S = n e^{\lambda_{\max}(S)}$?
:::
