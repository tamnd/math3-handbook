---
title: "Các tập hữu hạn chồng lên nhau"
source: content/F9-forcing/06-independence-of-ch/02-cnch-delta-system.md
source_hash: "d691a67d"
translator: agent
reviewed_by: ""
---

Lấy bảy cặp điểm khác nhau, như ở phần bên trái của @fig:cnch-triangles. Ta khẳng định rằng ba trong số các cặp này tạo thành một hình mẫu đơn giản: hoặc chúng đôi một rời nhau, hoặc chúng có chung đúng một điểm và không có gì khác.

Nếu có một điểm nằm trong ba cặp, thì ba cặp này có chung điểm đó, và ta đã xong. Nếu không, mỗi điểm nằm trong nhiều nhất là hai cặp. Vậy mỗi cặp gặp nhiều nhất là hai cặp khác, một cặp ở mỗi đầu. Chọn một cặp, và bỏ đi các cặp gặp nó. Còn lại ít nhất là bốn cặp. Chọn một trong số đó, và lại bỏ đi các cặp gặp nó. Còn lại ít nhất là một cặp. Hai cặp mà ta đã chọn và cặp cuối cùng này đôi một rời nhau.

Với sáu cặp, khẳng định này có thể sai. Phần bên phải của hình cho thấy hai tam giác nằm xa nhau. Mỗi điểm chỉ nằm trong hai cặp. Trong ba cặp bất kỳ của sáu cặp này, có hai cặp thuộc cùng một tam giác, nên hai cặp đó gặp nhau.

::: figure fig:cnch-triangles {fig=f9-cnch-triangles width=0.95}
Bên trái: bảy cặp điểm, vẽ thành các cạnh. Ba cạnh đậm đôi một rời nhau. Bên phải: sáu cặp tạo thành hai tam giác. Không có ba cặp nào đôi một rời nhau, và không có ba cặp nào có chung một điểm.
:::

## Các họ có một phần chung

::: definition def:cnch-delta-system (Hệ Δ)
Một họ các tập $(A_i)_{i \in I}$ là một **hệ Δ** với *lõi* $R$ nếu $A_i \cap A_j = R$ với mọi $i \ne j$ trong $I$.
:::

Vậy các tập của một hệ Δ có chung phần lõi, và bên ngoài lõi chúng đôi một rời nhau, như trong @fig:cnch-delta-system. Lõi có thể rỗng. Khi đó các tập đôi một rời nhau. Trong tổ hợp, một họ như vậy còn được gọi là một *hoa hướng dương*: lõi là phần giữa của bông hoa, và các phần còn lại rời nhau là các cánh hoa.

::: figure fig:cnch-delta-system {fig=f9-cnch-delta-system width=0.85}
Một hệ Δ gồm sáu tập. Mọi tập này đều nhận lõi $R$ làm tập con, ở đây lõi có hai điểm. Các phần còn lại $A_i \setminus R$ đôi một rời nhau.
:::

::: example ex:cnch-delta-ordinals (Tìm lõi)
Với $\alpha < \omega_1$, đặt $A_\alpha = \{0, \alpha, \alpha + 1\}$. Họ này không phải là một hệ Δ: ta có $A_5 \cap A_6 = \{0, 6\}$ và $A_5 \cap A_8 = \{0\}$. Bây giờ chỉ giữ lại các $A_\alpha$ với $\alpha > 0$ là một số thứ tự giới hạn. Với hai số thứ tự giới hạn $\alpha < \beta$, ta có $\alpha + 1 < \beta$, nên $A_\alpha \cap A_\beta = \{0\}$. Có $\aleph_1$ số thứ tự giới hạn đếm được. Vậy ta đã tìm được một hệ Δ không đếm được với lõi $\{0\}$ bên trong họ này.
:::

Cách làm này dùng được cho mọi họ không đếm được các tập hữu hạn. Kết quả là **bổ đề hệ Δ**.

::: lemma lem:cnch-delta-system (Bổ đề hệ Δ)
Cho $I$ là một tập không đếm được, và cho $(A_i)_{i \in I}$ là một họ các tập hữu hạn. Khi đó có một tập không đếm được $J \subseteq I$ sao cho $(A_i)_{i \in J}$ là một hệ Δ.
:::

