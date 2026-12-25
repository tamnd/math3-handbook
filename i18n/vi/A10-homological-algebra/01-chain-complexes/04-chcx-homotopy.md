---
title: "Đồng luân"
source: content/A10-homological-algebra/01-chain-complexes/04-chcx-homotopy.md
source_hash: "186e09e8"
translator: agent
reviewed_by: ""
---

## Các đồng luân

Trên $\mathbb{Q}$ đạo hàm có một ánh xạ ngược trên các dạng: lấy nguyên hàm. Cho $s(x^n\,dx) = x^{n+1}/(n+1)$. Khi đó $ds = 1$ trên $\mathbb{Q}[x]\,dx$, và $sd(g) = g - g(0)$ trên $\mathbb{Q}[x]$. Hai công thức này là một phương trình cho mọi bậc, và phương trình đó chứng minh rằng chỉ các hằng số còn lại.

::: definition def:chcx-homotopy (Đồng luân)
Cho $f, g\colon A \to B$ là các cấu xạ phức trong một phạm trù cộng tính. Một **đồng luân giữa các cấu xạ phức** từ $g$ đến $f$ là một họ các cấu xạ $s^i\colon A^i \to B^{i-1}$, với mọi $i \in \mathbb{Z}$, sao cho
$$ f^i - g^i = d_B^{i-1} s^i + s^{i+1} d_A^i $$ {#eq:chcx-homotopy}
với mọi $i$. Nếu có một đồng luân như vậy, $f$ và $g$ *đồng luân với nhau*.
:::

::: lean def:chcx-homotopy
:::

Viết gọn, $f - g = ds + sd$. Các $s^i$ không nhất thiết giao hoán với $d$. Chúng là các mũi tên chéo trong @fig:chcx-homotopy.

::: figure fig:chcx-homotopy {fig=a10-chcx-homotopy width=0.95}
Một đồng luân. Hiệu $f^i - g^i$ là tổng của hai đường đi từ $A^i$ đến $B^i$ qua một mũi tên chéo: trước hết $s^i$ rồi $d$, hoặc trước hết $d$ rồi $s^{i+1}$.
:::

::: proposition prop:chcx-homotopy-cohomology (Các cấu xạ đồng luân bằng nhau trên đối đồng điều)
Cho $\mathcal{A}$ là abel, và cho $f, g\colon A \to B$ đồng luân với nhau. Khi đó $H^i(f) = H^i(g)$ với mọi $i$.
:::

::: lean prop:chcx-homotopy-cohomology
:::

Lý do là $sd$ bằng $0$ trên một đối chu trình, và $ds$ có giá trị trong các đối bờ. @exr:chcx-homotopy-cohomology yêu cầu chứng minh điều này.

::: proposition prop:chcx-homotopy-ideal (Đồng luân và phép hợp thành)
Đồng luân là một quan hệ tương đương trên $\operatorname{Hom}_{\mathsf{Ch}(\mathcal{A})}(A, B)$. Nếu $f, g\colon A \to B$ đồng luân với nhau qua $s$, thì $hfe$ và $hge$ đồng luân với nhau qua $hse$, với mọi cấu xạ phức $e\colon A' \to A$ và $h\colon B \to B'$. Các cấu xạ đồng luân với $0$ lập thành một nhóm con.
:::

::: proof
Nếu $f - g = ds + sd$ và $g - g' = ds' + s'd$, thì $g - f = d(-s) + (-s)d$ và $f - g' = d(s + s') + (s + s')d$. Ngoài ra $f - f = d0 + 0d$. Vì $h$ và $e$ giao hoán với $d$, $h(ds + sd)e = d(hse) + (hse)d$. Các cấu xạ $ds + sd$ đóng dưới phép trừ.
:::

::: lean prop:chcx-homotopy-ideal
:::

## Phạm trù đồng luân

::: definition def:chcx-homotopy-category (Phạm trù đồng luân)
**Phạm trù đồng luân các phức** $\mathsf{K}(\mathcal{A})$ có các vật là các phức trong $\mathcal{A}$, và $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(A, B)$ là nhóm $\operatorname{Hom}_{\mathsf{Ch}(\mathcal{A})}(A, B)$ modulo các cấu xạ đồng luân với $0$. Một cấu xạ phức là một *tương đương đồng luân* khi nó là một đẳng cấu trong $\mathsf{K}(\mathcal{A})$. Một phức $C$ là một **phức co rút được** khi $1_C$ đồng luân với $0$.
:::

::: lean def:chcx-homotopy-category
:::

Phép hợp thành được định nghĩa tốt theo @prop:chcx-homotopy-ideal, và $\mathsf{K}(\mathcal{A})$ là một phạm trù cộng tính với các song tích của $\mathsf{Ch}(\mathcal{A})$. Vậy $f\colon A \to B$ là một tương đương đồng luân khi có một $g\colon B \to A$ sao cho $gf$ và $fg$ đồng luân với các cấu xạ đồng nhất. Một phức co rút được đúng khi nó đẳng cấu với $0$ trong $\mathsf{K}(\mathcal{A})$. Theo @prop:chcx-homotopy-cohomology, đối đồng điều là một hàm tử trên $\mathsf{K}(\mathcal{A})$. Với $\mathsf{Ch}^+$, $\mathsf{Ch}^-$ và $\mathsf{Ch}^b$ ta được các phạm trù con đầy $\mathsf{K}^+(\mathcal{A})$, $\mathsf{K}^-(\mathcal{A})$ và $\mathsf{K}^b(\mathcal{A})$.

::: example ex:chcx-contractions (Hai tương đương và một lớp cấp hai)
1. Cho $C$ là đạo hàm trên $\mathbb{Q}$, và cho $\mathbb{Q}$ là phức có một số hạng ở bậc $0$. Cho $i\colon \mathbb{Q} \to C$ là phép nhúng các hằng số và $q\colon C \to \mathbb{Q}$ là giá trị tại $0$. Khi đó $qi = 1$ và $1 - iq = ds + sd$, với $s$ là phép lấy nguyên hàm ở trên. Vậy $C$ và $\mathbb{Q}$ đẳng cấu trong $\mathsf{K}$.
2. Cho $C$ là tam giác (@eq:exsq-triangle), và cho $g\colon C \to C$ gửi mọi đỉnh đến $v_0$, và các cạnh cùng mặt đến $0$. Đặt $s(v_1) = e_{01}$, $s(v_2) = e_{02}$, $s(e_{12}) = f$, và $s = 0$ trên các phần tử cơ sở khác. Khi đó $1 - g = ds + sd$. Chẳng hạn, trên $e_{12}$ vế phải là $d(f) + s(v_2 - v_1) = (e_{12} - e_{02} + e_{01}) + e_{02} - e_{01} = e_{12}$. Đồng luân này kéo tam giác dọc theo các cạnh của nó về đỉnh $v_0$.
3. Cho $C$ là $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ ở các bậc $0$ và $1$. Một cấu xạ $C \to C$ là một cặp số nguyên $(a, b)$ với $2a = 2b$, nên nó là một số nguyên $a$. Một đồng luân là một số nguyên $s\colon C^1 \to C^0$, và $ds + sd = 2s$ ở cả hai bậc. Vậy $\operatorname{Hom}_{\mathsf{K}(\mathsf{Ab})}(C, C) = \mathbb{Z}/2$.
:::

Một hàm tử cộng tính $F\colon \mathcal{A} \to \mathcal{B}$ áp dụng cho một phức theo từng số hạng. Nó biến @eq:chcx-homotopy thành cùng phương trình đó cho $F(s)$.

::: proposition prop:chcx-additive-homotopy (Hàm tử cộng tính giữ các đồng luân)
Cho $F\colon \mathcal{A} \to \mathcal{B}$ là cộng tính. Nếu $f$ và $g$ đồng luân với nhau qua $s$, thì $F(f)$ và $F(g)$ đồng luân với nhau qua $F(s)$. Vậy $F$ cảm sinh một hàm tử $\mathsf{K}(\mathcal{A}) \to \mathsf{K}(\mathcal{B})$. Nó giữ các tương đương đồng luân và các phức co rút được.
:::

::: proof
Một hàm tử cộng tính giữ các tổng và các hợp thành, nên $F(f) - F(g) = dF(s) + F(s)d$.
:::

::: lean prop:chcx-additive-homotopy
:::

Điều này trả lời câu hỏi thứ nhất của @sec:chcx-opening. Nếu một đồng luân là lý do của một đẳng thức về đối đồng điều, thì đẳng thức đó vẫn còn sau mọi hàm tử cộng tính. Chẳng hạn, lấy tích tensor của tam giác với một nhóm abel $M$ bất kỳ cho một phức có đồng điều $M$ ở bậc $0$ và $0$ ở các bậc khác.

::: check chk:chcx-homotopy
1. Trong phần 2 của @ex:chcx-contractions, hãy kiểm tra $1 - g = ds + sd$ trên $v_1$ và trên mặt $f$.
2. Cho $C$ là $\mathbb{Z} \xrightarrow{n} \mathbb{Z}$. $\operatorname{Hom}_{\mathsf{K}(\mathsf{Ab})}(C, C)$ là gì với $n = 1$ và với $n = 0$?
3. Một phức co rút được trong một phạm trù abel có phải là acyclic không?
:::
