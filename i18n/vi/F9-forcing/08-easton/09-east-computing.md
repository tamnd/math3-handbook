---
title: "Tính toán"
source: content/F9-forcing/08-easton/09-east-computing.md
source_hash: "3f27d8e1"
translator: agent
reviewed_by: ""
---

Hãy đưa cho chương trình một kế hoạch $E$ và hai chỉ số $\alpha$ và $\beta$. Chương trình trả lời bằng chỉ số của $\aleph_\alpha^{\aleph_\beta}$ trong mô hình $M[G]$ của @thm:east-easton. Nếu kế hoạch vi phạm một luật, chương trình từ chối kế hoạch đó và nêu tên lỗi. Để làm được như vậy, ta cần một quy tắc cho mọi lũy thừa $\kappa^\lambda$, chứ không chỉ cho $2^\lambda$. SCH cho một quy tắc như vậy, và quy tắc này chỉ cần các giá trị của $2^\lambda$.

::: proposition prop:east-powers (Mọi lũy thừa khi có SCH)
Giả sử SCH đúng, và cho $\kappa$ và $\lambda$ là các bản số vô hạn.

1. Nếu $\kappa \le 2^\lambda$, thì $\kappa^\lambda = 2^\lambda$.
2. Nếu $2^\lambda < \kappa$ và $\lambda < \operatorname{cf}(\kappa)$, thì $\kappa^\lambda = \kappa$.
3. Nếu $2^\lambda < \kappa$ và $\operatorname{cf}(\kappa) \le \lambda$, thì $\kappa^\lambda = \kappa^+$.
4. Cho $\kappa$ là kỳ dị và $\rho = 2^{<\kappa}$. Nếu $2^\mu = \rho$ với một $\mu < \kappa$ nào đó, thì $2^\kappa = \rho$. Nếu không, thì $2^\kappa = \rho^+$.
:::

::: proof
*Phần 1.* Ta có $2^\lambda \le \kappa^\lambda \le (2^\lambda)^\lambda = 2^\lambda$.

*Phần 2 và phần 3.* Ta cố định $\lambda$ và dùng quy nạp theo $\kappa > 2^\lambda$. Trước hết cho $\kappa = \nu^+$. Khi đó $\nu \ge 2^\lambda$, và theo phần 1 hoặc theo giả thiết quy nạp, ta có $\nu^\lambda \le \nu^+ = \kappa$. Công thức Hausdorff (@thm:cof-hausdorff) cho $\kappa^\lambda = \kappa \cdot \nu^\lambda = \kappa$. Đây là phần 2, vì $\kappa$ là chính quy và $\lambda < \kappa$.

Bây giờ cho $\kappa$ là một bản số giới hạn. Với mỗi bản số $\nu < \kappa$, ta có $\nu^\lambda < \kappa$, theo phần 1 hoặc theo giả thiết quy nạp. Nếu $\lambda < \operatorname{cf}(\kappa)$, thì mỗi hàm từ $\lambda$ vào $\kappa$ đều bị chặn. Vậy $\kappa^\lambda$ không vượt quá tổng của $|\alpha|^\lambda$ với mọi $\alpha < \kappa$, và tổng này không vượt quá $\kappa \cdot \kappa = \kappa$.

Giả sử $\theta = \operatorname{cf}(\kappa) \le \lambda$. Khi đó $\kappa$ là kỳ dị. Ta viết $\kappa$ thành cận trên nhỏ nhất của các bản số vô hạn $\kappa_i < \kappa$ với $i < \theta$. Theo định lý König (@thm:cof-konig), ta có $\kappa = \sum_{i < \theta} \kappa_i < \prod_{i < \theta} \kappa_i^+$. Các bản số $\nu_i = \kappa_i^+$ nhỏ hơn $\kappa$, và các lũy thừa $\nu_i^\lambda$ cũng vậy. Vậy
$$ \kappa^\lambda \le \Bigl( \prod_{i < \theta} \nu_i \Bigr)^\lambda = \prod_{i < \theta} \nu_i^\lambda \le \kappa^\theta \le \kappa^\lambda . $$
Do đó $\kappa^\lambda = \kappa^\theta$. Ta có $2^\theta \le 2^\lambda < \kappa$, và SCH cho $\kappa^\theta = \kappa^+$.

*Phần 4.* Đặt $\theta = \operatorname{cf}(\kappa)$. Theo @eq:east-singular-power, ta có $2^\kappa = \rho^\theta$. Trong trường hợp thứ nhất, lấy $\mu < \kappa$ thỏa mãn $\mu \ge \theta$ và $2^\mu = \rho$. Khi đó $\rho^\theta = 2^{\mu \cdot \theta} = \rho$. Trong trường hợp thứ hai, ta có $\operatorname{cf}(\rho) = \theta$ và $2^\theta < \rho$. Áp dụng phần 3 cho $\rho$, ta được $\rho^\theta = \rho^+$.
:::

