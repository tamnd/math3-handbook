---
title: "Công thức nhân"
source: content/S21-counting-and-probability/08-given-information/03-cnd-product.md
source_hash: "9b170fa3"
translator: agent
reviewed_by: ""
---

Rút hai lá bài từ một cỗ bài, không hoàn lại. Xác suất để cả hai lá đều là lá át là bao nhiêu? Lá thứ nhất là lá át với xác suất $\frac{4}{52}$. Nếu nó là lá át, còn lại 51 lá, và 3 lá trong số đó là lá át. Vì vậy lá thứ hai là lá át với xác suất $\frac{3}{51}$, khi biết lá thứ nhất là lá át. Đáp số là tích $\frac{4}{52} \cdot \frac{3}{51} = \frac{1}{221}$. Mục này chỉ ra tại sao một tích như vậy là đúng.

## Công thức

Nhân cả hai vế của định nghĩa $P(B \mid A)$ với $P(A)$.

::: theorem thm:cnd-product (Công thức nhân)
Với các biến cố $A$ và $B$ có $P(A) > 0$,
$$ P(A \cap B) = P(A) \cdot P(B \mid A). $$
:::

::: proof
Theo định nghĩa, $P(B \mid A) = \frac{P(B \cap A)}{P(A)}$, và $B \cap A = A \cap B$. Nhân với $P(A)$.
:::

Đây là **công thức nhân xác suất**. Nó hữu ích khi phép thử diễn ra theo nhiều giai đoạn. Khi đó $P(A)$ là xác suất của giai đoạn thứ nhất, và $P(B \mid A)$ là xác suất của giai đoạn thứ hai khi ta đã biết giai đoạn thứ nhất. Cả hai số thường dễ thấy, còn xác suất của “$A$ và $B$” thì không.

Với hai lá át, $A$ là “lá thứ nhất là lá át” và $B$ là “lá thứ hai là lá át”. Ta có thể kiểm tra đáp số bằng cách đếm, như trong Chương 7. Có $\binom{52}{2} = 1326$ cặp lá bài đồng khả năng, và $\binom{4}{2} = 6$ cặp trong số đó là hai lá át. Vì vậy xác suất là $\frac{6}{1326} = \frac{1}{221}$, cùng một số.

Trong S13, @ex:tre-no-multiply lấy hai viên bi không hoàn lại từ một túi có 2 viên đỏ và 1 viên xanh. Tích $\frac{2}{3} \cdot \frac{2}{3}$ là sai. Công thức nhân cho tích đúng: sau một viên bi đỏ, 1 trong 2 viên còn lại là màu đỏ, nên $P(\text{hai viên đỏ}) = \frac{2}{3} \cdot \frac{1}{2} = \frac{1}{3}$.

## Sơ đồ cây

Một sơ đồ cây vẽ công thức nhân. Mỗi nhánh của giai đoạn thứ nhất mang xác suất của kết quả của nó. Mỗi nhánh của giai đoạn thứ hai mang một xác suất có điều kiện: xác suất của kết quả của nó, khi biết nhánh dẫn đến nó. Xác suất của một đường đi là tích của các số trên các nhánh của nó.

::: example ex:cnd-bag (Hai viên bi từ một túi)
Một túi có 5 viên bi đỏ và 3 viên bi xanh. Rút hai viên không hoàn lại. @fig:cnd-tree cho thấy cây.

Sau một viên đỏ, còn lại 4 viên đỏ và 3 viên xanh, nên các nhánh mang $\frac{4}{7}$ và $\frac{3}{7}$. Sau một viên xanh, còn lại 5 viên đỏ và 2 viên xanh, nên chúng mang $\frac{5}{7}$ và $\frac{2}{7}$. Bốn đường đi cho
$$ P(\mathrm{RR}) = \frac{5}{8} \cdot \frac{4}{7} = \frac{20}{56}, \quad P(\mathrm{RB}) = \frac{5}{8} \cdot \frac{3}{7} = \frac{15}{56}, \quad P(\mathrm{BR}) = \frac{3}{8} \cdot \frac{5}{7} = \frac{15}{56}, \quad P(\mathrm{BB}) = \frac{3}{8} \cdot \frac{2}{7} = \frac{6}{56}. $$
Bốn đường đi là xung khắc và bao gồm mọi trường hợp, và đúng là $20 + 15 + 15 + 6 = 56$.
:::

