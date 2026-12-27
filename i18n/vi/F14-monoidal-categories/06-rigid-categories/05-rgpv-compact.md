---
title: Phạm trù đóng compact
source: content/F14-monoidal-categories/06-rigid-categories/05-rgpv-compact.md
source_hash: "9c0af8a4"
translator: agent
reviewed_by: ""
---

Đối với các không gian vectơ, việc đổi chỗ hai nhân tử biến một vật đối ngẫu trái thành một vật đối ngẫu phải. Nói chung, một phép bện làm được gì?

## Đối ngẫu và một phép bện

::: proposition prop:rgpv-braided-duals (Trong một phạm trù bện, một vật đối ngẫu là đủ)
Cho $X$ là một vật có vật đối ngẫu trái $X^*$ trong một phạm trù monoidal bện. Khi đó $X^*$ cũng là một vật đối ngẫu phải của $X$, với
$$ \operatorname{ev}'_X = \operatorname{ev}_X \circ \sigma_{X, X^*} \colon X \otimes X^* \to I , \qquad \operatorname{coev}'_X = \sigma_{X^*, X}^{-1} \circ \operatorname{coev}_X \colon I \to X^* \otimes X . $$ {#eq:rgpv-braided-duals}
:::

::: proof
Viết $c = \operatorname{coev}'_X$. Ta phải chứng minh $(\operatorname{ev}'_X \otimes 1_X) \circ (1_X \otimes c) = 1_X$. Một sợi có thể đi qua chỗ quay $c$ và đi qua chỗ quay $\operatorname{ev}_X$, theo tính tự nhiên của $\sigma$ và @prop:brcr-unit. Kết hợp với các lục giác, điều này nói rằng
$$ (1_{X^*} \otimes \sigma_{X, X}) \circ (\sigma_{X, X^*} \otimes 1_X) \circ (1_X \otimes c) = c \otimes 1_X , $$
$$ (1_X \otimes \operatorname{ev}_X) \circ (\sigma_{X^*, X} \otimes 1_X) \circ (1_{X^*} \otimes \sigma_{X, X}) = \operatorname{ev}_X \otimes 1_X . $$
Ta giải đẳng thức thứ nhất theo $(\sigma_{X, X^*} \otimes 1_X)(1_X \otimes c)$ rồi dùng đẳng thức thứ hai:
$$ (\operatorname{ev}'_X \otimes 1_X) (1_X \otimes c) = (\operatorname{ev}_X \otimes 1_X) (1_{X^*} \otimes \sigma_{X, X}^{-1}) (c \otimes 1_X) = (1_X \otimes \operatorname{ev}_X) (\sigma_{X^*, X} c \otimes 1_X) . $$
Vì $\sigma_{X^*, X} \circ c = \operatorname{coev}_X$, vế cuối là $1_X$ theo @eq:rgpv-zigzag. Đối với đẳng thức còn lại, ta cho một sợi của $X^*$ đi qua hai chỗ quay. Tương tự như trên, ta được
$$ (1_{X^*} \otimes \operatorname{ev}'_X) (c \otimes 1_{X^*}) = (1_{X^*} \otimes \operatorname{ev}_X) (\sigma_{X^*, X^*}^{-1} \otimes 1_X) (1_{X^*} \otimes c) = (\operatorname{ev}_X \otimes 1_{X^*}) (1_{X^*} \otimes \sigma_{X^*, X} c) = 1_{X^*} . $$
:::

Vậy một phạm trù bện trong đó mỗi vật có một vật đối ngẫu trái là phạm trù cứng. Các cấu xạ $\operatorname{ev}'_X$ và $\operatorname{coev}'_X$ phụ thuộc vào phép bện. Nói chung, phép bện $\bar\sigma_{A, B} = \sigma_{B, A}^{-1}$ của @exr:brcr-inverse-braiding cho các cấu xạ khác. Đối với một phép đối xứng, hai lựa chọn này trùng nhau.

::: definition def:rgpv-compact (Phạm trù đóng compact)
Một **phạm trù đóng compact** là một phạm trù monoidal đối xứng trong đó mỗi vật có một vật đối ngẫu trái.
:::

Theo mệnh đề trên, một phạm trù đóng compact là phạm trù cứng, và $\operatorname{ev}'_X = \operatorname{ev}_X \circ \sigma_{X, X^*}$, $\operatorname{coev}'_X = \sigma_{X, X^*} \circ \operatorname{coev}_X$. Các ví dụ là các vật hữu hạn chiều của $\mathsf{Vect}_K$ và của $\mathsf{sVect}_K$, các môđun xạ ảnh hữu hạn sinh trên một vành giao hoán, $\operatorname{Rep}_K(G)$ và $\mathsf{Rel}$.

## Viễn tải lượng tử

Một qubit là một vectơ đơn vị trong $H = \mathbb{C}^2$. Alice có một qubit $v$ mà cô không biết. Cô có thể trao nó cho Bob không, nếu cô chỉ gửi được cho anh hai bit thông thường? Cô làm được nếu hai người có chung một cặp hạt ở trạng thái $\frac{1}{\sqrt{2}} (e_1 \otimes e_1 + e_2 \otimes e_2)$. Sai khác một nhân tử, vectơ này là một phép đối lấy giá trị.

Ta cần một quy tắc của cơ học lượng tử. Cho $b_1, \dots, b_m$ là một cơ sở trực chuẩn của một không gian $E$, và cho vectơ đơn vị $s = \sum_k b_k \otimes s_k \in E \otimes H$ là trạng thái của hai hệ. Một phép đo hệ thứ nhất trong cơ sở này cho kết quả $k$ với xác suất $\lVert s_k \rVert^2$, và khi đó hệ thứ hai có trạng thái $s_k / \lVert s_k \rVert$. Các tích trong là tuyến tính theo biến thứ hai, và $U^\dagger$ là ánh xạ liên hợp của $U$.

::: proposition prop:rgpv-teleportation (Viễn tải lượng tử)
Cho $H$ là một không gian phức có số chiều $d$ với một tích trong và một cơ sở trực chuẩn $e_1, \dots, e_d$, và đặt $\Omega = \sum_j e_j \otimes e_j \in H \otimes H$.

1. Với một ánh xạ tuyến tính $U \colon H \to H$, xét $\varepsilon_U \colon H \otimes H \to \mathbb{C}$, $\varepsilon_U(x) = \langle (U \otimes 1) \Omega, x \rangle$. Khi đó
$$ (\varepsilon_U \otimes 1_H)(v \otimes \Omega) = U^\dagger v \qquad (v \in H) . $$ {#eq:rgpv-teleportation}
2. Cho $U_1, \dots, U_{d^2}$ là các ánh xạ unita với $\operatorname{Tr}(U_k^\dagger U_l) = 0$ khi $k \neq l$. Khi đó các vectơ $b_k = \frac{1}{\sqrt{d}} (U_k \otimes 1) \Omega$ lập thành một cơ sở trực chuẩn của $H \otimes H$. Giả sử $\lVert v \rVert = 1$, và đo hai nhân tử đầu của trạng thái $v \otimes \frac{1}{\sqrt{d}} \Omega$ trong cơ sở $b_k$. Mỗi kết quả $k$ có xác suất $\frac{1}{d^2}$. Nếu kết quả là $k$ và ta áp dụng $U_k$ vào nhân tử thứ ba thì trạng thái của nhân tử này là $v$.
:::

::: proof
*Phần 1.* Với mỗi $j$, ta có $\varepsilon_U(v \otimes e_j) = \sum_i \langle U e_i, v \rangle \langle e_i, e_j \rangle = \langle U e_j, v \rangle = \langle e_j, U^\dagger v \rangle$. Vậy vế trái là $\sum_j \langle e_j, U^\dagger v \rangle \, e_j = U^\dagger v$.

*Phần 2.* Ta có $\langle b_k, b_l \rangle = \frac{1}{d} \sum_i \langle U_k e_i, U_l e_i \rangle = \frac{1}{d} \operatorname{Tr}(U_k^\dagger U_l)$. Giá trị này là $0$ khi $k \neq l$ và là $1$ khi $k = l$. Vậy $d^2$ vectơ $b_k$ lập thành một cơ sở trực chuẩn. Theo phần 1, ta có
$$ v \otimes \tfrac{1}{\sqrt{d}} \Omega = \sum_k b_k \otimes s_k , \qquad s_k = \tfrac{1}{\sqrt{d}} \cdot \tfrac{1}{\sqrt{d}} \, (\varepsilon_{U_k} \otimes 1)(v \otimes \Omega) = \tfrac{1}{d} \, U_k^\dagger v . $$
Vì $U_k^\dagger$ là unita nên $\lVert s_k \rVert^2 = \frac{1}{d^2}$. Trạng thái sau kết quả $k$ là $U_k^\dagger v$, và $U_k U_k^\dagger v = v$.
:::

Với $U = 1$, đẳng thức @eq:rgpv-teleportation là một đẳng thức zigzag: $H$ là vật đối ngẫu phải của chính nó, với $\varepsilon_1$ và $1 \mapsto \Omega$. Hộp $U$ trên sợi uốn cong trở thành $U^\dagger$ khi ta kéo thẳng sợi, và hộp $U$ của Bob triệt tiêu nó (@fig:rgpv-teleportation).

::: figure fig:rgpv-teleportation {fig=f14-rgpv-teleportation width=0.95}
Viễn tải lượng tử dưới dạng một sợi. Trạng thái $v$ của Alice đi từ trên xuống ở bên trái. Chỗ quay ở phía trên là cặp hạt chung, và chỗ quay ở phía dưới là phép đo của Alice với kết quả $k$. Phép đo này đóng góp hộp $U_k^\dagger$. Bob áp dụng hộp $U_k$ ở bên phải. Sợi được kéo thẳng, và hai hộp triệt tiêu nhau.
:::

::: example ex:rgpv-qubit (Một qubit)
Với $d = 2$, lấy bốn ma trận Pauli,
$$ U_1 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} , \quad U_2 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \quad U_3 = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} , \quad U_4 = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} . $$
Chúng là unita, và $\operatorname{Tr}(U_k^\dagger U_l) = 0$ khi $k \neq l$. Lấy $v = \frac{3}{5} e_1 + \frac{4}{5} e_2$. Bốn vectơ $s_k$ là
$$ \tfrac{1}{2} (\tfrac{3}{5} e_1 + \tfrac{4}{5} e_2) , \quad \tfrac{1}{2} (\tfrac{4}{5} e_1 + \tfrac{3}{5} e_2) , \quad \tfrac{i}{2} (- \tfrac{4}{5} e_1 + \tfrac{3}{5} e_2) , \quad \tfrac{1}{2} (\tfrac{3}{5} e_1 - \tfrac{4}{5} e_2) . $$
Mỗi vectơ có bình phương độ dài là $\frac{1}{4}$. Vậy kết quả $k$ không nói gì về $v$, và Bob cần hai bit của $k$ để chọn hộp của mình.
:::

