---
title: Không gian afin
source: content/G2-classical-geometry/05-affine-geometry/01-afg-spaces.md
source_hash: "3c433b82"
translator: agent
reviewed_by: ""
---

Trong [[vector-space|không gian vectơ]] $\mathbb{R}^2$, gốc tọa độ là đặc biệt: nó là vectơ không. Trong mặt phẳng của hình học, không điểm nào là đặc biệt. Bạn không thể cộng hai điểm, nhưng hiệu $Q - P$ là vectơ dời $P$ đến $Q$.

::: definition def:afg-affine-space (Không gian afin)
Cho $V$ là một không gian vectơ trên một trường $F$. Một **không gian afin** trên $V$ là một tập khác rỗng $\mathcal{A}$ cùng với một quy tắc cộng một vectơ vào một điểm: với mỗi điểm $P$ và mỗi $v \in V$, nó cho một điểm $P + v$. Quy tắc này phải thỏa ba điều kiện.

1. $P + 0 = P$ với mỗi điểm $P$.
2. $(P + u) + v = P + (u + v)$ với mỗi điểm $P$ và mọi $u, v \in V$.
3. Với hai điểm bất kỳ $P$ và $Q$, có đúng một $v \in V$ với $P + v = Q$. Ta viết $v = Q - P$.

Các phần tử của $\mathcal{A}$ là các điểm, không gian $V$ là phương của $\mathcal{A}$, và số chiều của $\mathcal{A}$ là $\dim V$.
:::

::: lean def:afg-affine-space
:::

Nhiều sách viết $\overrightarrow{PQ}$ thay cho $Q - P$.

::: example ex:afg-spaces (Ba không gian afin)
1. Mỗi không gian vectơ $V$ là một không gian afin trên chính nó, với $P + v$ là tổng trong $V$. Nói riêng, $F^n$ là một không gian afin trên $F^n$, và $Q - P$ là hiệu của hai vectơ.
2. Nếu tập $S$ các nghiệm của một hệ tuyến tính $Mx = b$ khác rỗng, thì nó là một không gian afin trên không gian null $N$ của $M$. Một nghiệm cộng một vectơ của $N$ là một nghiệm, và hai nghiệm sai khác nhau một vectơ của $N$.
3. Mặt phẳng $z = 1$ trong $\mathbb{R}^3$ là một không gian afin trên mặt phẳng $z = 0$.
:::

Với các điểm $P$, $Q$, $R$, điều kiện 2 cho
$$ (Q - P) + (R - Q) = R - P . $$
Đây là [hệ thức Chasles]{.idx}. Nó cho $P - Q = -(Q - P)$.

## Tổ hợp afin

Việc chọn một gốc $O$ biến $\mathcal{A}$ thành một bản sao của $V$, qua $P \mapsto P - O$. Một số tổng có trọng số của các điểm không phụ thuộc vào cách chọn này.

::: definition def:afg-affine-combination (Tổ hợp afin)
Cho $P_1, \dots, P_k$ là các điểm và $\lambda_1, \dots, \lambda_k \in F$ với $\lambda_1 + \dots + \lambda_k = 1$. **Tổ hợp afin** của các điểm với các trọng số này là điểm
$$ \lambda_1 P_1 + \dots + \lambda_k P_k = O + \lambda_1 (P_1 - O) + \dots + \lambda_k (P_k - O) , $$
với một điểm $O$ bất kỳ.
:::

::: lean def:afg-affine-combination
:::

::: proposition prop:afg-combination-origin (Tổ hợp afin không phụ thuộc vào gốc)
Nếu $\lambda_1 + \dots + \lambda_k = 1$, thì điểm $O + \sum_i \lambda_i (P_i - O)$ là như nhau với mọi cách chọn $O$. Nếu $\lambda_1 + \dots + \lambda_k = 0$, thì vectơ $\sum_i \lambda_i (P_i - O)$ là như nhau với mọi cách chọn $O$.
:::

::: proof
Cho $O'$ là một điểm thứ hai và $u = O - O'$. Theo hệ thức Chasles, $P_i - O' = (P_i - O) + u$. Vậy
$$ O' + \sum_i \lambda_i (P_i - O') = O' + \Bigl( \sum_i \lambda_i \Bigr) u + \sum_i \lambda_i (P_i - O) . $$
Nếu các trọng số có tổng bằng $1$, vế phải là $O' + u + \sum_i \lambda_i (P_i - O) = O + \sum_i \lambda_i (P_i - O)$. Nếu chúng có tổng bằng $0$, số hạng chứa $u$ bằng không, và phần vectơ là như nhau với $O$ và $O'$.
:::

