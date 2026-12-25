---
title: Các môđun xạ ảnh không tự do
source: content/A6-modules/03-projective-modules/03-proj-examples.md
source_hash: "3584fba3"
translator: agent
reviewed_by: ""
---

## Các hạng tử của vành

Cho $e$ là một lũy đẳng của $R$. Khi đó $1 - e$ cũng là lũy đẳng, và mọi $r \in R$ đều bằng $re + r(1 - e)$. Nếu $re = s(1 - e)$ thì nhân bên phải với $e$, ta được $re = re^2 = s(1 - e)e = 0$. Vậy
$$ R = Re \oplus R(1 - e) $$ {#eq:proj-ring-split}
như các $R$-môđun trái, và $Re$ và $R(1 - e)$ là xạ ảnh theo @thm:proj-equivalent. Chúng chỉ tự do trong những trường hợp đặc biệt. Một tích của hai vành có các lũy đẳng $(1, 0)$ và $(0, 1)$, và định lý phần dư Trung Hoa (@thm:rcrt-crt) biến $\mathbb{Z}/6$ thành một tích như vậy.

::: proposition prop:proj-crt-summands (Các hạng tử của Z/6)
Như các môđun trên $R = \mathbb{Z}/6$, các môđun con $3R = \{0, 3\} \cong \mathbb{Z}/2$ và $4R = \{0, 2, 4\} \cong \mathbb{Z}/3$ là xạ ảnh và không tự do, và $R = 3R \oplus 4R$.
:::

::: proof
Trong $R$, ta có $3^2 = 9 = 3$, $4^2 = 16 = 4$, $3 + 4 = 1$ và $3 \cdot 4 = 0$. Vậy $3$ là một lũy đẳng và $4 = 1 - 3$, và @eq:proj-ring-split cho $R = 3R \oplus 4R$, với cả hai hạng tử đều xạ ảnh. Một $R$-môđun tự do hạng $n$ có $6^n$ phần tử, còn $3R$ và $4R$ có $2$ và $3$ phần tử. Vậy chúng không tự do.
:::

::: lean prop:proj-crt-summands
:::

@fig:proj-crt cho thấy hai lũy đẳng này. Điều tương tự đúng cho mọi tích $R = R_1 \times R_2$ của hai vành khác không: iđêan trái $R_1 \times 0$ là xạ ảnh, và nó không tự do khi $R_1$ và $R_2$ hữu hạn, bằng cách đếm phần tử như trên.

::: figure fig:proj-crt {fig=a6-proj-crt width=0.9}
Ánh xạ $n \mapsto (n \bmod 2, n \bmod 3)$ đồng nhất $\mathbb{Z}/6$ với $\mathbb{Z}/2 \times \mathbb{Z}/3$. Các lũy đẳng $e = 3$ và $1 - e = 4$ đi tới $(1, 0)$ và $(0, 1)$, với $3 + 4 = 1$ và $3 \cdot 4 = 0$. Vậy $\mathbb{Z}/6 = 3\,\mathbb{Z}/6 \oplus 4\,\mathbb{Z}/6$, và hai hạng tử là các $\mathbb{Z}/6$-môđun xạ ảnh không tự do.
:::

## Các cột của một vành ma trận

Cho $S = M_n(k)$ với $k$ là một trường và $n \geq 2$, và cho $e_{ii}$ là các ma trận đơn vị cơ sở trên đường chéo. Chúng là các lũy đẳng với $e_{11} + \cdots + e_{nn} = 1$ và $e_{ii}e_{jj} = 0$ khi $i \neq j$. Với một ma trận $a$, tích $ae_{jj}$ giữ lại cột $j$ của $a$ và biến các cột khác thành $0$.

::: proposition prop:proj-columns (Các cột của một vành ma trận) {lean="none: chứng minh cần một phép đếm hạng cho các môđun trên một vành ma trận, một lập luận dài mà Lean chưa có"}
$S$-môđun trái $V = k^n$ gồm các cột là xạ ảnh và không tự do trên $S = M_n(k)$, và $S \cong V^n$.
:::

::: proof
Mỗi ma trận là tổng các cột của nó, $a = ae_{11} + \cdots + ae_{nn}$, và tổng này là trực tiếp, vì $ae_{jj}$ bằng $0$ ngoài cột $j$. Vậy $S = Se_{11} \oplus \cdots \oplus Se_{nn}$ như các $S$-môđun trái. Môđun $Se_{jj}$ là tập các ma trận bằng $0$ ngoài cột $j$, và $ae_{jj} \mapsto ae_j$, ánh xạ gửi ma trận đến cột $j$ của nó, là một đẳng cấu $Se_{jj} \to V$ của các $S$-môđun trái, vì $b(ae_{jj})e_j = b(ae_j)$. Vậy $S \cong V^n$, và $V$ là một hạng tử trực tiếp của môđun tự do $S$. Nó xạ ảnh theo @thm:proj-equivalent. Một $S$-môđun tự do hạng $m$ có số chiều $mn^2$ trên $k$, còn $V$ có số chiều $n$, không phải là bội của $n^2$. Vậy $V$ không tự do.
:::

@fig:proj-columns vẽ trường hợp $n = 2$. Chương 10 chứng minh rằng mọi môđun trên $M_n(k)$ là một tổng trực tiếp các bản sao của $V$. Chương 14 chỉ ra rằng các $M_n(k)$-môđun và các $k$-môđun hành xử như nhau, với $V$ ở vị trí của $k$; tính tự do là một trong số ít điều mà phép trao đổi này làm mất.

::: figure fig:proj-columns {fig=a6-proj-columns width=0.9}
Mỗi ma trận là tổng của hai cột của nó, $A = Ae_{11} + Ae_{22}$. Vậy $M_2(k) = M_2(k)e_{11} \oplus M_2(k)e_{22}$ như các môđun trái. Mỗi hạng tử là môđun $k^2$ các vectơ cột, môđun này xạ ảnh nhưng không tự do trên $M_2(k)$.
:::

## Trên một miền iđêan chính

::: theorem thm:proj-pid-free (Môđun xạ ảnh trên một miền iđêan chính)
Cho $R$ là một miền iđêan chính. Mọi $R$-môđun xạ ảnh hữu hạn sinh đều tự do.
:::

::: proof
Cho $P$ là hữu hạn sinh và xạ ảnh. Theo @thm:proj-equivalent, $P$ là một hạng tử trực tiếp của một $R^n$ nào đó, nên nó là một môđun con của $R^n$. Một môđun con của $R^n$ trên một miền iđêan chính là tự do (@thm:snf-submodule-free).
:::

::: lean thm:proj-pid-free
:::

Vậy trên $\mathbb{Z}$, trên $k[x]$ và trên một trường, các môđun xạ ảnh hữu hạn sinh chính là các môđun tự do, và một môđun như $\mathbb{Z}/n$ với $n \geq 2$ không xạ ảnh. Định lý vẫn đúng khi bỏ điều kiện “hữu hạn sinh”, vì mọi môđun con của một môđun tự do bất kỳ trên một miền iđêan chính đều tự do, nhưng A4 chỉ chứng minh trường hợp hữu hạn. Các ví dụ ở trên cho thấy định lý có thể sai khi $R$ có lũy đẳng khác $0$ và $1$, chẳng hạn trong một tích các vành hay trong một vành ma trận. Mục tiếp theo chỉ ra rằng nó cũng sai với một miền nguyên không phải miền iđêan chính.

::: check chk:proj-examples
1. Liệt kê các lũy đẳng của $\mathbb{Z}/10$, và viết $\mathbb{Z}/10$ thành tổng của hai môđun xạ ảnh không tự do.
2. Trên $S = M_3(k)$, tìm số chiều trên $k$ của $Se_{11} \oplus Se_{22}$. Nó có tự do không?
3. $\mathbb{Q}$ có phải là một $\mathbb{Q}[x]$-môđun xạ ảnh không, với $x$ tác động như $0$?
:::
