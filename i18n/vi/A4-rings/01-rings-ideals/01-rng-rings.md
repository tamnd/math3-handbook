---
title: Vành
source: content/A4-rings/01-rings-ideals/01-rng-rings.md
source_hash: "7d0e00e8"
translator: agent
reviewed_by: ""
---

Các số nguyên có hai phép toán. Phép cộng biến chúng thành một nhóm abel, như A3 đã chỉ ra, và phép nhân gắn với phép cộng qua luật phân phối $a(b + c) = ab + ac$. Một vành là một tập bất kỳ với hai phép toán hành xử theo cách này.

## Các tiên đề

::: definition def:rng-ring (Vành)
Một **vành** là một tập $R$ với hai phép toán hai ngôi, một phép cộng $(a, b) \mapsto a + b$ và một phép nhân $(a, b) \mapsto ab$, sao cho:

1. $(R, +)$ là một nhóm abel, với phần tử đơn vị $0$ và với $-a$ là nghịch đảo của $a$;
2. phép nhân có tính kết hợp: $(ab)c = a(bc)$ với mọi $a, b, c$;
3. có một phần tử $1$ với $1a = a1 = a$ với mọi $a$;
4. các luật phân phối đúng: $a(b + c) = ab + ac$ và $(a + b)c = ac + bc$ với mọi $a, b, c$.
:::

::: lean def:rng-ring
:::

Tiên đề đầu tiên là định nghĩa của một [[abelian-group|nhóm abel]] từ A3 (@def:grp-abelian), và nhóm cộng của $R$ là nhóm đó. Phép nhân không biến $R$ thành một nhóm, vì $0$ không có nghịch đảo (trừ trong một vành nhỏ ở dưới). Hai luật phân phối là các tiên đề duy nhất nối hai phép toán với nhau. Nếu không có chúng, một vành chỉ là hai cấu trúc không liên quan trên cùng một tập.

Phần tử $1$ là duy nhất: nếu $1'$ là một phần tử thứ hai như vậy thì $1 = 1 \cdot 1' = 1'$. Ta gọi nó là phần tử đơn vị của $R$. Một số sách không đòi hỏi phần tử đơn vị, và với các sách đó, các số nguyên chẵn $2\mathbb{Z}$ là một vành. Trong tập sách này, mọi vành đều có một phần tử $1$, nên $2\mathbb{Z}$ không phải là một vành.

::: definition def:rng-commutative (Vành giao hoán)
Một vành $R$ là một **vành giao hoán** khi $ab = ba$ với mọi $a, b$ trong $R$.
:::

::: lean def:rng-commutative
:::

::: example ex:rng-number-rings (Các vành số)
1. Các số nguyên $\mathbb{Z}$, các số hữu tỉ $\mathbb{Q}$, các số thực $\mathbb{R}$ và các số phức $\mathbb{C}$ là các vành giao hoán với các phép toán thông thường. Các tiên đề chính là các quy tắc của số học.
2. Mỗi [[field|trường]] của A1 (@def:field) là một vành giao hoán. Một trường đòi hỏi nhiều hơn: mọi phần tử khác không đều có nghịch đảo.
3. Vành $\mathbb{Z}/n$ với $n \geq 1$ là tập $\{0, 1, \dots, n - 1\}$ các [[residue-class|lớp đồng dư]] modulo $n$, với phép cộng và phép nhân modulo $n$. Các phép toán này xác định tốt theo @prop:pc-congruence-arithmetic của tập sách đi kèm về chứng minh. Các tiên đề đúng trong $\mathbb{Z}/n$ vì chúng đúng trong $\mathbb{Z}$.
:::

@fig:rng-two-tables viết ra hai bảng của $\mathbb{Z}/6$. Bảng cộng là bảng của một nhóm cyclic: mỗi hàng là hàng ở trên nó dịch đi một vị trí. Bảng nhân không có quy luật như vậy. Hàng của $0$ toàn là $0$, hàng của $1$ chép lại các tiêu đề, và các hàng của $2$, $3$ và $4$ lặp lại một số giá trị và thiếu một số giá trị khác.

::: figure fig:rng-two-tables {fig=a4-rng-two-tables width=0.95}
Hai bảng của $\mathbb{Z}/6$, với các ô chứa $0$ được tô đậm. Bên trái: bảng cộng, trong đó mỗi hàng chứa mỗi phần tử đúng một lần. Bên phải: bảng nhân, với các ô chứa $1$ được khoanh tròn. Các hàng của $1$ và $5$ chứa mỗi phần tử đúng một lần. Các hàng của $2$, $3$ và $4$ chứa $0$ ở ngoài cột đầu tiên, và chúng thiếu một số phần tử.
:::

## Vành không

