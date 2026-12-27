---
title: "Định lý Noether"
source: content/N24-integral-equations/11-index-theorems/07-gkrn-noether.md
source_hash: "4cc23872"
translator: agent
reviewed_by: ""
---

Cho $\Gamma$ là một đường cong kín như trong Chương 6: đơn, thuộc lớp $C^2$, với một tham số hóa $\gamma$ có chu kỳ $2\pi$ theo chiều dương. Trong @sec:siec-regularizer, toán tử $aI + bS + K$ trên $L^2(\Gamma)$ là một toán tử Fredholm nếu $a^2 - b^2$ không có không điểm. Trong @sec:rhpr-dominant, chỉ số của nó chỉ được tìm với các hệ số Hölder và trên một không gian các hàm Hölder. Bây giờ ta tìm chỉ số với mọi hệ số liên tục trên $L^2(\Gamma)$, và ta chỉ ra rằng điều kiện đối với $a^2 - b^2$ là cần thiết.

## Từ đường cong đến đường tròn

Toán tử $S$ thỏa mãn $S^2 = I$ (@thm:plem-l2). Với $P_+ = \frac12(I + S)$ và $P_- = \frac12(I - S)$,
$$ aI + bS = (a + b) P_+ + (a - b) P_- . $$ {#eq:gkrn-two-halves}
Trên đường tròn, $P_+$ là phép chiếu $P$ lên $H^2$, và $P_- = I - P$. Ta viết $Q = I - P$.

::: lemma lem:gkrn-transfer (Cùng toán tử đó trên đường tròn) {lean="none: dựa trên toán tử S, và Mathlib không có toán tử này"}
Đặt $(U\varphi)(e^{is}) = \varphi(\gamma(s))$. Khi đó $U$ là một toán tử bị chặn từ $L^2(\Gamma)$ lên $L^2(\mathbb{T})$ với nghịch đảo bị chặn, và $U S U^{-1} - (P - Q)$ compact trên $L^2(\mathbb{T})$.
:::

::: proof
Các số $|\gamma'(s)|$ nằm giữa hai hằng số dương, nên $U$ và $U^{-1}$ bị chặn. Theo @eq:plem-compare, toán tử $USU^{-1}$ là tổng của toán tử $S_0 = P - Q$ của đường tròn và một toán tử tích phân trên $(-\pi, \pi)$ có nhân liên tục. Toán tử tích phân này là một toán tử Hilbert-Schmidt (@thm:cst-hilbert-schmidt-kernel), nên nó compact (@prop:cst-hs-compact).
:::

## Định lý

::: theorem thm:gkrn-noether (Định lý Noether) {lean="none: dựa trên thm:gkrn-gohberg-krein"}
Cho $a$ và $b$ là các hàm liên tục trên $\Gamma$, và cho $K$ là một toán tử compact trên $L^2(\Gamma)$. Đặt $A = aI + bS + K$.

1. Toán tử $A$ là một toán tử Fredholm trên $L^2(\Gamma)$ khi và chỉ khi $a(t)^2 \ne b(t)^2$ với mọi $t \in \Gamma$.
2. Trong trường hợp này,
$$ \operatorname{ind} A = \operatorname{wind} \frac{a - b}{a + b} . $$ {#eq:gkrn-noether}
:::

::: proof
*Kế hoạch.* Ta chuyển toán tử sang đường tròn. Ở đó nó là $cP + dQ$ modulo các toán tử compact, với $c = a + b$ và $d = a - b$. Các hàm thử $z^n q$ với $n \to \infty$ chỉ thấy $c$, và với $n \to -\infty$, chúng chỉ thấy $d$. Điều này cho điều kiện cần. Nếu $c$ và $d$ không có không điểm, ta phân tích $cP + dQ$ thành tích của các toán tử khả nghịch và một toán tử Toeplitz.

*Bước 1. Đường tròn.* Phép nhân với $a$ trên $L^2(\Gamma)$ trở thành phép nhân với hàm liên tục $e^{is} \mapsto a(\gamma(s))$ trên $L^2(\mathbb{T})$. Ta cũng viết $a$ và $b$ cho các hàm mới. Theo @lem:gkrn-transfer, $U A U^{-1} = aI + b(P - Q) + K_1 = A_0 + K_1$ với một toán tử compact $K_1$ và
$$ A_0 = cP + dQ , \qquad c = a + b , \quad d = a - b . $$ {#eq:gkrn-pair}
Các toán tử $U$ và $U^{-1}$ là song ánh, nên $A$ là một toán tử Fredholm khi và chỉ khi $A_0$ là một toán tử Fredholm, và hai chỉ số bằng nhau (@thm:fred-index-stable). Theo định nghĩa, các số vòng quấn của các hàm trên $\Gamma$ và trên $\mathbb{T}$ bằng nhau. Ngoài ra $a^2 - b^2 = cd$.

*Bước 2. Điều kiện là cần.* Cho $A_0$ là một toán tử Fredholm. Theo @thm:gkrn-atkinson, có một toán tử bị chặn $B$ và một toán tử compact $L$ trên $L^2(\mathbb{T})$ với $B A_0 = I + L$. Cho $q$ là một đa thức lượng giác. Khi $n \to \infty$, các hàm $z^n q$ và $z^{-n} q$ hội tụ yếu tới 0 trong $L^2(\mathbb{T})$, nên $L(z^{\pm n} q) \to 0$ theo chuẩn. Với $n$ lớn, ta có $A_0(z^n q) = c z^n q$ và $A_0(z^{-n} q) = d z^{-n} q$. Vậy
$$ \lVert q \rVert_2 \le \lVert B \rVert \, \lVert cq \rVert_2 , \qquad \lVert q \rVert_2 \le \lVert B \rVert \, \lVert dq \rVert_2 . $$
Theo phần 2 của @lem:tplz-multiplication, $|c| \ge \lVert B \rVert^{-1}$ và $|d| \ge \lVert B \rVert^{-1}$ hầu khắp nơi, và nhờ tính liên tục, tại mọi điểm. Vậy $cd$ không có không điểm.

*Bước 3. Điều kiện là đủ.* Giả sử $c$ và $d$ không có không điểm. Đặt $g = \frac cd$. Khi đó $A_0 = d \, (gP + Q)$. Ta dùng $PQ = QP = 0$ và được
$$ gP + Q = PgP + QgP + Q = (PgP + Q)(I + QgP) . $$ {#eq:gkrn-pair-factors}
Toán tử $I + QgP$ khả nghịch với nghịch đảo $I - QgP$, vì $(QgP)^2 = 0$. Phép nhân với $d$ khả nghịch, và nghịch đảo của nó là phép nhân với $\frac1d$. Trong phân tích $L^2(\mathbb{T}) = H^2 \oplus \operatorname{ran} Q$, toán tử $PgP + Q$ là $T(g)$ trên không gian thứ nhất và là toán tử đơn vị trên không gian thứ hai. Vậy hạt nhân của nó là hạt nhân của $T(g)$, và ảnh của nó có cùng đối chiều với ảnh của $T(g)$. Hàm $g$ liên tục và không có không điểm, nên theo @thm:gkrn-gohberg-krein, $T(g)$ là một toán tử Fredholm, và
$$ \operatorname{ind} A_0 = \operatorname{ind} T(g) = -\operatorname{wind} \frac cd = \operatorname{wind} \frac{a - b}{a + b} . $$
:::

Đây là **định lý chỉ số Noether**. Toán tử $d(gP + Q)$ cho thấy lý do của dấu. Toán tử Toeplitz có ký hiệu là thương $\frac{a+b}{a-b}$. Công thức của Noether dùng nghịch đảo của thương này, và nghịch đảo đó là hệ số $G$ của bài toán Riemann-Hilbert trong @sec:rhpr-dominant.

Trên đường tròn, nếu không có số hạng compact $K$, chứng minh còn cho ta nhiều hơn. Mọi nhân tử của $A_0$, trừ $T(g)$, đều khả nghịch. Vậy bổ đề Coburn đúng với $A_0 = aI + bS$ trên $L^2(\mathbb{T})$: với $\kappa = \operatorname{wind} \frac{a-b}{a+b}$,
$$ \dim \ker(aI + bS) = \max(\kappa, 0) , \qquad \operatorname{codim} \operatorname{ran}(aI + bS) = \max(-\kappa, 0) . $$ {#eq:gkrn-noether-dimensions}
Với $K \ne 0$, ta chỉ biết hiệu của hai số này.

## Ba cách tìm cùng một số

Với các hệ số Hölder $a$, $b$ và $K = 0$, ta biết chỉ số từ ba nguồn.

- @thm:rhpr-dominant đếm trên không gian $C^\alpha(\Gamma)$. Ở đó $\dim \ker A = \kappa$ với $\kappa \ge 0$, và có $-\kappa$ điều kiện với $\kappa < 0$. Chứng minh giải phương trình bằng một công thức.
- @thm:gkrn-noether đếm trên $L^2(\Gamma)$, và chứng minh là một phép biến dạng của ký hiệu.
- Theo @prop:siec-regularity, mỗi nghiệm trong $L^2(\Gamma)$ của $A\varphi = f$ với một hàm Hölder $f$ là một hàm Hölder. Vậy các hạt nhân trên hai không gian là như nhau.

Khi đó các đối chiều cũng bằng nhau, vì cả hai chỉ số đều là $\kappa$. Cách thứ nhất cho các nghiệm chứ không chỉ cho số nghiệm độc lập. Cách thứ hai không cần điều kiện Hölder, và nó cho phép có một toán tử compact $K$.

::: example ex:gkrn-noether (Một phương trình có chỉ số 1)
Cho $\Gamma = \mathbb{T}$ và
$$ (1 + t) \, \varphi(t) + (1 - t) \, (S\varphi)(t) = f(t) . $$ {#eq:gkrn-noether-example}
Ở đây $a + b = 2$ và $a - b = 2t$, nên chỉ số là $\operatorname{wind} t = 1$. Theo @eq:gkrn-noether-dimensions, có một nghiệm $\varphi \in L^2(\mathbb{T})$ với mỗi $f \in L^2(\mathbb{T})$, và hạt nhân có số chiều 1. Viết theo hai nửa, phương trình là $2P_+\varphi + 2t P_-\varphi = f$. Với $\varphi = 1 - t^{-1}$, ta có $P_+\varphi = 1$ và $P_-\varphi = -t^{-1}$, và $2 - 2 = 0$. Vậy hàm này sinh ra hạt nhân. @ex:rhpr-dominant tìm mọi nghiệm bằng bài toán Riemann-Hilbert.

Bây giờ ta thay đổi các hệ số. Cho $r$ là một hàm liên tục trên $\mathbb{T}$ với $|r| < 1$, và cho $a + b = 2$ và $a - b = 2(t + r(t))$. Hàm $r$ không nhất thiết là một hàm Hölder, nên không áp dụng được @thm:rhpr-dominant. Nhưng $|r| < |t|$, và số vòng quấn của $t + r$ là 1. Vậy phương trình vẫn có nghiệm với mỗi $f \in L^2(\mathbb{T})$, và nghiệm chứa một hằng số tự do.
:::

::: pitfall pit:gkrn-same-condition (Fredholm chỉ với một nửa)
Điều kiện $a^2 \ne b^2$ là hai điều kiện: $a + b \ne 0$ và $a - b \ne 0$. Với $a = b = 1$, toán tử là $I + S = 2P_+$. Khi đó $a + b = 2$ không có không điểm, nhưng hạt nhân là cả ảnh của $P_-$, vô hạn chiều. Với $a = 1 + t$, $b = t$ trên đường tròn, ta có $a - b = 1$ và $a + b = 1 + 2t$, và chỉ số là $-1$. Vậy hãy xem cả hai hàm, và lấy thương theo đúng thứ tự.
:::

::: check chk:gkrn-noether
1. Tìm chỉ số của $S$, của $tI$, và của $tP_+ + P_-$ trên $L^2(\mathbb{T})$.
2. Cho $a$ và $b$ là các hàm thực liên tục trên $\Gamma$ với $a^2 \ne b^2$. Chỉ số của $aI + bS$ là bao nhiêu?
3. Cho $a = 0$ và cho $b$ liên tục, không có không điểm. Tìm chỉ số của $bS$ từ @eq:gkrn-noether, và một cách trực tiếp.
:::
