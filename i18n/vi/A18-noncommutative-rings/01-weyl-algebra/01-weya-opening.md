---
title: "Một vành trong đó ∂x không bằng x∂"
source: content/A18-noncommutative-rings/01-weyl-algebra/01-weya-opening.md
source_hash: "39d96218"
translator: agent
reviewed_by: ""
---

Cho $k$ là một trường và cho $\partial$ là phép lấy đạo hàm trên vành đa thức $k[x]$. Ta cũng dùng $x$ để chỉ ánh xạ “nhân với $x$”. Cả hai ánh xạ là ánh xạ $k$-tuyến tính từ $k[x]$ vào chính nó, nên ta hợp thành được chúng. Với mọi đa thức $f$, quy tắc tích cho

$$
\partial(x f) = f + x\, \partial f .
$$ {#eq:weya-product-rule}

Viết theo các ánh xạ, điều này nói rằng $\partial x = x \partial + 1$. Hai ánh xạ không giao hoán, và độ lệch là ánh xạ đồng nhất. Trong A6, vành sinh bởi $x$ và $\partial$ bên trong các tự đồng cấu của $k[x]$ là [[weyl-algebra|đại số Weyl]] $A_1(k)$ (@def:lmod-weyl-algebra), với hệ thức @eq:lmod-weyl. Chương này bắt đầu lại từ hệ thức đó.

## Chuyển mọi ∂ sang phải

Một tích của $x$ và $\partial$ theo một thứ tự bất kỳ là một từ, chẳng hạn $\partial x \partial x$. Hệ thức cho phép ta chuyển mỗi $\partial$ qua mỗi $x$, với giá phải trả là thêm một từ. Ta nói một từ ở *thứ tự chuẩn* khi mọi chữ $x$ của nó đứng bên trái mọi chữ $\partial$ của nó. Mỗi từ là một tổng các từ ở thứ tự chuẩn, vì mỗi lần dùng hệ thức hoặc chuyển một $\partial$ sang phải một chỗ, hoặc xóa cặp chữ đó.

::: example ex:weya-two-two (Tích ∂²x²)
Ta viết lại $\partial^2 x^2$. Một bước trên cặp ở giữa cho $\partial^2 x^2 = \partial (x \partial + 1) x = \partial x \partial x + \partial x$. Tiếp theo, $\partial x \partial x = (x \partial + 1)(x \partial + 1) = x \partial x \partial + 2 x \partial + 1$, và $x \partial x \partial = x (x \partial + 1) \partial = x^2 \partial^2 + x \partial$. Cuối cùng, $\partial x = x \partial + 1$. Ta cộng bốn phần lại:

$$
\partial^2 x^2 = x^2 \partial^2 + 4 x \partial + 2 .
$$

@fig:weya-opening cho thấy cùng phép tính đó dưới dạng một cây. Để kiểm tra, hãy áp dụng hai vế vào $x^2$: vế trái cho $\partial^2 x^4 = 12 x^2$, và vế phải cho $2 x^2 + 8 x^2 + 2 x^2 = 12 x^2$.
:::

Toán tử Euler $x \partial$ tác động lên các đơn thức theo $x \partial (x^m) = m x^m$. Vậy các lũy thừa của $x \partial$ tác động lên $x^m$ bằng các lũy thừa của $m$. Dạng chuẩn của chúng chứa những số nguyên mà bạn đoán trước được.

::: example ex:weya-euler-cube (Lập phương của toán tử Euler)
Viết $E = x \partial$. Từ $\partial x = x \partial + 1$ ta được $E^2 = x (\partial x) \partial = x^2 \partial^2 + x \partial$. Khi đó

$$
E^3 = (x^2 \partial^2 + x \partial)\, x \partial = x^2 (\partial^2 x) \partial + E^2 .
$$

Quy tắc của @exr:weya-dpow-xpow, hoặc hai bước tính bằng tay, cho $\partial^2 x = x \partial^2 + 2 \partial$. Vậy $x^2 (\partial^2 x) \partial = x^3 \partial^3 + 2 x^2 \partial^2$, và

$$
E^3 = x^3 \partial^3 + 3 x^2 \partial^2 + x \partial .
$$

Hãy thử trên $x^m$. Đơn thức $x^j \partial^j$ biến $x^m$ thành $m(m-1)\cdots(m-j+1) x^m$. Vế phải cho $m(m-1)(m-2) + 3m(m-1) + m = m^3$, đúng như phải thế. Các hệ số $1, 3, 1$ là các số Stirling loại hai. Chương trình `examples/A18/weyl` tìm ra cùng dạng chuẩn này.
:::

## Các câu hỏi của cuốn sách

A6 đã cho ba sự kiện về $A_1(k)$ trong đặc số 0: nó không có môđun khác không nào có số chiều hữu hạn (@prop:lmod-weyl-no-finite), nó là một [[simple-ring|vành đơn]], và nó không là vành Artin trái (@prop:artw-weyl-simple). Vậy lý thuyết vành Artin trong A6 nói được ít điều về nó. Cuốn sách này hỏi những công cụ nào của đại số giao hoán vẫn dùng được cho các vành như $A_1(k)$. Có ước của không không? Các iđêan trái có hữu hạn sinh không? Có vành các thương không? Cái gì thay cho số chiều của một đa tạp?

Chương này trả lời các câu hỏi đầu tiên cho đại số Weyl $A_n(k)$ với $n$ biến. Ta tìm một cơ sở (@sec:weya-basis) và so sánh $A_n(k)$ với một vành đa thức $2n$ biến (@sec:weya-filtrations). Điều này chứng minh rằng $A_n(k)$ là một miền (@sec:weya-simple) và là vành Noether (@sec:weya-noetherian). Sau đó ta xem nó như một vành các toán tử vi phân (@sec:weya-operators) và nghiên cứu các iđêan trái của nó (@sec:weya-left-ideals). Cuối cùng, các tự đồng cấu của nó dẫn tới một bài toán còn mở từ năm 1968 cho đến năm 2026 (@sec:weya-dixmier).

Trong cả chương, đặc số của $k$ là một phần của mọi phát biểu về $A_n(k)$. Một số sự kiện đúng trong mọi đặc số, và một số sai trong đặc số $p$. Trong mỗi trường hợp, ta nói rõ là loại nào.

::: check chk:weya-opening
1. Tính $\partial x^2$ theo thứ tự chuẩn.
2. Áp dụng $x^2 \partial^2 + 4x\partial + 2$ vào $x^3$, và so sánh với $\partial^2 x^5$.
3. Số nguyên $c_m$ nào thỏa mãn $(x \partial)^2 x^m = c_m x^m$?
:::
