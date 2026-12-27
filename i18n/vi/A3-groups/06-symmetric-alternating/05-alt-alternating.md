---
title: Nhóm thay phiên
source: content/A3-groups/06-symmetric-alternating/05-alt-alternating.md
source_hash: "9fea4094"
translator: agent
reviewed_by: ""
---

Nhóm thay phiên $A_n$ có chỉ số 2 trong $S_n$. Mục này tìm các phần tử sinh và các lớp liên hợp của nó. Cả hai là công cụ cho chứng minh tính đơn ở mục sau.

## Các 3-chu trình sinh ra nhóm

Một 3-chu trình là chẵn, theo @prop:alt-sign-hom. Tích của hai chuyển vị là một 3-chu trình hoặc một tích các 3-chu trình. Nếu hai chuyển vị có chung một điểm,
$$ (a\ b)(a\ c) = (a\ c\ b) , $$
và nếu chúng rời nhau,
$$ (a\ b)(c\ d) = (a\ b\ c)(b\ c\ d) . $$
Để kiểm tra quy tắc thứ hai, hãy theo dõi các điểm từ phải sang trái: $a \mapsto a \mapsto b$, $b \mapsto c \mapsto a$, $c \mapsto d \mapsto d$ và $d \mapsto b \mapsto c$.

::: proposition prop:alt-three-cycles-generate (Các 3-chu trình sinh ra nhóm)
Với $n \geq 3$, các 3-chu trình sinh ra $A_n$.
:::

::: proof
Các 3-chu trình nằm trong $A_n$. Ngược lại, cho $\sigma \in A_n$. Theo @prop:alt-transpositions-generate và @prop:alt-sign-hom, $\sigma$ là một tích của một số chẵn chuyển vị. Gộp chúng thành từng cặp từ trái sang. Một cặp có hai thừa số bằng nhau là $e$, một cặp có đúng một điểm chung là một 3-chu trình, và một cặp chuyển vị rời nhau là một tích của hai 3-chu trình, theo hai quy tắc ở trên. Vậy $\sigma$ là một tích các 3-chu trình.
:::

::: lean prop:alt-three-cycles-generate
:::

@exr:alt-three-cycles-proof chỉ ra rằng ít 3-chu trình hơn cũng đủ: $n - 2$ chu trình $(1\ 2\ k)$ với $k = 3, \dots, n$ sinh ra $A_n$.

## Các lớp của nhóm thay phiên

Vì $A_n$ chuẩn tắc trong $S_n$, một phần tử liên hợp với một hoán vị chẵn là chẵn. Vậy mỗi lớp của $S_n$ nằm trong $A_n$ hoặc nằm ngoài nó. Nhưng hai hoán vị chẵn liên hợp với nhau trong $S_n$ không nhất thiết liên hợp với nhau trong $A_n$, vì mọi hoán vị liên hợp cái này thành cái kia có thể đều lẻ. Trong $A_4$, các 3-chu trình $(1\ 2\ 3)$ và $(1\ 3\ 2)$ là một ví dụ, như ta sẽ chỉ ra ngay sau đây.

::: proposition prop:alt-class-split (Các lớp tách đôi)
Cho $n \geq 2$ và $\sigma \in A_n$, và cho $K$ là lớp của $\sigma$ trong $S_n$.

1. Nếu tâm hóa tử $C_{S_n}(\sigma)$ chứa một hoán vị lẻ, thì $K$ là một lớp của $A_n$.
2. Nếu $C_{S_n}(\sigma) \subseteq A_n$, thì $K$ là hợp của hai lớp của $A_n$, mỗi lớp có $|K|/2$ phần tử.
:::

::: proof
Đặt $C = C_{S_n}(\sigma)$. Tâm hóa tử của $\sigma$ trong $A_n$ là $C \cap A_n$, nên theo @prop:act-class-size lớp của $\sigma$ trong $A_n$ có $[A_n : C \cap A_n]$ phần tử.

