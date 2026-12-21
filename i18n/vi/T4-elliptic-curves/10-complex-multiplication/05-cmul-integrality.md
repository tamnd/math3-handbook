---
title: "j là một số nguyên đại số"
source: content/T4-elliptic-curves/10-complex-multiplication/05-cmul-integrality.md
source_hash: "56a62347"
translator: agent
reviewed_by: ""
---

Mục này giải thích vì sao 13 giá trị trong bảng của Mục 10.4 là các số nguyên, và cái gì thay thế chúng khi $h(D) > 1$.

::: definition def:cmul-hilbert-polynomial (Đa thức lớp Hilbert)
Cho $D < 0$ với $D \equiv 0, 1 \pmod 4$. **Đa thức lớp Hilbert** của $D$ là
$$ H_D(x) = \prod_f \big(x - j(\tau_f)\big) , $$
tích lấy trên $h(D)$ dạng rút gọn nguyên thủy $f$ có biệt thức $D$.
:::

Vậy $H_D$ là đa thức đơn khởi bậc $h(D)$, và các nghiệm của nó là các môđun kỳ dị có biệt thức $D$. Chẳng hạn $H_{-3}(x) = x$, $H_{-4}(x) = x - 1728$ và $H_{-7}(x) = x + 3375$.

::: theorem thm:cmul-integrality (Tính nguyên của các môđun kỳ dị)
Với mỗi $D < 0$ thỏa $D \equiv 0, 1 \pmod 4$, đa thức $H_D(x)$ có các hệ số nguyên và bất khả quy trên $\mathbb{Q}$. Vậy mỗi môđun kỳ dị $j(\tau_f)$ là một số nguyên đại số bậc $h(D)$.
:::

Ta phát biểu định lý mà không chứng minh. Chứng minh gồm hai phần, và cả hai đều có trong [@cox2013, Sections 11 and 13].