::: figure fig:cnd-tree {fig=s21-cnd-tree width=0.75}
Cây của hai lần rút không hoàn lại từ 5 viên bi đỏ và 3 viên bi xanh. Các nhánh của giai đoạn thứ hai mang các xác suất có điều kiện: sau một viên đỏ, 4 trong 7 viên còn lại là màu đỏ. Các tích ở các lá là $\frac{20}{56}$, $\frac{15}{56}$, $\frac{15}{56}$ và $\frac{6}{56}$.
:::

Một số câu hỏi cần hai đường đi trở lên. “Mỗi màu một viên” là RB hoặc BR, nên xác suất của nó là $\frac{15}{56} + \frac{15}{56} = \frac{30}{56} = \frac{15}{28}$. “Viên thứ hai màu đỏ” là RR hoặc BR, nên xác suất của nó là $\frac{20}{56} + \frac{15}{56} = \frac{35}{56} = \frac{5}{8}$. Số này bằng xác suất để viên thứ nhất màu đỏ. @ex:eql-second-card đã tìm ra cùng sự kiện này cho lá thứ hai của một cỗ bài, nhờ tính đối xứng.

## Ba biến cố trở lên

Dùng công thức hai lần. Với ba biến cố có $P(A \cap B) > 0$,
$$ P(A \cap B \cap C) = P(A \cap B) \cdot P(C \mid A \cap B) = P(A) \cdot P(B \mid A) \cdot P(C \mid A \cap B). $$
Mỗi thừa số lấy tất cả các biến cố trước nó làm điều kiện. Điều này cũng đúng với số biến cố bất kỳ, và @exr:cnd-chain chứng minh điều đó.

::: example ex:cnd-hearts (Ba lá cơ)
Rút ba lá bài không hoàn lại. Tìm xác suất để cả ba lá đều là lá cơ.

Lá thứ nhất là lá cơ với xác suất $\frac{13}{52}$. Khi biết điều đó, 12 trong 51 lá còn lại là lá cơ, và khi biết đã có hai lá cơ, 11 trong 50 lá còn lại là lá cơ. Vì vậy
$$ P(\text{ba lá cơ}) = \frac{13}{52} \cdot \frac{12}{51} \cdot \frac{11}{50} = \frac{1716}{132\,600} = \frac{11}{850} \approx 0.013. $$
Phép đếm $\frac{\binom{13}{3}}{\binom{52}{3}} = \frac{286}{22\,100}$ cho cùng một số.
:::

Chứng minh của @thm:eql-birthday cũng là một tích kiểu này. Người thứ hai không trùng ngày sinh nhật thứ nhất với xác suất $\frac{364}{365}$. Khi biết điều đó, người thứ ba không trùng cả hai ngày với xác suất $\frac{363}{365}$, và cứ thế. Tích của các xác suất có điều kiện này là xác suất để mọi ngày sinh nhật đều khác nhau.

::: pitfall pit:cnd-same-factor (Cùng một thừa số mỗi lần)
Khi rút không hoàn lại, các thừa số thay đổi từ giai đoạn này sang giai đoạn khác, vì túi hoặc cỗ bài thay đổi. Một tích như $\frac{13}{52} \cdot \frac{13}{52} \cdot \frac{13}{52}$ là đáp số cho các lần rút có hoàn lại, khi mỗi lá bài được trả lại trước lần rút tiếp theo. Nó cho $\frac{1}{64} \approx 0.016$ với ba lá cơ, chứ không phải $0.013$. Trước khi nhân, hãy hỏi cái gì còn lại sau mỗi giai đoạn.
:::

::: check chk:cnd-product
1. Rút hai lá bài không hoàn lại. Tìm xác suất để cả hai lá đều màu đỏ.
2. Trong @ex:cnd-bag, tìm xác suất để hai viên bi cùng màu.
3. Một hộp có 10 bóng đèn, và 2 bóng trong số đó không sáng. Lấy ra ba bóng không hoàn lại. Tìm xác suất để cả ba bóng đều sáng.
4. $P(A) = 0.4$ và $P(B \mid A) = 0.25$. Tìm $P(A \cap B)$.
:::
