---
title: "Bội chung"
source: content/S10-integers-and-rational-numbers/08-gcd-lcm/02-common-multiples.md
source_hash: "0d6e52a4"
translator: agent
reviewed_by: ""
---

Hãy quay lại các xe buýt ở phần mở đầu. Xe A rời bến cứ 4 phút một chuyến, và xe B cứ 6 phút một chuyến. Các thời điểm của xe A là các bội của 4, và các thời điểm của xe B là các bội của 6. @fig:gcl-buses cho thấy cả hai trên một trục phút. Các thời điểm có trong cả hai danh sách là 12, 24, 36, và cứ thế. Đó là các bội chung của 4 và 6, và số nhỏ nhất là 12.

::: figure fig:gcl-buses {fig=s10-gcl-buses width=0.85}
Các bước nhảy 4 ở phía trên trục và các bước nhảy 6 ở phía dưới. Chúng gặp nhau tại 12, 24 và 36, các bội chung của 4 và 6.
:::

::: definition def:gcl-lcm (Bội chung nhỏ nhất) {lean="none: the school definition as the smallest common multiple; Mathlib defines Nat.lcm a b as a * b / Nat.gcd a b and proves Nat.lcm_dvd"}
Một bội chung của hai số là một số mà cả hai số đều chia hết. **Bội chung nhỏ nhất** của hai số $a$ và $b$ là số nhỏ nhất lớn hơn 0 trong các bội chung của chúng. Ta viết nó là $\operatorname{lcm}(a, b)$.
:::

Vậy $\operatorname{lcm}(4, 6) = 12$. Tích $a \times b$ luôn là một bội chung, nên bội chung nhỏ nhất không bao giờ lớn hơn $a \times b$. Nhưng nó có thể nhỏ hơn: $4 \times 6 = 24$, còn $\operatorname{lcm}(4, 6) = 12$.

Trong @fig:gcl-buses, tất cả các bội chung 12, 24 và 36 đều là bội của 12. Đây không phải là tình cờ.

::: proposition prop:gcl-multiples-of-lcm (Mọi bội chung đều là bội của bội chung nhỏ nhất)
Cho $L = \operatorname{lcm}(a, b)$. Mọi bội chung của $a$ và $b$ đều là một bội của $L$.
:::

::: proof
Cho $m$ là một bội chung của $a$ và $b$. Chia $m$ cho $L$ có dư: $m = q \times L + r$, trong đó số dư $r$ nhỏ hơn $L$. Cả $m$ và $q \times L$ đều là bội của $a$, nên hiệu $r$ của chúng cũng là một bội của $a$. Tương tự, $r$ là một bội của $b$. Nếu $r$ lớn hơn 0, nó sẽ là một bội chung nhỏ hơn $L$. Điều này không thể xảy ra. Vậy $r = 0$, và $m = q \times L$ là một bội của $L$.
:::

::: example ex:gcl-lcm (Bội chung nhỏ nhất)
1. $\operatorname{lcm}(4, 6) = 12$.
2. $\operatorname{lcm}(12, 18) = 36$: các bội của 18 là 18, 36, 54, ..., và 36 là số đầu tiên mà 12 chia hết.
3. $\operatorname{lcm}(5, 7) = 35$. Với hai số nguyên tố cùng nhau, bội chung nhỏ nhất là tích của chúng.
4. $\operatorname{lcm}(6, 18) = 18$, vì 6 chia hết 18.
5. $\operatorname{lcm}(8, 12) = 24$.
:::

::: example ex:gcl-lcm-non (Một ví dụ sai)
Mia nói rằng bội chung nhỏ nhất của 12 và 18 là $12 \times 18 = 216$. Đúng là 216 là một bội chung. Nhưng 36 là một bội chung nhỏ hơn, nên 216 không phải là bội chung nhỏ nhất. Tích là bội chung nhỏ nhất chỉ khi hai số nguyên tố cùng nhau.
:::

## Mẫu số chung

Để tính $\tfrac{1}{4} + \tfrac{1}{6}$, hãy viết hai phân số với cùng một mẫu số. Bội chung nào của 4 và 6 cũng được, nhưng bội chung nhỏ nhất, 12, giữ cho các số nhỏ: $\tfrac{1}{4} + \tfrac{1}{6} = \tfrac{3}{12} + \tfrac{2}{12} = \tfrac{5}{12}$.

::: example ex:gcl-method-denominator (Cộng với mẫu số chung nhỏ nhất)
Tính $\tfrac{5}{12} + \tfrac{7}{18}$.

Bước 1. Tìm $\operatorname{lcm}(12, 18)$. Các bội của 18 là 18, 36, ..., và 12 chia hết 36. Vậy mẫu số chung là 36.

Bước 2. Viết mỗi phân số với mẫu số 36: $\tfrac{5}{12} = \tfrac{15}{36}$, vì $36 \div 12 = 3$. Và $\tfrac{7}{18} = \tfrac{14}{36}$, vì $36 \div 18 = 2$.

Bước 3. Cộng các tử số: $\tfrac{15}{36} + \tfrac{14}{36} = \tfrac{29}{36}$.

Bước 4. Kiểm tra dạng tối giản: 29 là số nguyên tố và không chia hết 36, nên $\tfrac{29}{36}$ là phân số tối giản.
:::

::: pitfall pit:gcl-mix-up (Ước hay bội?)
Ước chung lớn nhất không bao giờ lớn hơn số nhỏ hơn. Bội chung nhỏ nhất không bao giờ nhỏ hơn số lớn hơn. Với 12 và 18, $\gcd = 6$ và $\operatorname{lcm} = 36$. Nếu câu trả lời của bạn vi phạm các quy tắc này, bạn đã lẫn lộn hai khái niệm. Gạch vừa cả hai cạnh cần một ước. Các thời điểm trùng nhau cần một bội.
:::

::: check chk:gcl-common-multiples
1. Liệt kê ba bội chung đầu tiên của 6 và 8, và tìm $\operatorname{lcm}(6, 8)$.
2. Tìm $\operatorname{lcm}(9, 12)$ và $\operatorname{lcm}(7, 9)$.
3. Tính $\tfrac{3}{8} + \tfrac{5}{12}$ với mẫu số chung nhỏ nhất.
4. Một đèn nháy sáng cứ 10 giây một lần và một đèn khác cứ 15 giây một lần. Bây giờ chúng cùng nháy sáng. Khi nào chúng lại cùng nháy sáng lần tiếp theo?
:::
