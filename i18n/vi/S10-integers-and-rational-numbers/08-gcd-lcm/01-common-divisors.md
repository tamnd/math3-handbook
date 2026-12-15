---
title: "Ước chung"
source: content/S10-integers-and-rational-numbers/08-gcd-lcm/01-common-divisors.md
source_hash: "4e1e2560"
translator: agent
reviewed_by: ""
---

Các viên gạch ở phần mở đầu cần có cạnh chia hết 12 và chia hết 18. Hãy liệt kê các ước của mỗi số. Các ước của 12 là 1, 2, 3, 4, 6 và 12. Các ước của 18 là 1, 2, 3, 6, 9 và 18. Các số có trong cả hai danh sách là 1, 2, 3 và 6. Đó là các ước chung của 12 và 18, và số lớn nhất là 6. @fig:gcl-divisors cho thấy hai danh sách trong hai vòng tròn chồng lên nhau.

::: figure fig:gcl-divisors {fig=s10-gcl-divisors width=0.55}
Các ước của 12 và các ước của 18. Các ước chung nằm trong phần chung của hai vòng tròn, và số lớn nhất trong chúng là 6.
:::

::: definition def:gcl-gcd (Ước chung lớn nhất) {lean="none: the school definition as the largest common divisor; Mathlib defines Nat.gcd by Euclid's method and proves Nat.dvd_gcd"}
Một ước chung của hai số là một số chia hết cả hai số đó. **Ước chung lớn nhất** của hai số $a$ và $b$ là số lớn nhất trong các ước chung của chúng. Ta viết nó là $\gcd(a, b)$.
:::

Vậy $\gcd(12, 18) = 6$. Hai số bất kỳ luôn có ước chung 1, nên ước chung lớn nhất luôn ít nhất là 1. Khi nó đúng bằng 1, hai số có một tên gọi riêng.

::: definition def:gcl-coprime (Nguyên tố cùng nhau) {lean="none: the school definition; Mathlib has Nat.Coprime a b, which means Nat.gcd a b = 1"}
Hai số $a$ và $b$ là **nguyên tố cùng nhau** khi $\gcd(a, b) = 1$. Nói cách khác, ước chung duy nhất của chúng là 1.
:::

::: example ex:gcl-gcd (Ước chung lớn nhất)
1. $\gcd(8, 12) = 4$: các ước chung là 1, 2 và 4.
2. $\gcd(15, 25) = 5$.
3. $\gcd(7, 21) = 7$, vì 7 chia hết 21. Khi $a$ chia hết $b$, $\gcd(a, b) = a$.
4. $\gcd(8, 9) = 1$, nên 8 và 9 là nguyên tố cùng nhau.
5. Hai số nguyên tố khác nhau luôn nguyên tố cùng nhau. Chẳng hạn, $\gcd(5, 7) = 1$.
:::

::: example ex:gcl-gcd-non (Một ví dụ sai)
Leo nói rằng 8 và 9 không nguyên tố cùng nhau, vì không số nào trong chúng là số nguyên tố. Nhưng “nguyên tố cùng nhau” nói về cặp số, không nói về từng số. Các ước của 8 là 1, 2, 4, 8, và các ước của 9 là 1, 3, 9. Ước chung duy nhất là 1, nên 8 và 9 là nguyên tố cùng nhau. Ngược lại, 6 và 15 không nguyên tố cùng nhau, vì 3 chia hết cả hai số.
:::

## Phân số tối giản

Một phân số là tối giản khi tử số và mẫu số của nó nguyên tố cùng nhau. Để rút gọn một phân số về dạng tối giản, hãy chia tử số và mẫu số cho ước chung lớn nhất của chúng. Chẳng hạn, $\gcd(12, 18) = 6$, nên $\tfrac{12}{18} = \tfrac{12 \div 6}{18 \div 6} = \tfrac{2}{3}$.

::: proposition prop:gcl-simplest (Chia cho ước chung lớn nhất cho dạng tối giản)
Cho $g = \gcd(a, b)$. Khi đó $a \div g$ và $b \div g$ là nguyên tố cùng nhau.
:::

::: proof
Giả sử $a \div g$ và $b \div g$ có một ước chung $d$ lớn hơn 1. Khi đó $a \div g = d \times m$ và $b \div g = d \times n$ với các số $m$ và $n$ nào đó. Vậy $a = (d \times g) \times m$ và $b = (d \times g) \times n$. Khi đó $d \times g$ là một ước chung của $a$ và $b$, và nó lớn hơn $g$. Điều này không thể xảy ra, vì $g$ là ước chung lớn nhất. Vậy $a \div g$ và $b \div g$ là nguyên tố cùng nhau.
:::

## Cách làm: rút gọn về dạng tối giản

::: example ex:gcl-method-simplest (Rút gọn một phân số)
Rút gọn $\tfrac{84}{126}$ về dạng tối giản.

Bước 1. Liệt kê các ước của 84: 1, 2, 3, 4, 6, 7, 12, 14, 21, 28, 42 và 84.

Bước 2. Tìm số lớn nhất trong chúng mà cũng chia hết 126. Thử từ số lớn nhất: 84 không chia hết 126, nhưng $126 = 3 \times 42$. Vậy $\gcd(84, 126) = 42$.

Bước 3. Chia: $84 \div 42 = 2$ và $126 \div 42 = 3$.

Bước 4. Vậy $\tfrac{84}{126} = \tfrac{2}{3}$, và 2 và 3 là nguyên tố cùng nhau.
:::

::: pitfall pit:gcl-greatest (Lớn nhất, không chỉ là chung)
3 là một ước chung của 12 và 18, nhưng nó không phải là ước chung lớn nhất. Nếu bạn chia $\tfrac{12}{18}$ cho 3, bạn được $\tfrac{4}{6}$, chưa phải là phân số tối giản. Hãy tìm ước chung lớn nhất, hoặc rút gọn tiếp cho đến khi tử số và mẫu số nguyên tố cùng nhau.
:::

::: check chk:gcl-common-divisors
1. Liệt kê các ước chung của 24 và 36, và tìm $\gcd(24, 36)$.
2. 14 và 25 có nguyên tố cùng nhau không? 14 và 21 thì sao?
3. Rút gọn $\tfrac{24}{36}$ và $\tfrac{45}{60}$ về dạng tối giản.
4. Một hình chữ nhật 20 nhân 30 đơn vị được lát bằng các viên gạch vuông bằng nhau. Viên gạch lớn nhất có thể là viên nào?
:::
