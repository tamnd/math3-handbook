---
title: "Nghiệm mạnh"
source: content/N11-elliptic-equations/10-krylov-safonov/03-eks-strong.md
source_hash: "fde0ba73"
translator: agent
reviewed_by: ""
---

## Tính duy nhất

Giả sử $U \subset \mathbb{R}^n$ mở và bị chặn, và gọi $L$ là toán tử @eq:ecz-operator,
$$ Lu = -A : D^2 u + b \cdot \nabla u + cu , $$ {#eq:eks-operator}
trong đó $A$ đo được với các cận $a_0$ và $a_1$, còn $b$ và $c$ đo được và bị chặn. Nguyên lý cực đại Alexandrov so sánh hai hàm có đạo hàm cấp hai thô cũng dễ dàng như @cor:emx-comparison so sánh hai hàm thuộc lớp $C^2$.

::: corollary cor:eks-uniqueness (So sánh và tính duy nhất)
Giả sử $c \ge 0$, và $u, v \in W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$ thỏa mãn $Lu \le Lv$ hầu khắp nơi trong $U$ và $u \le v$ trên $\partial U$. Khi đó $u \le v$ trong $U$. Nói riêng, với mỗi $f$ và mỗi $g$ có nhiều nhất một $u \in W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$ với $Lu = f$ hầu khắp nơi trong $U$ và $u = g$ trên $\partial U$.
:::

::: proof
Hàm $w = u - v$ thỏa mãn $Lw \le 0$, và $w \le 0$ trên $\partial U$. Áp dụng @prop:eks-abp-drift với $f = 0$ và $m = 0$, ta được $\max w \le 0$. Với $b = 0$, chỉ cần @thm:eks-abp là đủ. Hai nghiệm của bài toán Dirichlet được so sánh theo cả hai thứ tự.
:::

Ở đây không cần $A$ liên tục. Cùng với @prop:eks-nonuniqueness, điều này trả lời câu hỏi của @sec:eks-opening: trong các không gian $W^{2,p}$, không gian $W^{2,n}$ là không gian lớn nhất cho tính duy nhất với mọi $A$ đo được và bị chặn.

Nếu $c$ âm ở đâu đó, tính duy nhất có thể không còn đúng, như với $-u'' - u = 0$ trên $(0, \pi)$. Nhưng nó đúng nếu miền đủ nhỏ.

::: proposition prop:eks-small-volume (Thể tích nhỏ)
Giả sử $u \in W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$ thỏa mãn $Lu \le 0$ hầu khắp nơi trong $U$ và $u \le 0$ trên $\partial U$. Ở đây $c$ có thể có dấu bất kỳ. Gọi $d$ là đường kính của $U$ và $C$ là hằng số của @prop:eks-abp-drift. Nếu
$$ C \, d \, |U|^{1/n} \, \sup_U c_- < 1 , $$ {#eq:eks-small-volume}
thì $u \le 0$ trong $U$.
:::

Chứng minh khá ngắn (@exr:eks-small-volume). Chương 5 đã chứng minh điều tương tự cho $-\Delta$ và nghiệm yếu trong @prop:emx-small-volume, bằng bất đẳng thức Poincaré. Điểm mới là $A$ và $b$ chỉ đo được, và phương trình không có dạng divergence.

::: example ex:eks-small (Nhỏ đến mức nào?)
Lấy $A = I$, $b = 0$ và $c = -\kappa$ với một hằng số $\kappa > 0$. Khi đó ta có thể lấy $C = C_n$ từ @eq:eks-abp. Khi số chiều là $1$, trên một khoảng có độ dài $l$, ta có $C_1 = \frac12$, và @eq:eks-small-volume nói rằng $\kappa \, l^2 < 2$. Điều kiện chính xác là $\kappa \, l^2 < \pi^2$. Với một đĩa bán kính $R$ trong mặt phẳng, $C_2 = \frac{1}{2 \sqrt\pi}$, $d = 2R$ và $|U|^{1/2} = \sqrt\pi \, R$. Vậy @eq:eks-small-volume nói rằng $\kappa R^2 < 1$, còn điều kiện chính xác là $\kappa R^2 < 5.783$, trị riêng thứ nhất của đĩa đơn vị. Cận này không chặt, nhưng cùng một con số ấy dùng được cho mọi ma trận với $a_0 = 1$ nếu $b = 0$.
:::

## Bài toán Dirichlet

Trong @sec:ecz-solvability, ta đã giải $-\Delta u = f$ trong $W^{2,p}$, và với các hệ số tổng quát thì còn thiếu một bước: tính duy nhất mà @cor:ecz-uniqueness cần đến. Bây giờ ta đã có tính chất này với $p \ge n$.

::: theorem thm:eks-solvability (Bài toán Dirichlet cho nghiệm mạnh)
Giả sử $U$ bị chặn và có biên thuộc lớp $C^\infty$, và $p \ge n$ với $1 < p < \infty$. Giả sử $A$ đối xứng và liên tục trên $\bar U$ với các cận $a_0$ và $a_1$. Giả sử $b$ và $c$ đo được và bị chặn, với $c \ge 0$. Khi đó với mỗi $f \in L^p(U)$ có đúng một $u \in W^{2,p}(U) \cap W_0^{1,p}(U)$ sao cho $Lu = f$ hầu khắp nơi trong $U$. Nghiệm này thỏa mãn
$$ \lVert u \rVert_{W^{2,p}(U)} \le C \, \lVert f \rVert_{L^p(U)} , $$ {#eq:eks-solvability}
trong đó $C$ chỉ phụ thuộc vào $U$, $p$, $a_0$, $a_1$, một cận của $|b| + c$ và môđun liên tục của $A$.
:::

::: proof
Kế hoạch là dùng [[method-of-continuity|phương pháp liên tục]]. Đặt $X = W^{2,p}(U) \cap W_0^{1,p}(U)$ với chuẩn của $W^{2,p}(U)$, đặt $Y = L^p(U)$, và với $t \in [0, 1]$ đặt
$$ L_t = (1 - t)(-\Delta) + tL . $$ {#eq:eks-path}
Không gian $X$ là một không gian con đóng của $W^{2,p}(U)$, nên nó là một không gian Banach, và $L_t$ bị chặn từ $X$ vào $Y$.

*Một hằng số cho mọi $t$.* Ma trận của $L_t$ là $A_t = (1 - t) I + tA$. Các giá trị riêng của nó nằm giữa $\min(1, a_0)$ và $\max(1, a_1)$, và một môđun liên tục của $A$ cũng là môđun liên tục của $A_t$. Các hệ số cấp thấp $tb$ và $tc$ có cùng các cận với $b$ và $c$. Vậy @thm:ecz-global cho một hằng số $C'$ không phụ thuộc vào $t$ sao cho
$$ \lVert u \rVert_{W^{2,p}(U)} \le C' \big( \lVert u \rVert_{L^p(U)} + \lVert L_t u \rVert_{L^p(U)} \big) \qquad \text{với mọi } u \in X . $$ {#eq:eks-uniform-global}

*Số hạng chứa $u$.* Lấy $u \in X$. Vì $2p > n$, hàm $u$ liên tục trên $\bar U$ (@thm:esm-embedding), và $u = 0$ trên $\partial U$ (@thm:esb-trace-kernel). Vì $p \ge n$, ta có $u \in W^{2,n}(U)$. Vậy @prop:eks-abp-drift áp dụng được cho $u$ và $-u$ với toán tử $L_t$, và
$$ \lVert u \rVert_{L^p(U)} \le |U|^{1/p} \max_{\bar U} |u| \le C'' \, \lVert L_t u \rVert_{L^n(U)} \le C''' \, \lVert L_t u \rVert_{L^p(U)} . $$ {#eq:eks-uniform-sup}
Bước cuối là bất đẳng thức Hölder với $p \ge n$. Hằng số của mệnh đề phụ thuộc vào $\lVert tb \rVert_{L^n} \le \lVert b \rVert_{L^n}$ và vào $\min(1, a_0)$, nhưng không phụ thuộc vào $t$.

*Kết thúc.* Từ hai ước lượng này ta được $\lVert u \rVert_X \le C \, \lVert L_t u \rVert_Y$ với mọi $u \in X$ và mọi $t$. Theo @thm:ecz-solvability, toán tử $L_0 = -\Delta$ là toàn ánh từ $X$ lên $Y$. Do đó @thm:esc-continuity cho thấy $L_1 = L$ là một song ánh từ $X$ lên $Y$, và nó cho @eq:eks-solvability.
:::

Hai ước lượng có hai vai trò khác nhau. Ước lượng @thm:ecz-global kiểm soát các đạo hàm cấp hai, và nó cần $A$ liên tục. Nguyên lý cực đại kiểm soát độ lớn của $u$, và nó cần $p \ge n$. Khi số chiều là $1$, định lý đúng với $p > 1$.

*Giá trị biên.* Lấy $G \in W^{2,p}(U)$. Bài toán $Lu = f$ trong $U$ với $u - G \in W_0^{1,p}(U)$ có đúng một nghiệm $u \in W^{2,p}(U)$: áp dụng định lý cho $u - G$ với vế phải $f - LG$.

*Các số mũ nhỏ hơn.* Với $A$ liên tục, định lý đúng với mọi $1 < p < \infty$ [@gilbargtrudinger2001, Định lý 9.15]. Trước hết người ta chứng tỏ rằng một nghiệm của $Lu = 0$ trong $W^{2,p}(U) \cap W_0^{1,p}(U)$ thuộc $W^{2,q}(U)$ với mọi $q < \infty$, rồi dùng tính duy nhất với $q \ge n$. Ta không dùng kết quả này. Kết quả này khác với @prop:eks-nonuniqueness: ở đó $A$ có một bước nhảy, và với $p$ nhỏ thì định lý sai.

::: example ex:eks-three-classes (Ba lớp nghiệm)
Giả sử $U$ có biên trơn, và $f \in C^\infty(\bar U)$. Với $-A : D^2 u = f$ và $u = 0$ trên $\partial U$, bây giờ ta có ba câu trả lời. Nếu $A$ liên tục Hölder trên $\bar U$, thì $u \in C^{2,\gamma}(\bar U)$ theo @thm:esc-solvability. Nếu $A$ liên tục, thì $u \in W^{2,p}(U)$ với mọi $p < \infty$ theo @thm:eks-solvability, và do đó $u \in C^{1,\gamma}(\bar U)$ với mọi $\gamma < 1$. Nếu $A$ chỉ đo được, thì có nhiều nhất một nghiệm trong $W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$, và không định lý nào của chương này cho một nghiệm như vậy. Mặt phẳng là một ngoại lệ: ở đó @exr:eks-plane dẫn tới một nghiệm trong $W^{2,2}(U)$ khi $U$ lồi.
:::

::: check chk:eks-strong
1. Khi số chiều là $2$, @thm:eks-solvability đúng với những $p$ nào, và bước nào không còn đúng với $p = 1.5$?
2. Giả sử $c \ge 0$, $Lu = 0$ trong $U$, và $u \in W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$ có giá trị $g$ trên $\partial U$. Chứng tỏ rằng $\max_{\bar U} |u| \le \max_{\partial U} |g|$.
3. Vì sao ta không thể bắt đầu đường đi @eq:eks-path tại $L_0 = -\operatorname{div}(A \nabla u)$?
:::
