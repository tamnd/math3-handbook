---
title: π-hệ và hệ Dynkin
source: content/N6-measure/02-sigma-algebras/05-salg-pi-lambda.md
source_hash: "9962a478"
translator: agent
reviewed_by: ""
---

Ta thường chỉ biết một độ đo trên một vài tập, chẳng hạn các khoảng, và muốn chứng minh rằng hai độ đo bằng nhau trên toàn bộ $\sigma(\mathcal{C})$. Họ các tập mà trên đó hai độ đo bằng nhau đóng với phần bù và hợp rời nhau, nhưng không phải lúc nào cũng đóng với giao. Mục này nghiên cứu các họ có những quy tắc đóng như vậy, trước hết trên một tập bốn điểm, và chứng minh định lý π-λ, công cụ chính cho những câu hỏi kiểu này.

## Một trường hợp cụ thể

Cho $X = \{1, 2, 3, 4\}$ và $\mu = \delta_1 + \delta_3$, $\nu = \delta_2 + \delta_4$. Mỗi độ đo đặt khối lượng $1$ lên mỗi tập $\{1, 2\}$ và $\{2, 3\}$, và khối lượng $2$ lên $X$. Còn suy ra được gì nữa? Nếu hai độ đo bằng nhau trên một tập $E$ và trên $X$, với giá trị hữu hạn, thì chúng bằng nhau trên $E^c$, vì $\mu(E^c) = \mu(X) - \mu(E)$. Nếu chúng bằng nhau trên các tập rời nhau $E$ và $F$ thì chúng bằng nhau trên $E \cup F$. Xuất phát từ $\{1, 2\}$ và $\{2, 3\}$, hai quy tắc này cho họ
$$ \mathcal{D}_0 = \{\emptyset, \ X, \ \{1, 2\}, \ \{3, 4\}, \ \{2, 3\}, \ \{1, 4\}\} . $$
Các quy tắc không cho thêm gì nữa: các cặp rời nhau duy nhất trong $\mathcal{D}_0$ hoặc là phần bù của nhau, với hợp là $X$, hoặc chứa $\emptyset$. Và $\mu$ với $\nu$ quả thật bằng nhau trên cả sáu tập. Nhưng $\mu(\{1\}) = 1$ và $\nu(\{1\}) = 0$, nên chúng khác nhau trên $\sigma(\{1, 2\}, \{2, 3\})$, chính là toàn bộ tập lũy thừa, vì các nguyên tử là bốn điểm. Họ $\mathcal{D}_0$ thiếu giao $\{1, 2\} \cap \{2, 3\} = \{2\}$.

Thêm $\{2\}$ vào các tập xuất phát. Khi đó hai độ đo cũng phải bằng nhau trên $\{2\}$, rồi trên $\{1\} = \{1, 2\} \setminus \{2\}$, trên $\{3\}$, và trên $\{4\} = X \setminus \{1, 2, 3\}$, tức là trên mọi tập. Với một họ đóng với phép giao, hai quy tắc đạt tới toàn bộ $\sigma$. Phần còn lại của mục này chứng minh rằng điều này luôn xảy ra.

## Hai loại họ

::: definition def:salg-pi-system (π-hệ)
Một họ $\mathcal{P}$ các tập con của $X$ là một **π-hệ** nếu $A \cap B \in \mathcal{P}$ mỗi khi $A, B \in \mathcal{P}$.
:::

::: definition def:salg-dynkin (Hệ Dynkin)
Một họ $\mathcal{D}$ các tập con của $X$ là một **hệ Dynkin** trên $X$, còn gọi là một λ-hệ, nếu

1. $X \in \mathcal{D}$;
2. $E^c \in \mathcal{D}$ mỗi khi $E \in \mathcal{D}$;
3. $\bigcup_{n=1}^\infty E_n \in \mathcal{D}$ mỗi khi $E_1, E_2, \dots \in \mathcal{D}$ rời nhau.
:::

