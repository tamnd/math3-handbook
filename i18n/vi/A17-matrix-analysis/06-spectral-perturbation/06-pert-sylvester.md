---
title: Phương trình AX - XB = Y
source: content/A17-matrix-analysis/06-spectral-perturbation/06-pert-sylvester.md
source_hash: "a0dd913a"
translator: agent
reviewed_by: ""
---

Hai mục tiếp theo so sánh các vectơ riêng thay cho các trị riêng. Cho $A$ là ma trận Hermite, và cho $\hat A = A + H$. Các vectơ riêng của $A$ ứng với một nhóm trị riêng sinh ra một không gian con. Không gian con này quay bao xa khi $A$ đổi thành $\hat A$? Mục 6.7 chỉ ra rằng câu trả lời đến từ một phương trình tuyến tính với một ma trận ẩn $X$. Mục này nghiên cứu phương trình đó.

Cho $A \in M_m$, $B \in M_n$ và $Y \in \mathbb{C}^{m \times n}$. Ta gọi
$$ AX - XB = Y , \qquad X \in \mathbb{C}^{m \times n} , $$ {#eq:pert-sylvester}
là **phương trình Sylvester** của $A$ và $B$. Ánh xạ $X \mapsto AX - XB$ là tuyến tính trên không gian $\mathbb{C}^{m \times n}$. Theo @cor:tp-sylvester, dùng với $-B$ thay cho $B$, phương trình có đúng một nghiệm với mỗi $Y$ khi và chỉ khi $A$ và $B$ không có trị riêng chung.

Với $m = n = 1$ phương trình là $ax - xb = y$, với nghiệm $x = y/(a - b)$ khi $a \ne b$. Vậy nghiệm lớn khi $a$ và $b$ gần nhau, và $|x| = |y|/|a - b|$. Với các ma trận, ta muốn một cận cùng dạng: chuẩn của $X$ nhiều nhất bằng chuẩn của $Y$ chia cho khoảng cách giữa hai phổ. Điều này đúng trong một số trường hợp, và trong các trường hợp khác nó chỉ đúng với một hằng số.

## Hai phổ tách nhau

Với hai tập hữu hạn $S$ và $T$ các số phức, ta gọi số $\min\{|s - t| : s \in S, t \in T\}$ là độ tách của chúng. Khi $S$ và $T$ là các tập trị riêng của hai ma trận, số này là **độ tách giữa hai phổ**. Ta dùng cùng các từ này cho hai phần của các trị riêng của một ma trận. Nếu $A$ và $B$ có độ tách $\delta > 0$, thì chúng không có trị riêng chung, và phương trình Sylvester có đúng một nghiệm.

Về các chuẩn, ta dùng các chuẩn bất biến unita $\lVert \cdot \rVert_\Phi$ của Chương 5. Cho $X$ là một ma trận cỡ $m \times n$ và đặt $s = \max(m, n)$. Khi đó $\lVert X \rVert_\Phi$ là chuẩn của ma trận cỡ $s \times s$ có $X$ ở góc trên bên trái và các số 0 ở mọi chỗ khác, trong đó $\Phi$ là một hàm cỡ đối xứng trên $\mathbb{R}^s$ (Mục 5.2). Vậy $\lVert X \rVert_\Phi = \Phi(\sigma_1(X), \dots, \sigma_s(X))$. Điều này bao gồm chuẩn toán tử và chuẩn Frobenius.

::: theorem thm:pert-sylvester (Một cận cho phương trình Sylvester) {lean="none: Mathlib không có chuẩn bất biến unita"}
Cho $A \in M_m$ khả nghịch và $B \in M_n$. Cho $r \ge 0$ và $\delta > 0$ là các số với
$$ \lVert A^{-1} \rVert \le \frac{1}{r + \delta} , \qquad \lVert B \rVert \le r . $$
Khi đó với mỗi $Y \in \mathbb{C}^{m \times n}$ phương trình $AX - XB = Y$ có đúng một nghiệm $X$, và
$$ \delta \, \lVert X \rVert_\Phi \le \lVert Y \rVert_\Phi $$ {#eq:pert-sylvester-bound}
với mỗi hàm cỡ đối xứng $\Phi$.
:::

::: proof
Cho $X$ là một nghiệm. Nhân phương trình với $A^{-1}$ ở bên trái: $X = A^{-1}Y + A^{-1}XB$. Theo bất đẳng thức tam giác và @prop:uinv-ideal cho các ma trận chữ nhật,
$$ \lVert X \rVert_\Phi \le \lVert A^{-1} \rVert \, \lVert Y \rVert_\Phi + \lVert A^{-1} \rVert \, \lVert X \rVert_\Phi \, \lVert B \rVert \le \frac{\lVert Y \rVert_\Phi + r\lVert X \rVert_\Phi}{r + \delta} . $$
Nhân với $r + \delta$ và trừ đi $r\lVert X \rVert_\Phi$. Điều này cho @eq:pert-sylvester-bound. Với $Y = 0$ cận cho $X = 0$, nên ánh xạ tuyến tính $X \mapsto AX - XB$ trên $\mathbb{C}^{m \times n}$ có hạt nhân $\{0\}$. Một ánh xạ tuyến tính từ một không gian hữu hạn chiều vào chính nó với hạt nhân $\{0\}$ là toàn ánh, nên mỗi $Y$ có đúng một nghiệm.
:::

Các điều kiện kéo theo rằng các trị riêng của $B$ nằm trong đĩa $|z| \le r$, và các trị riêng của $A$ nằm trong miền $|z| \ge r + \delta$. Với một ma trận Hermite, chuẩn là $|\lambda|$ lớn nhất, nên ta có thể dời tâm của đĩa và được một dạng với một khoảng.

::: corollary cor:pert-sylvester-hermitian (Một khoảng và phần bên ngoài của nó) {lean="none: Mathlib không có chuẩn bất biến unita"}
Cho $A \in H_m$ và $B \in H_n$. Cho $a \le b$ và $\delta > 0$. Giả sử mọi trị riêng của $B$ nằm trong $[a, b]$ và không có trị riêng nào của $A$ nằm trong $(a - \delta, b + \delta)$. Khi đó với mỗi $Y \in \mathbb{C}^{m \times n}$ phương trình $AX - XB = Y$ có đúng một nghiệm, và $\delta\lVert X \rVert_\Phi \le \lVert Y \rVert_\Phi$ với mỗi hàm cỡ đối xứng $\Phi$.
:::

::: proof
Đặt $c = (a + b)/2$ và $r = (b - a)/2$. Khi đó $AX - XB = (A - cI)X - X(B - cI)$, nên $X$ là nghiệm của phương trình ứng với $A - cI$ và $B - cI$. Theo định lý phổ (@thm:spec-complex), $B - cI = UDU^*$ với một ma trận unita $U$ và một ma trận đường chéo thực $D$, có các phần tử là các số $\mu - c$ với các trị riêng $\mu$ của $B$. Các số này nằm trong $[-r, r]$, và $\lVert B - cI \rVert = \lVert D \rVert \le r$. Mỗi trị riêng $\lambda$ của $A$ thỏa mãn $\lambda \le a - \delta$ hoặc $\lambda \ge b + \delta$, nên $|\lambda - c| \ge r + \delta$. Vậy $A - cI$ khả nghịch, và $(A - cI)^{-1}$ đồng dạng unita với một ma trận đường chéo có các phần tử $1/(\lambda - c)$. Do đó $\lVert (A - cI)^{-1} \rVert \le 1/(r + \delta)$. Bây giờ áp dụng @thm:pert-sylvester.
:::

Vai trò của $A$ và $B$ có thể đổi cho nhau. Nếu $AX - XB = Y$ với $A$ và $B$ Hermite, thì lấy chuyển vị liên hợp hai vế ta được $BX^* - X^*A = -Y^*$. Các ma trận $X^*X$ và $XX^*$ có cùng các trị riêng khác không, nên $\lVert X^* \rVert_\Phi = \lVert X \rVert_\Phi$. Vậy cận cũng đúng trong trường hợp các trị riêng của $A$ nằm trong $[a, b]$ và các trị riêng của $B$ nằm ngoài $(a - \delta, b + \delta)$. @fig:pert-gap cho thấy trường hợp thứ nhất: các trị riêng của $B$ nằm trong $[a, b]$ và các trị riêng của $A$ nằm ngoài $(a - \delta, b + \delta)$.

::: figure fig:pert-gap {fig=a17-pert-gap width=0.95}
Vị trí các trị riêng của $B$ và của $A$ trong @cor:pert-sylvester-hermitian, với $[a, b] = [1, 2]$ và $\delta = 0.5$. Phía trên: các trị riêng của $B$ (xanh dương) nằm trong khoảng $[a, b]$. Phía dưới: các trị riêng của $A$ (đen) nằm ngoài khoảng tô bóng $(a - \delta, b + \delta)$. Tâm $c$ và nửa độ dài $r$ của $[a, b]$ là các số của chứng minh. Mục 6.7 dùng cùng hình này cho hai phần của các phổ của $A$ và của $A + H$.
:::

## Các ma trận chuẩn tắc trong chuẩn Frobenius

Nếu ta chỉ biết độ tách giữa hai phổ, thì chuẩn Frobenius vẫn cho cận. Ta không cần một phổ nằm trong một khoảng mà phổ kia tránh.

::: proposition prop:pert-sylvester-frobenius (Các ma trận chuẩn tắc trong chuẩn Frobenius) {lean="none: Mathlib không có cận theo chuẩn Frobenius cho phương trình Sylvester"}
Cho $A \in M_m$ và $B \in M_n$ chuẩn tắc, và cho $|\alpha - \beta| \ge \delta > 0$ với mỗi trị riêng $\alpha$ của $A$ và mỗi trị riêng $\beta$ của $B$. Khi đó với mỗi $Y$ phương trình $AX - XB = Y$ có đúng một nghiệm, và
$$ \delta \, \lVert X \rVert_F \le \lVert Y \rVert_F . $$ {#eq:pert-sylvester-frobenius}
:::

::: proof
Theo định lý phổ (@thm:spec-complex), $A = UDU^*$ và $B = VEV^*$ với $U$ và $V$ unita, $D = \operatorname{diag}(\alpha_1, \dots, \alpha_m)$ và $E = \operatorname{diag}(\beta_1, \dots, \beta_n)$. Đặt $X' = U^*XV$ và $Y' = U^*YV$. Nhân phương trình với $U^*$ ở bên trái và với $V$ ở bên phải. Điều này cho $DX' - X'E = Y'$, tức là
$$ (\alpha_i - \beta_j) \, x'_{ij} = y'_{ij} \qquad \text{với mọi } i, j . $$
Mỗi $\alpha_i - \beta_j$ khác $0$, nên $x'_{ij} = y'_{ij}/(\alpha_i - \beta_j)$ là nghiệm duy nhất, và $|x'_{ij}| \le |y'_{ij}|/\delta$. Lấy tổng các bình phương theo $i$ và $j$: $\lVert X' \rVert_F \le \lVert Y' \rVert_F/\delta$. Chuẩn Frobenius không đổi khi nhân với các ma trận unita ở cả hai bên, nên $\lVert X' \rVert_F = \lVert X \rVert_F$ và $\lVert Y' \rVert_F = \lVert Y \rVert_F$.
:::

Với chuẩn toán tử, hằng số $1$ không đủ trong trường hợp này. Cho $A = \operatorname{diag}(0, 2)$ và $B = \operatorname{diag}(1, 3)$. Độ tách bằng $1$, và các trị riêng của $A$ và $B$ xen kẽ nhau trên đường thẳng, nên không tập nào nằm trong một khoảng mà tập kia tránh. @exr:pert-sylvester-alternate tìm một $Y$ với $\lVert Y \rVert = 1$ mà nghiệm có $\lVert X \rVert = \sqrt{3/2}$. Với các ma trận Hermite, hằng số cần thiết nhiều nhất là $\pi/2$.

::: theorem thm:pert-sylvester-pi-half (Hằng số $\pi/2$) {lean="none: chỉ phát biểu, không chứng minh"}
Cho $A \in H_m$ và $B \in H_n$, và cho $|\alpha - \beta| \ge \delta > 0$ với mỗi trị riêng $\alpha$ của $A$ và mỗi trị riêng $\beta$ của $B$. Khi đó với mỗi $Y$ nghiệm của $AX - XB = Y$ thỏa mãn
$$ \delta \, \lVert X \rVert \le \frac{\pi}{2} \lVert Y \rVert . $$
:::

Ta không chứng minh @thm:pert-sylvester-pi-half, và không chứng minh nào trong cuốn sách này dùng nó. Albeverio và Motovilov phát biểu nó cho các toán tử tự liên hợp trên các không gian Hilbert, những toán tử này có thể không bị chặn [@albeveriomotovilov2013, Theorem 3.2]. Trong bối cảnh đó không có hằng số nào nhỏ hơn $\pi/2$ dùng được [@albeveriomotovilov2013, Remark 3.3]. Phương trình của họ là $X\Lambda_0 - \Lambda_1X = Y$, tức là phương trình của ta với $\Lambda_1 = A$, $\Lambda_0 = B$ và $-Y$ thay cho $Y$.

::: check chk:pert-sylvester
1. Giải $AX - XB = Y$ với $A = \operatorname{diag}(3, 4)$, $B = 1$ và $Y = (1, 1)^{\mathsf T}$, và kiểm tra cận của @thm:pert-sylvester với $r = 1$ và $\delta = 2$ trong chuẩn toán tử.
2. Vì sao phương trình $AX - XA = Y$ không bao giờ có đúng một nghiệm với mỗi $Y$?
3. Trong @cor:pert-sylvester-hermitian, cho các trị riêng của $B$ là $1$ và $2$ và các trị riêng của $A$ là $-1$ và $5$. $\delta$ lớn nhất mà hệ quả cho phép là bao nhiêu?
:::
