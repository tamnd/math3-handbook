---
title: "Một hằng số mà chứng minh không cho"
source: content/T3-analytic-number-theory/08-siegel-walfisz/04-ansg-ineffective.md
source_hash: "7c137d57"
translator: agent
reviewed_by: ""
---

## Chứng minh biết những gì

Định lý Siegel nói rằng có một số $C(\varepsilon)$. Với $\varepsilon > \frac12$, ta có thể viết ra một số như vậy, vì $L(1, \chi) \ge \frac{c}{\sqrt q \log q}$ có $c$ đã biết. Với $\varepsilon < \frac12$, chẳng hạn $\varepsilon = \frac14$, chứng minh không cho một giá trị nào của $C(\varepsilon)$. Nó đã đánh mất giá trị đó ở đâu?

Trong trường hợp 1, hằng số là tường minh (@fig:ansg-two-cases). Trong trường hợp 2, nó chứa $q_1$ và $\beta_1$, và chứng minh không cho cách nào để tìm chúng. Chứng minh cũng không nói trường hợp nào là đúng.

::: figure fig:ansg-two-cases {fig=t3-ansg-two-cases width=0.95}
Sơ đồ chứng minh định lý Siegel. Nhánh trái kết thúc ở một hằng số mà ta tính được. Nhánh phải kết thúc ở một hằng số chứa các số chưa biết $q_1$ và $\beta_1$.
:::

::: definition def:ansg-ineffective (Hằng số hữu hiệu và không hữu hiệu)
Giả sử một định lý nói rằng có một hằng số $C$ với một tính chất nào đó. Một chứng minh của nó là *hữu hiệu* nếu nó còn cho một phương pháp tính được một $C$ như vậy sau hữu hạn bước. Nếu chứng minh chỉ cho thấy $C$ tồn tại mà không cho phương pháp nào như vậy, ta gọi $C$ là một **hằng số không hữu hiệu**.
:::

Vậy từ này nói về một chứng minh, chứ không nói về con số. Một ngày nào đó, có thể ai đó sẽ tìm ra một chứng minh tốt hơn.

## Một mô hình nhỏ

::: example ex:ansg-odd-perfect (Một hằng số từ câu trả lời có hay không)
Một số là hoàn hảo nếu nó bằng tổng các ước thực sự của nó, như $6 = 1 + 2 + 3$. Người ta chưa biết có số hoàn hảo lẻ nào hay không.

*Khẳng định.* Có một hằng số $C$ với tính chất sau: nếu có một số hoàn hảo lẻ, thì có một số hoàn hảo lẻ không vượt quá $C$.

*Chứng minh.* Nếu không có số hoàn hảo lẻ nào, đặt $C = 1$. Nếu có, cho $C$ là số hoàn hảo lẻ nhỏ nhất.

Chứng minh này đúng, và nó không cho con số nào. Nó dùng việc một mệnh đề hoặc đúng hoặc sai, mà không nói là đúng hay sai.
:::

Chứng minh của Siegel có dạng này, và @exr:ansg-lean viết phần logic của nó bằng Lean. Điều gì sẽ làm cho hằng số trở thành hữu hiệu?

- *Một chứng minh rằng không có không điểm nào.* Nếu ta chứng minh được rằng không hàm L nào có không điểm trong $[1 - \delta, 1)$, thì ta ở trong trường hợp 1. Dưới giả thuyết Riemann tổng quát, thậm chí $L(1, \chi) \ge \frac{c}{\log q}$ đúng với một $c$ đã biết (@exr:ansg-grh-class-number).
- *Một không điểm có thật.* Giả sử ta tìm được một đặc trưng $\chi_1$ có một không điểm $\beta_1$ trong $[1 - \delta, 1)$. Khi đó trường hợp 2 sẽ cho các cận tường minh cho mọi đặc trưng khác.

Trường hợp xấu là một không điểm mà chứng minh không loại trừ được và cũng không tìm ra được.

## Nhiều nhất một ngoại lệ

Điều chưa biết có thể xấu đến mức nào? Nếu hai đặc trưng cùng vi phạm một cận với một hằng số tốt, thì đặc trưng thứ nhất sẽ để đặc trưng thứ hai nhìn thấy mình. Ý tưởng này của Tatuzawa làm cho hằng số trở thành tường minh, với cái giá là một ngoại lệ.

::: theorem thm:ansg-tatuzawa (Tatuzawa)
Cho $0 < \varepsilon \le 1$. Khi đó, với mọi đặc trưng nguyên thủy thực $\chi$ có môđun $q > 1$, trừ nhiều nhất một ngoại lệ,
$$ L(1, \chi) \ge \frac{\varepsilon^3}{7776} \, q^{-\varepsilon} . $$ {#eq:ansg-tatuzawa}
:::

Chứng minh là @exr:ansg-tatuzawa. Giả sử $\chi_1$ và $\chi_2$ với $q_1 \le q_2$ cùng vi phạm cận này. Theo trường hợp 1, mỗi đặc trưng có một không điểm gần $1$. Bây giờ $\chi_1$ đóng vai đặc trưng cố định, và ta phải chia cho $L(1, \chi_1)$ và nhân với $1 - \beta_1$. Theo định lý giá trị trung bình, $L(1, \chi_1)$ không vượt quá $1 - \beta_1$ nhân với một lũy thừa của $\log q_1$. Vậy số chưa biết $\beta_1$ bị triệt tiêu, và $q_1 \le q_2$ loại bỏ $q_1$.

Cận của chính Tatuzawa tốt hơn. Ông chứng minh $L(1, \chi) > \frac{\varepsilon}{10} q^{-\varepsilon}$ với mọi $\varepsilon > 0$, trừ một ngoại lệ có thể có [@tatuzawa1951, Định lý 1]. Đặc trưng ngoại lệ có thể phụ thuộc vào $\varepsilon$, và định lý không chỉ ra nó.

::: check chk:ansg-ineffective
1. Một chứng minh cho thấy: “có một $n_0$ sao cho mọi $n \ge n_0$ có tính chất này”. Cho một ví dụ mà $n_0$ như vậy là hữu hiệu, và nói cách tìm ra nó.
2. Giả sử có người tìm được một không điểm của một $L(s, \chi_1)$ trong $[1 - \delta, 1)$ với $\delta = \frac{1}{96}$. Hằng số Siegel trở thành hữu hiệu với những $\varepsilon$ nào?
3. @thm:ansg-tatuzawa có cho một cận hữu hiệu đối với đặc trưng $\chi_{-163}$ không?
:::
