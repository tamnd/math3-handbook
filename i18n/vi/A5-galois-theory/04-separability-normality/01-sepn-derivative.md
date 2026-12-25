---
title: Nghiệm bội và đạo hàm
source: content/A5-galois-theory/04-separability-normality/01-sepn-derivative.md
source_hash: "015786bd"
translator: agent
reviewed_by: ""
---

Trong N1, đạo hàm của $x^n$ là $nx^{n-1}$, tìm được như giới hạn của các tỉ sai phân. Với một đa thức, kết quả là một công thức theo các hệ số, và công thức đó có nghĩa trên mọi trường. Ta lấy nó làm định nghĩa.

## Đạo hàm hình thức

::: definition def:sepn-formal-derivative (Đạo hàm hình thức)
Cho $K$ là một trường và $f = a_0 + a_1x + a_2x^2 + \dots + a_nx^n \in K[x]$. **Đạo hàm hình thức** của $f$ là
$$ f' = a_1 + 2a_2x + 3a_3x^2 + \dots + na_nx^{n-1} \in K[x] . $$
Ở đây $ia_i$ nghĩa là $a_i + \dots + a_i$ với $i$ số hạng, tức tích của $a_i$ với phần tử $i \cdot 1$ của $K$.
:::

::: lean def:sepn-formal-derivative
:::

Trên $\mathbb{R}$, đây là đạo hàm của N1, theo quy tắc lũy thừa và tính tuyến tính. Chương 6 của A4 đã dùng cùng định nghĩa này và viết $Df$ (@lem:irrt-squarefree). Đạo hàm hình thức không cần giới hạn, nên nó dùng được trên $\mathbb{F}_p$, nơi giới hạn không có nghĩa gì.

::: proposition prop:sepn-derivative-rules (Các quy tắc của đạo hàm hình thức)
Cho $f, g \in K[x]$, $c \in K$ và $n \geq 1$. Khi đó

1. $(f + g)' = f' + g'$ và $(cf)' = cf'$;
2. $(fg)' = f'g + fg'$;
3. $(f^n)' = nf^{n-1}f'$;
4. $f' = 0$ khi $f$ là hằng.
:::

::: proof
Phần 1 và 4 suy ra từ định nghĩa, từng hệ số một. Cả hai vế của phần 2 tuyến tính theo $f$ khi cố định $g$, và tuyến tính theo $g$ khi cố định $f$. Vậy chỉ cần kiểm tra phần 2 với $f = x^i$ và $g = x^j$. Vế trái là $(i + j)x^{i+j-1}$. Vế phải là $ix^{i-1}x^j + x^ijx^{j-1}$, cũng bằng vậy. Phần 3 suy ra từ phần 2 bằng quy nạp theo $n$: $(f^{n+1})' = (f^n)'f + f^nf' = nf^{n-1}f'f + f^nf' = (n + 1)f^nf'$.
:::

::: lean prop:sepn-derivative-rules
:::

Một số quy tắc của giải tích còn đúng, một số thì không. Bậc của $f'$ là $\deg f - 1$ trong đặc số 0, vì hệ số cao nhất $na_n$ khác 0. Trong đặc số $p$, nhân tử $n$ có thể bằng 0.

::: pitfall pit:sepn-derivative-zero (Một đa thức khác hằng có đạo hàm bằng 0)
Trên $\mathbb{F}_p$, đạo hàm của $x^p$ là $px^{p-1} = 0$. Vậy $f' = 0$ không buộc $f$ là hằng. Trên $\mathbb{F}_5$, đa thức $x^5 + x + 1$ có đạo hàm bằng 1, bậc giảm đi 4. Trên $\mathbb{F}_3$, đa thức $2x^6 + x^3 + 1$ có đạo hàm $12x^5 + 3x^2 = 0$. Một lập luận giải tích kết thúc bằng “$f' = 0$, nên $f$ là hằng” sai ở đây.
:::

## Nghiệm bội

Cho $f \in K[x]$ khác không, cho $L$ là một mở rộng của $K$, và cho $\alpha \in L$ là một nghiệm của $f$. Theo định lý về nghiệm và nhân tử, $x - \alpha$ chia hết $f$ trong $L[x]$. Số $m$ lớn nhất sao cho $(x - \alpha)^m \mid f$ là [[root-multiplicity|bội]] của $\alpha$, như trong S17. Một nghiệm có bội ít nhất 2 là một **nghiệm bội**, và một nghiệm có bội 1 là một nghiệm đơn. Khi đó $f = (x - \alpha)^mg$ với $g \in L[x]$ và $g(\alpha) \neq 0$.

::: theorem thm:sepn-multiple-root (Nghiệm bội và đạo hàm)
Cho $f \in K[x]$ khác không.

