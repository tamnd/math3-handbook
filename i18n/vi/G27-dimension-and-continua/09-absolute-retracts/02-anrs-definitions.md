---
title: "Co rút tuyệt đối và không gian mở rộng tuyệt đối"
source: content/G27-dimension-and-continua/09-absolute-retracts/02-anrs-definitions.md
source_hash: "f99cacc5"
translator: agent
reviewed_by: ""
---

Borsuk định nghĩa hai lớp không gian của chương này bằng các phép co rút. Một không gian thuộc các lớp đó khi mỗi bản sao đóng của nó trong một không gian khả mêtric là một co rút của không gian ấy, hoặc của một lân cận.

::: definition def:anrs-ar (Co rút tuyệt đối) {lean="none: Mathlib has no absolute retracts; the tie waits for Math3/G27/Ch09Retracts.lean"}
Trong chương này, mọi không gian đều khả mêtric. Một không gian $Y$ là một **co rút tuyệt đối**, hay AR, khi với mỗi không gian khả mêtric $X$ và mỗi tập đóng $Y' \subseteq X$ đồng phôi với $Y$, tập $Y'$ là một co rút của $X$ (@def:htpy-retraction).
:::

::: definition def:anrs-anr (Co rút lân cận tuyệt đối) {lean="none: Mathlib has no absolute neighbourhood retracts; the tie waits for Math3/G27/Ch09Retracts.lean"}
Một không gian khả mêtric $Y$ là một **co rút lân cận tuyệt đối**, hay ANR, khi điều sau đây đúng. Với mỗi không gian khả mêtric $X$ và mỗi tập đóng $Y' \subseteq X$ đồng phôi với $Y$, có một tập mở $U \supseteq Y'$ nào đó của $X$ và một phép co rút của $U$ lên $Y'$.
:::

Từ “tuyệt đối” nói rằng điều kiện đúng với mọi không gian khả mêtric $X$. Một không gian đồng phôi với một AR là một AR, và điều tương tự đúng cho các ANR. Mỗi AR là một ANR, với $U = X$. Các sách khác dùng những lớp không gian $X$ khác: Borsuk lấy các không gian mêtric compact [@borsuk1932], còn Hanner lấy các không gian mêtric khả li [@hanner1951]. Lớp được chọn làm thay đổi lý thuyết, nên ta nêu nó một lần ở đây và dùng nó trong cả chương.

Không gian rỗng là một ANR, với $U = \emptyset$. Nó không phải là một AR, vì không có ánh xạ nào từ một không gian khác rỗng $X$ vào $\emptyset$.

::: definition def:anrs-ae (Không gian mở rộng tuyệt đối) {lean="none: Mathlib has no absolute extensors; the tie waits for Math3/G27/Ch09Retracts.lean"}
Một không gian khả mêtric $Y$ là một **không gian mở rộng tuyệt đối** (absolute extensor), hay AE, khi với mỗi không gian khả mêtric $X$, mỗi tập đóng $A \subseteq X$ và mỗi ánh xạ $f \colon A \to Y$, có một ánh xạ $F \colon X \to Y$ với $F = f$ trên $A$. Nó là một không gian mở rộng lân cận tuyệt đối (absolute neighbourhood extensor), hay ANE, khi mỗi ánh xạ $f$ như vậy mở rộng được thành một ánh xạ $F \colon U \to Y$ trên một tập mở $U$ nào đó của $X$ với $A \subseteq U$.
:::

Theo cách nói của @sec:anrs-opening, các AE trả lời có cho câu hỏi 1, và các ANE trả lời có cho câu hỏi 2. Theo @sec:anrs-opening, các khoảng, các khối lập phương $I^n$ và các không gian $\mathbb{R}^n$ là các AE. Hai phép co rút sau đây cho thấy các định nghĩa vận hành thế nào.

::: example ex:anrs-two-retractions (Một điểm và một cạnh)
1. Cho $c \in D^2$. Ánh xạ hằng $D^2 \to \{ c \}$ là một phép co rút của đĩa lên điểm đó. Cùng ánh xạ hằng ấy dùng được trong mỗi không gian $X$ chứa một điểm $c$, nên một không gian một điểm là một AR.
2. Ánh xạ $(x, y) \mapsto (x, 0)$ là một phép co rút của hình vuông $[0, 1]^2$ lên cạnh $E = [0, 1] \times \{ 0 \}$ của nó. Riêng một phép co rút này chưa làm cho $E$ thành một AR, vì định nghĩa đòi hỏi mọi $X$. Cho $E' \subseteq X$ là một tập đóng và cho $h \colon E' \to [0, 1]$ là một phép đồng phôi. Theo định lý Tietze, $h$ mở rộng thành $H \colon X \to [0, 1]$, và $h^{-1} \circ H \colon X \to E'$ là một phép co rút. Vậy $[0, 1]$ là một AR.
:::

Phần thứ hai của ví dụ chỉ dùng sự kiện $[0, 1]$ là một AE. @sec:anrs-ar-ae chỉ ra rằng cách làm này luôn dùng được, và chiều ngược lại cũng đúng.

::: check chk:anrs-definitions
1. G5 chỉ ra rằng $[0, 1)$ không phải là một co rút của $\mathbb{R}$. Tập $[0, 1)$ có phải là một AR không?
2. Chỉ ra rằng một không gian có hai điểm là một ANR và không phải là một AR.
3. Cho $Y'$ là một co rút của $X$, và cho $X$ là Hausdorff. Vì sao $Y'$ đóng trong $X$? Vì sao @def:anrs-ar đòi hỏi $Y'$ là đóng?
:::
