---
title: Toán tử Fredholm và chỉ số
source: content/N7-functional-analysis/09-compact-fredholm/07-fred-index.md
source_hash: "04d4c478"
translator: agent
reviewed_by: ""
---

Cho $F$ là một ánh xạ tuyến tính từ $\mathbb{K}^m$ vào $\mathbb{K}^n$, có hạng $r$. Hạt nhân của nó có số chiều $m - r$, và ảnh của nó có đối chiều $n - r$. Hiệu $(m - r) - (n - r) = m - n$ không phụ thuộc vào $F$. Nó như nhau với mọi ánh xạ giữa hai không gian này, nên nó không đổi khi $F$ thay đổi. Trong trường hợp vô hạn chiều, cùng hiệu đó được định nghĩa cho một lớp toán tử, và nó không đổi qua các thay đổi nhỏ và các thay đổi compact. Phép dịch phải $S$ có hạt nhân $\{0\}$ và ảnh có đối chiều $1$, nên hiệu bằng $-1$. @fig:fred-index vẽ $S$ và toán tử liên hợp $S^*$ của nó.

::: figure fig:fred-index {fig=n7-fred-index width=0.95}
Trái: phép dịch phải $S$ biến $e_n$ thành $e_{n+1}$. Hạt nhân của nó là $\{0\}$, và ảnh của nó thiếu hướng $e_1$, nên đối hạt nhân của nó có số chiều $1$. Phải: phép dịch trái $S^*$ biến $e_{n+1}$ thành $e_n$ và $e_1$ thành $0$. Hạt nhân của nó được sinh bởi $e_1$, và nó là toàn ánh.
:::

## Chỉ số

::: definition def:fred-operator (Toán tử Fredholm)
Cho $X$ và $Y$ là các không gian Banach. Một toán tử $F \in B(X, Y)$ là một **toán tử Fredholm** nếu hạt nhân $\ker F$ của nó hữu hạn chiều và ảnh $\operatorname{ran} F$ của nó có đối chiều hữu hạn trong $Y$.
:::

::: lean def:fred-operator
:::

::: definition def:fred-index (Chỉ số)
Đối hạt nhân của $F \in B(X, Y)$ là không gian thương $\operatorname{coker} F = Y / \operatorname{ran} F$. **Chỉ số của toán tử Fredholm** $F$ là
$$ \operatorname{ind} F = \dim \ker F - \dim \operatorname{coker} F . $$
:::

::: lean def:fred-index
:::

Đối chiều trong định nghĩa là số chiều của đối hạt nhân như một không gian vectơ, không kèm tôpô nào. Bổ đề sau chỉ ra rằng khi đó ảnh là đóng.

::: lemma lem:fred-closed-range (Ảnh có đối chiều hữu hạn thì đóng)
Cho $X$ và $Y$ là các không gian Banach, và cho $F \in B(X, Y)$ có ảnh với đối chiều hữu hạn. Khi đó $\operatorname{ran} F$ đóng.
:::

::: proof
Lấy $y_1, \dots, y_c \in Y$ mà các lớp của chúng tạo thành một cơ sở của $Y / \operatorname{ran} F$. Hạt nhân của $F$ đóng, nên $X / \ker F$ là một không gian Banach (@thm:bsp-quotient-banach), và $F$ cảm sinh trên nó một toán tử bị chặn đơn ánh $\tilde F$, với $\tilde F(x + \ker F) = F x$. Định nghĩa $\Phi \colon (X / \ker F) \times \mathbb{K}^c \to Y$ bởi $\Phi(\xi, a) = \tilde F \xi + \sum_i a_i y_i$, với chuẩn $\lVert \xi \rVert + \sum_i |a_i|$ trên tích. Ánh xạ $\Phi$ bị chặn, tuyến tính và song ánh. Theo @thm:omap-bounded-inverse, nghịch đảo của nó bị chặn. Vậy $\operatorname{ran} F = \Phi \big( (X / \ker F) \times \{0\} \big)$ là nghịch ảnh của một tập đóng qua ánh xạ bị chặn $\Phi^{-1}$, và nó đóng.
:::

::: lean lem:fred-closed-range
:::

Vậy đối hạt nhân của một toán tử Fredholm là một không gian định chuẩn hữu hạn chiều. Sau đây là các ví dụ đầu tiên.

