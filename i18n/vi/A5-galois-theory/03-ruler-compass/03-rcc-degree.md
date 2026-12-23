---
title: Tiêu chuẩn bậc
source: content/A5-galois-theory/03-ruler-compass/03-rcc-degree.md
source_hash: "94e19e9c"
translator: agent
reviewed_by: ""
---

@thm:rcc-tower mô tả các số dựng được, nhưng để chỉ ra rằng một số không dựng được, ta cần một phép kiểm tra không phải tìm qua mọi tháp. Bậc trên $\mathbb{Q}$ là một phép kiểm tra như vậy.

## Định lý Wantzel

::: theorem thm:rcc-wantzel (Định lý Wantzel) {lean="none: chứng minh dựa vào mối liên hệ giữa các bước dựng bằng thước và compa và các mở rộng bậc hai, phần này dài và được để lại cho một lượt sau"}
Mọi số dựng được $z$ đều đại số trên $\mathbb{Q}$, và bậc $[\mathbb{Q}(z) : \mathbb{Q}]$ của nó là một lũy thừa của 2.
:::

::: proof
Theo @thm:rcc-tower, có một tháp mở rộng bậc hai $\mathbb{Q} = K_0 \subset \dots \subset K_n$ với $z \in K_n$. Theo công thức tháp, $[K_n : \mathbb{Q}] = 2^n$, một số hữu hạn. Vậy $z$ là đại số, và $\mathbb{Q} \subset \mathbb{Q}(z) \subset K_n$. Theo @cor:fext-degree-divides, $[\mathbb{Q}(z) : \mathbb{Q}]$ chia hết $2^n$. Các ước của $2^n$ là các lũy thừa $2^k$ với $k \leq n$.
:::

Định lý cho một phép kiểm tra chỉ cần một số, đó là bậc. Để chỉ ra rằng $z$ không dựng được, hãy tìm đa thức tối tiểu của nó trên $\mathbb{Q}$, và kiểm tra rằng bậc của đa thức đó không phải là một lũy thừa của 2. Phép kiểm tra cần tính bất khả quy, và A4 đã cho ta các công cụ cho việc đó: nghiệm hữu tỉ với bậc 2 và 3 (@thm:irrt-degree-three), tiêu chuẩn Eisenstein (@thm:irrt-eisenstein), và phép rút gọn modulo một số nguyên tố.

## Gấp đôi khối lập phương

::: theorem thm:rcc-cube (Đa thức bậc ba và khối lập phương) {lean="none: chứng minh dựa vào mối liên hệ giữa các bước dựng bằng thước và compa và các mở rộng bậc hai, phần này dài và được để lại cho một lượt sau"}
(a) Cho $f \in \mathbb{Q}[x]$ có bậc 3 và không có nghiệm trong $\mathbb{Q}$. Khi đó không nghiệm nào của $f$ trong $\mathbb{C}$ là dựng được.

(b) Số $\sqrt[3]{2}$ không dựng được, nên không thể gấp đôi khối lập phương bằng thước và compa.
:::

::: proof
(a) Một đa thức bậc 3 không có nghiệm trong trường của nó là bất khả quy (@thm:irrt-degree-three). Vậy $f$, chia cho hệ số đầu của nó, là đa thức tối tiểu của mỗi nghiệm của nó, và mỗi nghiệm có bậc 3. Vì 3 không phải là một lũy thừa của 2, không nghiệm nào dựng được theo @thm:rcc-wantzel.

(b) Đa thức $x^3 - 2$ không có nghiệm hữu tỉ: theo định lý về nghiệm hữu tỉ, một nghiệm phải là một trong các số $\pm 1, \pm 2$, và không lập phương nào của chúng bằng 2. Theo (a), $\sqrt[3]{2}$ không dựng được. Một khối lập phương thể tích 2 có cạnh $\sqrt[3]{2}$ theo đơn vị của khối lập phương đã cho.
:::

@fig:rcc-cube cho thấy hai khối lập phương. Cạnh đơn vị được cho, và bài toán đòi hỏi cạnh của khối lập phương thứ hai.

::: figure fig:rcc-cube {fig=a5-rcc-cube width=0.7}
Một khối lập phương cạnh 1 và một khối lập phương cạnh $\sqrt[3]{2} \approx 1.26$, có thể tích gấp đôi. Cạnh $\sqrt[3]{2}$ có bậc 3 trên $\mathbb{Q}$, nên nó không nằm ở đỉnh của tháp mở rộng bậc hai nào.
:::

Đây là chứng minh mà S16 đã báo trước cho @thm:cns-impossible (a). Phần (a) của @thm:rcc-cube mạnh hơn một chút, vì nó cho phép hệ số hữu tỉ.

::: example ex:rcc-degree-examples (Bốn số được kiểm tra bằng bậc)
1. $\sqrt 2 + \sqrt 3$ có bậc 4 (@ex:fext-minpoly-sqrt23), một lũy thừa của 2, và nó dựng được theo @prop:rcc-field.
2. $1 + \sqrt[3]{4}$ không dựng được. Nếu nó dựng được, thì $\sqrt[3]{4}$ và $\sqrt[3]{2} = \sqrt[3]{4}^2/2$ cũng dựng được.
3. $\sqrt[6]{2}$ có đa thức tối tiểu $x^6 - 2$, bất khả quy theo tiêu chuẩn Eisenstein tại 2. Bậc 6 của nó không phải là một lũy thừa của 2, nên nó không dựng được. Lưu ý rằng 6 là số chẵn: phép kiểm tra đòi hỏi một lũy thừa của 2, không phải một số chẵn.
4. Nghiệm thực của $x^3 + x + 1$ không dựng được, vì đa thức bậc ba này không có nghiệm hữu tỉ ($\pm 1$ cho 3 và $-1$).
:::

::: pitfall pit:rcc-power-not-enough (Lũy thừa của 2 là cần, không phải đủ)
@thm:rcc-wantzel nói rằng một số dựng được có bậc là một lũy thừa của 2. Nó không nói điều ngược lại. Có những số bậc 4 không dựng được; @sec:rcc-converse đưa ra một số như vậy. Để chứng minh một số là dựng được, hãy chỉ ra một tháp, như trong @thm:rcc-tower.
:::

::: check chk:rcc-degree
1. $\sqrt[4]{3}$ có dựng được không? $\sqrt[5]{3}$ thì sao?
2. Nghiệm thực của $x^3 - 3x + 4$ có dựng được không?
3. Một số $z$ có bậc 12 trên $\mathbb{Q}$. $z$ có thể dựng được không?
:::