Vậy khi có SCH, hàm $\kappa \mapsto 2^\kappa$ trên các bản số chính quy xác định mọi lũy thừa. Phần 4 phù hợp với @prop:east-singular, và cho thấy rằng quy tắc trong mệnh đề đó chỉ cần SCH.

## Máy tính lũy thừa

Chương trình làm việc với các chỉ số chứ không với các bản số. Chương trình nhận các số thứ tự $\alpha < \omega_\omega$ có dạng
$$ \alpha = \omega_k \cdot c_{k + 1} + \dots + \omega_1 \cdot c_2 + \omega \cdot c_1 + c_0 $$ {#eq:east-index}
với các số tự nhiên $c_i$. Chương trình lưu danh sách $(c_0, c_1, \dots, c_{k + 1})$. Hai số thứ tự như vậy được so sánh tại vị trí cuối cùng mà hai danh sách khác nhau. Nếu $c_0 > 0$, thì $\aleph_\alpha$ là một bản số kế tiếp và là chính quy. Nếu $c_0 = 0$ và $\alpha > 0$, thì số hạng cuối cùng quyết định độ đồng cuối: $\operatorname{cf}(\alpha) = \omega_j$ với $j$ nhỏ nhất thỏa mãn $c_{j + 1} > 0$. Chẳng hạn, $\operatorname{cf}(\aleph_{\omega_2 + \omega_1}) = \aleph_1$.

Một bảng cho $E$ là một danh sách các quy tắc có các điểm bắt đầu tăng dần. Có hai loại quy tắc.

- Quy tắc “$2^{\aleph_\alpha} = \aleph_\gamma$” cho một giá trị.
- Quy tắc “$2^{\aleph_\alpha} = \aleph_{\alpha + k}$ từ $\aleph_\delta$ trở lên với $k \ge 1$” cho các giá trị tại mọi bản số chính quy cho đến điểm bắt đầu của quy tắc tiếp theo.

::: algorithm alg:east-calculator (Một máy tính cho các lũy thừa của các aleph)
Đầu vào: một bảng cho $E$, và các chỉ số $\alpha$ và $\beta$ có dạng @eq:east-index. Đầu ra: chỉ số $\gamma$ thỏa mãn $\aleph_\alpha^{\aleph_\beta} = \aleph_\gamma$ trong $M[G]$, hoặc một quy tắc của bảng vi phạm một luật.

1. Kiểm tra giá trị đầu tiên của mỗi quy tắc. Nếu giá trị này nhỏ hơn một giá trị đứng trước, hoặc độ đồng cuối của giá trị này không lớn hơn bản số mà tại đó quy tắc cho giá trị này, thì từ chối bảng và nêu tên quy tắc.
2. Tìm $\pi$ thỏa mãn $2^{\aleph_\beta} = \aleph_\pi$.
   1. Nếu $\aleph_\beta$ là chính quy, thì $\aleph_\pi$ là giá trị trong bảng, hoặc là bản số nhỏ nhất mà phần 3 của @thm:east-easton cho phép.
   2. Nếu $\aleph_\beta$ là kỳ dị, tìm $\sigma$ sao cho $\aleph_\sigma$ là cận trên nhỏ nhất của các $2^{\aleph_\delta}$ với $\delta < \beta$. Nếu $\operatorname{cf}(\aleph_\sigma) > \aleph_\beta$, thì $\pi = \sigma$. Nếu không, thì $\pi = \sigma + 1$.
3. Nếu $\alpha \le \pi$, trả lời $\pi$.
4. Nếu $\aleph_\beta < \operatorname{cf}(\aleph_\alpha)$, trả lời $\alpha$. Nếu không, trả lời $\alpha + 1$.
:::

Bước 1 là đủ cho mọi bản số của miền xác định. Trong một quy tắc loại thứ hai, giá trị đầu tiên là một bản số kế tiếp, và các giá trị sau cũng vậy, nên luật độ đồng cuối cũng đúng với các giá trị sau. Bước 2 là @thm:east-easton với $\aleph_\beta$ chính quy và là @prop:east-singular với $\aleph_\beta$ kỳ dị. Bước 3 và bước 4 là ba phần đầu của @prop:east-powers. Ta được phép dùng ba phần này, vì SCH đúng trong $M[G]$ theo @prop:east-sch-models. @fig:east-calculator cho thấy mọi quyết định.

::: figure fig:east-calculator {fig=f9-east-calculator width=0.95}
Các quyết định của máy tính cho $\aleph_\alpha^{\aleph_\beta}$. Các câu hỏi phía trên tìm $\pi$ thỏa mãn $2^{\aleph_\beta} = \aleph_\pi$. Các câu hỏi phía dưới so sánh $\aleph_\alpha$ với $\aleph_\pi$. Đường được đánh dấu là phép tính $\aleph_\omega^{\aleph_1}$ trong mô hình có $2^{\aleph_0} = \aleph_3$ và $2^{\aleph_1} = \aleph_5$.
:::

Với kế hoạch $E(\aleph_0) = \aleph_\omega$, chương trình trả lời “rule 0: cf(aleph_w) is not greater than aleph_0”. Sau đây là bước 2, với $a$ thay cho $\beta$. Hàm `below` tìm cận trên nhỏ nhất.

```go file=examples/F9/easton/calculator.go region=two
if a.Regular() {
    return t.regular(a)
}
s := t.below(a) // aleph_s is the supremum of 2^aleph_b for b < a
if a.Less(s.Cof()) {
    return s
}
return s.Plus(1)
```

Bước 3 và bước 4 là một lệnh `switch`.

```go file=examples/F9/easton/calculator.go region=power
p := t.Two(b)
switch {
case a.Cmp(p) <= 0: // aleph_a <= 2^aleph_b
    return p
case b.Less(a.Cof()): // aleph_b < cf(aleph_a)
    return a
default:
    return a.Plus(1)
}
```

::: example ex:east-table (Các lũy thừa trong năm mô hình)
Các hàng là các hàm Easton trên một mô hình của GCH, và các cột là các bản số $\kappa$. Chương trình tìm $2^\kappa$.

| Hàm Easton | $\aleph_0$ | $\aleph_1$ | $\aleph_3$ | $\aleph_\omega$ | $\aleph_{\omega + 1}$ |
|---|---|---|---|---|---|
| không có (GCH) | $\aleph_1$ | $\aleph_2$ | $\aleph_4$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 2}$ |
| $\aleph_0 \mapsto \aleph_3$, $\aleph_1 \mapsto \aleph_5$ | $\aleph_3$ | $\aleph_5$ | $\aleph_5$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 2}$ |
| $\aleph_\alpha \mapsto \aleph_{\alpha + 2}$ | $\aleph_2$ | $\aleph_3$ | $\aleph_5$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 3}$ |
| $\aleph_n \mapsto \aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 1}$ | $\aleph_{\omega + 2}$ |
| $\aleph_0 \mapsto \aleph_{\omega_1}$ | $\aleph_{\omega_1}$ | $\aleph_{\omega_1 + 1}$ | $\aleph_{\omega_1 + 1}$ | $\aleph_{\omega_1 + 1}$ | $\aleph_{\omega_1 + 1}$ |

