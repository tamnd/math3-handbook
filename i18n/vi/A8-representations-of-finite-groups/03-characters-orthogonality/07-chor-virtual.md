---
title: "Đặc trưng ảo"
source: content/A8-representations-of-finite-groups/03-characters-orthogonality/07-chor-virtual.md
source_hash: "2787b45d"
translator: agent
reviewed_by: ""
---

Tổng và tích của các đặc trưng là đặc trưng, nhưng hiệu thì không. Trong $S_3$, $\operatorname{sgn} - 1$ có giá trị $-2$ tại một phép phản xạ và $0$ tại $1$. Một biểu diễn có đặc trưng này sẽ có bậc $0$, nên nó sẽ là $0$ và có đặc trưng $0$. Dù vậy, các hiệu vẫn hữu ích, vì chúng cho phép ta trừ đi những phần của một đặc trưng mà ta đã biết.

::: definition def:chor-virtual (Đặc trưng ảo)
Một **đặc trưng ảo** của $G$ là một hiệu $\chi - \psi$ của hai đặc trưng của $G$. Các đặc trưng ảo tạo thành tập $R(G) \subset \mathcal{C}(G)$.
:::

::: lean def:chor-virtual
:::

Mỗi đặc trưng là một tổng của các đặc trưng bất khả quy, nên các đặc trưng ảo là các tổ hợp nguyên $\sum_{\chi}a_\chi\chi$ của các đặc trưng bất khả quy, với $a_\chi \in \mathbb{Z}$. Các hệ số này là duy nhất theo @thm:chor-basis. Vậy $R(G)$ là một nhóm abel tự do với cơ sở $\operatorname{Irr}(G)$. Theo @prop:chor-constructions, nó đóng đối với phép nhân, nên nó là một vành, vành các đặc trưng ảo. Một đặc trưng ảo là một đặc trưng đúng khi mọi hệ số của nó đều lớn hơn hoặc bằng $0$.

::: proposition prop:chor-virtual-irreducible (Tính bất khả quy của các đặc trưng ảo) {lean="none: chứng minh cần việc các đặc trưng bất khả quy là một cơ sở trực chuẩn của các đặc trưng ảo, điều này được để lại cho một lượt sau"}
Cho $\theta \in R(G)$ với $\langle \theta, \theta \rangle = 1$ và $\theta(1) > 0$. Khi đó $\theta$ là một đặc trưng bất khả quy.
:::

::: proof
Viết $\theta = \sum_\chi a_\chi\chi$ với các số nguyên $a_\chi$. Theo @thm:chor-orthogonality, $\langle \theta, \theta \rangle = \sum_\chi a_\chi^2$. Một tổng các bình phương của các số nguyên bằng $1$ chỉ khi có một $a_\chi$ bằng $\pm 1$ và các hệ số còn lại bằng $0$. Vậy $\theta = \pm\chi$ với một $\chi \in \operatorname{Irr}(G)$ nào đó. Vì $\theta(1) > 0$ và $\chi(1) > 0$, dấu là $+$.
:::

Cả hai điều kiện đều cần thiết. Đặc trưng ảo $-\chi$ có chuẩn $1$ và không phải là một đặc trưng, và điều kiện $\theta(1) > 0$ loại trừ nó. Một hàm lớp có chuẩn $1$ nhưng không nằm trong $R(G)$, chẳng hạn $\frac{1}{\sqrt{2}}(1 + \operatorname{sgn})$, cũng không nhất thiết là một đặc trưng.

Mệnh đề này tìm ra các đặc trưng bất khả quy mà không cần bảng. Trong $S_4$, lấy đặc trưng trên các cạnh $\varepsilon = 6, 2, 2, 0, 0$ của Mục 3.4 và đặc trưng trên các điểm $\pi = 4, 2, 0, 1, 0$. Khi đó $\varepsilon - \pi = 2, 0, 2, -1, 0$, có chuẩn $\frac{1}{24}(4 + 0 + 3 \cdot 4 + 8 \cdot 1 + 0) = 1$ và giá trị $2$ tại $1$. Vậy $\varepsilon - \pi$ là một đặc trưng bất khả quy, và quả thật nó là $\chi_2$. Trong $S_3$, bình phương đối xứng $3, 1, 0$ của mặt phẳng trừ đi đặc trưng tầm thường là $2, 0, -1$, lại là mặt phẳng. Chương 4 dùng phương pháp này để hoàn thành bảng của $A_5$, và Chương 5 dựng các đặc trưng ảo từ các đặc trưng cảm sinh.

Hình lập phương cho một ví dụ thứ hai. Gọi $\varphi = 3, 1, 3, 0, 1$ là đặc trưng của $S_4$ trên ba cặp mặt đối nhau, mà theo Mục 3.4 bằng $1 + \chi_2$. Khi đó $\varepsilon - \varphi = 3, 1, -1, 0, -1$, có chuẩn $\frac{1}{24}(9 + 6 + 3 + 0 + 6) = 1$ và giá trị $3$ tại $1$. Vậy nó bất khả quy. Nó là $\chi_3$, ở đây được tìm ra mà không cần đến các điểm.

Chuẩn cũng đo xem một đặc trưng ảo còn cách việc bất khả quy bao xa. Nếu $\langle \theta, \theta \rangle = 2$, thì $\theta = \pm\chi \pm \psi$ với hai đặc trưng bất khả quy phân biệt $\chi$ và $\psi$, vì $1 + 1$ là cách duy nhất viết $2$ thành tổng các bình phương của số nguyên. Với $S_4$, đặc trưng ảo $\theta = \pi - 1 - \operatorname{sgn} = 2, 2, -2, -1, 0$ có chuẩn $\frac{1}{24}(4 + 24 + 12 + 8 + 0) = 2$. Vì $\langle \theta, \chi_3 \rangle = 1$, nó là $\chi_3 - \operatorname{sgn}$, và nó không phải là một đặc trưng.

::: check chk:chor-virtual
1. $2, 0, -1$ trừ $1, 1, 1$ có phải là một đặc trưng của $S_3$ không?
2. Chứng minh rằng $\langle \theta, \psi \rangle$ là một số nguyên với mọi $\theta, \psi \in R(G)$.
3. Viết $\chi_3 \cdot \chi_3$ của $S_4$ thành một tổ hợp nguyên của $\operatorname{Irr}(S_4)$.
:::
