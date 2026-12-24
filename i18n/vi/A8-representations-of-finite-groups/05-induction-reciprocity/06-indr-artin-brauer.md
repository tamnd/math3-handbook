---
title: "Các định lý của Artin và Brauer"
source: content/A8-representations-of-finite-groups/05-induction-reciprocity/06-indr-artin-brauer.md
source_hash: "cd1d17f6"
translator: agent
reviewed_by: ""
---

Các nhóm con cyclic là những nhóm con dễ nhất, vì ta đã biết các đặc trưng của chúng. Liệu mọi đặc trưng của $G$ có thể viết được qua các đặc trưng cảm sinh từ các nhóm con cyclic không? Lấy $G = V_4$. Các nhóm con cyclic của nó là $1$ và ba nhóm con $\langle a \rangle$ cấp $2$, và mỗi đặc trưng cảm sinh từ chúng có bậc chẵn. Vậy đặc trưng tầm thường không phải là một tổ hợp nguyên của chúng. Với các hệ số hữu tỉ thì có:
$$ 1 = \tfrac{1}{2}\Bigl(\sum_{a \ne 1}\operatorname{Ind}_{\langle a \rangle}^{V_4}1 - \operatorname{Ind}_1^{V_4}1\Bigr), $$
vì tổng bằng $6$ tại $1$ và bằng $2$ tại các phần tử khác, còn $\operatorname{Ind}_1 1$ bằng $4$ tại $1$ và bằng $0$ tại các phần tử khác.

## Định lý của Artin

::: theorem thm:indr-artin (Định lý cảm sinh Artin) {lean="none: định lý cảm sinh của Artin không có trong Mathlib, và chứng minh của nó dài nên được để lại cho một lượt sau"}
Cho $\chi$ là một đặc trưng của $G$. Khi đó $|G|\chi$ là một tổ hợp nguyên của các đặc trưng $\operatorname{Ind}_A^G\lambda$, trong đó $A$ là một nhóm con cyclic của $G$ và $\lambda$ là một đặc trưng tuyến tính của $A$. Vậy $\chi$ là một tổ hợp hữu tỉ của các đặc trưng như vậy.
:::

Ta gọi kết quả này là **định lý cảm sinh Artin**. Chứng minh dựng đặc trưng tầm thường trước, rồi nhân với $\chi$.

::: proof
Với một nhóm cyclic $A$, đặt $\theta_A(x) = |A|$ nếu $x$ sinh ra $A$, và $\theta_A(x) = 0$ trong trường hợp còn lại. Với $B \le A$ và $x \in A$, công thức theo lớp cho $\operatorname{Ind}_B^A\theta_B(x) = [A : B]\theta_B(x)$ khi $x \in B$, và bằng $0$ trong trường hợp còn lại, vì $A$ là nhóm abel. Giá trị này bằng $|A|$ đúng khi $x$ sinh ra $B$. Mỗi $x$ sinh ra đúng một nhóm con của $A$, nên
$$ |A| \cdot 1_A = \sum_{B \le A}\operatorname{Ind}_B^A\theta_B. $$
Ta chứng minh $\theta_A \in R(A)$ bằng quy nạp theo $|A|$. Với $A = 1$, $\theta_A = 1$. Trong trường hợp tổng quát, $\theta_A = |A| \cdot 1_A - \sum_{B < A}\operatorname{Ind}_B^A\theta_B$, và mỗi số hạng đều nằm trong $R(A)$, vì $\operatorname{Ind}$ biến đặc trưng thành đặc trưng.

Bây giờ cho $g \in G$. Theo định nghĩa, $\operatorname{Ind}_A^G\theta_A(g)$ là số các $x \in G$ sao cho $x^{-1}gx$ sinh ra $A$. Với mỗi $x$, phần tử $x^{-1}gx$ sinh ra đúng một nhóm con cyclic. Vậy
$$ |G| \cdot 1_G = \sum_{A}\operatorname{Ind}_A^G\theta_A, $$
với tổng lấy trên các nhóm con cyclic của $G$. Nhân với $\chi$ và dùng @prop:indr-push-pull:
$$ |G|\chi = \sum_A \operatorname{Ind}_A^G(\theta_A \cdot \operatorname{Res}\chi). $$
Mỗi $\theta_A \cdot \operatorname{Res}\chi$ nằm trong $R(A)$, vì tích của các đặc trưng là một đặc trưng. Theo @thm:rgal-abelian-degree-one, mỗi phần tử của $R(A)$ là một tổ hợp nguyên của các đặc trưng tuyến tính của $A$. Vì $\operatorname{Ind}$ tuyến tính, khẳng định được chứng minh.
:::