1. Một toán tử khả nghịch có chỉ số $0$. Một toán tử giữa các không gian hữu hạn chiều là Fredholm, với chỉ số $\dim X - \dim Y$.
2. Cho $T \in B(X)$ compact, và cho $z \ne 0$. Theo @thm:fred-riesz và @prop:fred-solvability, $z - T$ là một toán tử Fredholm, và chỉ số của nó bằng $0$.
3. Cho $X_1$ là một không gian con đóng có đối chiều hữu hạn $c$ trong $X$. Phép bao hàm từ $X_1$ vào $X$ là một toán tử Fredholm với chỉ số $-c$.

::: proposition prop:fred-shift-index (Chỉ số của các phép dịch)
Trên $\ell^p$, với $1 \le p \le \infty$, phép dịch phải $S$ là một toán tử Fredholm với $\operatorname{ind} S = -1$, và phép dịch trái $S^*$ là một toán tử Fredholm với $\operatorname{ind} S^* = 1$.
:::

::: proof
Toán tử $S$ là đơn ánh, và ảnh của nó là tập các $x$ với $x_1 = 0$. Ảnh này là hạt nhân của $x \mapsto x_1$, nên nó có đối chiều $1$. Toán tử $S^*$ là toàn ánh, vì $S^* S = I$, và hạt nhân của nó là tập các $x$ với $x_k = 0$ khi $k \ge 2$, được sinh bởi $e_1$.
:::

::: lean prop:fred-shift-index
:::

## Tích và các thay đổi nhỏ

::: proposition prop:fred-index-product (Chỉ số của một tích)
Cho $X$, $Y$ và $Z$ là các không gian Banach, và cho $F \in B(X, Y)$ và $G \in B(Y, Z)$ là các toán tử Fredholm. Khi đó $G F$ là một toán tử Fredholm, và $\operatorname{ind} (G F) = \operatorname{ind} F + \operatorname{ind} G$.
:::

::: proof
Cho $d = \dim(\ker G \cap \operatorname{ran} F)$. Hạt nhân của $G F$ là tập các $x$ với $F x \in \ker G$. Ánh xạ $F$ biến tập này lên $\ker G \cap \operatorname{ran} F$, với hạt nhân $\ker F$. Vậy $\dim \ker (G F) = \dim \ker F + d$. Với ảnh, $Z / \operatorname{ran} (G F)$ có số chiều $\dim \operatorname{coker} G + \dim \big( \operatorname{ran} G / G(\operatorname{ran} F) \big)$. Ánh xạ $G$ cảm sinh một song ánh từ $Y / (\operatorname{ran} F + \ker G)$ lên $\operatorname{ran} G / G(\operatorname{ran} F)$. Không gian $(\operatorname{ran} F + \ker G) / \operatorname{ran} F$ có số chiều $\dim \ker G - d$. Vậy
$$ \dim \operatorname{coker} (G F) = \dim \operatorname{coker} G + \dim \operatorname{coker} F - \dim \ker G + d . $$
Cả hai số chiều đều hữu hạn, và hiệu của chúng là $\operatorname{ind} F + \operatorname{ind} G$.
:::

::: lean prop:fred-index-product
:::

::: proposition prop:fred-open (Các toán tử Fredholm tạo thành một tập mở)
Cho $X$ và $Y$ là các không gian Banach, và cho $F \in B(X, Y)$ là một toán tử Fredholm. Có một $\delta > 0$ sao cho mỗi $G \in B(X, Y)$ với $\lVert G - F \rVert < \delta$ là một toán tử Fredholm với $\operatorname{ind} G = \operatorname{ind} F$.
:::

::: proof
Viết $X = \ker F \oplus X_1$ với $X_1$ đóng (@prop:hahn-finite-complemented), và $Y = \operatorname{ran} F \oplus Y_1$ với $\dim Y_1 = \dim \operatorname{coker} F$. Với $G \in B(X, Y)$, định nghĩa $\Phi_G \colon X_1 \times Y_1 \to Y$ bởi $\Phi_G(x, y) = G x + y$. Ánh xạ $\Phi_F$ bị chặn và song ánh, nên nó có nghịch đảo bị chặn theo @thm:omap-bounded-inverse. Ngoài ra $\lVert \Phi_G - \Phi_F \rVert \le \lVert G - F \rVert$. Như trong chứng minh của @cor:cmap-invertible-open, $\Phi_G = \Phi_F \big( I - \Phi_F^{-1} (\Phi_F - \Phi_G) \big)$ khả nghịch nếu $\lVert G - F \rVert < \delta = 1 / \lVert \Phi_F^{-1} \rVert$. Cố định một $G$ như vậy, và cho $\iota$ là phép bao hàm từ $X_1$ vào $X$. Khi đó $G \iota$ là đơn ánh, và ảnh $G(X_1) = \Phi_G(X_1 \times \{0\})$ của nó có phần bù $Y_1$. Vậy $G \iota$ là Fredholm với chỉ số $-\dim Y_1 = -\dim \operatorname{coker} F$. Ảnh của $G$ chứa $G(X_1)$, nên nó có đối chiều hữu hạn. Hạt nhân của $G$ chỉ giao $X_1$ tại $0$, nên $\dim \ker G \le \dim \ker F$. Do đó $G$ là Fredholm. Theo ví dụ 3 ở trên, $\iota$ có chỉ số $-\dim \ker F$. Theo @prop:fred-index-product, $\operatorname{ind} G = \operatorname{ind} (G \iota) - \operatorname{ind} \iota = \operatorname{ind} F$.
:::

