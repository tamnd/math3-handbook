---
title: "Liên kết: bước nhảy dọc theo các số thứ tự"
source: content/F5-computability/10-arithmetical-hierarchy/08-ahier-link-f3.md
source_hash: "7c13e52f"
translator: agent
reviewed_by: ""
---

Các bước nhảy $\emptyset, \emptyset', \emptyset'', \dots$ tiếp tục vượt qua các mức hữu hạn, dọc theo các số thứ tự của F3. Các chương sau của tập sách không phụ thuộc vào mục này.

## Vượt ra ngoài các tập số học {#sec:ahier-link-ordinals link=F3}

Gộp các bước nhảy hữu hạn thành một tập,
$$ \emptyset^{(\omega)} = \{ \pi(n, x) : x \in \emptyset^{(n)} \} . $$
Vì $x \mapsto \pi(n, x)$ quy dẫn $\emptyset^{(n)}$ về nó, $\emptyset^{(\omega)}$ không phải là tập số học (@thm:ahier-proper, @thm:ahier-closure). Bước nhảy của nó là $\emptyset^{(\omega + 1)}$, được đánh chỉ số bởi một số thứ tự (@def:wo-ordinal). Để đi tiếp, một chương trình cần tên cho các số thứ tự lớn hơn.

Một thứ tự tốt tính được là một thứ tự tốt (@def:wo-well-order) có miền và quan hệ quyết định được. Thứ tự từ điển trên $\mathbb{N} \times \mathbb{N}$ là một thứ tự tốt theo @prop:wo-lex-product, với kiểu thứ tự (@def:wo-order-type) $\omega^2$: các cặp $(0, b)$ tạo thành một bản sao của $\omega$, rồi đến các cặp $(1, b)$, và cứ thế. Qua hàm ghép cặp (@alg:rgm-pair), nó tính được (@fig:ahier-ordinals).

::: figure fig:ahier-ordinals {fig=f5-ahier-ordinals width=1.0}
Thứ tự từ điển trên $\mathbb{N} \times \mathbb{N}$. Mỗi cột là một bản sao của $\omega$, và các cột nối tiếp nhau, nên kiểu là $\omega^2$. Mỗi điểm được ghi mã $\pi(a, b)$ của nó.
:::

Dọc theo một thứ tự tốt tính được, ta lặp bước nhảy, và lấy một tổng như trên tại các giới hạn. Tập $\mathcal{O}$ của Kleene gọi tên các số thứ tự của những thứ tự như vậy [@kleene1938], và định lý đệ quy (@thm:cenum-recursion) định nghĩa bước nhảy dọc theo một tên. Các tập tính được trong những bước nhảy lặp như vậy là các tập siêu số học. Kleene đã chứng minh rằng chúng chính là các tập $\Delta^1_1$ của phân cấp giải tích, phân cấp mà các lượng từ cũng chạy trên các tập [@kleene1955]. F13 đo các lý thuyết bằng các số thứ tự tính được.

::: check chk:ahier-link-ordinals
1. $\emptyset^{(\omega)}$ có tính được trong $\emptyset^{(n)}$ với một $n$ nào đó không?
2. Cặp nào là phần tử nhỏ nhất nằm trên mọi cặp $(0, b)$ trong thứ tự của @fig:ahier-ordinals?
3. Hãy đưa ra một thứ tự tốt tính được có kiểu $\omega + 1$ trên $\mathbb{N}$.
:::