Đối với hàng thứ tư, một quy tắc tại $\aleph_0$ là đủ, vì phần 3 của @thm:east-easton cho cùng giá trị đó tại các $\aleph_n$ khác.

Trong mô hình của hàng thứ hai, chương trình còn tìm được các lũy thừa sau với những cơ số khác:
$$ \aleph_2^{\aleph_0} = \aleph_3, \quad \aleph_4^{\aleph_0} = \aleph_4, \quad \aleph_4^{\aleph_1} = \aleph_5, \quad \aleph_\omega^{\aleph_0} = \aleph_\omega^{\aleph_1} = \aleph_{\omega + 1}, \quad \aleph_{\omega_1}^{\aleph_0} = \aleph_{\omega_1}, \quad \aleph_{\omega_1}^{\aleph_1} = \aleph_{\omega_1 + 1} . $$
Ba giá trị đầu phù hợp với @ex:east-powers.
:::

Các phép kiểm tra của chương trình kiểm tra nhiều hơn các giá trị này. Với mười một bảng và nhiều cặp chỉ số, các phép kiểm tra xét hai luật, bất đẳng thức $\kappa^{\operatorname{cf}(\kappa)} > \kappa$ và công thức Hausdorff.

Chương trình trả lời cho các mô hình của Easton. Nếu sự tồn tại của một số loại bản số lớn là phi mâu thuẫn, thì có những mô hình của ZFC mà trong đó SCH không đúng, và chương trình không thể trả lời cho các mô hình đó. Trong một mô hình như vậy, các giá trị tại các bản số chính quy không xác định lũy thừa của $\aleph_\omega$, và không có bảng nào thuộc loại này là đủ.

::: check chk:east-computing
1. Thực hiện các bước cho $\aleph_3^{\aleph_\omega}$ trong mô hình với $\aleph_n \mapsto \aleph_{\omega + 1}$.
2. Tìm độ đồng cuối của $\aleph_{\omega_1 \cdot 2 + \omega}$ và của $\aleph_{\omega_3}$.
3. Một bảng có các quy tắc $2^{\aleph_\alpha} = \aleph_{\alpha + 3}$ từ $\aleph_0$ trở lên và $2^{\aleph_4} = \aleph_5$. Bảng này vi phạm luật nào?
4. Khi có GCH, với những $\alpha \le \omega$ nào thì $\aleph_\alpha^{\aleph_0} \ne \aleph_\alpha$?
:::
