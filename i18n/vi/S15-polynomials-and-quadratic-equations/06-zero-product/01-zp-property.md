---
title: "Tính chất tích bằng không"
source: content/S15-polynomials-and-quadratic-equations/06-zero-product/01-zp-property.md
source_hash: "a1f4e398"
translator: agent
reviewed_by: ""
---

Một người bạn nghĩ ra hai số và chỉ cho bạn biết tích của chúng. Nếu tích là 12, bạn không thể nói được nhiều về hai số đó: chúng có thể là 3 và 4, hoặc 2 và 6, hoặc $-1$ và $-12$, hoặc $\frac{1}{2}$ và 24, và cứ thế không bao giờ hết. Nhưng nếu tích là 0, bạn biết chắc chắn một điều: ít nhất một trong hai số bằng 0. Không tích nào khác cho nhiều thông tin như vậy. Mục này chứng minh sự kiện đó, và phần còn lại của chương dùng nó để giải phương trình.

## Hai thừa số

::: theorem thm:zp-zero-product (Tính chất tích bằng không)
Cho $a$ và $b$ là các số thực. Khi đó $ab = 0$ khi và chỉ khi $a = 0$ hoặc $b = 0$.
:::

Định lý có hai chiều. Nếu một thừa số bằng 0, thì tích bằng 0. Và nếu tích bằng 0, thì một thừa số bằng 0. Chiều thứ nhất là quy tắc $0 \cdot b = 0$ từ S10. Chiều thứ hai là chiều mới, và đó là chiều giúp giải phương trình. Ta gọi định lý này là **tính chất tích bằng không**.

::: proof
Trước hết, giả sử $a = 0$ hoặc $b = 0$. Mỗi số nhân với 0 đều bằng 0, nên $ab = 0$. (Quy tắc này đến từ tính chất phân phối: $0 \cdot b = (0 + 0)b = 0 \cdot b + 0 \cdot b$, và khi trừ $0 \cdot b$ khỏi hai vế, ta được $0 = 0 \cdot b$.)

Bây giờ giả sử $ab = 0$. Nếu $a = 0$, thì không còn gì phải chứng minh. Vậy giả sử $a \ne 0$. Khi đó $a$ có số nghịch đảo $\frac{1}{a}$, với $\frac{1}{a} \cdot a = 1$, và ta chỉ ra rằng $b = 0$:

| Bước | Lý do |
| --- | --- |
| $b = 1 \cdot b$ | 1 nhân với một số bằng chính số đó |
| $= \left(\frac{1}{a} \cdot a\right) b$ | $\frac{1}{a} \cdot a = 1$, vì $a \ne 0$ |
| $= \frac{1}{a} (ab)$ | tính chất kết hợp của phép nhân |
| $= \frac{1}{a} \cdot 0$ | $ab = 0$ theo giả thiết |
| $= 0$ | một số nhân với 0 bằng 0 |

Vậy trong mọi trường hợp, $a = 0$ hoặc $b = 0$.
:::

Từ “hoặc” trong định lý cho phép cả hai: khi $ab = 0$, có thể xảy ra trường hợp $a$ và $b$ đều bằng 0. Trong toán học, “$P$ hoặc $Q$” đúng khi $P$ đúng, khi $Q$ đúng, và khi cả hai đều đúng.

Chứng minh cho thấy định lý đến từ đâu: ta có thể chia cho mọi số khác 0. Trong một số hệ thống số mà bạn sẽ gặp sau này, điều này không đúng, và định lý cũng không đúng. Phần Ghi chú đưa ra một ví dụ từ số học của chiếc đồng hồ.

::: remark rem:zp-nonzero-product
Định lý có một dạng thứ hai, mà Chương 3 đã dùng cho bậc của một tích: nếu $a \ne 0$ và $b \ne 0$, thì $ab \ne 0$. Thật vậy, nếu $ab$ bằng 0, thì định lý sẽ làm cho $a$ hoặc $b$ bằng 0. Vậy một tích của các số khác 0 không bao giờ bằng 0.
:::

## Giải phương trình bằng tính chất này

Trong một phương trình, các số $a$ và $b$ của định lý có thể là các biểu thức chứa ẩn. Khi đó định lý biến một phương trình thành hai phương trình đơn giản hơn.

::: example ex:zp-first
Giải $(x - 5)(x + 2) = 0$.

Vế trái là tích của hai số $x - 5$ và $x + 2$. Theo @thm:zp-zero-product, tích bằng 0 khi và chỉ khi
$$ x - 5 = 0 \qquad \text{hoặc} \qquad x + 2 = 0, $$
tức là khi $x = 5$ hoặc $x = -2$. Vậy tập nghiệm là $\{5, -2\}$.

Kiểm tra: với $x = 5$ tích là $0 \cdot 7 = 0$, và với $x = -2$ tích là $(-7) \cdot 0 = 0$.
:::

Chú ý cụm từ “khi và chỉ khi” trong định lý. Nó cho hai điều cùng một lúc. Mỗi số mà ta tìm được là một nghiệm, và không có nghiệm nào khác: với mỗi $x$ khác, cả hai thừa số đều khác 0, và tích của chúng cũng vậy. Ví dụ, tại $x = 1$ tích là $(-4) \cdot 3 = -12$.

