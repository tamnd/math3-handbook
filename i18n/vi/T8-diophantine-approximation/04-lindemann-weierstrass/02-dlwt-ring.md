---
title: "Các tổng của hàm mũ tạo thành một vành"
source: content/T8-diophantine-approximation/04-lindemann-weierstrass/02-dlwt-ring.md
source_hash: "d6a23c15"
translator: agent
reviewed_by: ""
---

Ta muốn nhân một hệ thức với các liên hợp của nó. Sau đó, hệ thức mới có còn nói lên điều gì không? Tích của hai số khác không thì khác không, nhưng một trong các thừa số của ta là một số mà ta giả sử bằng không. Có thể mọi số hạng của tích đã khai triển đều triệt tiêu, và ta chỉ còn $0 = 0$. Để loại trừ điều này, ta cần xét các tổng trước khi chúng có giá trị.

## Tổng hình thức và giá trị của chúng

::: definition def:dlwt-ring (Tổng hình thức của các hàm mũ)
Với mỗi số phức $\alpha$, ta lấy một ký hiệu $[\alpha]$. Một *tổng hình thức* là một tổng hữu hạn
$$ A = \beta_1[\alpha_1] + \dots + \beta_n[\alpha_n] $$
với các số mũ phân biệt $\alpha_i \in \mathbb{C}$ và các hệ số $\beta_i \in \mathbb{C}$. Ta có thể thêm vào hoặc bỏ đi các số hạng có hệ số $0$. Hai tổng hình thức bằng nhau nếu mỗi số mũ có cùng hệ số trong cả hai. Tập $\mathcal{E}$ các tổng hình thức là một vành với phép cộng các hệ số và với tích $[\alpha][\alpha'] = [\alpha + \alpha']$, được mở rộng lên các tổng bằng luật phân phối. *Giá trị* của $A$ là số phức
$$ \operatorname{ev}(A) = \beta_1e^{\alpha_1} + \dots + \beta_ne^{\alpha_n} . $$
:::

Phần tử đơn vị của $\mathcal{E}$ là $[0]$, và ta viết $\beta$ thay cho $\beta[0]$. Các tiên đề của vành suy ra từ các quy tắc của phép cộng trong $\mathbb{C}$. Trong đại số, $\mathcal{E}$ được gọi là vành nhóm của nhóm cộng $\mathbb{C}$. Hệ số của $\gamma$ trong một tích $AA'$ là tổng của mọi $\beta_i\beta'_j$ với $\alpha_i + \alpha'_j = \gamma$.