## Phạm trù đóng compact tự do

Các sợi uốn cong và giao cắt cho các cấu xạ của mỗi phạm trù đóng compact. Những hình nào thì bằng nhau? Kelly và Laplaza đã mô tả phạm trù đóng compact được sinh tự do bởi một phạm trù $\mathcal{A}$ [@kellylaplaza1980]. Sai khác một tương đương, các vật của nó là các từ gồm các vật của $\mathcal{A}$ và các vật đối ngẫu hình thức của chúng. Một cấu xạ được cho bởi hai dữ kiện: một cách ghép các đầu của hai từ thành từng cặp, với một cấu xạ của $\mathcal{A}$ trên mỗi sợi, và một họ hữu hạn các vòng khép kín. Một vòng mang một tự đồng cấu của $\mathcal{A}$, và $g f$ và $f g$ cho cùng một vòng. Vậy hai hình có giá trị bằng nhau trong mọi phạm trù đóng compact khi và chỉ khi chúng nối cùng những đầu ấy với cùng những nhãn ấy và có cùng các vòng. Chứng minh có trong bài báo đó.

::: check chk:rgpv-compact
1. Bước nào trong chứng minh của @prop:rgpv-teleportation không còn đúng cho một không gian $H$ vô hạn chiều?
2. Cho $K$ là một trường. Mỗi vật của $\mathsf{sVect}_K$ có đối ngẫu hay không? Vật đối ngẫu của một đường thẳng lẻ là vật nào?
3. Trong phạm trù đóng compact tự do trên một vật chỉ có cấu xạ đồng nhất của nó, các cấu xạ $I \to I$ là gì?
:::
