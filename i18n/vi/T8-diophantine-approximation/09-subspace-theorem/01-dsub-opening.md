---
title: "Vô hạn nghiệm, nhưng trong ít mặt phẳng"
source: content/T8-diophantine-approximation/09-subspace-theorem/01-dsub-opening.md
source_hash: "5920f66f"
translator: agent
reviewed_by: ""
---

Định lý Roth về xấp xỉ (@thm:drot-roth) nói rằng $\lvert q\alpha - p\rvert\cdot\lvert q\rvert < \lvert q\rvert^{-\delta}$ chỉ có hữu hạn nghiệm. Vế trái là tích của hai dạng tuyến tính theo $(q, p)$. Chương này nói về tích của $n$ dạng với $n$ biến.

## Ba dạng

Gọi $L_1$, $L_2$ và $L_3$ là các dạng $x + \sqrt2\,y + \sqrt3\,z$, $x + \sqrt2\,y - \sqrt3\,z$ và $x - \sqrt2\,y - \sqrt3\,z$. Định thức của chúng là $-4\sqrt6$, nên chúng độc lập tuyến tính. Với một điểm nguyên $u = (x, y, z)$, ta viết $\lvert u\rvert = \max(\lvert x\rvert, \lvert y\rvert, \lvert z\rvert)$.

::: example ex:dsub-three-forms (Ba mặt phẳng có các tích nhỏ)
Trên mặt phẳng $z = 0$, tích là $L_1L_2L_3 = (x + \sqrt2\,y)^2(x - \sqrt2\,y) = (x^2 - 2y^2)(x + \sqrt2\,y)$. Các nghiệm của $x^2 - 2y^2 = 1$ với $y < 0$ cho $x + \sqrt2\,y = 1/(x - \sqrt2\,y) \approx 1/(2x)$.

| điểm $u$ | $L_1L_2L_3(u)$ | $\lvert u\rvert\,L_1L_2L_3(u)$ |
| --- | --- | --- |
| $(3, -2, 0)$ | $0.17157\ldots$ | $0.51471\ldots$ |
| $(17, -12, 0)$ | $0.029437\ldots$ | $0.50043\ldots$ |
| $(2, 0, 1)$ | $0.26794\ldots$ | $0.53589\ldots$ |
| $(0, 11, -9)$ | $-0.032108\ldots$ | $-0.35318\ldots$ |

Trên $y = 0$, tích là $(x^2 - 3z^2)(x - \sqrt3\,z)$, và trên $x = 0$, tích là $-(2y^2 - 3z^2)(\sqrt2\,y + \sqrt3\,z)$. Các nghiệm của $x^2 - 3z^2 = 1$ và của $2y^2 - 3z^2 = -1$ cho các giá trị nhỏ theo cùng cách đó.
:::

Vậy mỗi mặt phẳng tọa độ chứa vô hạn điểm với $\lvert L_1L_2L_3(u)\rvert < c/\lvert u\rvert$ (@fig:dsub-planes).

Trong hình, bốn điểm nằm ngoài các mặt phẳng là $\pm(1, -35, 28)$ và $\pm(1, 35, -28)$. Định lý của chương này nói rằng hữu hạn không gian con thực sự luôn chứa mọi nghiệm.

## Định lý

Một *không gian con thực sự* của $\mathbb{Q}^n$ là một không gian con $V \neq \mathbb{Q}^n$, và một điểm nguyên nằm trong $V$ nếu nó là một vectơ của $V$. Với một vectơ $x \in \mathbb{R}^n$, ta viết $\lvert x\rvert = \lvert x\rvert_\infty$ cho giá trị tuyệt đối lớn nhất của một tọa độ, và $\lvert x\rvert_2$ cho độ dài Euclid của nó.

