---
title: Lớp kề
source: content/A2-advanced-linear-algebra/02-quotients/01-quo-cosets.md
source_hash: "5a5173e4"
translator: agent
reviewed_by: ""
---

Trong chương này $V$ là một không gian vectơ trên một trường $F$ và $W$ là một không gian con của $V$. A1 đã gặp các tập $v + W$: nghiệm của một hệ tuyến tính là một nghiệm cộng với không gian null (@thm:solution-structure). Mục này đặt tên cho các tập đó và chứng minh rằng chúng cắt $V$ thành các mảnh rời nhau.

## Lớp kề và quan hệ đứng sau chúng

::: definition def:quo-coset (Lớp kề)
Với $v$ thuộc $V$, **lớp kề** của $W$ qua $v$ là tập
$$ v + W = \{v + w : w \in W\} . $$
:::

::: lean def:quo-coset
:::

Với một đường thẳng $W$ trong $\mathbb{R}^2$, các lớp kề là các đường thẳng song song với $W$, như trong @fig:quo-opening. Với một mặt phẳng $W$ trong $\mathbb{R}^3$, chúng là các mặt phẳng song song với $W$ (@fig:quo-cosets-planes). Lớp kề $0 + W$ chính là $W$.

::: figure fig:quo-cosets-planes {fig=a2-quo-cosets-planes width=0.75}
Các lớp kề của mặt phẳng $W$ cho bởi $z = 0$ trong $\mathbb{R}^3$ là các mặt phẳng $z = c$. Các vectơ $v$ và $v'$ kết thúc trên cùng một mặt phẳng, nên $v + W = v' + W$. Mặt phẳng trên cùng là $2v + W$.
:::

Viết $u \sim v$ khi $u - v$ thuộc $W$. Đây là một quan hệ tương đương theo nghĩa của F1 (@def:equivalence-relation). Nó có tính phản xạ, vì $v - v = 0$ thuộc $W$. Nó có tính đối xứng, vì $v - u = -(u - v)$. Nó có tính bắc cầu, vì $u - x = (u - v) + (v - x)$. Mỗi bước này dùng một quy tắc của không gian con: $W$ chứa 0, và nó đóng với phép lấy đối và phép cộng. Các lớp kề là các lớp của quan hệ này.

::: proposition prop:quo-coset-equal (Hai lớp kề bằng nhau)
Với $u$ và $v$ thuộc $V$, các điều sau là tương đương: (1) $u + W = v + W$; (2) $u$ thuộc $v + W$; (3) $u - v$ thuộc $W$. Hai lớp kề hoặc bằng nhau hoặc rời nhau, và các lớp kề của $W$ phủ $V$.
:::

::: proof
Nếu (1) đúng, thì $u = u + 0$ thuộc $u + W = v + W$, đó là (2). Nếu (2) đúng, thì $u = v + w$ với một $w$ nào đó thuộc $W$, và $u - v = w$, đó là (3). Nếu (3) đúng, thì $u + W$ là lớp của $u$ đối với quan hệ $\sim$, $v + W$ là lớp của $v$, và $u \sim v$; vậy hai lớp bằng nhau (@thm:equivalence-partition). Các lớp của một quan hệ tương đương thì bằng nhau hoặc rời nhau, và mỗi $v$ nằm trong lớp $v + W$ của chính nó.
:::

::: lean prop:quo-coset-equal
:::

Vậy một lớp kề có nhiều tên gọi. Mỗi vectơ của lớp kề là một [đại diện]{.idx} của nó, và $v + W = v' + W$ khi và chỉ khi $v - v'$ thuộc $W$. Trong @fig:quo-cosets-planes, các vectơ $v$ và $v'$ sai khác nhau một vectơ của mặt phẳng $z = 0$, nên chúng gọi tên cùng một mặt phẳng.

::: example ex:quo-solution-set (Tập nghiệm của một hệ)
Cho $A$ là một ma trận $m \times n$ trên $F$, với không gian null $N(A)$, và cho $x_p$ là một nghiệm của $Ax = b$. Theo @thm:solution-structure, tập nghiệm là lớp kề $x_p + N(A)$. Ví dụ, trên $\mathbb{R}$ các nghiệm của $x + y + z = 3$ tạo thành mặt phẳng $(1, 1, 1) + W$, trong đó $W$ là mặt phẳng $x + y + z = 0$. Đại diện $(3, 0, 0)$ gọi tên cùng lớp kề đó, vì $(3, 0, 0) - (1, 1, 1) = (2, -1, -1)$ thuộc $W$.
:::

Một lớp kề của một không gian con còn được gọi là một [không gian con affine]{.idx}. A1 đã vẽ tập nghiệm của các hệ dưới dạng những đường thẳng và mặt phẳng không đi qua gốc tọa độ; đó là các không gian con affine.

::: pitfall pit:quo-coset-not-subspace (Một lớp kề hiếm khi là không gian con)
Lớp kề $v + W$ là một không gian con chỉ khi nó là $W$. Một không gian con chứa 0, và 0 thuộc $v + W$ khi và chỉ khi $-v$, và do đó $v$, thuộc $W$. Khi đó $v + W = W$ theo @prop:quo-coset-equal. Mặt phẳng $x + y + z = 3$ không phải là một không gian con của $\mathbb{R}^3$, nhưng nó là một phần tử của không gian thương ở mục sau.
:::

::: check chk:quo-cosets
1. Cho $W$ là bao tuyến tính của $(1, 2)$ trong $\mathbb{R}^2$. Có phải $(3, 1) + W = (5, 5) + W$ không? Có phải $(3, 1) + W = (4, 4) + W$ không?
2. Mô tả các lớp kề của đường thẳng sinh bởi $(0, 0, 1)$ trong $\mathbb{R}^3$.
3. Trên $\mathbb{F}_2$, một không gian con số chiều 2 của $\mathbb{F}_2^4$ có bao nhiêu lớp kề, và mỗi lớp kề chứa bao nhiêu vectơ?
:::
