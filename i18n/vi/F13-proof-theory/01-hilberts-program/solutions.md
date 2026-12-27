---
title: "Lời giải"
source: content/F13-proof-theory/01-hilberts-program/solutions.md
source_hash: "6874aad7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hilp-opening

1. Mỗi lần dùng quy tắc $t + Su = S(t + u)$ lấy đi một ký hiệu $S$ từ số hạng bên phải. Số hạng số ở bên phải có hai ký hiệu như vậy, nên sau hai lần dùng, quy tắc $t + 0 = t$ kết thúc phép tính tổng.
2. “Có”. Cả hai vế có hai ký hiệu $S$, và phần văn bản đã chỉ ra rằng một đẳng thức như vậy có phép suy dẫn.
3. Bước cho quy tắc mới. Vế trái $t + u$ có $|t|_S + |u|_S$ ký hiệu $S$ và vế phải có $|t|_S$. Hai số này khác nhau khi $u$ có một ký hiệu $S$.
:::

::: answer chk:hilp-program

1. “Có”. Mệnh đề này không có lượng từ không bị chặn, và một chương trình máy tính quyết định nó. Chỉ có một trường hợp, với một phép kiểm tra hữu hạn các ước có thể có.
2. Nói chung là “không”. Phủ định đó tương đương với $\exists x_1 \cdots \exists x_k \, \neg \theta$, một câu $\Sigma_1$. Nếu câu này sai thì không phép kiểm tra hữu hạn nào cho thấy điều đó.
3. Trong câu cuối của chứng minh. Lý thuyết $T$ chứng minh $\theta(\bar{n}_1, \dots, \bar{n}_k)$ và phủ định của nó, và chỉ một lý thuyết phi mâu thuẫn mới không thể làm điều này.
:::

::: answer chk:hilp-pra

1. Hai đẳng thức cho tích, hai đẳng thức cho tổng, và các đẳng thức của các phép hợp bên trong chúng: một cho $\operatorname{succ} \circ \operatorname{proj}^3_3$ và một cho bước $\operatorname{add} \circ (\operatorname{proj}^3_3, \operatorname{proj}^3_1)$. Vậy có sáu đẳng thức.
2. Ở dạng đã viết, công thức này có một lượng từ, nên nó không cho một trường hợp riêng của @eq:hilp-pra-induction. Nhưng lượng từ này bị chặn, và theo @exr:hilp-least-number, một hàm quyết định công thức. Lý thuyết $\mathsf{PRA}$ chứng minh quy nạp cho đẳng thức với hàm này, và do đó cả cho công thức.
3. Các ký hiệu thuộc về các định nghĩa, và một hàm có nhiều định nghĩa. Chẳng hạn, $x + y$ và $y + x$ đến từ hai hạng thức khác nhau.
:::

::: answer chk:hilp-arithmetization

1. Biểu thức thứ nhất là số hạng số của một số cố định, đó là mã của công thức $A(x)$ với chữ $x$ ở trong. Biểu thức thứ hai là một hạng thức với biến tự do $x$. Khi $x = n$, giá trị của nó là mã của câu $A(\bar{n})$.
2. Nó nói rằng phép kiểm tra một số cho trước $p_h(\vec{x}, y)$ có giá trị 1. Chứng minh được tính bởi hàm $p_h$, nên không cần đến “có một chứng minh”.
3. Điều kiện thứ ba cần định lý, vì nó nói ở bên trong $\mathsf{PRA}$ về một $p$ tùy ý. Điều kiện thứ nhất chỉ cần bổ đề, cho một số cố định $m$. Điều kiện thứ hai không cần định lý và cũng không cần bổ đề, mà chỉ cần phép toán $\operatorname{mp}$.
:::

::: answer chk:hilp-second