1. Một nghiệm $\alpha$ của $f$ trong một mở rộng $L$ là nghiệm bội đúng khi $f'(\alpha) = 0$.
2. Ước chung lớn nhất monic $d = \gcd(f, f')$ là như nhau dù nó được tính trong $K[x]$ hay trong $L[x]$, với mọi mở rộng $L$ của $K$.
3. $f$ có một nghiệm bội trong một mở rộng nào đó của $K$ đúng khi $d \neq 1$. Khi đó các nghiệm bội của $f$ là các nghiệm của $d$.
4. Nếu $K$ có đặc số 0, một nghiệm bội $m$ của $f$ là một nghiệm bội $m - 1$ của $f'$.
:::

::: proof
1. Viết $f = (x - \alpha)^mg$ với $g(\alpha) \neq 0$. Theo @prop:sepn-derivative-rules,
$$ f' = m(x - \alpha)^{m-1}g + (x - \alpha)^mg' = (x - \alpha)^{m-1}\bigl(mg + (x - \alpha)g'\bigr) . $$
Nếu $m = 1$ thì $f'(\alpha) = g(\alpha) \neq 0$. Nếu $m \geq 2$, nhân tử $(x - \alpha)^{m-1}$ cho $f'(\alpha) = 0$.

2. Thuật toán Euclid (@thm:pdiv-euclid) thực hiện các phép chia có dư. Một phép chia hai đa thức trong $K[x]$ cho cùng thương và cùng số dư trong $L[x]$, vì số dư là duy nhất. Vậy thuật toán chạy như nhau trong $K[x]$ và trong $L[x]$, và kết thúc với cùng một ước chung lớn nhất monic.

3. Theo @thm:splf-existence, có một mở rộng $L$ mà trên đó $f$ phân rã. Nếu $\alpha$ là một nghiệm bội trong một mở rộng nào đó, thì theo phần 1, $x - \alpha$ chia hết $f$ và $f'$, nên nó chia hết $d$, và $d \neq 1$. Nếu $d \neq 1$, thì $d$ chia hết $f$, nên $d$ phân rã trên $L$ (@prop:splf-split-factors). Mỗi nghiệm của $d$ là một nghiệm của $f$ và của $f'$, do đó là một nghiệm bội theo phần 1. Cùng lập luận đó cho thấy các nghiệm bội chính là các nghiệm của $d$.

4. Trong công thức của $f'$, nhân tử thứ hai có giá trị $m\,g(\alpha)$ tại $\alpha$. Trong đặc số 0, giá trị này khác 0. Vậy $(x - \alpha)^{m-1}$ chia hết $f'$ còn $(x - \alpha)^m$ thì không.
:::

::: lean thm:sepn-multiple-root
:::

Phần 2 là điều làm cho định lý hữu ích. Để biết $f$ có nghiệm bội hay không, ta không bao giờ phải rời khỏi $K[x]$: thuật toán Euclid trên $f$ và $f'$ trả lời câu hỏi mà không cần có trong tay nghiệm nào.

::: example ex:sepn-gcd (Các nghiệm bội của một đa thức bậc năm)
Cho $f = x^5 - x^4 - 2x^3 + 2x^2 + x - 1$, nên $f' = 5x^4 - 4x^3 - 6x^2 + 4x + 1$. Phép chia cho
$$ f = \Bigl(\tfrac15x - \tfrac{1}{25}\Bigr)f' - \tfrac{24}{25}(x^3 - x^2 - x + 1) , $$
và phép chia tiếp theo có số dư 0, vì $f' = (5x + 1)(x^3 - x^2 - x + 1)$. Vậy $\gcd(f, f') = x^3 - x^2 - x + 1 = (x - 1)^2(x + 1)$. Các nghiệm bội của $f$ là 1 và $-1$. Theo phần 4, chúng có bội 3 và 2, và quả thật $f = (x - 1)^3(x + 1)^2$. @fig:sepn-gcd cho thấy các bậc trong quá trình tính.
:::

::: figure fig:sepn-gcd {fig=a5-sepn-gcd width=0.95}
Thuật toán Euclid trên $f$ và $f'$, vẽ thành các cột có chiều cao bằng bậc. Trái: với $f = (x - 1)^3(x + 1)^2$, các bậc là 5, 4, 3, và số dư $r_1$ được tô bóng có bậc 3 là một bội của ước chung lớn nhất $(x - 1)^2(x + 1)$. Phải: với $f = x^3 - 2$, các bậc là 3, 2, 0. Số dư khác không cuối cùng là một hằng số, nên ước chung lớn nhất bằng 1 và các nghiệm phân biệt.
:::

Ở bên phải của hình, $x^3 - 2$ và $3x^2$ có ước chung lớn nhất bằng 1. Vậy ba căn bậc ba của 2 trong $\mathbb{C}$ phân biệt, điều ta đã biết từ $\sqrt[3]{2}$, $\omega\sqrt[3]{2}$ và $\omega^2\sqrt[3]{2}$. Trên một trường đặc số 3, câu trả lời thay đổi: ở đó $f' = 3x^2 = 0$, và $\gcd(f, 0) = f$.

::: check chk:sepn-derivative
1. Tính đạo hàm hình thức của $x^7 + 3x^3 + x$ trên $\mathbb{F}_7$ và trên $\mathbb{F}_3$.
2. Dùng ước chung lớn nhất với đạo hàm để quyết định $x^3 - 3x - 2$ có nghiệm bội trên $\mathbb{Q}$ hay không.
3. Trên $\mathbb{F}_2$, đa thức $x^2 + 1$ bằng $(x + 1)^2$. Đạo hàm của nó là gì, và phần 1 của @thm:sepn-multiple-root nói gì tại nghiệm 1?
:::
