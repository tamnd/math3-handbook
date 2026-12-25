---
title: "Bài tập"
source: content/T5-local-fields/08-different-discriminant/exercises.md
source_hash: "4367ba56"
translator: agent
reviewed_by: ""
---

::: exercise exr:ldif-quartic-five {level=1}
Hãy tìm iđêan sai phân và biệt thức của $\mathbb{Q}_5(\sqrt[4]5)$ trên $\mathbb{Q}_5$, một lần từ một đạo hàm và một lần từ @thm:ldif-exponent. Hãy làm tương tự cho $\mathbb{Q}_p(\sqrt[n]p)$ với $p \nmid n$.
:::

::: exercise exr:ldif-quadratic {level=1}
Cho $m \neq 1$ là một số nguyên không có nhân tử bình phương. Hãy tìm biệt thức của $\mathbb{Q}(\sqrt m)$ từ các phần địa phương của nó, và so sánh với kết quả của T2.
:::

::: exercise exr:ldif-zeta-sixteen {level=1}
Hãy tính $d(L/\mathbb{Q}_2)$ khi $L = \mathbb{Q}_2(\zeta_{16})$ theo hai cách: từ đa thức $x^8 + 1$ và bằng công thức Hilbert.
:::

::: exercise exr:ldif-cbrt-twelve {level=1}
Hãy tìm biệt thức của $\mathbb{Q}(\sqrt[3]{12})$ từ các bổ sung đầy đủ của nó. Chỉ số của $\mathbb{Z}[\sqrt[3]{12}]$ trong vành các số nguyên bằng bao nhiêu?
:::

::: exercise exr:ldif-quadratic-eisenstein {level=2}
Cho $x^2 + ax + b$ là một đa thức Eisenstein trên $\mathbb{Z}_2$. Hãy chứng tỏ rằng trường sinh bởi một nghiệm có $d = 2$ nếu $v_2(a) = 1$, và $d = 3$ nếu $v_2(a) \geq 2$. Trong sáu mở rộng bậc hai phân nhánh của $\mathbb{Q}_2$, những mở rộng nào thuộc trường hợp thứ nhất?
:::

::: exercise exr:ldif-trace {level=2}
Giả sử mở rộng thặng dư của $L/K$ tách được. Hãy chứng tỏ rằng $\operatorname{Tr}_{L/K}(\mathcal{O}_L) = \mathcal{O}_K$ khi và chỉ khi $L/K$ phân nhánh hiền.
:::

::: exercise exr:ldif-composite {level=2}
Cho $E_1$ và $E_2$ là các trường số trong $\mathbb{C}$ có các biệt thức $d_1$ và $d_2$ không có ước nguyên tố chung, và đặt $E = E_1E_2$.

1. Hãy chứng tỏ rằng $\mathfrak{D}_{E/\mathbb{Q}} = \mathfrak{D}_{E_1/\mathbb{Q}}\,\mathfrak{D}_{E_2/\mathbb{Q}}\,\mathcal{O}_E$. Gợi ý: hãy tính số mũ của một iđêan nguyên tố $\mathfrak{P}$ của $E$ nằm trên $p$. Bổ sung đầy đủ $E_\mathfrak{P}$ là trường hợp thành của các bổ sung đầy đủ của $E_1$ và $E_2$.
2. Hãy suy ra rằng $\lvert d_E \rvert = \lvert d_1 \rvert^{[E : E_1]}\,\lvert d_2 \rvert^{[E : E_2]}$.
3. Hãy tìm biệt thức của $\mathbb{Q}(\zeta_{15})$.
:::

::: exercise exr:ldif-fifth-roots {level=2}
Hãy tính biệt thức của $\mathbb{Q}(\sqrt[5]m)$ với $2 \leq m \leq 10$. Những trường nào trong số này bằng nhau?
:::

::: exercise exr:ldif-outside-two {level=2}
1. Hãy nhắc lại vì sao không có trường số $E \neq \mathbb{Q}$ nào không phân nhánh tại mọi số nguyên tố.
2. Hãy tìm mọi trường bậc hai không phân nhánh bên ngoài $2$.
3. Không dùng danh sách các trường, hãy chứng tỏ rằng mọi trường bậc ba đều phân nhánh tại một số nguyên tố khác $2$. Hãy dùng @thm:ldif-exponent và @eq:geon-lower.
:::