1. Chỉ bước cuối cùng, khi $T$ chứng minh $G^{\circ}$ và $\neg G^{\circ}$. Mọi điều trước đó đúng cho mỗi lý thuyết thỏa mãn các giả thiết còn lại.
2. “Có”. Nếu lý thuyết ấy mâu thuẫn thì $\mathsf{PA}$ sẽ chứng minh $\mathrm{Con}_{\mathsf{PA}}$, trái với @thm:hilp-second.
3. Ta dùng việc $\mathsf{PA}$ phi mâu thuẫn, để biết rằng không số nào trong các số $0, \dots, k$ là mã của một chứng minh của $0 = 1$. Với số cố định $k$, đây là một phép kiểm tra hữu hạn, và $\mathsf{PRA}$ làm được. Mệnh đề tổng quát cho mọi số là điều mà $\mathsf{PA}$ không chứng minh.
:::

::: answer chk:hilp-relative

1. Câu này trở thành: có một số chẵn $x$ với $2 + x = 4$. Kết quả đúng với $x = 2$.
2. Chứng minh bằng các mô hình nói về các tập vô hạn và về tính đúng trong chúng, và dùng định lý đầy đủ. Ngôn ngữ của $\mathsf{PRA}$ chỉ nói về các số, và do đó chỉ nói về các đối tượng hữu hạn.
3. Nếu $T$ chứng minh $\bot$ thì $S$ chứng minh $\bot$. Vậy $T$ phi mâu thuẫn nếu $S$ phi mâu thuẫn.
:::

::: answer chk:hilp-speedup

1. “Có”. Khi đó không $s$ nào thỏa mãn $H(n, s)$, nên vế phải của @eq:hilp-speedup-formula đúng vì một lý do tầm thường, và $L(\bar{n})$ cũng vậy.
2. Định lý được dùng cho @eq:hilp-speedup-con, trong đó $x$, $s$ và $q$ là các biến. Bổ đề là đủ trong hai bước cuối, nơi mọi số đều cố định.
3. Định lý chỉ nói rằng mỗi chứng minh của $A$ trong $\mathsf{PA}$ có mã lớn. Bước cuối trong chứng minh của định lý cho một chứng minh như vậy.
:::

::: answer chk:hilp-questions

1. Khi đó $T$ chứng minh $\mathrm{Con}_T$, và theo @thm:hilp-second, $T$ mâu thuẫn. Vậy một lý thuyết $T$ phi mâu thuẫn không chứng minh nguyên lý này.
2. Hàng thứ tư. Câu $\mathrm{Con}_{\mathsf{PA}}$ là một mệnh đề đúng mà $\mathsf{PA}$ không chứng minh. Các câu trong bảng là những ví dụ mới, nói về các số, các cây và các màu chứ không nói về các chứng minh.
:::

::: answer chk:hilp-computing

1. Hàm `Check` kiểm tra phép suy dẫn từng dòng một. Phép suy dẫn được tìm ra bằng cách nào không quan trọng.
2. Nó chứng minh rằng không phép suy dẫn nào có mọi hạng thức với nhiều nhất bảy ký hiệu đi tới $0 = S0$. Nó không nói gì về các phép suy dẫn với những hạng thức dài hơn.
3. Các phép đệ quy đi xuống 0 theo từng bước 1. Tích $x \cdot y$ cộng thêm $x$ đúng $y$ lần, và mỗi tổng này có $x$ bước. Vì vậy $6 \cdot 7$ có $42$ bước tính tổng. Lũy thừa $2^5$ tính $1 \cdot 2$, $2 \cdot 2$, $4 \cdot 2$, $8 \cdot 2$ và $16 \cdot 2$, và việc này cần $2 \cdot (1 + 2 + 4 + 8 + 16) = 62$ bước tính tổng.
:::

## Bài tập

::: solution exr:hilp-one-plus-two

| Dòng | Đẳng thức | Lý do |
| --- | --- | --- |
| 1 | $S0 + SS0 = S(S0 + S0)$ | tổng với $S$ |
| 2 | $S0 + S0 = S(S0 + 0)$ | tổng với $S$ |
| 3 | $S0 + 0 = S0$ | tổng với $0$ |
| 4 | $S(S0 + 0) = SS0$ | $S$ ở hai vế của 3 |
| 5 | $S0 + S0 = SS0$ | bắc cầu từ 2 và 4 |
| 6 | $S(S0 + S0) = SSS0$ | $S$ ở hai vế của 5 |
| 7 | $S0 + SS0 = SSS0$ | bắc cầu từ 1 và 6 |
:::

