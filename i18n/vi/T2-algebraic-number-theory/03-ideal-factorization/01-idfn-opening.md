---
title: "Nghiệm còn thiếu"
source: content/T2-algebraic-number-theory/03-ideal-factorization/01-idfn-opening.md
source_hash: "8eb83f1d"
translator: agent
reviewed_by: ""
---

Trong @sec:nfld-opening phương trình
$$ y^2 + 26 = x^3 $$ {#eq:idfn-26}
có các nghiệm $(3, \pm 1)$ và $(35, \pm 207)$. Chứng minh ở đó giả thiết phân tích duy nhất trong $\mathbb{Z}[\sqrt{-26}]$ và chỉ tìm ra cặp thứ hai. Nghiệm $(3, 1)$ thuộc về hai cách phân tích trong @eq:nfld-27,
$$ 3 \cdot 3 \cdot 3 = 27 = \beta\beta', \qquad \beta = 1 + \sqrt{-26}, \quad \beta' = 1 - \sqrt{-26} , $$
trong đó mọi nhân tử đều bất khả quy (@ex:nfld-27).

## Một ước chung không phải là một số

Các số $3$ và $\beta$ là bất khả quy, và không số nào chia hết số kia. Vậy các ước chung của chúng trong $\mathbb{Z}[\sqrt{-26}]$ là $1$ và $-1$. Thế nhưng chúng cư xử như thể có chung một thứ gì đó, vì ước $3$ của $\beta\beta'$ không chia hết $\beta$ mà cũng không chia hết $\beta'$.

Trong $\mathbb{Z}$ ước chung lớn nhất của $a$ và $b$ sinh ra iđêan gồm mọi $ra + sb$. Vậy ta lấy chính iđêan đó thay cho số còn thiếu:
$$ \mathfrak{q} = (3, \beta), \qquad \mathfrak{q}' = (3, \beta') . $$
Các tích của các phần tử sinh sinh ra tích của hai iđêan. Ta dùng $\beta + \beta' = 2$ và $\beta\beta' = 27$, nên $\beta^2 = 2\beta - 27$.

