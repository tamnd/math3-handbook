---
title: "Các số hữu tỉ"
source: content/S10-integers-and-rational-numbers/09-rational-numbers/02-the-rational-numbers.md
source_hash: "8c0311c1"
translator: agent
reviewed_by: ""
---

Hãy nhìn lại bốn người kiểm lâm. Ben và Chen viết mực nước thành thương của hai số nguyên, và theo @prop:rq-three-ways, cách viết của Ana bằng cách viết của hai bạn. Dina viết $-0.75$, nhưng $-0.75 = -\tfrac{75}{100} = -\tfrac{3}{4}$, nên số của Dina cũng là một thương của các số nguyên. Số nguyên $-5$ cũng là một thương: $-5 = \tfrac{-5}{1}$. Vậy nhiều số thuộc các loại khác nhau có một điểm chung. Chúng là thương của hai số nguyên. Điều này đặt tên cho một họ số lớn.

::: definition def:rq-rational (Số hữu tỉ) {lean="none: the school definition as a quotient of integers; Mathlib has the type Rat of fractions in lowest terms, and Rat.num_div_den shows that each one is such a quotient"}
Một **số hữu tỉ** là một số bằng thương $\tfrac{a}{b}$ của hai số nguyên $a$ và $b$, với $b$ khác 0. Ta viết $\mathbb{Q}$ cho tập hợp tất cả các số hữu tỉ.
:::

Trong tiếng Anh, từ “rational” (hữu tỉ) đến từ “ratio” (tỉ số): một số hữu tỉ là tỉ số của hai số nguyên. Chữ $\mathbb{Q}$ đến từ “quotient” (thương). Theo @prop:rq-three-ways, ta luôn có thể làm cho mẫu số dương. Vậy mỗi số hữu tỉ là một phân số hoặc số đối của một phân số, và ta có thể rút gọn nó về dạng tối giản.

::: example ex:rq-rational (Các số hữu tỉ)
1. Mọi số nguyên đều là số hữu tỉ: $4 = \tfrac{4}{1}$, $0 = \tfrac{0}{1}$ và $-12 = \tfrac{-12}{1}$.
2. Mọi phân số và mọi phân số âm đều là số hữu tỉ: $\tfrac{2}{3}$, $-\tfrac{7}{3}$.
3. Số thập phân $-2.5$ là số hữu tỉ: $-2.5 = -\tfrac{25}{10} = -\tfrac{5}{2}$.
4. Hỗn số $-1\tfrac{1}{4}$ là số hữu tỉ: $-1\tfrac{1}{4} = -\tfrac{5}{4}$.
5. Một số hữu tỉ có nhiều cách viết: $-\tfrac{1}{2} = \tfrac{-2}{4} = \tfrac{3}{-6} = -0.5$.
:::

@fig:rq-sets cho thấy các họ số mà ta đã biết. Các số tự nhiên nằm trong các số nguyên, và các số nguyên nằm trong các số hữu tỉ.

::: figure fig:rq-sets {fig=s10-rq-sets width=0.75}
Mọi số tự nhiên đều là số nguyên, và mọi số nguyên đều là số hữu tỉ. Các số hữu tỉ còn chứa các phân số và số thập phân nằm giữa các số nguyên, ở cả hai phía của 0.
:::

## Số thập phân hữu hạn

::: proposition prop:rq-decimal-ends (Một số thập phân hữu hạn là số hữu tỉ)
Mọi số thập phân có hữu hạn chữ số, dương hay âm, đều là số hữu tỉ.
:::

::: proof
Lấy một số thập phân có $k$ chữ số sau dấu chấm thập phân. Nhân nó với 10 cho mỗi chữ số đó, tổng cộng $k$ lần. Việc này dời dấu chấm thập phân sang phải $k$ chỗ, nên kết quả là một số nguyên $n$. Vậy số thập phân đó bằng $n$ chia cho tích của $k$ số 10, tức là 10, 100, 1000, và cứ thế. Đây là thương của hai số nguyên. Chẳng hạn, $-0.125 = \tfrac{-125}{1000} = -\tfrac{1}{8}$.
:::

## Số thập phân vô hạn tuần hoàn