::: solution exr:hilp-six-signs
Một hạng thức với $n + 1 \ge 2$ ký hiệu hoặc là $S(t)$ với một hạng thức $t$ có $n$ ký hiệu, hoặc là $(t + u)$ với $i$ ký hiệu trong $t$ và $j$ ký hiệu trong $u$, trong đó $i + j = n$. Mỗi hạng thức chỉ đọc được theo đúng một cách, nên không hạng thức nào bị đếm hai lần. Với $n = 5$, ta được
$$ c_6 = c_5 + c_1 c_4 + c_2 c_3 + c_3 c_2 + c_4 c_1 = 9 + 4 + 2 + 2 + 4 = 21 . $$
:::

::: solution exr:hilp-which-pi-one

1. “Có”. Phần đứng sau hai lượng từ không có lượng từ nào.
2. “Không”, câu này bắt đầu bằng $\exists$. Nhưng $x \cdot x = \bar{2}$ sai với $x \ge 2$, nên câu này tương đương với $\exists x < \bar{2} \; x \cdot x = \bar{2}$, câu chỉ có một lượng từ bị chặn. Đây là một câu $\Pi_1$ không có lượng từ nào ở phía trước, và nó sai.
3. “Có”. Lượng từ cho $y$ bị chặn bởi hạng thức $S(x)$.
4. “Không”, lượng từ cho $y$ không có cận. Định lý Bertrand-Chebyshev cho một số nguyên tố $y$ với $x < y \le 2x$ cho mỗi $x \ge 1$. Vì vậy câu này tương đương với câu có cận $y < S(S(S(x + x)))$. Cả hai câu đều đúng.
5. “Không”, ở dạng đã viết. Nhưng “không có $x$ và $y$ nào” chính là “với mọi $x$ và $y$, không”, nên $\forall x \, \forall y \, \neg ( \bar{0} < y \wedge x \cdot x = \bar{2} \cdot (y \cdot y) )$ là một câu tương đương. Nó nói rằng $\sqrt{2}$ không phải là một phân số.
:::

::: solution exr:hilp-multiplication

1. Đặt $g = \operatorname{add} \circ (\operatorname{proj}^3_3, \operatorname{proj}^3_1)$. Các đẳng thức là $\operatorname{zero}(x) = 0$, $\operatorname{proj}^3_3(x, y, z) = z$, $\operatorname{proj}^3_1(x, y, z) = x$, $g(x, y, z) = \operatorname{add}(\operatorname{proj}^3_3(x, y, z), \operatorname{proj}^3_1(x, y, z))$, $x \cdot 0 = \operatorname{zero}(x)$ và $x \cdot S(y) = g(x, y, x \cdot y)$, cùng với các đẳng thức của $\operatorname{add}$. Vậy $x \cdot 0 = 0$, và $x \cdot S(y) = g(x, y, x \cdot y) = x \cdot y + x$.
2. Quy nạp theo $x$ cho đẳng thức $0 \cdot x = 0$. Trường hợp $0 \cdot 0 = 0$ là một trường hợp riêng của phần 1. Nếu $0 \cdot x = 0$ thì $0 \cdot S(x) = 0 \cdot x + 0 = 0 \cdot x = 0$.
:::

::: solution exr:hilp-new-rule

1. Đẳng thức $0 + 0 = 0$ là một trường hợp riêng của quy tắc cho tổng với $0$. Đặt $S$ ở hai vế, ta được $S(0 + 0) = S0$. Quy tắc cho tổng với $S$ cho $0 + S0 = S(0 + 0)$, và bắc cầu cho $0 + S0 = S0$. Quy tắc mới, với $t = 0$, $u = S0$ và $v = S0$, cho $0 = S0$.
2. Cả hai vế của $t + u = u + t$ có $|t|_S + |u|_S$ ký hiệu $S$. Vì vậy quy tắc mới giữ nguyên tính chất của @prop:hilp-toy-consistent, và chứng minh vẫn dùng được. Ta không có đẳng thức mới nào: một đẳng thức có cùng số ký hiệu $S$ ở hai vế đã có phép suy dẫn trong phép tính cũ.
:::