- $\mathfrak{q}^2 = (9, 3\beta, \beta^2) = (9, 3\beta, 2\beta) = (9, \beta)$, vì $27$ là một bội của $9$.
- $\mathfrak{q}^3 = (3, \beta)(9, \beta)$ chứa $3\beta$ và $\beta^2 + 27 = 2\beta$, nên chứa $\beta$. Mọi phần tử sinh $27, 3\beta, 9\beta, \beta^2$ của nó đều là bội của $\beta$. Vậy $\mathfrak{q}^3 = (\beta)$.
- $\mathfrak{q}\mathfrak{q}' = (9, 3\beta, 3\beta', 27) = 3(3, \beta, \beta', 9)$. Iđêan cuối cùng chứa $3$ và $\beta + \beta' = 2$, nên chứa $1$. Vậy $\mathfrak{q}\mathfrak{q}' = (3)$.

Tương tự $\mathfrak{q}'^3 = (\beta')$. Bây giờ cả hai cách phân tích có cùng một nguồn:
$$ (3)(3)(3) = (\mathfrak{q}\mathfrak{q}')^3 = \mathfrak{q}^3\mathfrak{q}'^3 = (\beta)(\beta') . $$ {#eq:idfn-27}
@fig:idfn-opening cho thấy hai cách gom nhóm. Iđêan $\mathfrak{q}$ không có phần tử sinh. Một phần tử sinh sẽ chia hết $3$ và $\beta$, nên nó sẽ là $\pm 1$. Khi đó $\mathfrak{q}$ và $\mathfrak{q}^3 = (\beta)$ sẽ là toàn bộ vành, nhưng $\beta$ không khả nghịch.

## Bước sai

Chứng minh cũ nói: các nhân tử $y + \sqrt{-26}$ và $y - \sqrt{-26}$ không có ước chung, và tích của chúng là một lập phương, nên mỗi nhân tử là một lập phương. Ta sẽ thấy rằng điều này đúng với các iđêan. Nếu các iđêan $(y + \sqrt{-26})$ và $(y - \sqrt{-26})$ không có nhân tử chung, thì
$$ (y + \sqrt{-26}) = \mathfrak{a}^3 $$ {#eq:idfn-cube}
với một iđêan $\mathfrak{a}$. Chứng minh cần thêm một bước, từ “$\mathfrak{a}^3$ có một phần tử sinh” đến “$\mathfrak{a}$ có một phần tử sinh”. Với $y = 1$ bước này sai, vì $\mathfrak{a} = \mathfrak{q}$.

## Một câu trả lời đúng với một lý do sai

Lấy $y^2 + 5 = x^3$. Cùng chứng minh đó trong $\mathbb{Z}[\sqrt{-5}]$ đặt $y + \sqrt{-5} = (a + b\sqrt{-5})^3$. Các hệ số của $\sqrt{-5}$ cho $b(3a^2 - 5b^2) = 1$. Vậy $b = \pm 1$ và $3a^2 = 5 \pm 1$, điều mà không số nguyên $a$ nào thỏa mãn. Chứng minh nói rằng không có nghiệm, và một phép tìm kiếm cũng không thấy nghiệm nào. Nhưng lý do của nó là sai, vì $\mathbb{Z}[\sqrt{-5}]$ cũng không có phân tích duy nhất. T1 đã tìm ra hai cách phân tích của $6$ ở đó (T1, @exr:sqs-sqrt-minus-5), và các iđêan cũng giải thích chúng.

::: example ex:idfn-six (Hai cách phân tích của 6)
Cho $\alpha = 1 + \sqrt{-5}$ và $\alpha' = 1 - \sqrt{-5}$, nên $6 = 2 \cdot 3 = \alpha\alpha'$. Đặt
$$ \mathfrak{p}_2 = (2, \alpha), \qquad \mathfrak{p}_3 = (3, \alpha), \qquad \mathfrak{p}_3' = (3, \alpha') . $$
Khi đó $\mathfrak{p}_2\mathfrak{p}_3 = (6, 2\alpha, 3\alpha, \alpha^2)$. Mọi phần tử sinh đều là bội của $\alpha$, và $3\alpha - 2\alpha = \alpha$. Vậy $\mathfrak{p}_2\mathfrak{p}_3 = (\alpha)$. Liên hợp của $\mathfrak{p}_2$ là $(2, \alpha') = \mathfrak{p}_2$, vì $\alpha' = 2 - \alpha$. Vậy $\mathfrak{p}_2\mathfrak{p}_3' = (\alpha')$. Theo A7, @prop:dede-quadratic-primes, $\mathfrak{p}_2^2 = (2)$ và $\mathfrak{p}_3\mathfrak{p}_3' = (3)$. Cả hai cách phân tích của $6$ đều là các cách gom nhóm của $\mathfrak{p}_2\,\mathfrak{p}_2\,\mathfrak{p}_3\,\mathfrak{p}_3'$.
:::

Vì sao bước sau @eq:idfn-cube thất bại với $-26$ mà không gây hại với $-5$? Câu trả lời là một nhóm hữu hạn thuộc về trường. Nó có cấp $6$ với $\sqrt{-26}$ và cấp $2$ với $\sqrt{-5}$, và chỉ $6$ chia hết cho $3$. Các mục tiếp theo làm cho điều này chính xác, và sau đó @sec:idfn-equations trở lại với cả hai phương trình.

::: check chk:idfn-opening
1. Chứng tỏ rằng $\mathfrak{q} = (3, 2 - \sqrt{-26})$.
2. Iđêan $\mathfrak{q}^2\mathfrak{q}'$ là cách thứ ba để gom ba trong sáu iđêan phía sau $27$. Nó có phải là iđêan chính không?
3. Các số $3$ và $7$ là bất khả quy trong $\mathbb{Z}[\sqrt{-5}]$, và $21 = 3 \cdot 7 = (4 + \sqrt{-5})(4 - \sqrt{-5})$. Tính $(3, 4 + \sqrt{-5})(7, 4 + \sqrt{-5})$.
:::
