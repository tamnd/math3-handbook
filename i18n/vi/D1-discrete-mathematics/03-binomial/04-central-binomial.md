---
title: Hệ số nhị thức trung tâm
source: content/D1-discrete-mathematics/03-binomial/04-central-binomial.md
source_hash: "ce5a3c6e"
translator: agent
reviewed_by: ""
---

Hàng $2n$ của tam giác Pascal có một số lẻ các số, $2n + 1$ số, nên nó có một số ở giữa. Số đó lớn nhất trong hàng, và nó xuất hiện trong nhiều bài toán đếm. Nó đếm các đường đi trên lưới từ $(0,0)$ tới $(n,n)$, đếm số cách được đúng $n$ lần mặt ngửa khi tung một đồng xu $2n$ lần, và nó bằng tổng bình phương các số của hàng $n$. Mục này cho biết nó lớn cỡ nào.

::: definition def:central-binomial (Hệ số nhị thức trung tâm)
Với $n \ge 0$, **hệ số nhị thức trung tâm** là $\binom{2n}{n}$.
:::

::: lean def:central-binomial
:::

Các giá trị đầu tiên, với $n = 0, 1, \dots, 8$, là
$$ 1, \ 2, \ 6, \ 20, \ 70, \ 252, \ 924, \ 3432, \ 12870 . $$
Mỗi số xấp xỉ 4 lần số đứng trước, và nhỏ hơn một chút. Phần còn lại của mục này làm rõ nhận xét đó.

## Hình dạng của một hàng

::: proposition prop:bin-unimodal (Các số tăng lên rồi giảm xuống)
Cho $n \ge 1$. Với $0 \le k < n$,
$$ \frac{\binom{n}{k+1}}{\binom{n}{k}} = \frac{n - k}{k + 1} . $$
Do đó $\binom{n}{k} < \binom{n}{k+1}$ khi $k < (n-1)/2$, hai số bằng nhau khi $k = (n-1)/2$, và $\binom{n}{k} > \binom{n}{k+1}$ khi $k > (n-1)/2$.
:::

::: proof
Theo @eq:bin-factorial-formula,
$$ \frac{\binom{n}{k+1}}{\binom{n}{k}} = \frac{n!}{(k+1)!\,(n-k-1)!} \cdot \frac{k!\,(n-k)!}{n!} = \frac{n-k}{k+1} . $$
Tỉ số lớn hơn 1 khi và chỉ khi $n - k > k + 1$, tức là khi $k < (n-1)/2$, và nó bằng 1 khi và chỉ khi $k = (n-1)/2$.
:::

::: lean prop:bin-unimodal
:::

Vậy mỗi hàng tăng dần tới phần giữa rồi giảm dần, như trong @fig:binomial-rows. Trong một hàng chẵn $2n$, phần tăng dừng ở $k = n$, và $\binom{2n}{n}$ lớn hơn mọi số khác của hàng. Trong một hàng lẻ, hai số ở giữa bằng nhau và lớn nhất. Một dãy tăng lên rồi giảm xuống được gọi là dãy đơn đỉnh.

## Chặn bằng các lũy thừa của 4

::: proposition prop:central-binomial-bounds (Các chặn của hệ số nhị thức trung tâm)
Với mọi $n \ge 0$,
$$ \frac{4^n}{2n + 1} \le \binom{2n}{n} \le 4^n . $$
:::

::: proof
Hàng $2n$ có $2n + 1$ số, và theo @cor:bin-row-sum tổng của chúng bằng $2^{2n} = 4^n$. Mọi số đều dương, nên riêng số $\binom{2n}{n}$ không vượt quá tổng $4^n$. Theo @prop:bin-unimodal, $\binom{2n}{n}$ là số lớn nhất trong $2n + 1$ số, nên nó không nhỏ hơn trung bình cộng của chúng, tức là $4^n / (2n + 1)$.
:::

::: lean prop:central-binomial-bounds
:::

Chứng minh chỉ dùng hai sự kiện: tổng của hàng và vị trí của đỉnh. @fig:central-binomial minh họa chúng trên hàng 20: các cột có tổng bằng $2^{20}$, chiều cao trung bình của chúng là $2^{20}/21$, và cột ở giữa cao hơn mức trung bình.

::: figure fig:central-binomial {fig=d1-central-binomial width=0.9}
Hàng 20 của tam giác Pascal dưới dạng biểu đồ cột. Cột tại $k$ có chiều cao $\binom{20}{k}$, và cột cao nhất là $\binom{20}{10} = 184\,756$. Đường nét đứt là chiều cao trung bình $2^{20}/21 \approx 49\,932$, chính là cận dưới của @prop:central-binomial-bounds với $n = 10$. Cận trên $4^{10} = 1\,048\,576$ nằm rất xa phía trên đỉnh của biểu đồ.
:::

