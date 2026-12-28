---
title: "Hàm và tập các tập con"
source: content/F10-topos-theory/01-presheaf-categories/06-pshf-exponentials.md
source_hash: "f502a840"
translator: agent
reviewed_by: ""
---

Trong lý thuyết tập hợp, các hàm từ $P$ vào $Q$ tạo thành một tập $Q^P$, và các tập con của $X$ tạo thành một tập $PX$. Các tập biến thiên có cả hai. Như với $\Omega$, các giá trị tại một giai đoạn do bổ đề Yoneda quyết định, và chúng chứa nhiều hơn ta có thể đoán.

## Vật lũy thừa

F6 chứng minh rằng $\mathsf{PSh}(\mathcal{C})$ là một phạm trù đóng Descartes (@thm:mcc-presheaf-ccc). Vật lũy thừa có giá trị
$$ Q^P(c) = \operatorname{Nat}(\mathsf{y}(c) \times P, Q) $$
tại giai đoạn $c$. Với $f \colon d \to c$, phép hạn chế là $\theta \cdot f = \theta \, (\mathsf{y}(f) \times 1_P)$, và phép lấy giá trị là $\operatorname{ev}_c(\theta, x) = \theta_c(1_c, x)$. Không có lựa chọn nào khác. Nếu $Q^P$ tồn tại, thì bổ đề Yoneda và phép liên hợp cho
$$ Q^P(c) \cong \operatorname{Hom}(\mathsf{y}(c), Q^P) \cong \operatorname{Hom}(\mathsf{y}(c) \times P, Q) . $$

Vậy một phần tử $\theta$ của $Q^P$ tại giai đoạn $c$ không chỉ là một hàm $P(c) \to Q(c)$. Với mỗi mũi tên $f \colon d \to c$, nó cho một hàm $x \mapsto \theta_d(f, x)$ từ $P(d)$ vào $Q(d)$. Các hàm này giao hoán với phép hạn chế: $\theta_d(f, x) \cdot g = \theta_e(fg, x \cdot g)$. Một phần tử tại giai đoạn $c$ là một hàm tại $c$ cùng với tương lai của nó tại mọi giai đoạn sau $c$.

