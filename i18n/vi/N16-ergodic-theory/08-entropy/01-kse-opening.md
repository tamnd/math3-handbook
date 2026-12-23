---
title: "Hai loại đồng xu"
source: content/N16-ergodic-theory/08-entropy/01-kse-opening.md
source_hash: "47a7201f"
translator: agent
reviewed_by: ""
---

Gọi $\sigma$ là phép dịch trên các dãy hai phía. Hãy lấy [[bernoulli-shift|phép dịch Bernoulli]] của $(\frac12, \frac12)$ và phép dịch Bernoulli của $(\frac13, \frac13, \frac13)$. Chúng có đẳng cấu sai khác các tập không, theo nghĩa của @eq:kpm-isomorphic, hay không?

Các công cụ của những chương trước không quyết định được điều này. Cả hai hệ đều ergodic và trộn (@thm:wmx-mixing-examples). Cả hai có phổ Lebesgue đếm được, nên chúng đẳng cấu phổ (@thm:kpm-lebesgue).

Thay vào đó, ta hãy đếm các từ. Trong $n$ bước, hệ thứ nhất cho một trong $2^n$ từ, và mọi từ có cùng xác suất. Hệ thứ hai cho một trong $3^n = 2^{1.585 n}$ từ. Để ghi lại $n$ bước của hệ thứ nhất, ta cần $n$ bit. Với hệ thứ hai ta cần khoảng $1.585 \, n$ bit. Nhưng một đẳng cấu có thể đưa một ký hiệu tới một mẫu dùng nhiều ký hiệu, thậm chí vô hạn ký hiệu. Vậy ta phải chứng minh rằng không có phép mã hóa khéo léo nào tiết kiệm được bit.

Còn một câu hỏi thứ hai. Cái gì thay cho số các từ, nếu các từ không có cùng xác suất? Hãy lấy một đồng xu cho $1$ với xác suất $0.1$. Một từ điển hình có độ dài $n$ có khoảng $\frac{n}{10}$ chữ số một, và hầu hết trong $2^n$ từ khác xa điều đó. Hãy xếp các từ theo thứ tự xác suất giảm dần, và đếm xem ta cần bao nhiêu từ để có tổng xác suất $0.99$. @fig:kse-opening cho thấy con số này.

::: example ex:kse-count (Một nghìn lần tung)
Với $n = 1000$ có $2^{1000}$ từ, tức khoảng $1.07 \cdot 10^{301}$. Với đồng xu $(\frac12, \frac12)$ ta cần $99$ phần trăm trong số đó. Với đồng xu $(0.9, 0.1)$ ta chỉ cần khoảng $1.02 \cdot 10^{160} = 2^{531.5}$ từ. Đó là $0.532$ bit trên mỗi ký hiệu. Với $n = 100$ con số này là $0.629$ bit trên mỗi ký hiệu.
:::

Các con số trên mỗi ký hiệu giảm dần tới một giới hạn. Ta đoán giới hạn đó như sau. Một từ điển hình có độ dài $n$ có khoảng $0.1 \, n$ chữ số một, nên xác suất của nó vào khoảng
$$ 0.1^{0.1 n} \cdot 0.9^{0.9 n} = e^{-hn} , \qquad h = -0.1 \log 0.1 - 0.9 \log 0.9 = 0.3251 . $$ {#eq:kse-guess}
Vậy khoảng $e^{hn}$ từ như thế mang một khối lượng gần $1$. Tính bằng bit, $h$ là $0.4690$.

@thm:kse-smb chứng minh điều này cho mỗi hệ ergodic thay cho một đồng xu. Trước đó ta cần con số $h$ cho một hệ chưa có ký hiệu. Nó sẽ là cận trên đúng, lấy trên mọi phân hoạch, của lượng thông tin trong mỗi bước. Số này không phụ thuộc vào các tên gọi, nên các hệ đẳng cấu có cùng entropy. Theo định lý của Kolmogorov và Sinai, chỉ một phân hoạch tốt là đủ để đạt cận trên đúng đó.

::: check chk:kse-opening
1. Ta cần bao nhiêu bit trên mỗi ký hiệu cho một con xúc xắc cân đối có sáu mặt?
2. Một đồng xu cho $1$ với xác suất $0.1$. Từ nào có độ dài $n$ có xác suất lớn nhất? Từ này có điển hình không?
:::