@fig:indr-artin đi theo chứng minh cho $\operatorname{sgn}$ trên $S_3$. Trên các nhóm con cấp $2$, $\theta_{C_2} \cdot \operatorname{Res}\operatorname{sgn} = 0, -2$ là $\varepsilon - 1$. Trên $C_3$, $\theta_{C_3} = 0, 3, 3$ là $2 - \lambda - \bar\lambda$, và ở đó $\operatorname{sgn} = 1$. Năm đặc trưng cảm sinh cộng lại thành $6\operatorname{sgn}$.

::: figure fig:indr-artin {fig=a8-indr-artin width=0.95}
Chứng minh định lý của Artin cho $\chi = \operatorname{sgn}$ của $S_3$, trên các lớp của $1$, $(1\ 2)$ và $(1\ 2\ 3)$. Mỗi biểu đồ cột là một số hạng $\operatorname{Ind}_A(\theta_A \cdot \operatorname{Res}\operatorname{sgn})$: $6, 0, 0$ từ $A = 1$, ba lần $0, -2, 0$ từ các nhóm con cấp $2$, và $0, 0, 6$ từ $C_3$. Tổng của chúng là $6, -6, 6 = 6\operatorname{sgn}$.
:::

## Định lý của Brauer

Với các nhóm con cyclic, không thể tránh các mẫu số trong định lý của Artin, như $V_4$ cho thấy. Brauer chỉ ra rằng một họ nhóm con lớn hơn một chút cho các hệ số nguyên. Một nhóm $E$ là sơ cấp nếu $E = C \times P$, trong đó $P$ là một $p$-nhóm với một số nguyên tố $p$ và $C$ là nhóm cyclic có cấp nguyên tố cùng nhau với $p$.

::: theorem thm:indr-brauer (Định lý cảm sinh Brauer) {lean="none: định lý cảm sinh của Brauer không có trong Mathlib, và chứng minh của nó dài nên được để lại cho một lượt sau"}
Mỗi đặc trưng của $G$ là một tổ hợp nguyên của các đặc trưng $\operatorname{Ind}_E^G\lambda$, trong đó $E$ là một nhóm con sơ cấp của $G$ và $\lambda$ là một đặc trưng tuyến tính của $E$.
:::

Ta gọi kết quả này là **định lý cảm sinh Brauer**, và ta không chứng minh nó ở đây. Có thể tìm một chứng minh trong [@serre1977, Chapter 10]. @exr:indr-brauer-reduction làm bước đầu tiên: nó đưa định lý về đặc trưng tầm thường, và về từng số nguyên tố một.

Các hệ số có thể âm, nên định lý viết $\chi$ thành một đặc trưng ảo, chứ không phải thành một tổng. Với $V_4$, bản thân nhóm là sơ cấp, và $1 = \operatorname{Ind}_{V_4}^{V_4}1$. Với $S_3$, các nhóm con $C_2$ và $C_3$ là sơ cấp, và
$$ \operatorname{sgn} = \operatorname{Ind}_{C_2}^{S_3}\varepsilon - \operatorname{Ind}_{C_3}^{S_3}\lambda = (3, -1, 0) - (2, 0, -1). $$

Gọi $m$ là số mũ của $G$. Các đặc trưng tuyến tính của các nhóm con nhận giá trị trong $\mathbb{Q}(\zeta_m)$. Định lý của Brauer kéo theo rằng mỗi biểu diễn của $G$ tương đương với một biểu diễn có mọi hệ số ma trận nằm trong $\mathbb{Q}(\zeta_m)$ [@serre1977, Section 12.3].

::: check chk:indr-artin-brauer
1. Chứng minh rằng $S_3$ không phải là nhóm sơ cấp.
2. Cho $C_4 = \langle g \rangle$, và đặt $\lambda_2(g) = -1$. Chứng minh rằng $\theta_{C_4} = 2 \cdot 1 - 2\lambda_2$.
3. Trong chứng minh định lý của Artin, vì sao $\operatorname{Ind}_B^A\theta_B$ nằm trong $R(A)$ khi $\theta_B \in R(B)$?
:::
