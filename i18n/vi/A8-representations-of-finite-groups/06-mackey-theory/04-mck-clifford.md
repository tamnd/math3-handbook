---
title: "Lý thuyết Clifford"
source: content/A8-representations-of-finite-groups/06-mackey-theory/04-mck-clifford.md
source_hash: "3b99d76a"
translator: agent
reviewed_by: ""
---

Mục 6.3 cảm sinh từ một nhóm con chuẩn tắc. Mục này đi theo chiều ngược lại: nó thu hẹp một biểu diễn bất khả quy của $G$ về một nhóm con chuẩn tắc $N$. Câu trả lời có một dạng rất chặt, và nó đưa các đặc trưng bất khả quy của $G$ về các đặc trưng bất khả quy của một nhóm con nằm giữa $N$ và $G$.

Trong suốt mục này, $N$ là một nhóm con chuẩn tắc của $G$. Theo Mục 6.2, $G$ tác động lên các đặc trưng của $N$ bởi $({}^g\theta)(n) = \theta(g^{-1}ng)$, và nó hoán vị $\operatorname{Irr}(N)$.

## Nhóm quán tính

::: definition def:mck-inertia (Nhóm quán tính)
Cho $\theta \in \operatorname{Irr}(N)$. **Nhóm quán tính của một đặc trưng** $\theta$ là nhóm con ổn định của nó
$$ I_G(\theta) = \{g \in G : {}^g\theta = \theta\}. $$
:::

::: lean def:mck-inertia
:::

Nhóm quán tính là một nhóm con, và nó chứa $N$, vì ${}^n\theta = \theta$ với $n \in N$. Theo định lý quỹ đạo và nhóm con ổn định, $\theta$ có đúng $[G : I_G(\theta)]$ liên hợp phân biệt.

Với $\chi \in \operatorname{Irr}(G)$ và $\theta \in \operatorname{Irr}(N)$, ta nói $\chi$ nằm trên $\theta$ khi $\langle \operatorname{Res}_N\chi, \theta \rangle \ne 0$, và ta viết $\operatorname{Irr}(G \mid \theta)$ cho tập các $\chi$ như vậy.

## Định lý Clifford

::: theorem thm:mck-clifford (Định lý Clifford) {lean="none: Mathlib chưa có lý thuyết Clifford, và chứng minh được để lại cho một lượt sau"}
Cho $\chi \in \operatorname{Irr}(G)$, và cho $\theta$ là một thành phần bất khả quy của $\operatorname{Res}_N\chi$. Cho $\theta_1 = \theta, \theta_2, \dots, \theta_t$ là các liên hợp phân biệt của $\theta$ dưới $G$. Khi đó
$$ \operatorname{Res}_N\chi = e\,(\theta_1 + \theta_2 + \dots + \theta_t), $$
trong đó $e = \langle \operatorname{Res}_N\chi, \theta \rangle$ và $t = [G : I_G(\theta)]$. Đặc biệt, $\chi(1) = et\,\theta(1)$.
:::

Ta gọi kết quả này là **định lý Clifford**. Các thành phần của thu hẹp tạo thành một quỹ đạo của $G$, và chúng đều có cùng một bội.

::: proof
Với $g \in G$, hàm $\operatorname{Res}_N\chi$ thỏa mãn $\chi(g^{-1}ng) = \chi(n)$, nên ${}^g(\operatorname{Res}_N\chi) = \operatorname{Res}_N\chi$. Phép thế $n \mapsto g^{-1}ng$ là một song ánh của $N$, nên
$$ \langle \operatorname{Res}_N\chi, {}^g\theta \rangle = \frac{1}{|N|}\sum_{n \in N}\chi(n)\overline{\theta(g^{-1}ng)} = \frac{1}{|N|}\sum_{m \in N}\chi(m)\overline{\theta(m)} = e. $$
Vậy mỗi liên hợp $\theta_i$ xuất hiện với bội $e$.

Còn phải chứng minh rằng mọi thành phần bất khả quy $\varphi$ của $\operatorname{Res}_N\chi$ đều là một liên hợp của $\theta$. Theo @thm:indr-frobenius-reciprocity, $\chi$ là một thành phần của $\operatorname{Ind}_N^G\theta$, nên $\varphi$ là một thành phần của $\operatorname{Res}_N\operatorname{Ind}_N^G\theta$. Áp dụng @thm:mck-formula với $H = K = N$. Vì $N$ chuẩn tắc, $NsN = sN$, nên các lớp kép là các lớp kề của $N$, và $N \cap sNs^{-1} = N$. Vậy
$$ \operatorname{Res}_N\operatorname{Ind}_N^G\theta = \sum_{sN \in G/N}{}^s\theta, $$
và $\varphi = {}^s\theta$ với một $s$ nào đó. Cuối cùng, $t = [G : I_G(\theta)]$ theo định lý quỹ đạo và nhóm con ổn định, và các bậc cho $\chi(1) = et\,\theta(1)$.
:::

