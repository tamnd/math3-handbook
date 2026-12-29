---
title: "Sáu phạm trù không phải là topos"
source: content/F10-topos-theory/04-giraud/09-gira-non-examples.md
source_hash: "c1433cf0"
translator: agent
reviewed_by: ""
---

Các điều kiện của Giraud cho một phép thử nhanh. Để chỉ ra rằng một phạm trù không phải là một topos Grothendieck, chỉ cần tìm một điều kiện không thỏa mãn. Mục này làm điều đó cho sáu phạm trù đã gặp trong các tập sách trước.

::: proposition prop:gira-non-examples (Sáu phản ví dụ) {lean="none: chương này không có liên kết với Lean"}
Không phạm trù nào trong các phạm trù sau là một topos Grothendieck.

1. $\mathsf{Ab}$: các tổng không ổn định, nên (G2) không thỏa mãn.
2. $\mathsf{Top}$: (G3) không thỏa mãn, và nửa đầu của (G4) cũng vậy.
3. $\mathsf{CHaus}$, các không gian Hausdorff compact: (G2) không thỏa mãn cho một tổng đếm được.
4. $\mathsf{FinSet}$: (G2) không thỏa mãn, vì một tổng đếm được các điểm không tồn tại.
5. $\mathsf{Pos}$, các tập sắp thứ tự bộ phận và các ánh xạ đơn điệu: nửa đầu của (G4) không thỏa mãn.
6. $\mathsf{Cat}$, các phạm trù nhỏ: nửa đầu của (G4) không thỏa mãn.
:::

::: proof
Theo @thm:gira-giraud, chỉ cần chỉ ra rằng trong mỗi phạm trù có một trong các điều kiện không thỏa mãn.

1. Đây là @ex:gira-ab-sum: đường chéo $\mathbb{Z} \to \mathbb{Z} \oplus \mathbb{Z}$ kéo lùi hai hạng tử về $0$ và $0$, và $0 \oplus 0 \ne \mathbb{Z}$.

2. @ex:gira-rationals cho một quan hệ tương đương không hữu hiệu. Với (G4), cho $D$ là một tập có hai điểm với tôpô rời rạc, và $I$ là cùng tập ấy với tôpô thô. Ánh xạ đồng nhất $e \colon D \to I$ là liên tục và là toàn ánh, nên nó là một toàn cấu. Nó là đơn ánh, nên cặp hạt nhân của nó là $1_D, 1_D$, với bộ đối cân bằng $1_D$. Nếu $e$ là hữu hiệu, thì nó sẽ đẳng cấu với $1_D$ dưới $D$, và do đó là một phép đồng phôi. Nhưng nó không phải là phép đồng phôi.

3. Giả sử (G2) đúng, và cho $K$ là một tổng của một họ đếm được các bản sao của điểm $1$, với các phép nhúng $\iota_n \colon 1 \to K$. Một ánh xạ $1 \to K$ là một điểm $p$ của $K$. Các giới hạn trong $\mathsf{CHaus}$ được lập như trong $\mathsf{Top}$ (@prop:aft-compact-complete), nên kéo lùi của $\iota_n$ theo $p$ là một điểm nếu $p = \iota_n$ và là rỗng trong trường hợp ngược lại. Theo tính ổn định, điểm $1$ là tổng của các kéo lùi này. Vậy $p = \iota_n$ với một $n$ nào đó, và các điểm của $K$ là các $\iota_n$, đôi một khác nhau theo tính rời. Bây giờ cho $A \subseteq \mathbb{N}$, và cho $f \colon K \to \{0, 1\}$ là ánh xạ sao cho $f \iota_n = 1$ khi và chỉ khi $n \in A$, trong đó $\{0, 1\}$ là rời rạc. Ánh xạ này tồn tại theo tính chất của tổng. Vậy mỗi tập $\{ \iota_n : n \in A \}$ là mở, và $K$ là một không gian rời rạc vô hạn. Nó không compact, mâu thuẫn.

4. Giả sử $K$ là một tổng của một họ đếm được các điểm trong $\mathsf{FinSet}$. Các ánh xạ $K \to \{0, 1\}$ tương ứng với các hàm $\mathbb{N} \to \{0, 1\}$, và có vô hạn hàm như vậy. Nhưng $K$ hữu hạn, nên nó chỉ có hữu hạn ánh xạ đến $\{0, 1\}$.