Hai chặn chênh nhau một thừa số $2n + 1$. Để tìm độ lớn thực sự, ta viết hệ số trung tâm thành một tích. Vì $(2n)! = (2 \cdot 4 \cdots 2n) \cdot (1 \cdot 3 \cdots (2n-1)) = 2^n n! \cdot (1 \cdot 3 \cdots (2n-1))$ nên
$$ \binom{2n}{n} = \frac{(2n)!}{n!\,n!} = \frac{2^n \cdot 1 \cdot 3 \cdots (2n-1)}{n!} = 4^n \prod_{k=1}^{n} \frac{2k-1}{2k} . $$ {#eq:bin-central-product}
Với $n = 3$: $64 \cdot \frac12 \cdot \frac34 \cdot \frac56 = 20$. @exr:bin-central-sharp dùng @eq:bin-central-product để chứng minh
$$ \frac{4^n}{2\sqrt{n}} \le \binom{2n}{n} \le \frac{4^n}{\sqrt{2n+1}} \qquad (n \ge 1) . $$
Công thức Stirling của N1 Chương 12 cho giới hạn: $\binom{2n}{n} \sqrt{\pi n} / 4^n \to 1$. Vậy độ lớn thực sự vào khoảng $4^n / \sqrt{\pi n}$, gần với trung bình nhân của hai chặn trong @prop:central-binomial-bounds.

::: example ex:bin-coin-tosses (Đúng một nửa là mặt ngửa)
Tung một đồng xu cân đối $2n$ lần. Cả $4^n$ dãy mặt ngửa và mặt sấp đều đồng khả năng, và có $\binom{2n}{n}$ dãy có đúng $n$ lần mặt ngửa. Vậy xác suất được đúng $n$ lần mặt ngửa là $\binom{2n}{n}/4^n$. Với 100 lần tung, $n = 50$, các chặn ở trên cho xác suất nằm giữa $1/(2\sqrt{50}) \approx 0.071$ và $1/\sqrt{101} \approx 0.0995$. Giá trị chính xác là $0.0796$, và $1/\sqrt{50\pi} \approx 0.0798$. Kết quả có khả năng nhất lại xảy ra chưa tới một lần trong mười hai lần.
:::

## Các số nguyên tố ở giữa

Hệ số trung tâm cũng mang thông tin về các số nguyên tố. Mọi số nguyên tố $p$ với $n < p \le 2n$ đều là ước của $\binom{2n}{n}$. Thật vậy, $p$ chia hết tử số $(2n)!$, vì $p$ là một thừa số của nó. Nhưng $p$ không chia hết $n!\,n!$, vì mọi thừa số của $n!$ đều nhỏ hơn $p$, và một số nguyên tố chia hết một tích thì chia hết một thừa số của tích đó (F1 Chương 9). Vì $\binom{2n}{n}\,n!\,n! = (2n)!$ nên số nguyên tố $p$ chia hết $\binom{2n}{n}$.

::: example ex:bin-primes-middle (Các số nguyên tố giữa 10 và 20)
Các số nguyên tố $p$ với $10 < p \le 20$ là 11, 13, 17 và 19, có tích bằng $46\,189$. Và $\binom{20}{10} = 184\,756 = 4 \cdot 46\,189$.
:::

Khi nhiều số nguyên tố khác nhau cùng chia hết một số thì tích của chúng cũng chia hết số đó (F1 Chương 9). Vậy tích các số nguyên tố trong $(n, 2n]$ chia hết $\binom{2n}{n}$ và không vượt quá $4^n$. Một tích của nhiều số nguyên tố lớn hơn $n$ không thể nhỏ như thế, nên giữa $n$ và $2n$ không thể có quá nhiều số nguyên tố. @exr:bin-primes-product theo ý tưởng này để chặn tích của mọi số nguyên tố không vượt quá $m$. P. Erdős đã dùng chính hệ số này để chứng minh rằng giữa $n$ và $2n$ luôn có một số nguyên tố (xem phần ghi chú).

::: check chk:bin-central
1. Kiểm tra @prop:central-binomial-bounds với $n = 4$.
2. Những số nào của hàng 9 là lớn nhất? Hãy dùng @prop:bin-unimodal.
3. Tính $\binom{8}{4}$ từ @eq:bin-central-product.
:::