::: solution exr:hilp-associative
Ta dùng quy nạp theo $z$ cho đẳng thức $(x + y) + z = x + (y + z)$, với $x$ và $y$ cố định. Với $z = 0$, cả hai vế là $x + y$ theo @eq:hilp-pra-sum. Giả sử đẳng thức đúng với $z$. Khi đó
$$ (x + y) + S(z) = S((x + y) + z) = S(x + (y + z)) = x + S(y + z) = x + (y + S(z)) . $$
Mọi bước trừ bước thứ hai đều dùng @eq:hilp-pra-sum.
:::

::: solution exr:hilp-trichotomy
Ta dùng các luật của phép cộng từ @ex:hilp-commutative.

1. Quy nạp theo $y$. Với $y = 0$: $S(x) \mathbin{\dot -} S(0) = \operatorname{pred}(S(x)) = x = x \mathbin{\dot -} 0$. Bước quy nạp áp dụng $\operatorname{pred}$ vào hai vế. Với đẳng thức thứ hai, ta dùng quy nạp theo $x$ với $u$ cố định. Khi $x = 0$, nó nói rằng $(0 + u) \mathbin{\dot -} 0 = u$. Ở bước quy nạp, $(S(x) + u) \mathbin{\dot -} S(x) = S(x + u) \mathbin{\dot -} S(x) = (x + u) \mathbin{\dot -} x = u$.
2. Quy nạp theo $y$. Với $y = 0$, ta có $0 + x = x$. Bước quy nạp: nếu $x \mathbin{\dot -} y = 0$ thì $x \mathbin{\dot -} S(y) = \operatorname{pred}(0) = 0$. Nếu $x \mathbin{\dot -} y$ khác 0 thì $y + (x \mathbin{\dot -} y) = x$ và $x \mathbin{\dot -} y = S(w)$ với $w = \operatorname{pred}(x \mathbin{\dot -} y) = x \mathbin{\dot -} S(y)$. Vậy $S(y) + w = S(y + w) = y + S(w) = x$.
3. Quy nạp theo $y$ với $x$ cố định. Với $y = 0$, tiền đề là $x = 0$, và $0 = 0 + (0 \mathbin{\dot -} 0)$. Bước quy nạp: giả sử $x \mathbin{\dot -} S(y) = 0$. Nếu $x \mathbin{\dot -} y = 0$ thì $y = x + v$ với $v = y \mathbin{\dot -} x$ theo giả thiết quy nạp. Vậy $S(y) = x + S(v)$, và $S(y) \mathbin{\dot -} x = S(v)$ theo phần 1, và từ đó có điều cần chứng minh. Nếu $x \mathbin{\dot -} y \ne 0$ thì số liền trước của nó, $x \mathbin{\dot -} S(y)$, là $0$, nên $x \mathbin{\dot -} y = S(0)$. Theo phần 2, $x = y + S(0) = S(y)$. Khi đó $S(y) \mathbin{\dot -} x = 0$ theo phần 1 với $u = 0$, và $S(y) = x + 0$.
4. Nếu cả hai hiệu bằng 0 thì $y = x + 0 = x$ theo phần 3. Nếu $x = y$, ta dùng phần 1 với $u = 0$.
5. Nếu cả $x < y$ lẫn $y < x$ đều sai thì cả hai hiệu bằng 0 và $x = y$. Nếu $x = y$ thì cả hai hiệu bằng 0, nên $x < y$ và $y < x$ đều sai. Còn phải loại trừ việc $x < y$ và $y < x$ cùng đúng. Bằng quy nạp theo $u$, ta có $y \mathbin{\dot -} (y + u) = 0$: bước quy nạp áp dụng $\operatorname{pred}$ vào 0. Nếu $y < x$ thì $x = y + (x \mathbin{\dot -} y)$ theo phần 2, nên $y \mathbin{\dot -} x = 0$, và $x < y$ sai. Cuối cùng, $x \mathbin{\dot -} y = 0$ nói rằng $y < x$ sai, nghĩa là $x < y$ hoặc $x = y$.
:::

