---
title: "Hai phương trình"
source: content/T2-algebraic-number-theory/03-ideal-factorization/08-idfn-equations.md
source_hash: "ed2b2d86"
translator: agent
reviewed_by: ""
---

Ta trở lại với các phương trình của @sec:idfn-opening. Bây giờ chứng minh có dạng đúng: phân tích các iđêan, lấy một căn bậc ba ở đó, và hỏi lớp của nó.

::: proposition prop:idfn-two-equations (Hai phương trình) {lean="none: hai phương trình Diophantus cần các nhóm lớp của các trường bậc hai cho -5 và -26, mà Mathlib không tính"}
1. Phương trình $y^2 + 5 = x^3$ không có nghiệm nguyên.
2. Cho $x, y$ là các số nguyên với $y^2 + 26 = x^3$. Khi đó $(y + \sqrt{-26}) = \mathfrak{a}^3$ với một iđêan $\mathfrak{a}$ của $\mathbb{Z}[\sqrt{-26}]$ có chuẩn $x$, và $\mathfrak{a}$ thuộc lớp của $(1)$, $\mathfrak{q}$ hoặc $\mathfrak{q}'$. Các nghiệm mà $\mathfrak{a}$ là iđêan chính là $(35, 207)$ và $(35, -207)$. Với $(3, 1)$ và $(3, -1)$ iđêan $\mathfrak{a}$ là $\mathfrak{q}$ và $\mathfrak{q}'$.
:::

::: proof
Cho $d = 5$ hoặc $d = 26$, cho $R = \mathbb{Z}[\sqrt{-d}]$, và cho $y^2 + d = x^3$. Đặt $\delta = y + \sqrt{-d}$ và $\delta' = y - \sqrt{-d}$, nên $\delta\delta' = x^3$.