::: lean prop:fred-open
:::

::: theorem thm:fred-index-stable (Nhiễu compact không làm đổi chỉ số)
Cho $X$ và $Y$ là các không gian Banach, cho $F \in B(X, Y)$ là một toán tử Fredholm, và cho $T \in B(X, Y)$ compact. Khi đó $F + T$ là một toán tử Fredholm, và $\operatorname{ind} (F + T) = \operatorname{ind} F$.
:::

::: proof
Lấy $X_1$ và $Y_1$ như trong chứng minh vừa rồi. Ánh xạ $F$ biến $X_1$ song ánh lên không gian Banach $\operatorname{ran} F$ (đóng theo @lem:fred-closed-range), nên nó có nghịch đảo bị chặn ở đó. Cho $Q$ là phép chiếu từ $Y$ lên $\operatorname{ran} F$ dọc theo $Y_1$, bị chặn theo @thm:omap-complemented, và đặt $G = (F|_{X_1})^{-1} Q \in B(Y, X)$. Khi đó
$$ G F = I - P_1 , \qquad F G = I - P_2 , $$
trong đó $P_1$ là phép chiếu từ $X$ lên $\ker F$ dọc theo $X_1$, và $P_2 = I - Q$. Cả hai đều có hạng hữu hạn. Vậy $G (F + T) = I - T_1$ và $(F + T) G = I - T_2$ với $T_1 = P_1 - G T$ và $T_2 = P_2 - T G$ compact (@prop:fred-ideal). Bây giờ $\ker (F + T) \subseteq \ker (I - T_1)$, một không gian hữu hạn chiều theo @thm:fred-riesz. Và $\operatorname{ran} (F + T) \supseteq \operatorname{ran} (I - T_2)$, một không gian con có đối chiều hữu hạn theo @prop:fred-solvability. Vậy $F + T$ là Fredholm.

Điều này cũng đúng với $F + t T$ khi $0 \le t \le 1$. Hàm $t \mapsto \operatorname{ind} (F + t T)$ là hằng địa phương trên $[0, 1]$, theo @prop:fred-open, vì $\lVert (F + s T) - (F + t T) \rVert = |s - t| \lVert T \rVert$. Khi đó tập các $t$ mà tại đó hàm nhận giá trị $\operatorname{ind} F$ vừa mở vừa đóng trong $[0, 1]$, và nó chứa $0$. Vì $[0, 1]$ liên thông, tập này là toàn bộ $[0, 1]$.
:::

::: lean thm:fred-index-stable
:::

Chứng minh chứa cả hai nửa của định lý Atkinson: một toán tử $F \in B(X, Y)$ là Fredholm khi và chỉ khi có một $G \in B(Y, X)$ sao cho $G F - I$ và $F G - I$ compact. Đoạn đầu dựng $G$ cho một toán tử Fredholm $F$, rồi chỉ ra, với $T = 0$, rằng một $G$ như vậy buộc $F$ là Fredholm. Với $F = I$, định lý lại cho ta biết $I - T$ có chỉ số $0$.

::: check chk:fred-index
1. Cho $P$ là phép chiếu trực giao từ $\ell^2$ lên không gian sinh bởi $e_1$. Toán tử $P$ có là một toán tử Fredholm không? Còn $I - P$ thì sao? Tìm chỉ số khi nó tồn tại.
2. Cho $F \in B(X)$ là một toán tử Fredholm đơn ánh với chỉ số $0$. Toán tử $F$ có khả nghịch không?
3. Cho $F \in B(X, Y)$ là một toán tử Fredholm, và cho $X_1 \subseteq X$ là một không gian con đóng có đối chiều hữu hạn $c$. Thu hẹp của $F$ lên $X_1$ có là một toán tử Fredholm không? Chỉ số của nó bằng bao nhiêu?
:::