::: solution exr:hilp-cases
Ta định nghĩa $\operatorname{cond}$ bằng đệ quy theo đối số cuối: $\operatorname{cond}(u, v, 0) = v$ và $\operatorname{cond}(u, v, S(z)) = u$. Đặt
$$ h(\vec{x}) = \operatorname{cond} \bigl( f(\vec{x}), g(\vec{x}), \chi_A(\vec{x}) \bigr) $$
với $\chi_A$ từ @lem:hilp-indicator. Nếu $A(\vec{x})$ thì $\chi_A(\vec{x}) = S(0)$ và $h(\vec{x}) = f(\vec{x})$. Nếu $\neg A(\vec{x})$ thì $\chi_A(\vec{x})$ không phải là $S(0)$, nên nó bằng 0, và $h(\vec{x}) = g(\vec{x})$.
:::

::: solution exr:hilp-twin-primes

1. Câu đó là $\forall x \, \exists y \, ( x < y \wedge \mathrm{Prime}(y) \wedge \mathrm{Prime}(S(S(y))) )$. Lượng từ $\exists y$ không có cận và đứng sau $\forall x$. Điều này không chỉ ra rằng không có câu $\Pi_1$ nào tương đương với giả thuyết. Nó chỉ nói rằng dạng này không phải là một câu như vậy. Người ta chưa biết câu $\Pi_1$ nào mà ta chứng minh được là tương đương với giả thuyết.
2. Đó là câu $\forall x \, \exists y < S((x + \overline{10}) \cdot (x + \overline{10})) \, ( x < y \wedge \mathrm{Prime}(y) \wedge \mathrm{Prime}(S(S(y))) )$. Câu này kéo theo giả thuyết và nói nhiều hơn giả thuyết.
3. Ở dạng này, giả thuyết không phải là một câu $\Pi_1$. Nếu lý thuyết tập hợp chứng minh giả thuyết thì với mỗi số $n$, lý thuyết tập hợp chứng minh rằng có một cặp số nguyên tố sinh đôi lớn hơn $n$. Đây là một câu $\Sigma_1$. Một lý thuyết phi mâu thuẫn có thể chứng minh một câu $\Sigma_1$ sai. Vì vậy tính phi mâu thuẫn của lý thuyết tập hợp không loại trừ khả năng các cặp này dừng lại ở một chỗ nào đó.
:::

::: solution exr:hilp-from-lob
Câu $\mathrm{Con}_T$ là $\neg \Box_T \bot$, tức là $\Box_T \bot \rightarrow \bot$. Đây là tiền đề của định lý Löb cho câu $A = \bot$. Nếu $T \vdash \mathrm{Con}_T$ thì $T \vdash \bot$, và $T$ mâu thuẫn.
:::

::: solution exr:hilp-compose

1. Ta dịch các công thức của $\iota$ bằng $\kappa$. Miền là $\varepsilon(x) \wedge \delta^{\kappa}(x)$, ký hiệu quan hệ $R$ nhận công thức $(R^{\iota})^{\kappa}$, và ký hiệu hàm $f$ nhận $(f^{\iota})^{\kappa}$.
2. Lý thuyết $T$ chứng minh $A^{\iota}$ với mỗi tiên đề $A$ của $S$. Chứng minh của @thm:hilp-relative dịch một chứng minh trong $T$ thành một chứng minh trong $U$: nếu $T \vdash B$ với một câu $B$ thì $U \vdash B^{\kappa}$. Vậy $U \vdash (A^{\iota})^{\kappa}$. Công thức này tương đương với bản dịch của $A$ ở phần 1. Khác biệt duy nhất nằm ở các lượng từ. Công thức $\forall x \, (\delta(x) \rightarrow \dots)$ trở thành $\forall x \, (\varepsilon(x) \rightarrow (\delta^{\kappa}(x) \rightarrow \dots))$, và hai tiền đề có thể được nối bằng “và”. Trường hợp $\exists$ là tương tự. Cũng theo cách ấy, $U$ chứng minh hai điều kiện đầu của @def:hilp-theory-interpretation.
3. Lý thuyết $\mathsf{PRA}$ chứng minh $\mathrm{Con}_U \rightarrow \mathrm{Con}_T$ và $\mathrm{Con}_T \rightarrow \mathrm{Con}_S$, và do đó chứng minh $\mathrm{Con}_U \rightarrow \mathrm{Con}_S$.
:::