::: proof
*Cùng một số phần tử.* Tập $I$ là hợp của đếm được tập $\{i \in I : |A_i| = n\}$ với $n \in \omega$. Hợp của đếm được tập đếm được là đếm được (@thm:crd-union-bound). Vậy một trong các tập này không đếm được, và ta có thể giả sử rằng mọi $A_i$ có cùng số phần tử $n$. Ta dùng quy nạp theo $n$. Với $n = 0$, mọi tập đều rỗng, và $J = I$ là tập cần tìm, với lõi $\emptyset$.

Cho $n > 0$, và giả sử khẳng định đúng cho các họ gồm các tập có $n - 1$ phần tử.

*Trường hợp 1: có một điểm $x$ nằm trong không đếm được tập $A_i$.* Đặt $I' = \{i \in I : x \in A_i\}$. Các tập $A_i \setminus \{x\}$ với $i \in I'$ có $n - 1$ phần tử. Theo giả thiết quy nạp, có một tập không đếm được $J \subseteq I'$ sao cho các tập này với $i \in J$ tạo thành một hệ Δ với một lõi $R$. Khi đó $(A_i)_{i \in J}$ là một hệ Δ với lõi $R \cup \{x\}$.

*Trường hợp 2: mỗi điểm chỉ nằm trong đếm được tập $A_i$.* Ta chọn $i_\xi \in I$ với $\xi < \omega_1$ bằng đệ quy, sao cho các tập $A_{i_\xi}$ đôi một rời nhau. Giả sử $i_\eta$ đã được chọn với mỗi $\eta < \xi$. Tập $B = \bigcup_{\eta < \xi} A_{i_\eta}$ đếm được, vì nó là hợp của đếm được tập hữu hạn. Mỗi điểm của $B$ nằm trong đếm được tập $A_i$. Vậy chỉ có đếm được tập $A_i$ gặp $B$. Vì $I$ không đếm được, có một $i \in I$ với $A_i \cap B = \emptyset$. Lấy $i_\xi$ là một $i$ như vậy. Các tập $A_i$ có $n > 0$ phần tử, nên $A_{i_\xi}$ khác mọi tập đã chọn trước đó, và các $i_\xi$ đôi một khác nhau. Khi đó $J = \{i_\xi : \xi < \omega_1\}$ không đếm được, và $(A_i)_{i \in J}$ là một hệ Δ với lõi rỗng.
:::

Hãy so sánh hai trường hợp này với bảy cặp điểm. Với các cặp điểm, “ba” là số lượng mà ta muốn có, và một điểm nằm trong ba cặp là Trường hợp 1. Trong bổ đề, “không đếm được” thay cho “ba”.

Trong bổ đề, cùng một tập có thể xuất hiện dưới dạng $A_i$ với nhiều $i$. Nếu điều này xảy ra với không đếm được $i$, thì các tập ứng với những $i$ này tạo thành một hệ Δ có lõi là chính tập đó. Chứng minh dùng tiên đề chọn, cho hợp của các tập đếm được và cho việc chọn các $i_\xi$.

::: pitfall
Bổ đề cần một họ không đếm được. Các tập $\{0\}, \{0, 1\}, \{0, 1, 2\}, \dots$ là vô hạn tập hữu hạn, và không có ba tập nào trong số đó tạo thành một hệ Δ. Với các tập có số phần tử bị chặn, chỉ cần vô hạn tập là đủ (@exr:cnch-countable-family).
:::

## Các phản xích là đếm được

Nhắc lại rằng hai điều kiện là không tương thích nếu chúng không có mở rộng chung, và một phản xích là một tập các điều kiện đôi một không tương thích.

::: definition def:cnch-ccc (Điều kiện xích đếm được)
Một poset forcing thỏa mãn **điều kiện xích đếm được**, hay *có ccc*, nếu mỗi phản xích trong poset này là đếm được.
:::

Tên gọi này đến từ các đại số Boole, trong đó một phản xích cho một xích có cùng lực lượng. Ta dùng khái niệm này cho một poset $\mathbb{P} \in M$ và đọc nó *trong $M$*: “$\mathbb{P}$ có ccc trong $M$” nói rằng mỗi phản xích $A \in M$ của $\mathbb{P}$ là đếm được trong $M$. Nhìn từ bên ngoài $M$, mọi poset thuộc $M$ đều đếm được, và điều kiện này sẽ không nói gì.

