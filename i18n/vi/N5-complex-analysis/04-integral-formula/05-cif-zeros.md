---
title: Không điểm và định lý đồng nhất
source: content/N5-complex-analysis/04-integral-formula/05-cif-zeros.md
source_hash: "2b7520b1"
translator: agent
reviewed_by: ""
---

Một đa thức bậc $n$ có không quá $n$ nghiệm, nên một đa thức triệt tiêu tại vô hạn điểm là $0$. Các hàm chỉnh hình trên một miền tuân theo một dạng của quy tắc này: các không điểm của chúng không thể dồn tụ bên trong miền trừ khi hàm bằng $0$. Vậy một hàm chỉnh hình trên một miền được xác định bởi các giá trị của nó trên bất kỳ tập nào có một điểm giới hạn trong miền.

## Cấp của một không điểm

Cho $f$ chỉnh hình gần $a$ với $f(a) = 0$. Theo @thm:cif-analytic, $f(z) = \sum_n a_n (z - a)^n$ trên một đĩa tâm $a$. Hoặc mọi hệ số đều bằng không, và $f = 0$ trên đĩa, hoặc có một hệ số khác không đầu tiên.

::: definition def:cif-order-of-zero (Cấp của không điểm)
Cho $f$ chỉnh hình trên một tập mở $U$, cho $a \in U$, và giả sử $f$ không đồng nhất bằng $0$ trên bất kỳ đĩa nào tâm $a$. **Cấp của không điểm** của $f$ tại $a$ là số $m \ge 0$ nhỏ nhất với $f^{(m)}(a) \neq 0$. Một không điểm cấp $1$ là một không điểm đơn. Ta nói $f$ có một không điểm cấp $m$ tại $a$ khi $m \ge 1$.
:::

::: lean def:cif-order-of-zero
:::

::: proposition prop:cif-factor (Tách một không điểm)
Cho $f$ chỉnh hình trên $U$ với một không điểm cấp $m$ tại $a$. Khi đó $f(z) = (z - a)^m g(z)$ với $g$ chỉnh hình trên $U$ và $g(a) \neq 0$. Có một đĩa $D(a, r)$ trên đó $f$ không có không điểm nào ngoài $a$.
:::

::: proof
Gần $a$, $f(z) = \sum_{n \ge m} a_n (z - a)^n = (z - a)^m \sum_{k \ge 0} a_{m + k} (z - a)^k$ với $a_m \neq 0$. Đặt $g(z) = f(z)/(z - a)^m$ với $z \neq a$ và $g(a) = a_m$. Khi đó $g$ chỉnh hình trên $U \setminus \{a\}$, và gần $a$ nó là chuỗi lũy thừa $\sum_k a_{m + k} (z - a)^k$, nên nó cũng chỉnh hình tại $a$. Vì $g$ liên tục với $g(a) \neq 0$, nó không có không điểm trên một đĩa $D(a, r)$ nào đó, và ở đó $f(z) = 0$ chỉ tại $z = a$.
:::

::: lean prop:cif-factor
:::

Chẳng hạn, $\sin z$ có một không điểm đơn tại $0$, vì $\sin' 0 = 1$, và $1 - \cos z = z^2/2 - z^4/24 + \dots$ có một không điểm cấp $2$. Hàm $z^3 \sin z$ có một không điểm cấp $4$ tại $0$, vì cấp cộng lại khi nhân.

## Không điểm cô lập

Sự kiện địa phương của @prop:cif-factor trở thành một sự kiện toàn cục trên một miền.

::: proposition prop:cif-zeros-isolated (Không điểm là cô lập)
Cho $U$ là một miền và $f$ chỉnh hình trên $U$, không đồng nhất bằng $0$. Khi đó mỗi không điểm của $f$ có cấp hữu hạn, và tập các không điểm của $f$ không có điểm giới hạn trong $U$.
:::

::: proof
Cho $A$ là tập các điểm $a \in U$ với $f^{(n)}(a) = 0$ với mọi $n \ge 0$. Nếu $a \in A$, chuỗi Taylor của $f$ quanh $a$ bằng $0$, nên $f = 0$ trên một đĩa tâm $a$, và đĩa đó nằm trong $A$. Vậy $A$ mở. Nếu $a_k \in A$ và $a_k \to a \in U$, thì $f^{(n)}(a) = \lim f^{(n)}(a_k) = 0$ với mỗi $n$, vì $f^{(n)}$ liên tục. Vậy $A$ đóng trong $U$. Một miền là liên thông (@def:mcon-connected), nên $A$ hoặc rỗng hoặc bằng toàn bộ $U$. Nó không phải toàn bộ $U$, vì $f$ không đồng nhất bằng $0$. Vậy $A$ rỗng, và mỗi không điểm có cấp hữu hạn.