Các khoảng $(a, b]$ của $\mathbb{R}$ cùng với tập rỗng tạo thành một π-hệ, và các nửa đường thẳng $(-\infty, x]$ cũng vậy. Họ $\mathcal{D}_0$ ở trên là một hệ Dynkin nhưng không phải một π-hệ. Mọi σ-đại số đều là cả hai. Một hệ Dynkin đóng với hiệu thực sự: nếu $A \subseteq B$ thuộc $\mathcal{D}$ thì $B^c$ và $A$ rời nhau, nên $B^c \cup A \in \mathcal{D}$, và $B \setminus A = (B^c \cup A)^c \in \mathcal{D}$.

::: lemma lem:salg-pi-dynkin (Một hệ Dynkin đồng thời là π-hệ)
Một hệ Dynkin đồng thời là một π-hệ thì là một σ-đại số.
:::

::: proof
Cho $\mathcal{D}$ là cả hai, và cho $E_1, E_2, \dots \in \mathcal{D}$. Các tập $F_1 = E_1$ và $F_n = E_n \cap E_1^c \cap \dots \cap E_{n-1}^c$ thuộc $\mathcal{D}$, nhờ phần bù và giao. Chúng rời nhau và có cùng hợp với các $E_n$, như trong chứng minh của @prop:salg-subadditive. Vậy $\bigcup_n E_n = \bigcup_n F_n \in \mathcal{D}$.
:::

Giao của các hệ Dynkin là một hệ Dynkin, theo chứng minh của @lem:salg-intersection. Vậy mỗi họ $\mathcal{C}$ nằm trong một hệ Dynkin nhỏ nhất $d(\mathcal{C})$, là giao của mọi hệ Dynkin chứa nó. Trong trường hợp cụ thể ở trên, $d(\{\{1, 2\}, \{2, 3\}\}) = \mathcal{D}_0$.

## Định lý π-λ

::: theorem thm:salg-pi-lambda (Định lý π-λ)
Cho $\mathcal{P}$ là một π-hệ và $\mathcal{D}$ là một hệ Dynkin trên $X$ với $\mathcal{P} \subseteq \mathcal{D}$. Khi đó $\sigma(\mathcal{P}) \subseteq \mathcal{D}$. Đặc biệt $d(\mathcal{P}) = \sigma(\mathcal{P})$.
:::

Chứng minh chỉ ra rằng $d(\mathcal{P})$ là một π-hệ, qua hai bước, như trong @fig:salg-pi-lambda. Khi đó $d(\mathcal{P})$ là một σ-đại số theo @lem:salg-pi-dynkin.

::: figure fig:salg-pi-lambda {fig=n6-salg-pi-lambda width=0.95}
Các họ trong chứng minh định lý π-λ. π-hệ $\mathcal{P}$ nằm trong hệ Dynkin nhỏ nhất $d(\mathcal{P})$, và hệ này nằm trong mọi hệ Dynkin $\mathcal{D}$ chứa $\mathcal{P}$. Hai bước chỉ ra rằng $d(\mathcal{P})$ đóng với phép giao, nên nó là một σ-đại số, và khi đó nó bằng $\sigma(\mathcal{P})$.
:::

::: proof
Viết $d = d(\mathcal{P})$.

Bước 1. Cố định $B \in \mathcal{P}$ và gọi $\mathcal{D}_B$ là họ các tập $A$ với $A \cap B \in d$. Nó chứa $\mathcal{P}$, vì $\mathcal{P}$ là một π-hệ. Nó là một hệ Dynkin. Trước hết, $X \cap B = B \in d$. Tiếp theo, nếu $A \in \mathcal{D}_B$ thì $A^c \cap B = B \setminus (A \cap B)$ là một hiệu thực sự của hai phần tử của $d$, nên nó thuộc $d$. Cuối cùng, nếu các $A_n \in \mathcal{D}_B$ rời nhau thì $\left(\bigcup_n A_n\right) \cap B = \bigcup_n (A_n \cap B)$ là một hợp rời nhau của các phần tử của $d$. Vì $d$ là hệ Dynkin nhỏ nhất chứa $\mathcal{P}$, ta có $d \subseteq \mathcal{D}_B$. Vậy $A \cap B \in d$ với mọi $A \in d$ và $B \in \mathcal{P}$.