::: exercise exr:ldif-upper-cyclotomic {level=2}
Đặt $L = \mathbb{Q}_p(\zeta_{p^n})$. Dùng @eq:ldif-upper, hãy tính $v_{\mathbb{Q}_p}(\mathfrak{D}_{L/\mathbb{Q}_p})$ từ cấp của các nhóm $G^v$ trong @prop:lrmg-cyclotomic. Hãy suy ra rằng
$$ d(L/\mathbb{Q}_p) = p^{n - 1}\bigl( n(p - 1) - 1 \bigr) . $$
:::

::: exercise exr:ldif-bound-reached {level=3}
1. Cho $K$ là một mở rộng hữu hạn của $\mathbb{Q}_p$ và $e \geq 1$. Hãy tìm một mở rộng phân nhánh hoàn toàn $L/K$ bậc $e$ sao cho $d(L/K) = e - 1 + v_L(e)$.
2. Hãy chứng tỏ rằng cận trong @eq:ldif-finite đạt được khi $S = \{p\}$ nếu $n$ là một lũy thừa của $p$.
3. Với những $n$ nào thì có một mở rộng phân nhánh hoàn toàn $L/\mathbb{Q}_p$ bậc $n$ sao cho $d(L/\mathbb{Q}_p) = n(1 + \lfloor \log_p n \rfloor) - 1$?
:::

::: exercise exr:ldif-degree-p {level=3}
1. Những số nào là số mũ $d(L/\mathbb{Q}_p)$ của một mở rộng phân nhánh hoàn toàn bậc $p$? Hãy nêu một đa thức cho mỗi số đó.
2. Những số nào trong đó ứng với các mở rộng Galois?
:::

::: exercise exr:ldif-s3 {level=3}
Cho $m > 1$ là một số nguyên không có nhân tử lập phương, và gọi $E$ là trường phân rã của $x^3 - m$ trên $\mathbb{Q}$. Hãy chứng tỏ rằng
$$ d_E = -3^a\prod_{q \mid m,\ q \neq 3} q^4 , \qquad a = \begin{cases} 11 & \text{nếu } 3 \mid m , \\ 3 & \text{nếu } m \equiv \pm1 \pmod 9 , \\ 7 & \text{trong các trường hợp khác.} \end{cases} $$
Hãy kiểm tra lại @ex:ldif-sextic.
:::

::: exercise exr:ldif-noether {level=3}
Cho $L/K$ là một mở rộng cyclic phân nhánh hoàn toàn bậc $e$ với nhóm $G$.

1. Giả sử $L/K$ phân nhánh hiền, và $K$ chứa một căn của đơn vị có cấp $e$. Hãy tìm một $y \in \mathcal{O}_L$ sao cho các phần tử liên hợp $\sigma(y)$, $\sigma \in G$, là một cơ sở của $\mathcal{O}_L$ trên $\mathcal{O}_K$. Gợi ý: hãy dùng một phần tử đơn trị hóa sao cho $\Pi^e \in K$, và cộng các lũy thừa của nó.
2. Giả sử có một $y$ như vậy. Hãy chứng tỏ rằng $L/K$ phân nhánh hiền.
:::

::: exercise exr:ldif-index {level=3}
Cho $x \in \mathcal{O}_L$ sao cho $L = K(x)$, và gọi $g(X)$ là đa thức tối tiểu của nó. Đặt $j = v_K(\det M)$, trong đó $M$ là ma trận biểu diễn $1, x, \dots, x^{n - 1}$ theo một cơ sở của $\mathcal{O}_L$ trên $\mathcal{O}_K$.

1. Hãy chứng tỏ rằng $v_K(\operatorname{disc}g) = v_K(\mathfrak{d}_{L/K}) + 2j$.
2. Hãy tìm $j$ cho các đa thức $x^2 - 5$ và $x^3 - 12$ trên $\mathbb{Q}_2$.
:::

::: exercise exr:ldif-conductors {level=4 source=serre1979}
Cho $L/K$ là một mở rộng Galois của các trường địa phương có nhóm Galois $G$ là nhóm abel, và gọi $\hat G$ là nhóm các đồng cấu $\chi : G \to \mathbb{C}^\times$. Với $\chi \neq 1$, gọi $v(\chi)$ là số $v$ lớn nhất sao cho $\chi$ không tầm thường trên $G^v$, và đặt $c(\chi) = v(\chi) + 1$. Đặt $c(1) = 0$.

