---
title: "Các bài toán đầy đủ"
source: content/D14-computational-complexity/04-polynomial-hierarchy/03-phie-complete.md
source_hash: "ea2c46cd"
translator: agent
reviewed_by: ""
---

Mỗi mức của hệ phân cấp có một bài toán đầy đủ: bài toán thỏa được với các lượng từ của mức đó đứng trước công thức. Một công thức với các *khối* biến $X_1, \dots, X_k$ có dạng
$$ \exists X_1 \, \forall X_2 \, \exists X_3 \cdots \mathsf{Q} X_k \; \varphi , $$ {#eq:phie-blocks}
trong đó các khối là những danh sách biến rời nhau, mỗi biến của $\varphi$ nằm trong một khối, và $\exists X_i$ nghĩa là “có một giá trị cho mỗi biến của $X_i$”. Một khối có thể rỗng. Một công thức như vậy là một công thức của $\mathrm{TQBF}$ (@sec:spcx-tqbf) mà các lượng từ của một khối được viết gộp lại.

::: definition def:phie-sigma-sat (Bài toán thỏa được với k khối) {lean="none: Mathlib chưa có các lớp thời gian"}
Cho $k \geq 1$. Tập $\Sigma_k\mathrm{SAT}$ gồm các mã của những công thức đúng có dạng @eq:phie-blocks với $k$ khối. Ở đây $\varphi$ có dạng chuẩn hội nếu lượng từ cuối cùng $\mathsf{Q}$ là $\exists$, và có dạng chuẩn tuyển nếu $\mathsf{Q}$ là $\forall$. Tập $\Pi_k\mathrm{SAT}$ được định nghĩa theo cùng cách với các lượng từ bắt đầu bằng $\forall$, và với cùng quy tắc cho lượng từ cuối cùng.
:::

Đây là các [[quantified-sat-level|**bài toán thỏa được với $k$ khối lượng từ**]]. Một công thức ở dạng chuẩn tuyển là một tuyển của các *số hạng*, và một số hạng là một hội của các literal. Mã của một công thức liệt kê các khối rồi liệt kê các mệnh đề tuyển hoặc các số hạng, và một từ không phải là mã thì không thuộc tập nào trong hai tập. Vậy $\Sigma_1\mathrm{SAT}$ là $\mathrm{SAT}$ với một mã khác.

::: example ex:phie-exists-forall (Một công thức có hai khối)
Lấy $\exists x \, \forall y \, (x \vee y)$. Lượng từ cuối cùng là $\forall$, và $x \vee y$ có dạng chuẩn tuyển với hai số hạng $x$ và $y$. Với $x = 1$, số hạng $x$ đúng với cả hai giá trị của $y$. Vậy công thức đúng, và mã của công thức thuộc $\Sigma_2\mathrm{SAT}$.
:::

Dạng chuẩn phải hợp với lượng từ cuối cùng. Nếu lượng từ này là $\exists$ mà $\varphi$ có dạng chuẩn tuyển, thì một máy quyết định $\exists X_k \, \varphi$ bằng cách xét từng số hạng, trong thời gian đa thức. Khi đó bài toán xuống thấp hơn một mức. Điều tương tự đúng cho $\forall$ và dạng chuẩn hội.

::: theorem thm:phie-sigma-sat (Bài toán thỏa được với k khối là đầy đủ) {lean="none: Mathlib chưa có các lớp thời gian"}
Cho $k \geq 1$. Đối với $\leq_p$, tập $\Sigma_k\mathrm{SAT}$ là đầy đủ cho $\Sigma_k^p$, và tập $\Pi_k\mathrm{SAT}$ là đầy đủ cho $\Pi_k^p$.
:::

Ý tưởng là các biến mô tả lần chạy của phần lõi được đưa vào khối cuối cùng.

::: proof
*Tập này thuộc lớp.* Cho từ $y_i$ là các giá trị của những biến trong $X_i$. Khi đó mã thuộc $\Sigma_k\mathrm{SAT}$ khi và chỉ khi @eq:phie-sigma đúng với phần lõi “từ đang xét là một mã, và $\varphi$ đúng với các giá trị này”. Một máy Turing tính được giá trị của một công thức trong thời gian đa thức, nên Phần 1 của @prop:phie-rules cho $\Sigma_k\mathrm{SAT} \in \Sigma_k^p$.

*Tính khó với $k$ lẻ.* Cho $A \in \Sigma_k^p$ với đa thức $q$ và phần lõi $D$. Một máy tất định quyết định $D$ trong thời gian $c \, T$ với $T(m) = m^c + c$, trong đó $c$ là một hằng số. Hàm $T$ này dựng được theo thời gian, như trong chứng minh của @prop:tihi-constructible, và một máy tất định là một máy không tất định với $\delta_0 = \delta_1$. Lấy $\Phi_m$ của @thm:npcr-short-cook-levin cho độ dài $m = 2n + 2 + k \, q(n)$ của từ $\langle x, y_1 \cdots y_k \rangle$, trong đó $n = |x|$. Cả $2n + 2$ chữ cái đầu tiên của từ này chỉ phụ thuộc vào $x$. Gọi $\psi_x$ là $\Phi_m$ cùng với $2n + 2$ mệnh đề tuyển một literal cố định $2n + 2$ biến $z$ đầu tiên theo các chữ cái này. Gọi $Y_i$ là danh sách $q(n)$ biến $z$ ứng với các chữ cái của $y_i$, và gọi $Z$ là danh sách mọi biến còn lại của $\Phi_m$. Theo Phần 1 của @thm:npcr-short-cook-levin, với mỗi giá trị của $Y_1, \dots, Y_k$ ta có
$$ \langle x, y_1 \cdots y_k \rangle \in D \iff \exists Z \; \psi_x(Y_1, \dots, Y_k, Z) . $$
Với $k$ lẻ, lượng từ cuối cùng của @eq:phie-sigma là $\exists$. Vậy $x \in A$ khi và chỉ khi $\exists Y_1 \, \forall Y_2 \cdots \exists (Y_k, Z) \; \psi_x$ đúng. Công thức này có $k$ khối, và $\psi_x$ có dạng chuẩn hội. Theo Phần 2 của @thm:npcr-short-cook-levin, một máy tính được công thức này trong thời gian đa thức theo $T(m)$, và do đó đa thức theo $n$.

*Tính khó với $k$ chẵn.* Lần này lượng từ cuối cùng là $\forall$. Phần bù $\overline{D}$ thuộc $\mathrm{P}$, và áp dụng cách dựng trên vào $\overline{D}$, ta được một công thức $\overline{\psi}_x$ ở dạng chuẩn hội với
$$ \langle x, y_1 \cdots y_k \rangle \in D \iff \neg \exists Z \; \overline{\psi}_x \iff \forall Z \; \neg \overline{\psi}_x . $$
Theo các luật De Morgan, $\neg \overline{\psi}_x$ là một công thức ở dạng chuẩn tuyển: mỗi mệnh đề tuyển trở thành một số hạng. Vậy $x \in A$ khi và chỉ khi $\exists Y_1 \, \forall Y_2 \cdots \forall (Y_k, Z) \; \neg \overline{\psi}_x$ đúng, và đây là một công thức có dạng của $\Sigma_k\mathrm{SAT}$.

*Các lớp $\Pi_k^p$.* Nếu $A \in \Pi_k^p$, thì $\overline{A} \in \Sigma_k^p$ có một phép quy dẫn về $\Sigma_k\mathrm{SAT}$. Lấy phủ định của mỗi công thức: mọi lượng từ thay đổi, và dạng chuẩn thay đổi đúng như quy tắc cho lượng từ cuối cùng yêu cầu. Vậy $A \leq_p \Pi_k\mathrm{SAT}$. Theo cùng cách, $\Pi_k\mathrm{SAT} \in \Pi_k^p$.
:::

Ở dạng này, chứng minh không tương đối hóa được, vì công thức mô tả một máy không có lời sấm.

## Khi hệ phân cấp có một bài toán đầy đủ

::: corollary cor:phie-complete-collapse (Một bài toán đầy đủ làm hệ phân cấp dừng lại) {lean="none: Mathlib chưa có các lớp thời gian"}
Nếu có một tập đầy đủ cho $\mathrm{PH}$ đối với $\leq_p$, thì $\mathrm{PH} = \Sigma_k^p$ với một $k$ nào đó.
:::

::: proof
Cho $C$ là một tập đầy đủ. Vì $C \in \mathrm{PH}$, có một $k$ với $C \in \Sigma_k^p$. Mỗi tập của $\mathrm{PH}$ quy dẫn được về $C$, nên tập ấy thuộc $\Sigma_k^p$ theo Phần 4 của @prop:phie-rules. Vậy $\mathrm{PH} = \Sigma_k^p$.
:::

Tập $\mathrm{TQBF}$ là đầy đủ cho $\mathrm{PSPACE}$ (@thm:spcx-tqbf). Vậy đẳng thức $\mathrm{PH} = \mathrm{PSPACE}$ sẽ làm hệ phân cấp dừng lại (@exr:phie-ph-pspace-collapse).

## Một bài toán ở mức 2

::: theorem thm:phie-umans (Umans) {lean="none: Mathlib chưa có các lớp thời gian"}
Cho trước một công thức $\varphi$ ở dạng chuẩn tuyển và một số $k$. Có một công thức tương đương ở dạng chuẩn tuyển với không quá $k$ lần xuất hiện của các literal hay không? Bài toán này là đầy đủ cho $\Sigma_2^p$ đối với $\leq_p$.
:::

Định lý này được phát biểu mà không chứng minh (@umans2001). Bài toán thuộc $\Sigma_2^p$: có một công thức $\psi$ ở dạng này, không dài hơn $\varphi$, sao cho với mọi phép gán, $\psi$ và $\varphi$ có cùng giá trị.

::: check chk:phie-complete
1. Công thức $\forall x \, \exists y \, \big( (x \vee y) \wedge (\neg x \vee \neg y) \big)$ có thuộc $\Pi_2\mathrm{SAT}$ không? Kiểm tra dạng chuẩn và giá trị.
2. Trong chứng minh của @thm:phie-sigma-sat với $k = 3$, khối nào nhận các biến mô tả lần chạy của phần lõi?
3. Vì sao hệ quả cần điều kiện rằng tập đầy đủ thuộc một lớp $\Sigma_k^p$ nào đó, và chứng minh dùng điều kiện này ở đâu?
:::
