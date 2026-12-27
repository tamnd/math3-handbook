---
title: "Lời giải của bài toán Levi"
source: content/N15-several-complex-variables/06-levi-problem/03-lvpb-theorem.md
source_hash: "573ec587"
translator: agent
reviewed_by: ""
---

Bây giờ ta đã có mọi phần cần thiết, và định lý được suy ra trong vài dòng. Ba điều kiện nói về những đối tượng khác nhau. Điều kiện thứ nhất nói về sự thác triển của các hàm, điều kiện thứ hai về các tập compact và bao của chúng, và điều kiện thứ ba về các hàm thực.

::: theorem thm:lvpb-levi (Lời giải của bài toán Levi) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở. Các phát biểu sau tương đương.

1. Tập $\Omega$ là một miền chỉnh hình.
2. Tập $\Omega$ lồi chỉnh hình.
3. Tập $\Omega$ giả lồi.

Bây giờ cho $\Omega \subsetneq \mathbb{C}^n$ là tập mở, bị chặn hoặc không, có biên thuộc lớp $C^2$. Khi đó các phát biểu này còn tương đương với điều kiện Levi: với mỗi $p \in \partial\Omega$ và một (do đó với mỗi) hàm xác định $\rho$ của biên ở gần $p$, bất đẳng thức @eq:plsh-levi-condition đúng.
:::

::: proof
*Các phát biểu (1) và (2)* tương đương theo @thm:dhol-cartan-thullen.

*Từ (1) suy ra (3)* theo @thm:plsh-holomorphy.

*Từ (3) suy ra (2).* Cho $\Omega$ là miền giả lồi và $K \subset \Omega$ là tập compact. Theo @cor:lvpb-hulls, $\hat K_\Omega = \hat K_\Omega^{\mathrm{psh}}$, và bao này compact theo @cor:plsh-hull. Vậy $\Omega$ lồi chỉnh hình theo @def:dhol-hull.

*Điều kiện Levi* tương đương với (3) theo @thm:plsh-levi.
:::

Ba phát biểu này đúng với $\mathbb{C}^n$ và với tập rỗng. Tập $\Omega$ không nhất thiết liên thông. Theo phần 1 của @prop:plsh-operations, tập này có ba tính chất trên khi và chỉ khi mỗi thành phần của nó có ba tính chất đó.

Trong @fig:lvpb-implications ở đầu chương này, bây giờ ta có thể theo từng bước. Các mũi tên ở phía trên lấy từ Chương 3 và dựa trên chuỗi lũy thừa. Mũi tên đi xuống ô giả lồi dùng nguyên lý cực đại. Mũi tên đậm đi lên là mũi tên khó, và đó là mũi tên duy nhất đòi hỏi ta phải tạo ra các hàm chỉnh hình từ dữ kiện thực.

## Định lý cho ta điều gì

Phát biểu (3) dễ kiểm tra, còn phát biểu (1) chứa nhiều thông tin. Theo phát biểu (5) của @thm:dhol-cartan-thullen, có một hàm $f \in \mathcal{O}(\Omega)$ mà miền tồn tại là $\Omega$. Vậy có một hàm chung dừng lại ở toàn bộ biên. Theo phát biểu (4), với mỗi dãy đi đến biên có một hàm không bị chặn trên dãy đó. Tất cả những điều này được suy ra từ các bất đẳng thức cho đạo hàm cấp hai.

::: example ex:lvpb-hartogs (Một miền không có công thức cho hàm)
Cho $v(z) = \lvert z \rvert + \lvert z - 1 \rvert$ và
$$ \Omega = \bigl\{ (z, w) \in \mathbb{C}^2 : \lvert w \rvert < e^{-\lvert z \rvert - \lvert z - 1 \rvert} \bigr\} . $$ {#eq:lvpb-hartogs}
Hàm $v$ điều hòa dưới trên $\mathbb{C}$, nên $\Omega$ giả lồi theo @prop:plsh-hartogs-domain. Theo định lý, tập này là một miền chỉnh hình. Các tiêu chuẩn của Chương 3 không cho ta ngay điều đó. Tập $\Omega$ không là miền Reinhardt, vì $v(1) = 1$ và $v(-1) = 3$. Tập này không lồi: nó chứa các điểm ở gần $(0, e^{-1})$ và ở gần $(3, e^{-5})$, nhưng tại $z = \frac32$ trung điểm có $\lvert w \rvert \approx 0.187$, còn $e^{-2} \approx 0.135$.

Bây giờ thay $v$ bằng $-v$. Hàm này không điều hòa dưới, vì trung bình của hàm trên đường tròn đơn vị nhỏ hơn giá trị $-1$ của hàm tại 0. Vậy miền $\lvert w \rvert < e^{v(z)}$ không giả lồi. Theo định lý, có $V$ và $W$ như trong @def:dhol-domain sao cho mọi hàm chỉnh hình đều thác triển được.
:::

::: example ex:lvpb-weak (Các điểm biên giả lồi yếu)
Ellipsoid $E = \{ \lvert z \rvert^2 + \lvert w \rvert^4 < 1 \}$ của @ex:plsh-ellipsoid giả lồi, và các điểm giả lồi yếu của nó là $(e^{i\theta}, 0)$. Vậy có một hàm trong $\mathcal{O}(E)$ dừng lại ở đó. Ở đây ta có thể viết ra một hàm như vậy. Trên $E$ ta có $\lvert z \rvert < 1$, nên $f(z, w) = 1/(1 - z e^{-i\theta})$ chỉnh hình, và hàm này không bị chặn ở gần $(e^{i\theta}, 0)$. Đường thẳng $z = e^{i\theta}$ chạm $\overline E$ chỉ tại điểm này.

Với miền $D$ của @eq:plsh-kohn-nirenberg, con đường này bị đóng lại. Không có hàm chỉnh hình $h$ nào ở gần điểm giả lồi yếu 0 có tập không điểm chỉ chạm $\overline D$ tại 0. Tuy vậy $D$ giả lồi, nên theo định lý, $D$ là một miền chỉnh hình, và có một hàm $f \in \mathcal{O}(D)$ dừng lại tại 0. Hàm này không có dạng $1/h$ với một hàm $h$ như vậy.
:::

Vậy ta đã đúng khi rời khỏi biên. Phương pháp địa phương của Mục 6.1 thất bại đối với $D$ tại 0, còn @lem:lvpb-separate thậm chí không nhắc đến các điểm biên.

::: check chk:lvpb-theorem
1. Với $n = 1$, ba phát biểu đúng với mỗi tập mở $\Omega \subseteq \mathbb{C}$. Hàm nào chỉ ra trực tiếp phát biểu (1)?
2. Tập $\{ (z, w) : \lvert w \rvert < 1 + \lvert z \rvert^2 \}$ có là miền chỉnh hình không? Dùng @prop:plsh-hartogs-domain.
3. Cho $\Omega \subset \mathbb{C}^2$ thỏa mãn điều kiện Levi, với dấu bất đẳng thức ngặt tại một điểm biên $p$. Khẳng định nào về một lân cận của $p$ suy ra từ Mục 4.7, và khẳng định nào về toàn bộ $\Omega$ suy ra từ mục này?
:::
