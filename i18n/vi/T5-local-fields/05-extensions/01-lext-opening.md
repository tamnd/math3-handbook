---
title: '$\sqrt p$ có độ lớn bao nhiêu?'
source: content/T5-local-fields/05-extensions/01-lext-opening.md
source_hash: "e07824c9"
translator: agent
reviewed_by: ""
---

Giả sử giá trị tuyệt đối $2$-adic thác triển được lên $\mathbb{Q}_2(\sqrt2)$. Ta đã thấy rằng khi đó $\lvert \sqrt2 \rvert = 2^{-1/2}$. Vậy $\lvert 1 + \sqrt2 \rvert$ bằng bao nhiêu? Không có lũy thừa nào của $1 + \sqrt2$ nằm trong $\mathbb{Q}_2$ để cho ta câu trả lời. Nhưng có một tích:
$$ (1 + \sqrt2)(1 - \sqrt2) = -1 . $$
Trường này có tự đẳng cấu $\sigma: \sqrt2 \mapsto -\sqrt2$. Nếu độ lớn của một phần tử không thay đổi dưới $\sigma$ thì $\lvert 1 + \sqrt2 \rvert^2 = \lvert -1 \rvert = 1$, nên $\lvert 1 + \sqrt2 \rvert = 1$. Tương tự, từ $(2 + \sqrt2)(2 - \sqrt2) = 2$ ta được $\lvert 2 + \sqrt2 \rvert = 2^{-1/2}$.

Trong trường hợp tổng quát, ý tưởng này cho ta công thức
$$ \lvert a + b\sqrt2 \rvert = \lvert a^2 - 2b^2 \rvert^{1/2} , \qquad a, b \in \mathbb{Q}_2 . $$ {#eq:lext-quadratic}
Đây có phải là một giá trị tuyệt đối không? Quy tắc tích đúng, vì chuẩn có tính nhân. Bất đẳng thức tam giác thì không nhìn thấy được trong công thức. Ở đây ta có thể chứng minh nó trực tiếp. Định giá của $a^2$ là số chẵn và định giá của $2b^2$ là số lẻ. Vậy hai số này có độ lớn khác nhau, và
$$ \lvert a + b\sqrt2 \rvert = \max(\lvert a \rvert, \; 2^{-1/2}\lvert b \rvert) . $$
Hàm này thậm chí thỏa mãn bất đẳng thức tam giác mạnh.

::: pitfall pit:lext-formula (Công thức cần một trường đầy đủ)
Xét cùng công thức đó cho trường $\mathbb{Q}(\sqrt2)$ và giá trị tuyệt đối $7$-adic của $\mathbb{Q}$. Cả $3 + \sqrt2$ và $3 - \sqrt2$ đều có chuẩn $7$, nên độ lớn của chúng sẽ là $7^{-1/2} < 1$. Tổng $6$ của chúng có độ lớn $1$. Vậy công thức không cho một giá trị tuyệt đối. Lý do là $\mathbb{Q}(\sqrt2)$ có hai giá trị tuyệt đối thác triển giá trị tuyệt đối $7$-adic, và công thức trộn lẫn chúng với nhau.
:::

Như vậy, với một mở rộng hữu hạn $L$ của một trường đầy đủ $K$, ta có hai câu hỏi.

1. Công thức với chuẩn có luôn cho một giá trị tuyệt đối không?
2. Đó có phải là giá trị tuyệt đối duy nhất thác triển giá trị tuyệt đối của $K$ không?

Ta trả lời câu hỏi thứ hai trước (@sec:lext-norms). Câu trả lời chỉ dùng việc $L$ là một không gian vectơ hữu hạn chiều trên một trường đầy đủ. Với câu hỏi thứ nhất, ta cần bổ đề Hensel (@sec:lext-extension).

::: check chk:lext-opening
1. Tính $\lvert 1 + \sqrt3 \rvert$ và $\lvert 3 + \sqrt3 \rvert$ trong $\mathbb{Q}_2(\sqrt3)$, nếu độ lớn không thay đổi dưới $\sqrt3 \mapsto -\sqrt3$.
2. Những phần tử $a + b\sqrt2$ nào với $a, b \in \mathbb{Q}_2$ có độ lớn không vượt quá $1$?
3. Số $2$ là một bình phương trong $\mathbb{Z}_7$. Từ đó ta có hai giá trị tuyệt đối trên $\mathbb{Q}(\sqrt2)$ thác triển giá trị tuyệt đối $7$-adic như thế nào?
:::
