---
title: Phân loại afin
source: content/G2-classical-geometry/06-conics-quadrics/04-cnq-affine.md
source_hash: "e968497a"
translator: agent
reviewed_by: ""
---

Một ánh xạ afin có thể kéo giãn mặt phẳng theo một phương. Vì thế nó biến một đường tròn thành một elip có hình dạng bất kỳ, và các số $a$, $b$, $p$ của các dạng chuẩn Euclid mất ý nghĩa. Cái còn lại là ký số, theo luật quán tính Sylvester. Nhắc lại rằng [[signature|ký số]] của một ma trận đối xứng thực là cặp $(n_+, n_-)$ gồm số các phần tử dương và số các phần tử âm của một ma trận đường chéo tương đẳng với nó (@def:form-signature).

Thừa số $\lambda$ trong cụm từ “$q$ sai khác một thừa số” có thể âm, và $q \mapsto -q$ hoán đổi $n_+$ và $n_-$ trong cả hai ký số. Vì thế ta chuẩn hóa: ta chọn dấu của $q$ sao cho $A$ có $n_+ \ge n_-$, và sao cho $\hat A$ có $n_+ \ge n_-$ khi $A$ có $n_+ = n_-$. Hai ký số với cách chọn dấu này tạo thành cặp ký số của $q$. Theo @eq:cnq-change và @thm:form-sylvester, một phép đổi tọa độ afin không làm thay đổi nó.

::: theorem thm:cnq-affine-classification (Phân loại afin của cônic)
Với mỗi cônic có một ánh xạ afin, sau khi nhân với một thừa số khác không, đưa nó về đúng một trong chín cônic của bảng. Hai cônic được đưa về cùng một cônic khi và chỉ khi chúng có cùng cặp ký số.

| Dạng chuẩn | Tên | Ký số của $A$ | Ký số của $\hat A$ |
| --- | --- | --- | --- |
| $x^2 + y^2 - 1$ | elip | $(2, 0)$ | $(2, 1)$ |
| $x^2 + y^2 + 1$ | elip ảo | $(2, 0)$ | $(3, 0)$ |
| $x^2 - y^2 - 1$ | hypebol | $(1, 1)$ | $(2, 1)$ |
| $x^2 - y$ | parabol | $(1, 0)$ | $(2, 1)$ |
| $x^2 + y^2$ | điểm | $(2, 0)$ | $(2, 0)$ |
| $x^2 - y^2$ | hai đường thẳng cắt nhau | $(1, 1)$ | $(1, 1)$ |
| $x^2 - 1$ | hai đường thẳng song song | $(1, 0)$ | $(1, 1)$ |
| $x^2 + 1$ | hai đường thẳng song song ảo | $(1, 0)$ | $(2, 0)$ |
| $x^2$ | đường thẳng kép | $(1, 0)$ | $(1, 0)$ |
:::

::: proof
Trước hết đưa cônic về dạng chuẩn Euclid của nó (@thm:cnq-euclidean-normal-form). Ánh xạ afin $(x, y) \mapsto (a x, b y)$ biến $x^2/a^2 \pm y^2/b^2$ thành $x^2 \pm y^2$. Nó đưa elip, elip ảo, hypebol, điểm và hai đường thẳng cắt nhau về các dạng của bảng. Ánh xạ $(x, y) \mapsto (a x, y)$ làm điều tương tự cho hai đường thẳng song song và hai đường thẳng song song ảo. Với parabol $y^2 - 2px$, đổi chỗ $x$ và $y$ rồi co giãn $y$ với hệ số $2p$.

Mỗi cônic của bảng có ma trận đường chéo, hoặc gần như vậy, và có thể đọc ra các ký số của nó. Cônic duy nhất không có ma trận đường chéo là parabol. Ma trận $\hat A$ của nó là $\operatorname{diag}(1)$ đặt cạnh khối có các hàng $(0, -1/2)$ và $(-1/2, 0)$, và khối này có ký số $(1, 1)$. Với hypebol, $\hat A = \operatorname{diag}(1, -1, -1)$ có $n_+ < n_-$. Vì $A$ có $n_+ = n_-$, ta dùng $-q$, mà $\hat A$ của nó có ký số $(2, 1)$. Chín cặp ký số khác nhau, nên không có ánh xạ afin nào đưa một cônic của bảng về một cônic khác. Một cônic với một cặp ký số cho trước được đưa về cônic của bảng có cặp đó.
:::