Nếu $c \in U$ là một điểm giới hạn của các không điểm, thì $f(c) = 0$ theo tính liên tục, và $c$ sẽ là một không điểm cấp hữu hạn. Theo @prop:cif-factor, có một đĩa tâm $c$ không chứa không điểm nào khác, mâu thuẫn.
:::

::: lean prop:cif-zeros-isolated
:::

Vậy trong mỗi tập compact $K \subseteq U$, một hàm chỉnh hình khác không trên một miền chỉ có hữu hạn không điểm: vô hạn không điểm sẽ có một điểm giới hạn trong $K$ theo @thm:cpt-sequential-equivalence. Tập mọi không điểm là đếm được, vì $U$ là hợp đếm được của các tập compact.

## Định lý đồng nhất

::: theorem thm:cif-identity (Định lý đồng nhất)
Cho $U$ là một miền, và cho $f$ và $g$ chỉnh hình trên $U$. Nếu $f = g$ trên một tập $E \subseteq U$ có một điểm giới hạn trong $U$, thì $f = g$ trên toàn bộ $U$.
:::

::: proof
Các không điểm của $f - g$ chứa $E$, nên chúng có một điểm giới hạn trong $U$. Theo @prop:cif-zeros-isolated, $f - g$ đồng nhất bằng $0$.
:::

::: lean thm:cif-identity
:::

Đây là **định lý đồng nhất**. Một hàm chỉnh hình trên một miền được xác định bởi các giá trị của nó trên một đoạn thẳng, trên một đĩa nhỏ, hoặc trên một dãy hội tụ gồm các điểm phân biệt có giới hạn nằm trong miền. Đặc biệt mỗi hàm trên $\mathbb{R}$ có nhiều nhất một mở rộng chỉnh hình lên một miền chứa $\mathbb{R}$, nên $e^z$, $\sin z$ và $\cos z$ của Chương 2 là các mở rộng duy nhất có thể của các hàm thực.

::: example ex:cif-permanence (Các đồng nhất thức được bảo toàn)
Đồng nhất thức $\sin^2 x + \cos^2 x = 1$ đúng với $x$ thực. Hàm nguyên $\sin^2 z + \cos^2 z - 1$ triệt tiêu trên $\mathbb{R}$, tập này có các điểm giới hạn trong $\mathbb{C}$, nên hàm triệt tiêu trên $\mathbb{C}$. Qua hai bước, cùng lập luận đó chuyển công thức cộng $\sin(x + y) = \sin x \cos y + \cos x \sin y$ của N1 sang trường hợp phức. Trước hết cố định một $y$ thực, và so sánh hai vế như các hàm nguyên theo $x$. Sau đó cố định một $x$ phức, và so sánh hai vế như các hàm theo $y$. Mỗi đồng nhất thức giữa các hàm chỉnh hình đúng trên một khoảng thực thì đúng trên toàn miền.
:::

Điểm giới hạn phải nằm trong $U$. @fig:cif-zeros vẽ các không điểm của $\sin(1/z)$ trên $\mathbb{C} \setminus \{0\}$. Chúng là các điểm $1/(k\pi)$ với các số nguyên $k$ khác không, và chúng có điểm giới hạn $0$, điểm này không thuộc miền. Hàm không bằng $0$, và định lý đồng nhất không bị vi phạm.

::: figure fig:cif-zeros {fig=n5-cif-zeros width=1}
(a) Các không điểm $1/(k\pi)$ của $\sin(1/z)$ với $1 \le |k| \le 12$, dồn về điểm $0$, được vẽ thành một lỗ. (b) Đồ thị của $\sin(1/x)$ với $0.03 \le x \le 0.4$, cắt $0$ ngày càng nhanh khi $x$ giảm về $0$.
:::

::: pitfall
Định lý đồng nhất cần một miền xác định liên thông. Trên $U = \mathbb{D} \cup D(3, 1)$, hàm bằng $0$ trên $\mathbb{D}$ và bằng $1$ trên $D(3, 1)$ là chỉnh hình, và nó trùng với hàm $0$ trên toàn bộ $\mathbb{D}$. Định lý cũng sai với các hàm giải tích thực trên các tập mở của $\mathbb{R}^2$ không chỉnh hình: $xy$ triệt tiêu trên cả hai trục nhưng không bằng $0$.
:::

::: check chk:cif-zeros
1. Tìm cấp của không điểm tại $0$ của $z^2 (e^z - 1)$, của $\sin z - z$ và của $\cos(z^2) - 1$.
2. Có hàm chỉnh hình $f$ nào trên $\mathbb{D}$ với $f(1/n) = (-1)^n / n$ với mọi $n \ge 2$ không?
3. Cho $f$ là hàm nguyên với $f(x) = x^3$ với $x \in [0, 1]$. Tìm $f(i)$.
:::
