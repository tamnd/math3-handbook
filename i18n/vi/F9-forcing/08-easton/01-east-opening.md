---
title: "Các lũy thừa có thể là gì?"
source: content/F9-forcing/08-easton/01-east-opening.md
source_hash: "579d95ee"
translator: agent
reviewed_by: ""
---

Với mỗi bản số vô hạn $\kappa$ có một bản số $2^\kappa$, tức là lực lượng của $\mathcal{P}(\kappa)$. Hàm lớp cho ứng mỗi bản số vô hạn $\kappa$ với $2^\kappa$ là **hàm continuum**. GCH (@def:cof-gch) nói rằng hàm này cho ứng mỗi bản số với bản số kế tiếp của nó. Khi không có GCH, ta biết những gì?

## Một trò chơi với bốn giá trị

Bạn hãy chơi trò chơi sau. Hãy chọn bốn bản số vô hạn. Sau đó hãy thử tìm một mô hình của ZFC mà trong đó bốn bản số này là các giá trị
$$ 2^{\aleph_0}, \quad 2^{\aleph_1}, \quad 2^{\aleph_2}, \quad 2^{\aleph_3} . $$
Ta viết một cách chọn dưới dạng một danh sách gồm bốn chỉ số. Danh sách $(1, 2, 3, 4)$ có nghĩa là $2^{\aleph_0} = \aleph_1$, $2^{\aleph_1} = \aleph_2$ và cứ như vậy. Vậy đó là danh sách của GCH. Danh sách $(3, 5, 5, 7)$ có nghĩa là $2^{\aleph_0} = \aleph_3$, $2^{\aleph_1} = 2^{\aleph_2} = \aleph_5$ và $2^{\aleph_3} = \aleph_7$.

Một số danh sách thua ngay lập tức. Với danh sách $(4, 3, 4, 5)$, ta sẽ cần $2^{\aleph_1} < 2^{\aleph_0}$, nhưng mỗi tập con của $\omega$ là một tập con của $\omega_1$. Với danh sách $(2, 2, 2, 4)$, ta sẽ cần $2^{\aleph_2} = \aleph_2$, trái với định lý Cantor. Hai luật sau bao gồm mọi lý do thuộc loại này.

::: proposition prop:east-laws (Hai luật)
Cho $\kappa$ và $\lambda$ là các bản số vô hạn.

1. Nếu $\kappa \le \lambda$, thì $2^\kappa \le 2^\lambda$.
2. Ta có $\operatorname{cf}(2^\kappa) > \kappa$.
:::

::: proof
*Phần 1.* Nếu $\kappa \le \lambda$, thì $\mathcal{P}(\kappa) \subseteq \mathcal{P}(\lambda)$. *Phần 2* là @cor:cof-cof-power.
:::

Ta gọi chúng là luật thứ tự và luật độ đồng cuối. Hai luật đúng với mọi bản số vô hạn, chính quy cũng như kỳ dị. Luật độ đồng cuối bao gồm định lý Cantor: nếu $\mu$ là một bản số vô hạn, thì $\operatorname{cf}(\mu) \le \mu$, nên từ $\operatorname{cf}(\mu) > \kappa$ suy ra $\mu > \kappa$.

Luật thứ hai nói gì về một chỉ số? Theo @prop:cof-aleph-omega, ta có $\operatorname{cf}(\aleph_\alpha) = \operatorname{cf}(\alpha)$ với mỗi số thứ tự giới hạn $\alpha$. Với $\alpha = 0$ và với $\alpha$ là một số thứ tự kế tiếp, bản số $\aleph_\alpha$ là chính quy (@thm:cof-successor-regular). Vậy ta đọc được ngay luật này cho phép những giá trị nào tại $\aleph_n$ (@fig:east-laws).

| Giá trị | Độ đồng cuối của giá trị | Được phép cho $2^{\aleph_n}$ nếu |
|---|---|---|
| $\aleph_m$ | $\aleph_m$ | $m > n$ |
| $\aleph_\omega$ | $\aleph_0$ | không bao giờ |
| $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | luôn luôn |
| $\aleph_{\omega_1}$ | $\aleph_1$ | $n = 0$ |
| $\aleph_{\omega_2}$ | $\aleph_2$ | $n \le 1$ |
| $\aleph_{\omega_1 + \omega}$ | $\aleph_0$ | không bao giờ |

::: figure fig:east-laws {fig=f9-east-laws width=0.9}
Bản số $2^{\aleph_n}$ có thể có những giá trị nào? Mỗi cột ứng với một $n$. Một ô có dấu chéo bị luật độ đồng cuối cấm. Các chấm biểu diễn danh sách $(3, 5, 5, 7)$. Các ô tô bóng bị luật thứ tự cấm ngay khi ta biết chấm ở cột đứng trước.
:::

::: example ex:east-lists (Bốn danh sách)
Ta kiểm tra bốn danh sách bằng hai luật. @fig:east-laws cho thấy danh sách đầu tiên.