Đây là một ví dụ đầu tiên. Trong $A_4$, cho $N = V_4$, với bốn đặc trưng tuyến tính $1, \mu_1, \mu_2, \mu_3$. Phép liên hợp bởi $(1\ 2\ 3)$ hoán vị vòng quanh ba tích của hai phép chuyển vị rời nhau, nên nó hoán vị vòng quanh $\mu_1, \mu_2, \mu_3$. Vậy $I_{A_4}(\mu_1) = V_4$ và $t = 3$. Đặc trưng $\psi$ bậc $3$ thu hẹp về $V_4$ thành $3, -1, -1, -1$, tức là $\mu_1 + \mu_2 + \mu_3$, với $e = 1$.

Trong $S_4$ với cùng $N = V_4$, nhóm $S_4/V_4 \cong S_3$ hoán vị $\mu_1, \mu_2, \mu_3$ theo mọi cách (@fig:mck-clifford). Nhóm quán tính của $\mu_1$ có cấp $8$, nên $t = 3$. Cả hai đặc trưng $\chi_3$ và $\chi_3'$ đều thu hẹp thành $\mu_1 + \mu_2 + \mu_3$. Đặc trưng $\chi_2 = 2, 0, 2, -1, 0$ bằng $2$ trên $V_4$, nên $\operatorname{Res}\chi_2 = 2 \cdot 1$, với $t = 1$ và $e = 2$. Bội $e$ có thể lớn hơn $1$.

::: figure fig:mck-clifford {fig=a8-mck-clifford width=0.85}
Bốn đặc trưng tuyến tính của $V_4$, cùng các giá trị của chúng tại ba tích của hai phép chuyển vị rời nhau. Nhóm $S_3 \cong S_4/V_4$ giữ cố định đặc trưng tầm thường và hoán vị ba đặc trưng còn lại theo mọi cách, nên có hai quỹ đạo. Nhóm quán tính của $\mu_1$ là $V_4 \rtimes \langle (1\ 2) \rangle$, một nhóm nhị diện cấp $8$.
:::

## Tương ứng Clifford

Cho $\theta \in \operatorname{Irr}(N)$ và $I = I_G(\theta)$. Các đặc trưng của $G$ nằm trên $\theta$ đến từ các đặc trưng của nhóm nhỏ hơn $I$.

::: proposition prop:mck-clifford-correspondence (Tương ứng Clifford) {lean="none: Mathlib chưa có lý thuyết Clifford, và chứng minh được để lại cho một lượt sau"}
Ánh xạ $\eta \mapsto \operatorname{Ind}_I^G\eta$ là một song ánh từ $\operatorname{Irr}(I \mid \theta)$ lên $\operatorname{Irr}(G \mid \theta)$.
:::

::: proof
Đặt $t = [G : I]$, và cho $\theta_1, \dots, \theta_t$ là các liên hợp của $\theta$. Cho $\eta \in \operatorname{Irr}(I \mid \theta)$. Vì $\theta$ bất biến trong $I$, @thm:mck-clifford áp dụng cho $N \le I$ cho $\operatorname{Res}_N\eta = f\theta$ với $f \ge 1$. Áp dụng @thm:mck-formula cho $\operatorname{Res}_N\operatorname{Ind}_I^G\eta$. Vì $N \subseteq I$ và $N$ chuẩn tắc, $NsI = sI$ và $N \cap sIs^{-1} = N$. Vậy
$$ \operatorname{Res}_N\operatorname{Ind}_I^G\eta = \sum_{sI \in G/I}{}^s(f\theta) = f(\theta_1 + \dots + \theta_t), $$
vì các lớp kề $sI$ cho mỗi liên hợp của $\theta$ đúng một lần.

Cho $\chi$ là một thành phần bất khả quy của $\operatorname{Ind}\eta$. Theo luật thuận nghịch, $\eta$ là một thành phần của $\operatorname{Res}_I\chi$, nên $\operatorname{Res}_N\chi$ chứa $f\theta$. Theo @thm:mck-clifford, $\operatorname{Res}_N\chi = e(\theta_1 + \dots + \theta_t)$ với $e \ge f$. Nhưng $\chi$ là một phần của $\operatorname{Ind}\eta$, nên $e \le f$. Do đó $\operatorname{Res}_N\chi = \operatorname{Res}_N\operatorname{Ind}\eta$, và $\chi(1) = \operatorname{Ind}\eta(1)$. Vậy $\operatorname{Ind}\eta = \chi$ là bất khả quy, và nó nằm trên $\theta$.

