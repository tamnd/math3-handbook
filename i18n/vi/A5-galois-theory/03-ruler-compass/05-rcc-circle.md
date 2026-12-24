---
title: Cầu phương hình tròn
source: content/A5-galois-theory/03-ruler-compass/05-rcc-circle.md
source_hash: "7570d5bb"
translator: agent
reviewed_by: ""
---

Một hình tròn bán kính 1 có diện tích $\pi$. Một hình vuông có cùng diện tích có cạnh $\sqrt\pi$. Vậy hình tròn cầu phương được đúng khi $\sqrt\pi$ là dựng được.

## Định lý Lindemann

Nếu $\sqrt\pi$ dựng được, thì bình phương $\pi$ của nó cũng dựng được, theo @prop:rcc-field. Khi đó, theo @thm:rcc-wantzel, $\pi$ sẽ đại số trên $\mathbb{Q}$. Năm 1882, Ferdinand von Lindemann chứng minh rằng điều đó không đúng [@lindemann1882].

::: proposition prop:rcc-squaring (Không thể cầu phương hình tròn) {lean="none: chứng minh dựa vào mối liên hệ giữa các bước dựng bằng thước và compa và các mở rộng bậc hai, phần này dài và được để lại cho một lượt sau"}
Số $\pi$ là siêu việt trên $\mathbb{Q}$ (Lindemann, @thm:cns-lindemann). Vậy $\sqrt\pi$ không dựng được, và không thể cầu phương hình tròn bằng thước và compa.
:::

::: proof
Câu thứ hai suy ra từ câu thứ nhất bằng lập luận ở trên. Câu thứ nhất là định lý Lindemann, mà ta không chứng minh; chứng minh của nó dùng giải tích.
:::

Phương pháp của Wantzel đưa bài toán về một phát biểu về số $\pi$, và đại số không chứng minh được phát biểu đó. Chứng minh của Lindemann cho thấy nhiều hơn: $e^\alpha$ là siêu việt với mọi số đại số $\alpha \neq 0$. Vì $e^{i\pi} = -1$ là đại số, $i\pi$ không đại số, và $\pi$ cũng vậy.

## Hầu hết các số đều không dựng được

Thấy rằng hầu hết các số thực không dựng được thì dễ hơn tìm ra một số như vậy. Một phép dựng là một danh sách hữu hạn các bước, và mỗi bước chọn trong hữu hạn đường thẳng, đường tròn và giao điểm. Vậy có đếm được phép dựng, và đếm được số dựng được. Tập các số thực không đếm được. Chương 11 dùng cùng phép đếm đó để chỉ ra rằng các số siêu việt tồn tại, mà không chỉ ra một số nào. Cả hai phép đếm đều không nói gì về $\pi$, và đó là lý do cần định lý Lindemann.

::: example ex:rcc-355-113 (Một xấp xỉ tốt)
Phân số $\frac{355}{113} = 3.14159292\ldots$ sai khác $\pi = 3.14159265\ldots$ chưa tới $3 \cdot 10^{-7}$. Một hình vuông cạnh $\sqrt{355/113}$ là dựng được, và diện tích của nó sai khác diện tích của hình tròn đơn vị chưa tới một phần mười triệu. Theo nghĩa của @pit:rcc-approximate, đây không phải là phép cầu phương hình tròn.
:::

::: check chk:rcc-circle
1. Chứng minh rằng nếu có thể cầu phương hình tròn, thì có thể dựng một đoạn thẳng có độ dài $\pi$.
2. Số $\pi + \sqrt 2$ có dựng được không? $\pi^2$ thì sao?
3. Các số dựng được là đếm được. Các số đại số bậc 2 trên $\mathbb{Q}$ có đếm được không?
:::
