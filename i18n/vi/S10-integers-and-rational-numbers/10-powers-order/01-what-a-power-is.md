---
title: "Lũy thừa là gì"
source: content/S10-integers-and-rational-numbers/10-powers-order/01-what-a-power-is.md
source_hash: "89d795ed"
translator: agent
reviewed_by: ""
---

Các tế bào ở phần mở đầu tăng gấp đôi sau mỗi giờ. Sau 5 giờ, số tế bào là $2 \times 2 \times 2 \times 2 \times 2$, một tích của năm thừa số đều bằng 2. Một hàng thừa số bằng nhau thì viết dài và dễ đếm nhầm. Vì vậy ta viết thừa số một lần, rồi viết số các thừa số nhỏ và cao ở bên phải nó.

::: definition def:pwr-power (Lũy thừa, cơ số và số mũ) {lean="none: the school definition as a repeated product for a whole exponent of at least 1; Mathlib defines Monoid.npow by recursion, with pow_succ"}
Cho $a$ là một số và $n$ là một số tự nhiên với $n \ge 1$. **Lũy thừa** $a^{n}$ là tích của $n$ thừa số, mỗi thừa số bằng $a$:
$$a^{n} = a \times a \times \cdots \times a \quad (n \text{ thừa số}).$$
Số $a$ là **cơ số** của lũy thừa, và $n$ là **số mũ**. Với $n = 1$, tích có một thừa số, nên $a^{1} = a$.
:::

Ta đọc $2^{5}$ là “2 mũ 5” hoặc “lũy thừa bậc 5 của 2”. Một lũy thừa có số mũ 2 là một bình phương, và một lũy thừa có số mũ 3 là một lập phương. Các tên gọi này đến từ hình học, như @fig:pwr-square-cube cho thấy. Một hình vuông cạnh 4 có $4^{2} = 16$ ô vuông đơn vị, và một hình lập phương cạnh 2 có $2^{3} = 8$ hình lập phương đơn vị.

::: figure fig:pwr-square-cube {fig=s10-pwr-square-cube width=0.6}
Trái: một hình vuông cạnh 4 chứa $4 \times 4 = 4^{2} = 16$ ô vuông đơn vị. Phải: một hình lập phương cạnh 2 chứa $2 \times 2 \times 2 = 2^{3} = 8$ hình lập phương đơn vị.
:::

::: example ex:pwr-power (Các lũy thừa)
1. $2^{5} = 2 \times 2 \times 2 \times 2 \times 2 = 32$. Cơ số là 2 và số mũ là 5.
2. $5^{2} = 5 \times 5 = 25$, “5 bình phương”.
3. $3^{4} = 3 \times 3 \times 3 \times 3 = 81$.
4. $1^{7} = 1$: mọi lũy thừa của 1 đều bằng 1.
5. $0^{3} = 0 \times 0 \times 0 = 0$.
6. $(\tfrac{1}{2})^{3} = \tfrac{1}{2} \times \tfrac{1}{2} \times \tfrac{1}{2} = \tfrac{1}{8}$.
:::

::: example ex:pwr-power-non (Một ví dụ sai)
Leo viết $2^{5} = 10$. Bạn ấy nhân cơ số với số mũ. Nhưng $2 \times 5$ là tổng của năm số 2, còn $2^{5}$ là tích của năm số 2. Tích đó là $2 \times 2 \times 2 \times 2 \times 2 = 32$, không phải 10.
:::

## Lũy thừa của 10

Các lũy thừa của 10 rất dễ viết: $10^{1} = 10$, $10^{2} = 100$, $10^{3} = 1000$, và $10^{6}$ là một triệu. Ta dùng chúng cho các số đo lớn. Một ki-lô-mét là $10^{3}$ mét, và một ki-lô-mét vuông là $10^{6}$ mét vuông.

::: proposition prop:pwr-ten (Lũy thừa của 10)
Với mọi số tự nhiên $n \ge 1$, số $10^{n}$ được viết bằng chữ số 1 theo sau là $n$ chữ số 0. Với các số tự nhiên $m$ và $n$ lớn hơn hoặc bằng 1, $10^{m} \times 10^{n} = 10^{m + n}$.
:::

::: proof
Để nhân một số tự nhiên với 10, ta viết thêm một chữ số 0 vào cuối nó. Lũy thừa $10^{n}$ bắt đầu từ 1 và nhân với 10 tổng cộng $n$ lần, nên nó viết $n$ chữ số 0 sau chữ số 1. Với phần thứ hai, $10^{m} \times 10^{n}$ là một tích gồm $m$ thừa số 10 rồi thêm $n$ thừa số 10 nữa. Tất cả là $m + n$ thừa số 10, tức là $10^{m + n}$.
:::

Cách đếm này đúng với mọi cơ số: $a^{m} \times a^{n} = a^{m + n}$, vì $m$ thừa số $a$ và $n$ thừa số $a$ tạo thành $m + n$ thừa số $a$. Chẳng hạn, $2^{3} \times 2^{2} = 2^{5} = 32$. S15 nghiên cứu quy tắc này và các quy tắc khác về số mũ.

## Cách làm: tính một lũy thừa

::: example ex:pwr-method-power (Tính một lũy thừa từng bước)
Tìm $3^{5}$ mà không dùng máy tính bỏ túi.

Bước 1. Viết tích: $3^{5} = 3 \times 3 \times 3 \times 3 \times 3$.

Bước 2. Nhân từ trái sang, mỗi lần một thừa số: $3 \times 3 = 9$, rồi $9 \times 3 = 27$, rồi $27 \times 3 = 81$.

Bước 3. Nhân với thừa số cuối cùng: $81 \times 3 = 243$.

Bước 4. Đếm các thừa số để kiểm tra: bạn đã nhân với 3 bốn lần sau số 3 đầu tiên, nên có năm thừa số. Vậy $3^{5} = 243$.
:::

Mỗi lũy thừa bằng lũy thừa đứng trước nó nhân với cơ số: $3^{5} = 3^{4} \times 3$. Vì vậy một bảng lũy thừa tăng rất nhanh. Các lũy thừa của 2 là 2, 4, 8, 16, 32, 64, 128, 256, 512 và 1024.

::: pitfall pit:pwr-swap (Không được đổi chỗ cơ số và số mũ)
$2^{3} = 8$ nhưng $3^{2} = 9$. Trong một lũy thừa, cơ số và số mũ có vai trò khác nhau, nên bạn không thể đổi chỗ chúng. Ngoại lệ duy nhất trong các số nhỏ là $2^{4} = 16 = 4^{2}$.
:::

::: check chk:pwr-what-a-power-is
1. Viết dưới dạng lũy thừa: $7 \times 7 \times 7$, và $\tfrac{2}{3} \times \tfrac{2}{3}$.
2. Tìm $2^{6}$, $4^{3}$ và $10^{5}$.
3. Gọi tên cơ số và số mũ của $9^{4}$.
4. Số nào lớn hơn: $2^{10}$ hay $10^{3}$?
:::