::: example ex:pshf-exp-chain (Các hàm trên xích có hai phần tử)
Cho $\mathcal{C} = [2]$, với $f \colon 0 \to 1$. Giai đoạn $1$ là ngày đầu tiên. Ở đây $\mathsf{y}(1)$ là tiền bó cuối, nên $Q^P(1) = \operatorname{Nat}(P, Q)$: một hàm tại ngày đầu tiên là cả một ánh xạ giữa các tiền bó. Tiền bó $\mathsf{y}(0)$ có một phần tử tại giai đoạn $0$ và không có phần tử nào tại $1$. Vậy $Q^P(0)$ là tập mọi hàm $P(0) \to Q(0)$. Chẳng hạn, cho $P(1) = \{p, p'\}$ và $P(0) = \{p_0\}$, với $Q = P$. Một phần tử của $Q^P(1)$ phải đưa $p_0$ tới $p_0$, và nó có thể đưa $p$ và $p'$ tới bất cứ đâu. Vậy $P^P$ có bốn phần tử tại ngày đầu tiên và một phần tử tại ngày thứ hai.
:::

Các phần tử toàn cục của $Q^P$ là các ánh xạ $1 \to Q^P$, và chúng tương ứng với các ánh xạ $1 \times P \to Q$. Vậy chúng là các ánh xạ giữa các tiền bó $P \to Q$. Các phần tử khác của $Q^P$ chỉ là các hàm bộ phận: chúng là các hàm kể từ một giai đoạn nào đó trở đi.

::: example ex:pshf-exp-graph (Vật lũy thừa của một cạnh với chính nó)
Cho $A = \mathsf{y}(E)$ là đồ thị có một cạnh $e$ từ đỉnh $0 = s$ tới đỉnh $1 = t$. Một đỉnh của $A^A$ là một ánh xạ $\mathsf{y}(V) \times A \to A$. Đồ thị $\mathsf{y}(V) \times A$ có hai đỉnh của $A$ và không có cạnh nào. Vậy các đỉnh của $A^A$ là bốn hàm $\{0, 1\} \to \{0, 1\}$: hai hàm hằng $c_0$ và $c_1$, hàm đồng nhất $\mathrm{id}$, và phép đổi chỗ $w$.

Một cạnh của $A^A$ là một ánh xạ $\theta \colon \mathsf{y}(E) \times A \to A$. Đồ thị $\mathsf{y}(E) \times A = A \times A$ có bốn đỉnh $(i, j)$ và một cạnh $(e, e)$ từ $(0, 0)$ tới $(1, 1)$. Vậy $\theta(0, 0) = 0$ và $\theta(1, 1) = 1$, còn các giá trị $\theta(0, 1)$ và $\theta(1, 0)$ thì tự do. Điều này cho bốn cạnh. Nguồn của $\theta$ là $\theta \cdot s$, tức hàm $j \mapsto \theta(0, j)$, và đích của nó là $j \mapsto \theta(1, j)$. Bốn cạnh ấy là
$$ c_0 \to \mathrm{id} , \qquad c_0 \to c_1 , \qquad \mathrm{id} \to \mathrm{id} , \qquad \mathrm{id} \to c_1 . $$
Đồ thị $A^A$ được vẽ trong @fig:pshf-exponential.
:::

::: figure fig:pshf-exponential {fig=f10-pshf-exponential width=0.7}
Vật lũy thừa $A^A$ với $A$ là đồ thị có một cạnh. Bốn đỉnh của nó là các hàm trên hai đỉnh của $A$. Bốn cạnh của nó là các cách mở rộng những hàm ấy dọc theo cạnh. Phép đổi chỗ $w$ không có cạnh nào: nó không kéo dài được dọc theo cạnh của $A$. Chương trình tính $A^A$ từ định nghĩa và kiểm tra rằng nó có đúng một khuyên.
:::

Khuyên duy nhất $\mathrm{id} \to \mathrm{id}$ là phần tử toàn cục duy nhất của $A^A$. Nó là ánh xạ đồ thị duy nhất $A \to A$, tức ánh xạ đồng nhất. Đỉnh $w$ là một hàm trên các đỉnh của $A$ mà không ánh xạ đồ thị nào mở rộng. Vậy $A^A$ chứa các ứng viên cho ánh xạ, và các cạnh của nó ghi lại những ứng viên nào đi cùng nhau.

## Vật tập lũy thừa

Hãy lấy $Q = \Omega$. Một ánh xạ $\mathsf{y}(c) \times X \to \Omega$ là một tiền bó con của $\mathsf{y}(c) \times X$, theo @thm:pshf-classifier. Vậy tiền bó $PX = \Omega^X$ có giá trị
$$ PX(c) \cong \operatorname{Sub}(\mathsf{y}(c) \times X) , $$
và phép hạn chế theo $f$ là phép kéo lùi theo $\mathsf{y}(f) \times 1_X$. Một phần tử của $PX$ tại giai đoạn $c$ là một tập con của $X$ biến thiên theo các giai đoạn sau $c$. *Quan hệ thuộc* $\in_X \subseteq PX \times X$ là tiền bó con được phân loại bởi $\operatorname{ev} \colon \Omega^X \times X \to \Omega$. Tại giai đoạn $c$ nó chứa các cặp $(R, x)$ với $(1_c, x) \in R(c)$.

::: proposition prop:pshf-power (Vật tập lũy thừa của các tiền bó) {lean="none: vật tập lũy thừa được dựng từ vật lũy thừa và bộ phân loại, và chương này không có liên kết với Lean"}
Cho $X$ và $P$ là các tiền bó trên $\mathcal{C}$. Với mỗi tiền bó con $R \subseteq P \times X$ có đúng một ánh xạ $\rho \colon P \to PX$ với
$$ R = (\rho \times 1_X)^{-1}(\in_X) . $$
Vậy $(PX, \in_X)$ là một **vật tập lũy thừa** của $X$: nó phân loại các quan hệ giữa mỗi tiền bó và $X$.
:::

::: proof
Theo @thm:pshf-classifier, ánh xạ $\chi \mapsto \chi^{-1}(\top)$ là một song ánh từ $\operatorname{Hom}(P \times X, \Omega)$ lên $\operatorname{Sub}(P \times X)$. Theo @def:mcc-cartesian-closed, ánh xạ $\rho \mapsto \operatorname{ev} (\rho \times 1_X)$ là một song ánh từ $\operatorname{Hom}(P, \Omega^X)$ lên $\operatorname{Hom}(P \times X, \Omega)$. Hợp thành của hai song ánh đưa $\rho$ tới
$$ \bigl(\operatorname{ev} (\rho \times 1_X)\bigr)^{-1}(\top) = (\rho \times 1_X)^{-1}\bigl(\operatorname{ev}^{-1}(\top)\bigr) = (\rho \times 1_X)^{-1}(\in_X) . $$
Bước đầu tiên đúng tại mỗi giai đoạn, vì nó đúng với nghịch ảnh của các tập hợp. Vậy mỗi $R$ là nghịch ảnh này với đúng một $\rho$.
:::

Với các tập hợp, $PX$ là tập các tập con của $X$, và $\in_X$ là quan hệ thuộc. Với các tiền bó, các phần tử toàn cục của $PX$ là các ánh xạ $1 \to PX$, nên theo mệnh đề trên chúng là các tiền bó con của $1 \times X \cong X$. Các phần tử khác là các tập con chỉ tồn tại kể từ một giai đoạn nào đó trở đi.

::: check chk:pshf-exponentials
1. Trong @ex:pshf-exp-chain, hãy tìm $P^P$ khi $P(1) = P(0) = \{p\}$, và khi $P(1) = \{p\}$ và $P(0) = \{p_0, p_0'\}$.
2. Với một nhóm $G$, hãy chỉ ra rằng $Q^P$ là tập mọi hàm $P \to Q$, với $(\theta \cdot g)(x) = \theta(x \cdot g^{-1}) \cdot g$.
3. Vì sao đỉnh $c_1$ của @ex:pshf-exp-graph không có cạnh nào đi ra khỏi nó?
:::
