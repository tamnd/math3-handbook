---
title: "Cây thừa số"
source: content/S10-integers-and-rational-numbers/07-prime-factorization/02-factor-trees.md
source_hash: "327df643"
translator: agent
reviewed_by: ""
---

Tách 84 thành hai thừa số: $84 = 4 \times 21$. Không thừa số nào là số nguyên tố, nên hãy tách chúng tiếp: $4 = 2 \times 2$ và $21 = 3 \times 7$. Bây giờ mọi thừa số đều là số nguyên tố, và $84 = 2 \times 2 \times 3 \times 7$. Hình vẽ các lần tách này trông như một cái cây lộn ngược, với 84 ở trên cùng và các số nguyên tố ở đầu các nhánh.

::: definition def:prm-factor-tree (Cây thừa số) {lean="none: a school diagram; the Lean layer uses the list of prime factors, Nat.primeFactorsList"}
Một **cây thừa số** của một số tự nhiên lớn hơn 1 là một hình vẽ tách số đó thành hai thừa số, cả hai đều lớn hơn 1. Mỗi thừa số không phải là số nguyên tố lại được tách theo cùng cách, cho đến khi mọi đầu nhánh đều là số nguyên tố.
:::

::: definition def:prm-factorization (Phân tích ra thừa số nguyên tố) {lean="none: the school form of Nat.primeFactorsList, with the primes in order and repeated primes as powers"}
**Phân tích ra thừa số nguyên tố** của một số tự nhiên lớn hơn 1 là cách viết số đó thành tích của các số nguyên tố. Ta viết các số nguyên tố theo thứ tự từ nhỏ nhất, và viết một số nguyên tố lặp lại thành một [[power-of-number>|lũy thừa]]: $2 \times 2 \times 2 = 2^3$.
:::

Đọc $2^3$ là “2 mũ 3” hay “2 lập phương”. Nó có nghĩa là $2 \times 2 \times 2 = 8$. Tương tự, $3^2 = 3 \times 3 = 9$ là “3 bình phương”. Chương 10 nói thêm về lũy thừa. Với lũy thừa, hai cây của @fig:prm-opening đều cho
$$360 = 2 \times 2 \times 2 \times 3 \times 3 \times 5 = 2^3 \times 3^2 \times 5.$$
Một số nguyên tố là phân tích ra thừa số nguyên tố của chính nó: phân tích ra thừa số nguyên tố của 97 là 97.

::: proposition prop:prm-tree-ends (Mọi cây thừa số đều dừng)
Mọi số tự nhiên lớn hơn 1 đều là tích của các số nguyên tố. Mọi cây thừa số của số đó đều dừng, và các đầu nhánh của nó là các số nguyên tố.
:::

::: proof
Khi ta tách một số $m$ thành $a \times b$ với $a$ và $b$ lớn hơn 1, cả hai thừa số đều nhỏ hơn $m$. Chẳng hạn, $b$ ít nhất là 2, nên $a$ nhiều nhất là một nửa của $m$. Vậy các số nhỏ dần ở mỗi bước đi xuống một nhánh. Các số tự nhiên lớn hơn 1 không thể nhỏ dần mãi. Vậy mỗi nhánh đều dừng. Một nhánh chỉ dừng ở một số không tách được, và số đó là số nguyên tố. Tích của mọi đầu nhánh là số ở trên cùng, vì mỗi lần tách đều giữ nguyên tích.
:::

## Chia cho số nguyên tố nhỏ nhất

Cái cây không phải là cách duy nhất. Bạn cũng có thể chia liên tiếp cho số nguyên tố nhỏ nhất chia hết số đó, cho đến khi được 1. @fig:prm-ladder cho thấy cách này với 360. Các số nguyên tố ở bên trái là phân tích ra thừa số nguyên tố, đã được sắp theo thứ tự.

::: figure fig:prm-ladder {fig=s10-prm-ladder width=0.35}
Chia liên tiếp cho số nguyên tố nhỏ nhất: $360 \div 2 = 180$, $180 \div 2 = 90$, $90 \div 2 = 45$, $45 \div 3 = 15$, $15 \div 3 = 5$ và $5 \div 5 = 1$. Vậy $360 = 2^3 \times 3^2 \times 5$.
:::

::: example ex:prm-factorization (Phân tích ra thừa số nguyên tố)
1. $60 = 2 \times 30 = 2 \times 2 \times 15 = 2^2 \times 3 \times 5$.
2. $84 = 2^2 \times 3 \times 7$.
3. $500 = 5 \times 100 = 5 \times 4 \times 25 = 2^2 \times 5^3$.
4. $64 = 2^6$.
5. $97 = 97$, vì 97 là số nguyên tố.
:::

::: example ex:prm-factorization-non (Một ví dụ sai)
Mia viết $360 = 4 \times 9 \times 10$. Đây là một tích có giá trị 360. Nhưng 4, 9 và 10 không phải là số nguyên tố, nên đây không phải là phân tích ra thừa số nguyên tố. Mỗi thừa số phải được tách cho đến khi chỉ còn các số nguyên tố: $4 = 2^2$, $9 = 3^2$ và $10 = 2 \times 5$.
:::

## Cách làm với một số bất kỳ

::: example ex:prm-method-factor (Phân tích 756 ra thừa số nguyên tố)
Phân tích 756 ra thừa số nguyên tố.

Bước 1. Chia cho 2 khi còn chia được: $756 \div 2 = 378$, $378 \div 2 = 189$. Số 189 là số lẻ.

Bước 2. Chia cho 3 khi còn chia được: $189 \div 3 = 63$, $63 \div 3 = 21$, $21 \div 3 = 7$.

Bước 3. Số 7 là số nguyên tố. Dừng lại.

Bước 4. Gom các số nguyên tố: hai số 2, ba số 3 và một số 7. Vậy $756 = 2^2 \times 3^3 \times 7$.

Bước 5. Kiểm tra bằng cách nhân ngược lại: $4 \times 27 = 108$ và $108 \times 7 = 756$.
:::

::: pitfall pit:prm-stop-early (Đừng dừng ở một hợp số)
Một cây thừa số kết thúc ở 9, hay 15, hay 51 là chưa xong. Hãy nhìn mọi đầu của mọi nhánh, và hỏi xem nó có phải là số nguyên tố không. Sau đó nhân các số nguyên tố lại, để kiểm tra rằng tích của chúng là số ở trên cùng.
:::

::: check chk:prm-factor-trees
1. Vẽ một cây thừa số của 72, và viết phân tích ra thừa số nguyên tố của 72 bằng lũy thừa.
2. Phân tích 210 và 243 ra thừa số nguyên tố.
3. Tìm số có phân tích ra thừa số nguyên tố là $2^3 \times 5^2$.
4. Cây của 90 mà Ben vẽ kết thúc với 2, 5 và 9. Có gì sai? Hãy sửa lại.
:::
