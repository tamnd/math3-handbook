---
title: "Khoảng cách của không điểm"
source: content/T3-analytic-number-theory/08-siegel-walfisz/05-ansg-zero.md
source_hash: "d056015b"
translator: agent
reviewed_by: ""
---

## Từ giá trị tới không điểm

Định lý Siegel nói về $L(1, \chi)$, nhưng công thức tường minh cần một cận của không điểm $\beta$. Hàm $L(s, \chi)$ phải đi lên từ $0$ tại $\beta$ tới $L(1, \chi)$ tại $1$, và độ dốc của nó không lớn.

::: corollary cor:ansg-zero (Cận Siegel cho một không điểm thực)
Với mỗi $\varepsilon > 0$, có một số $C(\varepsilon) > 0$ với tính chất sau. Với mọi $q > 1$ và mọi đặc trưng thực $\chi \neq \chi_0$ modulo $q$, mỗi không điểm thực $\beta$ của $L(s, \chi)$ thỏa mãn
$$ \beta \le 1 - C(\varepsilon) \, q^{-\varepsilon} . $$ {#eq:ansg-zero}
Với $\varepsilon < \frac12$, hằng số mà chứng minh này cho là không hữu hiệu.
:::

::: proof
*Các phép rút gọn.* Khi $C(\varepsilon) \le 1$, ta không phải chứng minh gì nếu $\beta \le 0$. Các không điểm với $\beta > 0$ của một đặc trưng không nguyên thủy cũng là các không điểm của đặc trưng nguyên thủy $\chi^*$ cảm sinh ra nó. Môđun của đặc trưng nguyên thủy này không vượt quá $q$. Vậy cho $\chi$ là nguyên thủy. Chỉ có hữu hạn đặc trưng với $q < 8$, và với chúng thì một hằng số nhỏ là đủ. Cho $q \ge 8$.

*Xa 1.* Nếu $\beta < 1 - \frac{1}{\log q}$, thì khẳng định đúng, vì $\frac{1}{\log q} \ge \varepsilon q^{-\varepsilon}$. Đây lại là bất đẳng thức $\log y \le y$, với $y = q^\varepsilon$.

*Gần 1.* Cho $1 - \frac{1}{\log q} \le \beta < 1$. Theo định lý giá trị trung bình, có một $\xi$ giữa $\beta$ và $1$ với $L(1, \chi) = (1 - \beta) L'(\xi, \chi)$. Vậy @eq:anzr-derivative-l cho
$$ L(1, \chi) \le 3 \, (1 - \beta) \log^2 q . $$ {#eq:ansg-value-from-zero}
Ở vế trái, ta dùng @thm:ansg-siegel với $\frac\varepsilon2$, và ở vế phải, ta dùng $\log q \le \frac4\varepsilon q^{\varepsilon/4}$. Điều này cho $1 - \beta \ge \frac{\varepsilon^2}{48} \, C'\big( \frac\varepsilon2 \big) \, q^{-\varepsilon}$, trong đó $C'$ là hằng số của định lý Siegel.
:::

Với $\varepsilon > \frac12$, ta biết nhiều hơn. @prop:anzr-effective cho $1 - \beta \ge \frac{1}{355 \sqrt q \log^3 q}$ với $q \ge 8$, và hằng số ở đây là hữu hiệu.

## Ba cận cho một không điểm

Cho $\beta_1$ là một không điểm ngoại lệ modulo $q$. Số hạng xấu của @thm:ansg-exceptional chỉ là một phần nhỏ của phần chia khi $\log x$ lớn hơn $\frac{1}{1 - \beta_1}$ rất nhiều. Bảng sau cho thấy số này có thể lớn đến mức nào.

| cận | $\frac{1}{1 - \beta_1}$ không vượt quá | hằng số |
|---|---|---|
| Mục 6.7 | $355 \sqrt q \log^3 q$ | hữu hiệu |
| Siegel | $\frac{1}{C(\varepsilon)} q^\varepsilon$, mọi $\varepsilon > 0$ | không hữu hiệu với $\varepsilon < \frac12$ |
| không có không điểm ngoại lệ | $\frac1c \log 2q$ | hữu hiệu, chưa chứng minh được cho mọi $q$ |

Với $q = 10^6$, dòng đầu tiên là $9.4 \cdot 10^8$, tức là phải xét những số $x$ có $4 \cdot 10^8$ chữ số.

## Và chiều ngược lại

Hai dạng của định lý Siegel nói cùng một điều. Giả sử ta biết $\beta \le 1 - C q^{-\varepsilon}$ với mọi không điểm thực modulo $q$. Đặt $\eta = \min\big( \frac C2 q^{-\varepsilon}, \frac18 \big)$. Khi đó $L(s, \chi)$ không có không điểm nào trong $[1 - \eta, 1]$, và ta có thể dùng @eq:ansg-two-below tại $s = 1 - \eta$ như trong trường hợp 1. Vế trái là âm, nên $L(1, \chi) \ge \frac\eta2 (256 \, q)^{-6\eta}$. Vì $\eta \log q$ bị chặn, vế phải ít nhất là một hằng số nhân với $q^{-\varepsilon}$. Bước này là hữu hiệu (@exr:ansg-way-back): ai có một hằng số cho các không điểm thì cũng có một hằng số cho các giá trị.

::: check chk:ansg-zero
1. Giả sử $L(1, \chi) \ge \frac{1}{10 \log q}$ với một $q \ge 8$ nào đó. Từ đó suy ra cận nào cho các không điểm thực?
2. Vì sao chiều ngược lại cần các không điểm tránh xa $1$ trên cả đoạn $[1 - \eta, 1]$, chứ không chỉ tại điểm $1 - \eta$?
:::