Về tính đơn ánh, viết $\operatorname{Res}_I\chi = \eta + \beta$ với $\beta$ là một đặc trưng hoặc bằng $0$. Khi đó $\operatorname{Res}_N\beta = e(\theta_2 + \dots + \theta_t)$ không chứa $\theta$. Vậy $\eta$ là thành phần duy nhất của $\operatorname{Res}_I\chi$ nằm trên $\theta$. Nếu $\operatorname{Ind}\eta' = \chi$ với một $\eta' \in \operatorname{Irr}(I \mid \theta)$ nào đó, thì theo luật thuận nghịch $\eta'$ là một thành phần như vậy, và $\eta' = \eta$.

Về tính toàn ánh, cho $\chi \in \operatorname{Irr}(G \mid \theta)$. Có một thành phần bất khả quy $\eta$ của $\operatorname{Res}_I\chi$ mà thu hẹp của nó về $N$ chứa $\theta$, nên $\eta \in \operatorname{Irr}(I \mid \theta)$. Theo luật thuận nghịch, $\chi$ là một thành phần của $\operatorname{Ind}\eta$, và đặc trưng này bất khả quy. Vậy $\chi = \operatorname{Ind}\eta$.
:::

Như vậy bài toán cho $G$ trên $\theta$ trở thành bài toán cho $I$ trên $\theta$, trong đó $\theta$ bất biến. Khi $I = N$, tập $\operatorname{Irr}(N \mid \theta)$ là $\{\theta\}$, và $\operatorname{Ind}\theta$ bất khả quy. Đây lại là @prop:mck-normal-criterion.

## Nhóm con chỉ số hai

::: corollary cor:mck-index-two (Thu hẹp về một nhóm con chỉ số 2) {lean="none: Mathlib chưa có lý thuyết Clifford, và chứng minh được để lại cho một lượt sau"}
Cho $N$ có chỉ số $2$ trong $G$, cho $\varepsilon$ là đặc trưng tuyến tính của $G$ có hạt nhân $N$, và cho $\chi \in \operatorname{Irr}(G)$. Khi đó hoặc $\operatorname{Res}_N\chi$ bất khả quy, hoặc nó là tổng của hai đặc trưng bất khả quy liên hợp phân biệt có bậc $\chi(1)/2$. Trường hợp thứ hai xảy ra khi và chỉ khi $\chi = 0$ bên ngoài $N$, tức là khi $\chi\varepsilon = \chi$.
:::

::: proof
Tách tổng trong $\langle \chi, \chi \rangle_G = 1$ thành phần trên $N$ và phần trên phần bù của nó:
$$ \langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_N = \frac{2}{|G|}\sum_{n \in N}|\chi(n)|^2 = 2 - \frac{2}{|G|}\sum_{g \notin N}|\chi(g)|^2. $$
Theo @thm:mck-clifford, vế trái bằng $e^2t$. Nó không vượt quá $2$, nên $e = 1$ và $t \in \{1, 2\}$. Nếu $t = 1$, thu hẹp là bất khả quy. Nếu $t = 2$, nó là $\theta_1 + \theta_2$ với $\theta_1(1) = \theta_2(1)$, và chuẩn bằng $2$ có nghĩa là $\chi = 0$ bên ngoài $N$. Ngược lại, nếu $\chi = 0$ bên ngoài $N$, chuẩn bằng $2$, nên $t = 2$. Vì $\varepsilon = -1$ bên ngoài $N$, điều này tương đương với $\chi\varepsilon = \chi$.
:::

Với $S_4$ và $A_4$, đặc trưng $\chi_2 = 2, 0, 2, -1, 0$ bằng $0$ tại các lớp lẻ của $(1\ 2)$ và $(1\ 2\ 3\ 4)$. Vậy nó tách thành $\lambda + \bar\lambda$. Đặc trưng $\chi_3$ bằng $1$ tại $(1\ 2)$, nên thu hẹp của nó vẫn bất khả quy, đó là $\psi$. Đây là bức tranh của Chương 5. Với $S_5$ và $A_5$, cho $V$ là biểu diễn bậc $4$ có đặc trưng $\pi - 1$, và lấy đặc trưng của $\Lambda^2 V$, có bậc $6$. Trên các lớp của $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $(1\ 2\ 3)(4\ 5)$, $(1\ 2\ 3\ 4)$ và $(1\ 2\ 3\ 4\ 5)$, nó có các giá trị $6, 0, -2, 0, 0, 0, 1$, và chuẩn của nó bằng $1$. Nó bằng $0$ tại ba lớp lẻ, nên nó tách thành hai đặc trưng bậc $3$ của $A_5$ (@thm:ctab-a5).

::: check chk:mck-clifford
1. Cho $N$ là nhóm con abel chuẩn tắc, và cho $\chi \in \operatorname{Irr}(G)$. Chứng minh rằng $\chi(1) = et$ trong định lý Clifford.
2. Tìm $I_{D_4}(\lambda_1)$ với $N = C_4 = \langle r \rangle$ trong $D_4$.
3. Những đặc trưng bất khả quy nào của $S_3$ tách ra trên $A_3$?
:::