::: theorem thm:dsub-subspace (Định lý không gian con Schmidt) {lean="none: Mathlib has no approximation theorem for algebraic numbers beyond Liouville's"}
Cho $n \geq 2$, cho $L_1, \dots, L_n$ là các dạng tuyến tính độc lập tuyến tính với $n$ biến có hệ số đại số, và cho $\delta > 0$. Khi đó các điểm $x \in \mathbb{Z}^n$, $x \neq 0$, với
$$ \lvert L_1(x)\cdots L_n(x)\rvert < \lvert x\rvert^{-\delta} $$ {#eq:dsub-subspace}
nằm trong hợp của hữu hạn không gian con thực sự của $\mathbb{Q}^n$.
:::

Đây là **định lý không gian con Schmidt** (Schmidt's subspace theorem). Schmidt chứng minh nó vào năm 1972 [@schmidt1972]. Ta chứng minh nó với $n = 2$ (@prop:dsub-two) và với $n = 3$ (@thm:dsub-three). Với $n \geq 4$, ta phát biểu nó mà không chứng minh; chứng minh có trong sách của Schmidt [@schmidt1980, Chapter VI] và trong sách của Bombieri và Gubler [@bombierigubler2006, Chapter 7]. Mỗi kết quả về sau của chương này nói rõ nó dựa trên trường hợp nào trong các trường hợp đó.

Sau đây là ba nhận xét.

1. Không thể thay các không gian con bằng hữu hạn điểm, theo @ex:dsub-three-forms. Chứng minh trong chương này không cho cách nào để tìm ra chúng. Các phiên bản về sau chặn số lượng của chúng, nhưng không tìm ra chúng (xem phần ghi chú).
2. Với $n = 1$, không gian con thực sự duy nhất là $0$, và phát biểu đúng là chỉ có hữu hạn nghiệm (@exr:dsub-one).
3. Cả hai giả thiết đều cần thiết. Các dạng phụ thuộc (@exr:dsub-independent) và một số dạng có hệ số siêu việt (@exr:dsub-algebraic) có những nghiệm không nằm trong hữu hạn không gian con.

Nhận xét tiếp theo đưa các hệ số phức về các hệ số thực. Từ đây trở đi, mọi dạng đều có hệ số đại số thực.

::: remark rem:dsub-complex (Hệ số phức)
Gọi $\bar L$ là dạng có các hệ số liên hợp của $L$. Với $x$ thực, $\lvert\bar L(x)\rvert = \lvert L(x)\rvert$, và $\operatorname{Re}L$ và $\operatorname{Im}L$ có hệ số đại số thực. Nếu $L$ và $\bar L \neq L$ đều có mặt trong các dạng, hãy thay chúng bằng $\operatorname{Re}L$ và $\operatorname{Im}L$: không gian sinh vẫn như cũ, và $\lvert\operatorname{Re}L(x)\operatorname{Im}L(x)\rvert \leq \lvert L(x)\bar L(x)\rvert$. Nếu không, hãy thay $L$ bằng $\operatorname{Re}L$ hoặc $\operatorname{Im}L$, tùy theo dạng nào độc lập với các dạng còn lại. Mọi nghiệm của @eq:dsub-subspace đều là nghiệm cho các dạng mới.
:::

## Hai biến

Với $n = 2$, định lý này là định lý Roth ở một dạng khác. @fig:dsub-region cho thấy một miền thuộc loại này.

::: figure fig:dsub-region {fig=t8-dsub-region width=0.8}
Miền $\lvert xy(x + y)\rvert < 6$ trong mặt phẳng, cùng các điểm nguyên trong đó. Ở xa $0$, miền nằm gần ba đường thẳng $x = 0$, $y = 0$ và $x + y = 0$. Với hai dạng có hệ số góc vô tỉ đại số và cận $\lvert x\rvert^{-\delta}$, miền chỉ chứa hữu hạn điểm nguyên.
:::

::: proposition prop:dsub-two (Trường hợp hai biến) {lean="none: rests on Roth's theorem, which is not in Mathlib"}
Khẳng định của @thm:dsub-subspace đúng với $n = 2$.
:::

::: proof
Cho $L_1, L_2$ là các dạng thực độc lập, và cho $z = (z_1, z_2) \in \mathbb{Z}^2$, $z \neq 0$, thỏa mãn @eq:dsub-subspace. Vì các dạng độc lập, có $c > 0$ với $\max(\lvert L_1(z)\rvert, \lvert L_2(z)\rvert) \geq c\lvert z\rvert$ với mọi $z$ thực. Vậy một trong các dạng, chẳng hạn $L = az_1 + bz_2$, thỏa mãn $\lvert L(z)\rvert < c^{-1}\lvert z\rvert^{-1-\delta}$. Ta xét lần lượt từng dạng.

Nếu $b = 0$, thì $z_1 = 0$ khi $\lvert z\rvert$ lớn. Nếu $b \neq 0$, đặt $\alpha = -a/b$, khi đó $\lvert z_2 - \alpha z_1\rvert < C\lvert z\rvert^{-1-\delta}$ với $C = 1/(c\lvert b\rvert)$.

Nếu $\alpha = u/v$ hữu tỉ, thì số nguyên $vz_2 - uz_1$ bằng $0$ khi $\lvert z\rvert$ lớn, và các điểm này nằm trên một đường thẳng.

Nếu $\alpha$ vô tỉ, thì $z_1 \neq 0$ khi $\lvert z\rvert$ lớn, vì $z_1 = 0$ cho $\lvert z_2\rvert < 1$. Ngoài ra, $\lvert z\rvert \geq \lvert z_1\rvert$. Viết $z = tz'$ với một số nguyên $t \neq 0$ và một điểm nguyên thủy $z' = (q, p)$, $q > 0$. Khi đó
$$ \left\lvert\alpha - \frac pq\right\rvert = \frac{\lvert z_2 - \alpha z_1\rvert}{\lvert z_1\rvert} < \frac C{\lvert z_1\rvert^{2+\delta}} \leq \frac C{q^{2+\delta}} . $$
Với $q^{\delta/2} > C$, vế phải nhỏ hơn $q^{-2-\delta/2}$, và định lý Roth với $\varepsilon = \frac\delta2$ chỉ để lại hữu hạn phân số $p/q$. Có hữu hạn $q$ với $q^{\delta/2} \leq C$, và mỗi số như vậy có hữu hạn $p$, vì $\lvert\alpha - p/q\rvert < C$. Mỗi phân số cho một đường thẳng $\mathbb{Q}z'$.

Chỉ có hữu hạn điểm với $\lvert z\rvert$ nhỏ, và mỗi điểm nằm trên một đường thẳng. Vậy mọi nghiệm nằm trên hữu hạn đường thẳng.
:::

Ngược lại, trường hợp $n = 2$ cho lại định lý Roth (@exr:dsub-roth-back).

## Kế hoạch của chương

Mục 9.2 rút ra các hệ quả cho phép xấp xỉ. Chứng minh với $n = 3$ theo Schmidt [@schmidt1980, Chapter VI]. Một đa thức phụ trợ theo $m$ khối biến có cấp triệt tiêu cao dọc theo các dạng, và nó triệt tiêu trên các mặt phẳng của $n - 1$ cực tiểu đầu tiên (Mục 9.4). Bổ đề Roth cho các mặt phẳng có độ cao lớn chặn cấp triệt tiêu (Mục 9.5 và 9.6). Hai cận mâu thuẫn với nhau, trừ khi chỉ có hữu hạn mặt phẳng (Mục 9.7).

@fig:dsub-plan cho thấy thứ tự của các bước.

::: figure fig:dsub-plan {fig=t8-dsub-plan width=0.95}
Chứng minh dưới dạng sơ đồ. Các hộp nét liền được chứng minh trong chương này, và các hộp nét đứt được phát biểu mà không chứng minh. Các mũi tên đi từ một kết quả đến các kết quả dùng nó.
:::

::: check chk:dsub-opening
1. Tính $L_1L_2L_3$ tại $(577, -408, 0)$ đến ba chữ số, và so sánh nó với $1/(2\lvert u\rvert)$.
2. Vì sao @thm:dsub-subspace không đúng với $n = 1$ ở dạng có các không gian con, cho dạng $L(x) = x/10$?
3. Trong chứng minh của @prop:dsub-two, bước nào dùng việc $\alpha$ là số đại số?
:::
