---
title: Bài tập
source: content/T1-elementary-number-theory/08-pell/exercises.md
source_hash: "05ceea78"
translator: agent
reviewed_by: ""
---

::: exercise exr:pell-small {level=1}
Tìm nghiệm cơ bản của $x^2 - d y^2 = 1$ với $d = 2, 3, 5, 6, 7$ bằng cách thử $y = 1, 2, 3, \dots$ Sau đó đối chiếu mỗi đáp án với chu kỳ của $\sqrt d$ và @thm:pell-from-cf.
:::

::: exercise exr:pell-next {level=1}
Dùng các nghiệm cơ bản với $d = 2$ và $d = 5$ để tìm ba nghiệm dương tiếp theo của mỗi phương trình.
:::

::: exercise exr:pell-identity {level=1}
Kiểm chứng đẳng thức của @prop:pell-composition bằng cách nhân khai triển. Sau đó hợp thành $(9, 4)$ với chính nó khi $d = 5$, và hợp thành nghiệm $(2, 1)$ của $x^2 - 5y^2 = -1$ với chính nó.
:::

::: exercise exr:pell-13-29 {level=2}
Dùng các khai triển $\sqrt{13} = [3; \overline{1, 1, 1, 1, 6}]$ và $\sqrt{29} = [5; \overline{2, 1, 1, 2, 10}]$ để tìm các nghiệm dương nhỏ nhất của $x^2 - d y^2 = -1$ và $x^2 - d y^2 = 1$ với cả hai giá trị của $d$. Kiểm tra rằng nghiệm thứ hai là bình phương của nghiệm thứ nhất.
:::

::: exercise exr:pell-near-isosceles {level=2}
Tìm mọi tam giác vuông có các cạnh nguyên mà hai cạnh góc vuông là hai số nguyên liên tiếp $a$ và $a + 1$. Chứng tỏ rằng cạnh huyền $c$ thỏa mãn $(2a + 1)^2 - 2c^2 = -1$, và liệt kê bốn tam giác đầu tiên.
:::

::: exercise exr:pell-recurrence-3 {level=2}
Chứng tỏ rằng các nghiệm dương của $x^2 - 3y^2 = 1$ thỏa mãn $x_{n+1} = 4x_n - x_{n-1}$ và $y_{n+1} = 4y_n - y_{n-1}$. Sau đó chứng tỏ rằng $y_n$ chẵn khi và chỉ khi $n$ chẵn.
:::

::: exercise exr:pell-no-negative {level=2}
Chứng tỏ rằng $x^2 - d y^2 = -1$ không có nghiệm với $d = 3, 6, 7, 11, 12, 21, 34$. Với những giá trị nào thì một đồng dư thức là đủ, và với những giá trị nào thì bạn cần đến chu kỳ?
:::

::: exercise exr:pell-brahmagupta-two {level=2}
Quy tắc của Brahmagupta. Giả sử $a^2 - d b^2 = -2$. Chứng tỏ rằng $x = a^2 + 1$ và $y = ab$ là một nghiệm của $x^2 - d y^2 = 1$. Phát biểu và chứng minh quy tắc tương ứng cho $a^2 - d b^2 = 2$. Áp dụng nó cho $9^2 - 83 \cdot 1^2 = -2$, và cho bộ ba $(221, 27, -2)$ của phương pháp chakravala với $d = 67$.
:::

::: exercise exr:pell-classes-3 {level=2}
Chứng tỏ rằng mọi nghiệm của $x^2 - 3y^2 = -2$ đều có dạng $\pm(1 + \sqrt 3)(2 + \sqrt 3)^n$ với một số nguyên $n$. Phương trình $x^2 - 3y^2 = 6$ có bao nhiêu lớp nghiệm?
:::

::: exercise exr:pell-prime-negative {level=3}
Cho $p \equiv 1 \pmod 4$ là số nguyên tố và cho $(x_1, y_1)$ là nghiệm cơ bản của $x^2 - p y^2 = 1$. Chứng tỏ rằng $x_1$ lẻ. Phân tích $(x_1 - 1)(x_1 + 1) = p y_1^2$ và chứng tỏ rằng $x_1 \pm 1 = 2s^2$ và $x_1 \mp 1 = 2p t^2$ với một cách chọn dấu, trong đó $s$ và $t$ là các số nguyên dương. Loại một cách chọn nhờ tính nhỏ nhất của $(x_1, y_1)$, và từ cách chọn còn lại suy ra $s^2 - p t^2 = -1$.
:::

::: exercise exr:pell-chakravala-start {level=3}
Chứng tỏ rằng bộ ba đầu tiên của phương pháp chakravala thỏa mãn $|k| < \sqrt d$. Sau đó chứng tỏ rằng bước của @prop:pell-chakravala cũng cho $\gcd(b', k') = 1$, để có thể thực hiện bước tiếp theo.
:::

::: exercise exr:pell-square-triangular {level=3}
Cho $u_n$ là số tam giác chính phương thứ $n$, với $u_0 = 0$, $u_1 = 1$, $u_2 = 36$. Chứng minh rằng $u_{n+1} = 34u_n - u_{n-1} + 2$. Hãy dùng @ex:pell-triangular và @prop:pell-recurrence.
:::

::: exercise exr:pell-group {level=3}
Cho $\eta$ là nghiệm của $x^2 - d y^2 = -1$ với $\eta > 1$ nhỏ nhất. Chứng minh rằng các nghiệm của $x^2 - d y^2 = \pm 1$ chính là các số $\pm\eta^n$ với $n \in \mathbb{Z}$, và ta có $x^2 - d y^2 = -1$ khi và chỉ khi $n$ lẻ.
:::

::: exercise exr:pell-cattle {level=4 source=lenstra2002}
Hãy theo dõi trình bày của Lenstra về bài toán đàn gia súc. Giải bảy điều kiện tuyến tính và chứng tỏ rằng $4657$ phải chia hết $m$. Suy ra phương trình $h^2 - D t^2 = 1$ của @sec:pell-cattle. Giải thích vì sao nghiệm nhỏ nhất của bài toán đàn gia súc đến từ nghiệm cơ bản của phương trình này. Sau đó giải thích vì sao $u^n$, với $u$ là nghiệm cơ bản ứng với $D_0 = 4729494$, cần $n$ là bội của 2329.
:::

::: exercise exr:pell-williams {level=4 source=williams1965}
Hãy đọc cách Williams, German và Zarnke giải bài toán đàn gia súc năm 1965, và so sánh phương pháp của họ với phương pháp của Amthor như được mô tả trong @sec:pell-cattle. Vì sao chạy liên phân số của $\sqrt D$ qua trọn chu kỳ gồm 203254 số hạng là một kế hoạch tồi? Ước lượng xem một số nguyên có 206545 chữ số thập phân cần bao nhiêu từ 36 bit.
:::

::: exercise exr:pell-table {level=2 compute=true}
Dùng hàm Go `Fundamental` để tính nghiệm cơ bản với mọi số không chính phương $d \leq 1000$. Số $d$ nào cho $x_1$ lớn nhất, và nó có bao nhiêu chữ số? Có bao nhiêu $d \leq 1000$ mà chu kỳ của $\sqrt d$ có độ dài lẻ? So sánh thời gian chạy với `Chakravala`.
:::