Bây giờ hãy đi theo chiều ngược lại, từ phân số sang số thập phân. Chia 1 cho 3 bằng phép chia dài: các chữ số là $0.333\ldots$, và chữ số 3 lặp đi lặp lại. Dấu ba chấm cho biết các chữ số kéo dài mãi mãi. Tương tự, $-\tfrac{2}{11} = -0.181818\ldots$, trong đó khối 18 lặp lại.

::: proposition prop:rq-repeat (Số thập phân của một phân số là hữu hạn hoặc tuần hoàn)
Với các số tự nhiên $a$ và $b$ mà $b$ khác 0, phép chia dài $a$ cho $b$ kết thúc, hoặc các chữ số của nó lặp lại theo một chu kỳ có nhiều nhất $b - 1$ chữ số.
:::

::: proof
Ở mỗi bước của phép chia dài, bạn chia cho $b$, và bạn được một số dư. Số dư luôn là một trong các số $0, 1, \ldots, b - 1$. Nếu một số dư bằng 0, phép chia kết thúc. Nếu không, mỗi số dư là một trong $b - 1$ số $1, \ldots, b - 1$. Vậy sau nhiều nhất $b - 1$ bước, một số dư xuất hiện lần thứ hai. Từ đó, phép chia làm lại đúng các bước như trước, vì mỗi bước chỉ phụ thuộc vào số dư. Vậy các chữ số lặp lại.
:::

Các số thập phân vô hạn tuần hoàn cũng là số hữu tỉ, nhưng chứng minh điều này cần các ý tưởng của những cuốn sách sau. Vậy các số hữu tỉ chính là các số có số thập phân hữu hạn hoặc vô hạn tuần hoàn.

::: example ex:rq-rational-non (Một ví dụ sai)
Hãy nhìn số thập phân $0.101001000100001\ldots$, trong đó các chữ số 1 được ngăn cách bởi một chữ số 0, rồi hai chữ số 0, rồi ba chữ số 0, và cứ thế. Các khối chữ số 0 dài dần, nên số thập phân này không bao giờ kết thúc và không bao giờ lặp lại. Theo @prop:rq-repeat, nó không phải là số thập phân của một số hữu tỉ. Ngoài ra, $\tfrac{3}{0}$ không phải là số hữu tỉ: nó hoàn toàn không phải là một số, như Chương 6 đã chỉ ra.
:::

## Cách làm: số thập phân hữu hạn

::: example ex:rq-method-decimal (Từ số thập phân sang phân số)
Mực nước của hồ vào thứ Sáu là $-1.35$ mét. Viết số này thành phân số tối giản.

Bước 1. Đếm các chữ số sau dấu chấm thập phân. Có 2 chữ số, nên nhân với 100: $-1.35 = \tfrac{-135}{100}$.

Bước 2. Tìm ước chung lớn nhất của 135 và 100. $135 = 3^3 \times 5$ và $100 = 2^2 \times 5^2$, nên $\gcd(135, 100) = 5$.

Bước 3. Chia cả hai số cho 5: $\tfrac{-135}{100} = \tfrac{-27}{20}$.

Bước 4. Vậy $-1.35 = -\tfrac{27}{20} = -1\tfrac{7}{20}$. Kiểm tra: $-27 \div 20 = -1.35$.
:::

::: pitfall pit:rq-dots (Dấu ba chấm rất quan trọng)
Số thập phân $0.333$ kết thúc sau ba chữ số. Nó bằng $\tfrac{333}{1000}$, gần với $\tfrac{1}{3}$ nhưng không bằng nó. Chỉ có $0.333\ldots$, với các chữ số 3 kéo dài mãi mãi, mới bằng $\tfrac{1}{3}$. Máy tính hiện $\tfrac{1}{3}$ thành $0.3333333$, vì nó chỉ có chỗ cho ít chữ số. Màn hình hiện một số gần với đáp số, không phải chính đáp số.
:::

::: check chk:rq-the-rational-numbers
1. Viết $-7$, $0.6$ và $-2\tfrac{2}{3}$ thành thương của hai số nguyên.
2. Viết $-0.45$ thành phân số tối giản.
3. Tìm số thập phân của $-\tfrac{5}{6}$. Nó hữu hạn hay tuần hoàn?
4. Đúng hay sai: mọi số nguyên đều là số hữu tỉ, và mọi số hữu tỉ đều là số nguyên.
:::