- Danh sách $(3, 5, 5, 7)$. Các chỉ số không giảm. Tại vị trí $n$, luật độ đồng cuối đòi hỏi một chỉ số lớn hơn $n$, và ta có $3 > 0$, $5 > 1$, $5 > 2$, $7 > 3$. Cả hai luật đều được thỏa mãn.
- Danh sách $(\omega + 1, \omega + 1, \omega + 1, \omega + 1)$. Bốn giá trị bằng nhau, nên luật thứ tự đúng. Bản số $\aleph_{\omega + 1}$ là chính quy và lớn hơn $\aleph_3$, nên luật độ đồng cuối đúng.
- Danh sách $(\omega, 5, 5, 7)$. Danh sách này vi phạm cả hai luật. Ta có $\operatorname{cf}(\aleph_\omega) = \aleph_0$, nên $\aleph_\omega$ không thể là $2^{\aleph_0}$. Ngoài ra $\aleph_\omega > \aleph_5$, nên các giá trị giảm.
- Danh sách $(\omega_1, \omega_1, \omega_1 + 1, \omega_1 + 1)$. Giá trị thứ nhất được phép, vì $\operatorname{cf}(\aleph_{\omega_1}) = \aleph_1 > \aleph_0$. Giá trị thứ hai không được phép, vì luật đòi hỏi một độ đồng cuối lớn hơn $\aleph_1$. Danh sách $(\omega_1, \omega_1 + 1, \omega_1 + 1, \omega_1 + 1)$ thỏa mãn cả hai luật.
:::

Nếu cả bốn chỉ số đều hữu hạn, thì phép kiểm tra không cần đến các độ đồng cuối. Danh sách không được giảm, và chỉ số tại vị trí $n$ phải lớn hơn $n$. Trong @exr:east-count-lists, bạn sẽ đếm các danh sách tốt có các chỉ số từ 1 đến 6.

## Câu hỏi của chương

Một danh sách vi phạm một luật thì không thể có trong bất cứ mô hình nào của ZFC. Nếu một danh sách thỏa mãn cả hai luật, thì có một mô hình cho danh sách đó không? Hai luật không trả lời câu hỏi này. Có thể có một luật thứ ba mà chưa ai tìm ra, chẳng hạn “nếu $2^{\aleph_0} = 2^{\aleph_1}$, thì $2^{\aleph_1} = 2^{\aleph_2}$”.

Nếu ZFC phi mâu thuẫn, thì không có luật thứ ba nào, cả cho bốn bản số lẫn cho tất cả các bản số chính quy cùng một lúc. Đây là định lý chính của chương. Một kế hoạch cho các bản số chính quy là một hàm $E$, và mô hình đến từ một poset phụ thuộc vào $E$. Ta bắt đầu với một giá trị, rồi sau đó xét hai giá trị.

Đối với các bản số kỳ dị, hai luật chưa phải là tất cả. Với những bản số kỳ dị có độ đồng cuối không đếm được, ZFC chứng minh một luật thứ ba, đó là định lý Silver trong Mục 8.8.

## Quy ước

Trong chương này, $M$ là một mô hình bắc cầu đếm được của ZFC. Như trước đây, điều kiện nhỏ hơn là điều kiện mạnh hơn, và $\mathbb{1}$ là điều kiện lớn nhất. Ta thường làm việc với giả thiết GCH đúng trong $M$. Một mô hình $M$ như vậy tồn tại nếu có một mô hình bắc cầu đếm được nào đó của ZFC, vì lớp $\mathbf{L}$ của $M$ là một mô hình như vậy (@thm:gchl-gch). Những từ như “bản số”, “chính quy” và ký hiệu $2^\kappa$ phụ thuộc vào mô hình, nên ta nêu tên mô hình. Khi $M$ và $M[G]$ có cùng các bản số và cùng các độ đồng cuối, hai từ đầu tiên có cùng một nghĩa trong cả hai mô hình, và ta có thể bỏ tên mô hình.

Mọi mục đều dùng một hệ quả của GCH. Nếu $\kappa$ là chính quy, thì $2^{<\kappa} = \kappa$, trong đó $2^{<\kappa}$ là cận trên nhỏ nhất của $2^\mu$ với các bản số $\mu < \kappa$, như trong @eq:pcar-weak-power. Với $\kappa = \omega$, đẳng thức này đúng cả khi không có GCH. Với $\kappa > \omega$, mỗi $2^\mu = \mu^+$ với bản số vô hạn $\mu < \kappa$ không vượt quá $\kappa$, và cận trên nhỏ nhất của các bản số $\mu^+$ là $\kappa$.

::: check chk:east-opening
1. Trong các danh sách $(2, 2, 3, 4)$, $(1, 3, 2, 5)$, $(1, 2, \omega, \omega + 1)$ và $(1, \omega_2, \omega_2 + 1, \omega_2 + 1)$, những danh sách nào thỏa mãn cả hai luật?
2. Hai luật có loại trừ được $2^{\aleph_0} = \aleph_{\omega_1 \cdot 2}$ không? Có loại trừ được $2^{\aleph_1} = \aleph_{\omega_1 \cdot 2}$ không?
3. Giả sử $2^{\aleph_4} = \aleph_5$. Khi đó $2^{\aleph_0}$ có thể là gì?
4. Tìm các bản số vô hạn $\kappa < \lambda$ sao cho luật độ đồng cuối tại $\lambda$ cho nhiều thông tin về giá trị $2^\kappa = 2^\lambda$ hơn luật đó tại $\kappa$.
:::
