---
title: "Các mã đóng với phép quay"
source: content/D5-coding-theory/06-cyclic-codes/01-cycc-opening.md
source_hash: "8292196f"
translator: agent
reviewed_by: ""
---

Mã Hamming của A1 có các cột của ma trận kiểm tra là các số từ 1 đến 7 viết trong cơ số hai (@eq:hamming-matrix). Theo thứ tự này, $1110000$ là một từ mã, vì $1 + 2 = 3$ khi cộng không nhớ. Từ dịch vòng $0111000$ thì không phải. Một thứ tự tốt hơn cho các cột đến từ một trường.

::: example ex:cycc-seven (Mã Hamming theo thứ tự các lũy thừa)
Lấy $\alpha \in \mathbb{F}_8$ với $\alpha^3 = \alpha + 1$. Viết $a + b\alpha + c\alpha^2$ thành cột $(a, b, c)$. Các lũy thừa $\alpha^0, \dots, \alpha^6$ là bảy cột khác không, và xem như các số, chúng là $1, 2, 4, 3, 6, 7, 5$. Vậy thứ tự này của các cột cho một mã tương đương (@def:lcod-equivalent), với ma trận kiểm tra
$$ H = \begin{bmatrix} 1 & 0 & 0 & 1 & 0 & 1 & 1 \\ 0 & 1 & 0 & 1 & 1 & 1 & 0 \\ 0 & 0 & 1 & 0 & 1 & 1 & 1 \end{bmatrix} . $$ {#eq:cycc-seven-h}
Một từ $(c_0, \dots, c_6)$ là từ mã đúng khi $c_0 + c_1 \alpha + \dots + c_6 \alpha^6 = 0$. Nhân phương trình này với $\alpha$ và dùng $\alpha^7 = 1$. Ta được $c_6 + c_0 \alpha + \dots + c_5 \alpha^6 = 0$. Vậy từ đã quay $(c_6, c_0, \dots, c_5)$ cũng là một từ mã.
:::

Trong chương này, các vị trí được đánh số $0, 1, \dots, n - 1$, và ta đọc chúng theo modulo $n$.

::: definition def:cycc-cyclic (Mã cyclic)
Một mã tuyến tính $C$ độ dài $n$ trên $\mathbb{F}_q$ là một **mã cyclic** khi với mỗi từ mã $(c_0, c_1, \dots, c_{n-1})$, từ dịch vòng $(c_{n-1}, c_0, \dots, c_{n-2})$ cũng là một từ mã.
:::

::: lean def:cycc-cyclic
:::

::: example ex:cycc-first (Mã cyclic và các mã khác)
1. Các mã $\{0\}$ và $\mathbb{F}_q^n$ là mã cyclic. Mã lặp và mã gồm mọi từ có $c_0 + \dots + c_{n-1} = 0$ cũng vậy. Với $q = 2$, mã sau cùng là mã trọng số chẵn.
2. Mã trong @ex:cycc-seven là mã cyclic, nhưng mã Hamming theo thứ tự của A1 thì không. Vậy tính chất này phụ thuộc vào thứ tự của các vị trí.
3. Với $n = 1$, phép dịch vòng không thay đổi gì, nên cả hai mã tuyến tính độ dài 1 đều là mã cyclic.
4. Mã $\{000, 110\}$ là mã tuyến tính nhưng không phải mã cyclic.
:::

## Từ như là đa thức

Ta viết từ $c = (c_0, \dots, c_{n-1})$ thành đa thức $c(x) = c_0 + c_1 x + \dots + c_{n-1} x^{n-1}$ trong $\mathbb{F}_q[x]$. Vị trí của một chữ cái giờ là một số mũ. Tích $x \, c(x) = c_0 x + \dots + c_{n-2} x^{n-1} + c_{n-1} x^n$ là từ dịch vòng nếu ta coi $x^n$ bằng 1. Vậy ta tính toán trong vành thương $R_n = \mathbb{F}_q[x]/(x^n - 1)$.

Theo @thm:pring-division, mỗi lớp trong $R_n$ chứa đúng một đa thức bằng 0 hoặc có bậc nhỏ hơn $n$. Vậy các phần tử của $R_n$ là các từ độ dài $n$, và ta không phân biệt một từ $c$, đa thức $c(x)$ của nó và lớp của nó trong $R_n$. Tích là tích chập của @prop:ffc-convolution.

Trong $R_n$, từ $x \, c(x)$ là từ dịch vòng của $c$, vì
$$ x \, c(x) - c_{n-1} (x^n - 1) = c_{n-1} + c_0 x + \dots + c_{n-2} x^{n-1} . $$ {#eq:cycc-shift}

::: example ex:cycc-product (Một tích trong vành)
Cho $q = 2$ và $n = 7$. Từ $1101000$ là $c(x) = 1 + x + x^3$. Khi đó $x^4 c(x) = x^4 + x^5 + x^7 = 1 + x^4 + x^5$, tức là từ $1000110$.
:::

::: check chk:cycc-opening
1. Mã nhị phân $\{0000, 1010, 0101, 1111\}$ có phải mã cyclic không? Còn mã $\{0000, 1100, 0011, 1111\}$ thì sao?
2. Cho $q = 3$ và $n = 4$. Phần tử $x^3 (1 + 2x)$ của $R_4$ là từ nào?
3. Một mã cyclic độ dài $n$ chứa một từ có trọng số 1. Đó là mã nào?
:::