::: proposition prop:cnch-ccc (Các hàm bộ phận hữu hạn và ccc)
Cho $I$ và $J$ là các tập với $J \ne \emptyset$.

1. Nếu $J$ đếm được, thì $\operatorname{Fn}(I, J)$ có ccc. Tập $I$ có thể có lực lượng tùy ý.
2. Nếu $I \ne \emptyset$ và $J$ không đếm được, thì $\operatorname{Fn}(I, J)$ không có ccc.
:::

::: proof
*Phần 1.* Cho $(p_i)_{i \in K}$ là một họ các điều kiện với $K$ không đếm được. Ta chỉ ra rằng có hai điều kiện trong số đó, $p_i$ và $p_j$ với $i \ne j$, là tương thích. Các miền xác định $\operatorname{dom}(p_i)$ là các tập hữu hạn. Theo @lem:cnch-delta-system, có một tập không đếm được $K' \subseteq K$ sao cho các miền xác định với $i \in K'$ tạo thành một hệ Δ với một lõi $R$. Lõi này hữu hạn, vì nó là một phần của một tập hữu hạn. Vậy chỉ có đếm được hàm từ $R$ đến $J$. Với mỗi $i \in K'$, hàm $p_i \restriction R$ là một trong các hàm đó. Nếu mỗi hàm từ $R$ đến $J$ chỉ ứng với đếm được $i$, thì $K'$ đếm được. Vậy có $i \ne j$ trong $K'$ với $p_i \restriction R = p_j \restriction R$. Các hàm $p_i$ và $p_j$ chỉ có chung các vị trí trong $R$, và tại đó chúng trùng nhau. Do đó $p_i \cup p_j$ là một điều kiện mở rộng cả hai. Vậy không có tập không đếm được nào các điều kiện là một phản xích.

*Phần 2.* Lấy $x \in I$. Các điều kiện $\{(x, j)\}$ với $j \in J$ đôi một không tương thích, và có không đếm được điều kiện như vậy.
:::

Số hàng của bảng không quan trọng. Poset $\operatorname{Fn}(\omega_2 \times \omega, 2)$ có $\aleph_2$ điều kiện, và mỗi phản xích trong poset này là đếm được.

*Trong mô hình.* Mệnh đề trên là một định lý của ZFC, nên nó đúng trong $M$. Cho $I, J \in M$. Mỗi tập con hữu hạn của $I \times J$ thuộc $M$, nên $\operatorname{Fn}(I, J)$ là cùng một tập trong $M$ và bên ngoài $M$. Do đó, nếu $J$ đếm được trong $M$, thì $\operatorname{Fn}(I, J)$ có ccc trong $M$.

::: remark rem:cnch-pairwise-compatible (Thêm một chút nữa)
Chứng minh của phần 1 cho nhiều hơn hai điều kiện tương thích. Một trong đếm được hàm $R \to J$ ứng với không đếm được $i \in K'$, và các điều kiện $p_i$ với những $i$ này là *đôi một* tương thích. Vậy với $J$ đếm được, mỗi họ không đếm được các điều kiện của $\operatorname{Fn}(I, J)$ có một họ con không đếm được mà trong đó hai phần tử bất kỳ là tương thích. Mục 7.6 sẽ trở lại tính chất này.
:::

::: check chk:cnch-delta-system
1. Tìm một hệ Δ có ba tập trong số các tập $\{1, 2, 3\}, \{1, 2, 4\}, \{1, 3, 4\}, \{1, 5, 6\}, \{2, 3, 7\}, \{1, 7, 8\}$.
2. Với $\alpha < \omega_1$, đặt $B_\alpha = \{\alpha, \alpha + \omega\}$. Tìm một hệ Δ không đếm được trong họ này. Lõi của nó là gì?
3. Chứng minh của @prop:cnch-ccc dùng việc $J$ đếm được ở đâu?
4. Poset $\operatorname{Fn}(\omega_1, \omega)$ có ccc không? Còn $\operatorname{Fn}(3, \omega_1)$ thì sao?
:::