::: lean prop:afg-combination-origin
:::

Vậy một tổng các điểm với các trọng số có tổng $0$ là một vectơ, chẳng hạn $Q - P$, và ta cũng viết nó là $\sum_i \lambda_i P_i$. Các tổng có trọng số khác cần một gốc.

Các tổ hợp afin $(1 - t) P + t Q = P + t (Q - P)$ của hai điểm $P \ne Q$ tạo thành đường thẳng $PQ$, như trong @fig:afg-combination (a). Giá trị $t = 1/2$ cho trung điểm. Tổ hợp afin $\tfrac13 P + \tfrac13 Q + \tfrac13 R$ của ba điểm là [trọng tâm]{.idx} của chúng.

::: figure fig:afg-combination {fig=g2-afg-combination}
Các tổ hợp afin. (a) Các điểm $(1 - t) P + t Q$ trên đường thẳng $PQ$. (b) Điểm $X = \tfrac12 P + \tfrac14 Q + \tfrac14 R$ có các trọng số dương và nằm trong tam giác, còn $Y = -\tfrac12 P + Q + \tfrac12 R$ nằm ngoài.
:::

## Tọa độ trọng tâm

Cho $\mathcal{A}$ có số chiều $n$, và cho $P_0, \dots, P_n$ là các điểm sao cho các vectơ $P_1 - P_0, \dots, P_n - P_0$ tạo thành một [[basis|cơ sở]] của $V$. Một danh sách như vậy là một cơ sở afin (@def:afg-affine-independent).

::: theorem thm:afg-barycentric-unique (Tọa độ trọng tâm)
Cho $P_0, \dots, P_n$ là một cơ sở afin của $\mathcal{A}$. Mỗi điểm $X$ là một tổ hợp afin $X = \lambda_0 P_0 + \dots + \lambda_n P_n$ với đúng một danh sách trọng số $(\lambda_0, \dots, \lambda_n)$ có tổng $1$.
:::

::: proof
Lấy $O = P_0$. Khi đó $X = \sum_i \lambda_i P_i$ với $\sum_i \lambda_i = 1$ nghĩa là $X - P_0 = \sum_{i \ge 1} \lambda_i (P_i - P_0)$ và $\lambda_0 = 1 - \lambda_1 - \dots - \lambda_n$. Các vectơ $P_i - P_0$ tạo thành một cơ sở, nên $X - P_0$ có đúng một danh sách tọa độ $\lambda_1, \dots, \lambda_n$ trong cơ sở đó, và $\lambda_0$ được suy ra.
:::

::: lean thm:afg-barycentric-unique
:::

::: definition def:afg-barycentric (Tọa độ trọng tâm)
Các trọng số $(\lambda_0, \dots, \lambda_n)$ của @thm:afg-barycentric-unique là **tọa độ trọng tâm** của $X$ đối với cơ sở afin $P_0, \dots, P_n$.
:::

::: lean def:afg-barycentric
:::

Trong một tam giác $ABC$, các điểm có một tọa độ bằng $0$ tạo thành các đường thẳng chứa cạnh, và các điểm có mọi tọa độ dương tạo thành phần bên trong, như trong @fig:afg-opening.

::: example ex:afg-barycentric-triangle (Tam giác chuẩn)
Lấy cơ sở afin $A = (0, 0)$, $B = (1, 0)$, $C = (0, 1)$ của $\mathbb{R}^2$. Với $X = (x, y)$, ta có $X - A = x (B - A) + y (C - A)$, nên tọa độ trọng tâm của $X$ là $(1 - x - y, x, y)$. Điểm $(1, 1)$ có tọa độ $(-1, 1, 1)$ và nằm ở bên kia cạnh $BC$.
:::

Các khối lượng $m_i$ có tổng $m > 0$ đặt tại các điểm $P_i$ có khối tâm $\sum_i (m_i / m) P_i$. August Ferdinand Möbius đưa ra tọa độ trọng tâm vào năm 1827 [@mobius1827].

::: check chk:afg-spaces
1. $2P - Q$ là một điểm, một vectơ, hay không phải cả hai? Còn $P + Q - 2R$? Còn $P + Q$?
2. Tìm tọa độ trọng tâm của $(2, 3)$ đối với cơ sở afin $(0, 0)$, $(1, 0)$, $(0, 1)$.
3. Điểm nào có tọa độ trọng tâm $(1/2, 1/2, 0)$ đối với một tam giác $ABC$?
:::
