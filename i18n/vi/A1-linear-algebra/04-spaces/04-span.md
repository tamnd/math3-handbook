---
title: Bao tuyến tính
source: content/A1-linear-algebra/04-spaces/04-span.md
source_hash: "3ddda2be"
translator: agent
reviewed_by: ""
---

Chương 1 định nghĩa bao tuyến tính của các vectơ trong $\mathbb{R}^n$ là tập các tổ hợp tuyến tính của chúng (@def:span), và chỉ ra rằng tập này đóng với phép cộng và phép nhân vô hướng (@prop:span-closed). Một tổ hợp tuyến tính chỉ cần tổng và bội, nên định nghĩa đó dùng được trong mọi không gian vectơ.

::: definition def:span-subspace (Bao tuyến tính trong một không gian vectơ)
Cho $\mathbf{w}_1, \dots, \mathbf{w}_k$ là các vectơ của một không gian vectơ $V$. Một tổ hợp tuyến tính của chúng là một vectơ $c_1\mathbf{w}_1 + \dots + c_k\mathbf{w}_k$ với các số thực $c_1, \dots, c_k$. Bao tuyến tính của chúng là tập mọi tổ hợp tuyến tính của chúng:
$$ \operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_k) = \{\, c_1\mathbf{w}_1 + \dots + c_k\mathbf{w}_k : c_1, \dots, c_k \in \mathbb{R} \,\}. $$
Bao tuyến tính của danh sách rỗng, ứng với $k = 0$, là $\{\mathbf{0}\}$.
:::

::: lean def:span-subspace
:::

Quy ước cho danh sách rỗng phù hợp với phần còn lại: một tổng không có số hạng nào bằng $\mathbf{0}$. Nếu $\operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_k) = S$, ta nói các vectơ đó sinh ra $S$, hay $S$ được sinh bởi chúng.

::: theorem thm:span-smallest (Bao tuyến tính là không gian con nhỏ nhất)
Cho $\mathbf{w}_1, \dots, \mathbf{w}_k$ là các vectơ của một không gian vectơ $V$. Khi đó $\operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_k)$ là một không gian con của $V$ chứa mọi $\mathbf{w}_i$. Mọi không gian con của $V$ chứa mọi $\mathbf{w}_i$ đều chứa toàn bộ bao tuyến tính đó.
:::

::: proof
Ký hiệu $W$ là bao tuyến tính. Nó chứa $\mathbf{0} = 0\mathbf{w}_1 + \dots + 0\mathbf{w}_k$, và chứa $\mathbf{w}_i$, là tổ hợp có $c_i = 1$ và $c_j = 0$ với mọi chỉ số còn lại. Tổng của hai tổ hợp là một tổ hợp,
$$ (c_1\mathbf{w}_1 + \dots + c_k\mathbf{w}_k) + (d_1\mathbf{w}_1 + \dots + d_k\mathbf{w}_k) = (c_1 + d_1)\mathbf{w}_1 + \dots + (c_k + d_k)\mathbf{w}_k , $$
theo các quy tắc 1, 2 và 8, và $a(c_1\mathbf{w}_1 + \dots + c_k\mathbf{w}_k) = (ac_1)\mathbf{w}_1 + \dots + (ac_k)\mathbf{w}_k$ theo các quy tắc 6 và 7. Vậy $W$ là một không gian con theo @thm:subspace-test. Nếu một không gian con $S$ chứa mọi $\mathbf{w}_i$ thì nó chứa mọi tổ hợp tuyến tính của chúng, như @sec:subspaces đã chỉ ra, nên $W \subseteq S$.
:::

Như vậy bao tuyến tính của một danh sách là không gian con nhỏ nhất chứa danh sách đó: nó là một không gian con, và nó nằm trong mọi không gian con chứa danh sách. Để mô tả một không gian con, thường chỉ cần nêu vài vectơ sinh ra nó.