5. Cho $A = \{a, b\}$ với $a$ và $b$ không so sánh được, và cho $C$ là cùng tập ấy với $a < b$. Ánh xạ đồng nhất $e \colon A \to C$ là đơn điệu và là toàn ánh, nên nó là một toàn cấu. Nó là đơn ánh, nên như trong phần 2 nó không hữu hiệu, vì nó không phải là một đẳng cấu giữa các tập sắp thứ tự bộ phận.

6. Cho $[1]$ là phạm trù có hai vật và một mũi tên $0 \to 1$ ngoài các mũi tên đồng nhất. Cho $I$ là phạm trù có hai vật và một đẳng cấu giữa chúng, và cho $e \colon [1] \to I$ gửi mũi tên đến đẳng cấu ấy. Một hàm tử đi ra từ $I$ được xác định bởi ảnh của đẳng cấu này, vì nghịch đảo của nó phải đi đến nghịch đảo. Vậy $e$ là một toàn cấu. Nó là đơn ánh trên các vật và trên các mũi tên, nên cặp hạt nhân của nó là $1, 1$. Như trong phần 2, $e$ không hữu hiệu, vì $[1]$ không đẳng cấu với $I$.
:::

Chứng minh tìm một chỗ không thỏa mãn trong mỗi trường hợp, và các điều kiện khác cũng có thể không thỏa mãn. Điểm $1$ sinh $\mathsf{Top}$, $\mathsf{CHaus}$, $\mathsf{FinSet}$ và $\mathsf{Pos}$, nên (G5) đúng ở đó. Các tổng trong $\mathsf{Top}$, $\mathsf{Pos}$ và $\mathsf{Cat}$ là các hợp rời, và chúng rời và ổn định.

## Các tổng hữu hạn

Phần 3 và phần 4 chỉ không thỏa mãn cho các tổng vô hạn. Với các tổng hữu hạn trong (G2), và không có (G5), các điều kiện định nghĩa một lớp các phạm trù chứa $\mathsf{FinSet}$ và $\mathsf{CHaus}$.

::: definition def:gira-pretopos (Tiền topos) {lean="none: chương này không có liên kết với Lean"}
Một **tiền topos** là một phạm trù có các giới hạn hữu hạn và có các tổng hữu hạn rời và ổn định, cùng với hai tính chất nữa. Mỗi quan hệ tương đương nội tại là hữu hiệu, và mỗi toàn cấu là hữu hiệu và ổn định qua kéo lùi.
:::

$\mathsf{FinSet}$ là một tiền topos. Các giới hạn hữu hạn và các tổng hữu hạn của các tập hữu hạn là hữu hạn, và thương của một tập hữu hạn theo một quan hệ tương đương là hữu hạn. $\mathsf{CHaus}$ cũng là một tiền topos (@exr:gira-chaus-pretopos). Mỗi topos Grothendieck là một tiền topos, và mỗi topos sơ cấp của Chương 5 cũng vậy.

## Các topos suy biến

Hai loại phạm trù chỉ đạt phép thử một cách tầm thường. Trong một phạm trù có vật không, các tổng ổn định buộc mỗi vật là một vật không [@giraud1964, Remarque 9.26]. Trong một tiền thứ tự, hai phép nhúng $1 \to 1 \sqcup 1$ bằng nhau, nên tính rời làm $1$ thành vật đầu. Trong cả hai trường hợp mỗi vật là vật đầu, và topos tương đương với phạm trù có một vật và một mũi tên. Đây là topos các bó trên phạm trù rỗng. @exr:gira-zero-object và @exr:gira-preorder yêu cầu các chứng minh. Vậy không có tập sắp thứ tự bộ phận nào có nhiều hơn một phần tử là một topos Grothendieck, và $\mathsf{Ab}$ cũng không đạt vì lý do này.

Phạm trù $\mathsf{Open}(X)$ của một không gian là một tiền thứ tự có các tổng là các hợp, và chúng ổn định theo luật của khung. Chúng không rời. Hai phép nhúng $U \to U \cup U$ đều là ánh xạ đồng nhất, và với $U \neq \varnothing$ tích thớ của chúng là $U$, không phải $\varnothing$. Một topos giữ tổng $U \sqcup U$ và hợp $U \cup U$ tách biệt nhau.

::: check chk:gira-non-examples
1. Điều kiện nào không thỏa mãn cho phạm trù các nhóm hữu hạn, và vì sao?
2. Trong phần 5 của chứng minh, cặp hạt nhân của $e$, xem như một tập con của $A \times A$, là gì?
3. Phạm trù các tập khác rỗng có phải là một topos Grothendieck không? Điều kiện nào không thỏa mãn?
:::