::: solution exr:hilp-finite-extension

1. Giả sử $T$ với $\neg A$ chứng minh $\bot$. Theo quy tắc cho $\neg$ trong logic cổ điển, $T$ chứng minh $A$. Điều này đã bị loại trừ.
2. Lý thuyết $T$ không chứng minh $A$, nên $T$ với $\neg A$ phi mâu thuẫn theo phần 1. Lý thuyết $T$ không chứng minh $\neg A$, nên $T$ với $\neg \neg A$ phi mâu thuẫn, và $\neg \neg A$ tương đương với $A$.
3. Lấy $T = \mathsf{PA}$ và $A = \mathrm{Con}_{\mathsf{PA}}$. Theo @thm:hilp-second và phần 1, $\mathsf{PA}$ với $\neg \mathrm{Con}_{\mathsf{PA}}$ phi mâu thuẫn. Lý thuyết này chứng minh câu $\Sigma_1$ “có một chứng minh của $\bot$ trong $\mathsf{PA}$”, và câu này sai. Mệnh đề được nhắc tới nói về các câu $\Pi_1$. Một câu $\Pi_1$ sai có một phản ví dụ $\bar{n}$, và $\mathsf{Q}$ kiểm tra được phản ví dụ ấy. Một câu $\Sigma_1$ sai có vô hạn trường hợp, tất cả đều sai, và không phép kiểm tra hữu hạn nào trong $\mathsf{Q}$ bao quát hết chúng.
:::

::: solution exr:hilp-bare-interpretation

1. Đặt tiên đề thứ $n$ của $\mathsf{PA}$ ở vị trí $2n$ và $\alpha_n$ ở vị trí $2n + 1$. Phép kiểm tra một chứng minh trong $\mathsf{PA}^{+}$ là đệ quy nguyên thủy, nên $\alpha_n$ là một hàm đệ quy nguyên thủy của $n$. Mô hình chuẩn thỏa mãn $\mathsf{PA}$ và $\mathrm{Con}_{\mathsf{PA}}$, nên $\mathsf{PA}^{+}$ phi mâu thuẫn. Do đó mỗi $\alpha_n$ thật ra là $0 = 0$, và $\mathsf{PA}$ chứng minh câu này.
2. Ta làm việc trong $\mathsf{PRA}$ và giả sử $q$ là một chứng minh của $0 = 1$ trong $\mathsf{PA}^{+}$. Khi đó $\alpha_q$ là $0 = 1$ theo định nghĩa, và nó là một tiên đề của $S$. Vậy $S$ chứng minh $0 = 1$, và $\mathrm{Con}_S$ sai.
3. Giả sử $\mathsf{PRA}$ chứng minh $\mathrm{Con}_{\mathsf{PA}} \rightarrow \mathrm{Con}_S$. Cùng với phần 2, $\mathsf{PRA}$ chứng minh $\mathrm{Con}_{\mathsf{PA}} \rightarrow \mathrm{Con}_{\mathsf{PA}^{+}}$. Lý thuyết $\mathsf{PA}^{+}$ chứa $\mathsf{PRA}$ và có tiên đề $\mathrm{Con}_{\mathsf{PA}}$, nên nó chứng minh $\mathrm{Con}_{\mathsf{PA}^{+}}$. Theo @thm:hilp-second, nó mâu thuẫn. Điều này sai. Trong @thm:hilp-relative, điều kiện thứ hai không đúng: với mỗi $n$ có một chứng minh của $\alpha_n$ trong $\mathsf{PA}$, nhưng không hàm đệ quy nguyên thủy nào viết ra các chứng minh này theo một cách mà $\mathsf{PRA}$ biết được điều đó.
:::

::: solution exr:hilp-strange-axioms