1. Với mỗi $m \ge 2$, *đa thức modula* $\Phi_m(X, Y) \in \mathbb{Z}[X, Y]$ triệt tiêu tại $(j(\tau'), j(\tau))$ mỗi khi $\Lambda_{\tau'}$ vị tự với một dàn con của $\Lambda_\tau$ có chỉ số $m$ với thương cyclic. Một $\alpha \in \mathcal{O}_D$ thích hợp có chuẩn $m$, không phải số chính phương, cho một dàn con như vậy là $\alpha\Lambda_{\tau_f}$. Vậy $j(\tau_f)$ là một nghiệm của $\Phi_m(X, X)$, đa thức có hệ số cao nhất là $\pm1$, và do đó là một số nguyên đại số.
2. Phần thứ hai là lý thuyết trường lớp. Các số $j(\tau_f)$, với $h(D)$ dạng rút gọn $f$, là các liên hợp trên $\mathbb{Q}$ của một trong số chúng. Vậy $H_D$ là đa thức tối tiểu của $j(\tau_f)$ trên $\mathbb{Q}$. Các hệ số của nó vừa là số hữu tỉ vừa là số nguyên đại số, do đó là số nguyên.

Cùng với @prop:cmul-forms-curves, định lý trả lời câu hỏi mở đầu của Mục 10.1. Cho $E$ là một đường cong có phép nhân phức, có một phương trình trên $\mathbb{Q}$ và $\operatorname{End}(E) \cong \mathcal{O}_D$. Khi đó $j(E)$ là số hữu tỉ và là một nghiệm của đa thức bất khả quy $H_D$, nên $h(D) = 1$. Ngược lại, $h(D) = 1$ cho một $j$ hữu tỉ. Cùng với @thm:cmul-class-one, các môđun kỳ dị hữu tỉ chính là 13 số nguyên của bảng trong Mục 10.4.

## Hai đa thức lớp bậc 2

Với $D = -15$, chặn $3a^2 \le 15$ cho $a \le 2$, và $b$ lẻ. Các dạng rút gọn là $[1, 1, 4]$ và $[2, 1, 2]$, nên $h(-15) = 2$. Dạng $[2, -1, 2]$ không thỏa điều kiện về dấu khi $a = c$. Các nghiệm của chúng là $(-1 + \sqrt{-15})/2$ và $(-1 + \sqrt{-15})/4$, và @alg:cmul-j cho
$$ j\Big(\frac{-1 + \sqrt{-15}}{2}\Big) \approx -191657.8328 , \qquad j\Big(\frac{-1 + \sqrt{-15}}{4}\Big) \approx 632.8328 . $$
Tổng của chúng là $-191025.0000$ và tích của chúng là $-121287375.0000$, đến các chữ số được ghi. Vậy
$$ H_{-15}(x) = x^2 + 191025x - 121287375 , $$ {#eq:cmul-h-15}
với các nghiệm $(-191025 \pm 85995\sqrt5)/2$, vì $191025^2 + 4 \cdot 121287375 = 5 \cdot 85995^2$. Tương tự, các dạng $[1, 0, 5]$ và $[2, 2, 3]$ của Mục 10.3 cho $j(\sqrt{-5}) \approx 1264538.9095$ và $j((-1 + \sqrt{-5})/2) \approx -538.9095$, và
$$ H_{-20}(x) = x^2 - 1264000x - 681472000 , $$ {#eq:cmul-h-20}
với các nghiệm $632000 \pm 282880\sqrt5$. Cả hai đa thức đều bất khả quy, vì các nghiệm của chúng là số vô tỉ.

Tất cả các nghiệm này đều là số thực, như @exr:cmul-real-boundary giải thích.

## Tính H_D

::: algorithm alg:cmul-hilbert (Đa thức lớp Hilbert)
Đầu vào: một biệt thức $D < 0$ với $D \equiv 0, 1 \pmod 4$; một độ chính xác tính bằng bit.
1. $P \gets 1$, một đa thức có hệ số phức
2. với mỗi dạng rút gọn nguyên thủy $f$ có biệt thức $D$:
3. | $P \gets P \cdot (x - j(\tau_f))$, với $j(\tau_f)$ tính bằng @alg:cmul-j
4. làm tròn mỗi hệ số của $P$ tới số nguyên gần nhất
5. nếu một hệ số cách số nguyên đó hơn $1/4$: thất bại
6. trả về $P$
:::

Theo @eq:cmul-q-tau, $|j(\tau_f)|$ vào khoảng $e^{\pi\sqrt{|D|}/a}$, nên hệ số lớn nhất của $H_D$ có khoảng $(\pi\sqrt{|D|}/\ln 2)\sum_f 1/a$ bit. Độ chính xác phải vượt quá con số này. Với $D = -23$, tổng là $1 + 1/2 + 1/2 = 2$, cho khoảng 44 bit. Hàm `Hilbert` của `examples/T4/cm` cài đặt thuật toán và trả về một lỗi khi phép làm tròn thất bại. Nó lấy các dạng từ `ReducedForms`, hàm này duyệt qua $3a^2 \le |D|$ như trong @prop:cmul-h-small và giữ lại các dạng rút gọn nguyên thủy. Nó tìm được
$$ H_{-23}(x) = x^3 + 3491750x^2 - 5151296875x + 12771880859375 . $$

## Số e^(pi sqrt 163)

::: proposition prop:cmul-163 (Một số gần nguyên)
Giả sử @thm:cmul-integrality, và cho $\tau = (-1 + \sqrt{-163})/2$. Khi đó $j(\tau)$ là một số nguyên, và
$$ e^{\pi\sqrt{163}} = 744 - j(\tau) - \varepsilon , \qquad 0 < \varepsilon < 10^{-12} . $$
:::

::: proof
Vì $h(-163) = 1$, $H_{-163}(x) = x - j(\tau)$ có các hệ số nguyên, nên $j(\tau) \in \mathbb{Z}$. Đặt $x = e^{-\pi\sqrt{163}}$. Khi đó $q = e^{-\pi i}x = -x$, và @eq:cmul-q-expansion cho
$$ e^{\pi\sqrt{163}} = \frac{1}{x} = 744 - j(\tau) - 196884x + R , \qquad R = \sum_{n \ge 2} c_n(-x)^n . $$
Ở đây $\pi\sqrt{163} > 40.1$, nên $x < 3.9 \cdot 10^{-18}$ và $196884x < 7.7 \cdot 10^{-13}$. Để chặn $R$, ta dùng $j(i) = 1728$ với $q = e^{-2\pi}$. Điều đó cho $\sum_{n \ge 1} c_ne^{-2\pi n} = 1728 - e^{2\pi} - 744 < 449$. Vì $x < e^{-2\pi}$, ta có $x^n \le x^2e^{-2\pi(n - 2)}$ với $n \ge 2$, và do đó
$$ |R| \le x^2e^{4\pi}\sum_{n \ge 2} c_ne^{-2\pi n} < 449 \cdot e^{4\pi} \cdot x^2 < 2 \cdot 10^{-27} . $$
Vậy $\varepsilon = 196884x - R$ nằm thực sự giữa 0 và $10^{-12}$.
:::

Mệnh đề không cho biết số nguyên đó là số nào. Một phép tính tới 35 chữ số cho biết điều đó, và `J` cũng vậy (@fig:cmul-q-series):
$$ e^{\pi\sqrt{163}} = 262537412640768743.99999999999925\ldots , \qquad j(\tau) = -640320^3 . $$

::: figure fig:cmul-q-series {fig=t4-cmul-q-series width=0.85}
Các tổng riêng $S_n = 1/q + 744 + c_1q + \cdots + c_nq^n$ của @eq:cmul-q-expansion tại $\tau = (1 + \sqrt{-163})/2$, với $S_{-1} = 1/q$. Đồ thị cho thấy sai số $|S_n - j(\tau)|$ trên thang logarit với $n = -1, 0, 1, \dots, 5$. Nó giảm từ khoảng 744 với $S_{-1}$ xuống $7.5 \cdot 10^{-13}$ với $S_0$, rồi giảm 15 bậc độ lớn trở lên sau mỗi số hạng.
:::

## Trở lại với mật mã học

Chương 7 đã hứa rằng các đường cong của Atkin và Morain đến từ các đa thức lớp [@atkin1993]. Cho một số nguyên tố $p$, họ viết $4p = t^2 + |D|s^2$ với các số nguyên $t$ và $s$, cho một biệt thức $D < -4$ có $h(D)$ nhỏ. Khi đó $H_D$ có một nghiệm $j_0$ modulo $p$, và một đường cong trên $\mathbb{F}_p$ có bất biến j bằng $j_0$ có $p + 1 - t$ hoặc $p + 1 + t$ điểm. Điều này dựa trên lý thuyết của Deuring [@deuring1941], mà Mục 10.6 chứng minh trong hai trường hợp.

Với $p = 11$ và $D = -7$, ta có $44 = 4^2 + 7 \cdot 2^2$, nên $t = 4$. Đa thức lớp $H_{-7}(x) = x + 3375$ có nghiệm $j_0 = -3375 \equiv 2 \pmod{11}$. Đường cong $y^2 = x^3 + 9x + 1$ trên $\mathbb{F}_{11}$ có $j = 6912 \cdot 9^3/(4 \cdot 9^3 + 27) \equiv 2$. Nó có $8 = 11 + 1 - 4$ điểm, và dạng xoắn bậc hai của nó có $16 = 11 + 1 + 4$ điểm.

::: check chk:cmul-integrality
1. Hãy tìm $H_{-16}(x)$.
2. Vì sao các nghiệm của $H_{-20}$ không phải là số hữu tỉ?
3. Một đường cong trên $\mathbb{Q}$ có phép nhân phức bởi $\mathcal{O}_D$. $h(D)$ bằng bao nhiêu?
:::