Bước 2. Cố định $A \in d$ và gọi $\mathcal{D}^A$ là họ các tập $C$ với $C \cap A \in d$. Theo bước 1, nó chứa $\mathcal{P}$. Lập luận của bước 1, với $A$ thay cho $B$, chỉ ra rằng nó là một hệ Dynkin. Vậy $d \subseteq \mathcal{D}^A$, tức là $C \cap A \in d$ với mọi $A, C \in d$.

Vậy $d$ là một π-hệ, và là một σ-đại số theo @lem:salg-pi-dynkin. Nó chứa $\mathcal{P}$, nên $\sigma(\mathcal{P}) \subseteq d \subseteq \mathcal{D}$. Vì bản thân $\sigma(\mathcal{P})$ là một hệ Dynkin chứa $\mathcal{P}$, ta cũng có $d \subseteq \sigma(\mathcal{P})$.
:::

**Định lý π-λ** được dùng theo một khuôn mẫu. Để chứng minh rằng mọi tập của $\sigma(\mathcal{P})$ có một tính chất nào đó, hãy chứng minh rằng các tập có tính chất ấy tạo thành một hệ Dynkin và các tập của một π-hệ $\mathcal{P}$ có tính chất ấy. Phần thứ nhất thường dễ, vì phần bù và hợp rời nhau hành xử tốt dưới độ đo. Mục tiếp theo dùng khuôn mẫu này cho tính duy nhất của độ đo, và các chương sau, chẳng hạn Chương 7 về tích, lại dùng nó.

## Kiểm tra các quy tắc trên một tập hữu hạn

Trên một tập hữu hạn, các hợp đếm được rời nhau là các hợp hữu hạn, và một hợp hữu hạn các tập rời nhau có thể được dựng từng hai tập một. Vậy một họ trên một tập hữu hạn, chứa $X$ và đóng với phần bù, là một hệ Dynkin khi nó đóng với hợp của hai phần tử rời nhau. Nó là một đại số, và do đó là một σ-đại số, khi nó đóng với hợp của hai phần tử bất kỳ.

::: algorithm alg:salg-classify (Một họ hữu hạn tuân theo những quy tắc đóng nào)
1. cho một họ $\mathcal{F}$ các tập con của một tập hữu hạn $X$
2. với mỗi cặp $A, B$ trong $\mathcal{F}$, kiểm tra xem $A^c$, $A \cap B$ và $A \cup B$ có thuộc $\mathcal{F}$ không
3. $\mathcal{F}$ là một π-hệ nếu mọi phép giao đều đạt
4. $\mathcal{F}$ là một hệ Dynkin nếu $X \in \mathcal{F}$ và mọi phần bù đều đạt, và mọi hợp với $A \cap B = \emptyset$ đều đạt
5. $\mathcal{F}$ là một σ-đại số nếu $X \in \mathcal{F}$ và mọi phần bù cùng mọi hợp đều đạt
:::

```go file=examples/N6/sigma/sigma.go region=classify
pi, compl, disj, union := true, true, true, true
for a := range in {
    if !in[full&^a] {
        compl = false
    }
    for b := range in {
        if !in[a&b] {
            pi = false
        }
        if !in[a|b] {
            union = false
            if a&b == 0 {
                disj = false
            }
        }
    }
}
dynkin := in[full] && compl && disj
algebra := in[full] && compl && union
```

Phép thử của gói kiểm tra rằng $\mathcal{D}_0$ là một hệ Dynkin và không phải một π-hệ, và rằng $\sigma(\{1, 2\}, \{2, 3\})$ có $16$ phần tử. Với $m$ phần tử, phép kiểm tra tốn $m^2$ lần tra cứu.

::: check chk:salg-pi-lambda
1. Họ các khoảng $[a, b]$ của $\mathbb{R}$ với $a \le b$ có phải là một π-hệ không? Hãy thêm một tập để nó trở thành π-hệ.
2. Cho $X = \{1, 2, 3, 4\}$. Hãy tìm $d(\{\{1, 2\}, \{1, 3\}\})$, và kiểm tra rằng nó không phải là một σ-đại số.
3. Chứng minh rằng một hệ Dynkin đóng với hợp của hai phần tử là một σ-đại số.
:::