1. Nếu $\mathrm{Ax}^{*}(y)$ đúng thì $y = \alpha(n)$ là mã của một tiên đề. Ngược lại, cho $y = \alpha(n)$. Vì $\mathsf{PA}$ phi mâu thuẫn, không phép suy dẫn nào của $0 = 1$ chỉ dùng $\alpha(0), \dots, \alpha(n)$, và $\mathrm{Ax}^{*}(y)$ đúng.
2. Ta làm việc trong $\mathsf{PA}$. Giả sử $p$ là một phép suy dẫn của $0 = 1$ và mọi giả thiết mở của nó thỏa mãn $\mathrm{Ax}^{*}$. Theo sự kiện mà ta được phép dùng, $p$ có ít nhất một giả thiết mở. Với mỗi giả thiết mở $y$ có một số $n$ như trong $\mathrm{Ax}^{*}(y)$. Phép suy dẫn có hữu hạn giả thiết mở, nên ta có thể chọn một $n$ cho mỗi giả thiết và lấy số lớn nhất trong đó, gọi là $m$. Lý thuyết $\mathsf{PA}$ làm được điều này bằng quy nạp theo số các giả thiết. Mọi giả thiết mở của $p$ nằm trong số $\alpha(0), \dots, \alpha(m)$. Vậy $p$ là một phép suy dẫn của $0 = 1$ từ các tiên đề này. Nhưng $m$ đã được chọn cho một trong các giả thiết, và $\mathrm{Ax}^{*}$ nói rằng không có phép suy dẫn nào như vậy. Đây là một mâu thuẫn.
3. Định lý nói về $\mathrm{Con}_T$ được lập từ một danh sách đệ quy nguyên thủy các tiên đề, khi đó một chứng minh kiểm tra được. Công thức $\mathrm{Ax}^{*}(y)$ nói rằng một điều gì đó *không* tồn tại trong vô hạn phép suy dẫn. Nó đúng cho cùng các số như “$y$ có trong danh sách $\alpha$”, và $\mathsf{PA}$ không chứng minh sự tương đương này: nếu có nó, $\mathsf{PA}$ sẽ chứng minh $\mathrm{Con}_{\mathsf{PA}}$ từ $\mathrm{Con}^{*}$. Vậy $\mathrm{Con}^{*}$ đúng và chứng minh được, và nó nói ít hơn $\mathrm{Con}_{\mathsf{PA}}$.
:::

::: solution exr:hilp-least-number

1. Đặt $c(0) = 0$, và đặt $c(S(z)) = z$ nếu $b(z) = 1$ và $A(z)$, và $c(S(z)) = c(z)$ trong các trường hợp còn lại. Theo @exr:hilp-cases, $b$ và $c$ có các ký hiệu trong $\mathsf{PRA}$. (Ta định nghĩa cặp gồm hai giá trị bằng một phép đệ quy chung, hoặc dùng ký hiệu của $b$ trong đệ quy của $c$.)
2. Gọi công thức này là $E(z)$. Nó không có lượng từ. Mệnh đề $E(0)$ đúng vì $b(0) = 1$. Giả sử $E(z)$. Nếu $b(z) = 1$ và $\neg A(z)$ thì $b(S(z)) = 1$. Nếu $b(z) = 1$ và $A(z)$ thì $c(S(z)) = z$, và ta có $z < S(z)$, $A(z)$ và $b(z) = 1$. Nếu $b(z) \ne 1$ thì $c(S(z)) = c(z)$, và $E(z)$ cho $c(z) < z < S(z)$ cùng hai phần còn lại.
3. Quy nạp theo $z$ với $v$ cố định. Không $v$ nào nhỏ hơn 0. Giả sử khẳng định đúng với $z$, và cho $b(S(z)) = 1$ và $v < S(z)$. Khi đó $b(z) = 1$ và $\neg A(z)$. Hoặc $v < z$, và giả thiết quy nạp cho $\neg A(v)$, hoặc $v = z$. Với sự tương đương, giả sử $\forall v < z \, \neg A(v)$. Nếu $b(z) \ne 1$ thì phần 2 cho $c(z) < z$ và $A(c(z))$, một mâu thuẫn. Vậy $b(z) = 1$. Nếu ta bắt đầu với $\neg A$ thay cho $A$ thì hàm $b$ quyết định $\forall v < z \, A(v)$.
4. Giả sử $A(z)$. Khi đó $b(S(z)) = 0$. Đặt $y = c(S(z))$. Theo phần 2, ta có $A(y)$ và $b(y) = 1$, và theo phần 3 không $v < y$ nào thỏa mãn $A(v)$.
:::