Tập $\{0\}$ với $0 + 0 = 0$ và $0 \cdot 0 = 0$ là một vành. Phần tử đơn vị của nó là $0$, nên $1 = 0$ trong vành này. Đây là vành không, và nó là vành $\mathbb{Z}/1$. Nó là vành duy nhất trong đó $1 = 0$, như phần 5 của @prop:rng-basic-rules chỉ ra. Phần lớn các định lý của tập sách này loại trừ nó bằng cụm từ “một vành với $1 \neq 0$”.

## Các quy tắc suy ra từ tiên đề

Các quy tắc dấu mà ta dùng cho các số suy ra từ các tiên đề. Vì vậy chúng đúng trong mọi vành, kể cả các vành ma trận và các vành hàm số ở mục sau.

::: proposition prop:rng-basic-rules (Quy tắc dấu)
Cho $R$ là một vành và cho $a, b, c \in R$. Khi đó:

1. $0a = a0 = 0$;
2. $(-a)b = a(-b) = -(ab)$;
3. $(-a)(-b) = ab$;
4. $(-1)a = -a$;
5. nếu $1 = 0$ thì $R = \{0\}$;
6. $a(b - c) = ab - ac$ và $(a - b)c = ac - bc$.
:::

::: proof
1. Theo luật phân phối, $0a = (0 + 0)a = 0a + 0a$. Cộng $-(0a)$ vào hai vế để được $0 = 0a$. Chứng minh của $a0 = 0$ giống như vậy với luật phân phối còn lại.
2. Theo phần 1, $ab + (-a)b = (a + (-a))b = 0b = 0$. Vậy $(-a)b$ là phần tử đối của $ab$, phần tử này duy nhất trong nhóm $(R, +)$. Do đó $(-a)b = -(ab)$. Tương tự, $a(-b) = -(ab)$.
3. Áp dụng phần 2 hai lần, $(-a)(-b) = -(a(-b)) = -(-(ab)) = ab$.
4. Theo phần 2, $(-1)a = -(1a) = -a$.
5. Nếu $1 = 0$ thì theo phần 1, $a = 1a = 0a = 0$ với mọi $a$.
6. Theo luật phân phối và phần 2, $a(b - c) = ab + a(-c) = ab - ac$. Quy tắc thứ hai tương tự.
:::

::: lean prop:rng-basic-rules
:::

Chứng minh của phần 1 là lý do vì sao $0$ không có nghịch đảo trong một vành với $1 \neq 0$: nếu $0b = 1$ thì $1 = 0$. Vậy “phép chia cho không” là không thể trong mọi vành khác vành không.

Bội và lũy thừa được định nghĩa như trong A3. Với một số nguyên $k \geq 1$, $ka$ là tổng $a + a + \dots + a$ gồm $k$ số hạng, $0a$ là $0$, và $(-k)a$ là $-(ka)$. Đây là các bội của $a$ trong nhóm $(R, +)$. Lũy thừa $a^k$ là tích của $k$ bản sao của $a$, với $a^0 = 1$. Các luật $a^j a^k = a^{j+k}$ và $(a^j)^k = a^{jk}$ đúng nhờ tính kết hợp, và $(ka)b = k(ab) = a(kb)$ đúng nhờ các luật phân phối.

::: example ex:rng-binomial (Bình phương của một tổng)
Trong mọi vành, $(a + b)^2 = (a + b)a + (a + b)b = a^2 + ba + ab + b^2$. Khi $ab = ba$, biểu thức này là $a^2 + 2ab + b^2$. Trong một vành giao hoán, định lý nhị thức đúng với chứng minh thông thường, vì chứng minh đó chỉ dùng các luật phân phối và $ab = ba$. Trong một vành không giao hoán, số hạng $ab + ba$ không nhất thiết bằng $2ab$. @exr:rng-square-of-sum tìm hai ma trận với $(A + B)^2 \neq A^2 + 2AB + B^2$.
:::

::: pitfall pit:rng-cancel (Phép giản ước có thể sai)
Từ $ab = ac$ với $a \neq 0$, ta không thể kết luận $b = c$. Trong $\mathbb{Z}/6$, ta có $3 \cdot 1 = 3 \cdot 5 = 3$, nhưng $1 \neq 5$. Quy tắc $ab = ac \Rightarrow b = c$ cần một nghịch đảo của $a$, hoặc ít nhất là tính chất $a$ không phải là ước của không. @sec:rng-units nghiên cứu cả hai điều kiện.
:::

::: check chk:rng-rings
1. Tập các số nguyên lẻ với các phép toán thông thường có phải là một vành không? Tập các số nguyên với phép cộng thông thường và phép nhân $a * b = 0$ thì sao?
2. Chứng minh rằng $(a - b)(a + b) = a^2 - b^2$ trong một vành giao hoán. Bước nào dùng $ab = ba$?
3. Trong $\mathbb{Z}/6$, tìm $(-2)(-3)$ theo hai cách: bằng phần 3 của @prop:rng-basic-rules, và bằng cách tính $-2$ và $-3$ trước.
:::