Trước hết ta chứng tỏ rằng $(\delta)$ và $(\delta')$ nguyên tố cùng nhau. Một nguyên tố $\mathfrak{p}$ chia hết cả hai thì chứa $x$ và $\delta - \delta' = 2\sqrt{-d}$. Vậy số nguyên tố $p$ trong $\mathfrak{p}$ chia hết $x$, và nó chia hết $\operatorname{N}(2\sqrt{-d}) = 4d$. Cho $p = 2$. Khi đó $8 \mid x^3$, nên $y^2 \equiv -d \pmod 4$. Nhưng $-5 \equiv 3$ và $-26 \equiv 2 \pmod 4$ không phải là số chính phương. Cho $p$ lẻ. Khi đó $p = 5$ hoặc $p = 13$, và $p$ chia hết $y^2 = x^3 - d$, nên $p^2$ chia hết $x^3 - y^2 = d$. Điều này sai.

Theo @prop:idfn-product-power, $(\delta) = \mathfrak{a}^3$ với một iđêan $\mathfrak{a}$ của $R$. Chuẩn của nó thỏa mãn $(\operatorname{N}\mathfrak{a})^3 = \operatorname{N}(\delta) = x^3$, nên $\operatorname{N}\mathfrak{a} = x$. Lớp của $\mathfrak{a}$ thỏa mãn $[\mathfrak{a}]^3 = 1$.

Giả sử $\mathfrak{a} = (\varepsilon)$ là iđêan chính. Khi đó $\delta = \pm\varepsilon^3$, vì $\pm 1$ là các phần tử khả nghịch duy nhất của $R$ (@ex:nfld-quadratic-units). Vì $-1 = (-1)^3$, ta có thể chọn $\varepsilon = a + b\sqrt{-d}$ với $\delta = \varepsilon^3$. Các hệ số của $\sqrt{-d}$ cho
$$ b\,(3a^2 - db^2) = 1 , $$ {#eq:idfn-coefficient}
nên $b = \pm 1$ và $3a^2 = d \pm 1$ với cùng dấu.

1. Với $d = 5$ nhóm lớp có cấp $2$ (A7, @prop:dede-class-z-sqrt-5). Theo @lem:idfn-power-principal, $\mathfrak{a}$ là iđêan chính. Nhưng $3a^2 = 6$ và $3a^2 = 4$ không có nghiệm nguyên. Vậy không có nghiệm $(x, y)$ nào.
2. Với $d = 26$ lớp của $\mathfrak{a}$ là $1$, $[\mathfrak{q}]$ hoặc $[\mathfrak{q}']$ theo @prop:idfn-class-26. Nếu $\mathfrak{a}$ là iđêan chính, thì $3a^2 = 27$ với $b = 1$, hoặc $3a^2 = 25$, điều không thể xảy ra. Vậy $a = \pm 3$, $x = a^2 + 26 = 35$ và $y = a^3 - 78a = \mp 207$. Ngược lại, cả hai cặp là nghiệm của phương trình, và $\mathfrak{a}$ là iđêan chính $(\pm 3 + \sqrt{-26})$. Phát biểu cuối cùng là $\mathfrak{q}^3 = (1 + \sqrt{-26})$ và liên hợp của nó, sai khác phần tử khả nghịch $-1$.
:::

Nghiệm $(3, 1)$ đã bị thiếu vì iđêan $\mathfrak{q}$ của nó nằm trong một lớp khác. Không có lớp như vậy với $-5$, vì một nhóm cấp $2$ không có phần tử cấp $3$.

## Chỗ phương pháp dừng lại

Có thêm nghiệm nào với $\mathfrak{a} \sim \mathfrak{q}$ hoặc $\mathfrak{a} \sim \mathfrak{q}'$ không? Phép liên hợp đổi $y$ thành $-y$ và đổi chỗ hai lớp. Vậy cho $\mathfrak{a} \sim \mathfrak{q}$. Theo @lem:idfn-conjugate, $\mathfrak{a}\mathfrak{q}'$ là iđêan chính, với một phần tử sinh $\gamma$. Số $\gamma$ thuộc $\mathfrak{q}' = \mathbb{Z}3 + \mathbb{Z}\beta'$, nên $\gamma = 3s + t\beta'$ với các số nguyên $s, t$. Từ
$$ (\gamma)^3 = \mathfrak{a}^3\mathfrak{q}'^3 = (y + \sqrt{-26})(\beta') $$
ta được $\gamma^3 = (y + \sqrt{-26})\beta'$, sau khi đổi dấu của $\gamma$ nếu cần. Ta khai triển $\gamma^3$ và chia cho $\beta'$:
$$ \frac{\gamma^3}{\beta'} = (s^3 + 27s^2t + 9st^2 - 25t^3) + (s^3 - 9st^2 - 2t^3)\sqrt{-26} . $$
Vậy các nghiệm trong lớp này ứng với các nghiệm nguyên của
$$ s^3 - 9st^2 - 2t^3 = 1 , $$ {#eq:idfn-thue}
với $x = \operatorname{N}(\gamma)/3 = 3s^2 + 2st + 9t^2$. Cặp $(s, t) = (1, 0)$ cho $(x, y) = (3, 1)$.

@eq:idfn-thue là một phương trình trong một trường bậc ba. Đa thức $x^3 - 9x - 2$ không có nghiệm nào trong các ước $\pm 1, \pm 2$ của hệ số tự do của nó, nên nó bất khả quy. Cho $\theta$ là một nghiệm, như trong @eq:idfn-theta. Tích của $s - t\sigma(\theta)$ trên ba phép nhúng $\sigma$ của $\mathbb{Q}(\theta)$ là $s^3 - 9st^2 - 2t^3$. Vậy @eq:idfn-thue hỏi về các phần tử khả nghịch có chuẩn $1$ dạng $s - t\theta$. Chương 7 mô tả mọi phần tử khả nghịch của một trường như vậy, nhưng có vô hạn phần tử, và để tìm những phần tử không có số hạng $\theta^2$ cần các phương pháp vượt ra ngoài cuốn sách này.

::: remark rem:idfn-all-solutions (Câu trả lời đầy đủ)
Phương trình $y^2 + 26 = x^3$ không có nghiệm nguyên nào khác ngoài $(3, \pm 1)$ và $(35, \pm 207)$. Ta phát biểu điều này mà không chứng minh. Gebel, Pethő và Zimmer đã tìm mọi nghiệm nguyên của $y^2 = x^3 + k$ với mọi $k$ có $0 < \lvert k \rvert \leq 10000$, bằng lý thuyết các đường cong eliptic [@gebelpethozimmer1998].
:::

Điều này khép lại câu hỏi của Chương 1. Chứng minh đầu tiên ở đó tìm ra các số chính phương mà iđêan của chúng có phần tử sinh, và nhóm lớp giải thích số còn lại. Trong @exr:idfn-minus-13 cùng chứng minh đó giải trọn vẹn $y^2 + 13 = x^3$, vì nhóm lớp có cấp $2$. Chương 6 xét mọi phương trình $y^2 + d = x^3$ thuộc loại này cùng một lúc.

::: check chk:idfn-equations
1. Chứng minh của @prop:idfn-two-equations dùng ở đâu việc $y^2 + d$ là một lập phương chứ không phải là một bình phương?
2. Vì sao bước nguyên tố cùng nhau thất bại với $d = 7$? Phương trình $y^2 + 7 = x^3$ có nghiệm $(2, 1)$.
3. Cho $(x, y) = (35, 207)$. Tìm $\varepsilon$ với $\varepsilon^3 = 207 + \sqrt{-26}$ và kiểm tra chuẩn của nó.
:::