::: example ex:zp-second
Giải $(2x - 3)(x + 4) = 0$ và $x(x - 7) = 0$.

Với phương trình thứ nhất, $2x - 3 = 0$ hoặc $x + 4 = 0$. Vậy $x = \frac{3}{2}$ hoặc $x = -4$.

Với phương trình thứ hai, hai thừa số là $x$ và $x - 7$. Vậy $x = 0$ hoặc $x = 7$. Thừa số $x$ cho nghiệm 0; đừng quên nó.
:::

::: example ex:zp-same-factor
Giải $(x - 1)^2 = 0$.

Vế trái là $(x - 1)(x - 1)$, nên $x - 1 = 0$ hoặc $x - 1 = 0$. Cả hai trường hợp đều cho $x = 1$. Phương trình này chỉ có một nghiệm.
:::

::: example ex:zp-non-example
Tính chất này cần số 0 ở một vế. Phương trình $(x - 5)(x + 2) = 18$ không nói rằng $x - 5 = 18$ hoặc $x + 2 = 18$. Từ đó ta sẽ được $x = 23$ hoặc $x = 16$, và không số nào đúng: $18 \cdot 25 = 450$ và $11 \cdot 18 = 198$. Một tích của hai số có thể bằng 18 theo nhiều cách ($1 \cdot 18$, $2 \cdot 9$, $(-9) \cdot (-2)$, v.v.), nên các thừa số có thể là nhiều cặp số. Mục 3 chỉ ra cách giải một phương trình như vậy.
:::

Định lý có một hình ảnh. Hãy xem $x$ và $y$ là các tọa độ của một điểm trong mặt phẳng. Các điểm có $xy = 0$ là các điểm có $x = 0$ hoặc $y = 0$, nên chúng là các điểm của hai trục tọa độ (@fig:zp-axes). Ở ngoài các trục, tích $xy$ dương hoặc âm, và không bao giờ bằng 0.

::: figure fig:zp-axes {fig=s15-zp-axes width=0.5}
Các điểm $(x, y)$ có $xy = 0$ là các điểm của hai trục tọa độ, tô màu nhấn. Trong mỗi góc phần tư, tích $xy$ có một dấu, và không bao giờ bằng 0.
:::

## Ba thừa số trở lên

Một tích của ba số là $abc = (ab)c$. Nếu tích đó bằng 0, thì theo định lý $ab = 0$ hoặc $c = 0$, và nếu $ab = 0$, thì $a = 0$ hoặc $b = 0$. Vậy ta có một quy tắc cho ba thừa số.

::: corollary cor:zp-three-factors (Tích của ba thừa số bằng không)
Cho $a$, $b$ và $c$ là các số thực. Khi đó $abc = 0$ khi và chỉ khi $a = 0$ hoặc $b = 0$ hoặc $c = 0$.
:::

::: proof
Ta có $abc = (ab)c$. Theo @thm:zp-zero-product, áp dụng cho hai số $ab$ và $c$, tích này bằng 0 khi và chỉ khi $ab = 0$ hoặc $c = 0$. Lại theo @thm:zp-zero-product, $ab = 0$ khi và chỉ khi $a = 0$ hoặc $b = 0$. Gộp lại, $abc = 0$ khi và chỉ khi $a = 0$ hoặc $b = 0$ hoặc $c = 0$.
:::

Cùng lập luận đó đúng với bốn thừa số, năm thừa số, v.v.: với bất kỳ số lượng thừa số thực nào, tích bằng 0 khi và chỉ khi ít nhất một thừa số bằng 0. Mục 5 dùng quy tắc này.

::: example ex:zp-three
Giải $x(x - 1)(3x + 2) = 0$. Theo @cor:zp-three-factors, $x = 0$ hoặc $x - 1 = 0$ hoặc $3x + 2 = 0$. Vậy các nghiệm là $0$, $1$ và $-\frac{2}{3}$.
:::

::: pitfall pit:zp-only-zero (Tính chất này chỉ dành cho số 0)
Từ $ab = 0$ ta có thể kết luận rằng $a = 0$ hoặc $b = 0$. Từ $ab = 1$, hoặc $ab = 6$, ta không thể kết luận điều gì tương tự. Số 0 đặc biệt vì 0 nhân với mỗi số đều bằng 0. Trước khi dùng tính chất này, hãy kiểm tra rằng một vế của phương trình bằng 0 và vế kia là một tích.
:::

::: pitfall pit:zp-sum (Một tổng không phải là một tích)
Phương trình $x^2 + 5x = 0$ chưa có dạng “tích $= 0$”: vế trái của nó là một tổng của hai hạng tử. Hãy phân tích thành nhân tử trước: $x(x + 5) = 0$. Chỉ sau đó mới dùng tính chất: $x = 0$ hoặc $x = -5$.
:::

::: check chk:zp-property
1. Giải $(x + 3)(x - 8) = 0$ và $(4x - 1)(2x + 5) = 0$.
2. Giải $5x(x + 9) = 0$. Vì sao thừa số 5 không cho nghiệm nào?
3. Giải $(x - 2)(x + 1)(x - 6) = 0$.
4. Một người bạn nói: “Nếu $ab = 0$, thì $a$ và $b$ đều bằng 0.” Hãy đưa ra một ví dụ chỉ ra chỗ sai.
:::