Loại của một cônic dễ tìm từ các định thức. Nếu $\det A > 0$, cônic là một elip, một elip ảo hoặc một điểm. Nếu $\det A < 0$, nó là một hypebol hoặc hai đường thẳng cắt nhau. Nếu $\det A = 0$, nó là một parabol hoặc một trong ba kiểu đường thẳng song song. Trong mỗi trường hợp, $\det \hat A = 0$ chọn ra cônic suy biến, như trong @prop:cnq-degenerate-det. Chỉ elip và elip ảo cần đến ký số để phân biệt, và dấu của $a_{11} \det \hat A$ làm được việc đó: nó âm với elip.

Trên $\mathbb{C}$ có ít loại hơn. Mỗi số phức khác không là một bình phương, nên một ma trận phức đối xứng tương đẳng với $\operatorname{diag}(1, \dots, 1, 0, \dots, 0)$, và chỉ hạng của nó là quan trọng. Elip, elip ảo và hypebol trở thành một loại, vì cả ba có $\operatorname{rank} A = 2$ và $\operatorname{rank} \hat A = 3$. Có năm loại phức, mỗi loại ứng với một cặp hạng có thể có.

## Elip là ảnh của một đường tròn

::: corollary cor:cnq-ellipse-image-circle (Elip như đường tròn afin)
Mỗi elip là ảnh của đường tròn đơn vị qua một ánh xạ afin. Mỗi hypebol là ảnh của hypebol $xy = 1$, và mỗi parabol là ảnh của parabol $y = x^2$.
:::

::: proof
Theo @thm:cnq-affine-classification có một ánh xạ afin $f$ với $q \circ f = \lambda (x^2 + y^2 - 1)$ cho một elip $q$. Khi đó $f$ biến đường tròn đơn vị lên $Z(q)$. Ánh xạ $(x, y) \mapsto ((x + y)/2, (x - y)/2)$ đưa hypebol $xy = 1$ lên $x^2 - y^2 = 1$, vì $((x + y)/2)^2 - ((x - y)/2)^2 = xy$. Parabol $y = x^2$ là parabol của bảng.
:::

Một ánh xạ afin giữ nguyên đường thẳng, đường thẳng song song, trung điểm và tỉ số của các đoạn song song (@prop:afg-ratio-kept). Vậy một sự kiện về đường tròn mà chỉ dùng các khái niệm này thì đúng với mọi elip.

::: example ex:cnq-diameters (Các dây cung song song)
Các trung điểm của một họ dây cung song song của một đường tròn nằm trên đường kính vuông góc với các dây cung, do tính đối xứng. Một ánh xạ afin $f$ đưa đường tròn lên một elip bất kỳ, và nó biến các dây cung song song thành các dây cung song song và trung điểm thành trung điểm. Vậy các trung điểm của các dây cung song song của một elip nằm trên một đường thẳng đi qua tâm của nó. Góc giữa các dây cung và đường thẳng này không nhất thiết là góc vuông.
:::

::: example ex:cnq-ellipse-area (Diện tích của một elip)
Ánh xạ $(x, y) \mapsto (a x, b y)$ đưa đĩa đơn vị lên miền $x^2/a^2 + y^2/b^2 \le 1$. Nó nhân diện tích với $\det \operatorname{diag}(a, b) = ab$, theo @exr:afg-area-ratio. Vậy diện tích của elip là $\pi a b$.
:::

::: check chk:cnq-affine
1. Tìm loại afin của $x^2 + 4xy + y^2 - 1$.
2. Tìm loại afin của $x^2 + 2xy + y^2 + x$.
3. Những loại afin nào không có điểm thực nào? Những loại nào có đúng một điểm thực?
:::