1. Nếu $C$ chứa một hoán vị lẻ, dấu ánh xạ $C$ lên $\{1, -1\}$ với hạt nhân $C \cap A_n$, nên $|C \cap A_n| = |C|/2$. Khi đó lớp của $\sigma$ trong $A_n$ có $(n!/2)/(|C|/2) = n!/|C| = |K|$ phần tử. Nó nằm trong $K$, nên nó chính là $K$.
2. Nếu $C \subseteq A_n$, lớp của $\sigma$ trong $A_n$ có $(n!/2)/|C| = |K|/2$ phần tử. Đặt $t = (1\ 2)$. Mọi phần tử của $S_n$ có dạng $a$ hoặc $at$ với $a \in A_n$, nên mọi phần tử của $K$ có dạng $a\sigma a^{-1}$ hoặc $a(t\sigma t^{-1})a^{-1}$. Vậy $K$ là hợp của lớp của $\sigma$ và lớp của $t\sigma t^{-1}$ trong $A_n$. Cả hai đều có $|K|/2$ phần tử, vì phép liên hợp bởi $t$ là một tự đẳng cấu của $A_n$ biến lớp này thành lớp kia. Vì lớp của $\sigma$ không phải là toàn bộ $K$, hai lớp này khác nhau.
:::

::: lean prop:alt-class-split
:::

Tâm hóa tử dễ kiểm tra bằng kiểu chu trình. Nếu $\sigma$ có một chu trình độ dài chẵn, chu trình này giao hoán với $\sigma$ và là lẻ. Nếu $\sigma$ có hai chu trình cùng độ dài lẻ $k$, kể cả các điểm bất động, thì tích của $k$ chuyển vị đổi chỗ chúng từng điểm một giao hoán với $\sigma$, và nó là lẻ. Trong cả hai trường hợp lớp không tách đôi. Nếu các độ dài chu trình là lẻ và đôi một khác nhau, công thức của @prop:alt-class-size cho $|C_{S_n}(\sigma)| = \prod k$, tích của các độ dài. Các lũy thừa của các chu trình của $\sigma$ cho ngần ấy phần tử của tâm hóa tử, tất cả đều chẵn. Vậy lớp tách đôi khi và chỉ khi các độ dài chu trình của $\sigma$ là lẻ và đôi một khác nhau.

::: example ex:alt-classes-a4 (Các lớp của $A_4$)
Các lớp chẵn của $S_4$ có các kiểu $1+1+1+1$, $2+2$ và $3+1$, với $1$, $3$ và $8$ phần tử. Kiểu $2 + 2$ có các chu trình độ dài chẵn, nên lớp của nó giữ nguyên. Kiểu $3 + 1$ có các độ dài lẻ đôi một khác nhau, nên lớp của nó tách thành hai lớp 4 phần tử:
$$ \{ (1\ 2\ 3), (1\ 4\ 2), (1\ 3\ 4), (2\ 4\ 3) \} \quad\text{and}\quad \{ (1\ 3\ 2), (1\ 2\ 4), (1\ 4\ 3), (2\ 3\ 4) \} . $$
Vậy $A_4$ có phương trình lớp $12 = 1 + 3 + 4 + 4$. Nói riêng, $(1\ 2\ 3)$ và $(1\ 3\ 2)$ không liên hợp với nhau trong $A_4$. Hợp của hai lớp đầu tiên là nhóm $V = \{ e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3) \}$, nên $V$ chuẩn tắc trong $A_4$.
:::

::: example ex:alt-classes-a5 (Các lớp của $A_5$)
Các lớp chẵn của $S_5$ có các kiểu $1+1+1+1+1$, $2+2+1$, $3+1+1$ và $5$ (@fig:alt-classes-s5). Kiểu $2 + 2 + 1$ có các chu trình độ dài chẵn, và kiểu $3 + 1 + 1$ có hai điểm bất động, nên các lớp này giữ nguyên, với 15 và 20 phần tử. Kiểu $5$ có một độ dài lẻ duy nhất, nên 24 chu trình độ dài năm tách thành hai lớp 12 phần tử. Ví dụ, $(1\ 2\ 3\ 4\ 5)$ và $(1\ 3\ 5\ 2\ 4) = (1\ 2\ 3\ 4\ 5)^2$ nằm trong hai lớp khác nhau của $A_5$ (@exr:alt-inverse-conjugate). Vậy $A_5$ có phương trình lớp
$$ 60 = 1 + 15 + 20 + 12 + 12 . $$ {#eq:alt-a5-classes}
:::

::: check chk:alt-alternating
1. Viết $(1\ 2)(3\ 4)(1\ 5)(2\ 3)$ thành một tích các 3-chu trình.
2. Lớp của $(1\ 2\ 3)(4\ 5\ 6)$ trong $S_6$ có tách đôi trong $A_6$ không?
3. Lớp của $(1\ 2\ 3\ 4\ 5\ 6\ 7)$ trong $S_7$ có tách đôi trong $A_7$ không? Mỗi phần lớn bao nhiêu?
:::