1. Hãy chứng tỏ rằng $c(\chi)$ là một số nguyên.
2. Giả sử $L/K$ là mở rộng cyclic bậc $p^2$, phân nhánh hoàn toàn, với các điểm nhảy trên $v_1 < v_2$. Hãy tính $d(L/K)$ bằng @eq:ldif-upper, và chứng tỏ rằng nó bằng $\sum_\chi c(\chi)$.
3. Với mọi nhóm abel $G$, hãy chứng tỏ rằng $v_K(\mathfrak{d}_{L/K}) = \sum_{\chi \in \hat G} c(\chi)$.
4. Hãy kiểm tra điều này với $\mathbb{Q}_3(\zeta_9)$.
:::

::: exercise exr:ldif-compute-cubic {level=2 compute=true}
Hãy lấy các đa thức $x^3 + bx^2 + cx + d$ với $-1 \leq b \leq 1$, $-5 \leq c \leq 5$ và $1 \leq d \leq 6$. Hãy giữ lại các đa thức bất khả quy, và tính biệt thức của mỗi trường bằng @alg:ldif-discriminant. Với bao nhiêu đa thức thì $\mathbb{Z}[x]/(h)$ là vành các số nguyên? Những biệt thức nào với $\lvert d_E \rvert \leq 100$ xuất hiện?
:::

::: exercise exr:ldif-lean-gaussian {level=1 lean=true}
Trong Mathlib, `differentIdeal A B` là iđêan sai phân của `B` trên `A`. Định lý `aeval_derivative_mem_differentIdeal` là phần 1 của @prop:ldif-derivative. Cho $L$ là một trường số sinh bởi một phần tử nguyên $x$ có đa thức tối tiểu $X^2 + 1$. Hãy chứng minh rằng $2$ thuộc iđêan sai phân.

```lean
import Mathlib.RingTheory.DedekindDomain.Different
import Mathlib.NumberTheory.NumberField.Basic

open Polynomial NumberField

example (L : Type*) [Field L] [NumberField L] (x : 𝓞 L)
    (hx : Algebra.adjoin ℚ {(x : L)} = ⊤) (hm : minpoly ℤ x = X ^ 2 + 1) :
    (2 : 𝓞 L) ∈ differentIdeal ℤ (𝓞 L) := by
  sorry
```
:::

::: lean exr:ldif-lean-gaussian
:::

## Thảo luận

- Hai sinh viên tính biệt thức của cùng một trường bậc ba. Một người dùng cơ sở nguyên, còn người kia dùng các bổ sung đầy đủ. Khi tính xong, mỗi người biết điều gì mà người kia không biết?
- Iđêan sai phân là một iđêan của vành lớn hơn, còn biệt thức là một iđêan của vành nhỏ hơn. Nếu chỉ được giữ lại một trong hai, bạn sẽ giữ cái nào? Hãy xem @pit:ldif-global trước khi quyết định.
- Hãy so sánh @fig:ldif-hilbert và @fig:ldif-upper. Điều gì giữ nguyên, và điều gì thay đổi, nếu $L$ được thay bằng một mở rộng lớn hơn?
- Theo định lý Hermite, chỉ có hữu hạn trường khi biệt thức bị chặn; còn theo @thm:ldif-finite, chỉ có hữu hạn trường khi các số nguyên tố phân nhánh đã cho trước. Vì sao định lý thứ hai sai đối với các mở rộng tách được bậc $p$ của $\mathbb{F}_p(t)$?
- *Dạy lại.* Hãy giải thích trong năm phút vì sao $-2700$ trở thành $-300$ đối với $\mathbb{Q}(\sqrt[3]{10})$. Hãy dùng @fig:ldif-opening, và để người nghe tự xét $\mathbb{Q}(\sqrt[3]{17})$.
- Dự án: hãy chọn một tập gồm hai số nguyên tố, chẳng hạn $\{2, 5\}$ hoặc $\{3, 7\}$. Hãy dùng chương trình của chương này để tìm các trường bậc ba không phân nhánh bên ngoài tập đó. Hãy lập một bảng, trong đó mỗi trường có một đa thức, biệt thức và các chỗ nằm trên hai số nguyên tố. Những số mũ nào của định lý xuất hiện, và những số mũ nào không xuất hiện?