Từ $e^{\alpha+\alpha'} = e^\alpha e^{\alpha'}$ (@thm:cps-exp-add), ta được
$$ \operatorname{ev}(A + A') = \operatorname{ev}(A) + \operatorname{ev}(A'), \qquad \operatorname{ev}(AA') = \operatorname{ev}(A)\operatorname{ev}(A') . $$ {#eq:dlwt-value}
Vậy $\operatorname{ev} \colon \mathcal{E} \to \mathbb{C}$ là một đồng cấu vành.

Một **tổng các hàm mũ với hệ số đại số** là giá trị của một tổng hình thức có mọi hệ số và mọi số mũ là số đại số. Các tổng hình thức có tính chất này cũng tạo thành một vành, vì $\overline{\mathbb{Q}}$ là một trường. Trên vành nhỏ hơn này, @thm:dlwt-linear nói rằng $\operatorname{ev}(A) = 0$ chỉ khi $A = 0$. Đây là một phát biểu về các số, và nó cần đến giải tích. Bổ đề mà ta chứng minh bây giờ là một phát biểu về các tổng hình thức, và nó dễ.

::: example ex:dlwt-product (Một tích có triệt tiêu)
Nhân $[0] + [\sqrt2] + [-\sqrt2]$ với $[\sqrt2] - [0]$. Sáu tích nằm trong @fig:dlwt-product. Hai cặp ô triệt tiêu nhau, và kết quả là $[2\sqrt2] - [-\sqrt2]$. Các giá trị là $5.3563\ldots$, $3.1132\ldots$ và tích của chúng $16.6757\ldots = e^{2\sqrt2} - e^{-\sqrt2}$.
:::

::: figure fig:dlwt-product {fig=t8-dlwt-product width=0.8}
Tích của hai tổng hình thức dưới dạng một bảng. Một hàng và một cột cho tổng các số mũ của chúng và tích các hệ số của chúng. Các ô có cùng dấu triệt tiêu nhau. Hai ô tô nền là những ô còn lại.
:::

::: pitfall pit:dlwt-value-zero (Một tổng hình thức khác không có thể có giá trị bằng không)
Tổng hình thức $[i\pi] + [0]$ khác không, vì nó có hệ số $1$ tại hai số mũ. Giá trị của nó là $e^{i\pi} + 1 = 0$. Vậy $\operatorname{ev}$ không đơn ánh trên toàn bộ $\mathcal{E}$. Định lý nói rằng nó đơn ánh nếu các số mũ và các hệ số là số đại số. Từ “giá trị bằng không”, ta không được kết luận “tổng hình thức bằng không”, và làm vậy tức là đã giả sử định lý.
:::

## Một thứ tự tương thích với phép cộng

Tích của hai đa thức khác không thì khác không, vì tích của các hạng tử cao nhất không có gì để triệt tiêu. Để dùng cùng lập luận ở đây, ta cần nói số mũ nào là số mũ cao nhất.

::: lemma lem:dlwt-order (Một thứ tự trên các số phức) {lean="none: Mathlib has the order as the lexicographic order of a product"}
Với các số phức, ký hiệu $z \prec w$ có nghĩa là $\operatorname{Re}z < \operatorname{Re}w$, hoặc là $\operatorname{Re}z = \operatorname{Re}w$ và $\operatorname{Im}z < \operatorname{Im}w$.

1. Với mọi $z, w$, đúng một trong ba điều $z \prec w$, $z = w$, $w \prec z$ xảy ra, và $z \prec w \prec u$ suy ra $z \prec u$.
2. Nếu $z \prec w$, thì $z + u \prec w + u$ với mọi $u$.
3. Nếu $z \preceq w$ và $z' \preceq w'$, thì $z + z' \preceq w + w'$, và đẳng thức chỉ xảy ra khi $z = w$ và $z' = w'$.
:::

Ở đây, $z \preceq w$ có nghĩa là $z \prec w$ hoặc $z = w$.

::: proof
(1) So sánh các phần thực, và nếu chúng bằng nhau thì so sánh các phần ảo. Cả hai phép so sánh đều là so sánh các số thực, và ở đó các quy tắc này đúng. (2) Khi cộng thêm $u$, ta cộng cùng một số thực vào cả hai phần thực và cùng một số thực vào cả hai phần ảo. Vậy mỗi phép so sánh có cùng kết quả như trước. (3) Theo phần 2, $z + z' \preceq w + z' \preceq w + w'$. Nếu $z \prec w$ hoặc $z' \prec w'$, thì một trong hai bước là ngặt, và theo phần 1 các tổng khác nhau.
:::

Thứ tự này được lập ra cho các tổng. Nó không tương thích với các tích: ta có $0 \prec i$, nhưng $i \cdot i = -1 \prec 0$. Trường $\mathbb{C}$ không có thứ tự nào tương thích với cả hai phép toán, và ta cũng không cần đến một thứ tự như vậy.

Với $A \neq 0$, gọi *số mũ cao nhất* của $A$ là số mũ lớn nhất có hệ số khác không, theo thứ tự $\prec$. Nó tồn tại vì $A$ có hữu hạn số hạng.

::: lemma lem:dlwt-no-zero-divisors (Không có ước của không) {lean="none: exercise exr:dlwt-lean proves it"}
Cho $A, A' \in \mathcal{E}$ khác không, với các số mũ cao nhất $\lambda$ và $\lambda'$. Khi đó $AA' \neq 0$, và số mũ cao nhất của nó là $\lambda + \lambda'$. Vậy một tích của hữu hạn tổng hình thức khác không thì khác không.
:::

::: proof
Gọi $\alpha$ là một số mũ của $A$ và $\alpha'$ là một số mũ của $A'$, cả hai đều có hệ số khác không. Khi đó $\alpha \preceq \lambda$ và $\alpha' \preceq \lambda'$. Theo @lem:dlwt-order, $\alpha + \alpha' \preceq \lambda + \lambda'$, và đẳng thức chỉ xảy ra khi $\alpha = \lambda$ và $\alpha' = \lambda'$. Vậy đúng một tích các số hạng đóng góp vào số mũ $\lambda + \lambda'$. Hệ số của nó là tích của hai số phức khác không. Mọi số mũ khác của $AA'$ đều nhỏ hơn. Câu cuối cùng suy ra bằng quy nạp.
:::

@fig:dlwt-order minh họa bổ đề với hai tổng hình thức. Hai cặp số mũ có thể có cùng một tổng, và khi đó các hệ số có thể triệt tiêu. Số mũ cao nhất thì không gặp điều này.

::: figure fig:dlwt-order {fig=t8-dlwt-order width=0.9}
Bên trái: các số mũ của $A$ (chấm tròn) và của $A'$ (hình vuông) trong @ex:dlwt-leading, với các số mũ cao nhất được tô màu. Bên phải: các tổng của một số mũ từ mỗi bên. Điểm rỗng được đạt tới hai lần. Điểm tô màu là số mũ cao nhất của $AA'$ và được đạt tới một lần. Trong hai điểm có phần thực lớn nhất, điểm ở trên là số mũ cao nhất.
:::

::: example ex:dlwt-leading (Các tổng của hình vẽ)
Đặt $A = [1+i] - [1-i] + [0]$ và $A' = [i] + [-i]$. Các số mũ cao nhất là $1 + i$ và $i$. Số mũ $1$ được đạt tới dưới dạng $(1+i) + (-i)$ với hệ số $1$ và dưới dạng $(1-i) + i$ với hệ số $-1$, nên nó triệt tiêu. Ta được $AA' = [1+2i] - [1-2i] + [i] + [-i]$. Số mũ cao nhất là $1 + 2i = (1+i) + i$, với hệ số $1 \cdot 1$.
:::

::: check chk:dlwt-ring
1. Tính $([\sqrt2] - [0])([\sqrt2] + [0])$, và so sánh các giá trị của hai vế.
2. Sắp xếp $2$, $1 + 5i$, $2 - i$, $1 - 5i$ từ nhỏ nhất đến lớn nhất.
3. Cho $AA' = [0]$. Chứng tỏ rằng $A$ chỉ có một số hạng. (Hãy nhìn cả các số mũ nhỏ nhất.)
:::