::: solution exr:hilp-pi-one-reflection

1. Lấy $k = \operatorname{inst}_{\theta^{\circ}}$ từ phần 2 của @lem:hilp-operations.
2. Đây là @eq:hilp-sigma-complete cho công thức $C(x) = \neg \theta(x)$, vì $(\neg \theta)^{\circ}$ là $\neg \theta^{\circ}$.
3. Ta làm việc trong $\mathsf{PRA}$ và giả sử $\neg \theta(x)$. Theo phần 2, $T$ có một chứng minh của $\neg \theta^{\circ}(\dot{x})$, tức là $\theta^{\circ}(\dot{x}) \rightarrow \bot$. Cùng với chứng minh $k(x)$ của $\theta^{\circ}(\dot{x})$, phép toán $\operatorname{mp}$ cho một chứng minh của $\bot$ trong $T$. Vậy $\mathrm{Con}_T$ sai. Do đó $\mathsf{PRA} \vdash \mathrm{Con}_T \rightarrow \theta(x)$. Nếu $\mathsf{PRA}$ chứng minh $\mathrm{Con}_T$ thì nó sẽ chứng minh $\theta(x)$ mà không cần phương pháp lý tưởng nào.
4. Theo @exr:hilp-finite-extension, $T$ phi mâu thuẫn, nên $\mathrm{Con}_T$ đúng. Lý thuyết $T$ chứng minh $\Box_{\mathsf{PA}} \bot$, một câu $\Sigma_1$, và câu này sai. Các tiên đề của $\mathsf{PRA}$ và $\mathrm{Con}_T$ đúng trong các số tự nhiên, nên chúng không chứng minh một câu sai nào.
:::

::: solution exr:hilp-seven-signs
Chương trình là `Search` trong `examples/F13/checker`, và @sec:hilp-computing mô tả nó. Bảng dưới đây có các kết quả của nó. Hai cột cuối bằng nhau trong mỗi trường hợp.

| Nhiều nhất $n$ ký hiệu | Số hạng thức | Số đẳng thức | Cùng số ký hiệu $S$ | Tìm được |
| --- | --- | --- | --- | --- |
| 5 | 17 | 289 | 83 | 83 |
| 6 | 38 | 1444 | 384 | 384 |
| 7 | 89 | 7921 | 2025 | 2025 |
:::

::: solution exr:hilp-lean-invariant

```lean
import Mathlib

/-- Closed terms from `0`, `S` and `+`. -/
inductive Tm
  | zero : Tm
  | succ : Tm → Tm
  | add : Tm → Tm → Tm

namespace Tm

/-- The number of signs `S` in a term. -/
def countS : Tm → ℕ
  | zero => 0
  | succ t => countS t + 1
  | add t u => countS t + countS u

/-- `Der t u`: the equation `t = u` has a derivation. -/
inductive Der : Tm → Tm → Prop
  | refl (t) : Der t t
  | sym {t u} : Der t u → Der u t
  | trans {t u v} : Der t u → Der u v → Der t v
  | succ {t u} : Der t u → Der (succ t) (succ u)
  | left {t u} (v) : Der t u → Der (add t v) (add u v)
  | right {t u} (v) : Der t u → Der (add v t) (add v u)
  | addZero (t) : Der (add t zero) t
  | addSucc (t u) : Der (add t (succ u)) (succ (add t u))

/-- Each rule keeps the number of signs `S`. -/
theorem Der.countS_eq {t u : Tm} (h : Der t u) : t.countS = u.countS := by
  induction h <;> (try simp only [countS]) <;> omega

/-- The calculus of sums is consistent. -/
theorem not_der_zero_one : ¬ Der zero (succ zero) := by
  intro h
  have h' := h.countS_eq
  simp [countS] at h'

end Tm
```

Chiến thuật `induction h` cho một mục tiêu với mỗi quy tắc. Định nghĩa của `countS` biến mỗi mục tiêu thành một đẳng thức giữa các tổng, và `omega` chứng minh đẳng thức đó.
:::