Một danh sách có thể chứa nhiều vectơ hơn mức bao tuyến tính của nó cần. Nếu $\mathbf{w}$ là một tổ hợp tuyến tính của $\mathbf{w}_1, \dots, \mathbf{w}_k$ thì
$$ \operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_k, \mathbf{w}) = \operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_k). $$ {#eq:span-extra}
Bao tuyến tính ở vế phải nằm trong bao tuyến tính ở vế trái, vì ta có thể cho $\mathbf{w}$ hệ số 0. Ở chiều ngược lại, bao tuyến tính ở vế phải là một không gian con chứa mọi $\mathbf{w}_i$ và cả $\mathbf{w}$, nên theo @thm:span-smallest nó chứa bao tuyến tính ở vế trái. @fig:span-smallest vẽ trường hợp hai vectơ trong $\mathbb{R}^3$ và tổng của chúng.

::: figure fig:span-smallest {fig=a1-span-smallest width=0.75}
Bao tuyến tính của $\mathbf{v}_1$ và $\mathbf{v}_2$ trong $\mathbb{R}^3$ là mặt phẳng qua gốc tọa độ chứa cả hai vectơ. Tổng $\mathbf{w} = \mathbf{v}_1 + \mathbf{v}_2$ nằm trong mặt phẳng này, nên thêm $\mathbf{w}$ vào danh sách không làm bao tuyến tính lớn thêm.
:::

Chương 5 loại các vectơ thừa khỏi một danh sách một cách có hệ thống, và @eq:span-extra là lý do việc đó làm được.

## Bao tuyến tính của các đa thức

::: example ex:span-p2 (Hai danh sách sinh ra các đa thức bậc hai)
Các đa thức $1$, $x$ và $x^2$ sinh ra $\mathcal{P}_2$, vì mỗi $p$ thuộc $\mathcal{P}_2$ đều bằng $a_0 \cdot 1 + a_1 x + a_2 x^2$. Các đa thức $1$, $1 + x$ và $1 + x + x^2$ cũng sinh ra $\mathcal{P}_2$. Thật vậy, $x^2 = (1 + x + x^2) - (1 + x)$ và $x = (1 + x) - 1$ thuộc bao tuyến tính của chúng, và $1$ cũng vậy. Bao tuyến tính này là một không gian con chứa $1$, $x$ và $x^2$, nên theo @thm:span-smallest nó chứa toàn bộ $\mathcal{P}_2$. Chẳng hạn,
$$ 3 - 2x + 5x^2 = 5(1 + x + x^2) - 7(1 + x) + 5 \cdot 1 . $$
:::

Để biết một đa thức có thuộc một bao tuyến tính hay không, hãy so sánh các hệ số. Cách này đưa câu hỏi về một hệ phương trình tuyến tính, và phép khử trả lời được nó.

::: example ex:span-not (Một đa thức nằm ngoài bao tuyến tính)
$1 + x^2$ có thuộc bao tuyến tính của $1 + x$ và $x + x^2$ không? Một tổ hợp tuyến tính có dạng
$$ a(1 + x) + b(x + x^2) = a + (a + b)x + bx^2 . $$
Nó bằng $1 + x^2$ khi $a = 1$, $a + b = 0$ và $b = 1$. Phương trình thứ nhất và thứ ba cho $a + b = 2$, còn phương trình thứ hai đòi $0$. Hệ vô nghiệm, nên $1 + x^2$ không thuộc bao tuyến tính đó. Bao tuyến tính này là mặt phẳng trong $\mathcal{P}_2$ gồm các đa thức $a_0 + a_1x + a_2x^2$ có $a_1 = a_0 + a_2$.
:::

Không có danh sách hữu hạn nào sinh ra toàn bộ $\mathcal{P}$. Cho $p_1, \dots, p_k$ là các đa thức, và gọi $n$ là bậc lớn nhất trong các bậc của chúng. Mỗi tổ hợp tuyến tính của chúng có bậc không quá $n$, nên $x^{n+1}$ không thuộc bao tuyến tính của chúng. Ngược lại, $\mathcal{P}_n$ được sinh bởi $n + 1$ đa thức $1, x, \dots, x^n$, và $\mathbb{R}^n$ được sinh bởi $n$ vectơ $\mathbf{e}_1, \dots, \mathbf{e}_n$. Chương 5 phân loại các không gian vectơ theo sự khác biệt này.

Thư viện Lean của cuốn sách định nghĩa bao tuyến tính của một danh sách hữu hạn `w` là tập các tổ hợp `∑ i, c i • w i`, như trong văn bản. Thư viện chứng minh tập này chính là `Submodule.span` của Mathlib cho các vectơ đó, và chứng minh cả hai phần của @thm:span-smallest.

::: lean thm:span-smallest
:::

::: check chk:span
1. $(1, 2, 3)$ có thuộc bao tuyến tính của $(1, 0, 1)$ và $(0, 1, 1)$ trong $\mathbb{R}^3$ không?
2. $1 + x$ và $1 - x$ có sinh ra $\mathcal{P}_1$ không? Hãy viết $x$ thành tổ hợp của chúng.
3. Các ma trận $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$, $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ và $\begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$ sinh ra không gian con nào của $\mathbb{R}^{2 \times 2}$?
:::
